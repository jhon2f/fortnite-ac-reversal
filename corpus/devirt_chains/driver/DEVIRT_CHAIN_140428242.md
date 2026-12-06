# Devirtualized pseudocode — chain driver_140428242

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140428242` |
| seed | `0x32f9c48d0db87dca` |
| insns_emulated | `2060` |
| expected_insns | `1999` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14046e046` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1813 |
| raw mem_writes | 2161 |
| stmts after lifting | 3974 |
| constant-only writes before fold | 2749 |
| constant-only writes after fold  | 2749 |
| byte-stores coalesced | 228 |
| stmts killed by DCE | 2026 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0e0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4982 - v4974)
    t2 = (v4992 + v4984)
    t3 = (v5004 + v5039)
    t4 = zext<?>(v5722)
    t5 = zext<?>(v5933)
    t6 = zext<?>(v5994)
    t7 = zext<?>(v6325)
    t8 = zext<?>(v6416)
    t9 = zext<?>(v9090)
   t10 = zext<?>(v9093)
   t11 = zext<?>(v9101)
   t12 = zext<?>(v9112)
   t13 = zext<?>(v9117)
   t14 = zext<?>(v9125)
   t15 = zext<?>(v9134)
   t16 = zext<?>(v9137)
   t17 = zext<?>(v9146)
   t18 = (v9154 >> 0x1e)
   t19 = (v9163 >> 0x1d)
   t20 = zext<?>(v9172)
   t21 = concat(0x0, ((v9189 == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, (((~(v9206) & ~(v9210)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v9214)
   t24 = zext<?>(v9225)
   t25 = zext<?>(v9236)
   t26 = zext<?>(v9245)
   t27 = (v9246 << 0x1e)
   t28 = (v9147 | v9256)
   t29 = zext<?>(v9270)
   t30 = zext<?>(v9278)
   t31 = (v9286 >> 0x3c)
   t32 = (v9088 >> 0x3b)
   t33 = concat(extract<63:8>(v9295), (extract<7:0>(v9295) & 0x2))
   t34 = concat(extract<63:8>(v9215), ((v9314 == 1) ? 0x1 : 0x0))
   t35 = concat(0x0, (((v9189 == 1) ? 0x1 : 0x0) & ((v9314 == 1) ? 0x1 : 0x0)))
   t36 = concat(0x111e52, ((v9329 == 1) ? 0x1 : 0x0))
   t37 = concat(0x111e52, (((v9329 == 1) ? 0x1 : 0x0) | (((v9189 == 1) ? 0x1 : 0x0) & ((v9314 == 1) ? 0x1 : 0x0))))
   t38 = concat(0x7fff001fed, (((~(v9346) & ~(v9350)) == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v9373)
   t40 = zext<?>(v9382)
   t41 = concat(extract<63:8>(v9383), ((v9396 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((((~(v9206) & ~(v9210)) == 1) ? 0x1 : 0x0) & ((v9396 == 1) ? 0x1 : 0x0)))
   t43 = concat(0x0, (((((~(v9206) & ~(v9210)) == 1) ? 0x1 : 0x0) & ((v9396 == 1) ? 0x1 : 0x0)) | (((~(v9346) & ~(v9350)) == 1) ? 0x1 : 0x0)))
   t44 = concat(0x0, ((((((~(v9206) & ~(v9210)) == 1) ? 0x1 : 0x0) & ((v9396 == 1) ? 0x1 : 0x0)) | (((~(v9346) & ~(v9350)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9295) & 0x2)))
   t45 = concat(0x111e52, ((((v9329 == 1) ? 0x1 : 0x0) | (((v9189 == 1) ? 0x1 : 0x0) & ((v9314 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9288)))
   t46 = concat(0x111e52, (((((v9329 == 1) ? 0x1 : 0x0) | (((v9189 == 1) ? 0x1 : 0x0) & ((v9314 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9288)) - ((((((~(v9206) & ~(v9210)) == 1) ? 0x1 : 0x0) & ((v9396 == 1) ? 0x1 : 0x0)) | (((~(v9346) & ~(v9350)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9295) & 0x2))))
   t47 = concat(0x111e52, ((((((v9329 == 1) ? 0x1 : 0x0) | (((v9189 == 1) ? 0x1 : 0x0) & ((v9314 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9288)) - ((((((~(v9206) & ~(v9210)) == 1) ? 0x1 : 0x0) & ((v9396 == 1) ? 0x1 : 0x0)) | (((~(v9346) & ~(v9350)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9295) & 0x2))) + 0x1))
   t48 = zext<?>(v9445)
   t49 = (v9446 << 0x3c)
   t50 = (v9457 & v9455)
   t51 = (v9459 | v9448)
   t52 = (v11010 ^ v11006)
   t53 = (v11012 * v11006)
   t54 = (v11023 >> 0x3c)
   t55 = (v11032 >> 0x20)
   t56 = (v11034 >> (zext<64>(extract<7:0>(v11025)) & 0x3f))
   t57 = (v11041 ^ v11019)
   t58 = (v11058 * v11006)
   t59 = (v11071 ^ v11069)
   t60 = (v11073 * v11069)
   t61 = (v11084 >> 0x3c)
   t62 = (v11093 >> 0x20)
   t63 = (v11095 >> (zext<64>(extract<7:0>(v11086)) & 0x3f))
   t64 = (v11102 ^ v11080)
   t65 = (v11109 * v11069)
   t66 = (v11116 ^ v11065)
   t67 = (v11127 ^ v11120)
   t68 = (v11138 ^ v11136)
   t69 = (v11140 * v11136)
   t70 = (v11151 >> 0x3c)
   t71 = (v11160 >> 0x20)
   t72 = (v11162 >> (zext<64>(extract<7:0>(v11153)) & 0x3f))
   t73 = (v11169 ^ v11147)
   t74 = (v11176 * v11136)
   t75 = (v11183 ^ v11065)
   t76 = (v11196 ^ v11194)
   t77 = (v11198 * v11194)
   t78 = (v11209 >> 0x3c)
   t79 = (v11218 >> 0x20)
   t80 = (v11220 >> (zext<64>(extract<7:0>(v11211)) & 0x3f))
   t81 = (v11234 ^ v11187)
   t82 = (v11236 | v11129)
   t83 = (v11227 ^ v11205)
   t84 = (v11250 * v11194)
   t85 = (v11257 ^ v11065)
   t86 = (v11268 ^ v11261)
   t87 = (v11270 | v11243)
   t88 = concat(0x0, ((v11336 == 1) ? 0x1 : 0x0))
   t89 = (v11353 ^ v11351)
   t90 = (v11355 * v11351)
   t91 = (v11366 >> 0x3c)
   t92 = (v11375 >> 0x20)
   t93 = (v11377 >> (zext<64>(extract<7:0>(v11368)) & 0x3f))
   t94 = (v11384 ^ v11362)
   t95 = (v11391 * v11351)
   t96 = (v11398 ^ v11065)
   t97 = (v11420 - v10573)
   t98 = (v11454 + v11446)
   t99 = (v11587 - v11608)
  t100 = (v11630 - v11637)
  t101 = (v11787 - v11779)
  t102 = (v11803 - v11779)
  t103 = (v11805 - v11799)
  t104 = (v11789 - v11799)
  t105 = (v11799 + v11779)
  t106 = (v12457 - v12481)
  t107 = (v12256 - v12266)
  t108 = -(v12764)
  t109 = (v12760 + v12782)
  t110 = (v12752 - v12786)
  t111 = (v12802 - v12764)
  t112 = (v12804 - v12782)
  t113 = (v12782 + v12764)
  t114 = zext<?>(v12913)
  t115 = -(v12914)
  t116 = (v12944 + v12914)
  t117 = zext<?>(v13020)
  t118 = -(v13021)
  t119 = (v13033 + v13021)
  t120 = -(v13056)
  t121 = (v13068 + v13056)
  t122 = (v13101 - v13093)
  t123 = (v13093 + v13125)
  t124 = (v13103 - v13125)
  t125 = (v13145 - v13129)
  t126 = (v13263 + v11402)
  t127 = extract<63:56>(v2048)
  t128 = extract<55:48>(v2048)
  t129 = extract<47:40>(v2048)
  t130 = extract<39:32>(v2048)
  t131 = extract<31:24>(v2048)
  t132 = extract<23:16>(v2048)
  t133 = extract<15:8>(v2048)
  t134 = extract<63:56>(v2050)
  t135 = extract<55:48>(v2050)
  t136 = extract<47:40>(v2050)
  t137 = extract<39:32>(v2050)
  t138 = extract<31:24>(v2050)
  t139 = extract<23:16>(v2050)
  t140 = extract<15:8>(v2050)
  t141 = extract<63:56>(v2054)
  t142 = extract<55:48>(v2054)
  t143 = extract<47:40>(v2054)
  t144 = extract<39:32>(v2054)
  t145 = extract<31:24>(v2054)
  t146 = extract<23:16>(v2054)
  t147 = extract<15:8>(v2054)
  t148 = extract<63:56>(v2058)
  t149 = extract<55:48>(v2058)
  t150 = extract<47:40>(v2058)
  t151 = extract<39:32>(v2058)
  t152 = extract<31:24>(v2058)
  t153 = extract<23:16>(v2058)
  t154 = extract<15:8>(v2058)
  t155 = extract<63:56>(v2056)
  t156 = extract<55:48>(v2056)
  t157 = extract<47:40>(v2056)
  t158 = extract<39:32>(v2056)
  t159 = extract<31:24>(v2056)
  t160 = extract<23:16>(v2056)
  t161 = extract<15:8>(v2056)
  t162 = extract<63:56>(v2051)
  t163 = extract<55:48>(v2051)
  t164 = extract<47:40>(v2051)
  t165 = extract<39:32>(v2051)
  t166 = extract<31:24>(v2051)
  t167 = extract<23:16>(v2051)
  t168 = extract<15:8>(v2051)
  t169 = extract<63:56>(v2053)
  t170 = extract<55:48>(v2053)
  t171 = extract<47:40>(v2053)
  t172 = extract<39:32>(v2053)
  t173 = extract<31:24>(v2053)
  t174 = extract<23:16>(v2053)
  t175 = extract<15:8>(v2053)
  t176 = extract<63:56>(v2055)
  t177 = extract<55:48>(v2055)
  t178 = extract<47:40>(v2055)
  t179 = extract<39:32>(v2055)
  t180 = extract<31:24>(v2055)
  t181 = extract<23:16>(v2055)
  t182 = extract<15:8>(v2055)
  t183 = extract<63:56>(v2057)
  t184 = extract<55:48>(v2057)
  t185 = extract<47:40>(v2057)
  t186 = extract<39:32>(v2057)
  t187 = extract<31:24>(v2057)
  t188 = extract<23:16>(v2057)
  t189 = extract<15:8>(v2057)
  t190 = extract<63:56>(v2403)
  t191 = extract<55:48>(v2403)
  t192 = extract<47:40>(v2403)
  t193 = extract<39:32>(v2403)
  t194 = extract<31:24>(v2403)
  t195 = extract<23:16>(v2403)
  t196 = extract<15:8>(v2403)
  t197 = extract<63:56>(v2059)
  t198 = extract<55:48>(v2059)
  t199 = extract<47:40>(v2059)
  t200 = extract<39:32>(v2059)
  t201 = extract<31:24>(v2059)
  t202 = extract<23:16>(v2059)
  t203 = extract<15:8>(v2059)
  t204 = extract<63:56>(v2049)
  t205 = extract<55:48>(v2049)
  t206 = extract<47:40>(v2049)
  t207 = extract<39:32>(v2049)
  t208 = extract<31:24>(v2049)
  t209 = extract<23:16>(v2049)
  t210 = extract<15:8>(v2049)
  t211 = extract<63:56>(v3320)
  t212 = extract<55:48>(v3320)
  t213 = extract<47:40>(v3320)
  t214 = extract<39:32>(v3320)
  t215 = extract<31:24>(v3320)
  t216 = extract<23:16>(v3320)
  t217 = extract<15:8>(v3320)
  t218 = extract<63:56>(v3457)
  t219 = extract<55:48>(v3457)
  t220 = extract<47:40>(v3457)
  t221 = extract<39:32>(v3457)
  t222 = extract<31:24>(v3457)
  t223 = extract<23:16>(v3457)
  t224 = extract<15:8>(v3457)
  t225 = extract<63:56>(v3470)
  t226 = extract<55:48>(v3470)
  t227 = extract<47:40>(v3470)
  t228 = extract<39:32>(v3470)
  t229 = extract<31:24>(v3470)
  t230 = extract<23:16>(v3470)
  t231 = extract<15:8>(v3470)
  t232 = extract<63:56>(v3522)
  t233 = extract<55:48>(v3522)
  t234 = extract<47:40>(v3522)
  t235 = extract<39:32>(v3522)
  t236 = extract<31:24>(v3522)
  t237 = extract<23:16>(v3522)
  t238 = extract<15:8>(v3522)
  t239 = extract<63:56>(v3535)
  t240 = extract<55:48>(v3535)
  t241 = extract<47:40>(v3535)
  t242 = extract<39:32>(v3535)
  t243 = extract<31:24>(v3535)
  t244 = extract<23:16>(v3535)
  t245 = extract<15:8>(v3535)
  t246 = extract<63:56>(v3548)
  t247 = extract<55:48>(v3548)
  t248 = extract<47:40>(v3548)
  t249 = extract<39:32>(v3548)
  t250 = extract<31:24>(v3548)
  t251 = extract<23:16>(v3548)
  t252 = extract<15:8>(v3548)
  t253 = extract<63:56>(v3561)
  t254 = extract<55:48>(v3561)
  t255 = extract<47:40>(v3561)
  t256 = extract<39:32>(v3561)
  t257 = extract<31:24>(v3561)
  t258 = extract<23:16>(v3561)
  t259 = extract<15:8>(v3561)
  t260 = extract<63:56>(v5043)
  t261 = extract<55:48>(v5043)
  t262 = extract<47:40>(v5043)
  t263 = extract<39:32>(v5043)
  t264 = extract<31:24>(v5043)
  t265 = extract<23:16>(v5043)
  t266 = extract<15:8>(v5043)
  t267 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t268 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t269 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v5256, v5257, v5258, v5259, v5260, v5261, v5262, v5263)
  t270 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t271 = concat(v5065, v5066, v5067, v5068, v5069, v5070, v5071, v5072, v5054, v5055, v5056, v5057, v5058, v5059, v5060, v5061)
  t272 = extract<63:56>(v5632)
  t273 = extract<55:48>(v5632)
  t274 = extract<47:40>(v5632)
  t275 = extract<39:32>(v5632)
  t276 = extract<31:24>(v5632)
  t277 = extract<23:16>(v5632)
  t278 = extract<15:8>(v5632)
  t279 = extract<63:56>(v6566)
  t280 = extract<55:48>(v6566)
  t281 = extract<47:40>(v6566)
  t282 = extract<39:32>(v6566)
  t283 = extract<31:24>(v6566)
  t284 = extract<23:16>(v6566)
  t285 = extract<15:8>(v6566)
  t286 = extract<63:56>(v6745)
  t287 = extract<55:48>(v6745)
  t288 = extract<47:40>(v6745)
  t289 = extract<39:32>(v6745)
  t290 = extract<31:24>(v6745)
  t291 = extract<23:16>(v6745)
  t292 = extract<15:8>(v6745)
  t293 = extract<63:56>(v6790)
  t294 = extract<55:48>(v6790)
  t295 = extract<47:40>(v6790)
  t296 = extract<39:32>(v6790)
  t297 = extract<31:24>(v6790)
  t298 = extract<23:16>(v6790)
  t299 = extract<15:8>(v6790)
  t300 = extract<63:56>(v6829)
  t301 = extract<55:48>(v6829)
  t302 = extract<47:40>(v6829)
  t303 = extract<39:32>(v6829)
  t304 = extract<31:24>(v6829)
  t305 = extract<23:16>(v6829)
  t306 = extract<15:8>(v6829)
  t307 = extract<63:56>(v6894)
  t308 = extract<55:48>(v6894)
  t309 = extract<47:40>(v6894)
  t310 = extract<39:32>(v6894)
  t311 = extract<31:24>(v6894)
  t312 = extract<23:16>(v6894)
  t313 = extract<15:8>(v6894)
  t314 = extract<31:0>(v9088)
  t315 = (v9090 & 0x15df2392)
  t316 = (v9093 + v9093)
  t317 = extract<31:0>((v9088 + v9110))
  t318 = (v9112 & 0x3fffffff)
  t319 = -(v9101)
  t320 = extract<31:0>((v9088 + v9126))
  t321 = (v9134 + 0x35df2392)
  t322 = (v9137 & 0x3fffffff)
  t323 = (extract<31:0>(v9165) & 0x223ca413)
  t324 = (v9117 - 0x35df2392)
  t325 = (v9146 - v9117)
  t326 = (extract<31:0>(v9156) + extract<31:0>(v9195))
  t327 = (0x111e5209 + v9214)
  t328 = (v9225 - v9172)
  t329 = (v9236 - extract<31:0>(v9212))
  t330 = (v9225 & 0x3fffffff)
  t331 = (v9245 & 0x3fffffff)
  t332 = (v9214 & 0x3fffffff)
  t333 = (v9270 - 0x111e5209)
  t334 = (v9278 - v9270)
  t335 = (v9172 + extract<31:0>(v9212))
  t336 = -(v9373)
  t337 = (v9382 & 0x3fffffff)
  t338 = ((((((v9329 == 1) ? 0x1 : 0x0) | (((v9189 == 1) ? 0x1 : 0x0) & ((v9314 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9288)) - ((((((~(v9206) & ~(v9210)) == 1) ? 0x1 : 0x0) & ((v9396 == 1) ? 0x1 : 0x0)) | (((~(v9346) & ~(v9350)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9295) & 0x2))) + 0x1)
  t339 = zext<?>(v9444)
  t340 = extract<63:56>(v9466)
  t341 = extract<55:48>(v9466)
  t342 = extract<47:40>(v9466)
  t343 = extract<39:32>(v9466)
  t344 = extract<31:24>(v9466)
  t345 = extract<23:16>(v9466)
  t346 = extract<15:8>(v9466)
  t347 = extract<63:56>(v11402)
  t348 = extract<55:48>(v11402)
  t349 = extract<47:40>(v11402)
  t350 = extract<39:32>(v11402)
  t351 = extract<31:24>(v11402)
  t352 = extract<23:16>(v11402)
  t353 = extract<15:8>(v11402)
  t354 = extract<63:56>(v11729)
  t355 = extract<55:48>(v11729)
  t356 = extract<47:40>(v11729)
  t357 = extract<39:32>(v11729)
  t358 = extract<31:24>(v11729)
  t359 = extract<23:16>(v11729)
  t360 = extract<15:8>(v11729)
  t361 = extract<63:56>(v11861)
  t362 = extract<55:48>(v11861)
  t363 = extract<47:40>(v11861)
  t364 = extract<39:32>(v11861)
  t365 = extract<31:24>(v11861)
  t366 = extract<23:16>(v11861)
  t367 = extract<15:8>(v11861)
  t368 = extract<63:56>(v12541)
  t369 = extract<55:48>(v12541)
  t370 = extract<47:40>(v12541)
  t371 = extract<39:32>(v12541)
  t372 = extract<31:24>(v12541)
  t373 = extract<23:16>(v12541)
  t374 = extract<15:8>(v12541)
  t375 = extract<63:56>(v12852)
  t376 = extract<55:48>(v12852)
  t377 = extract<47:40>(v12852)
  t378 = extract<39:32>(v12852)
  t379 = extract<31:24>(v12852)
  t380 = extract<23:16>(v12852)
  t381 = extract<15:8>(v12852)
  t382 = extract<31:0>(v12911)
  t383 = extract<63:56>(v12948)
  t384 = extract<55:48>(v12948)
  t385 = extract<47:40>(v12948)
  t386 = extract<39:32>(v12948)
  t387 = extract<31:24>(v12948)
  t388 = extract<23:16>(v12948)
  t389 = extract<15:8>(v12948)
  t390 = extract<31:0>(v6745)
  t391 = extract<63:56>(v13037)
  t392 = extract<55:48>(v13037)
  t393 = extract<47:40>(v13037)
  t394 = extract<39:32>(v13037)
  t395 = extract<31:24>(v13037)
  t396 = extract<23:16>(v13037)
  t397 = extract<15:8>(v13037)
  t398 = extract<63:56>(v13072)
  t399 = extract<55:48>(v13072)
  t400 = extract<47:40>(v13072)
  t401 = extract<39:32>(v13072)
  t402 = extract<31:24>(v13072)
  t403 = extract<23:16>(v13072)
  t404 = extract<15:8>(v13072)
  t405 = extract<63:56>(v13179)
  t406 = extract<55:48>(v13179)
  t407 = extract<47:40>(v13179)
  t408 = extract<39:32>(v13179)
  t409 = extract<31:24>(v13179)
  t410 = extract<23:16>(v13179)
  t411 = extract<15:8>(v13179)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142759498: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14016dca2: mov rbp, rsp
    rbp = v2770;

    // 0x14016dcac: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14016dcb8: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14016dcf0: mov rdi, rdx
    rdi = v2847;

    // 0x14016dcf7: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14016dd23: add rbx, rcx
    rbx = v2895;

    // 0x14016dd41: mov rsi, rdx
    rsi = v2862;

    // 0x14016dd59: mov rax, rsi
    rax = v2953;

    // 0x14016dd5f: mov r10, rax
    r10 = v2964;

    // 0x14016dd69: add rsi, rdx
    rsi = v2965;

    // 0x14016dd76: mov rax, rcx
    rax = v2946;

    // 0x14016dd7c: mov rdi, rax
    rdi = v2987;

    // 0x14016dd7f: add rdi, r10
    rdi = v2969;

    // 0x14016ddb1: mov r11, r12
    r11 = v2673;

    // 0x14016ddb4: mov r12, rdi
    r12 = v2994;

    // 0x14016ddc1: mov rax, rdi
    rax = v2994;

    // 0x14016ddf3: mov r15, rdi
    r15 = v2994;

    // 0x14016de31: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x14016de38: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x14016de68: mov rax, rcx
    rax = v3369;

    // 0x14016de6b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2913;

    // 0x14016de98: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2847;

    // 0x14016dea0: add rax, rcx
    rax = v3445;

    // 0x14016dea3: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x14016deab: mov rcx, qword ptr [r11 + 0x88]
    rcx = v2058;

    // 0x14016deb9: mov rcx, qword ptr [r11 + 0xc0]
    rcx = v2390;

    // 0x14016dee0: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x14016deee: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x14016defc: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x14016df0a: mov rcx, qword ptr [r11 + 0x158]
    rcx = v2059;

    // 0x14016df3a: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x14016df41: mov rdx, rax
    rdx = v3600;

    // 0x14016df5b: add rcx, rsi
    rcx = v3632;

    // 0x14016df7a: mov rdx, rax
    rdx = v3600;

    // 0x14016df94: add rcx, rsi
    rcx = v3685;

    // 0x14016dfb9: mov rdx, rax
    rdx = v3600;

    // 0x14016dfd3: add rcx, rsi
    rcx = v3749;

    // 0x14016dff5: mov rdx, rax
    rdx = v3600;

    // 0x14016e00f: add rcx, rsi
    rcx = v3813;

    // 0x14016e031: mov rdx, rax
    rdx = v3600;

    // 0x14016e04b: add rcx, rsi
    rcx = v3877;

    // 0x14016e06d: mov rdx, rax
    rdx = v3600;

    // 0x14016e087: add rcx, rsi
    rcx = v3941;

    // 0x14016e0a5: mov rcx, rax
    rcx = v3600;

    // 0x14016e0b8: mov rsi, rdi
    rsi = v3443;

    // 0x14016e0c2: add r11, rdx
    r11 = v3996;

    // 0x14016e0d6: mov rcx, rax
    rcx = v3600;

    // 0x14016e0f0: add r10, rdx
    r10 = v4056;

    // 0x14016e117: mov r12, rsi
    r12 = v3990;

    // 0x14016e11a: add rdi, rcx
    rdi = v4099;

    // 0x14016e127: mov rsi, r14
    rsi = v3959;

    // 0x14016e12a: xor rsi, rdx
    rsi = v4121;

    // 0x14016e131: mov rcx, rsi
    rcx = v4132;

    // 0x14016e138: mov rax, rsi
    rax = v4132;

    // 0x14016e14c: mov r9, r14
    r9 = v3959;

    // 0x14016e14f: xor r9, r8
    r9 = v4161;

    // 0x14016e156: mov rcx, r9
    rcx = v4172;

    // 0x14016e15d: mov rbx, r9
    rbx = v4172;

    // 0x14016e18f: mov r8, r14
    r8 = v3959;

    // 0x14016e192: xor r8, rsi
    r8 = v4240;

    // 0x14016e199: mov rcx, r8
    rcx = v4251;

    // 0x14016e1a0: mov r9, r8
    r9 = v4251;

    // 0x14016e1cb: mov r9, r14
    r9 = v3959;

    // 0x14016e1d2: xor r9, r8
    r9 = v4307;

    // 0x14016e1d9: mov rcx, r9
    rcx = v4329;

    // 0x14016e1e0: mov rbx, r9
    rbx = v4329;

    // 0x14016e213: mov r8, r14
    r8 = v3959;

    // 0x14016e216: xor r8, rsi
    r8 = v4401;

    // 0x14016e21d: mov rcx, r8
    rcx = v4412;

    // 0x14016e224: mov r9, r8
    r9 = v4412;

    // 0x14016e25b: mov r13, qword ptr [rbp - 0x30]
    r13 = v2862;

    // 0x14016e25f: mov r8, r13
    r8 = v4491;

    // 0x14016e262: xor r8, rax
    r8 = v4489;

    // 0x14016e269: mov rcx, r8
    rcx = v4502;

    // 0x14016e270: mov rdx, r8
    rdx = v4502;

    // 0x14016e287: mov rbx, r13
    rbx = v4491;

    // 0x14016e28a: xor rbx, r9
    rbx = v4538;

    // 0x14016e291: mov rcx, rbx
    rcx = v4549;

    // 0x14016e298: mov r8, rbx
    r8 = v4549;

    // 0x14016e29f: shr r8, cl
    r8 = v4564;

    // 0x14016e2ba: mov r9, r13
    r9 = v4491;

    // 0x14016e2bd: xor r9, rax
    r9 = v4600;

    // 0x14016e2c4: mov rcx, r9
    rcx = v4611;

    // 0x14016e2cb: mov rbx, r9
    rbx = v4611;

    // 0x14016e2f9: mov r15, qword ptr [rbp - 0x28]
    r15 = v2805;

    // 0x14016e2fd: mov r14, r12
    r14 = v4111;

    // 0x14016e30d: sub rax, rsi
    rax = v4687;

    // 0x14016e32a: mov r9, r13
    r9 = v4491;

    // 0x14016e32d: xor r9, r8
    r9 = v4718;

    // 0x14016e334: mov rcx, r9
    rcx = v4729;

    // 0x14016e33b: mov r12, r9
    r12 = v4729;

    // 0x14016e3a2: xor r13, r10
    r13 = v4836;

    // 0x14016e3a9: mov rcx, r13
    rcx = v4845;

    // 0x14016e3b0: mov rdi, r13
    rdi = v4845;

    // 0x14016e3c4: mov rcx, rdi
    rcx = v4885;

    // 0x14016e3c7: sub rcx, rsi
    rcx = v4892;

    // 0x14016e3ca: sub rcx, rax
    rcx = v4894;

    // 0x14016e3e0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3307;

    // 0x14016e3e4: lea r13, [rsi + rcx]
    r13 = v4929;

    // 0x14016e3e8: add rax, r13
    rax = v4931;

    // 0x14016e3fc: add rcx, r10
    rcx = v4943;

    // 0x14016e409: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2805;

    // 0x14016e414: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3320;

    // 0x14016e418: sub rsi, rax
    rsi = t1;

    // 0x14016e425: add r10, rsi
    r10 = t2;

    // 0x14016e442: or rsi, r14
    rsi = v5025;

    // 0x14016e445: imul r10, rsi
    r10 = v4994;

    // 0x14016e449: add rbx, r10
    rbx = t3;

    // 0x14016e44c: mov r12, qword ptr [rbp - 0x58]
    r12 = v3080;

    // 0x14016e459: mov rax, qword ptr [rbp - 0x78]
    rax = v3430;

    // 0x14016e45d: mov r10, qword ptr [rbp - 0x48]
    r10 = v3959;

    // 0x14016e461: sub rax, r10
    rax = v5075;

    // 0x14016e464: mov r8, r14
    r8 = v4922;

    // 0x14016e467: or r8, r15
    r8 = v4680;

    // 0x14016e46e: add rax, r10
    rax = v5077;

    // 0x14016e476: mov rax, qword ptr [rbp - 0x80]
    rax = v3457;

    // 0x14016e47a: sub rax, r9
    rax = v5119;

    // 0x14016e481: add rax, r9
    rax = v4817;

    // 0x14016e489: mov rax, qword ptr [rbp - 0x88]
    rax = v3470;

    // 0x14016e490: mov r9, qword ptr [rbp - 0x50]
    r9 = v3895;

    // 0x14016e494: sub rax, r9
    rax = v5152;

    // 0x14016e49b: add rax, r9
    rax = v5154;

    // 0x14016e4b0: mov rax, qword ptr [rbp - 0x98]
    rax = v3509;

    // 0x14016e4b7: sub rax, r9
    rax = v5191;

    // 0x14016e4bf: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3496;

    // 0x14016e4c6: sbb r11, r10
    r11 = v5203;

    // 0x14016e4c9: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2847;

    // 0x14016e4d2: or rbx, r14
    rbx = v4922;

    // 0x14016e4dd: add rbx, r9
    rbx = v5189;

    // 0x14016e4f3: mov r9, qword ptr [rbp - 0x30]
    r9 = v2862;

    // 0x14016e4f7: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3369;

    // 0x14016e501: imul r9, rsi
    r9 = v5281;

    // 0x14016e510: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3522;

    // 0x14016e517: mov rax, qword ptr [rbp - 0x40]
    rax = v4802;

    // 0x14016e51b: sub rsi, rax
    rsi = v5312;

    // 0x14016e522: add rsi, rax
    rsi = v5314;

    // 0x14016e52d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3535;

    // 0x14016e534: mov rax, qword ptr [rbp - 0x68]
    rax = v3767;

    // 0x14016e538: sub rsi, rax
    rsi = v5347;

    // 0x14016e53f: add rsi, rax
    rsi = v5349;

    // 0x14016e54a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3548;

    // 0x14016e551: mov rax, qword ptr [rbp - 0x90]
    rax = v3703;

    // 0x14016e558: sub rsi, rax
    rsi = v5382;

    // 0x14016e55f: add rsi, rax
    rsi = v5384;

    // 0x14016e56a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3561;

    // 0x14016e571: mov rax, qword ptr [rbp - 0x60]
    rax = v3831;

    // 0x14016e575: sub rsi, rax
    rsi = v5417;

    // 0x14016e57c: add rsi, rax
    rsi = v5419;

    // 0x14016e58b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4821;

    // 0x14016e58f: sub rdi, rsi
    rdi = v5452;

    // 0x14016e5a3: add rax, rsi
    rax = v5460;

    // 0x14016e5da: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3483;

    // 0x14016e612: add rdx, r15
    rdx = v5576;

    // 0x14016e619: add rax, rsi
    rax = v5535;

    // 0x14016e61c: add rax, rdx
    rax = v5590;

    // 0x14016e636: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5514;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5545;

    // 0x14038d65a: mov rsp, r12
    rsp = v5051;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t4;
    zmm0 = t5;
    zmm0 = t6;
    zmm0 = t7;
    zmm0 = t8;

    // 0x14038d691: mov r12, rsp
    r12 = v6439;

    // 0x141b3372c: mov rbp, rsp
    rbp = v6531;

    // 0x141b33736: mov rax, qword ptr [r12]
    rax = v6471;

    // 0x141b33741: mov rax, qword ptr [r12 + 8]
    rax = v5043;

    // 0x141b3374a: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v6492;

    // 0x141b33771: mov r9, rdx
    r9 = v6607;

    // 0x141b337a8: mov rdi, rdx
    rdi = v6671;

    // 0x141b337bc: mov rax, rdx
    rax = v6688;

    // 0x141b337cf: or rdi, r9
    rdi = v6673;

    // 0x141b337d2: imul rcx, rdi
    rcx = v6708;

    // 0x141b337d6: mov rbx, rdi
    rbx = v6716;

    // 0x141b337df: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141b33816: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141b3383d: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141b33888: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141b338c1: mov rdi, rdx
    rdi = v6688;

    // 0x141b338d4: imul r8, rbx
    r8 = v6954;

    // 0x141b338f9: mov rdi, rdx
    rdi = v6688;

    // 0x141b3390c: imul r8, rbx
    r8 = v7016;

    // 0x141b33931: mov rdi, rdx
    rdi = v6688;

    // 0x141b33944: imul r8, rbx
    r8 = v7078;

    // 0x141b33969: mov rsi, rdx
    rsi = v6688;

    // 0x141b3397c: imul rdi, rbx
    rdi = v7140;

    // 0x141b339a1: mov rsi, rdx
    rsi = v6688;

    // 0x141b339b4: imul rdi, rbx
    rdi = v7202;

    // 0x141b339d9: mov rsi, rdx
    rsi = v6688;

    // 0x141b339f0: imul rdi, rbx
    rdi = v7275;

    // 0x141b33a29: imul rdi, rbx
    rdi = v7346;

    // 0x141b33a37: mov r10, qword ptr [rbp - 0x48]
    r10 = v6803;

    // 0x141b33a3b: mov r9, r10
    r9 = v7360;

    // 0x141b33a3e: xor r9, r8
    r9 = v7358;

    // 0x141b33a45: mov rcx, r9
    rcx = v7371;

    // 0x141b33a4c: mov rax, r9
    rax = v7371;

    // 0x141b33a6d: mov r9, r10
    r9 = v7360;

    // 0x141b33a70: xor r9, r8
    r9 = v7427;

    // 0x141b33a77: mov rcx, r9
    rcx = v7438;

    // 0x141b33a7e: mov rdi, r9
    rdi = v7438;

    // 0x141b33a92: mov rdx, rax
    rdx = v7423;

    // 0x141b33a9f: mov r9, r10
    r9 = v7360;

    // 0x141b33aa2: mov rax, r10
    rax = v7360;

    // 0x141b33aa5: xor r9, r8
    r9 = v7487;

    // 0x141b33aac: mov rcx, r9
    rcx = v7500;

    // 0x141b33ab3: mov r10, r9
    r10 = v7500;

    // 0x141b33af3: mov r12, rbx
    r12 = v7576;

    // 0x141b33af6: sub r12, r15
    r12 = v7589;

    // 0x141b33afb: or r8, rcx
    r8 = v7531;

    // 0x141b33b0c: mov r9, rax
    r9 = v7491;

    // 0x141b33b0f: xor r9, r8
    r9 = v7615;

    // 0x141b33b16: mov rcx, r9
    rcx = v7626;

    // 0x141b33b1d: mov r10, r9
    r10 = v7626;

    // 0x141b33b48: mov rcx, rax
    rcx = v7687;

    // 0x141b33b4b: mov rdx, rax
    rdx = v7687;

    // 0x141b33b4e: imul rcx, r12
    rcx = v7591;

    // 0x141b33b6e: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6868;

    // 0x141b33b86: mov rdi, r11
    rdi = v6652;

    // 0x141b33b89: sub rdi, r15
    rdi = v7745;

    // 0x141b33b96: sub rsi, r15
    rsi = v7763;

    // 0x141b33b99: mov r8, rsi
    r8 = v7765;

    // 0x141b33b9f: mov r9, r8
    r9 = v7775;

    // 0x141b33ba2: imul r9, rax
    r9 = v7783;

    // 0x141b33bb9: add rcx, r15
    rcx = v7698;

    // 0x141b33bc7: add rcx, r10
    rcx = v7823;

    // 0x141b33bca: sub r8, r10
    r8 = v7831;

    // 0x141b33bf7: add rcx, r15
    rcx = v7884;

    // 0x141b33bfa: imul r12, rdx
    r12 = v7901;

    // 0x141b33c04: imul rdi, rax
    rdi = v7929;

    // 0x141b33c34: mov rcx, rbx
    rcx = v7576;

    // 0x141b33c37: mov r10, r11
    r10 = v6652;

    // 0x141b33c4e: imul r8, rdx
    r8 = v8014;

    // 0x141b33c52: mov r12, rdx
    r12 = v7696;

    // 0x141b33c55: mov r15, qword ptr [rbp - 0x30]
    r15 = v6688;

    // 0x141b33c65: imul rdi, rax
    rdi = v8032;

    // 0x141b33ca7: imul r8, rdx
    r8 = v8113;

    // 0x141b33cb7: imul rdi, rax
    rdi = v8127;

    // 0x141b33cf9: imul r8, rdx
    r8 = v8208;

    // 0x141b33d09: imul rdi, rax
    rdi = v8222;

    // 0x141b33d3c: imul r8, rdx
    r8 = v8286;

    // 0x141b33d4c: mov rdx, rax
    rdx = v7719;

    // 0x141b33d4f: imul rdi, rax
    rdi = v8300;

    // 0x141b33d60: mov rax, qword ptr [rbp - 0x38]
    rax = v6764;

    // 0x141b33d84: imul rcx, r12
    rcx = v8368;

    // 0x141b33d94: imul rdi, rdx
    rdi = v8388;

    // 0x141b33da9: mov rax, qword ptr [rbp - 0x98]
    rax = v6881;

    // 0x141b33db3: mov r9, qword ptr [rbp - 0x80]
    r9 = v6777;

    // 0x141b33db7: mov rsi, r9
    rsi = v8446;

    // 0x141b33dda: imul rdi, r12
    rdi = v8477;

    // 0x141b33de5: mov r13, r11
    r13 = v8489;

    // 0x141b33deb: mov rcx, r13
    rcx = v8493;

    // 0x141b33df4: imul rcx, rdx
    rcx = v8503;

    // 0x141b33e44: mov rdx, qword ptr [rbp - 8]
    rdx = v6727;

    // 0x141b33e48: imul rdi, rdx
    rdi = v8555;

    // 0x141b33e6d: mov rax, r11
    rax = v8489;

    // 0x141b33e80: imul r8, rdx
    r8 = v8657;

    // 0x141b33e84: mov r9, rdx
    r9 = v8601;

    // 0x141b33eb5: imul rdx, r12
    rdx = v8711;

    // 0x141b33ebd: mov r11, r13
    r11 = v8493;

    // 0x141b33ec3: mov rcx, r11
    rcx = v8736;

    // 0x141b33ec6: mov r15, qword ptr [rbp - 0x28]
    r15 = v8324;

    // 0x141b33eca: imul rcx, r15
    rcx = v8744;

    // 0x141b33efa: mov rax, qword ptr [rbp - 0x10]
    rax = v6639;

    // 0x141b33f02: add rdx, r8
    rdx = v8803;

    // 0x141b33f09: sub r11, r8
    r11 = v8811;

    // 0x141b33f1d: mov rdx, r10
    rdx = v7994;

    // 0x141b33f43: imul rcx, r12
    rcx = v8892;

    // 0x141b33f50: mov rcx, r13
    rcx = v8929;

    // 0x141b33f53: imul rcx, r15
    rcx = v8945;

    // 0x141b33f71: add rbx, rsi
    rbx = v8969;

    // 0x141b33f78: sub r13, rsi
    r13 = v8977;

    // 0x141b33f88: mov r12, qword ptr [rbp - 0x30]
    r12 = v6688;

    // 0x141b33f8c: mov rcx, r12
    rcx = v9025;

    // 0x141b33f9f: imul rdx, r9
    rdx = v9039;

    // 0x141b33fad: mov rax, qword ptr [rbp - 0x18]
    rax = v6607;

    // 0x141b33fb9: mov r15, qword ptr [rbp - 0x70]
    r15 = v6566;

    // 0x141b33fbd: mov eax, r15d
    rax = t9;

    // 0x141b33fc0: and eax, 0x15df2392
    rax = t10;

    // 0x141b33fc5: add eax, eax
    rax = t11;

    // 0x141b33fcc: lea ebx, [r15 + rcx]
    rbx = t12;

    // 0x141b33fd6: and ebx, r10d
    rbx = t13;

    // 0x141b33fd9: neg eax
    rax = t14;

    // 0x141b33fdb: lea r9d, [r15 + rax]
    r9 = t15;

    // 0x141b33fdf: add r9d, 0x35df2392
    r9 = t16;

    // 0x141b33fe6: and r9d, r10d
    r9 = t17;

    // 0x141b33fe9: mov rdx, r15
    rdx = v9088;

    // 0x141b33fec: shr rdx, 0x1e
    rdx = t18;

    // 0x141b33ff0: mov rsi, r15
    rsi = v9088;

    // 0x141b33ff3: shr rsi, 0x1d
    rsi = t19;

    // 0x141b33ff7: and esi, 0x223ca413
    rsi = t20;

    // 0x141b34001: setb dil
    rdi = t21;

    // 0x141b3400a: seta al
    rax = t22;

    // 0x141b3400d: add edx, edi
    rdx = t23;

    // 0x141b34014: add ecx, edx
    rcx = t24;

    // 0x141b34016: mov ebx, ecx
    rbx = t24;

    // 0x141b34018: sub ecx, esi
    rcx = t25;

    // 0x141b3401a: sub ecx, eax
    rcx = t26;

    // 0x141b3401c: mov r8d, ecx
    r8 = t26;

    // 0x141b3401f: shl rcx, 0x1e
    rcx = t27;

    // 0x141b34023: or r9, rcx
    r9 = t28;

    // 0x141b34026: and ebx, r10d
    rbx = t29;

    // 0x141b34029: and r8d, r10d
    r8 = t30;

    // 0x141b3402c: mov r10, r15
    r10 = v9088;

    // 0x141b3402f: shr r10, 0x3c
    r10 = t31;

    // 0x141b34033: shr r15, 0x3b
    r15 = t32;

    // 0x141b34037: and r15b, 2
    r15 = t33;

    // 0x141b34041: sete dl
    rdx = t34;

    // 0x141b34044: and dil, dl
    rdi = t35;

    // 0x141b3404e: setb dl
    rdx = t36;

    // 0x141b34051: or dl, dil
    rdx = t37;

    // 0x141b34057: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8825;

    // 0x141b3405b: mov rdi, qword ptr [r11 + rdi]
    rdi = v8609;

    // 0x141b34063: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8989;

    // 0x141b34067: mov r8, qword ptr [r13 + rdi]
    r8 = v8609;

    // 0x141b3406c: seta dil
    rdi = t38;

    // 0x141b34070: add esi, eax
    rsi = t39;

    // 0x141b34072: neg esi
    rsi = t40;

    // 0x141b3407a: sete sil
    rsi = t41;

    // 0x141b3407e: and al, sil
    rax = t42;

    // 0x141b34081: or al, dil
    rax = t43;

    // 0x141b34084: or al, r15b
    rax = t44;

    // 0x141b34087: add dl, r10b
    rdx = t45;

    // 0x141b3408a: sub dl, al
    rdx = t46;

    // 0x141b3408c: inc dl
    rdx = t47;

    // 0x141b3408e: movzx eax, dl
    rax = t48;

    // 0x141b34091: shl rax, 0x3c
    rax = t49;

    // 0x141b3409f: mov r15, r9
    r15 = v9263;

    // 0x141b340a2: and r15, rcx
    r15 = t50;

    // 0x141b340a5: or r15, rax
    r15 = t51;

    // 0x141b340cc: mov rcx, rax
    rcx = v9503;

    // 0x141b340cf: mov r13, qword ptr [rbp - 0x28]
    r13 = v8324;

    // 0x141b340d3: imul rcx, r13
    rcx = v9511;

    // 0x141b34101: mov r10, qword ptr [rbp - 0x10]
    r10 = v6639;

    // 0x141b34109: sub rax, rsi
    rax = v9562;

    // 0x141b3410c: add rdi, rsi
    rdi = v9570;

    // 0x141b34114: add rdi, rax
    rdi = v9592;

    // 0x141b34145: mov r12, qword ptr [rbp - 0x50]
    r12 = v8020;

    // 0x141b34149: imul rsi, r12
    rsi = v9651;

    // 0x141b3415a: mov rbx, r14
    rbx = v6579;

    // 0x141b34184: mov r9, rcx
    r9 = v9720;

    // 0x141b34191: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6803;

    // 0x141b34195: xor rsi, rax
    rsi = v9730;

    // 0x141b3419c: mov rcx, rsi
    rcx = v9741;

    // 0x141b341a3: mov rdi, rsi
    rdi = v9741;

    // 0x141b341b1: mov r14, r10
    r14 = v9578;

    // 0x141b341b4: add r9, rdx
    r9 = v9728;

    // 0x141b341dd: mov r10, r8
    r10 = v9369;

    // 0x141b341e0: mov rsi, r8
    rsi = v9369;

    // 0x141b341ea: mov rcx, rsi
    rcx = v9836;

    // 0x141b341f1: mov rdx, rsi
    rdx = v9836;

    // 0x141b34208: mov r9, r10
    r9 = v9825;

    // 0x141b34212: mov rcx, r9
    rcx = v9883;

    // 0x141b34219: mov rsi, r9
    rsi = v9883;

    // 0x141b3423b: mov r8, r10
    r8 = v9825;

    // 0x141b34249: mov rcx, r8
    rcx = v9956;

    // 0x141b34250: mov r9, r8
    r9 = v9956;

    // 0x141b3428b: mov r8, r10
    r8 = v9825;

    // 0x141b34295: mov rcx, r8
    rcx = v10039;

    // 0x141b3429c: mov r9, r8
    r9 = v10039;

    // 0x141b342c6: mov r8, rsi
    r8 = v10109;

    // 0x141b342d3: mov r11, qword ptr [rbp - 0x38]
    r11 = v6764;

    // 0x141b342d7: mov rsi, r11
    rsi = v10115;

    // 0x141b342da: xor rsi, rdx
    rsi = v10113;

    // 0x141b342e1: mov rcx, rsi
    rcx = v10126;

    // 0x141b342e8: mov rdi, rsi
    rdi = v10126;

    // 0x141b342f5: mov r12, r8
    r12 = v10155;

    // 0x141b3430d: mov r8, r11
    r8 = v10115;

    // 0x141b34310: xor r8, rdx
    r8 = v10186;

    // 0x141b34317: mov rcx, r8
    rcx = v10197;

    // 0x141b3431e: mov rsi, r8
    rsi = v10197;

    // 0x141b34349: mov r9, r11
    r9 = v10115;

    // 0x141b3434c: xor r9, r8
    r9 = v10253;

    // 0x141b34353: mov rcx, r9
    rcx = v10264;

    // 0x141b3435a: mov rdi, r9
    rdi = v10264;

    // 0x141b34378: mov r9, r11
    r9 = v10115;

    // 0x141b3437b: xor r9, r8
    r9 = v10311;

    // 0x141b34382: mov rcx, r9
    rcx = v10322;

    // 0x141b34389: mov r10, r9
    r10 = v10322;

    // 0x141b343ba: imul rax, r12
    rax = v9815;

    // 0x141b343c0: mov r12, rbx
    r12 = v9674;

    // 0x141b343ca: mov r10, r13
    r10 = v9513;

    // 0x141b343e1: imul r8, rdi
    r8 = v10435;

    // 0x141b343f9: mov rdi, r11
    rdi = v10115;

    // 0x141b343fc: xor rdi, rdx
    rdi = v10463;

    // 0x141b34403: mov rcx, rdi
    rcx = v10474;

    // 0x141b3440a: mov r9, rdi
    r9 = v10474;

    // 0x141b3441e: mov r11, qword ptr [rbp - 0x58]
    r11 = v9059;

    // 0x141b3444a: add rbx, r8
    rbx = v10543;

    // 0x141b34457: mov r10, qword ptr [rbp - 8]
    r10 = v9354;

    // 0x141b3445b: mov rax, r10
    rax = v10583;

    // 0x141b34465: mov rcx, rax
    rcx = v10594;

    // 0x141b3446c: mov rdx, rax
    rdx = v10594;

    // 0x141b34483: mov r9, r10
    r9 = v10583;

    // 0x141b3448d: mov rcx, r9
    rcx = v10641;

    // 0x141b34494: mov rax, r9
    rax = v10641;

    // 0x141b344b6: mov r8, r10
    r8 = v10583;

    // 0x141b344c0: mov rcx, r8
    rcx = v10703;

    // 0x141b344c7: mov r9, r8
    r9 = v10703;

    // 0x141b344f5: mov r8, r14
    r8 = v9774;

    // 0x141b3452a: mov r8, r10
    r8 = v10583;

    // 0x141b34534: mov rcx, r8
    rcx = v10833;

    // 0x141b3453b: mov r9, r8
    r9 = v10833;

    // 0x141b3456d: mov r8, r10
    r8 = v10583;

    // 0x141b34577: mov rcx, r8
    rcx = v10910;

    // 0x141b3457e: mov r10, r8
    r10 = v10910;

    // 0x141b345a0: mov rax, r10
    rax = v10970;

    // 0x141b345a6: sub rax, r14
    rax = v10990;

    // 0x141b345b3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6790;

    // 0x141b345b7: mov r9, rdi
    r9 = v11008;

    // 0x141b345ba: xor r9, r8
    r9 = t52;

    // 0x141b345bd: imul r9, r8
    r9 = t53;

    // 0x141b345c1: mov rcx, r9
    rcx = v11019;

    // 0x141b345c4: shr rcx, 0x3c
    rcx = t54;

    // 0x141b345c8: mov rdx, r9
    rdx = v11019;

    // 0x141b345cb: shr rdx, 0x20
    rdx = t55;

    // 0x141b345cf: shr rdx, cl
    rdx = t56;

    // 0x141b345df: xor rdx, r9
    rdx = t57;

    // 0x141b345e2: imul rdx, r8
    rdx = t58;

    // 0x141b345f0: mov r8, rdi
    r8 = v11008;

    // 0x141b345f3: xor r8, rax
    r8 = t59;

    // 0x141b345f6: imul r8, rax
    r8 = t60;

    // 0x141b345fa: mov rcx, r8
    rcx = v11080;

    // 0x141b345fd: shr rcx, 0x3c
    rcx = t61;

    // 0x141b34601: mov r9, r8
    r9 = v11080;

    // 0x141b34604: shr r9, 0x20
    r9 = t62;

    // 0x141b34608: shr r9, cl
    r9 = t63;

    // 0x141b3460b: xor r9, r8
    r9 = t64;

    // 0x141b3460e: imul r9, rax
    r9 = t65;

    // 0x141b34612: xor r9, rdx
    r9 = t66;

    // 0x141b3461f: xor rax, r9
    rax = t67;

    // 0x141b3462c: mov r11, rdi
    r11 = v11008;

    // 0x141b3462f: xor r11, r9
    r11 = t68;

    // 0x141b34632: imul r11, r9
    r11 = t69;

    // 0x141b34636: mov rcx, r11
    rcx = v11147;

    // 0x141b34639: shr rcx, 0x3c
    rcx = t70;

    // 0x141b3463d: mov r8, r11
    r8 = v11147;

    // 0x141b34640: shr r8, 0x20
    r8 = t71;

    // 0x141b34644: shr r8, cl
    r8 = t72;

    // 0x141b34647: xor r8, r11
    r8 = t73;

    // 0x141b3464a: imul r8, r9
    r8 = t74;

    // 0x141b3464e: xor r8, rdx
    r8 = t75;

    // 0x141b3465b: mov r11, rdi
    r11 = v11008;

    // 0x141b3465e: xor r11, r9
    r11 = t76;

    // 0x141b34661: imul r11, r9
    r11 = t77;

    // 0x141b34665: mov rcx, r11
    rcx = v11205;

    // 0x141b34668: shr rcx, 0x3c
    rcx = t78;

    // 0x141b3466c: mov r15, r11
    r15 = v11205;

    // 0x141b3466f: shr r15, 0x20
    r15 = t79;

    // 0x141b34673: shr r15, cl
    r15 = t80;

    // 0x141b34680: xor rcx, r8
    rcx = t81;

    // 0x141b34683: or rcx, rax
    rcx = t82;

    // 0x141b34686: xor r15, r11
    r15 = t83;

    // 0x141b34689: imul r15, r9
    r15 = t84;

    // 0x141b3468d: xor r15, rdx
    r15 = t85;

    // 0x141b3469a: xor r8, r15
    r8 = t86;

    // 0x141b346a1: mov r10, qword ptr [rbp - 0x18]
    r10 = v6607;

    // 0x141b346a8: mov r12, qword ptr [rbp - 0x88]
    r12 = v9674;

    // 0x141b346b6: add rax, rbx
    rax = v10573;

    // 0x141b346d2: or r8, rcx
    r8 = t87;

    // 0x141b346da: sete cl
    rcx = t88;

    // 0x141b346e0: mov r8, rcx
    r8 = v11342;

    // 0x141b346ed: mov r15, rdi
    r15 = v11008;

    // 0x141b346f0: xor r15, r11
    r15 = t89;

    // 0x141b346f3: imul r15, r11
    r15 = t90;

    // 0x141b346f7: mov rcx, r15
    rcx = v11362;

    // 0x141b346fa: shr rcx, 0x3c
    rcx = t91;

    // 0x141b346fe: mov rdi, r15
    rdi = v11362;

    // 0x141b34701: shr rdi, 0x20
    rdi = t92;

    // 0x141b34705: shr rdi, cl
    rdi = t93;

    // 0x141b34708: xor rdi, r15
    rdi = t94;

    // 0x141b3470b: imul rdi, r11
    rdi = t95;

    // 0x141b3470f: xor rdi, rdx
    rdi = t96;

    // 0x141b34716: mov rcx, rdi
    rcx = v11402;

    // 0x141b34719: sub rcx, rbx
    rcx = t97;

    // 0x141b3471c: sub rcx, r14
    rcx = v11422;

    // 0x141b3471f: sub rcx, rsi
    rcx = v11430;

    // 0x141b34722: sub rcx, r9
    rcx = v11438;

    // 0x141b3472f: add rdx, rcx
    rdx = t98;

    // 0x141b34739: add rax, r9
    rax = v11464;

    // 0x141b34754: add rcx, rdx
    rcx = v11482;

    // 0x141b34764: mov r11, qword ptr [rbp - 0xd8]
    r11 = v8523;

    // 0x141b3476b: mov rax, r11
    rax = v11541;

    // 0x141b34771: mov rdi, r13
    rdi = v10518;

    // 0x141b34774: or rdi, qword ptr [rbp - 0x20]
    rdi = v10415;

    // 0x141b34778: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6842;

    // 0x141b3477f: sub rax, rcx
    rax = v11545;

    // 0x141b34782: mov r13, qword ptr [rbp - 0x30]
    r13 = v10155;

    // 0x141b3478a: add rax, rcx
    rax = v11561;

    // 0x141b3478d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6566;

    // 0x141b34791: sub rdx, rax
    rdx = v11585;

    // 0x141b34794: mov rsi, rdi
    rsi = v11554;

    // 0x141b3479b: imul rsi, rdx
    rsi = v11587;

    // 0x141b347a7: mov r10, qword ptr [rbp - 8]
    r10 = v9354;

    // 0x141b347ae: add rax, rsi
    rax = v11608;

    // 0x141b347b1: sub rdx, rsi
    rdx = t99;

    // 0x141b347b4: sub r10, rax
    r10 = t100;

    // 0x141b347b7: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10789;

    // 0x141b347bf: sub rdx, r10
    rdx = v11645;

    // 0x141b347c2: add r10, rax
    r10 = v11637;

    // 0x141b347c5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11314;

    // 0x141b347c9: or rcx, r8
    rcx = v11349;

    // 0x141b347d0: mov rax, qword ptr [rbp - 0x38]
    rax = v10941;

    // 0x141b347d4: or rax, rcx
    rax = v11685;

    // 0x141b347db: mov r8, rax
    r8 = v11705;

    // 0x141b347e5: add r10, rdx
    r10 = v11675;

    // 0x141b347f1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6803;

    // 0x141b347f5: mov rax, rsi
    rax = v11754;

    // 0x141b347fb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9825;

    // 0x141b347ff: sub rdx, rax
    rdx = v11765;

    // 0x141b34802: imul rdx, r13
    rdx = v11767;

    // 0x141b34806: add rdx, rax
    rdx = v11775;

    // 0x141b34809: mov rax, qword ptr [rbp - 0xb0]
    rax = v6745;

    // 0x141b34810: sub rax, rdx
    rax = t101;

    // 0x141b34813: mov r9, rax
    r9 = v11789;

    // 0x141b34816: imul r9, rdi
    r9 = v11797;

    // 0x141b3481a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9466;

    // 0x141b34821: sub rcx, rdx
    rcx = t102;

    // 0x141b34824: sub rcx, r9
    rcx = t103;

    // 0x141b34827: sub rax, r9
    rax = t104;

    // 0x141b3482a: add r9, rdx
    r9 = t105;

    // 0x141b34831: sub rax, rcx
    rax = v11821;

    // 0x141b34834: add r9, rcx
    r9 = v11829;

    // 0x141b3483b: add r9, rax
    r9 = v11849;

    // 0x141b3483e: mov rax, rsi
    rax = v11754;

    // 0x141b34841: mov rdx, rsi
    rdx = v11754;

    // 0x141b34862: or rsi, rdi
    rsi = v11909;

    // 0x141b348c8: or rsi, r14
    rsi = v12084;

    // 0x141b348cb: mov rcx, r11
    rcx = v11541;

    // 0x141b348e5: sub r11, rsi
    r11 = v12149;

    // 0x141b348e8: add r11, rcx
    r11 = v12156;

    // 0x141b348ef: add r11, rsi
    r11 = v12100;

    // 0x141b348f2: mov rax, qword ptr [rbp - 8]
    rax = v9354;

    // 0x141b348f6: mov rdi, rax
    rdi = v12191;

    // 0x141b3491f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6790;

    // 0x141b34923: sub rsi, r11
    rsi = v12254;

    // 0x141b34926: mov r14, rsi
    r14 = v12256;

    // 0x141b34929: imul r14, qword ptr [rbp - 0x20]
    r14 = v12264;

    // 0x141b3495d: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9604;

    // 0x141b34961: mov r13, qword ptr [rbp - 0x60]
    r13 = v9776;

    // 0x141b34993: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6448;

    // 0x141b3499a: mov rax, qword ptr [rbp - 0x18]
    rax = v11505;

    // 0x141b349c3: add r11, r14
    r11 = v12266;

    // 0x141b349c6: sub rdx, r11
    rdx = t106;

    // 0x141b349c9: add rdx, rax
    rdx = v12489;

    // 0x141b349cc: sub rsi, r14
    rsi = t107;

    // 0x141b349cf: mov r12, qword ptr [rbp - 0x28]
    r12 = v10789;

    // 0x141b349d7: sub rsi, rdx
    rsi = v12505;

    // 0x141b349da: add rdx, r11
    rdx = v12481;

    // 0x141b349dd: mov r15, qword ptr [rbp - 0xc0]
    r15 = v11705;

    // 0x141b349e8: add rdx, rsi
    rdx = v12527;

    // 0x141b349fc: mov r10, qword ptr [rbp - 0x88]
    r10 = v9674;

    // 0x141b34a06: mov r11, qword ptr [rbp - 0x48]
    r11 = v6803;

    // 0x141b34a0a: mov rdx, r11
    rdx = v12571;

    // 0x141b34a1d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v10155;

    // 0x141b34a21: mov rdx, rbx
    rdx = v12593;

    // 0x141b34a24: mov r14, qword ptr [rbp - 0x20]
    r14 = v11554;

    // 0x141b34a28: or rdx, r14
    rdx = v12595;

    // 0x141b34a2b: imul rdx, rax
    rdx = v12585;

    // 0x141b34a2f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8582;

    // 0x141b34a3c: mov rdi, rsi
    rdi = v12620;

    // 0x141b34a56: sub rax, rsi
    rax = v12640;

    // 0x141b34a59: add rdx, rsi
    rdx = v12648;

    // 0x141b34a6d: add rcx, rax
    rcx = v12686;

    // 0x141b34a77: mov rcx, qword ptr [rbp - 8]
    rcx = v9354;

    // 0x141b34a7b: sub rcx, qword ptr [rbp - 0xa8]
    rcx = v12709;

    // 0x141b34a82: mov rax, rbx
    rax = v12593;

    // 0x141b34a85: imul rcx, rbx
    rcx = v12711;

    // 0x141b34a97: imul rcx, rbx
    rcx = v12736;

    // 0x141b34aa5: imul rdx, rbx
    rdx = v12742;

    // 0x141b34aa9: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6829;

    // 0x141b34ab0: mov rdi, r11
    rdi = v12571;

    // 0x141b34ab3: sub rsi, r11
    rsi = v12748;

    // 0x141b34ab6: imul rax, rsi
    rax = v12752;

    // 0x141b34aba: add rdi, rax
    rdi = v12760;

    // 0x141b34abd: mov r8, qword ptr [rbp - 0xf8]
    r8 = v6907;

    // 0x141b34ac4: sub r8, rdi
    r8 = t108;

    // 0x141b34ac7: imul r8, r14
    r8 = v12774;

    // 0x141b34acb: add rax, r8
    rax = t109;

    // 0x141b34ace: sub rsi, rax
    rsi = t110;

    // 0x141b34ad1: mov rax, qword ptr [rbp - 0x70]
    rax = v6566;

    // 0x141b34ad5: sub rax, rdi
    rax = t111;

    // 0x141b34ad8: sub rax, r8
    rax = t112;

    // 0x141b34adb: add r8, rdi
    r8 = t113;

    // 0x141b34ae2: sub rsi, rax
    rsi = v12794;

    // 0x141b34ae5: add r8, rax
    r8 = v12820;

    // 0x141b34aec: add r8, rsi
    r8 = v12840;

    // 0x141b34b00: mov rsi, r10
    rsi = v12562;

    // 0x141b34b1d: or rsi, qword ptr [rbp - 0x110]
    rsi = v6671;

    // 0x141b34b24: mov r10, qword ptr [rbp - 0x100]
    r10 = v6894;

    // 0x141b34b2b: mov r8d, r10d
    r8 = t114;

    // 0x141b34b2e: mov r9, qword ptr [rbp - 0x90]
    r9 = v6842;

    // 0x141b34b35: sub r9, r8
    r9 = t115;

    // 0x141b34b38: mov r11, qword ptr [rbp - 0x10]
    r11 = v11685;

    // 0x141b34b3c: or rsi, r11
    rsi = v12904;

    // 0x141b34b3f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10941;

    // 0x141b34b43: or rsi, rbx
    rsi = v12928;

    // 0x141b34b46: imul r9, rsi
    r9 = v12918;

    // 0x141b34b4a: add r9, r8
    r9 = t116;

    // 0x141b34b54: mov r9, qword ptr [rbp - 0x108]
    r9 = v6855;

    // 0x141b34b78: imul r8, rsi
    r8 = v12979;

    // 0x141b34b86: mov eax, dword ptr [rbp - 0xb0]
    rax = t117;

    // 0x141b34b8c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6868;

    // 0x141b34b93: sub r8, rax
    r8 = t118;

    // 0x141b34b96: imul r8, rsi
    r8 = v13025;

    // 0x141b34b9a: add r8, rax
    r8 = t119;

    // 0x141b34ba4: mov rax, qword ptr [rbp - 0x78]
    rax = v6790;

    // 0x141b34ba8: mov r8, qword ptr [rbp - 0x98]
    r8 = v6881;

    // 0x141b34baf: sub r8, rax
    r8 = t120;

    // 0x141b34bb2: imul r8, rsi
    r8 = v13060;

    // 0x141b34bb6: add r8, rax
    r8 = t121;

    // 0x141b34bc0: mov r9, qword ptr [rbp - 8]
    r9 = v12721;

    // 0x141b34bc4: add r9, qword ptr [rbp - 0xa8]
    r9 = v13091;

    // 0x141b34bcb: mov r8, r10
    r8 = v12911;

    // 0x141b34bce: sub r8, r9
    r8 = t122;

    // 0x141b34bde: imul rsi, r14
    rsi = v13113;

    // 0x141b34be2: imul r14, r8
    r14 = v13103;

    // 0x141b34be6: add r9, r14
    r9 = t123;

    // 0x141b34be9: sub r8, r14
    r8 = t124;

    // 0x141b34bec: mov rax, qword ptr [rbp - 0x40]
    rax = v9825;

    // 0x141b34bf0: sub rax, r9
    rax = t125;

    // 0x141b34bf7: sub r8, rax
    r8 = v13137;

    // 0x141b34bfe: add rax, r9
    rax = v13129;

    // 0x141b34c01: add rax, r8
    rax = v13171;

    // 0x141b34c0b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6553;

    // 0x141b34c12: mov rax, qword ptr [rbp - 0x58]
    rax = v10970;

    // 0x141b34c1c: mov r9, rax
    r9 = v13202;

    // 0x141b34c3d: add rdi, rax
    rdi = v13232;

    // 0x141b34c51: add rax, qword ptr [rbp - 0x50]
    rax = t126;

    // 0x141b34c5d: mov r9, qword ptr [rbp - 0x80]
    r9 = v6777;

    // 0x141b34c71: add rdi, rax
    rdi = v13289;

    // 0x141b34c8f: sub rdx, rax
    rdx = v13316;

    // 0x141b34ca3: sub rdx, rdi
    rdx = v13338;

    // 0x141b34cbd: add rcx, rax
    rcx = v13390;

    // 0x141b34cc0: add rcx, rdi
    rcx = v13398;

    // 0x141b34cc3: add rcx, r8
    rcx = v13406;

    // 0x141b34cd7: mov r12, r13
    r12 = v12410;

    // 0x141b34ce1: pop rbp
    rbp = v5632;

    // 0x14046e036: mov rsp, r12
    rsp = v13440;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11729;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11861;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12541;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12690;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12852;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12948;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13001;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13037;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13072;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13179;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046e046: ret
    rsp = 0x7fff001ff0e0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t127;
    *(uint8_t*)0x7fff001fee4e = t128;
    *(uint8_t*)0x7fff001fee4d = t129;
    *(uint8_t*)0x7fff001fee4c = t130;
    *(uint8_t*)0x7fff001fee4b = t131;
    *(uint8_t*)0x7fff001fee4a = t132;
    *(uint8_t*)0x7fff001fee49 = t133;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t134;
    *(uint8_t*)0x7fff001fee76 = t135;
    *(uint8_t*)0x7fff001fee75 = t136;
    *(uint8_t*)0x7fff001fee74 = t137;
    *(uint8_t*)0x7fff001fee73 = t138;
    *(uint8_t*)0x7fff001fee72 = t139;
    *(uint8_t*)0x7fff001fee71 = t140;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t141;
    *(uint8_t*)0x7fff001fee96 = t142;
    *(uint8_t*)0x7fff001fee95 = t143;
    *(uint8_t*)0x7fff001fee94 = t144;
    *(uint8_t*)0x7fff001fee93 = t145;
    *(uint8_t*)0x7fff001fee92 = t146;
    *(uint8_t*)0x7fff001fee91 = t147;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t148;
    *(uint8_t*)0x7fff001feece = t149;
    *(uint8_t*)0x7fff001feecd = t150;
    *(uint8_t*)0x7fff001feecc = t151;
    *(uint8_t*)0x7fff001feecb = t152;
    *(uint8_t*)0x7fff001feeca = t153;
    *(uint8_t*)0x7fff001feec9 = t154;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t155;
    *(uint8_t*)0x7fff001fee26 = t156;
    *(uint8_t*)0x7fff001fee25 = t157;
    *(uint8_t*)0x7fff001fee24 = t158;
    *(uint8_t*)0x7fff001fee23 = t159;
    *(uint8_t*)0x7fff001fee22 = t160;
    *(uint8_t*)0x7fff001fee21 = t161;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t162;
    *(uint8_t*)0x7fff001fef2e = t163;
    *(uint8_t*)0x7fff001fef2d = t164;
    *(uint8_t*)0x7fff001fef2c = t165;
    *(uint8_t*)0x7fff001fef2b = t166;
    *(uint8_t*)0x7fff001fef2a = t167;
    *(uint8_t*)0x7fff001fef29 = t168;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t169;
    *(uint8_t*)0x7fff001fef3e = t170;
    *(uint8_t*)0x7fff001fef3d = t171;
    *(uint8_t*)0x7fff001fef3c = t172;
    *(uint8_t*)0x7fff001fef3b = t173;
    *(uint8_t*)0x7fff001fef3a = t174;
    *(uint8_t*)0x7fff001fef39 = t175;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t176;
    *(uint8_t*)0x7fff001fef46 = t177;
    *(uint8_t*)0x7fff001fef45 = t178;
    *(uint8_t*)0x7fff001fef44 = t179;
    *(uint8_t*)0x7fff001fef43 = t180;
    *(uint8_t*)0x7fff001fef42 = t181;
    *(uint8_t*)0x7fff001fef41 = t182;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t183;
    *(uint8_t*)0x7fff001fef66 = t184;
    *(uint8_t*)0x7fff001fef65 = t185;
    *(uint8_t*)0x7fff001fef64 = t186;
    *(uint8_t*)0x7fff001fef63 = t187;
    *(uint8_t*)0x7fff001fef62 = t188;
    *(uint8_t*)0x7fff001fef61 = t189;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t190;
    *(uint8_t*)0x7fff001fef96 = t191;
    *(uint8_t*)0x7fff001fef95 = t192;
    *(uint8_t*)0x7fff001fef94 = t193;
    *(uint8_t*)0x7fff001fef93 = t194;
    *(uint8_t*)0x7fff001fef92 = t195;
    *(uint8_t*)0x7fff001fef91 = t196;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t197;
    *(uint8_t*)0x7fff001fef9e = t198;
    *(uint8_t*)0x7fff001fef9d = t199;
    *(uint8_t*)0x7fff001fef9c = t200;
    *(uint8_t*)0x7fff001fef9b = t201;
    *(uint8_t*)0x7fff001fef9a = t202;
    *(uint8_t*)0x7fff001fef99 = t203;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t204;
    *(uint8_t*)0x7fff001fefb6 = t205;
    *(uint8_t*)0x7fff001fefb5 = t206;
    *(uint8_t*)0x7fff001fefb4 = t207;
    *(uint8_t*)0x7fff001fefb3 = t208;
    *(uint8_t*)0x7fff001fefb2 = t209;
    *(uint8_t*)0x7fff001fefb1 = t210;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140428259: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427594a9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427594ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14016dca1: push rbp
    *(uint8_t*)0x7fff001fee37 = t183;
    *(uint8_t*)0x7fff001fee36 = t184;
    *(uint8_t*)0x7fff001fee35 = t185;
    *(uint8_t*)0x7fff001fee34 = t186;
    *(uint8_t*)0x7fff001fee33 = t187;
    *(uint8_t*)0x7fff001fee32 = t188;
    *(uint8_t*)0x7fff001fee31 = t189;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14016dcb4: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x14016dcd7: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc3744bab5460138d;

    // 0x14016dcea: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc3744bab5460138e;

    // 0x14016dcf3: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2847;

    // 0x14016dd33: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2913;

    // 0x14016dd44: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2862;

    // 0x14016ddd0: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14016ddd7: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x11df717f;

    // 0x14016de11: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14016de1d: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14016de2e: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x38d5ccfd;

    // 0x14016de34: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3307;

    // 0x14016de3c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t211;
    *(uint8_t*)0x7fff001fedc6 = t212;
    *(uint8_t*)0x7fff001fedc5 = t213;
    *(uint8_t*)0x7fff001fedc4 = t214;
    *(uint8_t*)0x7fff001fedc3 = t215;
    *(uint8_t*)0x7fff001fedc2 = t216;
    *(uint8_t*)0x7fff001fedc1 = t217;
    *(uint64_t*)0x7fff001fedc0 = v3320;

    // 0x14016de61: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xfe;
    *(uint8_t*)0x7fff001fed7e = 0x35;
    *(uint8_t*)0x7fff001fed7d = 0x73;
    *(uint8_t*)0x7fff001fed7c = 0x3f;
    *(uint8_t*)0x7fff001fed7b = 0x51;
    *(uint8_t*)0x7fff001fed7a = 0xdf;
    *(uint8_t*)0x7fff001fed79 = 0x71;
    *(uint64_t*)0x7fff001fed78 = v3369;

    // 0x14016de8c: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v3080;

    // 0x14016de94: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3430;

    // 0x14016dea7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t218;
    *(uint8_t*)0x7fff001fedb6 = t219;
    *(uint8_t*)0x7fff001fedb5 = t220;
    *(uint8_t*)0x7fff001fedb4 = t221;
    *(uint8_t*)0x7fff001fedb3 = t222;
    *(uint8_t*)0x7fff001fedb2 = t223;
    *(uint8_t*)0x7fff001fedb1 = t224;
    *(uint64_t*)0x7fff001fedb0 = v3457;

    // 0x14016deb2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t225;
    *(uint8_t*)0x7fff001fedae = t226;
    *(uint8_t*)0x7fff001fedad = t227;
    *(uint8_t*)0x7fff001fedac = t228;
    *(uint8_t*)0x7fff001fedab = t229;
    *(uint8_t*)0x7fff001fedaa = t230;
    *(uint8_t*)0x7fff001feda9 = t231;
    *(uint64_t*)0x7fff001feda8 = v3470;

    // 0x14016dec0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3483;

    // 0x14016decb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3496;

    // 0x14016ded9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3509;

    // 0x14016dee7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t232;
    *(uint8_t*)0x7fff001fed8e = t233;
    *(uint8_t*)0x7fff001fed8d = t234;
    *(uint8_t*)0x7fff001fed8c = t235;
    *(uint8_t*)0x7fff001fed8b = t236;
    *(uint8_t*)0x7fff001fed8a = t237;
    *(uint8_t*)0x7fff001fed89 = t238;
    *(uint64_t*)0x7fff001fed88 = v3522;

    // 0x14016def5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t239;
    *(uint8_t*)0x7fff001fed86 = t240;
    *(uint8_t*)0x7fff001fed85 = t241;
    *(uint8_t*)0x7fff001fed84 = t242;
    *(uint8_t*)0x7fff001fed83 = t243;
    *(uint8_t*)0x7fff001fed82 = t244;
    *(uint8_t*)0x7fff001fed81 = t245;
    *(uint64_t*)0x7fff001fed80 = v3535;

    // 0x14016df03: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t246;
    *(uint8_t*)0x7fff001fed76 = t247;
    *(uint8_t*)0x7fff001fed75 = t248;
    *(uint8_t*)0x7fff001fed74 = t249;
    *(uint8_t*)0x7fff001fed73 = t250;
    *(uint8_t*)0x7fff001fed72 = t251;
    *(uint8_t*)0x7fff001fed71 = t252;
    *(uint64_t*)0x7fff001fed70 = v3548;

    // 0x14016df11: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t253;
    *(uint8_t*)0x7fff001fed6e = t254;
    *(uint8_t*)0x7fff001fed6d = t255;
    *(uint8_t*)0x7fff001fed6c = t256;
    *(uint8_t*)0x7fff001fed6b = t257;
    *(uint8_t*)0x7fff001fed6a = t258;
    *(uint8_t*)0x7fff001fed69 = t259;
    *(uint64_t*)0x7fff001fed68 = v3561;

    // 0x14016df22: mov qword ptr [rcx + rbx], rax
    *(uint64_t*)0x7fff001ff078 = v3449;

    // 0x14016dfa5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3703;

    // 0x14016dfe4: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3767;

    // 0x14016e020: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3831;

    // 0x14016e05c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3895;

    // 0x14016e0d2: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x14016e1ce: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3959;

    // 0x14016e244: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbf9cc11554183ff5;

    // 0x14016e35f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc45d2d42df46f44;

    // 0x14016e370: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4802;

    // 0x14016e390: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4821;

    // 0x14016e450: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v4955;

    // 0x14016e454: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t260;
    *(uint8_t*)0x7fff001fee4e = t261;
    *(uint8_t*)0x7fff001fee4d = t262;
    *(uint8_t*)0x7fff001fee4c = t263;
    *(uint8_t*)0x7fff001fee4b = t264;
    *(uint8_t*)0x7fff001fee4a = t265;
    *(uint8_t*)0x7fff001fee49 = t266;
    *(uint64_t*)0x7fff001fee48 = v5043;

    // 0x14016e471: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v5100;

    // 0x14016e484: mov qword ptr [r12 + 0x50], rax
    *(uint64_t*)0x7fff001fee90 = v5133;

    // 0x14016e49e: mov qword ptr [r12 + 0x88], rax
    *(uint64_t*)0x7fff001feec8 = v5168;

    // 0x14016e4e3: mov qword ptr [r12 + 0xe0], r11
    *(uint64_t*)0x7fff001fef20 = v5247;

    // 0x14016e4eb: mov qword ptr [r12 + 0xd8], rbx
    *(uint64_t*)0x7fff001fef18 = v5239;

    // 0x14016e508: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v5293;

    // 0x14016e525: mov qword ptr [r12 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v5328;

    // 0x14016e542: mov qword ptr [r12 + 0x120], rsi
    *(uint64_t*)0x7fff001fef60 = v5363;

    // 0x14016e562: mov qword ptr [r12 + 0x150], rsi
    *(uint64_t*)0x7fff001fef90 = v5398;

    // 0x14016e57f: mov qword ptr [r12 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v5433;

    // 0x14016e5a6: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5484;

    // 0x14016e5c8: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v5514;

    // 0x14016e5e4: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v5545;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v5636;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t267;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v2644;
    *(uint8_t*)0x7fff001ff096 = v2645;
    *(uint8_t*)0x7fff001ff095 = v2646;
    *(uint8_t*)0x7fff001ff094 = v2647;
    *(uint8_t*)0x7fff001ff093 = v2648;
    *(uint8_t*)0x7fff001ff092 = v2649;
    *(uint8_t*)0x7fff001ff091 = v2650;
    *(uint8_t*)0x7fff001ff090 = v2651;
    *(uint8_t*)0x7fff001ff08f = v2625;
    *(uint8_t*)0x7fff001ff08e = v2626;
    *(uint8_t*)0x7fff001ff08d = v2627;
    *(uint8_t*)0x7fff001ff08c = v2628;
    *(uint8_t*)0x7fff001ff08b = v2629;
    *(uint8_t*)0x7fff001ff08a = v2630;
    *(uint8_t*)0x7fff001ff089 = v2631;
    *(uint128_t*)0x7fff001ff088 = v5722;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t268;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2494;
    *(uint8_t*)0x7fff001ff026 = v2495;
    *(uint8_t*)0x7fff001ff025 = v2496;
    *(uint8_t*)0x7fff001ff024 = v2497;
    *(uint8_t*)0x7fff001ff023 = v2498;
    *(uint8_t*)0x7fff001ff022 = v2499;
    *(uint8_t*)0x7fff001ff021 = v2500;
    *(uint8_t*)0x7fff001ff020 = v2501;
    *(uint8_t*)0x7fff001ff01f = v2483;
    *(uint8_t*)0x7fff001ff01e = v2484;
    *(uint8_t*)0x7fff001ff01d = v2485;
    *(uint8_t*)0x7fff001ff01c = v2486;
    *(uint8_t*)0x7fff001ff01b = v2487;
    *(uint8_t*)0x7fff001ff01a = v2488;
    *(uint8_t*)0x7fff001ff019 = v2489;
    *(uint128_t*)0x7fff001ff018 = v5933;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t269;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2450;
    *(uint8_t*)0x7fff001ff006 = v2451;
    *(uint8_t*)0x7fff001ff005 = v2452;
    *(uint8_t*)0x7fff001ff004 = v2453;
    *(uint8_t*)0x7fff001ff003 = v2454;
    *(uint8_t*)0x7fff001ff002 = v2455;
    *(uint8_t*)0x7fff001ff001 = v2456;
    *(uint8_t*)0x7fff001fefff = v5256;
    *(uint8_t*)0x7fff001feffe = v5257;
    *(uint8_t*)0x7fff001feffd = v5258;
    *(uint8_t*)0x7fff001feffc = v5259;
    *(uint8_t*)0x7fff001feffb = v5260;
    *(uint8_t*)0x7fff001feffa = v5261;
    *(uint8_t*)0x7fff001feff9 = v5262;
    *(uint128_t*)0x7fff001feff8 = v5994;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x3d;
    *(uint128_t*)0x7fff001fefd8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x2;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t270;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2143;
    *(uint8_t*)0x7fff001fef56 = v2144;
    *(uint8_t*)0x7fff001fef55 = v2145;
    *(uint8_t*)0x7fff001fef54 = v2146;
    *(uint8_t*)0x7fff001fef53 = v2147;
    *(uint8_t*)0x7fff001fef52 = v2148;
    *(uint8_t*)0x7fff001fef51 = v2149;
    *(uint8_t*)0x7fff001fef4f = v2124;
    *(uint8_t*)0x7fff001fef4e = v2125;
    *(uint8_t*)0x7fff001fef4d = v2126;
    *(uint8_t*)0x7fff001fef4c = v2127;
    *(uint8_t*)0x7fff001fef4b = v2128;
    *(uint8_t*)0x7fff001fef4a = v2129;
    *(uint8_t*)0x7fff001fef49 = v2130;
    *(uint128_t*)0x7fff001fef48 = v6325;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t271;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v5065;
    *(uint8_t*)0x7fff001fef26 = v5066;
    *(uint8_t*)0x7fff001fef25 = v5067;
    *(uint8_t*)0x7fff001fef24 = v5068;
    *(uint8_t*)0x7fff001fef23 = v5069;
    *(uint8_t*)0x7fff001fef22 = v5070;
    *(uint8_t*)0x7fff001fef21 = v5071;
    *(uint8_t*)0x7fff001fef1f = v5054;
    *(uint8_t*)0x7fff001fef1e = v5055;
    *(uint8_t*)0x7fff001fef1d = v5056;
    *(uint8_t*)0x7fff001fef1c = v5057;
    *(uint8_t*)0x7fff001fef1b = v5058;
    *(uint8_t*)0x7fff001fef1a = v5059;
    *(uint8_t*)0x7fff001fef19 = v5060;
    *(uint128_t*)0x7fff001fef18 = v6416;

    // 0x14246a917: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef18 = v6471;

    // 0x14246a928: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff0b8 = v6492;

    // 0x141b3372b: push rbp
    *(uint8_t*)0x7fff001fef07 = t272;
    *(uint8_t*)0x7fff001fef06 = t273;
    *(uint8_t*)0x7fff001fef05 = t274;
    *(uint8_t*)0x7fff001fef04 = t275;
    *(uint8_t*)0x7fff001fef03 = t276;
    *(uint8_t*)0x7fff001fef02 = t277;
    *(uint8_t*)0x7fff001fef01 = t278;
    *(uint64_t*)0x7fff001fef00 = v5632;

    // 0x141b3373a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fee4f = 0xe2;
    *(uint8_t*)0x7fff001fee4e = 0x51;
    *(uint8_t*)0x7fff001fee4d = 0x4d;
    *(uint8_t*)0x7fff001fee4c = 0x86;
    *(uint8_t*)0x7fff001fee4b = 0x89;
    *(uint8_t*)0x7fff001fee4a = 0x7c;
    *(uint8_t*)0x7fff001fee49 = 0x3a;
    *(uint64_t*)0x7fff001fee48 = v6553;

    // 0x141b33746: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee97 = t279;
    *(uint8_t*)0x7fff001fee96 = t280;
    *(uint8_t*)0x7fff001fee95 = t281;
    *(uint8_t*)0x7fff001fee94 = t282;
    *(uint8_t*)0x7fff001fee93 = t283;
    *(uint8_t*)0x7fff001fee92 = t284;
    *(uint8_t*)0x7fff001fee91 = t285;
    *(uint64_t*)0x7fff001fee90 = v6566;

    // 0x141b3376b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8bb1e043106096f6;

    // 0x141b33774: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001feee8 = v6607;

    // 0x141b33784: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc07e60da5f020db6;

    // 0x141b3378a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001feef0 = v6639;

    // 0x141b337a2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc07e60da5f020db5;

    // 0x141b337ab: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6671;

    // 0x141b337e4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fee57 = t286;
    *(uint8_t*)0x7fff001fee56 = t287;
    *(uint8_t*)0x7fff001fee55 = t288;
    *(uint8_t*)0x7fff001fee54 = t289;
    *(uint8_t*)0x7fff001fee53 = t290;
    *(uint8_t*)0x7fff001fee52 = t291;
    *(uint8_t*)0x7fff001fee51 = t292;
    *(uint64_t*)0x7fff001fee50 = v6745;

    // 0x141b33806: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001feec8 = v6764;

    // 0x141b33812: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x3d;
    *(uint64_t*)0x7fff001fee80 = v6777;

    // 0x141b3381e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee8f = t293;
    *(uint8_t*)0x7fff001fee8e = t294;
    *(uint8_t*)0x7fff001fee8d = t295;
    *(uint8_t*)0x7fff001fee8c = t296;
    *(uint8_t*)0x7fff001fee8b = t297;
    *(uint8_t*)0x7fff001fee8a = t298;
    *(uint8_t*)0x7fff001fee89 = t299;
    *(uint64_t*)0x7fff001fee88 = v6790;

    // 0x141b3382a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6803;

    // 0x141b33836: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6816;

    // 0x141b33845: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fee17 = t300;
    *(uint8_t*)0x7fff001fee16 = t301;
    *(uint8_t*)0x7fff001fee15 = t302;
    *(uint8_t*)0x7fff001fee14 = t303;
    *(uint8_t*)0x7fff001fee13 = t304;
    *(uint8_t*)0x7fff001fee12 = t305;
    *(uint8_t*)0x7fff001fee11 = t306;
    *(uint64_t*)0x7fff001fee10 = v6829;

    // 0x141b33854: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6842;

    // 0x141b33863: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6855;

    // 0x141b33872: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v6868;

    // 0x141b33881: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v6881;

    // 0x141b33890: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fee07 = t307;
    *(uint8_t*)0x7fff001fee06 = t308;
    *(uint8_t*)0x7fff001fee05 = t309;
    *(uint8_t*)0x7fff001fee04 = t310;
    *(uint8_t*)0x7fff001fee03 = t311;
    *(uint8_t*)0x7fff001fee02 = t312;
    *(uint8_t*)0x7fff001fee01 = t313;
    *(uint64_t*)0x7fff001fee00 = v6894;

    // 0x141b3389f: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6907;

    // 0x141b338b0: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fede7 = t300;
    *(uint8_t*)0x7fff001fede6 = t301;
    *(uint8_t*)0x7fff001fede5 = t302;
    *(uint8_t*)0x7fff001fede4 = t303;
    *(uint8_t*)0x7fff001fede3 = t304;
    *(uint8_t*)0x7fff001fede2 = t305;
    *(uint8_t*)0x7fff001fede1 = t306;
    *(uint64_t*)0x7fff001fede0 = v6829;

    // 0x141b338e8: mov qword ptr [rdi + rsi], r15
    *(uint64_t*)0x7fff001fede0 = v6762;

    // 0x141b33920: mov qword ptr [rdi + rsi], r9
    *(uint64_t*)0x7fff001fede0 = v6816;

    // 0x141b33958: mov qword ptr [rdi + rsi], rcx
    *(uint64_t*)0x7fff001fede0 = v6760;

    // 0x141b33990: mov qword ptr [rsi + rcx], r13
    *(uint64_t*)0x7fff001fede0 = v6764;

    // 0x141b339c8: mov qword ptr [rsi + rcx], r10
    *(uint64_t*)0x7fff001fede0 = v6881;

    // 0x141b339dc: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001feed0 = v6688;

    // 0x141b339f4: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001feef8 = v6727;

    // 0x141b33a08: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001fede0 = v6842;

    // 0x141b33ad4: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001feee0 = v7485;

    // 0x141b33aec: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xef;
    *(uint64_t*)0x7fff001fee18 = v6448;

    // 0x141b33b3b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b33b5e: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x3117675dc5d69974;

    // 0x141b33b75: mov qword ptr [rdi + rsi], r13
    *(uint64_t*)0x7fff001fede0 = v7723;

    // 0x141b33bd2: movups xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x141b33d98: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001feed8 = v8324;

    // 0x141b33db0: mov dword ptr [rcx + rsi], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141b33dfc: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8523;

    // 0x141b33e3d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fee27 = 0x72;
    *(uint8_t*)0x7fff001fee26 = 0x97;
    *(uint8_t*)0x7fff001fee25 = 0x31;
    *(uint8_t*)0x7fff001fee24 = 0xb7;
    *(uint8_t*)0x7fff001fee23 = 0xb1;
    *(uint8_t*)0x7fff001fee22 = 0x19;
    *(uint8_t*)0x7fff001fee21 = 0x1d;
    *(uint64_t*)0x7fff001fee20 = v8582;

    // 0x141b33e59: mov qword ptr [rdi + rcx], r8
    *(uint64_t*)0x7fff001fede0 = v8574;

    // 0x141b33e94: mov qword ptr [rdx + r8], rcx
    *(uint64_t*)0x7fff001fede0 = v8609;

    // 0x141b33eb9: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001feeb0 = v8020;

    // 0x141b33f05: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001feec0 = v8825;

    // 0x141b33f19: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fee98 = v7994;

    // 0x141b33f74: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001feea0 = v8989;

    // 0x141b33fa9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001feea8 = v9059;

    // 0x141b33fbd: mov eax, r15d
    *(bytes<0>*)<sym> = t314;

    // 0x141b33fc0: and eax, 0x15df2392
    *(bytes<0>*)<sym> = t315;

    // 0x141b33fc5: add eax, eax
    *(bytes<0>*)<sym> = t316;

    // 0x141b33fcc: lea ebx, [r15 + rcx]
    *(bytes<0>*)<sym> = t317;

    // 0x141b33fd6: and ebx, r10d
    *(bytes<0>*)<sym> = t318;

    // 0x141b33fd9: neg eax
    *(bytes<0>*)<sym> = t319;

    // 0x141b33fdb: lea r9d, [r15 + rax]
    *(bytes<0>*)<sym> = t320;

    // 0x141b33fdf: add r9d, 0x35df2392
    *(bytes<0>*)<sym> = t321;

    // 0x141b33fe6: and r9d, r10d
    *(bytes<0>*)<sym> = t322;

    // 0x141b33ff7: and esi, 0x223ca413
    *(bytes<0>*)<sym> = t323;

    // 0x141b33fff: cmp ebx, ecx
    *(bytes<0>*)<sym> = t324;

    // 0x141b34007: cmp r9d, ebx
    *(bytes<0>*)<sym> = t325;

    // 0x141b3400d: add edx, edi
    *(bytes<0>*)<sym> = t326;

    // 0x141b34014: add ecx, edx
    *(bytes<0>*)<sym> = t327;

    // 0x141b34018: sub ecx, esi
    *(bytes<0>*)<sym> = t328;

    // 0x141b3401a: sub ecx, eax
    *(bytes<0>*)<sym> = t329;

    // 0x141b34026: and ebx, r10d
    *(bytes<0>*)<sym> = t330;

    // 0x141b34029: and r8d, r10d
    *(bytes<0>*)<sym> = t331;

    // 0x141b3403b: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t332;

    // 0x141b3404c: cmp ebx, edx
    *(bytes<0>*)<sym> = t333;

    // 0x141b34054: cmp r8d, ebx
    *(bytes<0>*)<sym> = t334;

    // 0x141b3405f: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001feef8 = v9354;

    // 0x141b34070: add esi, eax
    *(bytes<0>*)<sym> = t335;

    // 0x141b34072: neg esi
    *(bytes<0>*)<sym> = t336;

    // 0x141b34074: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t337;

    // 0x141b3408e: movzx eax, dl
    *(bytes<0>*)<sym> = t338;
    *(bytes<0>*)<sym> = t339;

    // 0x141b340a8: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fee3f = t340;
    *(uint8_t*)0x7fff001fee3e = t341;
    *(uint8_t*)0x7fff001fee3d = t342;
    *(uint8_t*)0x7fff001fee3c = t343;
    *(uint8_t*)0x7fff001fee3b = t344;
    *(uint8_t*)0x7fff001fee3a = t345;
    *(uint8_t*)0x7fff001fee39 = t346;
    *(uint64_t*)0x7fff001fee38 = v9466;

    // 0x141b34117: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fee9f = 0xf6;
    *(uint8_t*)0x7fff001fee9e = 0xae;
    *(uint8_t*)0x7fff001fee9d = 0x85;
    *(uint8_t*)0x7fff001fee9c = 0x22;
    *(uint8_t*)0x7fff001fee9b = 0x74;
    *(uint8_t*)0x7fff001fee9a = 0x5a;
    *(uint8_t*)0x7fff001fee99 = 0xb;
    *(uint64_t*)0x7fff001fee98 = v9604;

    // 0x141b341b7: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001feea7 = 0x58;
    *(uint8_t*)0x7fff001feea6 = 0xcb;
    *(uint8_t*)0x7fff001feea5 = 0xe1;
    *(uint8_t*)0x7fff001feea4 = 0xb;
    *(uint8_t*)0x7fff001feea3 = 0xe8;
    *(uint8_t*)0x7fff001feea2 = 0xfb;
    *(uint8_t*)0x7fff001feea1 = 0xc2;
    *(uint64_t*)0x7fff001feea0 = v9776;

    // 0x141b3423e: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001feec7 = 0x9d;
    *(uint8_t*)0x7fff001feec6 = 0xcb;
    *(uint8_t*)0x7fff001feec5 = 0xf8;
    *(uint8_t*)0x7fff001feec4 = 0x68;
    *(uint8_t*)0x7fff001feec3 = 0xf1;
    *(uint8_t*)0x7fff001feec2 = 0x37;
    *(uint8_t*)0x7fff001feec1 = 0x4f;
    *(uint64_t*)0x7fff001feec0 = v9825;

    // 0x141b342f8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v10155;

    // 0x141b343c3: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fee7f = 0x77;
    *(uint8_t*)0x7fff001fee7e = 0x6b;
    *(uint8_t*)0x7fff001fee7d = 0x8f;
    *(uint8_t*)0x7fff001fee7c = 0xa;
    *(uint8_t*)0x7fff001fee7b = 0x43;
    *(uint8_t*)0x7fff001fee7a = 0x62;
    *(uint8_t*)0x7fff001fee79 = 0x66;
    *(uint64_t*)0x7fff001fee78 = v9674;

    // 0x141b343d0: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001feee0 = v10415;

    // 0x141b34422: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001fede7 = t340;
    *(uint8_t*)0x7fff001fede6 = t341;
    *(uint8_t*)0x7fff001fede5 = t342;
    *(uint8_t*)0x7fff001fede4 = t343;
    *(uint8_t*)0x7fff001fede3 = t344;
    *(uint8_t*)0x7fff001fede2 = t345;
    *(uint8_t*)0x7fff001fede1 = t346;
    *(uint64_t*)0x7fff001fede0 = v9466;

    // 0x141b3450f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v10789;

    // 0x141b3455c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd23fd6621ed2c866;

    // 0x141b3458e: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10941;

    // 0x141b3459c: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feeaf = 0xf8;
    *(uint8_t*)0x7fff001feeae = 0xff;
    *(uint8_t*)0x7fff001feead = 0x14;
    *(uint8_t*)0x7fff001feeac = 0x77;
    *(uint8_t*)0x7fff001feeab = 0x54;
    *(uint8_t*)0x7fff001feeaa = 0x41;
    *(uint8_t*)0x7fff001feea9 = 0x1c;
    *(uint64_t*)0x7fff001feea8 = v10970;

    // 0x141b346ca: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001feef0 = v11314;

    // 0x141b34712: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001feeb7 = t347;
    *(uint8_t*)0x7fff001feeb6 = t348;
    *(uint8_t*)0x7fff001feeb5 = t349;
    *(uint8_t*)0x7fff001feeb4 = t350;
    *(uint8_t*)0x7fff001feeb3 = t351;
    *(uint8_t*)0x7fff001feeb2 = t352;
    *(uint8_t*)0x7fff001feeb1 = t353;
    *(uint64_t*)0x7fff001feeb0 = v11402;

    // 0x141b34749: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v11349;

    // 0x141b34757: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x2a;
    *(uint8_t*)0x7fff001feeed = 0x7c;
    *(uint8_t*)0x7fff001feeec = 0xe3;
    *(uint8_t*)0x7fff001feeeb = 0xda;
    *(uint8_t*)0x7fff001feeea = 0x89;
    *(uint8_t*)0x7fff001feee9 = 0x7e;
    *(uint64_t*)0x7fff001feee8 = v11505;

    // 0x141b34797: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v11554;

    // 0x141b347cc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v11685;

    // 0x141b347de: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v11705;

    // 0x141b34880: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141b34893: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141b3489e: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x1fffff;

    // 0x141b348ae: cmp eax, edi
    *(bytes<0>*)<sym> = 0x1fffff;

    // 0x141b3494e: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141b34965: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001fede7 = 0x58;
    *(uint8_t*)0x7fff001fede6 = 0xcb;
    *(uint8_t*)0x7fff001fede5 = 0xe1;
    *(uint8_t*)0x7fff001fede4 = 0xb;
    *(uint8_t*)0x7fff001fede3 = 0xe8;
    *(uint8_t*)0x7fff001fede2 = 0xfb;
    *(uint8_t*)0x7fff001fede1 = 0xc2;
    *(uint64_t*)0x7fff001fede0 = v12329;

    // 0x141b3497c: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x37300000;

    // 0x141b34988: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xc8d00000;

    // 0x141b34990: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x40000;

    // 0x141b3499e: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x2a;
    *(uint8_t*)0x7fff001fef1d = 0x7c;
    *(uint8_t*)0x7fff001fef1c = 0xe3;
    *(uint8_t*)0x7fff001fef1b = 0xda;
    *(uint8_t*)0x7fff001fef1a = 0x89;
    *(uint8_t*)0x7fff001fef19 = 0x7e;
    *(uint64_t*)0x7fff001fef18 = v12412;

    // 0x141b349a2: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fef27 = t354;
    *(uint8_t*)0x7fff001fef26 = t355;
    *(uint8_t*)0x7fff001fef25 = t356;
    *(uint8_t*)0x7fff001fef24 = t357;
    *(uint8_t*)0x7fff001fef23 = t358;
    *(uint8_t*)0x7fff001fef22 = t359;
    *(uint8_t*)0x7fff001fef21 = t360;
    *(uint64_t*)0x7fff001fef20 = v11729;

    // 0x141b349a9: mov qword ptr [r13 + 0x30], r9
    *(uint8_t*)0x7fff001fef4f = t361;
    *(uint8_t*)0x7fff001fef4e = t362;
    *(uint8_t*)0x7fff001fef4d = t363;
    *(uint8_t*)0x7fff001fef4c = t364;
    *(uint8_t*)0x7fff001fef4b = t365;
    *(uint8_t*)0x7fff001fef4a = t366;
    *(uint8_t*)0x7fff001fef49 = t367;
    *(uint64_t*)0x7fff001fef48 = v11861;

    // 0x141b349eb: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001ff007 = t368;
    *(uint8_t*)0x7fff001ff006 = t369;
    *(uint8_t*)0x7fff001ff005 = t370;
    *(uint8_t*)0x7fff001ff004 = t371;
    *(uint8_t*)0x7fff001ff003 = t372;
    *(uint8_t*)0x7fff001ff002 = t373;
    *(uint8_t*)0x7fff001ff001 = t374;
    *(uint64_t*)0x7fff001ff000 = v12541;

    // 0x141b34a70: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v12690;

    // 0x141b34a89: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001feeff = 0x9d;
    *(uint8_t*)0x7fff001feefe = 0xcb;
    *(uint8_t*)0x7fff001feefd = 0xf8;
    *(uint8_t*)0x7fff001feefc = 0x68;
    *(uint8_t*)0x7fff001feefb = 0xf1;
    *(uint8_t*)0x7fff001feefa = 0x37;
    *(uint8_t*)0x7fff001feef9 = 0x4f;
    *(uint64_t*)0x7fff001feef8 = v12721;

    // 0x141b34aef: mov qword ptr [r13 + 0x100], r8
    *(uint8_t*)0x7fff001ff01f = t375;
    *(uint8_t*)0x7fff001ff01e = t376;
    *(uint8_t*)0x7fff001ff01d = t377;
    *(uint8_t*)0x7fff001ff01c = t378;
    *(uint8_t*)0x7fff001ff01b = t379;
    *(uint8_t*)0x7fff001ff01a = t380;
    *(uint8_t*)0x7fff001ff019 = t381;
    *(uint64_t*)0x7fff001ff018 = v12852;

    // 0x141b34b2b: mov r8d, r10d
    *(bytes<0>*)<sym> = t382;

    // 0x141b34b4d: mov qword ptr [r13 + 0x120], r9
    *(uint8_t*)0x7fff001ff03f = t383;
    *(uint8_t*)0x7fff001ff03e = t384;
    *(uint8_t*)0x7fff001ff03d = t385;
    *(uint8_t*)0x7fff001ff03c = t386;
    *(uint8_t*)0x7fff001ff03b = t387;
    *(uint8_t*)0x7fff001ff03a = t388;
    *(uint8_t*)0x7fff001ff039 = t389;
    *(uint64_t*)0x7fff001ff038 = v12948;

    // 0x141b34b7f: mov qword ptr [r13 + 0x128], r9
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v13001;

    // 0x141b34b86: mov eax, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t390;

    // 0x141b34b9d: mov qword ptr [r13 + 0x150], r8
    *(uint8_t*)0x7fff001ff06f = t391;
    *(uint8_t*)0x7fff001ff06e = t392;
    *(uint8_t*)0x7fff001ff06d = t393;
    *(uint8_t*)0x7fff001ff06c = t394;
    *(uint8_t*)0x7fff001ff06b = t395;
    *(uint8_t*)0x7fff001ff06a = t396;
    *(uint8_t*)0x7fff001ff069 = t397;
    *(uint64_t*)0x7fff001ff068 = v13037;

    // 0x141b34bb9: mov qword ptr [r13 + 0x158], r8
    *(uint8_t*)0x7fff001ff077 = t398;
    *(uint8_t*)0x7fff001ff076 = t399;
    *(uint8_t*)0x7fff001ff075 = t400;
    *(uint8_t*)0x7fff001ff074 = t401;
    *(uint8_t*)0x7fff001ff073 = t402;
    *(uint8_t*)0x7fff001ff072 = t403;
    *(uint8_t*)0x7fff001ff071 = t404;
    *(uint64_t*)0x7fff001ff070 = v13072;

    // 0x141b34c04: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001ff08f = t405;
    *(uint8_t*)0x7fff001ff08e = t406;
    *(uint8_t*)0x7fff001ff08d = t407;
    *(uint8_t*)0x7fff001ff08c = t408;
    *(uint8_t*)0x7fff001ff08b = t409;
    *(uint8_t*)0x7fff001ff08a = t410;
    *(uint8_t*)0x7fff001ff089 = t411;
    *(uint64_t*)0x7fff001ff088 = v13179;

    // 0x141b34c40: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001ff0b7 = 0xca;
    *(uint8_t*)0x7fff001ff0b6 = 0x8c;
    *(uint8_t*)0x7fff001ff0b5 = 0x1b;
    *(uint8_t*)0x7fff001ff0b4 = 0x3b;
    *(uint8_t*)0x7fff001ff0b3 = 0xac;
    *(uint8_t*)0x7fff001ff0b2 = 0x65;
    *(uint8_t*)0x7fff001ff0b1 = 0xee;
    *(uint64_t*)0x7fff001ff0b0 = v13244;

    // 0x141b34c74: mov qword ptr [r13 + 0x1a0], rdi
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x1;
    *(uint8_t*)0x7fff001ff0bb = 0x40;
    *(uint8_t*)0x7fff001ff0ba = 0x3c;
    *(uint8_t*)0x7fff001ff0b9 = 0x12;
    *(uint64_t*)0x7fff001ff0b8 = v13297;

    // 0x14046e039: call 0x14038d18e
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x1;
    *(uint8_t*)0x7fff001fef13 = 0x40;
    *(uint8_t*)0x7fff001fef12 = 0x46;
    *(uint8_t*)0x7fff001fef11 = 0xe0;
    *(uint64_t*)0x7fff001fef10 = 0x14046e03e;
```

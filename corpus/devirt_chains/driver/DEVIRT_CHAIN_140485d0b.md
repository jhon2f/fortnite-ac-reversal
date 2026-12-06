# Devirtualized pseudocode — chain driver_140485d0b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140485d0b` |
| seed | `0x2afdf099a9e8c5e8` |
| insns_emulated | `4000` |
| expected_insns | `1730` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd7ffbe321590c710` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1568 |
| raw mem_writes | 6185 |
| stmts after lifting | 7753 |
| constant-only writes before fold | 6496 |
| constant-only writes after fold  | 6496 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 5603 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xd7ffbe321590b5d0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd7ffbe321590c712
```

## CSE common sub-expressions

```
    t1 = (v2987 - v2949)
    t2 = (v2999 - v2850)
    t3 = (v3026 + v3018)
    t4 = (v2850 + v3058)
    t5 = (v3082 + v3054)
    t6 = (v3280 - v2989)
    t7 = (v3282 + v3273)
    t8 = (v3298 + v3290)
    t9 = (v3310 - v2949)
   t10 = (v3320 - v3341)
   t11 = (v3356 + v3348)
   t12 = (v3780 - v3782)
   t13 = (v3784 + v3341)
   t14 = (v3800 + v3792)
   t15 = (v3802 + v3810)
   t16 = (v4496 - v4459)
   t17 = (v4498 - v4489)
   t18 = (v4514 + v4506)
   t19 = (v4528 + v4524)
   t20 = (v4556 + v4548)
   t21 = zext<?>(v5480)
   t22 = zext<?>(v5488)
   t23 = zext<?>(v5505)
   t24 = zext<?>(v5516)
   t25 = zext<?>(v5535)
   t26 = zext<?>(v5595)
   t27 = zext<?>(v5624)
   t28 = zext<?>(v5639)
   t29 = (v5647 >> 0x1f)
   t30 = concat(0x0, (((~(v5735) & ~(v5739)) == 1) ? 0x1 : 0x0))
   t31 = concat(0x0, (((~(v5886) & ~(v5890)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v5894)
   t33 = concat(0x0, (((~(v5913) & ~(v5917)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v5930)
   t35 = zext<?>(v5938)
   t36 = zext<?>(v5947)
   t37 = zext<?>(v5952)
   t38 = zext<?>(v5969)
   t39 = zext<?>(v5996)
   t40 = zext<?>(v5999)
   t41 = zext<?>(v6050)
   t42 = zext<?>(v6059)
   t43 = zext<?>(v6088)
   t44 = zext<?>(v6118)
   t45 = (v6146 << 0x1f)
   t46 = (v5640 | v6156)
   t47 = zext<?>(v6179)
   t48 = zext<?>(v6189)
   t49 = zext<?>(v6204)
   t50 = zext<?>(v6219)
   t51 = (v6234 >> 0x3e)
   t52 = concat(extract<63:8>(v6220), 0x0)
   t53 = concat(0x0, extract<7:0>(v6236))
   t54 = concat(0x800200, ((v6360 == 1) ? 0x1 : 0x0))
   t55 = concat(0x0, ((((~(v5735) & ~(v5739)) == 1) ? 0x1 : 0x0) & ((v6360 == 1) ? 0x1 : 0x0)))
   t56 = concat(0x800200, (((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0))
   t57 = concat(0x800200, ((((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0) | ((((~(v5735) & ~(v5739)) == 1) ? 0x1 : 0x0) & ((v6360 == 1) ? 0x1 : 0x0))))
   t58 = concat(0x0, (((~(v6392) & ~(v6396)) == 1) ? 0x1 : 0x0))
   t59 = concat(extract<63:8>(v6190), ((v6405 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v6409)
   t61 = concat(extract<63:8>(v6410), ((((~(v5913) & ~(v5917)) == 1) ? 0x1 : 0x0) & ((v6405 == 1) ? 0x1 : 0x0)))
   t62 = concat(extract<63:8>(v6410), (((((~(v5913) & ~(v5917)) == 1) ? 0x1 : 0x0) & ((v6405 == 1) ? 0x1 : 0x0)) | (((~(v6392) & ~(v6396)) == 1) ? 0x1 : 0x0)))
   t63 = zext<?>(v6438)
   t64 = zext<?>(v6441)
   t65 = concat(0x0, ((v6455 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v6461)
   t67 = concat(extract<63:8>(v5939), 0x0)
   t68 = concat(extract<63:8>(v6462), 0x0)
   t69 = zext<?>(v6476)
   t70 = concat(extract<63:8>(v6477), 0x0)
   t71 = concat(extract<63:8>(v6477), ((((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0) | ((((~(v5735) & ~(v5739)) == 1) ? 0x1 : 0x0) & ((v6360 == 1) ? 0x1 : 0x0))))
   t72 = concat(extract<63:8>(v6477), (((((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0) | ((((~(v5735) & ~(v5739)) == 1) ? 0x1 : 0x0) & ((v6360 == 1) ? 0x1 : 0x0))) - (((((~(v5913) & ~(v5917)) == 1) ? 0x1 : 0x0) & ((v6405 == 1) ? 0x1 : 0x0)) | (((~(v6392) & ~(v6396)) == 1) ? 0x1 : 0x0))))
   t73 = concat(extract<63:8>(v6510), ((((~(v5886) & ~(v5890)) == 1) ? 0x1 : 0x0) & ((v6455 == 1) ? 0x1 : 0x0)))
   t74 = concat(extract<63:8>(v6510), (((((~(v5886) & ~(v5890)) == 1) ? 0x1 : 0x0) & ((v6455 == 1) ? 0x1 : 0x0)) | (((~(v6428) & ~(v6432)) == 1) ? 0x1 : 0x0)))
   t75 = zext<?>(v6526)
   t76 = concat(extract<63:8>(v6563), 0x0)
   t77 = concat(0x0, ((((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0) | ((((~(v5735) & ~(v5739)) == 1) ? 0x1 : 0x0) & ((v6360 == 1) ? 0x1 : 0x0))))
   t78 = concat(0x0, (((((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0) | ((((~(v5735) & ~(v5739)) == 1) ? 0x1 : 0x0) & ((v6360 == 1) ? 0x1 : 0x0))) - (((((~(v5913) & ~(v5917)) == 1) ? 0x1 : 0x0) & ((v6405 == 1) ? 0x1 : 0x0)) | (((~(v6392) & ~(v6396)) == 1) ? 0x1 : 0x0))))
   t79 = concat(0x0, ((((((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0) | ((((~(v5735) & ~(v5739)) == 1) ? 0x1 : 0x0) & ((v6360 == 1) ? 0x1 : 0x0))) - (((((~(v5913) & ~(v5917)) == 1) ? 0x1 : 0x0) & ((v6405 == 1) ? 0x1 : 0x0)) | (((~(v6392) & ~(v6396)) == 1) ? 0x1 : 0x0))) + (((((~(v5886) & ~(v5890)) == 1) ? 0x1 : 0x0) & ((v6455 == 1) ? 0x1 : 0x0)) | (((~(v6428) & ~(v6432)) == 1) ? 0x1 : 0x0))))
   t80 = zext<?>(v6663)
   t81 = (v6664 << 0x3e)
   t82 = (v6163 & v6673)
   t83 = (v6675 - v6682)
   t84 = (v6684 + v6666)
   t85 = (v6892 - v6835)
   t86 = (v8039 ^ v8035)
   t87 = (v8041 * v8035)
   t88 = (v8052 >> 0x3c)
   t89 = (v8061 >> 0x20)
   t90 = (v8063 >> (zext<64>(extract<7:0>(v8054)) & 0x3f))
   t91 = (v8079 ^ v8077)
   t92 = (v8081 * v8077)
   t93 = (v8092 >> 0x3c)
   t94 = (v8101 >> 0x20)
   t95 = (v8103 >> (zext<64>(extract<7:0>(v8094)) & 0x3f))
   t96 = (v8070 ^ v8048)
   t97 = (v8117 * v8035)
   t98 = (v8110 ^ v8088)
   t99 = (v8128 * v8077)
  t100 = (v8135 ^ v8124)
  t101 = (v8146 ^ v8139)
  t102 = (v8157 ^ v8155)
  t103 = (v8159 * v8155)
  t104 = (v8170 >> 0x3c)
  t105 = (v8179 >> 0x20)
  t106 = (v8181 >> (zext<64>(extract<7:0>(v8172)) & 0x3f))
  t107 = (v8188 ^ v8166)
  t108 = (v8195 * v8155)
  t109 = (v8202 ^ v8124)
  t110 = (v8213 ^ v8206)
  t111 = (v8224 ^ v8222)
  t112 = (v8226 * v8222)
  t113 = (v8237 >> 0x3c)
  t114 = (v8246 >> 0x20)
  t115 = (v8248 >> (zext<64>(extract<7:0>(v8239)) & 0x3f))
  t116 = (v8215 | v8148)
  t117 = (v8255 ^ v8233)
  t118 = (v8269 * v8222)
  t119 = (v8276 ^ v8124)
  t120 = (v8287 ^ v8280)
  t121 = (v8289 | v8262)
  t122 = concat(0x0, ((v8327 == 1) ? 0x1 : 0x0))
  t123 = (v8037 ^ v8342)
  t124 = (v8344 * v8342)
  t125 = (v8355 >> 0x3c)
  t126 = (v8364 >> 0x20)
  t127 = (v8366 >> (zext<64>(extract<7:0>(v8357)) & 0x3f))
  t128 = (v8373 ^ v8351)
  t129 = (v8380 * v8342)
  t130 = (v8387 ^ v8124)
  t131 = (v8443 + v8435)
  t132 = (v8521 + v8523)
  t133 = (v8550 - v8548)
  t134 = -(v8548)
  t135 = (v8718 - v8711)
  t136 = (v8720 + v8728)
  t137 = (v8787 - v8783)
  t138 = (v8789 - v8711)
  t139 = (v8797 + v8728)
  t140 = (v8783 + v8711)
  t141 = (v8849 + v8841)
  t142 = (v9405 - v9407)
  t143 = zext<?>(v9455)
  t144 = zext<?>(v9736)
  t145 = zext<?>(v9771)
  t146 = (v9734 >> 0x1f)
  t147 = zext<?>(v9786)
  t148 = zext<?>(v9789)
  t149 = concat(0x0, (((~(v9813) & ~(v9817)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v9892)
  t151 = zext<?>(v10283)
  t152 = (v10273 << 0x1f)
  t153 = (v9772 | v10291)
  t154 = (v10305 >> 0x3e)
  t155 = concat(0x0, extract<7:0>(v10307))
  t156 = concat(extract<63:8>(v10291), (((~(v10331) & ~(v10335)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v10339)
  t158 = concat(extract<63:8>(v10340), ((v10353 == 1) ? 0x1 : 0x0))
  t159 = concat(0x0, ((((~(v9813) & ~(v9817)) == 1) ? 0x1 : 0x0) & ((v10353 == 1) ? 0x1 : 0x0)))
  t160 = concat(0x0, (((((~(v9813) & ~(v9817)) == 1) ? 0x1 : 0x0) & ((v10353 == 1) ? 0x1 : 0x0)) | (((~(v10331) & ~(v10335)) == 1) ? 0x1 : 0x0)))
  t161 = concat(0x0, ((((((~(v9813) & ~(v9817)) == 1) ? 0x1 : 0x0) & ((v10353 == 1) ? 0x1 : 0x0)) | (((~(v10331) & ~(v10335)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10307)))
  t162 = (v10298 & v10379)
  t163 = zext<?>(v10389)
  t164 = (v10390 << 0x3e)
  t165 = (v10381 | v10392)
  t166 = (v10406 * v10399)
  t167 = (v10408 - v10412)
  t168 = (v10428 * v10430)
  t169 = (v10432 - v10412)
  t170 = (v10501 + v10493)
  t171 = (v10574 >> 0x25)
  t172 = (0x10 + v10572)
  t173 = (v10583 & v10587)
  t174 = zext<?>(v10604)
  t175 = (v10605 << 0x25)
  t176 = (v10613 | v10589)
  t177 = (v10627 * v10620)
  t178 = (v10633 * v10620)
  t179 = (v10635 + v10585)
  t180 = (v10679 + v10629)
  t181 = (v10725 & v10587)
  t182 = (v10715 & v10587)
  t183 = (v10430 >> 0x25)
  t184 = zext<?>(v10757)
  t185 = zext<?>(v10773)
  t186 = zext<?>(v10797)
  t187 = (v10798 << 0x25)
  t188 = (v10829 - v10813)
  t189 = (v10859 + v10813)
  t190 = (v11199 * v11201)
  t191 = (v11349 * v11347)
  t192 = (v11351 + v11203)
  t193 = (v11343 * v11197)
  t194 = (v11367 * v11201)
  t195 = (v11369 + v11363)
  t196 = (v11434 + v11426)
  t197 = (v11201 * v11347)
  t198 = (v11454 + v11450)
  t199 = (v11706 + v8391)
  t200 = (v11750 + v11742)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2050)
  t209 = extract<55:48>(v2050)
  t210 = extract<47:40>(v2050)
  t211 = extract<39:32>(v2050)
  t212 = extract<31:24>(v2050)
  t213 = extract<23:16>(v2050)
  t214 = extract<15:8>(v2050)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2058)
  t223 = extract<55:48>(v2058)
  t224 = extract<47:40>(v2058)
  t225 = extract<39:32>(v2058)
  t226 = extract<31:24>(v2058)
  t227 = extract<23:16>(v2058)
  t228 = extract<15:8>(v2058)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2403)
  t265 = extract<55:48>(v2403)
  t266 = extract<47:40>(v2403)
  t267 = extract<39:32>(v2403)
  t268 = extract<31:24>(v2403)
  t269 = extract<23:16>(v2403)
  t270 = extract<15:8>(v2403)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v2999)
  t286 = extract<55:48>(v2999)
  t287 = extract<47:40>(v2999)
  t288 = extract<39:32>(v2999)
  t289 = extract<31:24>(v2999)
  t290 = extract<23:16>(v2999)
  t291 = extract<15:8>(v2999)
  t292 = extract<63:56>(v3058)
  t293 = extract<55:48>(v3058)
  t294 = extract<47:40>(v3058)
  t295 = extract<39:32>(v3058)
  t296 = extract<31:24>(v3058)
  t297 = extract<23:16>(v3058)
  t298 = extract<15:8>(v3058)
  t299 = extract<63:56>(v2949)
  t300 = extract<55:48>(v2949)
  t301 = extract<47:40>(v2949)
  t302 = extract<39:32>(v2949)
  t303 = extract<31:24>(v2949)
  t304 = extract<23:16>(v2949)
  t305 = extract<15:8>(v2949)
  t306 = extract<63:56>(v3111)
  t307 = extract<55:48>(v3111)
  t308 = extract<47:40>(v3111)
  t309 = extract<39:32>(v3111)
  t310 = extract<31:24>(v3111)
  t311 = extract<23:16>(v3111)
  t312 = extract<15:8>(v3111)
  t313 = extract<63:56>(v3124)
  t314 = extract<55:48>(v3124)
  t315 = extract<47:40>(v3124)
  t316 = extract<39:32>(v3124)
  t317 = extract<31:24>(v3124)
  t318 = extract<23:16>(v3124)
  t319 = extract<15:8>(v3124)
  t320 = extract<63:56>(v3150)
  t321 = extract<55:48>(v3150)
  t322 = extract<47:40>(v3150)
  t323 = extract<39:32>(v3150)
  t324 = extract<31:24>(v3150)
  t325 = extract<23:16>(v3150)
  t326 = extract<15:8>(v3150)
  t327 = extract<63:56>(v3163)
  t328 = extract<55:48>(v3163)
  t329 = extract<47:40>(v3163)
  t330 = extract<39:32>(v3163)
  t331 = extract<31:24>(v3163)
  t332 = extract<23:16>(v3163)
  t333 = extract<15:8>(v3163)
  t334 = extract<63:56>(v3202)
  t335 = extract<55:48>(v3202)
  t336 = extract<47:40>(v3202)
  t337 = extract<39:32>(v3202)
  t338 = extract<31:24>(v3202)
  t339 = extract<23:16>(v3202)
  t340 = extract<15:8>(v3202)
  t341 = extract<63:56>(v3215)
  t342 = extract<55:48>(v3215)
  t343 = extract<47:40>(v3215)
  t344 = extract<39:32>(v3215)
  t345 = extract<31:24>(v3215)
  t346 = extract<23:16>(v3215)
  t347 = extract<15:8>(v3215)
  t348 = extract<63:56>(v3228)
  t349 = extract<55:48>(v3228)
  t350 = extract<47:40>(v3228)
  t351 = extract<39:32>(v3228)
  t352 = extract<31:24>(v3228)
  t353 = extract<23:16>(v3228)
  t354 = extract<15:8>(v3228)
  t355 = extract<63:56>(v3241)
  t356 = extract<55:48>(v3241)
  t357 = extract<47:40>(v3241)
  t358 = extract<39:32>(v3241)
  t359 = extract<31:24>(v3241)
  t360 = extract<23:16>(v3241)
  t361 = extract<15:8>(v3241)
  t362 = extract<63:56>(v3254)
  t363 = extract<55:48>(v3254)
  t364 = extract<47:40>(v3254)
  t365 = extract<39:32>(v3254)
  t366 = extract<31:24>(v3254)
  t367 = extract<23:16>(v3254)
  t368 = extract<15:8>(v3254)
  t369 = extract<63:56>(v3320)
  t370 = extract<55:48>(v3320)
  t371 = extract<47:40>(v3320)
  t372 = extract<39:32>(v3320)
  t373 = extract<31:24>(v3320)
  t374 = extract<23:16>(v3320)
  t375 = extract<15:8>(v3320)
  t376 = extract<31:0>(v5478)
  t377 = (0xfffff001 + extract<31:0>(v5478))
  t378 = (v5488 - v5480)
  t379 = (v5505 + 0xfff)
  t380 = (v5516 & 0x7fffffff)
  t381 = (v5535 & 0x7fffffff)
  t382 = extract<31:24>(v5624)
  t383 = extract<23:16>(v5624)
  t384 = extract<15:8>(v5624)
  t385 = -(v5595)
  t386 = -(v5624)
  t387 = extract<31:0>(v5892)
  t388 = extract<31:0>(v5919)
  t389 = extract<31:0>(v5649)
  t390 = (v5930 + extract<31:0>(v5919))
  t391 = (v5947 - v5938)
  t392 = (v5952 - 0x7ffe0000)
  t393 = extract<31:0>(v5994)
  t394 = (v5996 + v5894)
  t395 = (v5999 + 0x7ffe0000)
  t396 = (v6050 + v5969)
  t397 = (extract<31:0>(v6086) + extract<31:0>(v5994))
  t398 = extract<63:56>(v6089)
  t399 = extract<55:48>(v6089)
  t400 = extract<47:40>(v6089)
  t401 = extract<39:32>(v6089)
  t402 = extract<31:24>(v6088)
  t403 = extract<23:16>(v6088)
  t404 = extract<15:8>(v6088)
  t405 = (v6088 - v5938)
  t406 = (v6088 & 0x7fffffff)
  t407 = (v6118 & 0x7fffffff)
  t408 = (v6059 & 0x7fffffff)
  t409 = extract<31:24>(v6204)
  t410 = extract<23:16>(v6204)
  t411 = extract<15:8>(v6204)
  t412 = extract<31:24>(v6219)
  t413 = extract<23:16>(v6219)
  t414 = extract<15:8>(v6219)
  t415 = extract<63:56>(v6220)
  t416 = extract<55:48>(v6220)
  t417 = extract<47:40>(v6220)
  t418 = extract<39:32>(v6220)
  t419 = -(v6179)
  t420 = (v6189 - v6179)
  t421 = (v5938 & 0x7fffffff)
  t422 = -(v6204)
  t423 = (v6118 + v6438)
  t424 = (v6441 & 0x7fffffff)
  t425 = extract<31:0>(v6459)
  t426 = extract<31:0>(v6236)
  t427 = extract<31:0>(v6519)
  t428 = ((((((~(v6375) & ~(v6379)) == 1) ? 0x1 : 0x0) | ((((~(v5735) & ~(v5739)) == 1) ? 0x1 : 0x0) & ((v6360 == 1) ? 0x1 : 0x0))) - (((((~(v5913) & ~(v5917)) == 1) ? 0x1 : 0x0) & ((v6405 == 1) ? 0x1 : 0x0)) | (((~(v6392) & ~(v6396)) == 1) ? 0x1 : 0x0))) + (((((~(v5886) & ~(v5890)) == 1) ? 0x1 : 0x0) & ((v6455 == 1) ? 0x1 : 0x0)) | (((~(v6428) & ~(v6432)) == 1) ? 0x1 : 0x0)))
  t429 = zext<?>(v6662)
  t430 = extract<63:56>(v6835)
  t431 = extract<55:48>(v6835)
  t432 = extract<47:40>(v6835)
  t433 = extract<39:32>(v6835)
  t434 = extract<31:24>(v6835)
  t435 = extract<23:16>(v6835)
  t436 = extract<15:8>(v6835)
  t437 = extract<63:56>(v6902)
  t438 = extract<55:48>(v6902)
  t439 = extract<47:40>(v6902)
  t440 = extract<39:32>(v6902)
  t441 = extract<31:24>(v6902)
  t442 = extract<23:16>(v6902)
  t443 = extract<15:8>(v6902)
  t444 = extract<63:56>(v8391)
  t445 = extract<55:48>(v8391)
  t446 = extract<47:40>(v8391)
  t447 = extract<39:32>(v8391)
  t448 = extract<31:24>(v8391)
  t449 = extract<23:16>(v8391)
  t450 = extract<15:8>(v8391)
  t451 = extract<63:56>(v8686)
  t452 = extract<55:48>(v8686)
  t453 = extract<47:40>(v8686)
  t454 = extract<39:32>(v8686)
  t455 = extract<31:24>(v8686)
  t456 = extract<23:16>(v8686)
  t457 = extract<15:8>(v8686)
  t458 = extract<63:56>(v8907)
  t459 = extract<55:48>(v8907)
  t460 = extract<47:40>(v8907)
  t461 = extract<39:32>(v8907)
  t462 = extract<31:24>(v8907)
  t463 = extract<23:16>(v8907)
  t464 = extract<15:8>(v8907)
  t465 = (extract<31:0>(v9451) & 0x7fffffff)
  t466 = extract<31:24>(v9455)
  t467 = extract<23:16>(v9455)
  t468 = extract<15:8>(v9455)
  t469 = extract<7:0>(v9455)
  t470 = extract<31:0>(v9734)
  t471 = (v9736 & 0x7fffffff)
  t472 = extract<31:0>(v9779)
  t473 = (v9786 & 0x7fffffff)
  t474 = extract<31:24>(v9789)
  t475 = extract<23:16>(v9789)
  t476 = extract<15:8>(v9789)
  t477 = extract<7:0>(v9789)
  t478 = (v9455 - v9771)
  t479 = (extract<31:0>(v9779) + extract<31:0>(v9819))
  t480 = (0x7fffffff & v9892)
  t481 = (v9789 - v10283)
  t482 = extract<31:0>(v9819)
  t483 = (v10339 & 0x7fffffff)
  t484 = ((((((~(v9813) & ~(v9817)) == 1) ? 0x1 : 0x0) & ((v10353 == 1) ? 0x1 : 0x0)) | (((~(v10331) & ~(v10335)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10307))
  t485 = zext<?>(v10388)
  t486 = (v10589 - 0x10)
  t487 = (extract<31:0>(v10576) + zext<?>(v10598))
  t488 = extract<63:56>(v10683)
  t489 = extract<55:48>(v10683)
  t490 = extract<47:40>(v10683)
  t491 = extract<39:32>(v10683)
  t492 = extract<31:24>(v10683)
  t493 = extract<23:16>(v10683)
  t494 = extract<15:8>(v10683)
  t495 = extract<31:0>(v10741)
  t496 = (v10734 - v10727)
  t497 = (extract<31:0>(v10741) + zext<?>(v10767))
  t498 = (v10773 - (v10757 + zext<?>(v10791)))
  t499 = extract<63:56>(v11229)
  t500 = extract<55:48>(v11229)
  t501 = extract<47:40>(v11229)
  t502 = extract<39:32>(v11229)
  t503 = extract<31:24>(v11229)
  t504 = extract<23:16>(v11229)
  t505 = extract<15:8>(v11229)
  t506 = extract<63:56>(v11242)
  t507 = extract<55:48>(v11242)
  t508 = extract<47:40>(v11242)
  t509 = extract<39:32>(v11242)
  t510 = extract<31:24>(v11242)
  t511 = extract<23:16>(v11242)
  t512 = extract<15:8>(v11242)
  t513 = extract<63:56>(v11268)
  t514 = extract<55:48>(v11268)
  t515 = extract<47:40>(v11268)
  t516 = extract<39:32>(v11268)
  t517 = extract<31:24>(v11268)
  t518 = extract<23:16>(v11268)
  t519 = extract<15:8>(v11268)
  t520 = extract<63:56>(v10863)
  t521 = extract<55:48>(v10863)
  t522 = extract<47:40>(v10863)
  t523 = extract<39:32>(v10863)
  t524 = extract<31:24>(v10863)
  t525 = extract<23:16>(v10863)
  t526 = extract<15:8>(v10863)
  t527 = extract<63:56>(v11184)
  t528 = extract<55:48>(v11184)
  t529 = extract<47:40>(v11184)
  t530 = extract<39:32>(v11184)
  t531 = extract<31:24>(v11184)
  t532 = extract<23:16>(v11184)
  t533 = extract<15:8>(v11184)
  t534 = extract<63:56>(v11506)
  t535 = extract<55:48>(v11506)
  t536 = extract<47:40>(v11506)
  t537 = extract<39:32>(v11506)
  t538 = extract<31:24>(v11506)
  t539 = extract<23:16>(v11506)
  t540 = extract<15:8>(v11506)
  t541 = extract<63:56>(v11541)
  t542 = extract<55:48>(v11541)
  t543 = extract<47:40>(v11541)
  t544 = extract<39:32>(v11541)
  t545 = extract<31:24>(v11541)
  t546 = extract<23:16>(v11541)
  t547 = extract<15:8>(v11541)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142ba4a1e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142076074: mov rbp, rsp
    rbp = v2770;

    // 0x14207607e: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x142076086: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1420760ec: mov r9, rsi
    r9 = v2904;

    // 0x14207610a: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142076121: mov r10, rdi
    r10 = v2794;

    // 0x142076128: mov rdi, rsi
    rdi = v2970;

    // 0x142076139: mov rdx, rsi
    rdx = v2985;

    // 0x14207613c: mov r11, rsi
    r11 = v2985;

    // 0x14207613f: sub rdx, r8
    rdx = t1;

    // 0x142076142: sub rdx, rax
    rdx = v2991;

    // 0x142076149: sub rdx, rcx
    rdx = t2;

    // 0x142076156: add rsi, rdx
    rsi = t3;

    // 0x142076159: or rdi, r9
    rdi = v2972;

    // 0x142076163: imul rsi, rdi
    rsi = v3028;

    // 0x142076167: lea rdx, [rax + r8]
    rdx = v2949;

    // 0x142076176: add rcx, rdx
    rcx = t4;

    // 0x142076179: add rcx, rsi
    rcx = t5;

    // 0x14207617c: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x142076187: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142076193: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1420761ab: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1420761b7: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1420761c6: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1420761d2: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1420761e1: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1420761f0: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1420761ff: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14207620e: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14207621d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142076247: mov rdx, rsi
    rdx = v3215;

    // 0x14207624a: sub rdx, r11
    rdx = t6;

    // 0x14207624d: add rdx, rcx
    rdx = t7;

    // 0x14207625a: add r15, rdx
    r15 = t8;

    // 0x142076264: mov rcx, r11
    rcx = v3308;

    // 0x142076267: sub rcx, r8
    rcx = t9;

    // 0x14207626a: sub rcx, rax
    rcx = v3312;

    // 0x14207627e: sub rcx, r9
    rcx = t10;

    // 0x14207628b: add rdx, rcx
    rdx = t11;

    // 0x142076291: mov r13, r10
    r13 = v2968;

    // 0x1420762a1: mov rsi, rbx
    rsi = v2792;

    // 0x1420762b8: mov rax, rdi
    rax = v3269;

    // 0x1420762bb: mov r10, rdi
    r10 = v3269;

    // 0x1420762be: xor r10, r8
    r10 = v3416;

    // 0x1420762c5: mov rcx, r10
    rcx = v3429;

    // 0x1420762cc: mov rsi, r10
    rsi = v3429;

    // 0x1420762e3: mov rbx, rdi
    rbx = v3269;

    // 0x1420762e6: xor rbx, r10
    rbx = v3465;

    // 0x1420762ed: mov rcx, rbx
    rcx = v3476;

    // 0x1420762f4: mov rdi, rbx
    rdi = v3476;

    // 0x142076316: mov r10, rax
    r10 = v3418;

    // 0x142076320: xor r10, r8
    r10 = v3527;

    // 0x142076327: mov rcx, r10
    rcx = v3549;

    // 0x14207632e: mov rbx, r10
    rbx = v3549;

    // 0x142076345: mov r14, rcx
    r14 = v3580;

    // 0x14207637f: or rcx, r14
    rcx = v3587;

    // 0x142076390: xor rax, r8
    rax = v3680;

    // 0x142076397: mov rcx, rax
    rcx = v3689;

    // 0x14207639e: mov rbx, rax
    rbx = v3689;

    // 0x1420763d0: mov rsi, rcx
    rsi = v3760;

    // 0x1420763d7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3058;

    // 0x1420763e2: sub rcx, rax
    rcx = t12;

    // 0x1420763e5: add rcx, r9
    rcx = t13;

    // 0x1420763f2: add r8, rcx
    r8 = t14;

    // 0x1420763f5: imul rdx, rsi
    rdx = v3358;

    // 0x1420763f9: add r8, rdx
    r8 = t15;

    // 0x142076409: mov r13, r11
    r13 = v3308;

    // 0x14207640c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3189;

    // 0x142076416: mov rcx, r13
    rcx = v3835;

    // 0x142076433: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2792;

    // 0x142076437: mov rbx, rdx
    rbx = v3865;

    // 0x14207643a: xor rbx, r10
    rbx = v3863;

    // 0x142076441: mov rcx, rbx
    rcx = v3876;

    // 0x142076448: mov rax, rbx
    rax = v3876;

    // 0x14207645c: mov r15, rdx
    r15 = v3865;

    // 0x14207645f: xor r15, r14
    r15 = v3905;

    // 0x142076466: mov rcx, r15
    rcx = v3916;

    // 0x142076474: mov r12, r15
    r12 = v3916;

    // 0x14207647b: shr r12, cl
    r12 = v3942;

    // 0x142076491: mov rbx, rdi
    rbx = v3833;

    // 0x1420764c4: mov r15, rdx
    r15 = v3865;

    // 0x1420764c7: xor r15, r10
    r15 = v4030;

    // 0x1420764ce: mov rcx, r15
    rcx = v4041;

    // 0x1420764d5: mov r12, r15
    r12 = v4041;

    // 0x14207650e: or rcx, r14
    rcx = v4010;

    // 0x14207651f: xor rdx, r14
    rdx = v4144;

    // 0x142076526: mov rcx, rdx
    rcx = v4153;

    // 0x14207652d: mov r12, rdx
    r12 = v4153;

    // 0x142076551: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3398;

    // 0x142076558: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3649;

    // 0x142076576: imul r9, rcx
    r9 = v3855;

    // 0x14207657a: mov r14, rcx
    r14 = v4249;

    // 0x142076583: sub rsi, r8
    rsi = v4270;

    // 0x142076593: mov r12, rcx
    r12 = v4288;

    // 0x1420765a0: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2968;

    // 0x1420765bd: mov rsi, rdi
    rsi = v3984;

    // 0x1420765c0: lea rax, [r8 + rdi]
    rax = v3984;

    // 0x1420765c8: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3418;

    // 0x1420765cf: sub r11, r13
    r11 = v3308;

    // 0x1420765d2: imul r11, qword ptr [rbp - 0x78]
    r11 = v4352;

    // 0x1420765d7: add r11, r13
    r11 = v4360;

    // 0x1420765da: mov rax, r11
    rax = v4364;

    // 0x1420765e0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2936;

    // 0x1420765e8: add rsi, rax
    rsi = v4335;

    // 0x1420765f2: sub rcx, rax
    rcx = v4327;

    // 0x1420765f9: imul rdx, r14
    rdx = v4319;

    // 0x142076617: mov rdx, r10
    rdx = v4300;

    // 0x14207661d: mov r10, qword ptr [rbp - 0x20]
    r10 = v3176;

    // 0x142076641: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3215;

    // 0x142076648: sub rdx, r10
    rdx = t16;

    // 0x14207664b: sub rdx, rcx
    rdx = t17;

    // 0x142076658: add rsi, rdx
    rsi = t18;

    // 0x14207665b: imul rsi, r14
    rsi = v4516;

    // 0x142076662: add rcx, rsi
    rcx = t19;

    // 0x142076669: sub rcx, rax
    rcx = v4536;

    // 0x142076676: add rdx, rcx
    rdx = t20;

    // 0x14207667c: add r8, rax
    r8 = v4566;

    // 0x14207667f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2904;

    // 0x142076687: add r8, rdx
    r8 = v4574;

    // 0x142076693: mov r9, qword ptr [rbp - 0x70]
    r9 = v2792;

    // 0x142076697: mov r15, r9
    r15 = v4609;

    // 0x14207669d: mov rax, r9
    rax = v4609;

    // 0x1420766ba: mov r12, r11
    r12 = v4655;

    // 0x1420766c8: add r12, r14
    r12 = v4668;

    // 0x1420766d2: mov rsi, r13
    rsi = v4680;

    // 0x1420766d9: add rsi, r12
    rsi = v4672;

    // 0x142076751: mov r15, rdx
    r15 = v4710;

    // 0x1420767ef: mov rax, qword ptr [rbp - 0x10]
    rax = v4337;

    // 0x1420767f3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4636;

    // 0x1420767f7: mov rdi, qword ptr [rdx + rax]
    rdi = v4217;

    // 0x1420767fb: mov rax, qword ptr [rbp - 0x88]
    rax = v4388;

    // 0x142076802: mov rdx, qword ptr [rbx + rax]
    rdx = v4217;

    // 0x142076850: mov r8, rdi
    r8 = v5161;

    // 0x142076853: mov r14, rdi
    r14 = v5161;

    // 0x142076873: mov rcx, rdx
    rcx = v5165;

    // 0x142076882: mov r11, rdx
    r11 = v5165;

    // 0x1420768bc: mov r13, r11
    r13 = v5340;

    // 0x1420768ce: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3215;

    // 0x1420768d5: or r11d, edx
    r11 = t21;

    // 0x1420768d8: add r15d, edx
    r15 = t22;

    // 0x1420768db: add r15d, esi
    r15 = t22;

    // 0x1420768de: sub r15d, r11d
    r15 = t23;

    // 0x1420768e3: add esi, edx
    rsi = t24;

    // 0x1420768e5: mov ebx, esi
    rbx = t24;

    // 0x1420768ea: add r15d, r10d
    r15 = t25;

    // 0x1420768f2: mov r10d, r15d
    r10 = t25;

    // 0x1420768f5: sub r15d, esi
    r15 = t25;

    // 0x142076911: and ebx, esi
    rbx = t26;

    // 0x14207691c: and r10d, esi
    r10 = t27;

    // 0x142076923: and r15d, esi
    r15 = t28;

    // 0x142076926: mov r9, rdx
    r9 = v5478;

    // 0x142076929: shr r9, 0x1f
    r9 = t29;

    // 0x14207692d: mov r10, r13
    r10 = v5453;

    // 0x14207695e: seta dl
    rdx = t30;

    // 0x14207696b: mov rax, qword ptr [rbp - 0x20]
    rax = v5161;

    // 0x1420769ac: mov r14d, dword ptr [rbp - 0x80]
    r14 = t27;

    // 0x1420769b3: seta al
    rax = t31;

    // 0x1420769b6: mov edx, eax
    rdx = t32;

    // 0x1420769c3: seta al
    rax = t33;

    // 0x1420769cc: or r12d, r9d
    r12 = t34;

    // 0x1420769cf: add r12d, eax
    r12 = t35;

    // 0x1420769d2: mov eax, r9d
    rax = t36;

    // 0x1420769d5: mov r8, r9
    r8 = v5649;

    // 0x1420769d8: sub eax, r12d
    rax = t37;

    // 0x1420769db: add eax, r10d
    rax = t37;

    // 0x1420769de: sub eax, r11d
    rax = t38;

    // 0x1420769e1: add eax, esi
    rax = t38;

    // 0x1420769e3: sub eax, r13d
    rax = t38;

    // 0x1420769e6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5741;

    // 0x1420769ea: lea r9d, [rcx + rdi]
    r9 = t39;

    // 0x1420769ee: add r9d, edx
    r9 = t40;

    // 0x142076a07: add r9d, edx
    r9 = t41;

    // 0x142076a0a: add r9d, eax
    r9 = t42;

    // 0x142076a16: mov rax, r8
    rax = v5950;

    // 0x142076a19: add eax, ecx
    rax = t43;

    // 0x142076a22: add edi, eax
    rdi = t43;

    // 0x142076a24: mov r14d, edi
    r14 = t43;

    // 0x142076a27: sub edi, r12d
    rdi = t44;

    // 0x142076a2a: mov ebx, edi
    rbx = t44;

    // 0x142076a2f: mov edx, r9d
    rdx = t42;

    // 0x142076a32: sub r9d, dword ptr [rbp - 0x38]
    r9 = t42;

    // 0x142076a36: sub r9d, ebx
    r9 = t42;

    // 0x142076a39: mov ecx, r9d
    rcx = t42;

    // 0x142076a3c: shl r9, 0x1f
    r9 = t45;

    // 0x142076a40: or r15, r9
    r15 = t46;

    // 0x142076a4a: and r14d, eax
    r14 = t47;

    // 0x142076a4d: mov r8d, edi
    r8 = t44;

    // 0x142076a50: and r8d, eax
    r8 = t48;

    // 0x142076a56: and edx, eax
    rdx = t49;

    // 0x142076a5e: and ecx, eax
    rcx = t50;

    // 0x142076a63: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3215;

    // 0x142076a6a: shr r9, 0x3e
    r9 = t51;

    // 0x142076a6e: mov rax, qword ptr [rbp - 0x148]
    rax = v5340;

    // 0x142076a7c: seta cl
    rcx = t52;

    // 0x142076a9a: seta cl
    rcx = t52;

    // 0x142076a9d: or cl, r13b
    rcx = t52;

    // 0x142076aa6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5822;

    // 0x142076ab3: or sil, r9b
    rsi = t53;

    // 0x142076ac0: sete r11b
    r11 = t54;

    // 0x142076ac4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5741;

    // 0x142076ac8: and cl, r11b
    rcx = t55;

    // 0x142076acf: seta r11b
    r11 = t56;

    // 0x142076ad3: or r11b, cl
    r11 = t57;

    // 0x142076ad9: seta cl
    rcx = t58;

    // 0x142076ae3: sete r8b
    r8 = t59;

    // 0x142076ae7: mov r14d, dword ptr [rbp - 8]
    r14 = t60;

    // 0x142076aeb: and r14b, r8b
    r14 = t61;

    // 0x142076aee: or r14b, cl
    r14 = t62;

    // 0x142076af8: mov ecx, dword ptr [rbp - 0xf8]
    rcx = t63;

    // 0x142076afe: add edi, ecx
    rdi = t64;

    // 0x142076b06: sete r13b
    r13 = t65;

    // 0x142076b0a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6260;

    // 0x142076b0e: lea r8d, [rdi + rax]
    r8 = t66;

    // 0x142076b12: mov r12b, byte ptr [rbp - 0xe0]
    r12 = t67;

    // 0x142076b19: sub r8b, r12b
    r8 = t68;

    // 0x142076b1c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6328;

    // 0x142076b20: lea r10d, [rdx + r9]
    r10 = t69;

    // 0x142076b24: sub r10b, sil
    r10 = t70;

    // 0x142076b27: add r10b, r11b
    r10 = t71;

    // 0x142076b2a: sub r10b, r14b
    r10 = t72;

    // 0x142076b2d: and r10b, r8b
    r10 = t70;

    // 0x142076b30: mov r8d, ecx
    r8 = t63;

    // 0x142076b33: and r8b, r13b
    r8 = t73;

    // 0x142076b36: or r8b, byte ptr [rbp - 0x30]
    r8 = t74;

    // 0x142076b3a: mov ecx, r8d
    rcx = t75;

    // 0x142076b52: mov ebx, dword ptr [rbp - 0xe8]
    rbx = t49;

    // 0x142076b5b: seta bl
    rbx = t76;

    // 0x142076b5e: or bl, r8b
    rbx = t76;

    // 0x142076b61: add bl, r10b
    rbx = t76;

    // 0x142076b64: add al, r9b
    rax = t53;

    // 0x142076b67: add al, dil
    rax = t53;

    // 0x142076b6a: add al, dl
    rax = t53;

    // 0x142076b6c: sub al, r12b
    rax = t53;

    // 0x142076b72: add al, r11b
    rax = t77;

    // 0x142076b75: sub al, r14b
    rax = t78;

    // 0x142076b78: add al, cl
    rax = t79;

    // 0x142076b7a: sub al, bl
    rax = t79;

    // 0x142076b7c: movzx eax, al
    rax = t80;

    // 0x142076b7f: shl rax, 0x3e
    rax = t81;

    // 0x142076b8d: and r15, rdx
    r15 = t82;

    // 0x142076b90: mov r8, qword ptr [rbp - 0x88]
    r8 = v5224;

    // 0x142076b97: sub r15, r8
    r15 = t83;

    // 0x142076b9a: add r15, rax
    r15 = t84;

    // 0x142076ba7: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2968;

    // 0x142076bc2: mov rdx, rsi
    rdx = v6713;

    // 0x142076bc5: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3189;

    // 0x142076bdf: imul rsi, qword ptr [rbp - 0x50]
    rsi = v6753;

    // 0x142076bea: mov r14, qword ptr [rbp - 0x18]
    r14 = v2936;

    // 0x142076bf5: sub rax, r15
    rax = v6787;

    // 0x142076c0a: add r10, r15
    r10 = v6783;

    // 0x142076c0d: add r10, r8
    r10 = v6682;

    // 0x142076c10: mov r8, qword ptr [rbp - 0x40]
    r8 = v3320;

    // 0x142076c14: imul r8, qword ptr [rbp - 0x78]
    r8 = v6833;

    // 0x142076c27: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2792;

    // 0x142076c2b: mov rdx, rdi
    rdx = v6852;

    // 0x142076c2e: xor rdx, rax
    rdx = v6850;

    // 0x142076c35: mov rcx, rdx
    rcx = v6863;

    // 0x142076c3c: mov rsi, rdx
    rsi = v6863;

    // 0x142076c43: shr rsi, cl
    rsi = v6878;

    // 0x142076c46: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2999;

    // 0x142076c4a: sub rcx, r8
    rcx = t85;

    // 0x142076c4d: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v6894;

    // 0x142076c60: mov r11, rsi
    r11 = v6924;

    // 0x142076c6d: mov rsi, rdi
    rsi = v6852;

    // 0x142076c70: mov rbx, rdi
    rbx = v6852;

    // 0x142076c73: xor rsi, rdx
    rsi = v6930;

    // 0x142076c7a: mov rcx, rsi
    rcx = v6943;

    // 0x142076c81: mov rax, rsi
    rax = v6943;

    // 0x142076c95: mov r8, rbx
    r8 = v6934;

    // 0x142076c98: xor r8, rdi
    r8 = v6972;

    // 0x142076c9f: mov rcx, r8
    rcx = v6983;

    // 0x142076ca6: mov r9, r8
    r9 = v6983;

    // 0x142076cfb: mov r8, rbx
    r8 = v6934;

    // 0x142076cfe: xor r8, rsi
    r8 = v7098;

    // 0x142076d05: mov rcx, r8
    rcx = v7109;

    // 0x142076d0c: mov r9, r8
    r9 = v7109;

    // 0x142076d4d: mov r8, rbx
    r8 = v6934;

    // 0x142076d50: xor r8, rdi
    r8 = v7201;

    // 0x142076d57: mov rcx, r8
    rcx = v7212;

    // 0x142076d5e: mov r9, r8
    r9 = v7212;

    // 0x142076d9c: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3418;

    // 0x142076da3: xor rdi, rax
    rdi = v7298;

    // 0x142076daa: mov rcx, rdi
    rcx = v7309;

    // 0x142076db1: mov r9, rdi
    r9 = v7309;

    // 0x142076def: sub rax, rdx
    rax = v7409;

    // 0x142076df6: add rax, rdx
    rax = v7385;

    // 0x142076df9: mov rcx, r9
    rcx = v7367;

    // 0x142076dfc: sub rcx, rax
    rcx = v7431;

    // 0x142076e16: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5161;

    // 0x142076e1a: mov r8, rbx
    r8 = v7453;

    // 0x142076e1d: xor r8, rdi
    r8 = v7451;

    // 0x142076e24: mov rcx, r8
    rcx = v7464;

    // 0x142076e2b: mov rsi, r8
    rsi = v7464;

    // 0x142076e32: shr rsi, cl
    rsi = v7479;

    // 0x142076e42: mov r11, rbx
    r11 = v7453;

    // 0x142076e45: xor r11, r9
    r11 = v7500;

    // 0x142076e4c: mov rcx, r11
    rcx = v7511;

    // 0x142076e53: mov r8, r11
    r8 = v7511;

    // 0x142076e75: mov r9, rbx
    r9 = v7453;

    // 0x142076e78: xor r9, rdi
    r9 = v7562;

    // 0x142076e7f: mov rcx, r9
    rcx = v7573;

    // 0x142076e86: mov r11, r9
    r11 = v7573;

    // 0x142076eb4: mov r8, qword ptr [rbp - 0x78]
    r8 = v3760;

    // 0x142076eb8: mov r11, r14
    r11 = v6781;

    // 0x142076ec9: sete r12b
    r12 = t67;

    // 0x142076ed7: mov r8, rbx
    r8 = v7453;

    // 0x142076eda: xor r8, rdi
    r8 = v7673;

    // 0x142076ee1: mov rcx, r8
    rcx = v7684;

    // 0x142076ee8: mov r9, r8
    r9 = v7684;

    // 0x142076efc: mov r14, qword ptr [rbp - 0x68]
    r14 = v4588;

    // 0x142076f0b: mov rdi, r11
    rdi = v7640;

    // 0x142076f32: mov rdx, r8
    rdx = v7771;

    // 0x142076f46: xor rbx, rdi
    rbx = v7791;

    // 0x142076f4d: mov rcx, rbx
    rcx = v7800;

    // 0x142076f54: mov r9, rbx
    r9 = v7800;

    // 0x142076f6f: add r15, rax
    r15 = v7423;

    // 0x142076f72: mov rax, r9
    rax = v7840;

    // 0x142076f75: sub rax, r15
    rax = v7866;

    // 0x142076f8f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2792;

    // 0x142076f93: xor rdi, rax
    rdi = v7886;

    // 0x142076f9a: mov rcx, rdi
    rcx = v7897;

    // 0x142076fa1: mov r8, rdi
    r8 = v7897;

    // 0x142076fc4: mov r12, qword ptr [rbp - 0x28]
    r12 = v2904;

    // 0x142076fdc: sub rax, r13
    rax = v7972;

    // 0x142076fea: mov rcx, r8
    rcx = v7937;

    // 0x142076fed: sub rcx, r15
    rcx = v7999;

    // 0x142076ff0: sub rcx, rsi
    rcx = v8001;

    // 0x142076ff3: sub rcx, rax
    rcx = v8009;

    // 0x14207700d: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3150;

    // 0x142077014: mov r10, rdx
    r10 = v8037;

    // 0x142077017: xor r10, r9
    r10 = t86;

    // 0x14207701a: imul r10, r9
    r10 = t87;

    // 0x14207701e: mov rcx, r10
    rcx = v8048;

    // 0x142077021: shr rcx, 0x3c
    rcx = t88;

    // 0x142077025: mov r8, r10
    r8 = v8048;

    // 0x142077028: shr r8, 0x20
    r8 = t89;

    // 0x14207702c: shr r8, cl
    r8 = t90;

    // 0x142077039: mov rbx, rdx
    rbx = v8037;

    // 0x14207703c: xor rbx, r11
    rbx = t91;

    // 0x14207703f: imul rbx, r11
    rbx = t92;

    // 0x142077043: mov rcx, rbx
    rcx = v8088;

    // 0x142077046: shr rcx, 0x3c
    rcx = t93;

    // 0x14207704a: mov r14, rbx
    r14 = v8088;

    // 0x14207704d: shr r14, 0x20
    r14 = t94;

    // 0x142077051: shr r14, cl
    r14 = t95;

    // 0x142077054: xor r8, r10
    r8 = t96;

    // 0x142077057: imul r8, r9
    r8 = t97;

    // 0x14207705b: xor r14, rbx
    r14 = t98;

    // 0x14207705e: imul r14, r11
    r14 = t99;

    // 0x142077062: xor r14, r8
    r14 = t100;

    // 0x14207706f: xor r9, r14
    r9 = t101;

    // 0x14207707c: mov r11, rdx
    r11 = v8037;

    // 0x14207707f: xor r11, r10
    r11 = t102;

    // 0x142077082: imul r11, r10
    r11 = t103;

    // 0x142077086: mov rcx, r11
    rcx = v8166;

    // 0x142077089: shr rcx, 0x3c
    rcx = t104;

    // 0x14207708d: mov rbx, r11
    rbx = v8166;

    // 0x142077090: shr rbx, 0x20
    rbx = t105;

    // 0x142077094: shr rbx, cl
    rbx = t106;

    // 0x142077097: xor rbx, r11
    rbx = t107;

    // 0x14207709a: imul rbx, r10
    rbx = t108;

    // 0x14207709e: xor rbx, r8
    rbx = t109;

    // 0x1420770ab: xor r10, rbx
    r10 = t110;

    // 0x1420770b8: mov rbx, rdx
    rbx = v8037;

    // 0x1420770bb: xor rbx, r11
    rbx = t111;

    // 0x1420770be: imul rbx, r11
    rbx = t112;

    // 0x1420770c2: mov rcx, rbx
    rcx = v8233;

    // 0x1420770c5: shr rcx, 0x3c
    rcx = t113;

    // 0x1420770c9: mov r14, rbx
    r14 = v8233;

    // 0x1420770cc: shr r14, 0x20
    r14 = t114;

    // 0x1420770d0: shr r14, cl
    r14 = t115;

    // 0x1420770d3: or r10, r9
    r10 = t116;

    // 0x1420770d6: xor r14, rbx
    r14 = t117;

    // 0x1420770d9: imul r14, r11
    r14 = t118;

    // 0x1420770dd: xor r14, r8
    r14 = t119;

    // 0x1420770ea: xor rcx, r14
    rcx = t120;

    // 0x1420770ed: mov r9, qword ptr [rbp - 0x50]
    r9 = v4260;

    // 0x1420770f8: mov rbx, r9
    rbx = v8298;

    // 0x1420770ff: or rcx, r10
    rcx = t121;

    // 0x142077107: sete cl
    rcx = t122;

    // 0x14207710d: mov r14, rcx
    r14 = v8333;

    // 0x14207711a: xor rdx, r9
    rdx = t123;

    // 0x14207711d: imul rdx, r9
    rdx = t124;

    // 0x142077121: mov rcx, rdx
    rcx = v8351;

    // 0x142077124: shr rcx, 0x3c
    rcx = t125;

    // 0x142077128: mov r11, rdx
    r11 = v8351;

    // 0x14207712b: shr r11, 0x20
    r11 = t126;

    // 0x14207712f: shr r11, cl
    r11 = t127;

    // 0x142077132: xor r11, rdx
    r11 = t128;

    // 0x142077135: imul r11, r9
    r11 = t129;

    // 0x142077139: xor r11, r8
    r11 = t130;

    // 0x142077143: mov rcx, r11
    rcx = v8391;

    // 0x142077146: sub rcx, r15
    rcx = v8409;

    // 0x142077149: sub rcx, rsi
    rcx = v8411;

    // 0x14207714c: sub rcx, rax
    rcx = v8419;

    // 0x14207714f: sub rcx, rdi
    rcx = v8427;

    // 0x14207715c: add rdx, rcx
    rdx = t131;

    // 0x14207715f: add r13, qword ptr [rbp - 0x160]
    r13 = v3098;

    // 0x142077166: add r13, rax
    r13 = v8453;

    // 0x142077169: add r13, rdi
    r13 = v8461;

    // 0x142077184: add r13, rdx
    r13 = v8494;

    // 0x14207718b: mov rax, qword ptr [rbp - 0x40]
    rax = v6835;

    // 0x14207718f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3058;

    // 0x142077193: add rax, rcx
    rax = t132;

    // 0x142077196: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6902;

    // 0x14207719a: mov rax, qword ptr [rcx + rax]
    rax = v4217;

    // 0x1420771a5: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2949;

    // 0x1420771ac: mov r8, qword ptr [rbp - 0x108]
    r8 = v3111;

    // 0x1420771b3: sub r8, rdi
    r8 = t133;

    // 0x1420771b6: mov rax, qword ptr [rbp - 0xa8]
    rax = v7771;

    // 0x1420771bd: or rax, qword ptr [rbp - 0x78]
    rax = v7642;

    // 0x1420771c1: mov rdx, rax
    rdx = v8562;

    // 0x1420771c4: or rdx, qword ptr [rbp - 0x10]
    rdx = v7391;

    // 0x1420771c8: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2968;

    // 0x1420771d8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5161;

    // 0x1420771e3: sub rsi, rdi
    rsi = t134;

    // 0x1420771e6: sub rsi, rdx
    rsi = v8610;

    // 0x1420771e9: sub r8, rdx
    r8 = v8552;

    // 0x1420771ec: lea rcx, [rdx + rdi]
    rcx = v8548;

    // 0x1420771f0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7982;

    // 0x1420771f8: add rcx, rsi
    rcx = v8634;

    // 0x1420771fb: mov rdx, r8
    rdx = v8626;

    // 0x1420771fe: sub rdx, rsi
    rdx = v8650;

    // 0x142077201: mov rsi, rbx
    rsi = v8309;

    // 0x142077204: or rsi, r14
    rsi = v8340;

    // 0x14207720b: mov r9, rsi
    r9 = v8662;

    // 0x142077215: add rdx, rcx
    rdx = v8642;

    // 0x142077231: mov r8, qword ptr [rbp - 0x90]
    r8 = v3124;

    // 0x142077238: sub r8, rcx
    r8 = t135;

    // 0x142077245: add r8, rsi
    r8 = t136;

    // 0x142077255: or rdx, qword ptr [rbp - 0x158]
    rdx = v2970;

    // 0x142077263: or rax, rdx
    rax = v8758;

    // 0x142077266: imul rax, r8
    rax = v8730;

    // 0x14207726a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3241;

    // 0x142077271: sub rdx, rax
    rdx = t137;

    // 0x142077274: sub rdx, rcx
    rdx = t138;

    // 0x142077277: add rdx, rsi
    rdx = t139;

    // 0x14207727e: sub r8, rdx
    r8 = v8730;

    // 0x142077284: add rax, rcx
    rax = t140;

    // 0x142077287: add rax, rdx
    rax = v8833;

    // 0x142077294: add rcx, rax
    rcx = t141;

    // 0x142077297: mov r10, rcx
    r10 = v8851;

    // 0x1420772a8: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3418;

    // 0x1420772af: mov rax, rdi
    rax = v8867;

    // 0x1420772b2: xor rax, rdx
    rax = v8865;

    // 0x1420772b9: mov rcx, rax
    rcx = v8878;

    // 0x1420772c0: mov rsi, rax
    rsi = v8878;

    // 0x1420772ca: add r10, r8
    r10 = v8859;

    // 0x1420772e3: mov rsi, rdi
    rsi = v8867;

    // 0x1420772e6: xor rsi, rax
    rsi = v8937;

    // 0x1420772ed: mov rcx, rsi
    rcx = v8948;

    // 0x1420772f4: mov rdi, rsi
    rdi = v8948;

    // 0x142077324: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2815;

    // 0x14207733d: mov r10, rdx
    r10 = v9016;

    // 0x142077396: mov r15, r10
    r15 = v9053;

    // 0x1420773ab: mov rbx, rsi
    rbx = v9044;

    // 0x1420773ff: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5224;

    // 0x142077406: mov rsi, rcx
    rsi = v9344;

    // 0x142077434: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3058;

    // 0x142077438: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3137;

    // 0x14207743f: sub rcx, rsi
    rcx = t142;

    // 0x14207744b: add rsi, rcx
    rsi = v9407;

    // 0x142077455: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2949;

    // 0x142077461: and ecx, esi
    rcx = t143;

    // 0x1420774c3: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9117;

    // 0x1420774ef: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9513;

    // 0x142077503: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2949;

    // 0x14207750a: add r9d, edx
    r9 = t144;

    // 0x14207750d: add r9d, eax
    r9 = t144;

    // 0x14207751f: and r9d, eax
    r9 = t145;

    // 0x142077522: shr rdx, 0x1f
    rdx = t146;

    // 0x142077526: mov ecx, edx
    rcx = t147;

    // 0x142077528: and ecx, eax
    rcx = t148;

    // 0x142077539: seta dil
    rdi = t149;

    // 0x14207753d: mov rax, qword ptr [rbp - 0xd8]
    rax = v2815;

    // 0x142077565: mov rbx, qword ptr [rbp - 0x170]
    rbx = v9236;

    // 0x142077570: mov rax, qword ptr [rbp - 0x48]
    rax = v9044;

    // 0x142077583: add edx, edi
    rdx = t150;

    // 0x1420775a3: mov rcx, qword ptr [rbp - 0x180]
    rcx = v9245;

    // 0x1420775ca: mov r10, qword ptr [rbp - 0x188]
    r10 = v9304;

    // 0x1420775f6: mov rax, qword ptr [rbp - 0x60]
    rax = v9513;

    // 0x142077663: add edx, eax
    rdx = t150;

    // 0x14207766a: and esi, edx
    rsi = t151;

    // 0x14207766c: shl rdx, 0x1f
    rdx = t152;

    // 0x142077670: or r9, rdx
    r9 = t153;

    // 0x142077673: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2949;

    // 0x14207767a: shr rcx, 0x3e
    rcx = t154;

    // 0x142077682: add r11b, cl
    r11 = t155;

    // 0x14207768b: seta dl
    rdx = t156;

    // 0x14207768e: add eax, edi
    rax = t157;

    // 0x142077695: sete al
    rax = t158;

    // 0x142077698: and dil, al
    rdi = t159;

    // 0x14207769b: or dil, dl
    rdi = t160;

    // 0x14207769e: add dil, r11b
    rdi = t161;

    // 0x1420776ab: and r9, rax
    r9 = t162;

    // 0x1420776ae: movzx eax, dil
    rax = t163;

    // 0x1420776b2: shl rax, 0x3e
    rax = t164;

    // 0x1420776b6: or r9, rax
    r9 = t165;

    // 0x1420776c3: imul rax, r9
    rax = t166;

    // 0x1420776c7: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9432;

    // 0x1420776ce: sub rax, rdx
    rax = t167;

    // 0x1420776d1: mov r15, qword ptr [rbp - 0x78]
    r15 = v7642;

    // 0x1420776e3: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v3163;

    // 0x1420776ea: imul rcx, r10
    rcx = t168;

    // 0x1420776ee: sub rcx, rdx
    rcx = t169;

    // 0x1420776f1: add rdx, rax
    rdx = v10412;

    // 0x1420776f4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9417;

    // 0x1420776f8: add rdi, rax
    rdi = v10424;

    // 0x1420776fb: sub rcx, rax
    rcx = v10436;

    // 0x1420776fe: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v7771;

    // 0x142077705: mov rax, rbx
    rax = v10470;

    // 0x142077708: or rax, qword ptr [rbp - 0x18]
    rax = v7982;

    // 0x142077713: sub rcx, rax
    rcx = v10462;

    // 0x142077720: add rsi, rcx
    rsi = t170;

    // 0x142077723: add rdx, rax
    rdx = v10444;

    // 0x142077726: sub rdi, rax
    rdi = v10481;

    // 0x14207772e: add rdx, rsi
    rdx = v10511;

    // 0x142077731: sub rdi, rsi
    rdi = v10519;

    // 0x142077734: mov r14, qword ptr [rbp - 0xa0]
    r14 = v8340;

    // 0x14207773f: add rdi, rdx
    rdi = v10531;

    // 0x142077746: mov rax, qword ptr [rbp - 0x140]
    rax = v3150;

    // 0x14207774d: mov rdx, rax
    rdx = v10572;

    // 0x142077750: shr rdx, 0x25
    rdx = t171;

    // 0x142077754: lea rcx, [rax + 0x10]
    rcx = t172;

    // 0x142077758: mov rdi, rax
    rdi = v10572;

    // 0x142077765: and rcx, rax
    rcx = t173;

    // 0x14207776c: adc edx, 0
    rdx = t174;

    // 0x14207776f: shl rdx, 0x25
    rdx = t175;

    // 0x142077773: or rdx, rcx
    rdx = t176;

    // 0x142077780: imul rcx, rdx
    rcx = t177;

    // 0x14207778e: imul rsi, rdx
    rsi = t178;

    // 0x142077792: add rsi, rdi
    rsi = t179;

    // 0x142077795: mov r9, qword ptr [rbp - 0x120]
    r9 = v2874;

    // 0x14207779c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4115;

    // 0x1420777a3: or rdx, r9
    rdx = v10647;

    // 0x1420777a6: or rdx, qword ptr [rbp - 0x1f0]
    rdx = v10651;

    // 0x1420777ad: or rdx, qword ptr [rbp - 0x1e8]
    rdx = v10658;

    // 0x1420777b4: or rdx, r14
    rdx = v10665;

    // 0x1420777b7: imul rdx, rsi
    rdx = v10639;

    // 0x1420777bb: add rdx, rcx
    rdx = t180;

    // 0x1420777c5: mov r11, qword ptr [rbp - 0x20]
    r11 = v5161;

    // 0x1420777c9: mov rcx, r11
    rcx = v10702;

    // 0x1420777cc: or rcx, r10
    rcx = v10430;

    // 0x1420777cf: lea rdx, [r11 + r10]
    rdx = v10430;

    // 0x1420777d3: mov rsi, rdx
    rsi = v10713;

    // 0x1420777d9: mov rcx, r10
    rcx = v10430;

    // 0x1420777dc: and rcx, rax
    rcx = t181;

    // 0x1420777df: and rsi, rax
    rsi = t182;

    // 0x1420777e2: shr r10, 0x25
    r10 = t183;

    // 0x1420777ed: or edi, r10d
    rdi = t184;

    // 0x1420777f3: adc r11d, r10d
    r11 = t185;

    // 0x1420777fc: sbb r11d, edi
    r11 = t186;

    // 0x1420777ff: shl r11, 0x25
    r11 = t187;

    // 0x142077803: or r11, rdx
    r11 = v10806;

    // 0x142077806: mov rax, r9
    rax = v10647;

    // 0x142077809: or rax, qword ptr [rbp - 0x1b0]
    rax = v10820;

    // 0x142077810: mov r10, qword ptr [rbp - 0x210]
    r10 = v3202;

    // 0x142077817: sub r10, r11
    r10 = t188;

    // 0x14207781a: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v8662;

    // 0x142077821: or rax, r8
    rax = v10822;

    // 0x14207782b: imul r10, rax
    r10 = v10831;

    // 0x14207782f: add r10, r11
    r10 = t189;

    // 0x142077844: add rcx, qword ptr [rbp - 0x88]
    rcx = v5224;

    // 0x14207784b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3418;

    // 0x142077852: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v9369;

    // 0x142077859: add rdx, r11
    rdx = v10887;

    // 0x14207785c: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3398;

    // 0x142077863: add rsi, r11
    rsi = v10887;

    // 0x142077866: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x14207786a: add rax, r11
    rax = v10887;

    // 0x142077871: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7391;

    // 0x142077875: mov r9, qword ptr [rbp - 0xb0]
    r9 = v9369;

    // 0x142077880: add rcx, r9
    rcx = v10877;

    // 0x142077883: sub rdx, r9
    rdx = v10889;

    // 0x142077886: sub rax, r9
    rax = v10909;

    // 0x142077889: sub rsi, r9
    rsi = v10899;

    // 0x14207788c: sub r11, r9
    r11 = v10917;

    // 0x142077893: add rcx, rdx
    rcx = v10933;

    // 0x142077896: sub rax, rdx
    rax = v10949;

    // 0x142077899: sub rsi, rdx
    rsi = v10957;

    // 0x14207789c: mov r9, r11
    r9 = v10965;

    // 0x14207789f: sub r9, rdx
    r9 = v11001;

    // 0x1420778a2: mov rdx, rax
    rdx = v10985;

    // 0x1420778a9: sub rsi, rdx
    rsi = v10993;

    // 0x1420778ac: mov r11, qword ptr [rbp - 0x18]
    r11 = v7982;

    // 0x1420778b4: sub r9, rdx
    r9 = v11003;

    // 0x1420778b7: add rdx, rsi
    rdx = v11027;

    // 0x1420778ba: sub r9, rsi
    r9 = v11031;

    // 0x1420778ca: add rcx, rdx
    rcx = v10977;

    // 0x1420778cd: sub rax, rdx
    rax = v10985;

    // 0x1420778d0: mov r13, qword ptr [rbp - 0x50]
    r13 = v8298;

    // 0x1420778d8: add rcx, rsi
    rcx = v11065;

    // 0x1420778db: sub rax, rsi
    rax = v11073;

    // 0x1420778e2: add rax, rcx
    rax = v11087;

    // 0x1420778e5: mov rcx, rdi
    rcx = v10925;

    // 0x1420778e8: or rcx, r11
    rcx = v11025;

    // 0x1420778eb: mov r14, r11
    r14 = v11025;

    // 0x1420778ee: or rcx, qword ptr [rbp - 0x1e0]
    rcx = v7283;

    // 0x1420778fc: or rcx, qword ptr [rbp - 0xe0]
    rcx = v11133;

    // 0x142077903: or rcx, r8
    rcx = v11140;

    // 0x142077906: or rcx, r15
    rcx = v11147;

    // 0x142077909: or rcx, rbx
    rcx = v11154;

    // 0x142077916: imul rdx, rcx
    rdx = v11168;

    // 0x142077927: imul rdi, qword ptr [rbp - 0xd0]
    rdi = v3215;

    // 0x14207792f: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3738;

    // 0x142077936: or rdx, qword ptr [rbp - 0x218]
    rdx = v3580;

    // 0x14207794b: mov r11, qword ptr [rbp - 0x228]
    r11 = v3228;

    // 0x142077952: imul rsi, r11
    rsi = t190;

    // 0x142077956: or rdx, qword ptr [rbp - 0x220]
    rdx = v3631;

    // 0x14207795d: mov r12, qword ptr [rbp - 0x200]
    r12 = v2673;

    // 0x142077964: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8502;

    // 0x14207796c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8686;

    // 0x142077978: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v8907;

    // 0x142077984: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10553;

    // 0x14207798d: mov rdx, qword ptr [rbp - 0x118]
    rdx = v10683;

    // 0x1420779b4: mov rdx, qword ptr [rbp - 0x158]
    rdx = v2970;

    // 0x1420779c0: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v8758;

    // 0x1420779cb: imul rdi, r11
    rdi = v11201;

    // 0x1420779d9: mov rdx, rdi
    rdx = v11343;

    // 0x1420779dc: imul rdx, r9
    rdx = t191;

    // 0x1420779e0: add rdx, rsi
    rdx = t192;

    // 0x1420779e3: imul rdi, rcx
    rdi = t193;

    // 0x1420779eb: imul rcx, r11
    rcx = t194;

    // 0x1420779ef: add rcx, rdi
    rcx = t195;

    // 0x1420779f2: mov rax, rdi
    rax = v11363;

    // 0x1420779f5: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2968;

    // 0x142077a04: mov r10, rsi
    r10 = v11392;

    // 0x142077a07: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2792;

    // 0x142077a0b: lea rsi, [rcx + rdi]
    rsi = v11373;

    // 0x142077a16: mov r8, rdi
    r8 = v11406;

    // 0x142077a1d: or rdi, r8
    rdi = v11415;

    // 0x142077a32: sub rcx, rsi
    rcx = v11373;

    // 0x142077a35: add rcx, r8
    rcx = t196;

    // 0x142077a38: imul r11, r9
    r11 = t197;

    // 0x142077a3c: sub rax, rsi
    rax = v11381;

    // 0x142077a3f: add rax, r11
    rax = t198;

    // 0x142077a42: add rsi, rdx
    rsi = v11355;

    // 0x142077a45: mov r11, r13
    r11 = v11081;

    // 0x142077a4c: sub rax, rcx
    rax = v11462;

    // 0x142077a4f: add rsi, rcx
    rsi = v11470;

    // 0x142077a52: mov r14, qword ptr [rbp - 0xa0]
    r14 = v8340;

    // 0x142077a5d: add rsi, rax
    rsi = v11492;

    // 0x142077a68: mov rax, qword ptr [rbp - 0x230]
    rax = v3254;

    // 0x142077a6f: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5340;

    // 0x142077a76: sub rax, rcx
    rax = v11525;

    // 0x142077a79: imul rax, qword ptr [rbp - 0x120]
    rax = v11529;

    // 0x142077a81: add rax, rcx
    rax = v11537;

    // 0x142077a8c: mov r8, qword ptr [rbp - 0x100]
    r8 = v3189;

    // 0x142077a93: mov rcx, r8
    rcx = v11560;

    // 0x142077a96: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7034;

    // 0x142077aad: mov r13, qword ptr [rbp - 0x10]
    r13 = v7391;

    // 0x142077ab5: add rax, rdx
    rax = v11564;

    // 0x142077ab8: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7367;

    // 0x142077ad3: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v7840;

    // 0x142077add: sub rdx, rcx
    rdx = v11624;

    // 0x142077af1: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v7937;

    // 0x142077afb: sub rdx, rcx
    rdx = v11656;

    // 0x142077afe: sub rdx, rsi
    rdx = v11664;

    // 0x142077b18: mov r10, qword ptr [rbp - 0x38]
    r10 = v7338;

    // 0x142077b20: add rdx, r8
    rdx = v11560;

    // 0x142077b26: add r8, qword ptr [rbp - 0x1c8]
    r8 = t199;

    // 0x142077b31: sub r8, rcx
    r8 = v11714;

    // 0x142077b34: sub r8, rsi
    r8 = v11726;

    // 0x142077b37: sub r8, rdi
    r8 = v11734;

    // 0x142077b44: add r9, r8
    r9 = t200;

    // 0x142077b4e: add rax, rcx
    rax = v11760;

    // 0x142077b51: add rax, rsi
    rax = v11768;

    // 0x142077b54: add rax, rdi
    rax = v11776;

    // 0x142077b68: add rcx, r9
    rcx = v11794;

    // 0x142077b8b: lea rsi, [rax + rcx]
    rsi = v11831;

    // 0x142077b93: sub rax, rsi
    rax = v11827;

    // 0x142077ba0: add rdi, rax
    rdi = v11847;

    // 0x142077ba7: sub rax, rdi
    rax = v11839;

    // 0x142077bb4: add r8, rax
    r8 = v11869;

    // 0x142077bc2: sub rax, r8
    rax = v11861;

    // 0x142077bcf: add r9, rax
    r9 = v11899;

    // 0x142077bd7: sub rax, r9
    rax = v11891;

    // 0x142077be4: add r10, rax
    r10 = v11921;

    // 0x142077beb: sub rax, r10
    rax = v11913;

    // 0x142077bee: add rax, rcx
    rax = v11831;

    // 0x142077bf5: add rdx, rsi
    rdx = v11698;

    // 0x142077bf8: add rdx, rdi
    rdx = v11955;

    // 0x142077bfb: add rdx, r8
    rdx = v11963;

    // 0x142077bfe: add rdx, r9
    rdx = v11971;

    // 0x142077c01: add rdx, r10
    rdx = v11979;

    // 0x142077c04: add rdx, rax
    rdx = v11987;

    // 0x142077c1f: pop rbp
    rbp = v2057;

    // 0x140410f97: mov rsp, r12
    rsp = v11214;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11229;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11242;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11255;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11268;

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
    r9 = v10863;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11107;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11184;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11506;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11541;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140410fa7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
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
    *(uint8_t*)0x7fff001fee77 = t208;
    *(uint8_t*)0x7fff001fee76 = t209;
    *(uint8_t*)0x7fff001fee75 = t210;
    *(uint8_t*)0x7fff001fee74 = t211;
    *(uint8_t*)0x7fff001fee73 = t212;
    *(uint8_t*)0x7fff001fee72 = t213;
    *(uint8_t*)0x7fff001fee71 = t214;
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
    *(uint8_t*)0x7fff001fee97 = t215;
    *(uint8_t*)0x7fff001fee96 = t216;
    *(uint8_t*)0x7fff001fee95 = t217;
    *(uint8_t*)0x7fff001fee94 = t218;
    *(uint8_t*)0x7fff001fee93 = t219;
    *(uint8_t*)0x7fff001fee92 = t220;
    *(uint8_t*)0x7fff001fee91 = t221;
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
    *(uint8_t*)0x7fff001feecf = t222;
    *(uint8_t*)0x7fff001feece = t223;
    *(uint8_t*)0x7fff001feecd = t224;
    *(uint8_t*)0x7fff001feecc = t225;
    *(uint8_t*)0x7fff001feecb = t226;
    *(uint8_t*)0x7fff001feeca = t227;
    *(uint8_t*)0x7fff001feec9 = t228;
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
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001fef2f = t236;
    *(uint8_t*)0x7fff001fef2e = t237;
    *(uint8_t*)0x7fff001fef2d = t238;
    *(uint8_t*)0x7fff001fef2c = t239;
    *(uint8_t*)0x7fff001fef2b = t240;
    *(uint8_t*)0x7fff001fef2a = t241;
    *(uint8_t*)0x7fff001fef29 = t242;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t243;
    *(uint8_t*)0x7fff001fef3e = t244;
    *(uint8_t*)0x7fff001fef3d = t245;
    *(uint8_t*)0x7fff001fef3c = t246;
    *(uint8_t*)0x7fff001fef3b = t247;
    *(uint8_t*)0x7fff001fef3a = t248;
    *(uint8_t*)0x7fff001fef39 = t249;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t250;
    *(uint8_t*)0x7fff001fef46 = t251;
    *(uint8_t*)0x7fff001fef45 = t252;
    *(uint8_t*)0x7fff001fef44 = t253;
    *(uint8_t*)0x7fff001fef43 = t254;
    *(uint8_t*)0x7fff001fef42 = t255;
    *(uint8_t*)0x7fff001fef41 = t256;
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
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint8_t*)0x7fff001fef97 = t264;
    *(uint8_t*)0x7fff001fef96 = t265;
    *(uint8_t*)0x7fff001fef95 = t266;
    *(uint8_t*)0x7fff001fef94 = t267;
    *(uint8_t*)0x7fff001fef93 = t268;
    *(uint8_t*)0x7fff001fef92 = t269;
    *(uint8_t*)0x7fff001fef91 = t270;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t271;
    *(uint8_t*)0x7fff001fef9e = t272;
    *(uint8_t*)0x7fff001fef9d = t273;
    *(uint8_t*)0x7fff001fef9c = t274;
    *(uint8_t*)0x7fff001fef9b = t275;
    *(uint8_t*)0x7fff001fef9a = t276;
    *(uint8_t*)0x7fff001fef99 = t277;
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
    *(uint8_t*)0x7fff001fefb7 = t278;
    *(uint8_t*)0x7fff001fefb6 = t279;
    *(uint8_t*)0x7fff001fefb5 = t280;
    *(uint8_t*)0x7fff001fefb4 = t281;
    *(uint8_t*)0x7fff001fefb3 = t282;
    *(uint8_t*)0x7fff001fefb2 = t283;
    *(uint8_t*)0x7fff001fefb1 = t284;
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

    // 0x140485d22: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142ba4a2f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142ba4a40: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142076073: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420760a4: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x1420760a8: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v2815;

    // 0x1420760cb: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x7da0109af473e075;

    // 0x1420760d2: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v2874;

    // 0x1420760e5: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x7da0109af473e076;

    // 0x1420760ef: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2904;

    // 0x1420760ff: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xe3ef9f9953169d96;

    // 0x142076106: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2936;

    // 0x14207611e: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xe3ef9f9953169d95;

    // 0x14207612b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2970;

    // 0x142076145: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t285;
    *(uint8_t*)0x7fff001fedee = t286;
    *(uint8_t*)0x7fff001feded = t287;
    *(uint8_t*)0x7fff001fedec = t288;
    *(uint8_t*)0x7fff001fedeb = t289;
    *(uint8_t*)0x7fff001fedea = t290;
    *(uint8_t*)0x7fff001fede9 = t291;
    *(uint64_t*)0x7fff001fede8 = v2999;

    // 0x14207615c: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3036;

    // 0x14207616b: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t292;
    *(uint8_t*)0x7fff001fedde = t293;
    *(uint8_t*)0x7fff001feddd = t294;
    *(uint8_t*)0x7fff001feddc = t295;
    *(uint8_t*)0x7fff001feddb = t296;
    *(uint8_t*)0x7fff001fedda = t297;
    *(uint8_t*)0x7fff001fedd9 = t298;
    *(uint64_t*)0x7fff001fedd8 = v3058;

    // 0x14207616f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t299;
    *(uint8_t*)0x7fff001fed6e = t300;
    *(uint8_t*)0x7fff001fed6d = t301;
    *(uint8_t*)0x7fff001fed6c = t302;
    *(uint8_t*)0x7fff001fed6b = t303;
    *(uint8_t*)0x7fff001fed6a = t304;
    *(uint8_t*)0x7fff001fed69 = t305;
    *(uint64_t*)0x7fff001fed68 = v2949;

    // 0x142076180: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xe4;
    *(uint8_t*)0x7fff001fecd6 = 0x7c;
    *(uint8_t*)0x7fff001fecd5 = 0xa8;
    *(uint8_t*)0x7fff001fecd4 = 0xf4;
    *(uint8_t*)0x7fff001fecd3 = 0xc7;
    *(uint8_t*)0x7fff001fecd2 = 0xa2;
    *(uint8_t*)0x7fff001fecd1 = 0x59;
    *(uint64_t*)0x7fff001fecd0 = v3098;

    // 0x14207618c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t306;
    *(uint8_t*)0x7fff001fed2e = t307;
    *(uint8_t*)0x7fff001fed2d = t308;
    *(uint8_t*)0x7fff001fed2c = t309;
    *(uint8_t*)0x7fff001fed2b = t310;
    *(uint8_t*)0x7fff001fed2a = t311;
    *(uint8_t*)0x7fff001fed29 = t312;
    *(uint64_t*)0x7fff001fed28 = v3111;

    // 0x142076198: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t313;
    *(uint8_t*)0x7fff001feda6 = t314;
    *(uint8_t*)0x7fff001feda5 = t315;
    *(uint8_t*)0x7fff001feda4 = t316;
    *(uint8_t*)0x7fff001feda3 = t317;
    *(uint8_t*)0x7fff001feda2 = t318;
    *(uint8_t*)0x7fff001feda1 = t319;
    *(uint64_t*)0x7fff001feda0 = v3124;

    // 0x1420761a4: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3137;

    // 0x1420761b0: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t320;
    *(uint8_t*)0x7fff001fecf6 = t321;
    *(uint8_t*)0x7fff001fecf5 = t322;
    *(uint8_t*)0x7fff001fecf4 = t323;
    *(uint8_t*)0x7fff001fecf3 = t324;
    *(uint8_t*)0x7fff001fecf2 = t325;
    *(uint8_t*)0x7fff001fecf1 = t326;
    *(uint64_t*)0x7fff001fecf0 = v3150;

    // 0x1420761bf: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t327;
    *(uint8_t*)0x7fff001fec3e = t328;
    *(uint8_t*)0x7fff001fec3d = t329;
    *(uint8_t*)0x7fff001fec3c = t330;
    *(uint8_t*)0x7fff001fec3b = t331;
    *(uint8_t*)0x7fff001fec3a = t332;
    *(uint8_t*)0x7fff001fec39 = t333;
    *(uint64_t*)0x7fff001fec38 = v3163;

    // 0x1420761ce: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3176;

    // 0x1420761da: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3189;

    // 0x1420761e9: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t334;
    *(uint8_t*)0x7fff001fec26 = t335;
    *(uint8_t*)0x7fff001fec25 = t336;
    *(uint8_t*)0x7fff001fec24 = t337;
    *(uint8_t*)0x7fff001fec23 = t338;
    *(uint8_t*)0x7fff001fec22 = t339;
    *(uint8_t*)0x7fff001fec21 = t340;
    *(uint64_t*)0x7fff001fec20 = v3202;

    // 0x1420761f8: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t341;
    *(uint8_t*)0x7fff001fed66 = t342;
    *(uint8_t*)0x7fff001fed65 = t343;
    *(uint8_t*)0x7fff001fed64 = t344;
    *(uint8_t*)0x7fff001fed63 = t345;
    *(uint8_t*)0x7fff001fed62 = t346;
    *(uint8_t*)0x7fff001fed61 = t347;
    *(uint64_t*)0x7fff001fed60 = v3215;

    // 0x142076207: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = t348;
    *(uint8_t*)0x7fff001fec0e = t349;
    *(uint8_t*)0x7fff001fec0d = t350;
    *(uint8_t*)0x7fff001fec0c = t351;
    *(uint8_t*)0x7fff001fec0b = t352;
    *(uint8_t*)0x7fff001fec0a = t353;
    *(uint8_t*)0x7fff001fec09 = t354;
    *(uint64_t*)0x7fff001fec08 = v3228;

    // 0x142076216: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t355;
    *(uint8_t*)0x7fff001fed9e = t356;
    *(uint8_t*)0x7fff001fed9d = t357;
    *(uint8_t*)0x7fff001fed9c = t358;
    *(uint8_t*)0x7fff001fed9b = t359;
    *(uint8_t*)0x7fff001fed9a = t360;
    *(uint8_t*)0x7fff001fed99 = t361;
    *(uint64_t*)0x7fff001fed98 = v3241;

    // 0x142076225: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = t362;
    *(uint8_t*)0x7fff001fec06 = t363;
    *(uint8_t*)0x7fff001fec05 = t364;
    *(uint8_t*)0x7fff001fec04 = t365;
    *(uint8_t*)0x7fff001fec03 = t366;
    *(uint8_t*)0x7fff001fec02 = t367;
    *(uint8_t*)0x7fff001fec01 = t368;
    *(uint64_t*)0x7fff001fec00 = v3254;

    // 0x14207626d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t369;
    *(uint8_t*)0x7fff001fedf6 = t370;
    *(uint8_t*)0x7fff001fedf5 = t371;
    *(uint8_t*)0x7fff001fedf4 = t372;
    *(uint8_t*)0x7fff001fedf3 = t373;
    *(uint8_t*)0x7fff001fedf2 = t374;
    *(uint8_t*)0x7fff001fedf1 = t375;
    *(uint64_t*)0x7fff001fedf0 = v3320;

    // 0x142076294: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x36;
    *(uint8_t*)0x7fff001fed7e = 0xf;
    *(uint8_t*)0x7fff001fed7d = 0x12;
    *(uint8_t*)0x7fff001fed7c = 0xf;
    *(uint8_t*)0x7fff001fed7b = 0xca;
    *(uint8_t*)0x7fff001fed7a = 0x28;
    *(uint8_t*)0x7fff001fed79 = 0xd7;
    *(uint64_t*)0x7fff001fed78 = v2968;

    // 0x1420762a7: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3398;

    // 0x142076319: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3418;

    // 0x142076348: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3580;

    // 0x142076359: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3516;

    // 0x14207636d: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3631;

    // 0x142076379: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3649;

    // 0x1420763bf: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3738;

    // 0x1420763d3: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3760;

    // 0x14207646d: mov qword ptr [rbp - 0x200], r12
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x7f;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x1f;
    *(uint8_t*)0x7fff001fec31 = 0xee;
    *(uint64_t*)0x7fff001fec30 = v2673;

    // 0x1420764b3: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4017;

    // 0x1420764e9: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3963;

    // 0x142076504: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v4115;

    // 0x14207654e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207655c: mov qword ptr [rdx + rdi], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4217;

    // 0x142076564: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4232;

    // 0x1420765c4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4337;

    // 0x1420765eb: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4388;

    // 0x1420765f5: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4260;

    // 0x14207668a: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xba;
    *(uint8_t*)0x7fff001fedce = 0xe4;
    *(uint8_t*)0x7fff001fedcd = 0x41;
    *(uint8_t*)0x7fff001fedcc = 0xad;
    *(uint64_t*)0x7fff001fedc8 = v4588;

    // 0x1420766ab: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4636;

    // 0x142076718: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142076720: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207675b: cmp r14, r12
    *(bytes<0>*)<sym> = v4668;

    // 0x142076762: cmp rdx, r12
    *(bytes<0>*)<sym> = v4710;

    // 0x1420767c1: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420767cb: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420767de: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420767ec: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207682f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd7;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xbe;
    *(uint8_t*)0x7fff001fedac = 0x32;
    *(uint8_t*)0x7fff001fedab = 0x15;
    *(uint8_t*)0x7fff001fedaa = 0x90;
    *(uint8_t*)0x7fff001feda9 = 0xb5;
    *(uint64_t*)0x7fff001feda8 = v5224;

    // 0x142076856: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5161;

    // 0x142076861: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1420768a5: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420768bf: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5340;

    // 0x1420768d5: or r11d, edx
    *(bytes<0>*)<sym> = t376;

    // 0x1420768d8: add r15d, edx
    *(bytes<0>*)<sym> = t377;

    // 0x1420768de: sub r15d, r11d
    *(bytes<0>*)<sym> = t378;

    // 0x1420768e3: add esi, edx
    *(bytes<0>*)<sym> = t376;

    // 0x1420768ea: add r15d, r10d
    *(bytes<0>*)<sym> = t379;

    // 0x142076911: and ebx, esi
    *(bytes<0>*)<sym> = t380;

    // 0x14207691c: and r10d, esi
    *(bytes<0>*)<sym> = t381;

    // 0x14207691f: mov dword ptr [rbp - 0x80], r10d
    *(uint8_t*)0x7fff001fedb3 = t382;
    *(uint8_t*)0x7fff001fedb2 = t383;
    *(uint8_t*)0x7fff001fedb1 = t384;
    *(uint32_t*)0x7fff001fedb0 = v5624;

    // 0x142076923: and r15d, esi
    *(bytes<0>*)<sym> = t381;

    // 0x142076939: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142076949: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x142076953: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x14207695c: cmp eax, ebx
    *(bytes<0>*)<sym> = t385;

    // 0x142076961: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5741;

    // 0x142076984: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207698b: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142076991: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5822;

    // 0x1420769b0: cmp ecx, r14d
    *(bytes<0>*)<sym> = t386;

    // 0x1420769b6: mov edx, eax
    *(bytes<0>*)<sym> = t387;

    // 0x1420769b8: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = t387;

    // 0x1420769c0: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = t385;

    // 0x1420769c6: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = t388;

    // 0x1420769cc: or r12d, r9d
    *(bytes<0>*)<sym> = t389;

    // 0x1420769cf: add r12d, eax
    *(bytes<0>*)<sym> = t390;

    // 0x1420769d2: mov eax, r9d
    *(bytes<0>*)<sym> = t389;

    // 0x1420769d8: sub eax, r12d
    *(bytes<0>*)<sym> = t391;

    // 0x1420769de: sub eax, r11d
    *(bytes<0>*)<sym> = t392;

    // 0x1420769ea: lea r9d, [rcx + rdi]
    *(bytes<0>*)<sym> = t393;

    // 0x1420769ee: add r9d, edx
    *(bytes<0>*)<sym> = t394;

    // 0x1420769f3: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420769f9: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x142076a07: add r9d, edx
    *(bytes<0>*)<sym> = t395;

    // 0x142076a0a: add r9d, eax
    *(bytes<0>*)<sym> = t396;

    // 0x142076a19: add eax, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x142076a1b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t398;
    *(uint8_t*)0x7fff001fed46 = t399;
    *(uint8_t*)0x7fff001fed45 = t400;
    *(uint8_t*)0x7fff001fed44 = t401;
    *(uint8_t*)0x7fff001fed43 = t402;
    *(uint8_t*)0x7fff001fed42 = t403;
    *(uint8_t*)0x7fff001fed41 = t404;
    *(uint64_t*)0x7fff001fed40 = v6089;

    // 0x142076a27: sub edi, r12d
    *(bytes<0>*)<sym> = t405;

    // 0x142076a4a: and r14d, eax
    *(bytes<0>*)<sym> = t406;

    // 0x142076a50: and r8d, eax
    *(bytes<0>*)<sym> = t407;

    // 0x142076a56: and edx, eax
    *(bytes<0>*)<sym> = t408;

    // 0x142076a58: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = t409;
    *(uint8_t*)0x7fff001fed4a = t410;
    *(uint8_t*)0x7fff001fed49 = t411;
    *(uint32_t*)0x7fff001fed48 = v6204;

    // 0x142076a5e: and ecx, eax
    *(bytes<0>*)<sym> = t408;

    // 0x142076a60: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = t412;
    *(uint8_t*)0x7fff001fedb2 = t413;
    *(uint8_t*)0x7fff001fedb1 = t414;
    *(uint32_t*)0x7fff001fedb0 = v6219;

    // 0x142076a79: cmp dword ptr [rbp - 0x60], esi
    *(bytes<0>*)<sym> = 0x80020000;

    // 0x142076a7f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t415;
    *(uint8_t*)0x7fff001fedd6 = t416;
    *(uint8_t*)0x7fff001fedd5 = t417;
    *(uint8_t*)0x7fff001fedd4 = t418;
    *(uint8_t*)0x7fff001fedd3 = t412;
    *(uint8_t*)0x7fff001fedd2 = t413;
    *(uint8_t*)0x7fff001fedd1 = t414;
    *(uint64_t*)0x7fff001fedd0 = v6260;

    // 0x142076a89: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x20000;

    // 0x142076a97: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x80020000;

    // 0x142076aad: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6328;

    // 0x142076ab6: test dword ptr [rbp - 0xf0], 0x7fffffff
    *(bytes<0>*)<sym> = t406;

    // 0x142076acb: cmp dword ptr [rbp - 4], r14d
    *(bytes<0>*)<sym> = t419;

    // 0x142076ad6: cmp r8d, r14d
    *(bytes<0>*)<sym> = t420;

    // 0x142076adc: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = t421;

    // 0x142076ae7: mov r14d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t388;

    // 0x142076af1: cmp r10d, edx
    *(bytes<0>*)<sym> = t422;

    // 0x142076af8: mov ecx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t387;

    // 0x142076afe: add edi, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x142076b00: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t424;

    // 0x142076b0e: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t425;

    // 0x142076b20: lea r10d, [rdx + r9]
    *(bytes<0>*)<sym> = t426;

    // 0x142076b3a: mov ecx, r8d
    *(bytes<0>*)<sym> = t427;

    // 0x142076b46: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142076b58: cmp dword ptr [rbp - 0x80], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142076b7c: movzx eax, al
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x142076bbe: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x1e;
    *(uint8_t*)0x7fff001fedb6 = 0xfa;
    *(uint8_t*)0x7fff001fedb5 = 0xb6;
    *(uint8_t*)0x7fff001fedb4 = 0xf6;
    *(uint8_t*)0x7fff001fedb3 = 0x9b;
    *(uint8_t*)0x7fff001fedb2 = 0x30;
    *(uint8_t*)0x7fff001fedb1 = 0x6d;
    *(uint64_t*)0x7fff001fedb0 = v6713;

    // 0x142076c19: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t430;
    *(uint8_t*)0x7fff001fedf6 = t431;
    *(uint8_t*)0x7fff001fedf5 = t432;
    *(uint8_t*)0x7fff001fedf4 = t433;
    *(uint8_t*)0x7fff001fedf3 = t434;
    *(uint8_t*)0x7fff001fedf2 = t435;
    *(uint8_t*)0x7fff001fedf1 = t436;
    *(uint64_t*)0x7fff001fedf0 = v6835;

    // 0x142076c55: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t437;
    *(uint8_t*)0x7fff001fedee = t438;
    *(uint8_t*)0x7fff001feded = t439;
    *(uint8_t*)0x7fff001fedec = t440;
    *(uint8_t*)0x7fff001fedeb = t441;
    *(uint8_t*)0x7fff001fedea = t442;
    *(uint8_t*)0x7fff001fede9 = t443;
    *(uint64_t*)0x7fff001fede8 = v6902;

    // 0x142076cc1: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xf5;
    *(uint8_t*)0x7fff001fed3e = 0xc5;
    *(uint8_t*)0x7fff001fed3d = 0x37;
    *(uint8_t*)0x7fff001fed3c = 0x22;
    *(uint8_t*)0x7fff001fed3b = 0x8e;
    *(uint8_t*)0x7fff001fed3a = 0x69;
    *(uint8_t*)0x7fff001fed39 = 0x1b;
    *(uint64_t*)0x7fff001fed38 = v7034;

    // 0x142076cea: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7085;

    // 0x142076d33: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7172;

    // 0x142076d81: cmp r9, rax
    *(bytes<0>*)<sym> = 0x86e9fd53624ac919;

    // 0x142076d87: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v7283;

    // 0x142076dbe: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7338;

    // 0x142076dd0: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x88;
    *(uint8_t*)0x7fff001fed46 = 0xb9;
    *(uint8_t*)0x7fff001fed45 = 0x4b;
    *(uint8_t*)0x7fff001fed44 = 0xc4;
    *(uint8_t*)0x7fff001fed43 = 0xd7;
    *(uint8_t*)0x7fff001fed42 = 0xdd;
    *(uint8_t*)0x7fff001fed41 = 0xfe;
    *(uint64_t*)0x7fff001fed40 = v7367;

    // 0x142076de1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7391;

    // 0x142076ebe: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7642;

    // 0x142076f00: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0xff;
    *(uint8_t*)0x7fff001ff00d = 0xbe;
    *(uint8_t*)0x7fff001ff00c = 0x32;
    *(uint8_t*)0x7fff001ff00b = 0x15;
    *(uint8_t*)0x7fff001ff00a = 0x90;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v6825;

    // 0x142076f1e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5c60d0f625f40edb;

    // 0x142076f35: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7771;

    // 0x142076f68: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0xb5;
    *(uint8_t*)0x7fff001fec5e = 0xfe;
    *(uint8_t*)0x7fff001fec5d = 0xd;
    *(uint8_t*)0x7fff001fec5c = 0xc0;
    *(uint8_t*)0x7fff001fec5b = 0xb5;
    *(uint8_t*)0x7fff001fec5a = 0x55;
    *(uint8_t*)0x7fff001fec59 = 0xe5;
    *(uint64_t*)0x7fff001fec58 = v7840;

    // 0x142076fb9: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x71;
    *(uint8_t*)0x7fff001fec66 = 0x57;
    *(uint8_t*)0x7fff001fec65 = 0xe9;
    *(uint8_t*)0x7fff001fec64 = 0x40;
    *(uint8_t*)0x7fff001fec63 = 0xba;
    *(uint8_t*)0x7fff001fec62 = 0xd8;
    *(uint8_t*)0x7fff001fec61 = 0x55;
    *(uint64_t*)0x7fff001fec60 = v7937;

    // 0x142076fe2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7982;

    // 0x1420770fb: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8298;

    // 0x14207713c: mov qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = t444;
    *(uint8_t*)0x7fff001fec6e = t445;
    *(uint8_t*)0x7fff001fec6d = t446;
    *(uint8_t*)0x7fff001fec6c = t447;
    *(uint8_t*)0x7fff001fec6b = t448;
    *(uint8_t*)0x7fff001fec6a = t449;
    *(uint8_t*)0x7fff001fec69 = t450;
    *(uint64_t*)0x7fff001fec68 = v8391;

    // 0x14207716c: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8340;

    // 0x142077187: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0xff;
    *(uint8_t*)0x7fff001fee06 = 0xd5;
    *(uint8_t*)0x7fff001fee05 = 0x57;
    *(uint8_t*)0x7fff001fee04 = 0xf6;
    *(uint8_t*)0x7fff001fee03 = 0xba;
    *(uint8_t*)0x7fff001fee02 = 0x5e;
    *(uint8_t*)0x7fff001fee01 = 0x3a;
    *(uint64_t*)0x7fff001fee00 = v8502;

    // 0x14207719e: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v8535;

    // 0x14207720e: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8662;

    // 0x142077218: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t451;
    *(uint8_t*)0x7fff001fed2e = t452;
    *(uint8_t*)0x7fff001fed2d = t453;
    *(uint8_t*)0x7fff001fed2c = t454;
    *(uint8_t*)0x7fff001fed2b = t455;
    *(uint8_t*)0x7fff001fed2a = t456;
    *(uint8_t*)0x7fff001fed29 = t457;
    *(uint64_t*)0x7fff001fed28 = v8686;

    // 0x14207724e: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8740;

    // 0x14207725c: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8758;

    // 0x1420772cd: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = t458;
    *(uint8_t*)0x7fff001fec7e = t459;
    *(uint8_t*)0x7fff001fec7d = t460;
    *(uint8_t*)0x7fff001fec7c = t461;
    *(uint8_t*)0x7fff001fec7b = t462;
    *(uint8_t*)0x7fff001fec7a = t463;
    *(uint8_t*)0x7fff001fec79 = t464;
    *(uint64_t*)0x7fff001fec78 = v8907;

    // 0x142077350: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v9044;

    // 0x14207736d: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9117;

    // 0x1420773bc: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9245;

    // 0x1420773c6: mov dword ptr [rbp - 0x128], r11d
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x74;
    *(uint8_t*)0x7fff001fed08 = 0x5;
    *(uint32_t*)0x7fff001fed08 = 0x7405;

    // 0x1420773d1: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9269;

    // 0x1420773da: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x38;
    *(uint64_t*)0x7fff001fecc0 = v9236;

    // 0x1420773e1: mov dword ptr [rbp - 0x12c], r14d
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x1420773ec: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v9304;

    // 0x14207740e: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9348;

    // 0x142077426: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x28;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x41;
    *(uint8_t*)0x7fff001fec94 = 0xcd;
    *(uint8_t*)0x7fff001fec93 = 0xea;
    *(uint8_t*)0x7fff001fec92 = 0x6f;
    *(uint8_t*)0x7fff001fec91 = 0x4a;
    *(uint64_t*)0x7fff001fec90 = v9369;

    // 0x14207742d: add qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x28;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x41;
    *(uint8_t*)0x7fff001fed84 = 0xcd;
    *(uint8_t*)0x7fff001fed83 = 0xea;
    *(uint8_t*)0x7fff001fed82 = 0x6f;
    *(uint8_t*)0x7fff001fed81 = 0x4a;
    *(uint64_t*)0x7fff001fed80 = v9369;

    // 0x142077447: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9417;

    // 0x14207744e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v9432;

    // 0x142077461: and ecx, esi
    *(bytes<0>*)<sym> = t465;

    // 0x142077463: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fed0f = t466;
    *(uint8_t*)0x7fff001fed0e = t467;
    *(uint8_t*)0x7fff001fed0d = t468;
    *(uint8_t*)0x7fff001fed0c = t469;
    *(uint32_t*)0x7fff001fed0c = v9455;

    // 0x142077488: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9513;

    // 0x142077497: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9537;

    // 0x1420774ca: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9601;

    // 0x1420774d0: cmp dword ptr [rbp - 0x68], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420774d6: mov dword ptr [rbp - 0x134], ebx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x1420774de: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420774e4: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x14207750a: add r9d, edx
    *(bytes<0>*)<sym> = t470;

    // 0x142077517: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14207751f: and r9d, eax
    *(bytes<0>*)<sym> = t471;

    // 0x142077526: mov ecx, edx
    *(bytes<0>*)<sym> = t472;

    // 0x142077528: and ecx, eax
    *(bytes<0>*)<sym> = t473;

    // 0x14207752a: mov dword ptr [rbp - 0x138], ecx
    *(uint8_t*)0x7fff001fecfb = t474;
    *(uint8_t*)0x7fff001fecfa = t475;
    *(uint8_t*)0x7fff001fecf9 = t476;
    *(uint8_t*)0x7fff001fecf8 = t477;
    *(uint32_t*)0x7fff001fecf8 = v9789;

    // 0x142077532: cmp dword ptr [rbp - 0x124], r9d
    *(bytes<0>*)<sym> = t478;

    // 0x14207754c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9830;

    // 0x14207755a: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14207757f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9877;

    // 0x142077583: add edx, edi
    *(bytes<0>*)<sym> = t479;

    // 0x14207758a: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x142077591: shr dword ptr [rbp - 0x90], 0xf
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x14207759c: shr dword ptr [rbp - 0x98], 0xf
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1420775ba: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420775c0: mov dword ptr [rbp - 8], r10d
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1420775e3: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207761b: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142077647: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207764e: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142077654: cmp dword ptr [rbp - 0x68], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207766a: and esi, edx
    *(bytes<0>*)<sym> = t480;

    // 0x142077685: cmp dword ptr [rbp - 0x138], esi
    *(bytes<0>*)<sym> = t481;

    // 0x14207768e: add eax, edi
    *(bytes<0>*)<sym> = t482;

    // 0x142077690: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t483;

    // 0x1420776ae: movzx eax, dil
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x142077742: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v10553;

    // 0x142077768: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t486;

    // 0x14207776c: adc edx, 0
    *(bytes<0>*)<sym> = t487;

    // 0x1420777be: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t488;
    *(uint8_t*)0x7fff001fed1e = t489;
    *(uint8_t*)0x7fff001fed1d = t490;
    *(uint8_t*)0x7fff001fed1c = t491;
    *(uint8_t*)0x7fff001fed1b = t492;
    *(uint8_t*)0x7fff001fed1a = t493;
    *(uint8_t*)0x7fff001fed19 = t494;
    *(uint64_t*)0x7fff001fed18 = v10683;

    // 0x1420777ed: or edi, r10d
    *(bytes<0>*)<sym> = t495;

    // 0x1420777f0: cmp rsi, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x1420777f3: adc r11d, r10d
    *(bytes<0>*)<sym> = t497;

    // 0x1420777f9: cmp rsi, rdx
    *(bytes<0>*)<sym> = v10734;

    // 0x1420777fc: sbb r11d, edi
    *(bytes<0>*)<sym> = t498;

    // 0x142077824: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10841;

    // 0x142077968: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0xff;
    *(uint8_t*)0x7fff001fee46 = 0xd5;
    *(uint8_t*)0x7fff001fee45 = 0x57;
    *(uint8_t*)0x7fff001fee44 = 0xf6;
    *(uint8_t*)0x7fff001fee43 = 0xba;
    *(uint8_t*)0x7fff001fee42 = 0x5e;
    *(uint8_t*)0x7fff001fee41 = 0x3a;
    *(uint64_t*)0x7fff001fee40 = v11216;

    // 0x142077973: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t499;
    *(uint8_t*)0x7fff001fee4e = t500;
    *(uint8_t*)0x7fff001fee4d = t501;
    *(uint8_t*)0x7fff001fee4c = t502;
    *(uint8_t*)0x7fff001fee4b = t503;
    *(uint8_t*)0x7fff001fee4a = t504;
    *(uint8_t*)0x7fff001fee49 = t505;
    *(uint64_t*)0x7fff001fee48 = v11229;

    // 0x14207797f: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t506;
    *(uint8_t*)0x7fff001fee76 = t507;
    *(uint8_t*)0x7fff001fee75 = t508;
    *(uint8_t*)0x7fff001fee74 = t509;
    *(uint8_t*)0x7fff001fee73 = t510;
    *(uint8_t*)0x7fff001fee72 = t511;
    *(uint8_t*)0x7fff001fee71 = t512;
    *(uint64_t*)0x7fff001fee70 = v11242;

    // 0x142077988: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v11255;

    // 0x142077994: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t513;
    *(uint8_t*)0x7fff001fee96 = t514;
    *(uint8_t*)0x7fff001fee95 = t515;
    *(uint8_t*)0x7fff001fee94 = t516;
    *(uint8_t*)0x7fff001fee93 = t517;
    *(uint8_t*)0x7fff001fee92 = t518;
    *(uint8_t*)0x7fff001fee91 = t519;
    *(uint64_t*)0x7fff001fee90 = v11268;

    // 0x142077999: mov qword ptr [r12 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t520;
    *(uint8_t*)0x7fff001fef2e = t521;
    *(uint8_t*)0x7fff001fef2d = t522;
    *(uint8_t*)0x7fff001fef2c = t523;
    *(uint8_t*)0x7fff001fef2b = t524;
    *(uint8_t*)0x7fff001fef2a = t525;
    *(uint8_t*)0x7fff001fef29 = t526;
    *(uint64_t*)0x7fff001fef28 = v10863;

    // 0x1420779a1: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xd7;
    *(uint8_t*)0x7fff001fef36 = 0xff;
    *(uint8_t*)0x7fff001fef35 = 0xbe;
    *(uint8_t*)0x7fff001fef34 = 0x32;
    *(uint8_t*)0x7fff001fef33 = 0x15;
    *(uint8_t*)0x7fff001fef32 = 0x90;
    *(uint8_t*)0x7fff001fef31 = 0xb5;
    *(uint64_t*)0x7fff001fef30 = v11107;

    // 0x1420779a9: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t527;
    *(uint8_t*)0x7fff001fef3e = t528;
    *(uint8_t*)0x7fff001fef3d = t529;
    *(uint8_t*)0x7fff001fef3c = t530;
    *(uint8_t*)0x7fff001fef3b = t531;
    *(uint8_t*)0x7fff001fef3a = t532;
    *(uint8_t*)0x7fff001fef39 = t533;
    *(uint64_t*)0x7fff001fef38 = v11184;

    // 0x142077a60: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t534;
    *(uint8_t*)0x7fff001fef66 = t535;
    *(uint8_t*)0x7fff001fef65 = t536;
    *(uint8_t*)0x7fff001fef64 = t537;
    *(uint8_t*)0x7fff001fef63 = t538;
    *(uint8_t*)0x7fff001fef62 = t539;
    *(uint8_t*)0x7fff001fef61 = t540;
    *(uint64_t*)0x7fff001fef60 = v11506;

    // 0x142077a84: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t541;
    *(uint8_t*)0x7fff001fefb6 = t542;
    *(uint8_t*)0x7fff001fefb5 = t543;
    *(uint8_t*)0x7fff001fefb4 = t544;
    *(uint8_t*)0x7fff001fefb3 = t545;
    *(uint8_t*)0x7fff001fefb2 = t546;
    *(uint8_t*)0x7fff001fefb1 = t547;
    *(uint64_t*)0x7fff001fefb0 = v11541;

    // 0x142077b6b: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x74;
    *(uint8_t*)0x7fff001fefde = 0xa6;
    *(uint8_t*)0x7fff001fefdd = 0xce;
    *(uint8_t*)0x7fff001fefdc = 0x9;
    *(uint8_t*)0x7fff001fefdb = 0xc;
    *(uint8_t*)0x7fff001fefda = 0xd1;
    *(uint8_t*)0x7fff001fefd9 = 0x22;
    *(uint64_t*)0x7fff001fefd8 = v11806;

    // 0x140410f9a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x140410f9f;

    // 0x140410fa7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x140410fab;

    // 0xd7ffbe321590c710: add byte ptr [rax], al
    *(uint8_t*)0xd7ffbe321590b5d0 = 0xd0;
```

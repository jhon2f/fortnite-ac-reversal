# Devirtualized pseudocode — chain driver_14049123a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049123a` |
| seed | `0xed51587a263fafb5` |
| insns_emulated | `3968` |
| expected_insns | `1052` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2a78ddbf0f2d1ce6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1023 |
| raw mem_writes | 6802 |
| stmts after lifting | 2255 |
| constant-only writes before fold | 1232 |
| constant-only writes after fold  | 1232 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 639 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.18 |

## Final register state (meta.final_regs)

```
   rax = 0x97c2019f3a4a6f10
   rcx = 0x5a1699a3b863e937
   rdx = 0x2a78ddbf0f2d06d0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x2a78ddbf0f2d1ce8
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3612)
    t2 = (v3613 * v3604)
    t3 = zext<?>(v3655)
    t4 = zext<?>(v3658)
    t5 = zext<?>(v3666)
    t6 = zext<?>(v3669)
    t7 = (v3697 >> 0x1c)
    t8 = zext<?>(v3706)
    t9 = zext<?>(v3709)
   t10 = zext<?>(v3742)
   t11 = zext<?>(v3751)
   t12 = (v3743 << 0x1c)
   t13 = (v3670 | v3759)
   t14 = (v3615 >> 0x38)
   t15 = concat(extract<63:8>(v3710), 0x0)
   t16 = concat(extract<63:8>(v3759), 0x1)
   t17 = concat(0x0, extract<7:0>(v3787))
   t18 = (v3836 & v3766)
   t19 = zext<?>(v3846)
   t20 = (v3847 << 0x38)
   t21 = (v3838 | v3849)
   t22 = (v2989 - v3856)
   t23 = (v3889 + v3856)
   t24 = (v3897 + v3905)
   t25 = (v4079 ^ v4075)
   t26 = (v4081 * v4075)
   t27 = (v4092 >> 0x3c)
   t28 = (v4101 >> 0x20)
   t29 = (v4103 >> (zext<64>(extract<7:0>(v4094)) & 0x3f))
   t30 = (v4110 ^ v4088)
   t31 = (v4126 ^ v4124)
   t32 = (v4128 * v4124)
   t33 = (v4139 >> 0x3c)
   t34 = (v4148 >> 0x20)
   t35 = (v4150 >> (zext<64>(extract<7:0>(v4141)) & 0x3f))
   t36 = (v4117 * v4075)
   t37 = (v4157 ^ v4135)
   t38 = (v4168 * v4124)
   t39 = (v4175 ^ v4164)
   t40 = (v4188 ^ v4186)
   t41 = (v4190 * v4186)
   t42 = (v4201 >> 0x3c)
   t43 = (v4210 >> 0x20)
   t44 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t45 = (v4226 + v4179)
   t46 = (v4219 ^ v4197)
   t47 = (v4236 * v4186)
   t48 = (v4243 ^ v4164)
   t49 = (v4254 ^ v4247)
   t50 = (v4265 ^ v4263)
   t51 = (v4267 * v4263)
   t52 = (v4278 >> 0x3c)
   t53 = (v4287 >> 0x20)
   t54 = (v4289 >> (zext<64>(extract<7:0>(v4280)) & 0x3f))
   t55 = (v4296 ^ v4274)
   t56 = (v4303 * v4263)
   t57 = (v4310 ^ v4164)
   t58 = (v4321 ^ v4314)
   t59 = (v4323 | v4256)
   t60 = concat(0x0, ((v4342 == 1) ? 0x1 : 0x0))
   t61 = (v4348 ^ v4346)
   t62 = (v4350 * v4346)
   t63 = (v4361 >> 0x3c)
   t64 = (v4370 >> 0x20)
   t65 = (v4372 >> (zext<64>(extract<7:0>(v4363)) & 0x3f))
   t66 = (v4379 ^ v4357)
   t67 = (v4399 * v4346)
   t68 = (v4406 ^ v4164)
   t69 = concat(0x0, ((v4432 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4480)
   t71 = (v4228 * v4481)
   t72 = (v4789 - v4750)
   t73 = (v4918 - v4910)
   t74 = (v4928 + v4920)
   t75 = (v4946 ^ v4942)
   t76 = (v4948 * v4942)
   t77 = (v4959 >> 0x3c)
   t78 = (v4968 >> 0x20)
   t79 = (v4970 >> (zext<64>(extract<7:0>(v4961)) & 0x3f))
   t80 = (v4977 ^ v4955)
   t81 = (v4992 * v4942)
   t82 = (v5005 ^ v5003)
   t83 = (v5009 * v5003)
   t84 = (v5020 >> 0x3c)
   t85 = (v5029 >> 0x20)
   t86 = (v5031 >> (zext<64>(extract<7:0>(v5022)) & 0x3f))
   t87 = (v5038 ^ v5016)
   t88 = (v5045 * v5003)
   t89 = (v4999 ^ v5052)
   t90 = (v5063 ^ v5056)
   t91 = (v4944 ^ v5072)
   t92 = (v5074 * v5072)
   t93 = (v5085 >> 0x3c)
   t94 = (v5094 >> 0x20)
   t95 = (v5096 >> (zext<64>(extract<7:0>(v5087)) & 0x3f))
   t96 = (v5103 ^ v5081)
   t97 = (v5110 * v5072)
   t98 = (v5117 ^ v5052)
   t99 = (v5130 ^ v5128)
  t100 = (v5134 * v5128)
  t101 = (v5145 >> 0x3c)
  t102 = (v5154 >> 0x20)
  t103 = (v5156 >> (zext<64>(extract<7:0>(v5147)) & 0x3f))
  t104 = (v5170 ^ v5121)
  t105 = (v5172 | v5065)
  t106 = (v5163 ^ v5141)
  t107 = (v5186 * v5128)
  t108 = (v5193 ^ v5052)
  t109 = (v5204 ^ v5197)
  t110 = (v5224 - v4984)
  t111 = (v5206 | v5179)
  t112 = concat(0x0, ((v5263 == 1) ? 0x1 : 0x0))
  t113 = (v5271 ^ v5269)
  t114 = (v5273 * v5269)
  t115 = (v5284 >> 0x3c)
  t116 = (v5293 >> 0x20)
  t117 = (v5295 >> (zext<64>(extract<7:0>(v5286)) & 0x3f))
  t118 = (v5302 ^ v5280)
  t119 = (v5329 * v5269)
  t120 = (v5336 ^ v5052)
  t121 = (v5358 - v4984)
  t122 = (v5418 + v5368)
  t123 = (v5785 - v4984)
  t124 = (v5811 - v5777)
  t125 = (v5833 + v5825)
  t126 = (v5777 + v3421)
  t127 = zext<?>(v5884)
  t128 = zext<?>(v5887)
  t129 = zext<?>(v5895)
  t130 = zext<?>(v5906)
  t131 = zext<?>(v5911)
  t132 = zext<?>(v5919)
  t133 = zext<?>(v5928)
  t134 = zext<?>(v5931)
  t135 = zext<?>(v5940)
  t136 = (v5948 >> 0x15)
  t137 = (v5957 >> 0x14)
  t138 = zext<?>(v5966)
  t139 = concat(0x0, ((v5983 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, (((~(v6000) & ~(v6004)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6008)
  t142 = zext<?>(v6017)
  t143 = zext<?>(v6029)
  t144 = zext<?>(v6034)
  t145 = zext<?>(v6043)
  t146 = (v6044 << 0x15)
  t147 = (v5941 | v6054)
  t148 = zext<?>(v6068)
  t149 = zext<?>(v6076)
  t150 = (v6084 >> 0x2a)
  t151 = (v5882 >> 0x29)
  t152 = zext<?>(v6100)
  t153 = concat(0x0, ((v6120 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v6124)
  t155 = zext<?>(v6127)
  t156 = concat(0x0, ((v6144 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6152)
  t158 = zext<?>(v6160)
  t159 = zext<?>(v6170)
  t160 = zext<?>(v6179)
  t161 = concat(0x0, ((v6200 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v6204)
  t163 = zext<?>(v6207)
  t164 = concat(0x0, (((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v6232)
  t166 = (v6241 & v6061)
  t167 = zext<?>(v6250)
  t168 = zext<?>(v6260)
  t169 = zext<?>(v6265)
  t170 = zext<?>(v6273)
  t171 = zext<?>(v6282)
  t172 = zext<?>(v6291)
  t173 = (v6283 << 0x2a)
  t174 = (v6243 | v6299)
  t175 = (v6315 >> 0x3e)
  t176 = (v6313 >> 0x3f)
  t177 = zext<?>(v6331)
  t178 = concat(0x0, (((v6120 == 1) ? 0x1 : 0x0) & v6024))
  t179 = concat(0x0, (((v6144 == 1) ? 0x1 : 0x0) | (((v6120 == 1) ? 0x1 : 0x0) & v6024)))
  t180 = concat(extract<63:8>(v6332), (extract<7:0>(v6331) ^ 0x6f))
  t181 = concat(extract<63:8>(v6317), ((v6367 == 1) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v6317), (((v6367 == 1) ? 0x1 : 0x0) & (((v6144 == 1) ? 0x1 : 0x0) | (((v6120 == 1) ? 0x1 : 0x0) & v6024))))
  t183 = concat(extract<63:8>(v6233), ((v6380 == 1) ? 0x1 : 0x0))
  t184 = concat(extract<63:8>(v6233), (((v6380 == 1) ? 0x1 : 0x0) | (((v6367 == 1) ? 0x1 : 0x0) & (((v6144 == 1) ? 0x1 : 0x0) | (((v6120 == 1) ? 0x1 : 0x0) & v6024)))))
  t185 = concat(extract<63:8>(v6233), ((((v6380 == 1) ? 0x1 : 0x0) | (((v6367 == 1) ? 0x1 : 0x0) & (((v6144 == 1) ? 0x1 : 0x0) | (((v6120 == 1) ? 0x1 : 0x0) & v6024)))) ^ (extract<7:0>(v6331) ^ 0x6f)))
  t186 = concat(0x0, (((v6200 == 1) ? 0x1 : 0x0) & v6167))
  t187 = concat(0x0, ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6200 == 1) ? 0x1 : 0x0) & v6167)))
  t188 = zext<?>(v6416)
  t189 = zext<?>(v6424)
  t190 = concat(extract<63:8>(v6332), ((v6438 == 1) ? 0x1 : 0x0))
  t191 = concat(extract<63:8>(v6332), (((v6438 == 1) ? 0x1 : 0x0) & ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6200 == 1) ? 0x1 : 0x0) & v6167))))
  t192 = concat(extract<63:8>(v6317), (((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0))
  t193 = concat(extract<63:8>(v6317), ((((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0) | (((v6438 == 1) ? 0x1 : 0x0) & ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6200 == 1) ? 0x1 : 0x0) & v6167)))))
  t194 = concat(extract<63:8>(v6317), (((((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0) | (((v6438 == 1) ? 0x1 : 0x0) & ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6200 == 1) ? 0x1 : 0x0) & v6167)))) ^ ((((v6380 == 1) ? 0x1 : 0x0) | (((v6367 == 1) ? 0x1 : 0x0) & (((v6144 == 1) ? 0x1 : 0x0) | (((v6120 == 1) ? 0x1 : 0x0) & v6024)))) ^ (extract<7:0>(v6331) ^ 0x6f))))
  t195 = zext<?>(v6474)
  t196 = (v6475 << 0x3f)
  t197 = ((extract<0:0>((v6306 >> 0x3f)) == 0) ? v6306 : (v6306 & (v6306 - 0x8000000000000000)))
  t198 = (v6485 | v6477)
  t199 = (v6524 - v6487)
  t200 = (v6555 - v6487)
  t201 = (v7106 * v7108)
  t202 = (v7108 - v7065)
  t203 = (v7110 - v7065)
  t204 = (v7126 - v7122)
  t205 = (v7122 + v7065)
  t206 = (v7164 - v7171)
  t207 = (v7181 + v7173)
  t208 = (v7313 - v7171)
  t209 = (v7339 + v7331)
  t210 = (0x85f + (v7401 + v7403))
  t211 = concat(extract<63:8>(v7154), 0x1)
  t212 = (v7569 - v7374)
  t213 = (v7571 - v6496)
  t214 = (v7589 + v7587)
  t215 = (v7606 + v6524)
  t216 = zext<?>(v7649)
  t217 = zext<?>(v7658)
  t218 = (v7669 * v7659)
  t219 = (v7671 - v7647)
  t220 = (v7647 * v7667)
  t221 = -(v7726)
  t222 = (v7744 - v7726)
  t223 = (v7920 + v5340)
  t224 = (v7975 * v7977)
  t225 = (v7983 * v7977)
  t226 = (v7989 + v7985)
  t227 = (v7401 + v8003)
  t228 = (v8031 + v8023)
  t229 = (v8053 + v8045)
  t230 = (v7979 + v7936)
  t231 = (v8107 + v8099)
  t232 = (v8109 + v7405)
  t233 = (v8265 * v8263)
  t234 = (v8271 >> 0x20)
  t235 = (v8280 >> 0x3c)
  t236 = (v8273 >> (zext<64>(extract<7:0>(v8282)) & 0x3f))
  t237 = (v8289 ^ v8267)
  t238 = (v8296 * v8263)
  t239 = (v8303 ^ v8261)
  t240 = concat(extract<63:8>(v8201), 0x0)
  t241 = (v8318 * v8307)
  t242 = (v8324 ^ v8261)
  t243 = (v8326 ^ v8320)
  t244 = (v8340 * v8307)
  t245 = (v8346 - v8342)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2403)
  t310 = extract<55:48>(v2403)
  t311 = extract<47:40>(v2403)
  t312 = extract<39:32>(v2403)
  t313 = extract<31:24>(v2403)
  t314 = extract<23:16>(v2403)
  t315 = extract<15:8>(v2403)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<63:56>(v3434)
  t331 = extract<55:48>(v3434)
  t332 = extract<47:40>(v3434)
  t333 = extract<39:32>(v3434)
  t334 = extract<31:24>(v3434)
  t335 = extract<23:16>(v3434)
  t336 = extract<15:8>(v3434)
  t337 = extract<63:56>(v3447)
  t338 = extract<55:48>(v3447)
  t339 = extract<47:40>(v3447)
  t340 = extract<39:32>(v3447)
  t341 = extract<31:24>(v3447)
  t342 = extract<23:16>(v3447)
  t343 = extract<15:8>(v3447)
  t344 = extract<63:56>(v3473)
  t345 = extract<55:48>(v3473)
  t346 = extract<47:40>(v3473)
  t347 = extract<39:32>(v3473)
  t348 = extract<31:24>(v3473)
  t349 = extract<23:16>(v3473)
  t350 = extract<15:8>(v3473)
  t351 = extract<63:56>(v3486)
  t352 = extract<55:48>(v3486)
  t353 = extract<47:40>(v3486)
  t354 = extract<39:32>(v3486)
  t355 = extract<31:24>(v3486)
  t356 = extract<23:16>(v3486)
  t357 = extract<15:8>(v3486)
  t358 = extract<63:56>(v3512)
  t359 = extract<55:48>(v3512)
  t360 = extract<47:40>(v3512)
  t361 = extract<39:32>(v3512)
  t362 = extract<31:24>(v3512)
  t363 = extract<23:16>(v3512)
  t364 = extract<15:8>(v3512)
  t365 = extract<63:56>(v3525)
  t366 = extract<55:48>(v3525)
  t367 = extract<47:40>(v3525)
  t368 = extract<39:32>(v3525)
  t369 = extract<31:24>(v3525)
  t370 = extract<23:16>(v3525)
  t371 = extract<15:8>(v3525)
  t372 = extract<63:56>(v3538)
  t373 = extract<55:48>(v3538)
  t374 = extract<47:40>(v3538)
  t375 = extract<39:32>(v3538)
  t376 = extract<31:24>(v3538)
  t377 = extract<23:16>(v3538)
  t378 = extract<15:8>(v3538)
  t379 = extract<31:0>(v3525)
  t380 = extract<31:0>(v3615)
  t381 = (v3655 & 0xfffffff)
  t382 = (v3666 & 0xfffffff)
  t383 = extract<31:0>(v3699)
  t384 = (v3706 & 0xfffffff)
  t385 = (0xfffffff & v3742)
  t386 = extract<7:0>(v3787)
  t387 = zext<?>(v3845)
  t388 = (v4410 - v4417)
  t389 = (extract<31:0>(v4436) & extract<31:0>(v4344))
  t390 = extract<63:56>(v4481)
  t391 = extract<55:48>(v4481)
  t392 = extract<47:40>(v4481)
  t393 = extract<39:32>(v4481)
  t394 = extract<31:24>(v4480)
  t395 = extract<23:16>(v4480)
  t396 = extract<15:8>(v4480)
  t397 = extract<63:56>(v5340)
  t398 = extract<55:48>(v5340)
  t399 = extract<47:40>(v5340)
  t400 = extract<39:32>(v5340)
  t401 = extract<31:24>(v5340)
  t402 = extract<23:16>(v5340)
  t403 = extract<15:8>(v5340)
  t404 = extract<63:56>(v5863)
  t405 = extract<55:48>(v5863)
  t406 = extract<47:40>(v5863)
  t407 = extract<39:32>(v5863)
  t408 = extract<31:24>(v5863)
  t409 = extract<23:16>(v5863)
  t410 = extract<15:8>(v5863)
  t411 = extract<31:0>(v5882)
  t412 = (v5884 & 0x6606)
  t413 = (v5887 + v5887)
  t414 = extract<31:0>((v4077 + v5904))
  t415 = (v5906 & 0x1fffff)
  t416 = -(v5895)
  t417 = extract<31:0>((v5882 + v5920))
  t418 = (v5928 + 0x106606)
  t419 = (v5931 & 0x1fffff)
  t420 = (extract<31:0>(v5959) & 0x18c06d)
  t421 = (v5911 - 0x106606)
  t422 = (v5940 - v5911)
  t423 = (extract<31:0>(v5950) + extract<31:0>(v5989))
  t424 = extract<31:0>(v5989)
  t425 = extract<31:0>((v6009 + v6027))
  t426 = (v6029 - v5966)
  t427 = (v6034 - extract<31:0>(v6006))
  t428 = (v6029 & 0x1fffff)
  t429 = (v6043 & 0x1fffff)
  t430 = (extract<31:0>(v6093) & 0x15141a)
  t431 = (v6008 & 0x1fffff)
  t432 = extract<31:0>(v6122)
  t433 = (v6124 & v6017)
  t434 = (v6068 - 0xc6036)
  t435 = (v6127 | extract<31:0>(v6150))
  t436 = extract<31:0>(v6006)
  t437 = (v5966 + extract<31:0>(v6006))
  t438 = -(v6170)
  t439 = (v6179 & 0x1fffff)
  t440 = extract<31:0>(v6202)
  t441 = (v6204 & v6160)
  t442 = (v6076 - v6068)
  t443 = (v6152 + extract<31:0>(v6086))
  t444 = (v6207 | extract<31:0>(v6230))
  t445 = extract<31:0>((v6233 + v6258))
  t446 = (v6260 & 0x1fffff)
  t447 = (v6260 - v6100)
  t448 = (v6273 - v6250)
  t449 = (0x1fffff & v6282)
  t450 = (extract<31:0>(v6324) ^ extract<31:0>(v6317))
  t451 = (v6232 & 0x1fffff)
  t452 = (v6265 - 0x1a8a0d)
  t453 = (v6250 | v6100)
  t454 = -(v6416)
  t455 = (v6424 & 0x1fffff)
  t456 = (v6291 - v6265)
  t457 = (((((~(v6451) & ~(v6455)) == 1) ? 0x1 : 0x0) | (((v6438 == 1) ? 0x1 : 0x0) & ((((~(v6224) & ~(v6228)) == 1) ? 0x1 : 0x0) | (((v6200 == 1) ? 0x1 : 0x0) & v6167)))) ^ ((((v6380 == 1) ? 0x1 : 0x0) | (((v6367 == 1) ? 0x1 : 0x0) & (((v6144 == 1) ? 0x1 : 0x0) | (((v6120 == 1) ? 0x1 : 0x0) & v6024)))) ^ (extract<7:0>(v6331) ^ 0x6f)))
  t458 = zext<?>(v6473)
  t459 = extract<63:56>(v6650)
  t460 = extract<55:48>(v6650)
  t461 = extract<47:40>(v6650)
  t462 = extract<39:32>(v6650)
  t463 = extract<31:24>(v6650)
  t464 = extract<23:16>(v6650)
  t465 = extract<15:8>(v6650)
  t466 = extract<63:56>(v7405)
  t467 = extract<55:48>(v7405)
  t468 = extract<47:40>(v7405)
  t469 = extract<39:32>(v7405)
  t470 = extract<31:24>(v7405)
  t471 = extract<23:16>(v7405)
  t472 = extract<15:8>(v7405)
  t473 = extract<63:56>(v7431)
  t474 = extract<55:48>(v7431)
  t475 = extract<47:40>(v7431)
  t476 = extract<39:32>(v7431)
  t477 = extract<31:24>(v7431)
  t478 = extract<23:16>(v7431)
  t479 = extract<15:8>(v7431)
  t480 = extract<63:56>(v7154)
  t481 = extract<55:48>(v7154)
  t482 = extract<47:40>(v7154)
  t483 = extract<39:32>(v7154)
  t484 = extract<31:24>(v7154)
  t485 = extract<23:16>(v7154)
  t486 = extract<15:8>(v7154)
  t487 = extract<63:56>(v7355)
  t488 = extract<55:48>(v7355)
  t489 = extract<47:40>(v7355)
  t490 = extract<39:32>(v7355)
  t491 = extract<31:24>(v7355)
  t492 = extract<23:16>(v7355)
  t493 = extract<15:8>(v7355)
  t494 = extract<63:56>(v7610)
  t495 = extract<55:48>(v7610)
  t496 = extract<47:40>(v7610)
  t497 = extract<39:32>(v7610)
  t498 = extract<31:24>(v7610)
  t499 = extract<23:16>(v7610)
  t500 = extract<15:8>(v7610)
  t501 = (0xa095c152 + extract<31:0>(v7647))
  t502 = (v7649 + 0x697c8dd)
  t503 = extract<63:56>(v7707)
  t504 = extract<55:48>(v7707)
  t505 = extract<47:40>(v7707)
  t506 = extract<39:32>(v7707)
  t507 = extract<31:24>(v7707)
  t508 = extract<23:16>(v7707)
  t509 = extract<15:8>(v7707)
  t510 = extract<63:56>(v7774)
  t511 = extract<55:48>(v7774)
  t512 = extract<47:40>(v7774)
  t513 = extract<39:32>(v7774)
  t514 = extract<31:24>(v7774)
  t515 = extract<23:16>(v7774)
  t516 = extract<15:8>(v7774)
  t517 = extract<63:56>(v8171)
  t518 = extract<55:48>(v8171)
  t519 = extract<47:40>(v8171)
  t520 = extract<39:32>(v8171)
  t521 = extract<31:24>(v8171)
  t522 = extract<23:16>(v8171)
  t523 = extract<15:8>(v8171)
  t524 = extract<63:56>(v8201)
  t525 = extract<55:48>(v8201)
  t526 = extract<47:40>(v8201)
  t527 = extract<39:32>(v8201)
  t528 = extract<31:24>(v8201)
  t529 = extract<23:16>(v8201)
  t530 = extract<15:8>(v8201)
  t531 = extract<7:0>(v8342)
  t532 = (0x2 * extract<7:0>(v8342))
  t533 = (0x3 * extract<7:0>(v8342))
  t534 = (0x4 * extract<7:0>(v8342))
  t535 = (0x5 * extract<7:0>(v8342))
  t536 = (0x6 * extract<7:0>(v8342))
  t537 = (0x7 * extract<7:0>(v8342))
  t538 = (0x8 * extract<7:0>(v8342))
  t539 = (0x9 * extract<7:0>(v8342))
  t540 = (0xa * extract<7:0>(v8342))
  t541 = (0xb * extract<7:0>(v8342))
  t542 = (0xc * extract<7:0>(v8342))
  t543 = (0xd * extract<7:0>(v8342))
  t544 = (0xe * extract<7:0>(v8342))
  t545 = (0xf * extract<7:0>(v8342))
  t546 = (0x10 * extract<7:0>(v8342))
  t547 = (0x11 * extract<7:0>(v8342))
  t548 = (0x12 * extract<7:0>(v8342))
  t549 = (0x13 * extract<7:0>(v8342))
  t550 = (0x14 * extract<7:0>(v8342))
  t551 = (0x15 * extract<7:0>(v8342))
  t552 = (0x16 * extract<7:0>(v8342))
  t553 = (0x17 * extract<7:0>(v8342))
  t554 = (0x18 * extract<7:0>(v8342))
  t555 = (0x19 * extract<7:0>(v8342))
  t556 = (0x1a * extract<7:0>(v8342))
  t557 = (0x1b * extract<7:0>(v8342))
  t558 = (0x1c * extract<7:0>(v8342))
  t559 = (0x1d * extract<7:0>(v8342))
  t560 = (0x1e * extract<7:0>(v8342))
  t561 = (0x1f * extract<7:0>(v8342))
  t562 = (0x20 * extract<7:0>(v8342))
  t563 = (0x21 * extract<7:0>(v8342))
  t564 = (0x22 * extract<7:0>(v8342))
  t565 = (0x23 * extract<7:0>(v8342))
  t566 = (0x24 * extract<7:0>(v8342))
  t567 = (0x25 * extract<7:0>(v8342))
  t568 = (0x26 * extract<7:0>(v8342))
  t569 = (0x27 * extract<7:0>(v8342))
  t570 = (0x28 * extract<7:0>(v8342))
  t571 = (0x29 * extract<7:0>(v8342))
  t572 = (0x2a * extract<7:0>(v8342))
  t573 = (0x2b * extract<7:0>(v8342))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427b6c17: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c50b4a: mov rbp, rsp
    rbp = v2770;

    // 0x141c50b54: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141c50b7b: mov rax, rcx
    rax = v2820;

    // 0x141c50b82: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141c50bc0: mov rdx, rdi
    rdx = v2835;

    // 0x141c50bca: mov rdi, r9
    rdi = v2907;

    // 0x141c50bdd: imul rsi, rcx
    rsi = v2927;

    // 0x141c50c0f: mov r11, rbx
    r11 = v2989;

    // 0x141c50c18: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141c50c2a: mov r15, rax
    r15 = v3009;

    // 0x141c50c2d: mov rdx, rax
    rdx = v3009;

    // 0x141c50c30: xor r15, r14
    r15 = v3011;

    // 0x141c50c37: mov rcx, r15
    rcx = v3024;

    // 0x141c50c3e: mov rax, r15
    rax = v3024;

    // 0x141c50c66: mov r14, rdx
    r14 = v3015;

    // 0x141c50c69: mov r13, rdx
    r13 = v3015;

    // 0x141c50c6c: xor r14, r11
    r14 = v3074;

    // 0x141c50c73: mov rcx, r14
    rcx = v3087;

    // 0x141c50c7a: mov r15, r14
    r15 = v3087;

    // 0x141c50c8e: mov rdx, rax
    rdx = v3070;

    // 0x141c50ca8: mov rax, r13
    rax = v3078;

    // 0x141c50caf: mov r15, r13
    r15 = v3078;

    // 0x141c50cb2: xor r15, r11
    r15 = v3145;

    // 0x141c50cb9: mov rcx, r15
    rcx = v3169;

    // 0x141c50cc0: mov r13, r12
    r13 = v2673;

    // 0x141c50cc3: mov r12, r15
    r12 = v3169;

    // 0x141c50ceb: or rcx, r14
    rcx = v3138;

    // 0x141c50cfc: xor rax, r14
    rax = v3254;

    // 0x141c50d03: mov rcx, rax
    rcx = v3263;

    // 0x141c50d0a: mov r12, rax
    r12 = v3263;

    // 0x141c50d36: mov rax, rcx
    rax = v3324;

    // 0x141c50d50: imul r10, rax
    r10 = v3055;

    // 0x141c50d63: add r8, rcx
    r8 = v3390;

    // 0x141c50d6d: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x141c50d78: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x141c50d80: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x141c50d93: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x141c50d9e: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x141c50da9: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x141c50db7: mov rcx, qword ptr [r13 + 0x100]
    rcx = v2055;

    // 0x141c50dc5: mov r10, qword ptr [r13 + 0x158]
    r10 = v2059;

    // 0x141c50dd3: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x141c50df9: mov rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x141c50e37: mov eax, r10d
    rax = t1;

    // 0x141c50e3a: imul rax, r11
    rax = t2;

    // 0x141c50e53: sub r9, rsi
    r9 = v3633;

    // 0x141c50e61: mov r13d, eax
    r13 = t3;

    // 0x141c50e64: and r13d, r15d
    r13 = t4;

    // 0x141c50e67: lea r11d, [rdx + rax]
    r11 = t5;

    // 0x141c50e6b: and r11d, r15d
    r11 = t6;

    // 0x141c50e6e: mov r12, rdx
    r12 = v3553;

    // 0x141c50e7c: mov r10, rax
    r10 = v3615;

    // 0x141c50e7f: shr r10, 0x1c
    r10 = t7;

    // 0x141c50e83: mov ecx, r10d
    rcx = t8;

    // 0x141c50e86: and ecx, r15d
    rcx = t9;

    // 0x141c50e96: add r10d, r12d
    r10 = t10;

    // 0x141c50e99: and r15d, r10d
    r15 = t11;

    // 0x141c50e9c: shl r10, 0x1c
    r10 = t12;

    // 0x141c50ea0: or r11, r10
    r11 = t13;

    // 0x141c50ea7: shr rax, 0x38
    rax = t14;

    // 0x141c50eab: add al, dl
    rax = v3780;

    // 0x141c50eb0: seta cl
    rcx = t15;

    // 0x141c50eba: sete r10b
    r10 = t16;

    // 0x141c50ec4: add r14b, al
    r14 = t17;

    // 0x141c50ed1: and rax, r11
    rax = t18;

    // 0x141c50ed4: movzx ecx, r14b
    rcx = t19;

    // 0x141c50ed8: shl rcx, 0x38
    rcx = t20;

    // 0x141c50edc: or rax, rcx
    rax = t21;

    // 0x141c50edf: sub rbx, rax
    rbx = t22;

    // 0x141c50ee2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2835;

    // 0x141c50ee9: sub rdi, rsi
    rdi = v3873;

    // 0x141c50eec: sub rdi, r9
    rdi = v3881;

    // 0x141c50eef: add rdi, rax
    rdi = t23;

    // 0x141c50ef2: imul rbx, qword ptr [rbp - 0x38]
    rbx = v3863;

    // 0x141c50ef7: add rdi, rbx
    rdi = t24;

    // 0x141c50efd: add r8, rsi
    r8 = v3917;

    // 0x141c50f00: add r8, r9
    r8 = v3925;

    // 0x141c50f03: mov r10, qword ptr [rbp - 0x28]
    r10 = v2967;

    // 0x141c50f0b: add r8, rdi
    r8 = v3933;

    // 0x141c50f18: mov r13, qword ptr [rbp - 0x30]
    r13 = v2792;

    // 0x141c50f3c: mov r15, qword ptr [rbp - 0x10]
    r15 = v2854;

    // 0x141c50f44: mov rax, qword ptr [rbp - 0x50]
    rax = v3078;

    // 0x141c50f4b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3499;

    // 0x141c50f52: sub rax, rdx
    rax = v4001;

    // 0x141c50f68: add rcx, rdx
    rcx = v4037;

    // 0x141c50f7c: add rdi, r9
    rdi = v4055;

    // 0x141c50f89: mov r12, qword ptr [rbp - 0x20]
    r12 = v3486;

    // 0x141c50f8d: mov rax, r12
    rax = v4077;

    // 0x141c50f90: xor rax, rdx
    rax = t25;

    // 0x141c50f93: imul rax, rdx
    rax = t26;

    // 0x141c50f97: mov rcx, rax
    rcx = v4088;

    // 0x141c50f9a: shr rcx, 0x3c
    rcx = t27;

    // 0x141c50f9e: mov r9, rax
    r9 = v4088;

    // 0x141c50fa1: shr r9, 0x20
    r9 = t28;

    // 0x141c50fa5: shr r9, cl
    r9 = t29;

    // 0x141c50fa8: xor r9, rax
    r9 = t30;

    // 0x141c50fb5: mov r11, r12
    r11 = v4077;

    // 0x141c50fb8: xor r11, rax
    r11 = t31;

    // 0x141c50fbb: imul r11, rax
    r11 = t32;

    // 0x141c50fbf: mov rcx, r11
    rcx = v4135;

    // 0x141c50fc2: shr rcx, 0x3c
    rcx = t33;

    // 0x141c50fc6: mov r10, r11
    r10 = v4135;

    // 0x141c50fc9: shr r10, 0x20
    r10 = t34;

    // 0x141c50fcd: shr r10, cl
    r10 = t35;

    // 0x141c50fd0: imul r9, rdx
    r9 = t36;

    // 0x141c50fd4: xor r10, r11
    r10 = t37;

    // 0x141c50fd7: imul r10, rax
    r10 = t38;

    // 0x141c50fdb: xor r10, r9
    r10 = t39;

    // 0x141c50fe8: mov r11, r12
    r11 = v4077;

    // 0x141c50feb: xor r11, rax
    r11 = t40;

    // 0x141c50fee: imul r11, rax
    r11 = t41;

    // 0x141c50ff2: mov rcx, r11
    rcx = v4197;

    // 0x141c50ff5: shr rcx, 0x3c
    rcx = t42;

    // 0x141c50ff9: mov rbx, r11
    rbx = v4197;

    // 0x141c50ffc: shr rbx, 0x20
    rbx = t43;

    // 0x141c51000: shr rbx, cl
    rbx = t44;

    // 0x141c5100d: add r14, r10
    r14 = t45;

    // 0x141c51010: xor rbx, r11
    rbx = t46;

    // 0x141c51013: imul rbx, rax
    rbx = t47;

    // 0x141c51017: xor rbx, r9
    rbx = t48;

    // 0x141c51024: xor rax, rbx
    rax = t49;

    // 0x141c51031: mov r11, r12
    r11 = v4077;

    // 0x141c51034: xor r11, r10
    r11 = t50;

    // 0x141c51037: imul r11, r10
    r11 = t51;

    // 0x141c5103b: mov rcx, r11
    rcx = v4274;

    // 0x141c5103e: shr rcx, 0x3c
    rcx = t52;

    // 0x141c51042: mov rbx, r11
    rbx = v4274;

    // 0x141c51045: shr rbx, 0x20
    rbx = t53;

    // 0x141c51049: shr rbx, cl
    rbx = t54;

    // 0x141c5104c: xor rbx, r11
    rbx = t55;

    // 0x141c5104f: imul rbx, r10
    rbx = t56;

    // 0x141c51053: xor rbx, r9
    rbx = t57;

    // 0x141c51060: xor rcx, rbx
    rcx = t58;

    // 0x141c51066: or rcx, rax
    rcx = t59;

    // 0x141c51069: sete r10b
    r10 = t60;

    // 0x141c51077: mov r11, r12
    r11 = v4077;

    // 0x141c5107a: xor r11, rax
    r11 = t61;

    // 0x141c5107d: imul r11, rax
    r11 = t62;

    // 0x141c51081: mov rcx, r11
    rcx = v4357;

    // 0x141c51084: shr rcx, 0x3c
    rcx = t63;

    // 0x141c51088: mov rbx, r11
    rbx = v4357;

    // 0x141c5108b: shr rbx, 0x20
    rbx = t64;

    // 0x141c5108f: shr rbx, cl
    rbx = t65;

    // 0x141c510a0: xor rbx, r11
    rbx = t66;

    // 0x141c510a3: imul rbx, rax
    rbx = t67;

    // 0x141c510a7: xor rbx, r9
    rbx = t68;

    // 0x141c510b9: sete cl
    rcx = t69;

    // 0x141c510bc: mov rsi, rcx
    rsi = v4434;

    // 0x141c510c9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3460;

    // 0x141c510cd: mov rdi, rdx
    rdi = v4440;

    // 0x141c510d7: mov rcx, rdi
    rcx = v4451;

    // 0x141c510de: mov r8, rdi
    r8 = v4451;

    // 0x141c510e8: and esi, r10d
    rsi = t70;

    // 0x141c51103: mov r9, rdx
    r9 = v4440;

    // 0x141c5110d: mov rcx, r9
    rcx = v4521;

    // 0x141c51114: mov rdi, r9
    rdi = v4521;

    // 0x141c51135: mov r11, rax
    r11 = v4570;

    // 0x141c51149: mov r9, rdx
    r9 = v4440;

    // 0x141c51153: mov rcx, r9
    rcx = v4601;

    // 0x141c5115a: mov r8, r9
    r8 = v4601;

    // 0x141c51178: mov r9, rdx
    r9 = v4440;

    // 0x141c51182: mov rcx, r9
    rcx = v4659;

    // 0x141c51189: mov r10, r9
    r10 = v4659;

    // 0x141c511a0: mov rbx, rcx
    rbx = v4690;

    // 0x141c511c1: mov r9, rax
    r9 = v4730;

    // 0x141c511cb: imul r14, rsi
    r14 = t71;

    // 0x141c511db: mov rsi, r15
    rsi = v3993;

    // 0x141c511ee: sub r8, r14
    r8 = t72;

    // 0x141c511f5: mov rax, rbx
    rax = v4697;

    // 0x141c51208: mov rsi, rax
    rsi = v4823;

    // 0x141c51220: mov rcx, rdx
    rcx = v4852;

    // 0x141c51227: mov r9, rdx
    r9 = v4852;

    // 0x141c51242: add r8, r14
    r8 = v4750;

    // 0x141c51245: mov rax, r9
    rax = v4892;

    // 0x141c51248: sub rax, r8
    rax = t73;

    // 0x141c51255: add rdx, rax
    rdx = t74;

    // 0x141c51266: mov r9, qword ptr [rbp - 0x48]
    r9 = v3434;

    // 0x141c5126a: mov rsi, r9
    rsi = v4944;

    // 0x141c5126d: xor rsi, rax
    rsi = t75;

    // 0x141c51270: imul rsi, rax
    rsi = t76;

    // 0x141c51274: mov rcx, rsi
    rcx = v4955;

    // 0x141c51277: shr rcx, 0x3c
    rcx = t77;

    // 0x141c5127b: mov rdi, rsi
    rdi = v4955;

    // 0x141c5127e: shr rdi, 0x20
    rdi = t78;

    // 0x141c51282: shr rdi, cl
    rdi = t79;

    // 0x141c51285: add rdx, r8
    rdx = v4910;

    // 0x141c51288: xor rdi, rsi
    rdi = t80;

    // 0x141c5128b: imul rdi, rax
    rdi = t81;

    // 0x141c51299: mov r8, r9
    r8 = v4944;

    // 0x141c5129c: mov r10, r9
    r10 = v4944;

    // 0x141c5129f: xor r8, rsi
    r8 = t82;

    // 0x141c512a2: imul r8, rsi
    r8 = t83;

    // 0x141c512a6: mov rcx, r8
    rcx = v5016;

    // 0x141c512a9: shr rcx, 0x3c
    rcx = t84;

    // 0x141c512ad: mov rax, r8
    rax = v5016;

    // 0x141c512b0: shr rax, 0x20
    rax = t85;

    // 0x141c512b4: shr rax, cl
    rax = t86;

    // 0x141c512b7: xor rax, r8
    rax = t87;

    // 0x141c512ba: imul rax, rsi
    rax = t88;

    // 0x141c512be: xor rdi, rax
    rdi = t89;

    // 0x141c512cb: xor rsi, rdi
    rsi = t90;

    // 0x141c512d8: xor r9, r8
    r9 = t91;

    // 0x141c512db: imul r9, r8
    r9 = t92;

    // 0x141c512df: mov rcx, r9
    rcx = v5081;

    // 0x141c512e2: shr rcx, 0x3c
    rcx = t93;

    // 0x141c512e6: mov rdi, r9
    rdi = v5081;

    // 0x141c512e9: shr rdi, 0x20
    rdi = t94;

    // 0x141c512ed: shr rdi, cl
    rdi = t95;

    // 0x141c512f0: xor rdi, r9
    rdi = t96;

    // 0x141c512f3: imul rdi, r8
    rdi = t97;

    // 0x141c512f7: xor rdi, rax
    rdi = t98;

    // 0x141c51304: mov r9, r10
    r9 = v5007;

    // 0x141c51307: mov r14, r10
    r14 = v5007;

    // 0x141c5130a: xor r9, r8
    r9 = t99;

    // 0x141c5130d: imul r9, r8
    r9 = t100;

    // 0x141c51311: mov rcx, r9
    rcx = v5141;

    // 0x141c51314: shr rcx, 0x3c
    rcx = t101;

    // 0x141c51318: mov r10, r9
    r10 = v5141;

    // 0x141c5131b: shr r10, 0x20
    r10 = t102;

    // 0x141c5131f: shr r10, cl
    r10 = t103;

    // 0x141c5132c: xor rcx, rdi
    rcx = t104;

    // 0x141c5132f: or rcx, rsi
    rcx = t105;

    // 0x141c51332: xor r10, r9
    r10 = t106;

    // 0x141c51335: imul r10, r8
    r10 = t107;

    // 0x141c51339: xor r10, rax
    r10 = t108;

    // 0x141c51346: xor rsi, r10
    rsi = t109;

    // 0x141c5134c: mov r11, qword ptr [rbp - 0x18]
    r11 = v2820;

    // 0x141c5135d: sub r9, rdx
    r9 = t110;

    // 0x141c5136d: or rsi, rcx
    rsi = t111;

    // 0x141c51370: sete dil
    rdi = t112;

    // 0x141c51374: mov r8, rdi
    r8 = v5265;

    // 0x141c51381: mov rdi, r14
    rdi = v5132;

    // 0x141c51384: xor rdi, rsi
    rdi = t113;

    // 0x141c51387: imul rdi, rsi
    rdi = t114;

    // 0x141c5138b: mov rcx, rdi
    rcx = v5280;

    // 0x141c5138e: shr rcx, 0x3c
    rcx = t115;

    // 0x141c51392: mov r10, rdi
    r10 = v5280;

    // 0x141c51395: shr r10, 0x20
    r10 = t116;

    // 0x141c51399: shr r10, cl
    r10 = t117;

    // 0x141c5139f: mov r15, r8
    r15 = v5309;

    // 0x141c513a6: xor r10, rdi
    r10 = t118;

    // 0x141c513a9: imul r10, rsi
    r10 = t119;

    // 0x141c513ad: xor r10, rax
    r10 = t120;

    // 0x141c513b7: mov rdi, r10
    rdi = v5340;

    // 0x141c513ba: sub rdi, rdx
    rdi = t121;

    // 0x141c513bd: sub rdi, r9
    rdi = v5360;

    // 0x141c513ca: mov r11, qword ptr [rbp - 0x50]
    r11 = v3078;

    // 0x141c513ce: mov r10, r11
    r10 = v5378;

    // 0x141c513d1: xor r10, r8
    r10 = v5376;

    // 0x141c513d8: mov rcx, r10
    rcx = v5389;

    // 0x141c513df: mov rsi, r10
    rsi = v5389;

    // 0x141c513f3: add rax, rdi
    rax = t122;

    // 0x141c51407: mov r8, r11
    r8 = v5378;

    // 0x141c5140a: mov rbx, r11
    rbx = v5378;

    // 0x141c5140d: xor r8, rdi
    r8 = v5439;

    // 0x141c51414: mov rcx, r8
    rcx = v5452;

    // 0x141c5141b: mov r10, r8
    r10 = v5452;

    // 0x141c51446: xor r11, r10
    r11 = v5508;

    // 0x141c5144d: mov rcx, r11
    rcx = v5517;

    // 0x141c51454: mov r8, r11
    r8 = v5517;

    // 0x141c51472: mov r11, rbx
    r11 = v5443;

    // 0x141c51475: mov r14, rbx
    r14 = v5443;

    // 0x141c51478: xor r11, r10
    r11 = v5564;

    // 0x141c5147f: mov rcx, r11
    rcx = v5577;

    // 0x141c51486: mov rbx, r11
    rbx = v5577;

    // 0x141c514c6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2967;

    // 0x141c514cc: mov r11, rcx
    r11 = v5666;

    // 0x141c514dd: mov rdi, r14
    rdi = v5568;

    // 0x141c514e0: xor rdi, rsi
    rdi = v5686;

    // 0x141c514e7: mov rcx, rdi
    rcx = v5697;

    // 0x141c514ee: mov r10, rdi
    r10 = v5697;

    // 0x141c514f8: mov r8, qword ptr [rbp - 0x38]
    r8 = v3324;

    // 0x141c51516: add rsi, rdx
    rsi = v4984;

    // 0x141c51519: mov rcx, r10
    rcx = v5757;

    // 0x141c5151c: sub rcx, rdx
    rcx = t123;

    // 0x141c5151f: sub rcx, r9
    rcx = v5787;

    // 0x141c51522: sub rcx, rax
    rcx = v5795;

    // 0x141c5152f: sub rax, rsi
    rax = t124;

    // 0x141c51536: sub rcx, rax
    rcx = v5803;

    // 0x141c51543: add rdx, rcx
    rdx = t125;

    // 0x141c51546: add rsi, qword ptr [rbp - 0x90]
    rsi = t126;

    // 0x141c5154d: add rsi, rax
    rsi = v5843;

    // 0x141c51554: add rsi, rdx
    rsi = v5851;

    // 0x141c5155b: mov r15, r12
    r15 = v4077;

    // 0x141c5155e: mov eax, r15d
    rax = t127;

    // 0x141c51561: and eax, 0x6606
    rax = t128;

    // 0x141c51566: add eax, eax
    rax = t129;

    // 0x141c5156d: lea esi, [r12 + rdx]
    rsi = t130;

    // 0x141c51577: and esi, r12d
    rsi = t131;

    // 0x141c5157a: neg eax
    rax = t132;

    // 0x141c5157c: lea r11d, [r15 + rax]
    r11 = t133;

    // 0x141c51580: add r11d, 0x106606
    r11 = t134;

    // 0x141c51587: and r11d, r12d
    r11 = t135;

    // 0x141c5158a: mov rcx, r15
    rcx = v5882;

    // 0x141c5158d: shr rcx, 0x15
    rcx = t136;

    // 0x141c51591: mov rax, r15
    rax = v5882;

    // 0x141c51594: shr rax, 0x14
    rax = t137;

    // 0x141c51598: and eax, 0x18c06d
    rax = t138;

    // 0x141c515a1: setb bl
    rbx = t139;

    // 0x141c515aa: seta r8b
    r8 = t140;

    // 0x141c515ae: add ecx, ebx
    rcx = t141;

    // 0x141c515b0: mov r9d, ebx
    r9 = t142;

    // 0x141c515bb: lea edx, [rcx + rsi]
    rdx = t143;

    // 0x141c515be: mov r14d, edx
    r14 = t143;

    // 0x141c515c1: sub edx, eax
    rdx = t144;

    // 0x141c515c3: sub edx, r8d
    rdx = t145;

    // 0x141c515c6: mov ebx, edx
    rbx = t145;

    // 0x141c515c8: shl rdx, 0x15
    rdx = t146;

    // 0x141c515cc: or r11, rdx
    r11 = t147;

    // 0x141c515cf: and r14d, r12d
    r14 = t148;

    // 0x141c515d2: and ebx, r12d
    rbx = t149;

    // 0x141c515d5: mov r10, r15
    r10 = v5882;

    // 0x141c515d8: shr r10, 0x2a
    r10 = t150;

    // 0x141c515dc: shr r15, 0x29
    r15 = t151;

    // 0x141c515e0: and r15d, 0x15141a
    r15 = t152;

    // 0x141c515f0: sete r13b
    r13 = t153;

    // 0x141c515f4: mov edx, r13d
    rdx = t154;

    // 0x141c515f7: and edx, r9d
    rdx = t155;

    // 0x141c515ff: setb dil
    rdi = t156;

    // 0x141c51603: or edx, edi
    rdx = t157;

    // 0x141c51605: mov ecx, r8d
    rcx = t158;

    // 0x141c5160c: add eax, r8d
    rax = t159;

    // 0x141c5160f: neg eax
    rax = t160;

    // 0x141c51619: sete r8b
    r8 = t161;

    // 0x141c5161d: mov esi, r8d
    rsi = t162;

    // 0x141c51620: and esi, ecx
    rsi = t163;

    // 0x141c51628: seta r9b
    r9 = t164;

    // 0x141c5162c: add edx, r10d
    rdx = t165;

    // 0x141c51639: and r14, r11
    r14 = t166;

    // 0x141c5163c: or esi, r9d
    rsi = t167;

    // 0x141c51645: lea ebx, [rdx + r11]
    rbx = t168;

    // 0x141c51649: mov r10d, ebx
    r10 = t168;

    // 0x141c5164c: and r10d, r12d
    r10 = t169;

    // 0x141c5164f: sub ebx, r15d
    rbx = t170;

    // 0x141c51652: sub ebx, esi
    rbx = t171;

    // 0x141c51654: and r12d, ebx
    r12 = t172;

    // 0x141c51657: shl rbx, 0x2a
    rbx = t173;

    // 0x141c5165b: or r14, rbx
    r14 = t174;

    // 0x141c5165e: mov rax, qword ptr [rbp - 0x20]
    rax = v3486;

    // 0x141c51662: mov rcx, rax
    rcx = v6313;

    // 0x141c51665: shr rcx, 0x3e
    rcx = t175;

    // 0x141c51669: shr rax, 0x3f
    rax = t176;

    // 0x141c5166d: xor eax, ecx
    rax = t177;

    // 0x141c5166f: and r13b, byte ptr [rbp - 0x60]
    r13 = t178;

    // 0x141c51673: or dil, r13b
    rdi = t179;

    // 0x141c51676: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2792;

    // 0x141c5167a: xor al, bl
    rax = t180;

    // 0x141c51682: sete cl
    rcx = t181;

    // 0x141c51685: and cl, dil
    rcx = t182;

    // 0x141c5168b: setb dl
    rdx = t183;

    // 0x141c5168e: or dl, cl
    rdx = t184;

    // 0x141c51690: xor dl, al
    rdx = t185;

    // 0x141c51692: and r8b, byte ptr [rbp - 0x68]
    r8 = t186;

    // 0x141c51696: or r9b, r8b
    r9 = t187;

    // 0x141c51699: or esi, r15d
    rsi = t188;

    // 0x141c5169c: neg esi
    rsi = t189;

    // 0x141c516a4: sete al
    rax = t190;

    // 0x141c516a7: and al, r9b
    rax = t191;

    // 0x141c516ad: seta cl
    rcx = t192;

    // 0x141c516b0: or cl, al
    rcx = t193;

    // 0x141c516b2: xor cl, dl
    rcx = t194;

    // 0x141c516b4: movzx eax, cl
    rax = t195;

    // 0x141c516b7: shl rax, 0x3f
    rax = t196;

    // 0x141c516bb: btr r14, 0x3f
    r14 = t197;

    // 0x141c516c0: or r14, rax
    r14 = t198;

    // 0x141c516ec: sub rax, r14
    rax = t199;

    // 0x141c516f4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3434;

    // 0x141c516f8: sub rdx, r14
    rdx = t200;

    // 0x141c516fb: lea rcx, [rax + r14]
    rcx = v6487;

    // 0x141c516ff: sub rdx, rax
    rdx = v6557;

    // 0x141c51702: mov rax, qword ptr [rbp - 0x10]
    rax = v5234;

    // 0x141c51706: or rax, qword ptr [rbp - 0x40]
    rax = v5309;

    // 0x141c5170e: mov r13, qword ptr [rbp - 0x18]
    r13 = v5666;

    // 0x141c51712: or r13, qword ptr [rbp - 0x38]
    r13 = v5728;

    // 0x141c51716: mov rdi, r13
    rdi = v6597;

    // 0x141c51719: mov r9, qword ptr [rbp - 0x78]
    r9 = v4823;

    // 0x141c5171d: or rdi, r9
    rdi = v6606;

    // 0x141c51727: mov rsi, rdi
    rsi = v6608;

    // 0x141c5172a: or rsi, rax
    rsi = v6577;

    // 0x141c51735: add rdx, rcx
    rdx = v6565;

    // 0x141c5173c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3078;

    // 0x141c51740: mov rax, rsi
    rax = v6669;

    // 0x141c51770: add rax, rcx
    rax = v6682;

    // 0x141c51798: mov r8, rax
    r8 = v6701;

    // 0x141c5179f: mov rsi, rax
    rsi = v6701;

    // 0x141c517e4: mov r11, rax
    r11 = v6701;

    // 0x141c5185e: or rsi, qword ptr [rbp - 0x10]
    rsi = v7085;

    // 0x141c51862: or r9, rsi
    r9 = v7092;

    // 0x141c5186f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3447;

    // 0x141c51876: imul rax, r8
    rax = t201;

    // 0x141c5187a: sub r8, rdx
    r8 = t202;

    // 0x141c5187d: imul r8, r9
    r8 = v7114;

    // 0x141c51881: sub rax, rdx
    rax = t203;

    // 0x141c51884: sub rax, r8
    rax = t204;

    // 0x141c51887: add r8, rdx
    r8 = t205;

    // 0x141c5188e: add rax, r8
    rax = v7142;

    // 0x141c5189f: mov r14, qword ptr [rbp - 0x20]
    r14 = v3486;

    // 0x141c518a3: sub rcx, r14
    rcx = t206;

    // 0x141c518b0: add r8, rcx
    r8 = t207;

    // 0x141c518bd: mov r9, qword ptr [rbp - 0x50]
    r9 = v3078;

    // 0x141c518c1: mov rbx, r9
    rbx = v7193;

    // 0x141c518c4: xor rbx, r10
    rbx = v7191;

    // 0x141c518cb: mov rcx, rbx
    rcx = v7204;

    // 0x141c518d2: mov r11, rbx
    r11 = v7204;

    // 0x141c518e9: mov r15, r9
    r15 = v7193;

    // 0x141c518ec: xor r15, rbx
    r15 = v7240;

    // 0x141c518f3: mov rcx, r15
    rcx = v7251;

    // 0x141c518fa: mov r12, r15
    r12 = v7251;

    // 0x141c51901: shr r12, cl
    r12 = v7266;

    // 0x141c51932: sub r10, r14
    r10 = t208;

    // 0x141c51935: lea rcx, [r8 + r14]
    rcx = v7171;

    // 0x141c51939: sub r10, r8
    r10 = v7321;

    // 0x141c51946: add r8, r10
    r8 = t209;

    // 0x141c51949: mov r15, qword ptr [rbp - 0x38]
    r15 = v5728;

    // 0x141c51951: add r8, rcx
    r8 = v7329;

    // 0x141c51954: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4730;

    // 0x141c5196c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2835;

    // 0x141c51974: mov r14, r13
    r14 = v6597;

    // 0x141c5197b: add r11, rbx
    r11 = v7374;

    // 0x141c5198f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5863;

    // 0x141c51993: lea rcx, [r10 + rcx + 0x85f]
    rcx = t210;

    // 0x141c5199f: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3182;

    // 0x141c519aa: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6650;

    // 0x141c519c8: setne al
    rax = t211;

    // 0x141c519cb: or al, byte ptr [rbp - 1]
    rax = t211;

    // 0x141c519d5: mov r13, qword ptr [rbp - 0x10]
    r13 = v6577;

    // 0x141c519d9: or rax, r13
    rax = v7493;

    // 0x141c519ed: imul r9, rax
    r9 = v7510;

    // 0x141c519fb: add rdi, r9
    rdi = v7518;

    // 0x141c51a09: mov rax, qword ptr [rbp - 0xf0]
    rax = v3512;

    // 0x141c51a10: sub rax, rbx
    rax = t212;

    // 0x141c51a13: sub rax, qword ptr [rbp - 0xa0]
    rax = t213;

    // 0x141c51a1a: mov rdx, rax
    rdx = v7579;

    // 0x141c51a27: add rax, rdx
    rax = t214;

    // 0x141c51a2a: or rsi, qword ptr [rbp - 0x98]
    rsi = v7092;

    // 0x141c51a31: imul rsi, rax
    rsi = v7591;

    // 0x141c51a35: add rsi, qword ptr [rbp - 0x60]
    rsi = t215;

    // 0x141c51a4b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x141c51a58: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3525;

    // 0x141c51a5f: add edx, r8d
    rdx = t216;

    // 0x141c51a62: add edx, 0x697c8dd
    rdx = t217;

    // 0x141c51a76: imul rdi, rdx
    rdi = t218;

    // 0x141c51a7a: sub rdi, r8
    rdi = t219;

    // 0x141c51a7d: mov r9, qword ptr [rbp - 0x18]
    r9 = v5666;

    // 0x141c51a85: lea rdx, [rdi + r8]
    rdx = v7647;

    // 0x141c51a89: imul r8, rsi
    r8 = t220;

    // 0x141c51a8d: sub r8, rdi
    r8 = v7691;

    // 0x141c51a94: add r8, rdx
    r8 = v7689;

    // 0x141c51a9f: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3473;

    // 0x141c51aa6: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3553;

    // 0x141c51aad: sub rdi, rdx
    rdi = t221;

    // 0x141c51ab0: mov r11, qword ptr [rbp - 0x80]
    r11 = v4771;

    // 0x141c51ab8: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3538;

    // 0x141c51abf: sub rsi, rdx
    rsi = t222;

    // 0x141c51ac2: add rdx, rdi
    rdx = v7726;

    // 0x141c51ac5: sub rsi, rdi
    rsi = v7746;

    // 0x141c51acd: add rsi, rdx
    rsi = v7754;

    // 0x141c51ad8: mov r8, qword ptr [rbp - 0x90]
    r8 = v3421;

    // 0x141c51adf: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4892;

    // 0x141c51afe: add rdi, rsi
    rdi = v7795;

    // 0x141c51b12: mov r9, qword ptr [rbp - 0x28]
    r9 = v5757;

    // 0x141c51b19: sub r9, rax
    r9 = v7845;

    // 0x141c51b2d: add rsi, rdx
    rsi = v7797;

    // 0x141c51b30: add rsi, rax
    rsi = v7875;

    // 0x141c51b40: add rax, rdi
    rax = v7893;

    // 0x141c51b55: add rax, qword ptr [rbp - 0xa8]
    rax = t223;

    // 0x141c51b61: mov rsi, r8
    rsi = v7793;

    // 0x141c51b64: mov r9, qword ptr [rbp - 0x88]
    r9 = v3499;

    // 0x141c51b7b: add rdx, rax
    rdx = v7948;

    // 0x141c51b90: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4481;

    // 0x141c51b97: imul rax, rsi
    rax = t224;

    // 0x141c51ba5: imul rdx, rsi
    rdx = t225;

    // 0x141c51bb3: add rsi, rdx
    rsi = t226;

    // 0x141c51bba: sub rdx, rsi
    rdx = v7985;

    // 0x141c51bbd: add r10, rdx
    r10 = t227;

    // 0x141c51bc5: sub rdx, r10
    rdx = v8003;

    // 0x141c51bd2: add rdi, rdx
    rdi = t228;

    // 0x141c51bd9: sub rdx, rdi
    rdx = v8023;

    // 0x141c51be6: add r8, rdx
    r8 = t229;

    // 0x141c51bed: add rax, r9
    rax = t230;

    // 0x141c51bf0: add rax, rsi
    rax = v8067;

    // 0x141c51bf3: add rax, r10
    rax = v8075;

    // 0x141c51bf6: add rax, rdi
    rax = v8083;

    // 0x141c51bf9: add rax, r8
    rax = v8091;

    // 0x141c51c06: add rdx, rax
    rdx = t231;

    // 0x141c51c09: add rdx, qword ptr [rbp - 0x20]
    rdx = t232;

    // 0x141c51c14: pop rbp
    rbp = v2057;

    // 0x140438db6: mov rsp, r12
    rsp = v7418;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7431;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7154;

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
    rsi = v7355;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7550;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7610;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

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
    rdi = v7707;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7774;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v8151;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v8151;

    // 0x140016112: imul r9, r8
    r9 = t233;

    // 0x140016116: mov r10, r9
    r10 = v8267;

    // 0x140016119: shr r10, 0x20
    r10 = t234;

    // 0x14001611d: mov rcx, r9
    rcx = v8267;

    // 0x140016120: shr rcx, 0x3c
    rcx = t235;

    // 0x140016124: shr r10, cl
    r10 = t236;

    // 0x140016127: xor r10, r9
    r10 = t237;

    // 0x14001612a: imul r10, r8
    r10 = t238;

    // 0x14001612e: xor r10, rax
    r10 = t239;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t240;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t241;

    // 0x140016155: xor rcx, rax
    rcx = t242;

    // 0x140016158: xor rcx, rdx
    rcx = t243;

    // 0x140016165: imul rax, r10
    rax = t244;

    // 0x140016170: sub rdx, rax
    rdx = t245;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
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
    *(uint8_t*)0x7fff001fee77 = t253;
    *(uint8_t*)0x7fff001fee76 = t254;
    *(uint8_t*)0x7fff001fee75 = t255;
    *(uint8_t*)0x7fff001fee74 = t256;
    *(uint8_t*)0x7fff001fee73 = t257;
    *(uint8_t*)0x7fff001fee72 = t258;
    *(uint8_t*)0x7fff001fee71 = t259;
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
    *(uint8_t*)0x7fff001fee97 = t260;
    *(uint8_t*)0x7fff001fee96 = t261;
    *(uint8_t*)0x7fff001fee95 = t262;
    *(uint8_t*)0x7fff001fee94 = t263;
    *(uint8_t*)0x7fff001fee93 = t264;
    *(uint8_t*)0x7fff001fee92 = t265;
    *(uint8_t*)0x7fff001fee91 = t266;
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
    *(uint8_t*)0x7fff001feecf = t267;
    *(uint8_t*)0x7fff001feece = t268;
    *(uint8_t*)0x7fff001feecd = t269;
    *(uint8_t*)0x7fff001feecc = t270;
    *(uint8_t*)0x7fff001feecb = t271;
    *(uint8_t*)0x7fff001feeca = t272;
    *(uint8_t*)0x7fff001feec9 = t273;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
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
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t288;
    *(uint8_t*)0x7fff001fef3e = t289;
    *(uint8_t*)0x7fff001fef3d = t290;
    *(uint8_t*)0x7fff001fef3c = t291;
    *(uint8_t*)0x7fff001fef3b = t292;
    *(uint8_t*)0x7fff001fef3a = t293;
    *(uint8_t*)0x7fff001fef39 = t294;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t295;
    *(uint8_t*)0x7fff001fef46 = t296;
    *(uint8_t*)0x7fff001fef45 = t297;
    *(uint8_t*)0x7fff001fef44 = t298;
    *(uint8_t*)0x7fff001fef43 = t299;
    *(uint8_t*)0x7fff001fef42 = t300;
    *(uint8_t*)0x7fff001fef41 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef97 = t309;
    *(uint8_t*)0x7fff001fef96 = t310;
    *(uint8_t*)0x7fff001fef95 = t311;
    *(uint8_t*)0x7fff001fef94 = t312;
    *(uint8_t*)0x7fff001fef93 = t313;
    *(uint8_t*)0x7fff001fef92 = t314;
    *(uint8_t*)0x7fff001fef91 = t315;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t316;
    *(uint8_t*)0x7fff001fef9e = t317;
    *(uint8_t*)0x7fff001fef9d = t318;
    *(uint8_t*)0x7fff001fef9c = t319;
    *(uint8_t*)0x7fff001fef9b = t320;
    *(uint8_t*)0x7fff001fef9a = t321;
    *(uint8_t*)0x7fff001fef99 = t322;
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
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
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

    // 0x140491251: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427b6c28: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427b6c39: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c50b49: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c50b75: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf7459241f6ff5c5e;

    // 0x141c50b7e: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x141c50b96: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xff91b17d92e23f3c;

    // 0x141c50b9d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x141c50bab: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xff91b17d92e23f3b;

    // 0x141c50bb1: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141c50bc3: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2835;

    // 0x141c50bed: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x62;
    *(uint8_t*)0x7fff001fee06 = 0x70;
    *(uint8_t*)0x7fff001fee05 = 0x6d;
    *(uint8_t*)0x7fff001fee04 = 0x9a;
    *(uint8_t*)0x7fff001fee03 = 0x3c;
    *(uint8_t*)0x7fff001fee02 = 0x82;
    *(uint8_t*)0x7fff001fee01 = 0x87;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141c50bf1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xda9596f49fadacca;

    // 0x141c50bf7: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2967;

    // 0x141c50cab: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3078;

    // 0x141c50cd7: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3134;

    // 0x141c50d28: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c50d39: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3324;

    // 0x141c50d66: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v3182;

    // 0x141c50d71: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x45;
    *(uint8_t*)0x7fff001feda6 = 0xe1;
    *(uint8_t*)0x7fff001feda5 = 0x22;
    *(uint8_t*)0x7fff001feda4 = 0xa5;
    *(uint8_t*)0x7fff001feda3 = 0xf6;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xd4;
    *(uint64_t*)0x7fff001feda0 = v3421;

    // 0x141c50d7c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t330;
    *(uint8_t*)0x7fff001fedee = t331;
    *(uint8_t*)0x7fff001feded = t332;
    *(uint8_t*)0x7fff001fedec = t333;
    *(uint8_t*)0x7fff001fedeb = t334;
    *(uint8_t*)0x7fff001fedea = t335;
    *(uint8_t*)0x7fff001fede9 = t336;
    *(uint64_t*)0x7fff001fede8 = v3434;

    // 0x141c50d84: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t337;
    *(uint8_t*)0x7fff001fed5e = t338;
    *(uint8_t*)0x7fff001fed5d = t339;
    *(uint8_t*)0x7fff001fed5c = t340;
    *(uint8_t*)0x7fff001fed5b = t341;
    *(uint8_t*)0x7fff001fed5a = t342;
    *(uint8_t*)0x7fff001fed59 = t343;
    *(uint64_t*)0x7fff001fed58 = v3447;

    // 0x141c50d8f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3460;

    // 0x141c50d97: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t344;
    *(uint8_t*)0x7fff001fed2e = t345;
    *(uint8_t*)0x7fff001fed2d = t346;
    *(uint8_t*)0x7fff001fed2c = t347;
    *(uint8_t*)0x7fff001fed2b = t348;
    *(uint8_t*)0x7fff001fed2a = t349;
    *(uint8_t*)0x7fff001fed29 = t350;
    *(uint64_t*)0x7fff001fed28 = v3473;

    // 0x141c50da5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t351;
    *(uint8_t*)0x7fff001fee16 = t352;
    *(uint8_t*)0x7fff001fee15 = t353;
    *(uint8_t*)0x7fff001fee14 = t354;
    *(uint8_t*)0x7fff001fee13 = t355;
    *(uint8_t*)0x7fff001fee12 = t356;
    *(uint8_t*)0x7fff001fee11 = t357;
    *(uint64_t*)0x7fff001fee10 = v3486;

    // 0x141c50db0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3499;

    // 0x141c50dbe: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t358;
    *(uint8_t*)0x7fff001fed46 = t359;
    *(uint8_t*)0x7fff001fed45 = t360;
    *(uint8_t*)0x7fff001fed44 = t361;
    *(uint8_t*)0x7fff001fed43 = t362;
    *(uint8_t*)0x7fff001fed42 = t363;
    *(uint8_t*)0x7fff001fed41 = t364;
    *(uint64_t*)0x7fff001fed40 = v3512;

    // 0x141c50dcc: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t365;
    *(uint8_t*)0x7fff001fed3e = t366;
    *(uint8_t*)0x7fff001fed3d = t367;
    *(uint8_t*)0x7fff001fed3c = t368;
    *(uint8_t*)0x7fff001fed3b = t369;
    *(uint8_t*)0x7fff001fed3a = t370;
    *(uint8_t*)0x7fff001fed39 = t371;
    *(uint64_t*)0x7fff001fed38 = v3525;

    // 0x141c50dda: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t372;
    *(uint8_t*)0x7fff001fed36 = t373;
    *(uint8_t*)0x7fff001fed35 = t374;
    *(uint8_t*)0x7fff001fed34 = t375;
    *(uint8_t*)0x7fff001fed33 = t376;
    *(uint8_t*)0x7fff001fed32 = t377;
    *(uint8_t*)0x7fff001fed31 = t378;
    *(uint64_t*)0x7fff001fed30 = v3538;

    // 0x141c50e37: mov eax, r10d
    *(bytes<0>*)<sym> = t379;

    // 0x141c50e61: mov r13d, eax
    *(bytes<0>*)<sym> = t380;

    // 0x141c50e64: and r13d, r15d
    *(bytes<0>*)<sym> = t381;

    // 0x141c50e67: lea r11d, [rdx + rax]
    *(bytes<0>*)<sym> = t380;

    // 0x141c50e6b: and r11d, r15d
    *(bytes<0>*)<sym> = t382;

    // 0x141c50e71: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3553;

    // 0x141c50e83: mov ecx, r10d
    *(bytes<0>*)<sym> = t383;

    // 0x141c50e86: and ecx, r15d
    *(bytes<0>*)<sym> = t384;

    // 0x141c50e8c: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c50e96: add r10d, r12d
    *(bytes<0>*)<sym> = t383;

    // 0x141c50e99: and r15d, r10d
    *(bytes<0>*)<sym> = t385;

    // 0x141c50ead: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c50eb3: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c50ed4: movzx ecx, r14b
    *(bytes<0>*)<sym> = t386;
    *(bytes<0>*)<sym> = t387;

    // 0x141c5109c: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4067;

    // 0x141c510b6: cmp rbx, rax
    *(bytes<0>*)<sym> = t388;

    // 0x141c510e8: and esi, r10d
    *(bytes<0>*)<sym> = t389;

    // 0x141c510eb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t390;
    *(uint8_t*)0x7fff001fed66 = t391;
    *(uint8_t*)0x7fff001fed65 = t392;
    *(uint8_t*)0x7fff001fed64 = t393;
    *(uint8_t*)0x7fff001fed63 = t394;
    *(uint8_t*)0x7fff001fed62 = t395;
    *(uint8_t*)0x7fff001fed61 = t396;
    *(uint64_t*)0x7fff001fed60 = v4481;

    // 0x141c51138: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x8e;
    *(uint8_t*)0x7fff001fed7e = 0x9a;
    *(uint8_t*)0x7fff001fed7d = 0x5f;
    *(uint8_t*)0x7fff001fed7c = 0xe4;
    *(uint8_t*)0x7fff001fed7b = 0xd1;
    *(uint8_t*)0x7fff001fed7a = 0x83;
    *(uint8_t*)0x7fff001fed79 = 0x42;
    *(uint64_t*)0x7fff001fed78 = v4570;

    // 0x141c511a3: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x6f;
    *(uint8_t*)0x7fff001fed76 = 0x4d;
    *(uint8_t*)0x7fff001fed75 = 0x21;
    *(uint8_t*)0x7fff001fed74 = 0x60;
    *(uint8_t*)0x7fff001fed73 = 0x3e;
    *(uint8_t*)0x7fff001fed72 = 0x20;
    *(uint8_t*)0x7fff001fed71 = 0x2;
    *(uint64_t*)0x7fff001fed70 = v4690;

    // 0x141c511c4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x38;
    *(uint8_t*)0x7fff001fed86 = 0xa9;
    *(uint8_t*)0x7fff001fed85 = 0x1e;
    *(uint8_t*)0x7fff001fed84 = 0x53;
    *(uint8_t*)0x7fff001fed83 = 0xdb;
    *(uint8_t*)0x7fff001fed82 = 0x77;
    *(uint8_t*)0x7fff001fed81 = 0xb7;
    *(uint64_t*)0x7fff001fed80 = v4730;

    // 0x141c511d5: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x6e;

    // 0x141c511e0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4771;

    // 0x141c5120b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4823;

    // 0x141c5123b: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0xbb;
    *(uint8_t*)0x7fff001fed6e = 0x6a;
    *(uint8_t*)0x7fff001fed6d = 0xe7;
    *(uint8_t*)0x7fff001fed6c = 0x13;
    *(uint8_t*)0x7fff001fed6b = 0x91;
    *(uint8_t*)0x7fff001fed6a = 0x8f;
    *(uint8_t*)0x7fff001fed69 = 0x2d;
    *(uint64_t*)0x7fff001fed68 = v4892;

    // 0x141c51363: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5234;

    // 0x141c513a2: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5309;

    // 0x141c513b0: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t397;
    *(uint8_t*)0x7fff001fed8e = t398;
    *(uint8_t*)0x7fff001fed8d = t399;
    *(uint8_t*)0x7fff001fed8c = t400;
    *(uint8_t*)0x7fff001fed8b = t401;
    *(uint8_t*)0x7fff001fed8a = t402;
    *(uint8_t*)0x7fff001fed89 = t403;
    *(uint64_t*)0x7fff001fed88 = v5340;

    // 0x141c514cf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5666;

    // 0x141c514ff: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5728;

    // 0x141c5150e: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x2d;
    *(uint8_t*)0x7fff001fee0e = 0xbb;
    *(uint8_t*)0x7fff001fee0d = 0x35;
    *(uint8_t*)0x7fff001fee0c = 0x93;
    *(uint8_t*)0x7fff001fee0b = 0xb2;
    *(uint8_t*)0x7fff001fee0a = 0xbe;
    *(uint8_t*)0x7fff001fee09 = 0xe5;
    *(uint64_t*)0x7fff001fee08 = v5757;

    // 0x141c51557: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t404;
    *(uint8_t*)0x7fff001fedc6 = t405;
    *(uint8_t*)0x7fff001fedc5 = t406;
    *(uint8_t*)0x7fff001fedc4 = t407;
    *(uint8_t*)0x7fff001fedc3 = t408;
    *(uint8_t*)0x7fff001fedc2 = t409;
    *(uint8_t*)0x7fff001fedc1 = t410;
    *(uint64_t*)0x7fff001fedc0 = v5863;

    // 0x141c5155e: mov eax, r15d
    *(bytes<0>*)<sym> = t411;

    // 0x141c51561: and eax, 0x6606
    *(bytes<0>*)<sym> = t412;

    // 0x141c51566: add eax, eax
    *(bytes<0>*)<sym> = t413;

    // 0x141c5156d: lea esi, [r12 + rdx]
    *(bytes<0>*)<sym> = t414;

    // 0x141c51577: and esi, r12d
    *(bytes<0>*)<sym> = t415;

    // 0x141c5157a: neg eax
    *(bytes<0>*)<sym> = t416;

    // 0x141c5157c: lea r11d, [r15 + rax]
    *(bytes<0>*)<sym> = t417;

    // 0x141c51580: add r11d, 0x106606
    *(bytes<0>*)<sym> = t418;

    // 0x141c51587: and r11d, r12d
    *(bytes<0>*)<sym> = t419;

    // 0x141c51598: and eax, 0x18c06d
    *(bytes<0>*)<sym> = t420;

    // 0x141c5159f: cmp esi, edx
    *(bytes<0>*)<sym> = t421;

    // 0x141c515a7: cmp r11d, esi
    *(bytes<0>*)<sym> = t422;

    // 0x141c515ae: add ecx, ebx
    *(bytes<0>*)<sym> = t423;

    // 0x141c515b0: mov r9d, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x141c515b3: mov dword ptr [rbp - 0x60], ebx
    *(uint32_t*)0x7fff001fedd0 = t424;

    // 0x141c515bb: lea edx, [rcx + rsi]
    *(bytes<0>*)<sym> = t425;

    // 0x141c515c1: sub edx, eax
    *(bytes<0>*)<sym> = t426;

    // 0x141c515c3: sub edx, r8d
    *(bytes<0>*)<sym> = t427;

    // 0x141c515cf: and r14d, r12d
    *(bytes<0>*)<sym> = t428;

    // 0x141c515d2: and ebx, r12d
    *(bytes<0>*)<sym> = t429;

    // 0x141c515e0: and r15d, 0x15141a
    *(bytes<0>*)<sym> = t430;

    // 0x141c515ea: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t431;

    // 0x141c515f4: mov edx, r13d
    *(bytes<0>*)<sym> = t432;

    // 0x141c515f7: and edx, r9d
    *(bytes<0>*)<sym> = t433;

    // 0x141c515fc: cmp r14d, esi
    *(bytes<0>*)<sym> = t434;

    // 0x141c51603: or edx, edi
    *(bytes<0>*)<sym> = t435;

    // 0x141c51605: mov ecx, r8d
    *(bytes<0>*)<sym> = t436;

    // 0x141c51608: mov dword ptr [rbp - 0x68], r8d
    *(uint32_t*)0x7fff001fedc8 = t436;

    // 0x141c5160c: add eax, r8d
    *(bytes<0>*)<sym> = t437;

    // 0x141c5160f: neg eax
    *(bytes<0>*)<sym> = t438;

    // 0x141c51614: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t439;

    // 0x141c5161d: mov esi, r8d
    *(bytes<0>*)<sym> = t440;

    // 0x141c51620: and esi, ecx
    *(bytes<0>*)<sym> = t441;

    // 0x141c51625: cmp ebx, r14d
    *(bytes<0>*)<sym> = t442;

    // 0x141c5162c: add edx, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x141c5163c: or esi, r9d
    *(bytes<0>*)<sym> = t444;

    // 0x141c51645: lea ebx, [rdx + r11]
    *(bytes<0>*)<sym> = t445;

    // 0x141c5164c: and r10d, r12d
    *(bytes<0>*)<sym> = t446;

    // 0x141c5164f: sub ebx, r15d
    *(bytes<0>*)<sym> = t447;

    // 0x141c51652: sub ebx, esi
    *(bytes<0>*)<sym> = t448;

    // 0x141c51654: and r12d, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x141c5166d: xor eax, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x141c5167c: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t451;

    // 0x141c51688: cmp r10d, r11d
    *(bytes<0>*)<sym> = t452;

    // 0x141c51699: or esi, r15d
    *(bytes<0>*)<sym> = t453;

    // 0x141c5169c: neg esi
    *(bytes<0>*)<sym> = t454;

    // 0x141c5169e: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t455;

    // 0x141c516aa: cmp r12d, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x141c516b4: movzx eax, cl
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x141c516d0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x8f;
    *(uint8_t*)0x7fff001fed96 = 0xc1;
    *(uint8_t*)0x7fff001fed95 = 0x7d;
    *(uint8_t*)0x7fff001fed94 = 0x32;
    *(uint8_t*)0x7fff001fed93 = 0x2d;
    *(uint8_t*)0x7fff001fed92 = 0xc4;
    *(uint8_t*)0x7fff001fed91 = 0x2f;
    *(uint64_t*)0x7fff001fed90 = v6496;

    // 0x141c516e8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x7;
    *(uint8_t*)0x7fff001fedd6 = 0xd3;
    *(uint8_t*)0x7fff001fedd5 = 0x81;
    *(uint8_t*)0x7fff001fedd4 = 0x83;
    *(uint8_t*)0x7fff001fedd3 = 0x62;
    *(uint8_t*)0x7fff001fedd2 = 0xd9;
    *(uint8_t*)0x7fff001fedd1 = 0xc1;
    *(uint64_t*)0x7fff001fedd0 = v6524;

    // 0x141c5170a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6577;

    // 0x141c51720: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6608;

    // 0x141c5172d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6628;

    // 0x141c51738: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t459;
    *(uint8_t*)0x7fff001fedee = t460;
    *(uint8_t*)0x7fff001feded = t461;
    *(uint8_t*)0x7fff001fedec = t462;
    *(uint8_t*)0x7fff001fedeb = t463;
    *(uint8_t*)0x7fff001fedea = t464;
    *(uint8_t*)0x7fff001fede9 = t465;
    *(uint64_t*)0x7fff001fede8 = v6650;

    // 0x141c517ae: cmp r10d, 0xd48dd8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c517ba: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c517f7: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c51801: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c51814: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c51820: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c5199b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t466;
    *(uint8_t*)0x7fff001fee16 = t467;
    *(uint8_t*)0x7fff001fee15 = t468;
    *(uint8_t*)0x7fff001fee14 = t469;
    *(uint8_t*)0x7fff001fee13 = t470;
    *(uint8_t*)0x7fff001fee12 = t471;
    *(uint8_t*)0x7fff001fee11 = t472;
    *(uint64_t*)0x7fff001fee10 = v7405;

    // 0x141c519a6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t466;
    *(uint8_t*)0x7fff001fee46 = t467;
    *(uint8_t*)0x7fff001fee45 = t468;
    *(uint8_t*)0x7fff001fee44 = t469;
    *(uint8_t*)0x7fff001fee43 = t470;
    *(uint8_t*)0x7fff001fee42 = t471;
    *(uint8_t*)0x7fff001fee41 = t472;
    *(uint64_t*)0x7fff001fee40 = v7405;

    // 0x141c519ae: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
    *(uint64_t*)0x7fff001fee48 = v7431;

    // 0x141c519b3: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
    *(uint64_t*)0x7fff001fee70 = v7154;

    // 0x141c519b8: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t487;
    *(uint8_t*)0x7fff001feece = t488;
    *(uint8_t*)0x7fff001feecd = t489;
    *(uint8_t*)0x7fff001feecc = t490;
    *(uint8_t*)0x7fff001feecb = t491;
    *(uint8_t*)0x7fff001feeca = t492;
    *(uint8_t*)0x7fff001feec9 = t493;
    *(uint64_t*)0x7fff001feec8 = v7355;

    // 0x141c519c0: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7386;

    // 0x141c51a01: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7550;

    // 0x141c51a39: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t494;
    *(uint8_t*)0x7fff001fef46 = t495;
    *(uint8_t*)0x7fff001fef45 = t496;
    *(uint8_t*)0x7fff001fef44 = t497;
    *(uint8_t*)0x7fff001fef43 = t498;
    *(uint8_t*)0x7fff001fef42 = t499;
    *(uint8_t*)0x7fff001fef41 = t500;
    *(uint64_t*)0x7fff001fef40 = v7610;

    // 0x141c51a5f: add edx, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x141c51a62: add edx, 0x697c8dd
    *(bytes<0>*)<sym> = t502;

    // 0x141c51a97: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t503;
    *(uint8_t*)0x7fff001fef9e = t504;
    *(uint8_t*)0x7fff001fef9d = t505;
    *(uint8_t*)0x7fff001fef9c = t506;
    *(uint8_t*)0x7fff001fef9b = t507;
    *(uint8_t*)0x7fff001fef9a = t508;
    *(uint8_t*)0x7fff001fef99 = t509;
    *(uint64_t*)0x7fff001fef98 = v7707;

    // 0x141c51ad0: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t510;
    *(uint8_t*)0x7fff001fefb6 = t511;
    *(uint8_t*)0x7fff001fefb5 = t512;
    *(uint8_t*)0x7fff001fefb4 = t513;
    *(uint8_t*)0x7fff001fefb3 = t514;
    *(uint8_t*)0x7fff001fefb2 = t515;
    *(uint8_t*)0x7fff001fefb1 = t516;
    *(uint64_t*)0x7fff001fefb0 = v7774;

    // 0x141c51b43: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x2d;
    *(uint8_t*)0x7fff001fefde = 0xf6;
    *(uint8_t*)0x7fff001fefdd = 0x7a;
    *(uint8_t*)0x7fff001fefdc = 0x11;
    *(uint8_t*)0x7fff001fefdb = 0x7d;
    *(uint8_t*)0x7fff001fefda = 0x13;
    *(uint8_t*)0x7fff001fefd9 = 0x55;
    *(uint64_t*)0x7fff001fefd8 = v7901;

    // 0x141c51b7e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x43;
    *(uint8_t*)0x7fff001fefe1 = 0xe5;
    *(uint64_t*)0x7fff001fefe0 = v7956;

    // 0x140438db9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x8d;
    *(uint64_t*)0x7fff001fee38 = 0x140438dbe;

    // 0x140438dc6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x8d;
    *(uint64_t*)0x7fff001feff8 = 0x140438dca;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t517;
    *(uint8_t*)0x7fff001feff6 = t518;
    *(uint8_t*)0x7fff001feff5 = t519;
    *(uint8_t*)0x7fff001feff4 = t520;
    *(uint8_t*)0x7fff001feff3 = t521;
    *(uint8_t*)0x7fff001feff2 = t522;
    *(uint8_t*)0x7fff001feff1 = t523;
    *(uint64_t*)0x7fff001feff0 = v8171;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t524;
    *(uint8_t*)0x7fff001fefee = t525;
    *(uint8_t*)0x7fff001fefed = t526;
    *(uint8_t*)0x7fff001fefec = t527;
    *(uint8_t*)0x7fff001fefeb = t528;
    *(uint8_t*)0x7fff001fefea = t529;
    *(uint8_t*)0x7fff001fefe9 = t530;
    *(uint64_t*)0x7fff001fefe8 = v8201;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x2a78ddbf0f2d06d0: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t531;
    *(uint8_t*)0x97c2019f3a4a6f10 = t531;

    // 0x2a78ddbf0f2d06d2: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t532;
    *(uint8_t*)0x97c2019f3a4a6f10 = t532;

    // 0x2a78ddbf0f2d06d4: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t533;
    *(uint8_t*)0x97c2019f3a4a6f10 = t533;

    // 0x2a78ddbf0f2d06d6: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t534;
    *(uint8_t*)0x97c2019f3a4a6f10 = t534;

    // 0x2a78ddbf0f2d06d8: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t535;
    *(uint8_t*)0x97c2019f3a4a6f10 = t535;

    // 0x2a78ddbf0f2d06da: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t536;
    *(uint8_t*)0x97c2019f3a4a6f10 = t536;

    // 0x2a78ddbf0f2d06dc: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t537;
    *(uint8_t*)0x97c2019f3a4a6f10 = t537;

    // 0x2a78ddbf0f2d06de: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t538;
    *(uint8_t*)0x97c2019f3a4a6f10 = t538;

    // 0x2a78ddbf0f2d06e0: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t539;
    *(uint8_t*)0x97c2019f3a4a6f10 = t539;

    // 0x2a78ddbf0f2d06e2: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t540;
    *(uint8_t*)0x97c2019f3a4a6f10 = t540;

    // 0x2a78ddbf0f2d06e4: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t541;
    *(uint8_t*)0x97c2019f3a4a6f10 = t541;

    // 0x2a78ddbf0f2d06e6: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t542;
    *(uint8_t*)0x97c2019f3a4a6f10 = t542;

    // 0x2a78ddbf0f2d06e8: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t543;
    *(uint8_t*)0x97c2019f3a4a6f10 = t543;

    // 0x2a78ddbf0f2d06ea: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t544;
    *(uint8_t*)0x97c2019f3a4a6f10 = t544;

    // 0x2a78ddbf0f2d06ec: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t545;
    *(uint8_t*)0x97c2019f3a4a6f10 = t545;

    // 0x2a78ddbf0f2d06ee: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t546;
    *(uint8_t*)0x97c2019f3a4a6f10 = t546;

    // 0x2a78ddbf0f2d06f0: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t547;
    *(uint8_t*)0x97c2019f3a4a6f10 = t547;

    // 0x2a78ddbf0f2d06f2: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t548;
    *(uint8_t*)0x97c2019f3a4a6f10 = t548;

    // 0x2a78ddbf0f2d06f4: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t549;
    *(uint8_t*)0x97c2019f3a4a6f10 = t549;

    // 0x2a78ddbf0f2d06f6: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t550;
    *(uint8_t*)0x97c2019f3a4a6f10 = t550;

    // 0x2a78ddbf0f2d06f8: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t551;
    *(uint8_t*)0x97c2019f3a4a6f10 = t551;

    // 0x2a78ddbf0f2d06fa: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t552;
    *(uint8_t*)0x97c2019f3a4a6f10 = t552;

    // 0x2a78ddbf0f2d06fc: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t553;
    *(uint8_t*)0x97c2019f3a4a6f10 = t553;

    // 0x2a78ddbf0f2d06fe: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t554;
    *(uint8_t*)0x97c2019f3a4a6f10 = t554;

    // 0x2a78ddbf0f2d0700: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t555;
    *(uint8_t*)0x97c2019f3a4a6f10 = t555;

    // 0x2a78ddbf0f2d0702: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t556;
    *(uint8_t*)0x97c2019f3a4a6f10 = t556;

    // 0x2a78ddbf0f2d0704: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t557;
    *(uint8_t*)0x97c2019f3a4a6f10 = t557;

    // 0x2a78ddbf0f2d0706: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t558;
    *(uint8_t*)0x97c2019f3a4a6f10 = t558;

    // 0x2a78ddbf0f2d0708: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t559;
    *(uint8_t*)0x97c2019f3a4a6f10 = t559;

    // 0x2a78ddbf0f2d070a: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t560;
    *(uint8_t*)0x97c2019f3a4a6f10 = t560;

    // 0x2a78ddbf0f2d070c: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t561;
    *(uint8_t*)0x97c2019f3a4a6f10 = t561;

    // 0x2a78ddbf0f2d070e: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t562;
    *(uint8_t*)0x97c2019f3a4a6f10 = t562;

    // 0x2a78ddbf0f2d0710: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t563;
    *(uint8_t*)0x97c2019f3a4a6f10 = t563;

    // 0x2a78ddbf0f2d0712: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t564;
    *(uint8_t*)0x97c2019f3a4a6f10 = t564;

    // 0x2a78ddbf0f2d0714: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t565;
    *(uint8_t*)0x97c2019f3a4a6f10 = t565;

    // 0x2a78ddbf0f2d0716: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t566;
    *(uint8_t*)0x97c2019f3a4a6f10 = t566;

    // 0x2a78ddbf0f2d0718: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t567;
    *(uint8_t*)0x97c2019f3a4a6f10 = t567;

    // 0x2a78ddbf0f2d071a: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t568;
    *(uint8_t*)0x97c2019f3a4a6f10 = t568;

    // 0x2a78ddbf0f2d071c: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t569;
    *(uint8_t*)0x97c2019f3a4a6f10 = t569;

    // 0x2a78ddbf0f2d071e: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t570;
    *(uint8_t*)0x97c2019f3a4a6f10 = t570;

    // 0x2a78ddbf0f2d0720: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t571;
    *(uint8_t*)0x97c2019f3a4a6f10 = t571;

    // 0x2a78ddbf0f2d0722: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t572;
    *(uint8_t*)0x97c2019f3a4a6f10 = t572;

    // 0x2a78ddbf0f2d0724: add byte ptr [rax], al
    *(uint8_t*)0x97c2019f3a4a6f10 = t573;
    *(uint8_t*)0x97c2019f3a4a6f10 = t573;
```

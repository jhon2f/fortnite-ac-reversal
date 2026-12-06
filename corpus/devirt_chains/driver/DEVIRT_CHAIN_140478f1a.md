# Devirtualized pseudocode — chain driver_140478f1a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140478f1a` |
| seed | `0xde7a86ac5fd6fa76` |
| insns_emulated | `4000` |
| expected_insns | `807` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5173723e264cc731` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 838 |
| raw mem_writes | 7366 |
| stmts after lifting | 8204 |
| constant-only writes before fold | 7199 |
| constant-only writes after fold  | 7199 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 6694 |
| CSE duplicate RHS avoided | 40 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffff
   rcx = 0x0
   rdx = 0x0
   r12 = 0xca594048
   r13 = 0x7e88a3f554429848
   rsp = 0x7fff001fef48
   rip = 0x5173723e264cc733
```

## CSE common sub-expressions

```
    t1 = (v4101 ^ v4097)
    t2 = (v4103 * v4097)
    t3 = (v4114 >> 0x3c)
    t4 = (v4123 >> 0x20)
    t5 = (v4125 >> (zext<64>(extract<7:0>(v4116)) & 0x3f))
    t6 = (v4141 ^ v4139)
    t7 = (v4143 * v4139)
    t8 = (v4154 >> 0x3c)
    t9 = (v4163 >> 0x20)
   t10 = (v4165 >> (zext<64>(extract<7:0>(v4156)) & 0x3f))
   t11 = (v4132 ^ v4110)
   t12 = (v4179 * v4097)
   t13 = (v4172 ^ v4150)
   t14 = (v4190 * v4139)
   t15 = (v4197 ^ v4186)
   t16 = (v4208 ^ v4201)
   t17 = (v4219 ^ v4217)
   t18 = (v4221 * v4217)
   t19 = (v4232 >> 0x3c)
   t20 = (v4241 >> 0x20)
   t21 = (v4243 >> (zext<64>(extract<7:0>(v4234)) & 0x3f))
   t22 = (v4250 ^ v4228)
   t23 = (v4257 * v4217)
   t24 = (v4264 ^ v4186)
   t25 = (v4275 ^ v4268)
   t26 = (v4286 ^ v4284)
   t27 = (v4288 * v4284)
   t28 = (v4299 >> 0x3c)
   t29 = (v4308 >> 0x20)
   t30 = (v4310 >> (zext<64>(extract<7:0>(v4301)) & 0x3f))
   t31 = (v4277 | v4210)
   t32 = (v4317 ^ v4295)
   t33 = (v4331 * v4284)
   t34 = (v4338 ^ v4186)
   t35 = (v4349 ^ v4342)
   t36 = (v4351 | v4324)
   t37 = concat(0x0, ((v4443 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4449)
   t39 = (v4099 ^ v4470)
   t40 = (v4472 * v4470)
   t41 = (v4483 >> 0x3c)
   t42 = (v4492 >> 0x20)
   t43 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t44 = (v4501 ^ v4479)
   t45 = (v4508 * v4470)
   t46 = (v4515 ^ v4186)
   t47 = (v4519 - v4526)
   t48 = (v4542 + v4534)
   t49 = (v4544 * v4457)
   t50 = (v4526 + v4765)
   t51 = (v4825 - v4817)
   t52 = (v5044 - v4835)
   t53 = (v5051 - v4850)
   t54 = (v5067 + v5059)
   t55 = (v5081 + v4835)
   t56 = (v5102 - v5094)
   t57 = (v5116 ^ v5112)
   t58 = (v5118 * v5112)
   t59 = (v5129 >> 0x3c)
   t60 = (v5138 >> 0x20)
   t61 = (v5140 >> (zext<64>(extract<7:0>(v5131)) & 0x3f))
   t62 = (v5147 ^ v5125)
   t63 = (v5163 ^ v5161)
   t64 = (v5165 * v5161)
   t65 = (v5176 >> 0x3c)
   t66 = (v5185 >> 0x20)
   t67 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
   t68 = (v5154 * v5112)
   t69 = (v5194 ^ v5172)
   t70 = (v5205 * v5161)
   t71 = (v5201 ^ v5212)
   t72 = (v5225 ^ v5223)
   t73 = (v5227 * v5223)
   t74 = (v5238 >> 0x3c)
   t75 = (v5247 >> 0x20)
   t76 = (v5249 >> (zext<64>(extract<7:0>(v5240)) & 0x3f))
   t77 = (v5263 ^ v5216)
   t78 = (v5256 ^ v5234)
   t79 = (v5272 * v5223)
   t80 = (v5279 ^ v5212)
   t81 = (v5290 ^ v5283)
   t82 = (v5292 | v5265)
   t83 = (v5308 ^ v5306)
   t84 = (v5310 * v5306)
   t85 = (v5321 >> 0x3c)
   t86 = (v5330 >> 0x20)
   t87 = (v5332 >> (zext<64>(extract<7:0>(v5323)) & 0x3f))
   t88 = (v5339 ^ v5317)
   t89 = (v5346 * v5306)
   t90 = (v5353 ^ v5212)
   t91 = (v5364 ^ v5357)
   t92 = (v5366 | v5299)
   t93 = concat(0x0, ((v5402 == 1) ? 0x1 : 0x0))
   t94 = (v5408 ^ v5406)
   t95 = (v5410 * v5406)
   t96 = (v5421 >> 0x3c)
   t97 = (v5430 >> 0x20)
   t98 = (v5432 >> (zext<64>(extract<7:0>(v5423)) & 0x3f))
   t99 = (v5439 ^ v5417)
  t100 = (v5453 * v5406)
  t101 = (v5460 ^ v5212)
  t102 = (v5464 - v4835)
  t103 = (v5471 - v4850)
  t104 = (v5503 + v5495)
  t105 = (v5513 + v4765)
  t106 = (v5521 + v5081)
  t107 = (v5545 + v5537)
  t108 = (v5582 & v5578)
  t109 = (v5584 + v5584)
  t110 = (v5578 + v5580)
  t111 = (v5599 - v5591)
  t112 = (v5619 & v5617)
  t113 = (v5607 & v5617)
  t114 = (v5609 & v5617)
  t115 = (v5642 >> 0x25)
  t116 = (v5580 >> 0x24)
  t117 = zext<?>(v5658)
  t118 = concat(0x0, (((~(v5675) & ~(v5679)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v5683)
  t120 = zext<?>(v5699)
  t121 = zext<?>(v5708)
  t122 = zext<?>(v5717)
  t123 = (v5718 << 0x25)
  t124 = (v5726 | v5635)
  t125 = concat(extract<63:8>(v5628), 0x0)
  t126 = concat(extract<63:8>(v5628), 0xb4)
  t127 = (v5785 - v5733)
  t128 = (v5795 * v5787)
  t129 = (v5801 - v5733)
  t130 = (v5733 + v5797)
  t131 = (v5803 - v5797)
  t132 = (v5787 - v5797)
  t133 = (v5811 + v5855)
  t134 = (v5827 - v5855)
  t135 = zext<?>(v5891)
  t136 = zext<?>(v5894)
  t137 = zext<?>(v5904)
  t138 = zext<?>(v5907)
  t139 = zext<?>(v5915)
  t140 = zext<?>(v5924)
  t141 = zext<?>(v5933)
  t142 = zext<?>(v5941)
  t143 = zext<?>(v5950)
  t144 = zext<?>(v5953)
  t145 = zext<?>(v5962)
  t146 = (v5970 >> 0x1c)
  t147 = zext<?>(v5979)
  t148 = zext<?>(v5982)
  t149 = (v5990 >> 0x1b)
  t150 = zext<?>(v6001)
  t151 = concat(0x0, (((~(v6018) & ~(v6022)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6051)
  t153 = zext<?>(v6062)
  t154 = zext<?>(v6071)
  t155 = (v6072 << 0x1c)
  t156 = (v5963 | v6082)
  t157 = zext<?>(v6096)
  t158 = zext<?>(v6104)
  t159 = (v6112 >> 0x38)
  t160 = (v6121 >> 0x37)
  t161 = concat(extract<63:8>(v6123), (extract<7:0>(v6123) & 0xfe))
  t162 = zext<?>(v6137)
  t163 = concat(extract<63:8>(v6138), ((v6143 == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, ((((~(v6018) & ~(v6022)) == 1) ? 0x1 : 0x0) & ((v6143 == 1) ? 0x1 : 0x0)))
  t165 = concat(extract<63:8>(v6097), (((~(v6156) & ~(v6160)) == 1) ? 0x1 : 0x0))
  t166 = concat(extract<63:8>(v6097), ((((~(v6156) & ~(v6160)) == 1) ? 0x1 : 0x0) | ((((~(v6018) & ~(v6022)) == 1) ? 0x1 : 0x0) & ((v6143 == 1) ? 0x1 : 0x0))))
  t167 = concat(extract<63:8>(v6097), (((((~(v6156) & ~(v6160)) == 1) ? 0x1 : 0x0) | ((((~(v6018) & ~(v6022)) == 1) ? 0x1 : 0x0) & ((v6143 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6123) & 0xfe)))
  t168 = concat(extract<63:8>(v6114), (extract<7:0>(v6114) + zext<?>(v6180)))
  t169 = (v6211 & v6089)
  t170 = concat(extract<63:8>(v6114), ((extract<7:0>(v6114) + zext<?>(v6180)) - (((((~(v6156) & ~(v6160)) == 1) ? 0x1 : 0x0) | ((((~(v6018) & ~(v6022)) == 1) ? 0x1 : 0x0) & ((v6143 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6123) & 0xfe))))
  t171 = concat(extract<63:8>(v6114), (((extract<7:0>(v6114) + zext<?>(v6180)) - (((((~(v6156) & ~(v6160)) == 1) ? 0x1 : 0x0) | ((((~(v6018) & ~(v6022)) == 1) ? 0x1 : 0x0) & ((v6143 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6123) & 0xfe))) + 0x7f))
  t172 = zext<?>(v6237)
  t173 = (v6238 << 0x38)
  t174 = (v6213 | v6240)
  t175 = concat(extract<63:8>(v6114), 0xb4)
  t176 = (v6334 | v6336)
  t177 = (v5992 - v6345)
  t178 = (v6347 * v6368)
  t179 = (v6375 + v6345)
  t180 = (v6387 - v6247)
  t181 = (v6422 - v6420)
  t182 = (v6432 * v6424)
  t183 = (v6443 - v6420)
  t184 = (v6420 + v6439)
  t185 = (v6445 - v6439)
  t186 = (v6513 * v6368)
  t187 = (v6521 + v3734)
  t188 = (v6546 - v6544)
  t189 = (v6548 * v6368)
  t190 = (v6556 + v6544)
  t191 = (v6544 - v6581)
  t192 = (v6588 + v6596)
  t193 = (v5778 * v6598)
  t194 = (v6610 - v6606)
  t195 = (v6612 - v6581)
  t196 = (v6620 + v6596)
  t197 = (v6598 - v6606)
  t198 = (v6606 + v6581)
  t199 = (v6640 - v6636)
  t200 = (v6648 + v6636)
  t201 = (v6672 + v6664)
  t202 = (v6750 * v4450)
  t203 = (v6744 - v6752)
  t204 = (v6764 + v6756)
  t205 = (v6756 - v6774)
  t206 = (v6748 + v6778)
  t207 = (v6808 + v6806)
  t208 = (v6822 + v6752)
  t209 = (v6830 + v6774)
  t210 = (v6862 + v6854)
  t211 = (v6864 + v6283)
  t212 = (v7103 * v7101)
  t213 = (v7109 >> 0x20)
  t214 = (v7118 >> 0x3c)
  t215 = (v7111 >> (zext<64>(extract<7:0>(v7120)) & 0x3f))
  t216 = (v7127 ^ v7105)
  t217 = (v7134 * v7101)
  t218 = (v7141 ^ v6912)
  t219 = (v7152 * v7145)
  t220 = (v7158 ^ v7154)
  t221 = zext<?>(v7167)
  t222 = zext<?>(v7172)
  t223 = zext<?>(v7180)
  t224 = zext<?>(v7185)
  t225 = (v7200 * v7145)
  t226 = (v7206 ^ v6912)
  t227 = (v7208 ^ v7202)
  t228 = (v7233 * v7145)
  t229 = (v7239 ^ v7235)
  t230 = (v7259 * v7145)
  t231 = zext<?>(v7265)
  t232 = zext<?>(v7270)
  t233 = (v7278 * v7145)
  t234 = (v7284 ^ v7280)
  t235 = (v7304 ^ v7261)
  t236 = (v7324 * v7145)
  t237 = (v7330 - v7326)
  t238 = (v7340 * v7145)
  t239 = (v7346 - v7342)
  t240 = (v7356 * v7145)
  t241 = (v7362 - v7358)
  t242 = (v7372 * v7145)
  t243 = zext<?>(v7400)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2403)
  t308 = extract<55:48>(v2403)
  t309 = extract<47:40>(v2403)
  t310 = extract<39:32>(v2403)
  t311 = extract<31:24>(v2403)
  t312 = extract<23:16>(v2403)
  t313 = extract<15:8>(v2403)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v3348)
  t329 = extract<55:48>(v3348)
  t330 = extract<47:40>(v3348)
  t331 = extract<39:32>(v3348)
  t332 = extract<31:24>(v3348)
  t333 = extract<23:16>(v3348)
  t334 = extract<15:8>(v3348)
  t335 = extract<63:56>(v3361)
  t336 = extract<55:48>(v3361)
  t337 = extract<47:40>(v3361)
  t338 = extract<39:32>(v3361)
  t339 = extract<31:24>(v3361)
  t340 = extract<23:16>(v3361)
  t341 = extract<15:8>(v3361)
  t342 = extract<63:56>(v3374)
  t343 = extract<55:48>(v3374)
  t344 = extract<47:40>(v3374)
  t345 = extract<39:32>(v3374)
  t346 = extract<31:24>(v3374)
  t347 = extract<23:16>(v3374)
  t348 = extract<15:8>(v3374)
  t349 = extract<63:56>(v3387)
  t350 = extract<55:48>(v3387)
  t351 = extract<47:40>(v3387)
  t352 = extract<39:32>(v3387)
  t353 = extract<31:24>(v3387)
  t354 = extract<23:16>(v3387)
  t355 = extract<15:8>(v3387)
  t356 = extract<63:56>(v3402)
  t357 = extract<55:48>(v3402)
  t358 = extract<47:40>(v3402)
  t359 = extract<39:32>(v3402)
  t360 = extract<31:24>(v3402)
  t361 = extract<23:16>(v3402)
  t362 = extract<15:8>(v3402)
  t363 = extract<63:56>(v3415)
  t364 = extract<55:48>(v3415)
  t365 = extract<47:40>(v3415)
  t366 = extract<39:32>(v3415)
  t367 = extract<31:24>(v3415)
  t368 = extract<23:16>(v3415)
  t369 = extract<15:8>(v3415)
  t370 = extract<63:56>(v3428)
  t371 = extract<55:48>(v3428)
  t372 = extract<47:40>(v3428)
  t373 = extract<39:32>(v3428)
  t374 = extract<31:24>(v3428)
  t375 = extract<23:16>(v3428)
  t376 = extract<15:8>(v3428)
  t377 = (extract<31:0>(v4447) & 0x1)
  t378 = extract<63:56>(v4450)
  t379 = extract<55:48>(v4450)
  t380 = extract<47:40>(v4450)
  t381 = extract<39:32>(v4450)
  t382 = extract<31:24>(v4449)
  t383 = extract<23:16>(v4449)
  t384 = extract<15:8>(v4449)
  t385 = extract<63:56>(v4765)
  t386 = extract<55:48>(v4765)
  t387 = extract<47:40>(v4765)
  t388 = extract<39:32>(v4765)
  t389 = extract<31:24>(v4765)
  t390 = extract<23:16>(v4765)
  t391 = extract<15:8>(v4765)
  t392 = extract<63:56>(v5081)
  t393 = extract<55:48>(v5081)
  t394 = extract<47:40>(v5081)
  t395 = extract<39:32>(v5081)
  t396 = extract<31:24>(v5081)
  t397 = extract<23:16>(v5081)
  t398 = extract<15:8>(v5081)
  t399 = extract<63:56>(v5559)
  t400 = extract<55:48>(v5559)
  t401 = extract<47:40>(v5559)
  t402 = extract<39:32>(v5559)
  t403 = extract<31:24>(v5559)
  t404 = extract<23:16>(v5559)
  t405 = extract<15:8>(v5559)
  t406 = (extract<31:0>(v5651) & 0x57e936c)
  t407 = (v5635 - v5628)
  t408 = (extract<31:0>(v5681) | v5658)
  t409 = (v5628 - v5621)
  t410 = (extract<31:0>(v5644) + zext<?>(v5693))
  t411 = (v5699 - v5683)
  t412 = (v5708 + 0x2bf49b6)
  t413 = extract<31:0>(v5889)
  t414 = (v5891 & 0xfffffff)
  t415 = (v5904 & 0x6dabc65)
  t416 = (v5907 + v5907)
  t417 = (0x6dabc65 + extract<31:0>(v5889))
  t418 = (v5924 & 0xfffffff)
  t419 = -(v5915)
  t420 = extract<31:0>((v5114 + v5942))
  t421 = (v5950 + 0x6dabc65)
  t422 = (v5953 & 0xfffffff)
  t423 = extract<31:0>(v5972)
  t424 = (v5979 & 0xfffffff)
  t425 = (extract<31:0>(v5994) & 0x70412e)
  t426 = (v5962 - v5933)
  t427 = (v5933 - v5894)
  t428 = ((extract<31:0>(v5972) + 0x382097) + zext<?>(v6045))
  t429 = (v6051 - v6001)
  t430 = (v6062 - extract<31:0>(v6024))
  t431 = (v6071 & 0xfffffff)
  t432 = (v6051 & 0xfffffff)
  t433 = (v6001 | extract<31:0>(v6024))
  t434 = (v6096 - v6104)
  t435 = (v6104 - v5982)
  t436 = (((extract<7:0>(v6114) + zext<?>(v6180)) - (((((~(v6156) & ~(v6160)) == 1) ? 0x1 : 0x0) | ((((~(v6018) & ~(v6022)) == 1) ? 0x1 : 0x0) & ((v6143 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6123) & 0xfe))) + 0x7f)
  t437 = zext<?>(v6236)
  t438 = extract<63:56>(v6283)
  t439 = extract<55:48>(v6283)
  t440 = extract<47:40>(v6283)
  t441 = extract<39:32>(v6283)
  t442 = extract<31:24>(v6283)
  t443 = extract<23:16>(v6283)
  t444 = extract<15:8>(v6283)
  t445 = extract<63:56>(v5879)
  t446 = extract<55:48>(v5879)
  t447 = extract<47:40>(v5879)
  t448 = extract<39:32>(v5879)
  t449 = extract<31:24>(v5879)
  t450 = extract<23:16>(v5879)
  t451 = extract<15:8>(v5879)
  t452 = extract<63:56>(v6401)
  t453 = extract<55:48>(v6401)
  t454 = extract<47:40>(v6401)
  t455 = extract<39:32>(v6401)
  t456 = extract<31:24>(v6401)
  t457 = extract<23:16>(v6401)
  t458 = extract<15:8>(v6401)
  t459 = extract<63:56>(v6473)
  t460 = extract<55:48>(v6473)
  t461 = extract<47:40>(v6473)
  t462 = extract<39:32>(v6473)
  t463 = extract<31:24>(v6473)
  t464 = extract<23:16>(v6473)
  t465 = extract<15:8>(v6473)
  t466 = extract<63:56>(v6379)
  t467 = extract<55:48>(v6379)
  t468 = extract<47:40>(v6379)
  t469 = extract<39:32>(v6379)
  t470 = extract<31:24>(v6379)
  t471 = extract<23:16>(v6379)
  t472 = extract<15:8>(v6379)
  t473 = extract<63:56>(v6525)
  t474 = extract<55:48>(v6525)
  t475 = extract<47:40>(v6525)
  t476 = extract<39:32>(v6525)
  t477 = extract<31:24>(v6525)
  t478 = extract<23:16>(v6525)
  t479 = extract<15:8>(v6525)
  t480 = extract<63:56>(v6560)
  t481 = extract<55:48>(v6560)
  t482 = extract<47:40>(v6560)
  t483 = extract<39:32>(v6560)
  t484 = extract<31:24>(v6560)
  t485 = extract<23:16>(v6560)
  t486 = extract<15:8>(v6560)
  t487 = extract<63:56>(v6686)
  t488 = extract<55:48>(v6686)
  t489 = extract<47:40>(v6686)
  t490 = extract<39:32>(v6686)
  t491 = extract<31:24>(v6686)
  t492 = extract<23:16>(v6686)
  t493 = extract<15:8>(v6686)
  t494 = extract<63:56>(v6942)
  t495 = extract<55:48>(v6942)
  t496 = extract<47:40>(v6942)
  t497 = extract<39:32>(v6942)
  t498 = extract<31:24>(v6942)
  t499 = extract<23:16>(v6942)
  t500 = extract<15:8>(v6942)
  t501 = extract<63:56>(v6918)
  t502 = extract<55:48>(v6918)
  t503 = extract<47:40>(v6918)
  t504 = extract<39:32>(v6918)
  t505 = extract<31:24>(v6918)
  t506 = extract<23:16>(v6918)
  t507 = extract<15:8>(v6918)
  t508 = extract<63:56>(v6940)
  t509 = extract<55:48>(v6940)
  t510 = extract<47:40>(v6940)
  t511 = extract<39:32>(v6940)
  t512 = extract<31:24>(v6940)
  t513 = extract<23:16>(v6940)
  t514 = extract<15:8>(v6940)
  t515 = extract<63:56>(v6926)
  t516 = extract<55:48>(v6926)
  t517 = extract<47:40>(v6926)
  t518 = extract<39:32>(v6926)
  t519 = extract<31:24>(v6926)
  t520 = extract<23:16>(v6926)
  t521 = extract<15:8>(v6926)
  t522 = extract<63:56>(v6958)
  t523 = extract<55:48>(v6958)
  t524 = extract<47:40>(v6958)
  t525 = extract<39:32>(v6958)
  t526 = extract<31:24>(v6958)
  t527 = extract<23:16>(v6958)
  t528 = extract<15:8>(v6958)
  t529 = extract<63:56>(v6948)
  t530 = extract<55:48>(v6948)
  t531 = extract<47:40>(v6948)
  t532 = extract<39:32>(v6948)
  t533 = extract<31:24>(v6948)
  t534 = extract<23:16>(v6948)
  t535 = extract<15:8>(v6948)
  t536 = extract<63:56>(v6956)
  t537 = extract<55:48>(v6956)
  t538 = extract<47:40>(v6956)
  t539 = extract<39:32>(v6956)
  t540 = extract<31:24>(v6956)
  t541 = extract<23:16>(v6956)
  t542 = extract<15:8>(v6956)
  t543 = extract<63:56>(v6962)
  t544 = extract<55:48>(v6962)
  t545 = extract<47:40>(v6962)
  t546 = extract<39:32>(v6962)
  t547 = extract<31:24>(v6962)
  t548 = extract<23:16>(v6962)
  t549 = extract<15:8>(v6962)
  t550 = (extract<31:0>(v7145) * 0x6a144fbe)
  t551 = (v7167 ^ 0x99d8f7b8)
  t552 = (extract<31:0>(v7145) * 0x7ad77131)
  t553 = (v7180 ^ 0xfdcd3aec)
  t554 = extract<31:24>(v7185)
  t555 = extract<23:16>(v7185)
  t556 = extract<15:8>(v7185)
  t557 = extract<7:0>(v7185)
  t558 = extract<63:56>(v7215)
  t559 = extract<55:48>(v7215)
  t560 = extract<47:40>(v7215)
  t561 = extract<39:32>(v7215)
  t562 = extract<31:24>(v7215)
  t563 = extract<23:16>(v7215)
  t564 = extract<15:8>(v7215)
  t565 = extract<63:56>(v7241)
  t566 = extract<55:48>(v7241)
  t567 = extract<47:40>(v7241)
  t568 = extract<39:32>(v7241)
  t569 = extract<31:24>(v7241)
  t570 = extract<23:16>(v7241)
  t571 = extract<15:8>(v7241)
  t572 = (extract<31:0>(v7145) * 0x2332a7f2)
  t573 = (v7265 ^ 0x35f91299)
  t574 = extract<63:56>(v7286)
  t575 = extract<55:48>(v7286)
  t576 = extract<47:40>(v7286)
  t577 = extract<39:32>(v7286)
  t578 = extract<31:24>(v7286)
  t579 = extract<23:16>(v7286)
  t580 = extract<15:8>(v7286)
  t581 = extract<63:56>(v7306)
  t582 = extract<55:48>(v7306)
  t583 = extract<47:40>(v7306)
  t584 = extract<39:32>(v7306)
  t585 = extract<31:24>(v7306)
  t586 = extract<23:16>(v7306)
  t587 = extract<15:8>(v7306)
  t588 = extract<63:56>(v7374)
  t589 = extract<55:48>(v7374)
  t590 = extract<47:40>(v7374)
  t591 = extract<39:32>(v7374)
  t592 = extract<31:24>(v7374)
  t593 = extract<23:16>(v7374)
  t594 = extract<15:8>(v7374)
  t595 = extract<63:56>(v7145)
  t596 = extract<55:48>(v7145)
  t597 = extract<47:40>(v7145)
  t598 = extract<39:32>(v7145)
  t599 = extract<31:24>(v7145)
  t600 = extract<23:16>(v7145)
  t601 = extract<15:8>(v7145)
  t602 = (extract<31:0>(v7145) * 0xa4151c4e)
  t603 = extract<31:24>(v7172)
  t604 = extract<23:16>(v7172)
  t605 = extract<15:8>(v7172)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400aeba6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e157e7: mov rbp, rsp
    rbp = v2783;

    // 0x140e157f1: mov r13, r12
    r13 = v2673;

    // 0x140e157f4: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140e157fc: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140e15804: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x140e1588c: imul r8, r11
    r8 = v2952;

    // 0x140e158a0: mov rax, r9
    rax = v2809;

    // 0x140e158a3: xor r9, r8
    r9 = v2980;

    // 0x140e158aa: mov rcx, r9
    rcx = v2991;

    // 0x140e158b1: mov r10, r9
    r10 = v2991;

    // 0x140e158c8: mov r14, rax
    r14 = v2982;

    // 0x140e158cb: xor r14, rbx
    r14 = v3027;

    // 0x140e158d2: mov rcx, r14
    rcx = v3038;

    // 0x140e158d9: mov r9, r14
    r9 = v3038;

    // 0x140e158fb: mov r14, rax
    r14 = v2982;

    // 0x140e158fe: xor r14, rbx
    r14 = v3089;

    // 0x140e15905: mov rcx, r14
    rcx = v3100;

    // 0x140e1590c: mov r15, r14
    r15 = v3100;

    // 0x140e15948: mov r14, rax
    r14 = v2982;

    // 0x140e1594f: xor r14, r10
    r14 = v3177;

    // 0x140e15956: mov rcx, r14
    rcx = v3199;

    // 0x140e1595d: mov r15, r14
    r15 = v3199;

    // 0x140e15992: mov r14, rax
    r14 = v2982;

    // 0x140e15995: xor r14, rbx
    r14 = v3271;

    // 0x140e1599c: mov rcx, r14
    rcx = v3282;

    // 0x140e159a3: mov r15, r14
    r15 = v3282;

    // 0x140e159c7: mov r15, r13
    r15 = v2805;

    // 0x140e159ca: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x140e159d2: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x140e159da: mov rbx, qword ptr [r13 + 0x50]
    rbx = v2054;

    // 0x140e159e2: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x140e159f0: mov r14, qword ptr [r13 + 0xc0]
    r14 = v2390;

    // 0x140e159f7: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x140e15a05: mov r13, qword ptr [r13 + 0x158]
    r13 = v2059;

    // 0x140e15a13: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x140e15a21: mov rcx, qword ptr [r15 + 0x198]
    rcx = v2729;

    // 0x140e15a36: mov r15, qword ptr [r15]
    r15 = v2710;

    // 0x140e15a58: mov r10, qword ptr [rbp - 0x10]
    r10 = v2923;

    // 0x140e15a5c: mov rdi, r10
    rdi = v3491;

    // 0x140e15a6f: imul rbx, r11
    rbx = v3505;

    // 0x140e15a94: mov rdi, r10
    rdi = v3491;

    // 0x140e15aa7: imul rbx, r11
    rbx = v3567;

    // 0x140e15acc: mov rdi, r10
    rdi = v3491;

    // 0x140e15adf: imul rbx, r11
    rbx = v3629;

    // 0x140e15b19: mov r8, rax
    r8 = v3692;

    // 0x140e15b7d: mov rdx, rax
    rdx = v3821;

    // 0x140e15b90: imul r10, r11
    r10 = v3841;

    // 0x140e15b98: imul rax, r11
    rax = v3833;

    // 0x140e15bd3: mov r13, qword ptr [rbp - 0x30]
    r13 = v2883;

    // 0x140e15bd7: imul rdx, r13
    rdx = v3906;

    // 0x140e15beb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2853;

    // 0x140e15bef: imul r11, rsi
    r11 = v3947;

    // 0x140e15bf6: add r15, r9
    r15 = v3465;

    // 0x140e15c0f: mov r15, rcx
    r15 = v4005;

    // 0x140e15c50: imul rdx, rsi
    rdx = v4048;

    // 0x140e15c68: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3348;

    // 0x140e15c6c: mov rdi, rsi
    rdi = v4099;

    // 0x140e15c6f: xor rdi, rdx
    rdi = t1;

    // 0x140e15c72: imul rdi, rdx
    rdi = t2;

    // 0x140e15c76: mov rcx, rdi
    rcx = v4110;

    // 0x140e15c79: shr rcx, 0x3c
    rcx = t3;

    // 0x140e15c7d: mov rax, rdi
    rax = v4110;

    // 0x140e15c80: shr rax, 0x20
    rax = t4;

    // 0x140e15c84: shr rax, cl
    rax = t5;

    // 0x140e15c91: mov r10, rsi
    r10 = v4099;

    // 0x140e15c94: xor r10, r8
    r10 = t6;

    // 0x140e15c97: imul r10, r8
    r10 = t7;

    // 0x140e15c9b: mov rcx, r10
    rcx = v4150;

    // 0x140e15c9e: shr rcx, 0x3c
    rcx = t8;

    // 0x140e15ca2: mov rbx, r10
    rbx = v4150;

    // 0x140e15ca5: shr rbx, 0x20
    rbx = t9;

    // 0x140e15ca9: shr rbx, cl
    rbx = t10;

    // 0x140e15cac: xor rax, rdi
    rax = t11;

    // 0x140e15caf: imul rax, rdx
    rax = t12;

    // 0x140e15cb3: xor rbx, r10
    rbx = t13;

    // 0x140e15cb6: imul rbx, r8
    rbx = t14;

    // 0x140e15cba: xor rbx, rax
    rbx = t15;

    // 0x140e15cc7: xor rdx, rbx
    rdx = t16;

    // 0x140e15cd4: mov r8, rsi
    r8 = v4099;

    // 0x140e15cd7: xor r8, rdi
    r8 = t17;

    // 0x140e15cda: imul r8, rdi
    r8 = t18;

    // 0x140e15cde: mov rcx, r8
    rcx = v4228;

    // 0x140e15ce1: shr rcx, 0x3c
    rcx = t19;

    // 0x140e15ce5: mov r10, r8
    r10 = v4228;

    // 0x140e15ce8: shr r10, 0x20
    r10 = t20;

    // 0x140e15cec: shr r10, cl
    r10 = t21;

    // 0x140e15cef: xor r10, r8
    r10 = t22;

    // 0x140e15cf2: imul r10, rdi
    r10 = t23;

    // 0x140e15cf6: xor r10, rax
    r10 = t24;

    // 0x140e15d03: xor r8, r10
    r8 = t25;

    // 0x140e15d10: mov r10, rsi
    r10 = v4099;

    // 0x140e15d13: xor r10, rdi
    r10 = t26;

    // 0x140e15d16: imul r10, rdi
    r10 = t27;

    // 0x140e15d1a: mov rcx, r10
    rcx = v4295;

    // 0x140e15d1d: shr rcx, 0x3c
    rcx = t28;

    // 0x140e15d21: mov rbx, r10
    rbx = v4295;

    // 0x140e15d24: shr rbx, 0x20
    rbx = t29;

    // 0x140e15d28: shr rbx, cl
    rbx = t30;

    // 0x140e15d2b: or r8, rdx
    r8 = t31;

    // 0x140e15d2e: xor rbx, r10
    rbx = t32;

    // 0x140e15d31: imul rbx, rdi
    rbx = t33;

    // 0x140e15d35: xor rbx, rax
    rbx = t34;

    // 0x140e15d42: xor rcx, rbx
    rcx = t35;

    // 0x140e15d72: sub rdi, r9
    rdi = v4411;

    // 0x140e15d7f: imul rdi, rdx
    rdi = v4413;

    // 0x140e15d83: or rcx, r8
    rcx = t36;

    // 0x140e15d8b: sete cl
    rcx = t37;

    // 0x140e15d8e: and ecx, r13d
    rcx = t38;

    // 0x140e15d91: mov r10, rcx
    r10 = v4450;

    // 0x140e15da2: xor rsi, rdx
    rsi = t39;

    // 0x140e15da5: imul rsi, rdx
    rsi = t40;

    // 0x140e15da9: mov rcx, rsi
    rcx = v4479;

    // 0x140e15dac: shr rcx, 0x3c
    rcx = t41;

    // 0x140e15db0: mov r8, rsi
    r8 = v4479;

    // 0x140e15db3: shr r8, 0x20
    r8 = t42;

    // 0x140e15db7: shr r8, cl
    r8 = t43;

    // 0x140e15dba: xor r8, rsi
    r8 = t44;

    // 0x140e15dbd: imul r8, rdx
    r8 = t45;

    // 0x140e15dc1: xor r8, rax
    r8 = t46;

    // 0x140e15dc4: add r9, rdi
    r9 = v4434;

    // 0x140e15dc7: sub r8, r9
    r8 = t47;

    // 0x140e15dd4: add rbx, r8
    rbx = t48;

    // 0x140e15de1: mov r11, qword ptr [rbp - 0x58]
    r11 = v2982;

    // 0x140e15de5: mov rax, r11
    rax = v4554;

    // 0x140e15de8: xor rax, rsi
    rax = v4552;

    // 0x140e15def: mov rcx, rax
    rcx = v4565;

    // 0x140e15df6: mov rdx, rax
    rdx = v4565;

    // 0x140e15e0d: mov r14, r11
    r14 = v4554;

    // 0x140e15e10: xor r14, r8
    r14 = v4601;

    // 0x140e15e17: mov rcx, r14
    rcx = v4612;

    // 0x140e15e1e: mov rax, r14
    rax = v4612;

    // 0x140e15e40: mov r8, r11
    r8 = v4554;

    // 0x140e15e43: xor r8, rsi
    r8 = v4663;

    // 0x140e15e4a: mov rcx, r8
    rcx = v4674;

    // 0x140e15e51: mov r14, r8
    r14 = v4674;

    // 0x140e15e68: mov rdx, rcx
    rdx = v4705;

    // 0x140e15e89: mov rsi, rcx
    rsi = v4745;

    // 0x140e15e93: imul rbx, r10
    rbx = t49;

    // 0x140e15ea7: mov r15, r12
    r15 = v2811;

    // 0x140e15eb1: mov r13, qword ptr [rbp - 0x28]
    r13 = v2853;

    // 0x140e15eb8: add r9, rbx
    r9 = t50;

    // 0x140e15ec5: sub r8, r9
    r8 = t51;

    // 0x140e15ec8: mov rbx, r9
    rbx = v4817;

    // 0x140e15ed2: imul r8, rcx
    r8 = v4827;

    // 0x140e15ed6: mov rcx, rdx
    rcx = v4712;

    // 0x140e15ee9: mov r14, r11
    r14 = v4554;

    // 0x140e15eec: xor r14, rsi
    r14 = v4865;

    // 0x140e15ef3: mov rcx, r14
    rcx = v4876;

    // 0x140e15efa: mov r12, r14
    r12 = v4876;

    // 0x140e15f04: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3734;

    // 0x140e15f08: mov r9, qword ptr [rbp - 0x18]
    r9 = v3764;

    // 0x140e15f0c: mov r10, qword ptr [rbp - 0x10]
    r10 = v3849;

    // 0x140e15f40: mov r9, rsi
    r9 = v4973;

    // 0x140e15f51: mov rsi, r11
    rsi = v4554;

    // 0x140e15f54: xor rsi, rdx
    rsi = v4993;

    // 0x140e15f5b: mov rcx, rsi
    rcx = v5004;

    // 0x140e15f62: mov r11, rsi
    r11 = v5004;

    // 0x140e15f76: sub r11, rbx
    r11 = t52;

    // 0x140e15f79: sub r11, r8
    r11 = t53;

    // 0x140e15f86: add rdx, r11
    rdx = t54;

    // 0x140e15f8d: lea rax, [r8 + rdx]
    rax = v4850;

    // 0x140e15f95: add rax, rbx
    rax = t55;

    // 0x140e15fa2: sub rsi, rax
    rsi = t56;

    // 0x140e15faf: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3387;

    // 0x140e15fb6: mov rax, r10
    rax = v5114;

    // 0x140e15fb9: xor rax, r14
    rax = t57;

    // 0x140e15fbc: imul rax, r14
    rax = t58;

    // 0x140e15fc0: mov rcx, rax
    rcx = v5125;

    // 0x140e15fc3: shr rcx, 0x3c
    rcx = t59;

    // 0x140e15fc7: mov r11, rax
    r11 = v5125;

    // 0x140e15fca: shr r11, 0x20
    r11 = t60;

    // 0x140e15fce: shr r11, cl
    r11 = t61;

    // 0x140e15fd1: xor r11, rax
    r11 = t62;

    // 0x140e15fde: mov r13, r10
    r13 = v5114;

    // 0x140e15fe1: xor r13, r12
    r13 = t63;

    // 0x140e15fe4: imul r13, r12
    r13 = t64;

    // 0x140e15fe8: mov rcx, r13
    rcx = v5172;

    // 0x140e15feb: shr rcx, 0x3c
    rcx = t65;

    // 0x140e15fef: mov rax, r13
    rax = v5172;

    // 0x140e15ff2: shr rax, 0x20
    rax = t66;

    // 0x140e15ff6: shr rax, cl
    rax = t67;

    // 0x140e15ff9: imul r11, r14
    r11 = t68;

    // 0x140e15ffd: xor rax, r13
    rax = t69;

    // 0x140e16000: imul rax, r12
    rax = t70;

    // 0x140e16004: xor r11, rax
    r11 = t71;

    // 0x140e16011: mov r12, r10
    r12 = v5114;

    // 0x140e16014: xor r12, r14
    r12 = t72;

    // 0x140e16017: imul r12, r14
    r12 = t73;

    // 0x140e1601b: mov rcx, r12
    rcx = v5234;

    // 0x140e1601e: shr rcx, 0x3c
    rcx = t74;

    // 0x140e16022: mov r13, r12
    r13 = v5234;

    // 0x140e16025: shr r13, 0x20
    r13 = t75;

    // 0x140e16029: shr r13, cl
    r13 = t76;

    // 0x140e16036: xor rcx, r11
    rcx = t77;

    // 0x140e16039: xor r13, r12
    r13 = t78;

    // 0x140e1603c: imul r13, r14
    r13 = t79;

    // 0x140e16040: xor r13, rax
    r13 = t80;

    // 0x140e1604d: xor r14, r13
    r14 = t81;

    // 0x140e16050: or r14, rcx
    r14 = t82;

    // 0x140e1605d: mov r12, r10
    r12 = v5114;

    // 0x140e16060: xor r12, r11
    r12 = t83;

    // 0x140e16063: imul r12, r11
    r12 = t84;

    // 0x140e16067: mov rcx, r12
    rcx = v5317;

    // 0x140e1606a: shr rcx, 0x3c
    rcx = t85;

    // 0x140e1606e: mov r13, r12
    r13 = v5317;

    // 0x140e16071: shr r13, 0x20
    r13 = t86;

    // 0x140e16075: shr r13, cl
    r13 = t87;

    // 0x140e16078: xor r13, r12
    r13 = t88;

    // 0x140e1607b: imul r13, r11
    r13 = t89;

    // 0x140e1607f: xor r13, rax
    r13 = t90;

    // 0x140e1608c: xor rcx, r13
    rcx = t91;

    // 0x140e1608f: mov r13, qword ptr [rbp - 0x38]
    r13 = v4005;

    // 0x140e160a4: or rcx, r14
    rcx = t92;

    // 0x140e160a7: sete r9b
    r9 = t93;

    // 0x140e160b5: mov r15, r10
    r15 = v5114;

    // 0x140e160b8: xor r15, r14
    r15 = t94;

    // 0x140e160bb: imul r15, r14
    r15 = t95;

    // 0x140e160bf: mov rcx, r15
    rcx = v5417;

    // 0x140e160c2: shr rcx, 0x3c
    rcx = t96;

    // 0x140e160c6: mov r12, r15
    r12 = v5417;

    // 0x140e160c9: shr r12, 0x20
    r12 = t97;

    // 0x140e160cd: shr r12, cl
    r12 = t98;

    // 0x140e160d3: xor r12, r15
    r12 = t99;

    // 0x140e160d6: imul r12, r14
    r12 = t100;

    // 0x140e160da: xor r12, rax
    r12 = t101;

    // 0x140e160dd: sub r12, rbx
    r12 = t102;

    // 0x140e160e0: sub r12, r8
    r12 = t103;

    // 0x140e160e3: sub r12, rdx
    r12 = v5479;

    // 0x140e160e6: sub r12, rsi
    r12 = v5487;

    // 0x140e160f3: add rax, r12
    rax = t104;

    // 0x140e160fa: add rdi, qword ptr [rbp - 0x80]
    rdi = t105;

    // 0x140e160fe: add rdi, qword ptr [rbp - 0x18]
    rdi = t106;

    // 0x140e16102: add rdi, rsi
    rdi = v5529;

    // 0x140e1610f: add rcx, rdi
    rcx = t107;

    // 0x140e16116: add rcx, rax
    rcx = v5547;

    // 0x140e16127: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3361;

    // 0x140e1612b: mov rdx, rdi
    rdx = v5580;

    // 0x140e1612e: and rdx, rcx
    rdx = t108;

    // 0x140e16131: add rdx, rdx
    rdx = t109;

    // 0x140e16134: add rcx, rdi
    rcx = t110;

    // 0x140e16137: mov rax, rcx
    rax = v5599;

    // 0x140e1613a: sub rcx, rdx
    rcx = t111;

    // 0x140e16147: mov rsi, rdi
    rsi = v5580;

    // 0x140e1614a: and rsi, rdx
    rsi = t112;

    // 0x140e1614d: and rax, rdx
    rax = t113;

    // 0x140e16150: and rcx, rdx
    rcx = t114;

    // 0x140e16153: mov rdx, rdi
    rdx = v5580;

    // 0x140e16156: shr rdx, 0x25
    rdx = t115;

    // 0x140e1615a: shr rdi, 0x24
    rdi = t116;

    // 0x140e1615e: and edi, 0x57e936c
    rdi = t117;

    // 0x140e16169: seta bl
    rbx = t118;

    // 0x140e1616c: or ebx, edi
    rbx = t119;

    // 0x140e16171: adc edx, 0
    rdx = t120;

    // 0x140e16174: sub edx, ebx
    rdx = t121;

    // 0x140e16176: add edx, 0x2bf49b6
    rdx = t122;

    // 0x140e1617c: shl rdx, 0x25
    rdx = t123;

    // 0x140e16180: or rdx, rcx
    rdx = t124;

    // 0x140e16183: mov rdi, r9
    rdi = v5446;

    // 0x140e16186: or rdi, r11
    rdi = v5384;

    // 0x140e1618d: mov al, byte ptr [rbp - 0x40]
    rax = t125;

    // 0x140e16190: or al, byte ptr [rbp - 1]
    rax = t126;

    // 0x140e1619b: or r9, qword ptr [rbp - 0x30]
    r9 = v4450;

    // 0x140e1619f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3348;

    // 0x140e161a3: sub rsi, rdx
    rsi = t127;

    // 0x140e161a6: mov rax, r9
    rax = v5778;

    // 0x140e161a9: imul rax, rsi
    rax = t128;

    // 0x140e161ad: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3374;

    // 0x140e161b1: sub rcx, rdx
    rcx = t129;

    // 0x140e161b4: add rdx, rax
    rdx = t130;

    // 0x140e161b7: sub rcx, rax
    rcx = t131;

    // 0x140e161ba: sub rsi, rax
    rsi = t132;

    // 0x140e161bd: mov rax, qword ptr [rbp - 0x10]
    rax = v4973;

    // 0x140e161c1: or rax, qword ptr [rbp - 0x50]
    rax = v4837;

    // 0x140e161c9: imul rcx, rax
    rcx = v5819;

    // 0x140e161cd: add rdx, rcx
    rdx = t133;

    // 0x140e161d0: sub rsi, rcx
    rsi = t134;

    // 0x140e161d7: add rsi, rdx
    rsi = v5859;

    // 0x140e161df: mov r15, r10
    r15 = v5114;

    // 0x140e161e2: mov ecx, r15d
    rcx = t135;

    // 0x140e161e5: and ecx, ebx
    rcx = t136;

    // 0x140e161ec: mov edx, r15d
    rdx = t137;

    // 0x140e161ef: and edx, eax
    rdx = t138;

    // 0x140e161f1: add edx, edx
    rdx = t139;

    // 0x140e161f3: add eax, r15d
    rax = t140;

    // 0x140e161f6: and eax, ebx
    rax = t141;

    // 0x140e161f8: neg edx
    rdx = t142;

    // 0x140e161fa: lea edi, [r10 + rdx]
    rdi = t143;

    // 0x140e161fe: add edi, 0x6dabc65
    rdi = t144;

    // 0x140e16204: and edi, ebx
    rdi = t145;

    // 0x140e16206: mov r8, r10
    r8 = v5114;

    // 0x140e16209: shr r8, 0x1c
    r8 = t146;

    // 0x140e1620d: mov r10d, r8d
    r10 = t147;

    // 0x140e16210: and r10d, ebx
    r10 = t148;

    // 0x140e16213: mov r14, r15
    r14 = v5889;

    // 0x140e16216: mov rdx, r15
    rdx = v5889;

    // 0x140e16219: shr r14, 0x1b
    r14 = t149;

    // 0x140e1621d: and r14d, 0x70412e
    r14 = t150;

    // 0x140e16229: seta r13b
    r13 = t151;

    // 0x140e16237: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3868;

    // 0x140e1623e: mov r11, qword ptr [rbp - 0x20]
    r11 = v3734;

    // 0x140e16248: adc r8d, 0x382097
    r8 = t152;

    // 0x140e1624f: mov ecx, r8d
    rcx = t152;

    // 0x140e16252: sub ecx, r14d
    rcx = t153;

    // 0x140e16255: sub ecx, r13d
    rcx = t154;

    // 0x140e16258: mov eax, ecx
    rax = t154;

    // 0x140e1625a: shl rcx, 0x1c
    rcx = t155;

    // 0x140e1625e: or rdi, rcx
    rdi = t156;

    // 0x140e16261: and eax, ebx
    rax = t157;

    // 0x140e16263: and r8d, ebx
    r8 = t158;

    // 0x140e16266: mov rbx, rdx
    rbx = v5992;

    // 0x140e16269: shr rbx, 0x38
    rbx = t159;

    // 0x140e1626d: mov rcx, rdx
    rcx = v5992;

    // 0x140e16270: shr rcx, 0x37
    rcx = t160;

    // 0x140e16274: and cl, 0xfe
    rcx = t161;

    // 0x140e16277: or r14d, r13d
    r14 = t162;

    // 0x140e1627a: sete r14b
    r14 = t163;

    // 0x140e1627e: and r13b, r14b
    r13 = t164;

    // 0x140e16284: seta al
    rax = t165;

    // 0x140e16287: or al, r13b
    rax = t166;

    // 0x140e1628a: or al, cl
    rax = t167;

    // 0x140e1628f: adc bl, 0
    rbx = t168;

    // 0x140e16292: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4078;

    // 0x140e16299: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4360;

    // 0x140e162a0: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4387;

    // 0x140e162b5: and r8, rdi
    r8 = t169;

    // 0x140e162b8: sub bl, al
    rbx = t170;

    // 0x140e162ba: add bl, 0x7f
    rbx = t171;

    // 0x140e162bd: movzx eax, bl
    rax = t172;

    // 0x140e162c0: shl rax, 0x38
    rax = t173;

    // 0x140e162c4: or r8, rax
    r8 = t174;

    // 0x140e162c7: mov rax, qword ptr [rbp - 0x28]
    rax = v4949;

    // 0x140e162d5: mov bl, byte ptr [rbp - 1]
    rbx = t175;

    // 0x140e162d8: or bl, cl
    rbx = t175;

    // 0x140e162e1: mov r12, qword ptr [rbp - 0x90]
    r12 = v3346;

    // 0x140e162e8: mov r11, qword ptr [rbp - 0x18]
    r11 = v5559;

    // 0x140e162ff: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5742;

    // 0x140e16303: or rsi, rcx
    rsi = v6325;

    // 0x140e16306: mov rax, r9
    rax = v5778;

    // 0x140e16309: mov r10, qword ptr [rbp - 0x50]
    r10 = v4837;

    // 0x140e1630d: or rax, r10
    rax = t176;

    // 0x140e16310: mov r15, qword ptr [rbp - 0x60]
    r15 = v3361;

    // 0x140e16314: sub rdx, r15
    rdx = t177;

    // 0x140e16317: mov rdi, rcx
    rdi = v6325;

    // 0x140e1631a: mov r14, rcx
    r14 = v6325;

    // 0x140e1631d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4973;

    // 0x140e16321: or rdi, rbx
    rdi = v6359;

    // 0x140e16324: or rdi, rax
    rdi = v6338;

    // 0x140e16327: imul rdx, rdi
    rdx = t178;

    // 0x140e1632b: add rdx, r15
    rdx = t179;

    // 0x140e1632e: mov rcx, r15
    rcx = v6345;

    // 0x140e16331: sub rcx, r8
    rcx = t180;

    // 0x140e16338: add rcx, r8
    rcx = v6247;

    // 0x140e16340: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3348;

    // 0x140e16344: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3374;

    // 0x140e16348: sub rsi, rcx
    rsi = t181;

    // 0x140e1634b: or rax, rbx
    rax = v6338;

    // 0x140e1634e: imul rax, rsi
    rax = t182;

    // 0x140e16352: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3441;

    // 0x140e16359: sub rsi, rcx
    rsi = t183;

    // 0x140e1635c: add rcx, rax
    rcx = t184;

    // 0x140e1635f: sub rsi, rax
    rsi = t185;

    // 0x140e16366: add rsi, rcx
    rsi = v6453;

    // 0x140e16376: mov rax, qword ptr [rbp - 0xd8]
    rax = v3692;

    // 0x140e16384: add rax, qword ptr [rbp - 0x58]
    rax = v6505;

    // 0x140e16388: imul rax, rdi
    rax = t186;

    // 0x140e1638c: add rax, qword ptr [rbp - 0x20]
    rax = t187;

    // 0x140e16398: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3428;

    // 0x140e1639f: mov rax, qword ptr [rbp - 0xf0]
    rax = v3415;

    // 0x140e163a6: sub rax, rdx
    rax = t188;

    // 0x140e163a9: imul rax, rdi
    rax = t189;

    // 0x140e163ad: add rax, rdx
    rax = t190;

    // 0x140e163c9: sub rdx, rax
    rdx = t191;

    // 0x140e163d6: add rdx, rcx
    rdx = t192;

    // 0x140e163d9: imul r9, rdx
    r9 = t193;

    // 0x140e163dd: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3402;

    // 0x140e163e4: sub rsi, r9
    rsi = t194;

    // 0x140e163e7: sub rsi, rax
    rsi = t195;

    // 0x140e163ea: add rsi, rcx
    rsi = t196;

    // 0x140e163ed: imul rsi, qword ptr [rbp - 0x40]
    rsi = v6628;

    // 0x140e163f2: sub rdx, r9
    rdx = t197;

    // 0x140e163f5: add r9, rax
    r9 = t198;

    // 0x140e163f8: sub rdx, rsi
    rdx = t199;

    // 0x140e163fb: add r9, rsi
    r9 = t200;

    // 0x140e16408: add rax, r9
    rax = t201;

    // 0x140e1640f: add rax, rdx
    rax = v6674;

    // 0x140e1643a: mov rax, qword ptr [rbp - 0xd0]
    rax = v4421;

    // 0x140e16441: imul rcx, rax
    rcx = v6726;

    // 0x140e16456: imul rdi, rax
    rdi = v6736;

    // 0x140e16468: imul rdx, qword ptr [rbp - 0x30]
    rdx = t202;

    // 0x140e1646d: sub rdi, rdx
    rdi = t203;

    // 0x140e1647a: add rsi, rdi
    rsi = t204;

    // 0x140e1647d: imul rsi, r10
    rsi = v6766;

    // 0x140e16481: sub rdi, rsi
    rdi = t205;

    // 0x140e16484: add rax, rdi
    rax = t206;

    // 0x140e1648b: sub rdi, rax
    rdi = v6778;

    // 0x140e1648e: mov r8, rdi
    r8 = v6798;

    // 0x140e1649b: add rdi, r8
    rdi = t207;

    // 0x140e164a9: add rcx, rdx
    rcx = t208;

    // 0x140e164ac: add rcx, rsi
    rcx = t209;

    // 0x140e164af: add rcx, rax
    rcx = v6838;

    // 0x140e164b2: add rcx, rdi
    rcx = v6846;

    // 0x140e164bf: add rax, rcx
    rax = t210;

    // 0x140e164c2: add rax, r11
    rax = t211;

    // 0x140e164cc: pop rbp
    rbp = v2057;

    // 0x14048555b: mov rsp, r12
    rsp = v6281;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5879;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6401;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6473;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6379;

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
    rax = v6525;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6560;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6686;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14017b306: mov r14, rcx
    r14 = v6906;

    // 0x14017b313: mov rdx, r8
    rdx = v6912;

    // 0x14017b316: imul rdx, rax
    rdx = t212;

    // 0x14017b31a: mov r9, rdx
    r9 = v7105;

    // 0x14017b31d: shr r9, 0x20
    r9 = t213;

    // 0x14017b321: mov rcx, rdx
    rcx = v7105;

    // 0x14017b324: shr rcx, 0x3c
    rcx = t214;

    // 0x14017b328: shr r9, cl
    r9 = t215;

    // 0x14017b32b: xor r9, rdx
    r9 = t216;

    // 0x14017b32e: imul r9, rax
    r9 = t217;

    // 0x14017b332: xor r9, r8
    r9 = t218;

    // 0x14017b33f: imul rax, r9
    rax = t219;

    // 0x14017b34d: xor rbx, rax
    rbx = t220;

    // 0x14017b350: imul ecx, r9d, 0x6a144fbe
    rcx = t221;

    // 0x14017b357: xor ecx, 0x99d8f7b8
    rcx = t222;

    // 0x14017b35d: imul eax, r9d, 0x7ad77131
    rax = t223;

    // 0x14017b364: xor eax, 0xfdcd3aec
    rax = t224;

    // 0x14017b377: imul rax, r9
    rax = t225;

    // 0x14017b385: xor r11, r8
    r11 = t226;

    // 0x14017b388: xor r11, rax
    r11 = t227;

    // 0x14017b39a: imul rax, r9
    rax = t228;

    // 0x14017b3a8: xor r8, rax
    r8 = t229;

    // 0x14017b3ba: imul rax, r9
    rax = t230;

    // 0x14017b3be: imul esi, r9d, 0x2332a7f2
    rsi = t231;

    // 0x14017b3c5: xor esi, 0x35f91299
    rsi = t232;

    // 0x14017b3d5: imul r8, r9
    r8 = t233;

    // 0x14017b3e3: xor r11, r8
    r11 = t234;

    // 0x14017b3f5: xor r8, rax
    r8 = t235;

    // 0x14017b407: imul rax, r9
    rax = t236;

    // 0x14017b412: sub r15, rax
    r15 = t237;

    // 0x14017b41f: imul rax, r9
    rax = t238;

    // 0x14017b42a: sub rdi, rax
    rdi = t239;

    // 0x14017b437: imul rax, r9
    rax = t240;

    // 0x14017b442: sub r13, rax
    r13 = t241;

    // 0x14017b44f: imul rax, r9
    rax = t242;

    // 0x14017b45d: imul r12d, r9d, 0xa4151c4e
    r12 = t243;

    // 0x14017b47e: mov ebp, esi
    rbp = t232;

    // 0x14017b48d: mov rdx, qword ptr [r13]
    rdx = 0x0;

    // 0x14017b491: mov r9, rcx
    r9 = v7470;

    // 0x14017b494: movabs rax, 0xffffffffffff
    rax = 0xffffffffffff;

    // 0x14017b49e: and r9, rax
    r9 = 0x0;

    // 0x14017b4a1: shr rcx, 0x30
    rcx = 0x0;

    // 0x14017b4a5: mov r8, qword ptr [rsp + 0x60]
    r8 = v7215;

    // 0x14017b4aa: call r15
    rsp = 0x7fff001fef48;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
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
    *(uint8_t*)0x7fff001fee97 = t258;
    *(uint8_t*)0x7fff001fee96 = t259;
    *(uint8_t*)0x7fff001fee95 = t260;
    *(uint8_t*)0x7fff001fee94 = t261;
    *(uint8_t*)0x7fff001fee93 = t262;
    *(uint8_t*)0x7fff001fee92 = t263;
    *(uint8_t*)0x7fff001fee91 = t264;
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
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t286;
    *(uint8_t*)0x7fff001fef3e = t287;
    *(uint8_t*)0x7fff001fef3d = t288;
    *(uint8_t*)0x7fff001fef3c = t289;
    *(uint8_t*)0x7fff001fef3b = t290;
    *(uint8_t*)0x7fff001fef3a = t291;
    *(uint8_t*)0x7fff001fef39 = t292;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t293;
    *(uint8_t*)0x7fff001fef46 = t294;
    *(uint8_t*)0x7fff001fef45 = t295;
    *(uint8_t*)0x7fff001fef44 = t296;
    *(uint8_t*)0x7fff001fef43 = t297;
    *(uint8_t*)0x7fff001fef42 = t298;
    *(uint8_t*)0x7fff001fef41 = t299;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140478f31: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400aebb7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400aebc5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400aebda: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e157e6: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e15823: cmp r12, rax
    *(bytes<0>*)<sym> = 0x727c184acf62e91;

    // 0x140e15826: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140e15836: cmp r12, rax
    *(bytes<0>*)<sym> = 0x727c184acf62e92;

    // 0x140e1583c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2853;

    // 0x140e1584d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x314a7e341cebad5e;

    // 0x140e15854: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2883;

    // 0x140e15862: cmp r12, rax
    *(bytes<0>*)<sym> = 0x314a7e341cebad5d;

    // 0x140e15878: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2923;

    // 0x140e15923: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3131;

    // 0x140e1594b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2982;

    // 0x140e159c4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5a5ebb8522751788;

    // 0x140e159ce: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t328;
    *(uint8_t*)0x7fff001fedee = t329;
    *(uint8_t*)0x7fff001feded = t330;
    *(uint8_t*)0x7fff001fedec = t331;
    *(uint8_t*)0x7fff001fedeb = t332;
    *(uint8_t*)0x7fff001fedea = t333;
    *(uint8_t*)0x7fff001fede9 = t334;
    *(uint64_t*)0x7fff001fede8 = v3348;

    // 0x140e159d6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t335;
    *(uint8_t*)0x7fff001fedd6 = t336;
    *(uint8_t*)0x7fff001fedd5 = t337;
    *(uint8_t*)0x7fff001fedd4 = t338;
    *(uint8_t*)0x7fff001fedd3 = t339;
    *(uint8_t*)0x7fff001fedd2 = t340;
    *(uint8_t*)0x7fff001fedd1 = t341;
    *(uint64_t*)0x7fff001fedd0 = v3361;

    // 0x140e159de: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t342;
    *(uint8_t*)0x7fff001fedc6 = t343;
    *(uint8_t*)0x7fff001fedc5 = t344;
    *(uint8_t*)0x7fff001fedc4 = t345;
    *(uint8_t*)0x7fff001fedc3 = t346;
    *(uint8_t*)0x7fff001fedc2 = t347;
    *(uint8_t*)0x7fff001fedc1 = t348;
    *(uint64_t*)0x7fff001fedc0 = v3374;

    // 0x140e159e9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t349;
    *(uint8_t*)0x7fff001fed8e = t350;
    *(uint8_t*)0x7fff001fed8d = t351;
    *(uint8_t*)0x7fff001fed8c = t352;
    *(uint8_t*)0x7fff001fed8b = t353;
    *(uint8_t*)0x7fff001fed8a = t354;
    *(uint8_t*)0x7fff001fed89 = t355;
    *(uint64_t*)0x7fff001fed88 = v3387;

    // 0x140e159fe: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t356;
    *(uint8_t*)0x7fff001fed3e = t357;
    *(uint8_t*)0x7fff001fed3d = t358;
    *(uint8_t*)0x7fff001fed3c = t359;
    *(uint8_t*)0x7fff001fed3b = t360;
    *(uint8_t*)0x7fff001fed3a = t361;
    *(uint8_t*)0x7fff001fed39 = t362;
    *(uint64_t*)0x7fff001fed38 = v3402;

    // 0x140e15a0c: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t363;
    *(uint8_t*)0x7fff001fed46 = t364;
    *(uint8_t*)0x7fff001fed45 = t365;
    *(uint8_t*)0x7fff001fed44 = t366;
    *(uint8_t*)0x7fff001fed43 = t367;
    *(uint8_t*)0x7fff001fed42 = t368;
    *(uint8_t*)0x7fff001fed41 = t369;
    *(uint64_t*)0x7fff001fed40 = v3415;

    // 0x140e15a1a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t370;
    *(uint8_t*)0x7fff001fed2e = t371;
    *(uint8_t*)0x7fff001fed2d = t372;
    *(uint8_t*)0x7fff001fed2c = t373;
    *(uint8_t*)0x7fff001fed2b = t374;
    *(uint8_t*)0x7fff001fed2a = t375;
    *(uint8_t*)0x7fff001fed29 = t376;
    *(uint64_t*)0x7fff001fed28 = v3428;

    // 0x140e15a28: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v3346;

    // 0x140e15a2f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x9;
    *(uint8_t*)0x7fff001fed36 = 0x60;
    *(uint8_t*)0x7fff001fed35 = 0xb8;
    *(uint8_t*)0x7fff001fed34 = 0xce;
    *(uint8_t*)0x7fff001fed33 = 0xe1;
    *(uint8_t*)0x7fff001fed32 = 0x80;
    *(uint8_t*)0x7fff001fed31 = 0x89;
    *(uint64_t*)0x7fff001fed30 = v3441;

    // 0x140e15a43: mov qword ptr [rcx + rdi], rbx
    *(uint8_t*)0x7fff001fedbf = t342;
    *(uint8_t*)0x7fff001fedbe = t343;
    *(uint8_t*)0x7fff001fedbd = t344;
    *(uint8_t*)0x7fff001fedbc = t345;
    *(uint8_t*)0x7fff001fedbb = t346;
    *(uint8_t*)0x7fff001fedba = t347;
    *(uint8_t*)0x7fff001fedb9 = t348;
    *(uint64_t*)0x7fff001fedb8 = v3374;

    // 0x140e15a83: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fedbf = t349;
    *(uint8_t*)0x7fff001fedbe = t350;
    *(uint8_t*)0x7fff001fedbd = t351;
    *(uint8_t*)0x7fff001fedbc = t352;
    *(uint8_t*)0x7fff001fedbb = t353;
    *(uint8_t*)0x7fff001fedba = t354;
    *(uint8_t*)0x7fff001fedb9 = t355;
    *(uint64_t*)0x7fff001fedb8 = v3387;

    // 0x140e15abb: mov qword ptr [rdi + rcx], r13
    *(uint8_t*)0x7fff001fedbf = t363;
    *(uint8_t*)0x7fff001fedbe = t364;
    *(uint8_t*)0x7fff001fedbd = t365;
    *(uint8_t*)0x7fff001fedbc = t366;
    *(uint8_t*)0x7fff001fedbb = t367;
    *(uint8_t*)0x7fff001fedba = t368;
    *(uint8_t*)0x7fff001fedb9 = t369;
    *(uint64_t*)0x7fff001fedb8 = v3415;

    // 0x140e15af3: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fedbf = t356;
    *(uint8_t*)0x7fff001fedbe = t357;
    *(uint8_t*)0x7fff001fedbd = t358;
    *(uint8_t*)0x7fff001fedbc = t359;
    *(uint8_t*)0x7fff001fedbb = t360;
    *(uint8_t*)0x7fff001fedba = t361;
    *(uint8_t*)0x7fff001fedb9 = t362;
    *(uint64_t*)0x7fff001fedb8 = v3402;

    // 0x140e15b1c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xeb;
    *(uint8_t*)0x7fff001fed5e = 0xfc;
    *(uint8_t*)0x7fff001fed5d = 0x43;
    *(uint8_t*)0x7fff001fed5c = 0x6b;
    *(uint8_t*)0x7fff001fed5b = 0xfa;
    *(uint8_t*)0x7fff001fed5a = 0x5d;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v3692;

    // 0x140e15b2d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v2807;

    // 0x140e15b3a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x14;
    *(uint8_t*)0x7fff001fee16 = 0x4;
    *(uint8_t*)0x7fff001fee15 = 0x3c;
    *(uint8_t*)0x7fff001fee14 = 0x93;
    *(uint8_t*)0x7fff001fee13 = 0x5;
    *(uint8_t*)0x7fff001fee12 = 0xc1;
    *(uint8_t*)0x7fff001fee11 = 0xfa;
    *(uint64_t*)0x7fff001fee10 = v3734;

    // 0x140e15b58: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3764;

    // 0x140e15b69: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3400;

    // 0x140e15b94: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3849;

    // 0x140e15b9f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xc3;
    *(uint8_t*)0x7fff001fed6e = 0xc8;
    *(uint8_t*)0x7fff001fed6d = 0x97;
    *(uint8_t*)0x7fff001fed6c = 0x9;
    *(uint8_t*)0x7fff001fed6b = 0xe8;
    *(uint8_t*)0x7fff001fed6a = 0x1a;
    *(uint8_t*)0x7fff001fed69 = 0x7c;
    *(uint64_t*)0x7fff001fed68 = v3868;

    // 0x140e15bf9: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0xfa;
    *(uint8_t*)0x7fff001fedce = 0x8f;
    *(uint8_t*)0x7fff001fedcd = 0x7a;
    *(uint8_t*)0x7fff001fedcc = 0x1f;
    *(uint8_t*)0x7fff001fedcb = 0xdc;
    *(uint8_t*)0x7fff001fedca = 0x98;
    *(uint8_t*)0x7fff001fedc9 = 0x98;
    *(uint64_t*)0x7fff001fedc8 = v3969;

    // 0x140e15c09: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd9b55de64f9aec80;

    // 0x140e15c12: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4005;

    // 0x140e15c57: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x17;
    *(uint8_t*)0x7fff001fed71 = 0xb2;
    *(uint64_t*)0x7fff001fed70 = v4078;

    // 0x140e15d4d: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v4360;

    // 0x140e15d5b: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4387;

    // 0x140e15d78: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4421;

    // 0x140e15d8e: and ecx, r13d
    *(bytes<0>*)<sym> = t377;

    // 0x140e15d94: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t378;
    *(uint8_t*)0x7fff001fee06 = t379;
    *(uint8_t*)0x7fff001fee05 = t380;
    *(uint8_t*)0x7fff001fee04 = t381;
    *(uint8_t*)0x7fff001fee03 = t382;
    *(uint8_t*)0x7fff001fee02 = t383;
    *(uint8_t*)0x7fff001fee01 = t384;
    *(uint64_t*)0x7fff001fee00 = v4450;

    // 0x140e15e6b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xcf;
    *(uint8_t*)0x7fff001fed9e = 0x92;
    *(uint8_t*)0x7fff001fed9d = 0x2;
    *(uint8_t*)0x7fff001fed9c = 0xf2;
    *(uint8_t*)0x7fff001fed9b = 0xf0;
    *(uint8_t*)0x7fff001fed9a = 0xbd;
    *(uint8_t*)0x7fff001fed99 = 0x14;
    *(uint64_t*)0x7fff001fed98 = v4705;

    // 0x140e15e8c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x41;
    *(uint8_t*)0x7fff001fed96 = 0x53;
    *(uint8_t*)0x7fff001fed95 = 0xca;
    *(uint8_t*)0x7fff001fed94 = 0x1c;
    *(uint8_t*)0x7fff001fed93 = 0x79;
    *(uint8_t*)0x7fff001fed92 = 0x79;
    *(uint8_t*)0x7fff001fed91 = 0x47;
    *(uint64_t*)0x7fff001fed90 = v4745;

    // 0x140e15e97: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t385;
    *(uint8_t*)0x7fff001fedb6 = t386;
    *(uint8_t*)0x7fff001fedb5 = t387;
    *(uint8_t*)0x7fff001fedb4 = t388;
    *(uint8_t*)0x7fff001fedb3 = t389;
    *(uint8_t*)0x7fff001fedb2 = t390;
    *(uint8_t*)0x7fff001fedb1 = t391;
    *(uint64_t*)0x7fff001fedb0 = v4765;

    // 0x140e15ea1: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xb4;

    // 0x140e15eaa: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x93;
    *(uint8_t*)0x7fff001fedae = 0x4a;
    *(uint8_t*)0x7fff001fedad = 0x68;
    *(uint8_t*)0x7fff001fedac = 0x4a;
    *(uint8_t*)0x7fff001fedab = 0x61;
    *(uint8_t*)0x7fff001fedaa = 0x36;
    *(uint8_t*)0x7fff001feda9 = 0xcb;
    *(uint64_t*)0x7fff001feda8 = v2811;

    // 0x140e15ece: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4837;

    // 0x140e15f10: mov qword ptr [r10 + rcx], r9
    *(uint64_t*)0x7fff001fedb8 = v4907;

    // 0x140e15f2e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xa2;
    *(uint8_t*)0x7fff001fee0e = 0x71;
    *(uint8_t*)0x7fff001fee0d = 0xb0;
    *(uint8_t*)0x7fff001fee0c = 0x65;
    *(uint8_t*)0x7fff001fee0b = 0x6;
    *(uint8_t*)0x7fff001fee0a = 0x39;
    *(uint8_t*)0x7fff001fee09 = 0xda;
    *(uint64_t*)0x7fff001fee08 = v4949;

    // 0x140e15f43: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4973;

    // 0x140e15f91: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t392;
    *(uint8_t*)0x7fff001fee1e = t393;
    *(uint8_t*)0x7fff001fee1d = t394;
    *(uint8_t*)0x7fff001fee1c = t395;
    *(uint8_t*)0x7fff001fee1b = t396;
    *(uint8_t*)0x7fff001fee1a = t397;
    *(uint8_t*)0x7fff001fee19 = t398;
    *(uint64_t*)0x7fff001fee18 = v5081;

    // 0x140e16119: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t399;
    *(uint8_t*)0x7fff001fee1e = t400;
    *(uint8_t*)0x7fff001fee1d = t401;
    *(uint8_t*)0x7fff001fee1c = t402;
    *(uint8_t*)0x7fff001fee1b = t403;
    *(uint8_t*)0x7fff001fee1a = t404;
    *(uint8_t*)0x7fff001fee19 = t405;
    *(uint64_t*)0x7fff001fee18 = v5559;

    // 0x140e1615e: and edi, 0x57e936c
    *(bytes<0>*)<sym> = t406;

    // 0x140e16166: cmp rcx, rax
    *(bytes<0>*)<sym> = t407;

    // 0x140e1616c: or ebx, edi
    *(bytes<0>*)<sym> = t408;

    // 0x140e1616e: cmp rax, rsi
    *(bytes<0>*)<sym> = t409;

    // 0x140e16171: adc edx, 0
    *(bytes<0>*)<sym> = t410;

    // 0x140e16174: sub edx, ebx
    *(bytes<0>*)<sym> = t411;

    // 0x140e16176: add edx, 0x2bf49b6
    *(bytes<0>*)<sym> = t412;

    // 0x140e16189: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5742;

    // 0x140e161c5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5837;

    // 0x140e161e2: mov ecx, r15d
    *(bytes<0>*)<sym> = t413;

    // 0x140e161e5: and ecx, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x140e161ec: mov edx, r15d
    *(bytes<0>*)<sym> = t413;

    // 0x140e161ef: and edx, eax
    *(bytes<0>*)<sym> = t415;

    // 0x140e161f1: add edx, edx
    *(bytes<0>*)<sym> = t416;

    // 0x140e161f3: add eax, r15d
    *(bytes<0>*)<sym> = t417;

    // 0x140e161f6: and eax, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x140e161f8: neg edx
    *(bytes<0>*)<sym> = t419;

    // 0x140e161fa: lea edi, [r10 + rdx]
    *(bytes<0>*)<sym> = t420;

    // 0x140e161fe: add edi, 0x6dabc65
    *(bytes<0>*)<sym> = t421;

    // 0x140e16204: and edi, ebx
    *(bytes<0>*)<sym> = t422;

    // 0x140e1620d: mov r10d, r8d
    *(bytes<0>*)<sym> = t423;

    // 0x140e16210: and r10d, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x140e1621d: and r14d, 0x70412e
    *(bytes<0>*)<sym> = t425;

    // 0x140e16227: cmp edi, eax
    *(bytes<0>*)<sym> = t426;

    // 0x140e16242: mov qword ptr [r15 + r12], r11
    *(uint8_t*)0x7fff001fedbf = 0x14;
    *(uint8_t*)0x7fff001fedbe = 0x4;
    *(uint8_t*)0x7fff001fedbd = 0x3c;
    *(uint8_t*)0x7fff001fedbc = 0x93;
    *(uint8_t*)0x7fff001fedbb = 0x5;
    *(uint8_t*)0x7fff001fedba = 0xc1;
    *(uint8_t*)0x7fff001fedb9 = 0xfa;
    *(uint64_t*)0x7fff001fedb8 = v6030;

    // 0x140e16246: cmp eax, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x140e16248: adc r8d, 0x382097
    *(bytes<0>*)<sym> = t428;

    // 0x140e16252: sub ecx, r14d
    *(bytes<0>*)<sym> = t429;

    // 0x140e16255: sub ecx, r13d
    *(bytes<0>*)<sym> = t430;

    // 0x140e16261: and eax, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x140e16263: and r8d, ebx
    *(bytes<0>*)<sym> = t432;

    // 0x140e16277: or r14d, r13d
    *(bytes<0>*)<sym> = t433;

    // 0x140e16281: cmp eax, r8d
    *(bytes<0>*)<sym> = t434;

    // 0x140e1628c: cmp r8d, r10d
    *(bytes<0>*)<sym> = t435;

    // 0x140e162a7: mov qword ptr [r10 + r8], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x17;
    *(uint8_t*)0x7fff001ff009 = 0xb2;
    *(uint64_t*)0x7fff001ff008 = v6194;

    // 0x140e162bd: movzx eax, bl
    *(bytes<0>*)<sym> = t436;
    *(bytes<0>*)<sym> = t437;

    // 0x140e162ec: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t438;
    *(uint8_t*)0x7fff001fee46 = t439;
    *(uint8_t*)0x7fff001fee45 = t440;
    *(uint8_t*)0x7fff001fee44 = t441;
    *(uint8_t*)0x7fff001fee43 = t442;
    *(uint8_t*)0x7fff001fee42 = t443;
    *(uint8_t*)0x7fff001fee41 = t444;
    *(uint64_t*)0x7fff001fee40 = v6283;

    // 0x140e162f0: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t445;
    *(uint8_t*)0x7fff001fee4e = t446;
    *(uint8_t*)0x7fff001fee4d = t447;
    *(uint8_t*)0x7fff001fee4c = t448;
    *(uint8_t*)0x7fff001fee4b = t449;
    *(uint8_t*)0x7fff001fee4a = t450;
    *(uint8_t*)0x7fff001fee49 = t451;
    *(uint64_t*)0x7fff001fee48 = v5879;

    // 0x140e1633b: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t452;
    *(uint8_t*)0x7fff001fee76 = t453;
    *(uint8_t*)0x7fff001fee75 = t454;
    *(uint8_t*)0x7fff001fee74 = t455;
    *(uint8_t*)0x7fff001fee73 = t456;
    *(uint8_t*)0x7fff001fee72 = t457;
    *(uint8_t*)0x7fff001fee71 = t458;
    *(uint64_t*)0x7fff001fee70 = v6401;

    // 0x140e16369: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t459;
    *(uint8_t*)0x7fff001fee96 = t460;
    *(uint8_t*)0x7fff001fee95 = t461;
    *(uint8_t*)0x7fff001fee94 = t462;
    *(uint8_t*)0x7fff001fee93 = t463;
    *(uint8_t*)0x7fff001fee92 = t464;
    *(uint8_t*)0x7fff001fee91 = t465;
    *(uint64_t*)0x7fff001fee90 = v6473;

    // 0x140e1636e: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t466;
    *(uint8_t*)0x7fff001feece = t467;
    *(uint8_t*)0x7fff001feecd = t468;
    *(uint8_t*)0x7fff001feecc = t469;
    *(uint8_t*)0x7fff001feecb = t470;
    *(uint8_t*)0x7fff001feeca = t471;
    *(uint8_t*)0x7fff001feec9 = t472;
    *(uint64_t*)0x7fff001feec8 = v6379;

    // 0x140e16390: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t473;
    *(uint8_t*)0x7fff001fef36 = t474;
    *(uint8_t*)0x7fff001fef35 = t475;
    *(uint8_t*)0x7fff001fef34 = t476;
    *(uint8_t*)0x7fff001fef33 = t477;
    *(uint8_t*)0x7fff001fef32 = t478;
    *(uint8_t*)0x7fff001fef31 = t479;
    *(uint64_t*)0x7fff001fef30 = v6525;

    // 0x140e163b0: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t480;
    *(uint8_t*)0x7fff001fef9e = t481;
    *(uint8_t*)0x7fff001fef9d = t482;
    *(uint8_t*)0x7fff001fef9c = t483;
    *(uint8_t*)0x7fff001fef9b = t484;
    *(uint8_t*)0x7fff001fef9a = t485;
    *(uint8_t*)0x7fff001fef99 = t486;
    *(uint64_t*)0x7fff001fef98 = v6560;

    // 0x140e16412: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t487;
    *(uint8_t*)0x7fff001fefb6 = t488;
    *(uint8_t*)0x7fff001fefb5 = t489;
    *(uint8_t*)0x7fff001fefb4 = t490;
    *(uint8_t*)0x7fff001fefb3 = t491;
    *(uint8_t*)0x7fff001fefb2 = t492;
    *(uint8_t*)0x7fff001fefb1 = t493;
    *(uint64_t*)0x7fff001fefb0 = v6686;

    // 0x140e16428: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6707;

    // 0x14048555e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x55;
    *(uint64_t*)0x7fff001fee38 = 0x140485563;

    // 0x14048556b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x55;
    *(uint64_t*)0x7fff001feff8 = 0x14048556f;

    // 0x14017b2f1: push r15
    *(uint8_t*)0x7fff001feff7 = t494;
    *(uint8_t*)0x7fff001feff6 = t495;
    *(uint8_t*)0x7fff001feff5 = t496;
    *(uint8_t*)0x7fff001feff4 = t497;
    *(uint8_t*)0x7fff001feff3 = t498;
    *(uint8_t*)0x7fff001feff2 = t499;
    *(uint8_t*)0x7fff001feff1 = t500;
    *(uint64_t*)0x7fff001feff0 = v6942;

    // 0x14017b2f3: push r14
    *(uint8_t*)0x7fff001fefef = t501;
    *(uint8_t*)0x7fff001fefee = t502;
    *(uint8_t*)0x7fff001fefed = t503;
    *(uint8_t*)0x7fff001fefec = t504;
    *(uint8_t*)0x7fff001fefeb = t505;
    *(uint8_t*)0x7fff001fefea = t506;
    *(uint8_t*)0x7fff001fefe9 = t507;
    *(uint64_t*)0x7fff001fefe8 = v6918;

    // 0x14017b2f5: push r13
    *(uint8_t*)0x7fff001fefe7 = t508;
    *(uint8_t*)0x7fff001fefe6 = t509;
    *(uint8_t*)0x7fff001fefe5 = t510;
    *(uint8_t*)0x7fff001fefe4 = t511;
    *(uint8_t*)0x7fff001fefe3 = t512;
    *(uint8_t*)0x7fff001fefe2 = t513;
    *(uint8_t*)0x7fff001fefe1 = t514;
    *(uint64_t*)0x7fff001fefe0 = v6940;

    // 0x14017b2f7: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6916;

    // 0x14017b2f9: push rsi
    *(uint8_t*)0x7fff001fefd7 = t515;
    *(uint8_t*)0x7fff001fefd6 = t516;
    *(uint8_t*)0x7fff001fefd5 = t517;
    *(uint8_t*)0x7fff001fefd4 = t518;
    *(uint8_t*)0x7fff001fefd3 = t519;
    *(uint8_t*)0x7fff001fefd2 = t520;
    *(uint8_t*)0x7fff001fefd1 = t521;
    *(uint64_t*)0x7fff001fefd0 = v6926;

    // 0x14017b2fa: push rdi
    *(uint8_t*)0x7fff001fefcf = t522;
    *(uint8_t*)0x7fff001fefce = t523;
    *(uint8_t*)0x7fff001fefcd = t524;
    *(uint8_t*)0x7fff001fefcc = t525;
    *(uint8_t*)0x7fff001fefcb = t526;
    *(uint8_t*)0x7fff001fefca = t527;
    *(uint8_t*)0x7fff001fefc9 = t528;
    *(uint64_t*)0x7fff001fefc8 = v6958;

    // 0x14017b2fb: push rbp
    *(uint8_t*)0x7fff001fefc7 = t529;
    *(uint8_t*)0x7fff001fefc6 = t530;
    *(uint8_t*)0x7fff001fefc5 = t531;
    *(uint8_t*)0x7fff001fefc4 = t532;
    *(uint8_t*)0x7fff001fefc3 = t533;
    *(uint8_t*)0x7fff001fefc2 = t534;
    *(uint8_t*)0x7fff001fefc1 = t535;
    *(uint64_t*)0x7fff001fefc0 = v6948;

    // 0x14017b2fc: push rbx
    *(uint8_t*)0x7fff001fefbf = t536;
    *(uint8_t*)0x7fff001fefbe = t537;
    *(uint8_t*)0x7fff001fefbd = t538;
    *(uint8_t*)0x7fff001fefbc = t539;
    *(uint8_t*)0x7fff001fefbb = t540;
    *(uint8_t*)0x7fff001fefba = t541;
    *(uint8_t*)0x7fff001fefb9 = t542;
    *(uint64_t*)0x7fff001fefb8 = v6956;

    // 0x14017b301: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001fef97 = t543;
    *(uint8_t*)0x7fff001fef96 = t544;
    *(uint8_t*)0x7fff001fef95 = t545;
    *(uint8_t*)0x7fff001fef94 = t546;
    *(uint8_t*)0x7fff001fef93 = t547;
    *(uint8_t*)0x7fff001fef92 = t548;
    *(uint8_t*)0x7fff001fef91 = t549;
    *(uint64_t*)0x7fff001fef90 = v6962;

    // 0x14017b350: imul ecx, r9d, 0x6a144fbe
    *(bytes<0>*)<sym> = t550;

    // 0x14017b357: xor ecx, 0x99d8f7b8
    *(bytes<0>*)<sym> = t551;

    // 0x14017b35d: imul eax, r9d, 0x7ad77131
    *(bytes<0>*)<sym> = t552;

    // 0x14017b364: xor eax, 0xfdcd3aec
    *(bytes<0>*)<sym> = t553;

    // 0x14017b369: mov dword ptr [rsp + 0x24], eax
    *(uint8_t*)0x7fff001fef77 = t554;
    *(uint8_t*)0x7fff001fef76 = t555;
    *(uint8_t*)0x7fff001fef75 = t556;
    *(uint8_t*)0x7fff001fef74 = t557;
    *(uint32_t*)0x7fff001fef74 = v7185;

    // 0x14017b38b: mov qword ptr [rsp + 0x60], r11
    *(uint8_t*)0x7fff001fefb7 = t558;
    *(uint8_t*)0x7fff001fefb6 = t559;
    *(uint8_t*)0x7fff001fefb5 = t560;
    *(uint8_t*)0x7fff001fefb4 = t561;
    *(uint8_t*)0x7fff001fefb3 = t562;
    *(uint8_t*)0x7fff001fefb2 = t563;
    *(uint8_t*)0x7fff001fefb1 = t564;
    *(uint64_t*)0x7fff001fefb0 = v7215;

    // 0x14017b3ab: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t565;
    *(uint8_t*)0x7fff001fefae = t566;
    *(uint8_t*)0x7fff001fefad = t567;
    *(uint8_t*)0x7fff001fefac = t568;
    *(uint8_t*)0x7fff001fefab = t569;
    *(uint8_t*)0x7fff001fefaa = t570;
    *(uint8_t*)0x7fff001fefa9 = t571;
    *(uint64_t*)0x7fff001fefa8 = v7241;

    // 0x14017b3be: imul esi, r9d, 0x2332a7f2
    *(bytes<0>*)<sym> = t572;

    // 0x14017b3c5: xor esi, 0x35f91299
    *(bytes<0>*)<sym> = t573;

    // 0x14017b3e6: mov qword ptr [rsp + 0x38], r11
    *(uint8_t*)0x7fff001fef8f = t574;
    *(uint8_t*)0x7fff001fef8e = t575;
    *(uint8_t*)0x7fff001fef8d = t576;
    *(uint8_t*)0x7fff001fef8c = t577;
    *(uint8_t*)0x7fff001fef8b = t578;
    *(uint8_t*)0x7fff001fef8a = t579;
    *(uint8_t*)0x7fff001fef89 = t580;
    *(uint64_t*)0x7fff001fef88 = v7286;

    // 0x14017b3f8: mov qword ptr [rsp + 0x50], r8
    *(uint8_t*)0x7fff001fefa7 = t581;
    *(uint8_t*)0x7fff001fefa6 = t582;
    *(uint8_t*)0x7fff001fefa5 = t583;
    *(uint8_t*)0x7fff001fefa4 = t584;
    *(uint8_t*)0x7fff001fefa3 = t585;
    *(uint8_t*)0x7fff001fefa2 = t586;
    *(uint8_t*)0x7fff001fefa1 = t587;
    *(uint64_t*)0x7fff001fefa0 = v7306;

    // 0x14017b453: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fef87 = t588;
    *(uint8_t*)0x7fff001fef86 = t589;
    *(uint8_t*)0x7fff001fef85 = t590;
    *(uint8_t*)0x7fff001fef84 = t591;
    *(uint8_t*)0x7fff001fef83 = t592;
    *(uint8_t*)0x7fff001fef82 = t593;
    *(uint8_t*)0x7fff001fef81 = t594;
    *(uint64_t*)0x7fff001fef80 = v7374;

    // 0x14017b458: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001fef7f = t595;
    *(uint8_t*)0x7fff001fef7e = t596;
    *(uint8_t*)0x7fff001fef7d = t597;
    *(uint8_t*)0x7fff001fef7c = t598;
    *(uint8_t*)0x7fff001fef7b = t599;
    *(uint8_t*)0x7fff001fef7a = t600;
    *(uint8_t*)0x7fff001fef79 = t601;
    *(uint64_t*)0x7fff001fef78 = v7145;

    // 0x14017b45d: imul r12d, r9d, 0xa4151c4e
    *(bytes<0>*)<sym> = t602;

    // 0x14017b467: mov dword ptr [rsp + 0x20], ecx
    *(uint8_t*)0x7fff001fef73 = t603;
    *(uint8_t*)0x7fff001fef72 = t604;
    *(uint8_t*)0x7fff001fef71 = t605;
    *(uint32_t*)0x7fff001fef70 = v7172;

    // 0x14017b46b: mov qword ptr [rsp + 0x48], r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7405;

    // 0x14017b475: mov dword ptr [r14 + rbx], eax
    *(uint8_t*)0x2a8094c07345aa3 = 0x0;
    *(uint8_t*)0x2a8094c07345aa2 = 0x0;
    *(uint8_t*)0x2a8094c07345aa1 = 0x0;
    *(uint8_t*)0x2a8094c07345aa0 = 0x0;
    *(uint32_t*)0x2a8094c07345aa0 = 0x0;

    // 0x14017b479: lock or dword ptr [rsp], 0
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint32_t*)0x7fff001fef50 = 0x0;

    // 0x14017b484: test dword ptr [rsp + 0x24], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14017b4aa: call r15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x17;
    *(uint8_t*)0x7fff001fef49 = 0xb4;
    *(uint64_t*)0x7fff001fef48 = 0x14017b4ad;

    // 0x5173723e264cc731: add byte ptr [rax], al
    *(uint8_t*)0xffffffffffff = 0x1e;
```

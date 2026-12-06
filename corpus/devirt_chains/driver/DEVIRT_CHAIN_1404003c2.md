# Devirtualized pseudocode — chain driver_1404003c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404003c2` |
| seed | `0xd4ecb115e27d4a97` |
| insns_emulated | `3570` |
| expected_insns | `941` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 883 |
| raw mem_writes | 6357 |
| stmts after lifting | 2190 |
| constant-only writes before fold | 1102 |
| constant-only writes after fold  | 1102 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 585 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x14032baf0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1410
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3453)
    t2 = (v3466 >> 0x14)
    t3 = zext<?>(v3535)
    t4 = zext<?>(v3543)
    t5 = (v3551 >> 0x15)
    t6 = zext<?>(v3578)
    t7 = concat(0x0, (((~(v3589) & ~(v3593)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3623)
    t9 = zext<?>(v3632)
   t10 = (v3645 << 0x15)
   t11 = (v3544 | v3655)
   t12 = (v3694 >> 0x29)
   t13 = zext<?>(v3730)
   t14 = zext<?>(v3738)
   t15 = (v3746 >> 0x2a)
   t16 = zext<?>(v3782)
   t17 = concat(0x0, (((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3815)
   t19 = concat(0x0, ((v3836 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3840)
   t21 = zext<?>(v3843)
   t22 = zext<?>(v3851)
   t23 = (v3910 & v3662)
   t24 = zext<?>(v3935)
   t25 = zext<?>(v3946)
   t26 = zext<?>(v3970)
   t27 = (v3962 << 0x2a)
   t28 = (v3912 | v3978)
   t29 = (v3992 >> 0x3f)
   t30 = zext<?>(v4010)
   t31 = (v3434 >> 0x3e)
   t32 = concat(extract<63:8>(v4011), (((~(v4048) & ~(v4052)) == 1) ? 0x1 : 0x0))
   t33 = concat(0x0, (((v3836 == 1) ? 0x1 : 0x0) & v3812))
   t34 = concat(0x0, ((((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0) | (((v3836 == 1) ? 0x1 : 0x0) & v3812)))
   t35 = zext<?>(v4070)
   t36 = concat(extract<63:8>(v4071), ((v4084 == 1) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v4071), (((v4084 == 1) ? 0x1 : 0x0) & ((((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0) | (((v3836 == 1) ? 0x1 : 0x0) & v3812))))
   t38 = concat(extract<63:8>(v4071), ((((v4084 == 1) ? 0x1 : 0x0) & ((((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0) | (((v3836 == 1) ? 0x1 : 0x0) & v3812))) | (((~(v4048) & ~(v4052)) == 1) ? 0x1 : 0x0)))
   t39 = concat(extract<63:8>(v4071), (((((v4084 == 1) ? 0x1 : 0x0) & ((((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0) | (((v3836 == 1) ? 0x1 : 0x0) & v3812))) | (((~(v4048) & ~(v4052)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3994)))
   t40 = concat(extract<63:8>(v4011), 0x0)
   t41 = concat(0x0, (((((v4084 == 1) ? 0x1 : 0x0) & ((((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0) | (((v3836 == 1) ? 0x1 : 0x0) & v3812))) | (((~(v4048) & ~(v4052)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3994)))
   t42 = zext<?>(v4180)
   t43 = (v4181 << 0x3f)
   t44 = ((extract<0:0>((v3985 >> 0x3f)) == 0) ? v3985 : (v3985 & (v3985 - 0x8000000000000000)))
   t45 = (v4191 | v4183)
   t46 = (v4468 - v4470)
   t47 = (v4482 + v4470)
   t48 = (v4619 ^ v4617)
   t49 = (v4621 * v4617)
   t50 = (v4632 >> 0x3c)
   t51 = (v4641 >> 0x20)
   t52 = (v4643 >> (zext<64>(extract<7:0>(v4634)) & 0x3f))
   t53 = (v4650 ^ v4628)
   t54 = (v4666 ^ v4664)
   t55 = (v4668 * v4664)
   t56 = (v4679 >> 0x3c)
   t57 = (v4688 >> 0x20)
   t58 = (v4690 >> (zext<64>(extract<7:0>(v4681)) & 0x3f))
   t59 = (v4657 * v4617)
   t60 = (v4697 ^ v4675)
   t61 = (v4708 * v4664)
   t62 = (v4715 ^ v4704)
   t63 = (v4728 ^ v4726)
   t64 = (v4730 * v4726)
   t65 = (v4741 >> 0x3c)
   t66 = (v4750 >> 0x20)
   t67 = (v4752 >> (zext<64>(extract<7:0>(v4743)) & 0x3f))
   t68 = (v4766 ^ v4719)
   t69 = (v4759 ^ v4737)
   t70 = (v4775 * v4726)
   t71 = (v4782 ^ v4704)
   t72 = (v4793 ^ v4786)
   t73 = (v4795 | v4768)
   t74 = concat(extract<63:8>(v4039), ((v4849 == 1) ? 0x1 : 0x0))
   t75 = (v4855 ^ v4853)
   t76 = (v4857 * v4853)
   t77 = (v4868 >> 0x3c)
   t78 = (v4877 >> 0x20)
   t79 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
   t80 = (v4886 ^ v4864)
   t81 = (v4893 * v4853)
   t82 = concat(0x0, (0x1 & ((v4849 == 1) ? 0x1 : 0x0)))
   t83 = (v4900 ^ v4704)
   t84 = concat(0x0, ((v4928 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4935)
   t86 = zext<?>(v4938)
   t87 = (v4615 ^ v4959)
   t88 = (v4961 * v4959)
   t89 = (v4972 >> 0x3c)
   t90 = (v4981 >> 0x20)
   t91 = (v4983 >> (zext<64>(extract<7:0>(v4974)) & 0x3f))
   t92 = (v4990 ^ v4968)
   t93 = (v4997 * v4959)
   t94 = (v5004 ^ v4704)
   t95 = (v5034 - v5026)
   t96 = (v5044 + v5036)
   t97 = (v5046 * v4946)
   t98 = (v5054 + v5026)
   t99 = (v5072 ^ v5070)
  t100 = (v5074 * v5070)
  t101 = (v5085 >> 0x3c)
  t102 = (v5094 >> 0x20)
  t103 = (v5096 >> (zext<64>(extract<7:0>(v5087)) & 0x3f))
  t104 = (v5103 ^ v5081)
  t105 = (v5117 ^ v5119)
  t106 = (v5121 * v5119)
  t107 = (v5132 >> 0x3c)
  t108 = (v5141 >> 0x20)
  t109 = (v5143 >> (zext<64>(extract<7:0>(v5134)) & 0x3f))
  t110 = (v5110 * v5070)
  t111 = (v5150 ^ v5128)
  t112 = (v5161 * v5119)
  t113 = (v5157 ^ v5168)
  t114 = (v5179 ^ v5181)
  t115 = (v5183 * v5181)
  t116 = (v5194 >> 0x3c)
  t117 = (v5203 >> 0x20)
  t118 = (v5205 >> (zext<64>(extract<7:0>(v5196)) & 0x3f))
  t119 = (v5219 ^ v5172)
  t120 = (v5212 ^ v5190)
  t121 = (v5228 * v5181)
  t122 = (v5235 ^ v5168)
  t123 = (v5246 ^ v5239)
  t124 = (v5248 | v5221)
  t125 = (v5262 ^ v5277)
  t126 = (v5279 * v5277)
  t127 = (v5290 >> 0x3c)
  t128 = (v5299 >> 0x20)
  t129 = (v5301 >> (zext<64>(extract<7:0>(v5292)) & 0x3f))
  t130 = (v5308 ^ v5286)
  t131 = (v5315 * v5277)
  t132 = (v5322 ^ v5168)
  t133 = (v5333 ^ v5326)
  t134 = (v5353 - v5066)
  t135 = (v5335 | v5255)
  t136 = concat(0x0, ((v5387 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v5393)
  t138 = (v5414 ^ v5416)
  t139 = (v5418 * v5416)
  t140 = (v5429 >> 0x3c)
  t141 = (v5438 >> 0x20)
  t142 = (v5440 >> (zext<64>(extract<7:0>(v5431)) & 0x3f))
  t143 = (v5447 ^ v5425)
  t144 = (v5454 * v5416)
  t145 = (v5461 ^ v5168)
  t146 = (v5483 - v5066)
  t147 = (v5485 - v5380)
  t148 = (v5525 + v5504)
  t149 = (v5527 * v5401)
  t150 = (v5512 + v5796)
  t151 = (v5822 + v5066)
  t152 = (v5832 - v5824)
  t153 = (v6024 - v5066)
  t154 = (v6026 - v5380)
  t155 = (v6034 - v5796)
  t156 = (v6058 + v6050)
  t157 = (v5824 + v5915)
  t158 = (v6084 + v6076)
  t159 = (v5928 - v5930)
  t160 = (v6141 - v6134)
  t161 = (v6170 + v6149)
  t162 = (v6340 + v5008)
  t163 = (v6352 | v6354)
  t164 = (v6405 | v6356)
  t165 = (v6412 | v6374)
  t166 = (v6342 * v6374)
  t167 = (v6484 * v6374)
  t168 = (v6509 | v6472)
  t169 = (v6518 * v6172)
  t170 = (v6535 - v6520)
  t171 = (v6551 + v6543)
  t172 = (v6511 * v6571)
  t173 = (v6569 + v6579)
  t174 = (v6591 - v6583)
  t175 = (v6579 + v6614)
  t176 = (v6571 - v6618)
  t177 = (v6645 + v6437)
  t178 = (v6666 - v6647)
  t179 = (v6668 * v6350)
  t180 = (v6437 + v6678)
  t181 = (v6690 - v6682)
  t182 = (v6017 - v6682)
  t183 = (v6733 + v6725)
  t184 = (v6474 - v6496)
  t185 = (v6757 + v6749)
  t186 = (v6749 - v6767)
  t187 = (v6790 + v6782)
  t188 = (v6792 * v6676)
  t189 = (v6782 - v6802)
  t190 = (v6825 + v6817)
  t191 = (v6858 + v6850)
  t192 = (v6870 * v6800)
  t193 = -(v6583)
  t194 = (v6876 - v6872)
  t195 = (v6884 - v6614)
  t196 = (v6637 - v6872)
  t197 = (v6963 - v6965)
  t198 = (v6975 + v6967)
  t199 = (v6985 | v6356)
  t200 = (v6977 * v6987)
  t201 = (v7000 - v6994)
  t202 = (v7016 + v7008)
  t203 = (v7026 - v7028)
  t204 = (v7038 + v7030)
  t205 = (v7040 * v6987)
  t206 = (v7054 - v7048)
  t207 = (v7070 + v7062)
  t208 = (v7094 * v6987)
  t209 = (v7108 - v7102)
  t210 = (v7126 + v7124)
  t211 = (v7155 - v7157)
  t212 = (v7159 - v6745)
  t213 = (v7167 * v7148)
  t214 = (v7192 + v7157)
  t215 = (v7200 + v6745)
  t216 = (v7218 + v7216)
  t217 = (v7220 + v7175)
  t218 = (v6994 + v6202)
  t219 = (v7270 + v7262)
  t220 = (v7048 + v6242)
  t221 = (v7307 + v7299)
  t222 = (v7336 + v6583)
  t223 = (v7338 + v6872)
  t224 = (v7102 + v6282)
  t225 = (v7389 + v7381)
  t226 = zext<?>(v7418)
  t227 = (v7421 - v7419)
  t228 = (v7431 * v7423)
  t229 = (v7433 + v7419)
  t230 = (v6678 + v6647)
  t231 = (v7472 + v7464)
  t232 = (v7503 + v5465)
  t233 = (v7544 + v6492)
  t234 = (v7552 + v6767)
  t235 = (v7560 + v6802)
  t236 = (v7592 + v7584)
  t237 = (v7594 + v6111)
  t238 = extract<63:56>(v2048)
  t239 = extract<55:48>(v2048)
  t240 = extract<47:40>(v2048)
  t241 = extract<39:32>(v2048)
  t242 = extract<31:24>(v2048)
  t243 = extract<23:16>(v2048)
  t244 = extract<15:8>(v2048)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2058)
  t260 = extract<55:48>(v2058)
  t261 = extract<47:40>(v2058)
  t262 = extract<39:32>(v2058)
  t263 = extract<31:24>(v2058)
  t264 = extract<23:16>(v2058)
  t265 = extract<15:8>(v2058)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2057)
  t295 = extract<55:48>(v2057)
  t296 = extract<47:40>(v2057)
  t297 = extract<39:32>(v2057)
  t298 = extract<31:24>(v2057)
  t299 = extract<23:16>(v2057)
  t300 = extract<15:8>(v2057)
  t301 = extract<63:56>(v2403)
  t302 = extract<55:48>(v2403)
  t303 = extract<47:40>(v2403)
  t304 = extract<39:32>(v2403)
  t305 = extract<31:24>(v2403)
  t306 = extract<23:16>(v2403)
  t307 = extract<15:8>(v2403)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = extract<31:0>(v3434)
  t323 = (v3453 & 0x1fffff)
  t324 = extract<31:0>(v3553)
  t325 = -(v3535)
  t326 = (v3578 + extract<31:0>(v3597))
  t327 = extract<31:0>(v3597)
  t328 = (v3623 & 0x1fffff)
  t329 = extract<63:56>(v3748)
  t330 = extract<55:48>(v3748)
  t331 = extract<47:40>(v3748)
  t332 = extract<39:32>(v3748)
  t333 = extract<31:24>(v3748)
  t334 = extract<23:16>(v3748)
  t335 = extract<15:8>(v3748)
  t336 = extract<31:0>(v3748)
  t337 = -(v3730)
  t338 = (extract<31:0>(v3553) + v3632)
  t339 = (v3815 & 0x1fffff)
  t340 = extract<31:0>(v3838)
  t341 = (v3840 & v3632)
  t342 = (v3843 | extract<31:0>(v3806))
  t343 = (v3782 + v3851)
  t344 = (v3935 & 0x1fffff)
  t345 = (0x1fffff & v3935)
  t346 = extract<31:0>(v3994)
  t347 = -(v3946)
  t348 = (v3851 + extract<31:0>(v3748))
  t349 = (v4070 & 0x1fffff)
  t350 = (((((v4084 == 1) ? 0x1 : 0x0) & ((((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0) | (((v3836 == 1) ? 0x1 : 0x0) & v3812))) | (((~(v4048) & ~(v4052)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3994))
  t351 = zext<?>(v4179)
  t352 = extract<63:56>(v4193)
  t353 = extract<55:48>(v4193)
  t354 = extract<47:40>(v4193)
  t355 = extract<39:32>(v4193)
  t356 = extract<31:24>(v4193)
  t357 = extract<23:16>(v4193)
  t358 = extract<15:8>(v4193)
  t359 = extract<63:56>(v4486)
  t360 = extract<55:48>(v4486)
  t361 = extract<47:40>(v4486)
  t362 = extract<39:32>(v4486)
  t363 = extract<31:24>(v4486)
  t364 = extract<23:16>(v4486)
  t365 = extract<15:8>(v4486)
  t366 = (v4913 - v4920)
  t367 = (0x1 & ((v4849 == 1) ? 0x1 : 0x0))
  t368 = zext<?>(v4934)
  t369 = (extract<31:0>(v4932) & v4935)
  t370 = extract<63:56>(v4939)
  t371 = extract<55:48>(v4939)
  t372 = extract<47:40>(v4939)
  t373 = extract<39:32>(v4939)
  t374 = extract<31:24>(v4938)
  t375 = extract<23:16>(v4938)
  t376 = extract<15:8>(v4938)
  t377 = extract<63:56>(v5008)
  t378 = extract<55:48>(v5008)
  t379 = extract<47:40>(v5008)
  t380 = extract<39:32>(v5008)
  t381 = extract<31:24>(v5008)
  t382 = extract<23:16>(v5008)
  t383 = extract<15:8>(v5008)
  t384 = extract<63:56>(v5068)
  t385 = extract<55:48>(v5068)
  t386 = extract<47:40>(v5068)
  t387 = extract<39:32>(v5068)
  t388 = extract<31:24>(v5068)
  t389 = extract<23:16>(v5068)
  t390 = extract<15:8>(v5068)
  t391 = (extract<31:0>(v5391) & 0x1)
  t392 = extract<63:56>(v5394)
  t393 = extract<55:48>(v5394)
  t394 = extract<47:40>(v5394)
  t395 = extract<39:32>(v5394)
  t396 = extract<31:24>(v5393)
  t397 = extract<23:16>(v5393)
  t398 = extract<15:8>(v5393)
  t399 = extract<63:56>(v5465)
  t400 = extract<55:48>(v5465)
  t401 = extract<47:40>(v5465)
  t402 = extract<39:32>(v5465)
  t403 = extract<31:24>(v5465)
  t404 = extract<23:16>(v5465)
  t405 = extract<15:8>(v5465)
  t406 = extract<63:56>(v5066)
  t407 = extract<55:48>(v5066)
  t408 = extract<47:40>(v5066)
  t409 = extract<39:32>(v5066)
  t410 = extract<31:24>(v5066)
  t411 = extract<23:16>(v5066)
  t412 = extract<15:8>(v5066)
  t413 = extract<63:56>(v5380)
  t414 = extract<55:48>(v5380)
  t415 = extract<47:40>(v5380)
  t416 = extract<39:32>(v5380)
  t417 = extract<31:24>(v5380)
  t418 = extract<23:16>(v5380)
  t419 = extract<15:8>(v5380)
  t420 = extract<63:56>(v5796)
  t421 = extract<55:48>(v5796)
  t422 = extract<47:40>(v5796)
  t423 = extract<39:32>(v5796)
  t424 = extract<31:24>(v5796)
  t425 = extract<23:16>(v5796)
  t426 = extract<15:8>(v5796)
  t427 = extract<63:56>(v5943)
  t428 = extract<55:48>(v5943)
  t429 = extract<47:40>(v5943)
  t430 = extract<39:32>(v5943)
  t431 = extract<31:24>(v5943)
  t432 = extract<23:16>(v5943)
  t433 = extract<15:8>(v5943)
  t434 = extract<63:56>(v5969)
  t435 = extract<55:48>(v5969)
  t436 = extract<47:40>(v5969)
  t437 = extract<39:32>(v5969)
  t438 = extract<31:24>(v5969)
  t439 = extract<23:16>(v5969)
  t440 = extract<15:8>(v5969)
  t441 = extract<63:56>(v5986)
  t442 = extract<55:48>(v5986)
  t443 = extract<47:40>(v5986)
  t444 = extract<39:32>(v5986)
  t445 = extract<31:24>(v5986)
  t446 = extract<23:16>(v5986)
  t447 = extract<15:8>(v5986)
  t448 = extract<63:56>(v6111)
  t449 = extract<55:48>(v6111)
  t450 = extract<47:40>(v6111)
  t451 = extract<39:32>(v6111)
  t452 = extract<31:24>(v6111)
  t453 = extract<23:16>(v6111)
  t454 = extract<15:8>(v6111)
  t455 = extract<63:56>(v6172)
  t456 = extract<55:48>(v6172)
  t457 = extract<47:40>(v6172)
  t458 = extract<39:32>(v6172)
  t459 = extract<31:24>(v6172)
  t460 = extract<23:16>(v6172)
  t461 = extract<15:8>(v6172)
  t462 = extract<63:56>(v6356)
  t463 = extract<55:48>(v6356)
  t464 = extract<47:40>(v6356)
  t465 = extract<39:32>(v6356)
  t466 = extract<31:24>(v6356)
  t467 = extract<23:16>(v6356)
  t468 = extract<15:8>(v6356)
  t469 = extract<63:56>(v6376)
  t470 = extract<55:48>(v6376)
  t471 = extract<47:40>(v6376)
  t472 = extract<39:32>(v6376)
  t473 = extract<63:56>(v6419)
  t474 = extract<55:48>(v6419)
  t475 = extract<47:40>(v6419)
  t476 = extract<39:32>(v6419)
  t477 = extract<31:24>(v6419)
  t478 = extract<23:16>(v6419)
  t479 = extract<15:8>(v6419)
  t480 = extract<63:56>(v6492)
  t481 = extract<55:48>(v6492)
  t482 = extract<47:40>(v6492)
  t483 = extract<39:32>(v6492)
  t484 = extract<31:24>(v6492)
  t485 = extract<23:16>(v6492)
  t486 = extract<15:8>(v6492)
  t487 = extract<63:56>(v6520)
  t488 = extract<55:48>(v6520)
  t489 = extract<47:40>(v6520)
  t490 = extract<39:32>(v6520)
  t491 = extract<31:24>(v6520)
  t492 = extract<23:16>(v6520)
  t493 = extract<15:8>(v6520)
  t494 = extract<63:56>(v6583)
  t495 = extract<55:48>(v6583)
  t496 = extract<47:40>(v6583)
  t497 = extract<39:32>(v6583)
  t498 = extract<31:24>(v6583)
  t499 = extract<23:16>(v6583)
  t500 = extract<15:8>(v6583)
  t501 = extract<63:56>(v6614)
  t502 = extract<55:48>(v6614)
  t503 = extract<47:40>(v6614)
  t504 = extract<39:32>(v6614)
  t505 = extract<31:24>(v6614)
  t506 = extract<23:16>(v6614)
  t507 = extract<15:8>(v6614)
  t508 = extract<63:56>(v6647)
  t509 = extract<55:48>(v6647)
  t510 = extract<47:40>(v6647)
  t511 = extract<39:32>(v6647)
  t512 = extract<31:24>(v6647)
  t513 = extract<23:16>(v6647)
  t514 = extract<15:8>(v6647)
  t515 = extract<63:56>(v6767)
  t516 = extract<55:48>(v6767)
  t517 = extract<47:40>(v6767)
  t518 = extract<39:32>(v6767)
  t519 = extract<31:24>(v6767)
  t520 = extract<23:16>(v6767)
  t521 = extract<15:8>(v6767)
  t522 = extract<63:56>(v6802)
  t523 = extract<55:48>(v6802)
  t524 = extract<47:40>(v6802)
  t525 = extract<39:32>(v6802)
  t526 = extract<31:24>(v6802)
  t527 = extract<23:16>(v6802)
  t528 = extract<15:8>(v6802)
  t529 = extract<63:56>(v7175)
  t530 = extract<55:48>(v7175)
  t531 = extract<47:40>(v7175)
  t532 = extract<39:32>(v7175)
  t533 = extract<31:24>(v7175)
  t534 = extract<23:16>(v7175)
  t535 = extract<15:8>(v7175)
  t536 = extract<63:56>(v7238)
  t537 = extract<55:48>(v7238)
  t538 = extract<47:40>(v7238)
  t539 = extract<39:32>(v7238)
  t540 = extract<31:24>(v7238)
  t541 = extract<23:16>(v7238)
  t542 = extract<15:8>(v7238)
  t543 = extract<63:56>(v7228)
  t544 = extract<55:48>(v7228)
  t545 = extract<47:40>(v7228)
  t546 = extract<39:32>(v7228)
  t547 = extract<31:24>(v7228)
  t548 = extract<23:16>(v7228)
  t549 = extract<15:8>(v7228)
  t550 = extract<63:56>(v7280)
  t551 = extract<55:48>(v7280)
  t552 = extract<47:40>(v7280)
  t553 = extract<39:32>(v7280)
  t554 = extract<31:24>(v7280)
  t555 = extract<23:16>(v7280)
  t556 = extract<15:8>(v7280)
  t557 = extract<63:56>(v7317)
  t558 = extract<55:48>(v7317)
  t559 = extract<47:40>(v7317)
  t560 = extract<39:32>(v7317)
  t561 = extract<31:24>(v7317)
  t562 = extract<23:16>(v7317)
  t563 = extract<15:8>(v7317)
  t564 = extract<63:56>(v7362)
  t565 = extract<55:48>(v7362)
  t566 = extract<47:40>(v7362)
  t567 = extract<39:32>(v7362)
  t568 = extract<31:24>(v7362)
  t569 = extract<23:16>(v7362)
  t570 = extract<15:8>(v7362)
  t571 = extract<63:56>(v7399)
  t572 = extract<55:48>(v7399)
  t573 = extract<47:40>(v7399)
  t574 = extract<39:32>(v7399)
  t575 = extract<31:24>(v7399)
  t576 = extract<23:16>(v7399)
  t577 = extract<15:8>(v7399)
  t578 = extract<31:0>(v5068)
  t579 = extract<63:56>(v7437)
  t580 = extract<55:48>(v7437)
  t581 = extract<47:40>(v7437)
  t582 = extract<39:32>(v7437)
  t583 = extract<31:24>(v7437)
  t584 = extract<23:16>(v7437)
  t585 = extract<15:8>(v7437)
  t586 = extract<63:56>(v7482)
  t587 = extract<55:48>(v7482)
  t588 = extract<47:40>(v7482)
  t589 = extract<39:32>(v7482)
  t590 = extract<31:24>(v7482)
  t591 = extract<23:16>(v7482)
  t592 = extract<15:8>(v7482)
  t593 = extract<63:56>(v7511)
  t594 = extract<55:48>(v7511)
  t595 = extract<47:40>(v7511)
  t596 = extract<39:32>(v7511)
  t597 = extract<31:24>(v7511)
  t598 = extract<23:16>(v7511)
  t599 = extract<15:8>(v7511)
  t600 = extract<7:0>(v7670)
  t601 = (0x2 * extract<7:0>(v7670))
  t602 = (0x3 * extract<7:0>(v7670))
  t603 = (0x4 * extract<7:0>(v7670))
  t604 = (0x5 * extract<7:0>(v7670))
  t605 = (0x6 * extract<7:0>(v7670))
  t606 = (0x7 * extract<7:0>(v7670))
  t607 = (0x8 * extract<7:0>(v7670))
  t608 = (0x9 * extract<7:0>(v7670))
  t609 = (0xa * extract<7:0>(v7670))
  t610 = (0xb * extract<7:0>(v7670))
  t611 = (0xc * extract<7:0>(v7670))
  t612 = (0xd * extract<7:0>(v7670))
  t613 = (0xe * extract<7:0>(v7670))
  t614 = (0xf * extract<7:0>(v7670))
  t615 = (0x10 * extract<7:0>(v7670))
  t616 = (0x11 * extract<7:0>(v7670))
  t617 = (0x12 * extract<7:0>(v7670))
  t618 = (0x13 * extract<7:0>(v7670))
  t619 = (0x14 * extract<7:0>(v7670))
  t620 = (0x15 * extract<7:0>(v7670))
  t621 = (0x16 * extract<7:0>(v7670))
  t622 = (0x17 * extract<7:0>(v7670))
  t623 = (0x18 * extract<7:0>(v7670))
  t624 = (0x19 * extract<7:0>(v7670))
  t625 = (0x1a * extract<7:0>(v7670))
  t626 = (0x1b * extract<7:0>(v7670))
  t627 = (0x1c * extract<7:0>(v7670))
  t628 = (0x1d * extract<7:0>(v7670))
  t629 = (0x1e * extract<7:0>(v7670))
  t630 = (0x1f * extract<7:0>(v7670))
  t631 = (0x20 * extract<7:0>(v7670))
  t632 = (0x21 * extract<7:0>(v7670))
  t633 = (0x22 * extract<7:0>(v7670))
  t634 = (0x23 * extract<7:0>(v7670))
  t635 = (0x24 * extract<7:0>(v7670))
  t636 = (0x25 * extract<7:0>(v7670))
  t637 = (0x26 * extract<7:0>(v7670))
  t638 = (0x27 * extract<7:0>(v7670))
  t639 = (0x28 * extract<7:0>(v7670))
  t640 = (0x29 * extract<7:0>(v7670))
  t641 = (0x2a * extract<7:0>(v7670))
  t642 = (0x2b * extract<7:0>(v7670))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419b8098: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a58c94: mov rbp, rsp
    rbp = v2770;

    // 0x140a58c9e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140a58ca6: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140a58cae: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140a58cf2: mov rsi, rdx
    rsi = v2865;

    // 0x140a58d13: mov rdx, rcx
    rdx = v2900;

    // 0x140a58d16: imul rdx, rsi
    rdx = v2908;

    // 0x140a58d2d: mov r11, rdi
    r11 = v2931;

    // 0x140a58d54: imul rdi, r11
    rdi = v2973;

    // 0x140a58d83: add r10, rcx
    r10 = v3051;

    // 0x140a58d97: mov rsi, r8
    rsi = v2794;

    // 0x140a58d9a: mov r9, r8
    r9 = v2794;

    // 0x140a58dab: mov rax, rsi
    rax = v3091;

    // 0x140a58db1: mov r8, rax
    r8 = v3102;

    // 0x140a58dc6: mov rax, rcx
    rax = v3080;

    // 0x140a58dcc: add rax, r8
    rax = v3107;

    // 0x140a58dd9: lea rdi, [rax + rcx]
    rdi = v3138;

    // 0x140a58dec: add r8, r8
    r8 = v3152;

    // 0x140a58def: mov rsi, rdi
    rsi = v3140;

    // 0x140a58df2: sub rdi, r8
    rdi = v3140;

    // 0x140a58df5: mov r8, rax
    r8 = v3130;

    // 0x140a58e35: mov r10, rdx
    r10 = v3272;

    // 0x140a58e42: mov rcx, r8
    rcx = v3246;

    // 0x140a58e4e: mov rsi, rax
    rsi = v3299;

    // 0x140a58e51: mov rcx, rdx
    rcx = v3300;

    // 0x140a58e5b: mov rax, r9
    rax = v3089;

    // 0x140a58e5e: mov rdi, r9
    rdi = v3089;

    // 0x140a58e70: mov r9, rax
    r9 = v3359;

    // 0x140a58e73: mov r10, rdx
    r10 = v3360;

    // 0x140a58e76: mov rdx, r8
    rdx = v3246;

    // 0x140a58e7d: mov rax, rdi
    rax = v3328;

    // 0x140a58e83: mov r15, rdx
    r15 = v3380;

    // 0x140a58e86: mov rdx, rax
    rdx = v3379;

    // 0x140a58e89: add rdx, r9
    rdx = v3364;

    // 0x140a58e98: add rdx, rsi
    rdx = v3304;

    // 0x140a58e9e: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x140a58eac: lea r11d, [rdx + rbx]
    r11 = t1;

    // 0x140a58eb0: mov eax, r11d
    rax = t1;

    // 0x140a58eb3: sub r11d, ecx
    r11 = t1;

    // 0x140a58eb6: mov rcx, rbx
    rcx = v3434;

    // 0x140a58eb9: shr rcx, 0x14
    rcx = t2;

    // 0x140a58ec4: mov r12, rdx
    r12 = v3418;

    // 0x140a58ed4: mov r14, rcx
    r14 = v3504;

    // 0x140a58ee4: and eax, edi
    rax = t3;

    // 0x140a58ee6: and r11d, edi
    r11 = t4;

    // 0x140a58ee9: mov rcx, rbx
    rcx = v3434;

    // 0x140a58eec: shr rcx, 0x15
    rcx = t5;

    // 0x140a58ef0: mov r8, rdx
    r8 = v3418;

    // 0x140a58efd: add r8d, ecx
    r8 = t6;

    // 0x140a58f07: seta sil
    rsi = t7;

    // 0x140a58f19: add r8d, esi
    r8 = t8;

    // 0x140a58f1c: mov r13d, esi
    r13 = t9;

    // 0x140a58f1f: mov esi, r8d
    rsi = t8;

    // 0x140a58f22: sub r8d, r12d
    r8 = t8;

    // 0x140a58f25: sub r8d, r9d
    r8 = t8;

    // 0x140a58f28: mov r9d, r8d
    r9 = t8;

    // 0x140a58f2b: shl r8, 0x15
    r8 = t10;

    // 0x140a58f2f: or r11, r8
    r11 = t11;

    // 0x140a58f39: mov rax, rdx
    rax = v3418;

    // 0x140a58f43: mov r8, rbx
    r8 = v3434;

    // 0x140a58f46: shr r8, 0x29
    r8 = t12;

    // 0x140a58f4a: mov r14, rdx
    r14 = v3418;

    // 0x140a58f58: and esi, edi
    rsi = t13;

    // 0x140a58f5a: and r9d, edi
    r9 = t14;

    // 0x140a58f5d: mov r8, rbx
    r8 = v3434;

    // 0x140a58f60: shr r8, 0x2a
    r8 = t15;

    // 0x140a58f72: add eax, r8d
    rax = t16;

    // 0x140a58f7b: seta r8b
    r8 = t17;

    // 0x140a58f83: add ecx, r13d
    rcx = t18;

    // 0x140a58f8f: sete r14b
    r14 = t19;

    // 0x140a58f93: mov ecx, r14d
    rcx = t20;

    // 0x140a58f96: and ecx, r13d
    rcx = t21;

    // 0x140a58f99: or ecx, r8d
    rcx = t22;

    // 0x140a58fc7: and r12, r11
    r12 = t23;

    // 0x140a58fd3: add eax, ecx
    rax = t24;

    // 0x140a58fd5: mov r9d, eax
    r9 = t24;

    // 0x140a58fd8: and r9d, edi
    r9 = t25;

    // 0x140a58fdb: sub eax, dword ptr [rbp - 8]
    rax = t24;

    // 0x140a58fde: sub eax, r11d
    rax = t24;

    // 0x140a58fe1: and edi, eax
    rdi = t26;

    // 0x140a58fe3: shl rax, 0x2a
    rax = t27;

    // 0x140a58fe7: or r12, rax
    r12 = t28;

    // 0x140a58fea: mov rax, rbx
    rax = v3434;

    // 0x140a58fed: shr rax, 0x3f
    rax = t29;

    // 0x140a58ff1: mov r10, qword ptr [rbp - 0x30]
    r10 = v3504;

    // 0x140a58ffa: xor eax, r10d
    rax = t30;

    // 0x140a59002: shr rbx, 0x3e
    rbx = t31;

    // 0x140a59009: xor ebx, eax
    rbx = t30;

    // 0x140a5900f: seta al
    rax = t32;

    // 0x140a59012: and r14b, byte ptr [rbp - 0x10]
    r14 = t33;

    // 0x140a59016: or r8b, r14b
    r8 = t34;

    // 0x140a59019: add ecx, dword ptr [rbp - 0x70]
    rcx = t35;

    // 0x140a59022: sete cl
    rcx = t36;

    // 0x140a59025: and cl, r8b
    rcx = t37;

    // 0x140a59028: or cl, al
    rcx = t38;

    // 0x140a5902a: xor cl, bl
    rcx = t39;

    // 0x140a5902f: seta al
    rax = t40;

    // 0x140a5904f: xor dl, cl
    rdx = t41;

    // 0x140a59051: movzx eax, dl
    rax = t42;

    // 0x140a59054: shl rax, 0x3f
    rax = t43;

    // 0x140a59058: btr r12, 0x3f
    r12 = t44;

    // 0x140a5905d: or r12, rax
    r12 = t45;

    // 0x140a5906e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3089;

    // 0x140a59072: mov rsi, r9
    rsi = v4213;

    // 0x140a59075: xor rsi, rax
    rsi = v4211;

    // 0x140a5907c: mov rcx, rsi
    rcx = v4224;

    // 0x140a59083: mov rdx, rsi
    rdx = v4224;

    // 0x140a59097: mov r8, r9
    r8 = v4213;

    // 0x140a5909a: mov r10, r9
    r10 = v4213;

    // 0x140a5909d: xor r8, rdi
    r8 = v4253;

    // 0x140a590a4: mov rcx, r8
    rcx = v4266;

    // 0x140a590ab: mov r9, r8
    r9 = v4266;

    // 0x140a590dd: mov rdi, r10
    rdi = v4257;

    // 0x140a590e0: xor rdi, rsi
    rdi = v4334;

    // 0x140a590e7: mov rcx, rdi
    rcx = v4345;

    // 0x140a590ee: mov r8, rdi
    r8 = v4345;

    // 0x140a59119: mov r8, r10
    r8 = v4257;

    // 0x140a5911c: xor r8, rsi
    r8 = v4401;

    // 0x140a59123: mov rcx, r8
    rcx = v4412;

    // 0x140a5912a: mov r9, r8
    r9 = v4412;

    // 0x140a5914b: mov r8, r12
    r8 = v4193;

    // 0x140a5914e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3308;

    // 0x140a59152: sub r8, rsi
    r8 = t46;

    // 0x140a59155: mov r12, qword ptr [rbp - 0x40]
    r12 = v2931;

    // 0x140a59159: imul r8, r12
    r8 = v4472;

    // 0x140a5915d: add r8, rsi
    r8 = t47;

    // 0x140a59177: mov r8, r10
    r8 = v4257;

    // 0x140a5917a: xor r8, rdi
    r8 = v4521;

    // 0x140a59181: mov rcx, r8
    rcx = v4532;

    // 0x140a59188: mov r9, r8
    r9 = v4532;

    // 0x140a591b3: mov r11, rcx
    r11 = v4593;

    // 0x140a591ba: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2673;

    // 0x140a591c1: mov rdx, qword ptr [r14 + 0x158]
    rdx = v2059;

    // 0x140a591d2: mov r8, rdx
    r8 = v4615;

    // 0x140a591d5: xor r8, rdi
    r8 = t48;

    // 0x140a591d8: imul r8, rdi
    r8 = t49;

    // 0x140a591dc: mov rcx, r8
    rcx = v4628;

    // 0x140a591df: shr rcx, 0x3c
    rcx = t50;

    // 0x140a591e3: mov rsi, r8
    rsi = v4628;

    // 0x140a591e6: shr rsi, 0x20
    rsi = t51;

    // 0x140a591ea: shr rsi, cl
    rsi = t52;

    // 0x140a591ed: xor rsi, r8
    rsi = t53;

    // 0x140a591fa: mov r10, rdx
    r10 = v4615;

    // 0x140a591fd: xor r10, r9
    r10 = t54;

    // 0x140a59200: imul r10, r9
    r10 = t55;

    // 0x140a59204: mov rcx, r10
    rcx = v4675;

    // 0x140a59207: shr rcx, 0x3c
    rcx = t56;

    // 0x140a5920b: mov r8, r10
    r8 = v4675;

    // 0x140a5920e: shr r8, 0x20
    r8 = t57;

    // 0x140a59212: shr r8, cl
    r8 = t58;

    // 0x140a59215: imul rsi, rdi
    rsi = t59;

    // 0x140a59219: xor r8, r10
    r8 = t60;

    // 0x140a5921c: imul r8, r9
    r8 = t61;

    // 0x140a59220: xor r8, rsi
    r8 = t62;

    // 0x140a5922d: mov r9, rdx
    r9 = v4615;

    // 0x140a59230: xor r9, rdi
    r9 = t63;

    // 0x140a59233: imul r9, rdi
    r9 = t64;

    // 0x140a59237: mov rcx, r9
    rcx = v4737;

    // 0x140a5923a: shr rcx, 0x3c
    rcx = t65;

    // 0x140a5923e: mov r10, r9
    r10 = v4737;

    // 0x140a59241: shr r10, 0x20
    r10 = t66;

    // 0x140a59245: shr r10, cl
    r10 = t67;

    // 0x140a59252: xor rcx, r8
    rcx = t68;

    // 0x140a59255: xor r10, r9
    r10 = t69;

    // 0x140a59258: imul r10, rdi
    r10 = t70;

    // 0x140a5925c: xor r10, rsi
    r10 = t71;

    // 0x140a59269: xor rdi, r10
    rdi = t72;

    // 0x140a59270: mov r15, qword ptr [rbp - 0x58]
    r15 = v2796;

    // 0x140a59277: mov r11, qword ptr [rbp - 0x60]
    r11 = v2865;

    // 0x140a5928f: sub r8, rax
    r8 = v4830;

    // 0x140a59292: imul r8, r9
    r8 = v4832;

    // 0x140a59296: or rdi, rcx
    rdi = t73;

    // 0x140a59299: sete bl
    rbx = t74;

    // 0x140a592a6: mov r9, rdx
    r9 = v4615;

    // 0x140a592a9: xor r9, rdi
    r9 = t75;

    // 0x140a592ac: imul r9, rdi
    r9 = t76;

    // 0x140a592b0: mov rcx, r9
    rcx = v4864;

    // 0x140a592b3: shr rcx, 0x3c
    rcx = t77;

    // 0x140a592b7: mov r10, r9
    r10 = v4864;

    // 0x140a592ba: shr r10, 0x20
    r10 = t78;

    // 0x140a592be: shr r10, cl
    r10 = t79;

    // 0x140a592c1: xor r10, r9
    r10 = t80;

    // 0x140a592c4: imul r10, rdi
    r10 = t81;

    // 0x140a592c8: mov rdi, r11
    rdi = v4810;

    // 0x140a592cb: and dil, bl
    rdi = t82;

    // 0x140a592ce: xor r10, rsi
    r10 = t83;

    // 0x140a592e4: sete r9b
    r9 = t84;

    // 0x140a592e8: movzx ecx, dil
    rcx = t85;

    // 0x140a592ec: and r9d, ecx
    r9 = t86;

    // 0x140a592ef: mov r10, r9
    r10 = v4939;

    // 0x140a59303: xor rdx, r9
    rdx = t87;

    // 0x140a59306: imul rdx, r9
    rdx = t88;

    // 0x140a5930a: mov rcx, rdx
    rcx = v4968;

    // 0x140a5930d: shr rcx, 0x3c
    rcx = t89;

    // 0x140a59311: mov rdi, rdx
    rdi = v4968;

    // 0x140a59314: shr rdi, 0x20
    rdi = t90;

    // 0x140a59318: shr rdi, cl
    rdi = t91;

    // 0x140a5931b: xor rdi, rdx
    rdi = t92;

    // 0x140a5931e: imul rdi, r9
    rdi = t93;

    // 0x140a59322: xor rdi, rsi
    rdi = t94;

    // 0x140a5932c: add r8, rax
    r8 = v4840;

    // 0x140a5932f: mov rcx, rdi
    rcx = v5008;

    // 0x140a59332: sub rcx, r8
    rcx = t95;

    // 0x140a5933f: add rax, rcx
    rax = t96;

    // 0x140a59342: imul rax, r10
    rax = t97;

    // 0x140a59346: add rax, r8
    rax = t98;

    // 0x140a59349: mov rdi, rax
    rdi = v5058;

    // 0x140a5934c: mov rax, qword ptr [r14 + 0x88]
    rax = v2058;

    // 0x140a5935d: mov rsi, rax
    rsi = v5068;

    // 0x140a59360: xor rsi, r8
    rsi = t99;

    // 0x140a59363: imul rsi, r8
    rsi = t100;

    // 0x140a59367: mov rcx, rsi
    rcx = v5081;

    // 0x140a5936a: shr rcx, 0x3c
    rcx = t101;

    // 0x140a5936e: mov rdx, rsi
    rdx = v5081;

    // 0x140a59371: shr rdx, 0x20
    rdx = t102;

    // 0x140a59375: shr rdx, cl
    rdx = t103;

    // 0x140a59378: xor rdx, rsi
    rdx = t104;

    // 0x140a5937b: mov r9, rax
    r9 = v5068;

    // 0x140a59388: xor r9, r10
    r9 = t105;

    // 0x140a5938b: imul r9, r10
    r9 = t106;

    // 0x140a5938f: mov rcx, r9
    rcx = v5128;

    // 0x140a59392: shr rcx, 0x3c
    rcx = t107;

    // 0x140a59396: mov rsi, r9
    rsi = v5128;

    // 0x140a59399: shr rsi, 0x20
    rsi = t108;

    // 0x140a5939d: shr rsi, cl
    rsi = t109;

    // 0x140a593a0: imul rdx, r8
    rdx = t110;

    // 0x140a593a4: xor rsi, r9
    rsi = t111;

    // 0x140a593a7: imul rsi, r10
    rsi = t112;

    // 0x140a593ab: xor rdx, rsi
    rdx = t113;

    // 0x140a593ae: mov r8, rax
    r8 = v5068;

    // 0x140a593bb: xor r8, r9
    r8 = t114;

    // 0x140a593be: imul r8, r9
    r8 = t115;

    // 0x140a593c2: mov rcx, r8
    rcx = v5190;

    // 0x140a593c5: shr rcx, 0x3c
    rcx = t116;

    // 0x140a593c9: mov r10, r8
    r10 = v5190;

    // 0x140a593cc: shr r10, 0x20
    r10 = t117;

    // 0x140a593d0: shr r10, cl
    r10 = t118;

    // 0x140a593dd: xor rcx, rdx
    rcx = t119;

    // 0x140a593e0: xor r10, r8
    r10 = t120;

    // 0x140a593e3: imul r10, r9
    r10 = t121;

    // 0x140a593e7: xor r10, rsi
    r10 = t122;

    // 0x140a593f4: xor r8, r10
    r8 = t123;

    // 0x140a593f7: or r8, rcx
    r8 = t124;

    // 0x140a593fa: mov rdx, rax
    rdx = v5068;

    // 0x140a593fd: mov r11, rax
    r11 = v5068;

    // 0x140a5940e: xor rdx, r9
    rdx = t125;

    // 0x140a59411: imul rdx, r9
    rdx = t126;

    // 0x140a59415: mov rcx, rdx
    rcx = v5286;

    // 0x140a59418: shr rcx, 0x3c
    rcx = t127;

    // 0x140a5941c: mov r10, rdx
    r10 = v5286;

    // 0x140a5941f: shr r10, 0x20
    r10 = t128;

    // 0x140a59423: shr r10, cl
    r10 = t129;

    // 0x140a59426: xor r10, rdx
    r10 = t130;

    // 0x140a59429: imul r10, r9
    r10 = t131;

    // 0x140a5942d: xor r10, rsi
    r10 = t132;

    // 0x140a5943a: xor rcx, r10
    rcx = t133;

    // 0x140a5943d: mov rax, r12
    rax = v4480;

    // 0x140a5944f: sub r9, rdi
    r9 = t134;

    // 0x140a5945c: imul r9, rdx
    r9 = v5355;

    // 0x140a59460: mov r10, r9
    r10 = v5376;

    // 0x140a59463: or rcx, r8
    rcx = t135;

    // 0x140a5946b: sete cl
    rcx = t136;

    // 0x140a5946e: and ecx, eax
    rcx = t137;

    // 0x140a59470: mov rdx, rcx
    rdx = v5394;

    // 0x140a59477: mov r8, r11
    r8 = v5264;

    // 0x140a59484: xor r8, r9
    r8 = t138;

    // 0x140a59487: imul r8, r9
    r8 = t139;

    // 0x140a5948b: mov rcx, r8
    rcx = v5425;

    // 0x140a5948e: shr rcx, 0x3c
    rcx = t140;

    // 0x140a59492: mov rax, r8
    rax = v5425;

    // 0x140a59495: shr rax, 0x20
    rax = t141;

    // 0x140a59499: shr rax, cl
    rax = t142;

    // 0x140a5949c: xor rax, r8
    rax = t143;

    // 0x140a5949f: imul rax, r9
    rax = t144;

    // 0x140a594a3: xor rax, rsi
    rax = t145;

    // 0x140a594ad: mov rcx, rax
    rcx = v5465;

    // 0x140a594b0: sub rcx, rdi
    rcx = t146;

    // 0x140a594b7: sub rcx, r10
    rcx = t147;

    // 0x140a594ba: mov r12, r10
    r12 = v5380;

    // 0x140a594cb: add rsi, rcx
    rsi = t148;

    // 0x140a594d8: mov rax, qword ptr [rbp - 0x48]
    rax = v3246;

    // 0x140a594dc: mov r8, rax
    r8 = v5537;

    // 0x140a594e6: mov rcx, r8
    rcx = v5548;

    // 0x140a594ed: mov r9, r8
    r9 = v5548;

    // 0x140a59504: mov rbx, rax
    rbx = v5537;

    // 0x140a5950e: mov rcx, rbx
    rcx = v5595;

    // 0x140a59515: mov r8, rbx
    r8 = v5595;

    // 0x140a59537: mov r11, rax
    r11 = v5537;

    // 0x140a59541: mov rcx, r11
    rcx = v5657;

    // 0x140a59548: mov rbx, r11
    rbx = v5657;

    // 0x140a59583: mov r10, rax
    r10 = v5537;

    // 0x140a5958d: mov rcx, r10
    rcx = v5740;

    // 0x140a59594: mov rbx, r10
    rbx = v5740;

    // 0x140a595b5: imul rsi, rdx
    rsi = t149;

    // 0x140a595bd: mov r13, qword ptr [rbp - 0x38]
    r13 = v3002;

    // 0x140a595c7: lea r9, [r12 + rsi]
    r9 = t150;

    // 0x140a595cb: add r9, rdi
    r9 = t151;

    // 0x140a595d8: sub r10, r9
    r10 = t152;

    // 0x140a59600: mov rcx, rax
    rcx = v5884;

    // 0x140a59607: mov r12, rax
    r12 = v5884;

    // 0x140a59611: mov rbx, r14
    rbx = v4613;

    // 0x140a59614: mov rdx, qword ptr [r14]
    rdx = v2710;

    // 0x140a5961b: mov rcx, qword ptr [r14 + 8]
    rcx = v2048;

    // 0x140a5961f: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2390;

    // 0x140a5962a: mov r14, qword ptr [r14 + 0xe8]
    r14 = v2051;

    // 0x140a59646: mov r14, qword ptr [rbx + 0x170]
    r14 = v2049;

    // 0x140a5965e: mov r15, qword ptr [rbp - 0x50]
    r15 = v3059;

    // 0x140a59662: mov r14, qword ptr [rbp - 8]
    r14 = v4486;

    // 0x140a59677: mov r8, r12
    r8 = v6017;

    // 0x140a5967a: sub r8, qword ptr [rbp - 0x80]
    r8 = t153;

    // 0x140a5967e: sub r8, qword ptr [rbp - 0x20]
    r8 = t154;

    // 0x140a59682: sub r8, qword ptr [rbp - 0x10]
    r8 = t155;

    // 0x140a59686: sub r8, r10
    r8 = v6042;

    // 0x140a59693: add rax, r8
    rax = t156;

    // 0x140a59696: add r9, rdx
    r9 = t157;

    // 0x140a59699: add r9, r10
    r9 = v6068;

    // 0x140a596a6: add rdx, r9
    rdx = t158;

    // 0x140a596ad: mov r8, rdi
    r8 = v5999;

    // 0x140a596b7: add rdx, rax
    rdx = v6086;

    // 0x140a596c8: mov rax, qword ptr [rbp - 0x58]
    rax = v2796;

    // 0x140a596cf: sub rcx, rsi
    rcx = t159;

    // 0x140a596d2: sub rcx, rdx
    rcx = t160;

    // 0x140a596d5: mov r10, rdx
    r10 = v6134;

    // 0x140a596e9: add rdx, rcx
    rdx = t161;

    // 0x140a59771: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2824;

    // 0x140a59778: or rsi, rax
    rsi = v6324;

    // 0x140a59785: add rdx, qword ptr [rbp - 0x90]
    rdx = t162;

    // 0x140a5978c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5394;

    // 0x140a59790: mov rbx, rdi
    rbx = v6350;

    // 0x140a59793: mov r11, qword ptr [rbp - 0x88]
    r11 = v5363;

    // 0x140a5979a: or rbx, r11
    rbx = t163;

    // 0x140a597a4: mov r9, qword ptr [rbp - 0x98]
    r9 = v4939;

    // 0x140a597ab: or rsi, r9
    rsi = v6374;

    // 0x140a597b5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4812;

    // 0x140a597bc: mov rax, rsi
    rax = v6394;

    // 0x140a597bf: or rax, qword ptr [rbp - 0x28]
    rax = v6396;

    // 0x140a597c3: or rax, r8
    rax = v6398;

    // 0x140a597c6: or rax, rbx
    rax = t164;

    // 0x140a597c9: or rax, r9
    rax = t165;

    // 0x140a597d0: imul rdx, r9
    rdx = t166;

    // 0x140a597ed: add rbx, rax
    rbx = v6447;

    // 0x140a597f0: imul rbx, rsi
    rbx = v6449;

    // 0x140a597fb: mov r8, rsi
    r8 = v6394;

    // 0x140a5980e: imul rsi, r9
    rsi = t167;

    // 0x140a59812: mov r15, rsi
    r15 = v6492;

    // 0x140a5981c: mov rsi, r9
    rsi = v6374;

    // 0x140a5981f: or rsi, r8
    rsi = t168;

    // 0x140a59822: mov r8, rsi
    r8 = v6511;

    // 0x140a59825: imul r8, qword ptr [rbp - 8]
    r8 = t169;

    // 0x140a59834: sub rcx, r8
    rcx = t170;

    // 0x140a59841: add r13, rcx
    r13 = t171;

    // 0x140a5984e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3089;

    // 0x140a59856: mov r14, qword ptr [rbp - 0x78]
    r14 = v3308;

    // 0x140a5985d: imul rsi, rbx
    rsi = t172;

    // 0x140a59861: add r14, rsi
    r14 = t173;

    // 0x140a59864: mov r9, qword ptr [rbp - 0x18]
    r9 = v4193;

    // 0x140a59868: sub r9, r14
    r9 = t174;

    // 0x140a5986f: mov rcx, r11
    rcx = v6354;

    // 0x140a59872: imul r9, r11
    r9 = v6593;

    // 0x140a59876: add rsi, r9
    rsi = t175;

    // 0x140a5987d: sub rbx, rsi
    rbx = t176;

    // 0x140a59880: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5915;

    // 0x140a59884: add rsi, rdx
    rsi = t177;

    // 0x140a59895: sub r11, rsi
    r11 = t178;

    // 0x140a59898: mov rsi, rdi
    rsi = v6350;

    // 0x140a5989b: imul r11, rdi
    r11 = t179;

    // 0x140a5989f: add rdx, r11
    rdx = t180;

    // 0x140a598ac: sub r8, rdx
    r8 = t181;

    // 0x140a598af: sub r12, rdx
    r12 = t182;

    // 0x140a598b2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5842;

    // 0x140a598c1: sub r12, r8
    r12 = v6700;

    // 0x140a598ce: add rdi, r12
    rdi = t183;

    // 0x140a598d1: mov r8, rdi
    r8 = v6735;

    // 0x140a598d4: imul r13, rcx
    r13 = v6553;

    // 0x140a598d8: sub rax, r15
    rax = t184;

    // 0x140a598e5: add rdi, rax
    rdi = t185;

    // 0x140a598e8: imul rdi, rcx
    rdi = v6759;

    // 0x140a598f3: sub rax, rdi
    rax = t186;

    // 0x140a59900: add rdi, rax
    rdi = t187;

    // 0x140a59903: mov rcx, rsi
    rcx = v6676;

    // 0x140a59906: imul rdi, rsi
    rdi = t188;

    // 0x140a59911: sub rax, rdi
    rax = t189;

    // 0x140a5991e: add rsi, rax
    rsi = t190;

    // 0x140a5992c: sub rax, rsi
    rax = v6817;

    // 0x140a59939: add rsi, rax
    rsi = t191;

    // 0x140a5993c: mov rdi, rsi
    rdi = v6860;

    // 0x140a5993f: mov r15, rbx
    r15 = v6637;

    // 0x140a59942: imul r15, rcx
    r15 = t192;

    // 0x140a59946: sub r10, r14
    r10 = t193;

    // 0x140a59949: sub r10, r15
    r10 = t194;

    // 0x140a5994c: sub r10, r9
    r10 = t195;

    // 0x140a59953: sub rbx, r15
    rbx = t196;

    // 0x140a59956: sub rbx, r10
    rbx = v6904;

    // 0x140a59959: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5999;

    // 0x140a5997a: or rsi, rdx
    rsi = v6708;

    // 0x140a5997d: mov rax, qword ptr [rbp - 0x60]
    rax = v5068;

    // 0x140a59981: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6202;

    // 0x140a59985: sub rax, rcx
    rax = t197;

    // 0x140a59992: add r8, rax
    r8 = t198;

    // 0x140a59995: mov r14, qword ptr [rbp - 0xa8]
    r14 = v6376;

    // 0x140a5999c: or r14, qword ptr [rbp - 0xf0]
    r14 = t199;

    // 0x140a599a3: imul r8, r14
    r8 = t200;

    // 0x140a599a7: mov rax, qword ptr [rbp - 0x80]
    rax = v6222;

    // 0x140a599ae: sub rax, r8
    rax = t201;

    // 0x140a599bb: add r9, rax
    r9 = t202;

    // 0x140a599be: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5943;

    // 0x140a599c5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6242;

    // 0x140a599c9: sub rcx, rdx
    rcx = t203;

    // 0x140a599d6: add rax, rcx
    rax = t204;

    // 0x140a599d9: imul rax, r14
    rax = t205;

    // 0x140a599dd: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6262;

    // 0x140a599e7: sub rcx, rax
    rcx = t206;

    // 0x140a599f4: add rdi, rcx
    rdi = t207;

    // 0x140a599f7: mov r12, qword ptr [rbp - 0x110]
    r12 = v5956;

    // 0x140a599fe: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6282;

    // 0x140a59a12: imul rcx, r14
    rcx = t208;

    // 0x140a59a16: mov r14, qword ptr [rbp - 0xf8]
    r14 = v6302;

    // 0x140a59a20: sub r14, rcx
    r14 = t209;

    // 0x140a59a23: mov rdx, r14
    rdx = v7116;

    // 0x140a59a30: add r14, rdx
    r14 = t210;

    // 0x140a59a3f: or rsi, qword ptr [rbp - 0x30]
    rsi = v5394;

    // 0x140a59a43: mov r12, qword ptr [rbp - 8]
    r12 = v6172;

    // 0x140a59a47: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6520;

    // 0x140a59a4e: sub r12, rdx
    r12 = t211;

    // 0x140a59a51: sub r12, r13
    r12 = t212;

    // 0x140a59a54: imul r12, rsi
    r12 = t213;

    // 0x140a59a5c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6134;

    // 0x140a59a67: add rsi, rdx
    rsi = t214;

    // 0x140a59a6a: add rsi, r13
    rsi = t215;

    // 0x140a59a6d: mov r12, rsi
    r12 = v7208;

    // 0x140a59a7a: add rsi, r12
    rsi = t216;

    // 0x140a59a7d: add rsi, qword ptr [rbp - 8]
    rsi = t217;

    // 0x140a59a81: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x140a59a88: mov r12, qword ptr [rbp - 0x50]
    r12 = v6111;

    // 0x140a59a94: add r8, qword ptr [rbp - 0x38]
    r8 = t218;

    // 0x140a59aa2: add rsi, r8
    rsi = t219;

    // 0x140a59aa5: add rsi, r9
    rsi = v7272;

    // 0x140a59aaf: add rax, qword ptr [rbp - 0x10]
    rax = t220;

    // 0x140a59abd: add rdx, rax
    rdx = t221;

    // 0x140a59ac0: add rdx, rdi
    rdx = v7309;

    // 0x140a59aca: mov rax, qword ptr [rbp - 0x18]
    rax = v6614;

    // 0x140a59ace: add rax, qword ptr [rbp - 0x78]
    rax = t222;

    // 0x140a59ad2: add rax, r15
    rax = t223;

    // 0x140a59ad5: add rax, r10
    rax = v7346;

    // 0x140a59ad8: add rax, rbx
    rax = v7354;

    // 0x140a59ae2: add rcx, qword ptr [rbp - 0x20]
    rcx = t224;

    // 0x140a59af0: add rax, rcx
    rax = t225;

    // 0x140a59af3: add rax, r14
    rax = v7391;

    // 0x140a59afd: mov eax, dword ptr [rbp - 0x60]
    rax = t226;

    // 0x140a59b00: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5969;

    // 0x140a59b07: sub rcx, rax
    rcx = t227;

    // 0x140a59b0a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6419;

    // 0x140a59b0e: imul rdx, rcx
    rdx = t228;

    // 0x140a59b12: add rdx, rax
    rdx = t229;

    // 0x140a59b1c: add r11, qword ptr [rbp - 0x68]
    r11 = t230;

    // 0x140a59b20: add r11, qword ptr [rbp - 0xd8]
    r11 = v7456;

    // 0x140a59b31: add rax, r11
    rax = t231;

    // 0x140a59b34: add rax, qword ptr [rbp - 0xb8]
    rax = v7474;

    // 0x140a59b50: add rax, qword ptr [rbp - 0x120]
    rax = t232;

    // 0x140a59b6d: add rax, qword ptr [rbp - 0x40]
    rax = v5930;

    // 0x140a59b78: add rax, qword ptr [rbp - 0xe0]
    rax = t233;

    // 0x140a59b7f: add rax, qword ptr [rbp - 0xa0]
    rax = t234;

    // 0x140a59b86: add rax, qword ptr [rbp - 0x98]
    rax = t235;

    // 0x140a59b8d: add rax, qword ptr [rbp - 0x88]
    rax = v7568;

    // 0x140a59b94: add rax, qword ptr [rbp - 0xc0]
    rax = v7576;

    // 0x140a59ba5: add rcx, rax
    rcx = t236;

    // 0x140a59ba8: add rcx, qword ptr [rbp - 0x50]
    rcx = t237;

    // 0x140a59bac: mov r12, r13
    r12 = v7236;

    // 0x140a59bb6: pop rbp
    rbp = v2057;

    // 0x1403e7074: mov rsp, r12
    rsp = v7610;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7228;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v7280;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7317;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7362;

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
    r10 = v7399;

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
    rdx = v7437;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e7084: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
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
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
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
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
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
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint8_t*)0x7fff001fef2f = t273;
    *(uint8_t*)0x7fff001fef2e = t274;
    *(uint8_t*)0x7fff001fef2d = t275;
    *(uint8_t*)0x7fff001fef2c = t276;
    *(uint8_t*)0x7fff001fef2b = t277;
    *(uint8_t*)0x7fff001fef2a = t278;
    *(uint8_t*)0x7fff001fef29 = t279;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t280;
    *(uint8_t*)0x7fff001fef3e = t281;
    *(uint8_t*)0x7fff001fef3d = t282;
    *(uint8_t*)0x7fff001fef3c = t283;
    *(uint8_t*)0x7fff001fef3b = t284;
    *(uint8_t*)0x7fff001fef3a = t285;
    *(uint8_t*)0x7fff001fef39 = t286;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t287;
    *(uint8_t*)0x7fff001fef46 = t288;
    *(uint8_t*)0x7fff001fef45 = t289;
    *(uint8_t*)0x7fff001fef44 = t290;
    *(uint8_t*)0x7fff001fef43 = t291;
    *(uint8_t*)0x7fff001fef42 = t292;
    *(uint8_t*)0x7fff001fef41 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef97 = t301;
    *(uint8_t*)0x7fff001fef96 = t302;
    *(uint8_t*)0x7fff001fef95 = t303;
    *(uint8_t*)0x7fff001fef94 = t304;
    *(uint8_t*)0x7fff001fef93 = t305;
    *(uint8_t*)0x7fff001fef92 = t306;
    *(uint8_t*)0x7fff001fef91 = t307;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t308;
    *(uint8_t*)0x7fff001fef9e = t309;
    *(uint8_t*)0x7fff001fef9d = t310;
    *(uint8_t*)0x7fff001fef9c = t311;
    *(uint8_t*)0x7fff001fef9b = t312;
    *(uint8_t*)0x7fff001fef9a = t313;
    *(uint8_t*)0x7fff001fef99 = t314;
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
    *(uint8_t*)0x7fff001fefb7 = t315;
    *(uint8_t*)0x7fff001fefb6 = t316;
    *(uint8_t*)0x7fff001fefb5 = t317;
    *(uint8_t*)0x7fff001fefb4 = t318;
    *(uint8_t*)0x7fff001fefb3 = t319;
    *(uint8_t*)0x7fff001fefb2 = t320;
    *(uint8_t*)0x7fff001fefb1 = t321;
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

    // 0x1404003d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419b80a9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419b80ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a58c93: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a58ccf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x77ee49670a6e30db;

    // 0x140a58cd5: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v2824;

    // 0x140a58ce8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x77ee49670a6e30dc;

    // 0x140a58ceb: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x140a58cf5: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2865;

    // 0x140a58d26: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x10dec053c0785bc0;

    // 0x140a58d30: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2931;

    // 0x140a58d65: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xe0f8bde817d9042c;

    // 0x140a58d6c: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3002;

    // 0x140a58d86: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3059;

    // 0x140a58e18: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a58e26: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a58e57: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3308;

    // 0x140a58e61: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3089;

    // 0x140a58e69: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3246;

    // 0x140a58eac: lea r11d, [rdx + rbx]
    *(bytes<0>*)<sym> = t322;

    // 0x140a58ebd: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140a58ed7: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3504;

    // 0x140a58ee4: and eax, edi
    *(bytes<0>*)<sym> = t323;

    // 0x140a58ee6: and r11d, edi
    *(bytes<0>*)<sym> = t323;

    // 0x140a58efd: add r8d, ecx
    *(bytes<0>*)<sym> = t324;

    // 0x140a58f00: cmp esi, eax
    *(bytes<0>*)<sym> = t325;

    // 0x140a58f0e: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a58f15: mov dword ptr [rbp - 0x18], r9d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140a58f19: add r8d, esi
    *(bytes<0>*)<sym> = t326;

    // 0x140a58f1c: mov r13d, esi
    *(bytes<0>*)<sym> = t327;

    // 0x140a58f54: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3712;

    // 0x140a58f58: and esi, edi
    *(bytes<0>*)<sym> = t328;

    // 0x140a58f5a: and r9d, edi
    *(bytes<0>*)<sym> = t328;

    // 0x140a58f64: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t329;
    *(uint8_t*)0x7fff001fedc6 = t330;
    *(uint8_t*)0x7fff001fedc5 = t331;
    *(uint8_t*)0x7fff001fedc4 = t332;
    *(uint8_t*)0x7fff001fedc3 = t333;
    *(uint8_t*)0x7fff001fedc2 = t334;
    *(uint8_t*)0x7fff001fedc1 = t335;
    *(uint64_t*)0x7fff001fedc0 = v3748;

    // 0x140a58f6e: mov dword ptr [rbp - 0x28], r14d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140a58f72: add eax, r8d
    *(bytes<0>*)<sym> = t336;

    // 0x140a58f78: cmp r10d, esi
    *(bytes<0>*)<sym> = t337;

    // 0x140a58f7f: mov dword ptr [rbp - 0x10], r13d
    *(uint32_t*)0x7fff001fee20 = v3632;

    // 0x140a58f83: add ecx, r13d
    *(bytes<0>*)<sym> = t338;

    // 0x140a58f89: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t339;

    // 0x140a58f93: mov ecx, r14d
    *(bytes<0>*)<sym> = t340;

    // 0x140a58f96: and ecx, r13d
    *(bytes<0>*)<sym> = t341;

    // 0x140a58f99: or ecx, r8d
    *(bytes<0>*)<sym> = t342;

    // 0x140a58f9f: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a58fb2: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a58fd3: add eax, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x140a58fd8: and r9d, edi
    *(bytes<0>*)<sym> = t344;

    // 0x140a58fe1: and edi, eax
    *(bytes<0>*)<sym> = t345;

    // 0x140a58ffa: xor eax, r10d
    *(bytes<0>*)<sym> = t346;

    // 0x140a5900b: cmp dword ptr [rbp - 0x28], r9d
    *(bytes<0>*)<sym> = t347;

    // 0x140a59019: add ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t348;

    // 0x140a5901c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t349;

    // 0x140a5902c: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a59040: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a59051: movzx eax, dl
    *(bytes<0>*)<sym> = t350;
    *(bytes<0>*)<sym> = t351;

    // 0x140a59060: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t352;
    *(uint8_t*)0x7fff001fee1e = t353;
    *(uint8_t*)0x7fff001fee1d = t354;
    *(uint8_t*)0x7fff001fee1c = t355;
    *(uint8_t*)0x7fff001fee1b = t356;
    *(uint8_t*)0x7fff001fee1a = t357;
    *(uint8_t*)0x7fff001fee19 = t358;
    *(uint64_t*)0x7fff001fee18 = v4193;

    // 0x140a59160: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t359;
    *(uint8_t*)0x7fff001fee2e = t360;
    *(uint8_t*)0x7fff001fee2d = t361;
    *(uint8_t*)0x7fff001fee2c = t362;
    *(uint8_t*)0x7fff001fee2b = t363;
    *(uint8_t*)0x7fff001fee2a = t364;
    *(uint8_t*)0x7fff001fee29 = t365;
    *(uint64_t*)0x7fff001fee28 = v4486;

    // 0x140a591a6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x47137c312ddd5490;

    // 0x140a591b6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4593;

    // 0x140a5927e: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v4812;

    // 0x140a592db: cmp r10, rcx
    *(bytes<0>*)<sym> = t366;

    // 0x140a592e8: movzx ecx, dil
    *(bytes<0>*)<sym> = t367;
    *(bytes<0>*)<sym> = t368;

    // 0x140a592ec: and r9d, ecx
    *(bytes<0>*)<sym> = t369;

    // 0x140a592f2: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t370;
    *(uint8_t*)0x7fff001fed9e = t371;
    *(uint8_t*)0x7fff001fed9d = t372;
    *(uint8_t*)0x7fff001fed9c = t373;
    *(uint8_t*)0x7fff001fed9b = t374;
    *(uint8_t*)0x7fff001fed9a = t375;
    *(uint8_t*)0x7fff001fed99 = t376;
    *(uint64_t*)0x7fff001fed98 = v4939;

    // 0x140a59325: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t377;
    *(uint8_t*)0x7fff001feda6 = t378;
    *(uint8_t*)0x7fff001feda5 = t379;
    *(uint8_t*)0x7fff001feda4 = t380;
    *(uint8_t*)0x7fff001feda3 = t381;
    *(uint8_t*)0x7fff001feda2 = t382;
    *(uint8_t*)0x7fff001feda1 = t383;
    *(uint64_t*)0x7fff001feda0 = v5008;

    // 0x140a59400: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t384;
    *(uint8_t*)0x7fff001fedd6 = t385;
    *(uint8_t*)0x7fff001fedd5 = t386;
    *(uint8_t*)0x7fff001fedd4 = t387;
    *(uint8_t*)0x7fff001fedd3 = t388;
    *(uint8_t*)0x7fff001fedd2 = t389;
    *(uint8_t*)0x7fff001fedd1 = t390;
    *(uint64_t*)0x7fff001fedd0 = v5068;

    // 0x140a59455: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5363;

    // 0x140a5946e: and ecx, eax
    *(bytes<0>*)<sym> = t391;

    // 0x140a59473: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t392;
    *(uint8_t*)0x7fff001fee06 = t393;
    *(uint8_t*)0x7fff001fee05 = t394;
    *(uint8_t*)0x7fff001fee04 = t395;
    *(uint8_t*)0x7fff001fee03 = t396;
    *(uint8_t*)0x7fff001fee02 = t397;
    *(uint8_t*)0x7fff001fee01 = t398;
    *(uint64_t*)0x7fff001fee00 = v5394;

    // 0x140a594a6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t399;
    *(uint8_t*)0x7fff001fed16 = t400;
    *(uint8_t*)0x7fff001fed15 = t401;
    *(uint8_t*)0x7fff001fed14 = t402;
    *(uint8_t*)0x7fff001fed13 = t403;
    *(uint8_t*)0x7fff001fed12 = t404;
    *(uint8_t*)0x7fff001fed11 = t405;
    *(uint64_t*)0x7fff001fed10 = v5465;

    // 0x140a594b3: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t406;
    *(uint8_t*)0x7fff001fedb6 = t407;
    *(uint8_t*)0x7fff001fedb5 = t408;
    *(uint8_t*)0x7fff001fedb4 = t409;
    *(uint8_t*)0x7fff001fedb3 = t410;
    *(uint8_t*)0x7fff001fedb2 = t411;
    *(uint8_t*)0x7fff001fedb1 = t412;
    *(uint64_t*)0x7fff001fedb0 = v5066;

    // 0x140a594bd: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t413;
    *(uint8_t*)0x7fff001fee16 = t414;
    *(uint8_t*)0x7fff001fee15 = t415;
    *(uint8_t*)0x7fff001fee14 = t416;
    *(uint8_t*)0x7fff001fee13 = t417;
    *(uint8_t*)0x7fff001fee12 = t418;
    *(uint8_t*)0x7fff001fee11 = t419;
    *(uint64_t*)0x7fff001fee10 = v5380;

    // 0x140a595b9: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t420;
    *(uint8_t*)0x7fff001fee26 = t421;
    *(uint8_t*)0x7fff001fee25 = t422;
    *(uint8_t*)0x7fff001fee24 = t423;
    *(uint8_t*)0x7fff001fee23 = t424;
    *(uint8_t*)0x7fff001fee22 = t425;
    *(uint8_t*)0x7fff001fee21 = t426;
    *(uint64_t*)0x7fff001fee20 = v5796;

    // 0x140a595de: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5842;

    // 0x140a59617: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xd0;
    *(uint8_t*)0x7fff001fedee = 0xfc;
    *(uint8_t*)0x7fff001feded = 0x67;
    *(uint8_t*)0x7fff001fedec = 0x72;
    *(uint8_t*)0x7fff001fedeb = 0x84;
    *(uint8_t*)0x7fff001fedea = 0x20;
    *(uint8_t*)0x7fff001fede9 = 0x29;
    *(uint64_t*)0x7fff001fede8 = v5915;

    // 0x140a59626: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v5930;

    // 0x140a59631: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t427;
    *(uint8_t*)0x7fff001fed2e = t428;
    *(uint8_t*)0x7fff001fed2d = t429;
    *(uint8_t*)0x7fff001fed2c = t430;
    *(uint8_t*)0x7fff001fed2b = t431;
    *(uint8_t*)0x7fff001fed2a = t432;
    *(uint8_t*)0x7fff001fed29 = t433;
    *(uint64_t*)0x7fff001fed28 = v5943;

    // 0x140a5963f: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5956;

    // 0x140a5964d: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t434;
    *(uint8_t*)0x7fff001fed1e = t435;
    *(uint8_t*)0x7fff001fed1d = t436;
    *(uint8_t*)0x7fff001fed1c = t437;
    *(uint8_t*)0x7fff001fed1b = t438;
    *(uint8_t*)0x7fff001fed1a = t439;
    *(uint8_t*)0x7fff001fed19 = t440;
    *(uint64_t*)0x7fff001fed18 = v5969;

    // 0x140a59666: mov qword ptr [rbx + r15], r14
    *(uint8_t*)0x7fff001ff00f = t441;
    *(uint8_t*)0x7fff001ff00e = t442;
    *(uint8_t*)0x7fff001ff00d = t443;
    *(uint8_t*)0x7fff001ff00c = t444;
    *(uint8_t*)0x7fff001ff00b = t445;
    *(uint8_t*)0x7fff001ff00a = t446;
    *(uint8_t*)0x7fff001ff009 = t447;
    *(uint64_t*)0x7fff001ff008 = v5986;

    // 0x140a596b0: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5999;

    // 0x140a596ba: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t448;
    *(uint8_t*)0x7fff001fede6 = t449;
    *(uint8_t*)0x7fff001fede5 = t450;
    *(uint8_t*)0x7fff001fede4 = t451;
    *(uint8_t*)0x7fff001fede3 = t452;
    *(uint8_t*)0x7fff001fede2 = t453;
    *(uint8_t*)0x7fff001fede1 = t454;
    *(uint64_t*)0x7fff001fede0 = v6111;

    // 0x140a596d8: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xa7;
    *(uint8_t*)0x7fff001fed66 = 0x2b;
    *(uint8_t*)0x7fff001fed65 = 0xbb;
    *(uint8_t*)0x7fff001fed64 = 0x35;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0xcd;
    *(uint8_t*)0x7fff001fed61 = 0xe3;
    *(uint64_t*)0x7fff001fed60 = v6134;

    // 0x140a596ec: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t455;
    *(uint8_t*)0x7fff001fee2e = t456;
    *(uint8_t*)0x7fff001fee2d = t457;
    *(uint8_t*)0x7fff001fee2c = t458;
    *(uint8_t*)0x7fff001fee2b = t459;
    *(uint8_t*)0x7fff001fee2a = t460;
    *(uint8_t*)0x7fff001fee29 = t461;
    *(uint64_t*)0x7fff001fee28 = v6172;

    // 0x140a5970a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x4f;
    *(uint8_t*)0x7fff001fedfe = 0xc8;
    *(uint8_t*)0x7fff001fedfd = 0x52;
    *(uint8_t*)0x7fff001fedfc = 0x85;
    *(uint8_t*)0x7fff001fedfb = 0x3a;
    *(uint8_t*)0x7fff001fedfa = 0x13;
    *(uint8_t*)0x7fff001fedf9 = 0xf6;
    *(uint64_t*)0x7fff001fedf8 = v6202;

    // 0x140a5971b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xd4;
    *(uint8_t*)0x7fff001fedb6 = 0xa6;
    *(uint8_t*)0x7fff001fedb5 = 0x54;
    *(uint8_t*)0x7fff001fedb4 = 0xda;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0x51;
    *(uint8_t*)0x7fff001fedb1 = 0xcb;
    *(uint64_t*)0x7fff001fedb0 = v6222;

    // 0x140a5972c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xae;
    *(uint8_t*)0x7fff001fee26 = 0x26;
    *(uint8_t*)0x7fff001fee25 = 0xe6;
    *(uint8_t*)0x7fff001fee24 = 0xf6;
    *(uint8_t*)0x7fff001fee23 = 0x49;
    *(uint8_t*)0x7fff001fee22 = 0x8;
    *(uint8_t*)0x7fff001fee21 = 0xf8;
    *(uint64_t*)0x7fff001fee20 = v6242;

    // 0x140a5973d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x89;
    *(uint8_t*)0x7fff001fed36 = 0xc6;
    *(uint8_t*)0x7fff001fed35 = 0xda;
    *(uint8_t*)0x7fff001fed34 = 0x96;
    *(uint8_t*)0x7fff001fed33 = 0x9e;
    *(uint8_t*)0x7fff001fed32 = 0xe1;
    *(uint8_t*)0x7fff001fed31 = 0x76;
    *(uint64_t*)0x7fff001fed30 = v6262;

    // 0x140a59751: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x3;
    *(uint8_t*)0x7fff001fee16 = 0x72;
    *(uint8_t*)0x7fff001fee15 = 0x5d;
    *(uint8_t*)0x7fff001fee14 = 0x7d;
    *(uint8_t*)0x7fff001fee13 = 0x2a;
    *(uint8_t*)0x7fff001fee12 = 0xf;
    *(uint8_t*)0x7fff001fee11 = 0x7;
    *(uint64_t*)0x7fff001fee10 = v6282;

    // 0x140a59762: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xa;
    *(uint8_t*)0x7fff001fed3e = 0x24;
    *(uint8_t*)0x7fff001fed3d = 0x13;
    *(uint8_t*)0x7fff001fed3c = 0x67;
    *(uint8_t*)0x7fff001fed3b = 0xb3;
    *(uint8_t*)0x7fff001fed3a = 0x75;
    *(uint8_t*)0x7fff001fed39 = 0x67;
    *(uint64_t*)0x7fff001fed38 = v6302;

    // 0x140a5979d: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t462;
    *(uint8_t*)0x7fff001fed46 = t463;
    *(uint8_t*)0x7fff001fed45 = t464;
    *(uint8_t*)0x7fff001fed44 = t465;
    *(uint8_t*)0x7fff001fed43 = t466;
    *(uint8_t*)0x7fff001fed42 = t467;
    *(uint8_t*)0x7fff001fed41 = t468;
    *(uint64_t*)0x7fff001fed40 = v6356;

    // 0x140a597ae: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t469;
    *(uint8_t*)0x7fff001fed8e = t470;
    *(uint8_t*)0x7fff001fed8d = t471;
    *(uint8_t*)0x7fff001fed8c = t472;
    *(uint8_t*)0x7fff001fed8b = t374;
    *(uint8_t*)0x7fff001fed8a = t375;
    *(uint8_t*)0x7fff001fed89 = t376;
    *(uint64_t*)0x7fff001fed88 = v6376;

    // 0x140a597cc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t473;
    *(uint8_t*)0x7fff001fedde = t474;
    *(uint8_t*)0x7fff001feddd = t475;
    *(uint8_t*)0x7fff001feddc = t476;
    *(uint8_t*)0x7fff001feddb = t477;
    *(uint8_t*)0x7fff001fedda = t478;
    *(uint8_t*)0x7fff001fedd9 = t479;
    *(uint64_t*)0x7fff001fedd8 = v6419;

    // 0x140a597f4: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x22;
    *(uint8_t*)0x7fff001feda6 = 0x2c;
    *(uint8_t*)0x7fff001feda5 = 0x2d;
    *(uint8_t*)0x7fff001feda4 = 0x3e;
    *(uint8_t*)0x7fff001feda3 = 0xf0;
    *(uint8_t*)0x7fff001feda2 = 0x43;
    *(uint8_t*)0x7fff001feda1 = 0xd8;
    *(uint64_t*)0x7fff001feda0 = v6457;

    // 0x140a59815: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t480;
    *(uint8_t*)0x7fff001fed56 = t481;
    *(uint8_t*)0x7fff001fed55 = t482;
    *(uint8_t*)0x7fff001fed54 = t483;
    *(uint8_t*)0x7fff001fed53 = t484;
    *(uint8_t*)0x7fff001fed52 = t485;
    *(uint8_t*)0x7fff001fed51 = t486;
    *(uint64_t*)0x7fff001fed50 = v6492;

    // 0x140a5982a: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t487;
    *(uint8_t*)0x7fff001fed6e = t488;
    *(uint8_t*)0x7fff001fed6d = t489;
    *(uint8_t*)0x7fff001fed6c = t490;
    *(uint8_t*)0x7fff001fed6b = t491;
    *(uint8_t*)0x7fff001fed6a = t492;
    *(uint8_t*)0x7fff001fed69 = t493;
    *(uint64_t*)0x7fff001fed68 = v6520;

    // 0x140a5986b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t494;
    *(uint8_t*)0x7fff001fedbe = t495;
    *(uint8_t*)0x7fff001fedbd = t496;
    *(uint8_t*)0x7fff001fedbc = t497;
    *(uint8_t*)0x7fff001fedbb = t498;
    *(uint8_t*)0x7fff001fedba = t499;
    *(uint8_t*)0x7fff001fedb9 = t500;
    *(uint64_t*)0x7fff001fedb8 = v6583;

    // 0x140a59879: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t501;
    *(uint8_t*)0x7fff001fee1e = t502;
    *(uint8_t*)0x7fff001fee1d = t503;
    *(uint8_t*)0x7fff001fee1c = t504;
    *(uint8_t*)0x7fff001fee1b = t505;
    *(uint8_t*)0x7fff001fee1a = t506;
    *(uint8_t*)0x7fff001fee19 = t507;
    *(uint64_t*)0x7fff001fee18 = v6614;

    // 0x140a59887: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t508;
    *(uint8_t*)0x7fff001fedce = t509;
    *(uint8_t*)0x7fff001fedcd = t510;
    *(uint8_t*)0x7fff001fedcc = t511;
    *(uint8_t*)0x7fff001fedcb = t512;
    *(uint8_t*)0x7fff001fedca = t513;
    *(uint8_t*)0x7fff001fedc9 = t514;
    *(uint64_t*)0x7fff001fedc8 = v6647;

    // 0x140a598ba: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6710;

    // 0x140a598ec: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t515;
    *(uint8_t*)0x7fff001fed96 = t516;
    *(uint8_t*)0x7fff001fed95 = t517;
    *(uint8_t*)0x7fff001fed94 = t518;
    *(uint8_t*)0x7fff001fed93 = t519;
    *(uint8_t*)0x7fff001fed92 = t520;
    *(uint8_t*)0x7fff001fed91 = t521;
    *(uint64_t*)0x7fff001fed90 = v6767;

    // 0x140a5990a: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t522;
    *(uint8_t*)0x7fff001fed9e = t523;
    *(uint8_t*)0x7fff001fed9d = t524;
    *(uint8_t*)0x7fff001fed9c = t525;
    *(uint8_t*)0x7fff001fed9b = t526;
    *(uint8_t*)0x7fff001fed9a = t527;
    *(uint8_t*)0x7fff001fed99 = t528;
    *(uint64_t*)0x7fff001fed98 = v6802;

    // 0x140a59925: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6835;

    // 0x140a59968: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6926;

    // 0x140a59973: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6941;

    // 0x140a59a58: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t529;
    *(uint8_t*)0x7fff001fee2e = t530;
    *(uint8_t*)0x7fff001fee2d = t531;
    *(uint8_t*)0x7fff001fee2c = t532;
    *(uint8_t*)0x7fff001fee2b = t533;
    *(uint8_t*)0x7fff001fee2a = t534;
    *(uint8_t*)0x7fff001fee29 = t535;
    *(uint64_t*)0x7fff001fee28 = v7175;

    // 0x140a59a8c: mov qword ptr [r13], r12
    *(uint8_t*)0x7fff001fee47 = t536;
    *(uint8_t*)0x7fff001fee46 = t537;
    *(uint8_t*)0x7fff001fee45 = t538;
    *(uint8_t*)0x7fff001fee44 = t539;
    *(uint8_t*)0x7fff001fee43 = t540;
    *(uint8_t*)0x7fff001fee42 = t541;
    *(uint8_t*)0x7fff001fee41 = t542;
    *(uint64_t*)0x7fff001fee40 = v7238;

    // 0x140a59a90: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t543;
    *(uint8_t*)0x7fff001fee4e = t544;
    *(uint8_t*)0x7fff001fee4d = t545;
    *(uint8_t*)0x7fff001fee4c = t546;
    *(uint8_t*)0x7fff001fee4b = t547;
    *(uint8_t*)0x7fff001fee4a = t548;
    *(uint8_t*)0x7fff001fee49 = t549;
    *(uint64_t*)0x7fff001fee48 = v7228;

    // 0x140a59aa8: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t550;
    *(uint8_t*)0x7fff001feece = t551;
    *(uint8_t*)0x7fff001feecd = t552;
    *(uint8_t*)0x7fff001feecc = t553;
    *(uint8_t*)0x7fff001feecb = t554;
    *(uint8_t*)0x7fff001feeca = t555;
    *(uint8_t*)0x7fff001feec9 = t556;
    *(uint64_t*)0x7fff001feec8 = v7280;

    // 0x140a59ac3: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t557;
    *(uint8_t*)0x7fff001fef2e = t558;
    *(uint8_t*)0x7fff001fef2d = t559;
    *(uint8_t*)0x7fff001fef2c = t560;
    *(uint8_t*)0x7fff001fef2b = t561;
    *(uint8_t*)0x7fff001fef2a = t562;
    *(uint8_t*)0x7fff001fef29 = t563;
    *(uint64_t*)0x7fff001fef28 = v7317;

    // 0x140a59adb: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t564;
    *(uint8_t*)0x7fff001fef36 = t565;
    *(uint8_t*)0x7fff001fef35 = t566;
    *(uint8_t*)0x7fff001fef34 = t567;
    *(uint8_t*)0x7fff001fef33 = t568;
    *(uint8_t*)0x7fff001fef32 = t569;
    *(uint8_t*)0x7fff001fef31 = t570;
    *(uint64_t*)0x7fff001fef30 = v7362;

    // 0x140a59af6: mov qword ptr [r13 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t571;
    *(uint8_t*)0x7fff001fef6e = t572;
    *(uint8_t*)0x7fff001fef6d = t573;
    *(uint8_t*)0x7fff001fef6c = t574;
    *(uint8_t*)0x7fff001fef6b = t575;
    *(uint8_t*)0x7fff001fef6a = t576;
    *(uint8_t*)0x7fff001fef69 = t577;
    *(uint64_t*)0x7fff001fef68 = v7399;

    // 0x140a59afd: mov eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t578;

    // 0x140a59b15: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t579;
    *(uint8_t*)0x7fff001fefb6 = t580;
    *(uint8_t*)0x7fff001fefb5 = t581;
    *(uint8_t*)0x7fff001fefb4 = t582;
    *(uint8_t*)0x7fff001fefb3 = t583;
    *(uint8_t*)0x7fff001fefb2 = t584;
    *(uint8_t*)0x7fff001fefb1 = t585;
    *(uint64_t*)0x7fff001fefb0 = v7437;

    // 0x140a59b3b: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t586;
    *(uint8_t*)0x7fff001fefde = t587;
    *(uint8_t*)0x7fff001fefdd = t588;
    *(uint8_t*)0x7fff001fefdc = t589;
    *(uint8_t*)0x7fff001fefdb = t590;
    *(uint8_t*)0x7fff001fefda = t591;
    *(uint8_t*)0x7fff001fefd9 = t592;
    *(uint64_t*)0x7fff001fefd8 = v7482;

    // 0x140a59b57: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t593;
    *(uint8_t*)0x7fff001fefe6 = t594;
    *(uint8_t*)0x7fff001fefe5 = t595;
    *(uint8_t*)0x7fff001fefe4 = t596;
    *(uint8_t*)0x7fff001fefe3 = t597;
    *(uint8_t*)0x7fff001fefe2 = t598;
    *(uint8_t*)0x7fff001fefe1 = t599;
    *(uint64_t*)0x7fff001fefe0 = v7511;

    // 0x1403e7077: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x70;
    *(uint64_t*)0x7fff001fee38 = 0x1403e707c;

    // 0x1403e7084: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x70;
    *(uint64_t*)0x7fff001feff8 = 0x1403e7088;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;
```

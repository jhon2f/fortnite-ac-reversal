# Devirtualized pseudocode — chain driver_1403db523

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403db523` |
| seed | `0xa9df0084bed79fe2` |
| insns_emulated | `3528` |
| expected_insns | `915` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x152abe79db8fca8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 861 |
| raw mem_writes | 6185 |
| stmts after lifting | 2028 |
| constant-only writes before fold | 1048 |
| constant-only writes after fold  | 1048 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 505 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x152abe79db8e8ba
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x152abe79db8fcaa
```

## CSE common sub-expressions

```
    t1 = (v4096 ^ v4092)
    t2 = (v4098 * v4092)
    t3 = (v4109 >> 0x3c)
    t4 = (v4118 >> 0x20)
    t5 = (v4120 >> (zext<64>(extract<7:0>(v4111)) & 0x3f))
    t6 = (v4136 ^ v4134)
    t7 = (v4138 * v4134)
    t8 = (v4149 >> 0x3c)
    t9 = (v4158 >> 0x20)
   t10 = (v4160 >> (zext<64>(extract<7:0>(v4151)) & 0x3f))
   t11 = (v4127 ^ v4105)
   t12 = (v4174 * v4092)
   t13 = (v4167 ^ v4145)
   t14 = (v4185 * v4134)
   t15 = (v4198 ^ v4196)
   t16 = (v4200 * v4196)
   t17 = (v4211 >> 0x3c)
   t18 = (v4220 >> 0x20)
   t19 = (v4222 >> (zext<64>(extract<7:0>(v4213)) & 0x3f))
   t20 = (v4229 ^ v4207)
   t21 = (v4236 * v4196)
   t22 = (v4243 ^ v4192)
   t23 = (v4256 ^ v4254)
   t24 = (v4258 * v4254)
   t25 = (v4269 >> 0x3c)
   t26 = (v4278 >> 0x20)
   t27 = (v4280 >> (zext<64>(extract<7:0>(v4271)) & 0x3f))
   t28 = (v4294 ^ v4247)
   t29 = (v4287 ^ v4265)
   t30 = (v4303 * v4254)
   t31 = (v4310 ^ v4192)
   t32 = (v4321 ^ v4314)
   t33 = (v4181 ^ v4192)
   t34 = (v4348 + v4330)
   t35 = (v4323 | v4296)
   t36 = concat(0x0, ((v4370 == 1) ? 0x1 : 0x0))
   t37 = (v4376 ^ v4374)
   t38 = (v4378 * v4374)
   t39 = (v4389 >> 0x3c)
   t40 = (v4398 >> 0x20)
   t41 = (v4400 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
   t42 = (v4407 ^ v4385)
   t43 = (v4414 * v4374)
   t44 = (v4421 ^ v4192)
   t45 = concat(0x0, ((v4440 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4446)
   t47 = (v4350 * v4454)
   t48 = (v4682 - v4656)
   t49 = (v4861 - v4868)
   t50 = (v4884 + v4876)
   t51 = (v4902 ^ v4898)
   t52 = (v4904 * v4898)
   t53 = (v4915 >> 0x3c)
   t54 = (v4924 >> 0x20)
   t55 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
   t56 = (v4933 ^ v4911)
   t57 = (v4948 * v4898)
   t58 = (v4961 ^ v4959)
   t59 = (v4963 * v4959)
   t60 = (v4974 >> 0x3c)
   t61 = (v4983 >> 0x20)
   t62 = (v4985 >> (zext<64>(extract<7:0>(v4976)) & 0x3f))
   t63 = (v4992 ^ v4970)
   t64 = (v4999 * v4959)
   t65 = (v5006 ^ v4955)
   t66 = (v5017 ^ v5010)
   t67 = (v5028 ^ v5026)
   t68 = (v5030 * v5026)
   t69 = (v5041 >> 0x3c)
   t70 = (v5050 >> 0x20)
   t71 = (v5052 >> (zext<64>(extract<7:0>(v5043)) & 0x3f))
   t72 = (v5059 ^ v5037)
   t73 = (v5066 * v5026)
   t74 = (v5073 ^ v4955)
   t75 = (v5086 ^ v5084)
   t76 = (v5088 * v5084)
   t77 = (v5099 >> 0x3c)
   t78 = (v5108 >> 0x20)
   t79 = (v5110 >> (zext<64>(extract<7:0>(v5101)) & 0x3f))
   t80 = (v5124 ^ v5077)
   t81 = (v5126 | v5019)
   t82 = (v5117 ^ v5095)
   t83 = (v5140 * v5084)
   t84 = (v5147 ^ v4955)
   t85 = (v5158 ^ v5151)
   t86 = (v5178 - v4940)
   t87 = (v5160 | v5133)
   t88 = concat(0x0, ((v5217 == 1) ? 0x1 : 0x0))
   t89 = (v5223 ^ v5221)
   t90 = (v5225 * v5221)
   t91 = (v5236 >> 0x3c)
   t92 = (v5245 >> 0x20)
   t93 = (v5247 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
   t94 = (v5254 ^ v5232)
   t95 = (v5283 * v5221)
   t96 = (v5290 ^ v4955)
   t97 = (v5312 - v4940)
   t98 = (v5332 ^ v5330)
   t99 = (v5334 * v5330)
  t100 = (v5345 >> 0x3c)
  t101 = (v5354 >> 0x20)
  t102 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
  t103 = (v5370 + v5322)
  t104 = (v5363 ^ v5341)
  t105 = (v5380 * v5330)
  t106 = (v5393 ^ v5391)
  t107 = (v5395 * v5391)
  t108 = (v5406 >> 0x3c)
  t109 = (v5415 >> 0x20)
  t110 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
  t111 = (v5424 ^ v5402)
  t112 = (v5431 * v5391)
  t113 = (v5387 ^ v5438)
  t114 = (v5451 ^ v5449)
  t115 = (v5453 * v5449)
  t116 = (v5464 >> 0x3c)
  t117 = (v5473 >> 0x20)
  t118 = (v5475 >> (zext<64>(extract<7:0>(v5466)) & 0x3f))
  t119 = (v5489 ^ v5442)
  t120 = (v5482 ^ v5460)
  t121 = (v5498 * v5449)
  t122 = (v5505 ^ v5438)
  t123 = (v5518 ^ v5516)
  t124 = (v5520 * v5516)
  t125 = (v5531 >> 0x3c)
  t126 = (v5540 >> 0x20)
  t127 = (v5544 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
  t128 = (v5558 ^ v5509)
  t129 = (v5560 | v5491)
  t130 = (v5551 ^ v5542)
  t131 = (v5574 * v5516)
  t132 = (v5581 ^ v5438)
  t133 = (v5607 ^ v5585)
  t134 = concat(0x0, ((v5621 == 1) ? 0x1 : 0x0))
  t135 = (v5616 | v5567)
  t136 = concat(0x0, ((v5637 == 0) ? 0x1 : 0x0))
  t137 = (v5671 - v5663)
  t138 = (v5695 - v5687)
  t139 = (v4940 + v2954)
  t140 = (v5737 + v5729)
  t141 = (v5774 - v5772)
  t142 = (v5818 * v5776)
  t143 = -(v5772)
  t144 = (v5857 - v5825)
  t145 = (v5776 - v5825)
  t146 = (v5825 + v5772)
  t147 = concat(0x0, ((v5983 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v5987)
  t149 = (v5988 | v5995)
  t150 = (v6015 * v5997)
  t151 = (v6060 * v6062)
  t152 = zext<?>(v6095)
  t153 = zext<?>(v6103)
  t154 = zext<?>(v6118)
  t155 = zext<?>(v6121)
  t156 = zext<?>(v6129)
  t157 = (v6144 >> 0x15)
  t158 = zext<?>(v6153)
  t159 = zext<?>(v6156)
  t160 = zext<?>(v6173)
  t161 = zext<?>(v6176)
  t162 = concat(0x0, (((~(v6210) & ~(v6214)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v6243)
  t164 = (v6244 << 0x15)
  t165 = zext<?>(v6268)
  t166 = zext<?>(v6276)
  t167 = (v6291 >> 0x2a)
  t168 = zext<?>(v6300)
  t169 = zext<?>(v6303)
  t170 = zext<?>(v6318)
  t171 = zext<?>(v6321)
  t172 = concat(0x0, (((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v6410)
  t174 = zext<?>(v6413)
  t175 = zext<?>(v6422)
  t176 = concat(0x0, ((v6443 == 1) ? 0x1 : 0x0))
  t177 = (v6447 & v6261)
  t178 = zext<?>(v6456)
  t179 = zext<?>(v6459)
  t180 = zext<?>(v6467)
  t181 = zext<?>(v6485)
  t182 = zext<?>(v6501)
  t183 = zext<?>(v6510)
  t184 = (v6502 << 0x2a)
  t185 = (v6449 | v6518)
  t186 = (v6093 >> 0x3f)
  t187 = zext<?>(v6548)
  t188 = concat(extract<63:8>(v6549), extract<7:0>(v6532))
  t189 = concat(extract<63:8>(v6558), (extract<7:0>(v6558) ^ extract<7:0>(v6532)))
  t190 = concat(0x0, (extract<7:0>(v6558) ^ extract<7:0>(v6532)))
  t191 = concat(extract<63:8>(v6511), (((~(v6636) & ~(v6640)) == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, (((v6443 == 1) ? 0x1 : 0x0) & v6222))
  t193 = concat(0x0, ((((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0) | (((v6443 == 1) ? 0x1 : 0x0) & v6222)))
  t194 = zext<?>(v6718)
  t195 = zext<?>(v6727)
  t196 = concat(extract<63:8>(v6728), ((v6741 == 1) ? 0x1 : 0x0))
  t197 = concat(extract<63:8>(v6728), (((v6741 == 1) ? 0x1 : 0x0) & ((((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0) | (((v6443 == 1) ? 0x1 : 0x0) & v6222))))
  t198 = concat(extract<63:8>(v6728), ((((v6741 == 1) ? 0x1 : 0x0) & ((((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0) | (((v6443 == 1) ? 0x1 : 0x0) & v6222))) | (((~(v6636) & ~(v6640)) == 1) ? 0x1 : 0x0)))
  t199 = concat(extract<63:8>(v6728), (((((v6741 == 1) ? 0x1 : 0x0) & ((((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0) | (((v6443 == 1) ? 0x1 : 0x0) & v6222))) | (((~(v6636) & ~(v6640)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v6558) ^ extract<7:0>(v6532))))
  t200 = zext<?>(v6767)
  t201 = (v6768 << 0x3f)
  t202 = ((extract<0:0>((v6525 >> 0x3f)) == 0) ? v6525 : (v6525 & (v6525 - 0x8000000000000000)))
  t203 = (v6778 | v6770)
  t204 = (v6787 - v6780)
  t205 = (v6789 * v6797)
  t206 = (v6799 + v6780)
  t207 = (v6834 * v6836)
  t208 = (v6824 + v6838)
  t209 = -(v6842)
  t210 = (v6826 - v6866)
  t211 = -(v6858)
  t212 = (v6979 * v6981)
  t213 = (v7014 * v6797)
  t214 = (v7067 + v5294)
  t215 = (v7069 + v7117)
  t216 = (v7085 + v4330)
  t217 = (v7225 * v6836)
  t218 = (v7231 * v6836)
  t219 = (v7237 + v7233)
  t220 = (v7259 + v7251)
  t221 = (v7281 + v7273)
  t222 = (v7303 + v7295)
  t223 = (v7325 + v7317)
  t224 = (v7347 + v7339)
  t225 = (v7227 + v7045)
  t226 = (v7417 + v7409)
  t227 = (v7419 + v5753)
  t228 = extract<63:56>(v2048)
  t229 = extract<55:48>(v2048)
  t230 = extract<47:40>(v2048)
  t231 = extract<39:32>(v2048)
  t232 = extract<31:24>(v2048)
  t233 = extract<23:16>(v2048)
  t234 = extract<15:8>(v2048)
  t235 = extract<63:56>(v2050)
  t236 = extract<55:48>(v2050)
  t237 = extract<47:40>(v2050)
  t238 = extract<39:32>(v2050)
  t239 = extract<31:24>(v2050)
  t240 = extract<23:16>(v2050)
  t241 = extract<15:8>(v2050)
  t242 = extract<63:56>(v2054)
  t243 = extract<55:48>(v2054)
  t244 = extract<47:40>(v2054)
  t245 = extract<39:32>(v2054)
  t246 = extract<31:24>(v2054)
  t247 = extract<23:16>(v2054)
  t248 = extract<15:8>(v2054)
  t249 = extract<63:56>(v2058)
  t250 = extract<55:48>(v2058)
  t251 = extract<47:40>(v2058)
  t252 = extract<39:32>(v2058)
  t253 = extract<31:24>(v2058)
  t254 = extract<23:16>(v2058)
  t255 = extract<15:8>(v2058)
  t256 = extract<63:56>(v2056)
  t257 = extract<55:48>(v2056)
  t258 = extract<47:40>(v2056)
  t259 = extract<39:32>(v2056)
  t260 = extract<31:24>(v2056)
  t261 = extract<23:16>(v2056)
  t262 = extract<15:8>(v2056)
  t263 = extract<63:56>(v2051)
  t264 = extract<55:48>(v2051)
  t265 = extract<47:40>(v2051)
  t266 = extract<39:32>(v2051)
  t267 = extract<31:24>(v2051)
  t268 = extract<23:16>(v2051)
  t269 = extract<15:8>(v2051)
  t270 = extract<63:56>(v2053)
  t271 = extract<55:48>(v2053)
  t272 = extract<47:40>(v2053)
  t273 = extract<39:32>(v2053)
  t274 = extract<31:24>(v2053)
  t275 = extract<23:16>(v2053)
  t276 = extract<15:8>(v2053)
  t277 = extract<63:56>(v2055)
  t278 = extract<55:48>(v2055)
  t279 = extract<47:40>(v2055)
  t280 = extract<39:32>(v2055)
  t281 = extract<31:24>(v2055)
  t282 = extract<23:16>(v2055)
  t283 = extract<15:8>(v2055)
  t284 = extract<63:56>(v2057)
  t285 = extract<55:48>(v2057)
  t286 = extract<47:40>(v2057)
  t287 = extract<39:32>(v2057)
  t288 = extract<31:24>(v2057)
  t289 = extract<23:16>(v2057)
  t290 = extract<15:8>(v2057)
  t291 = extract<63:56>(v2403)
  t292 = extract<55:48>(v2403)
  t293 = extract<47:40>(v2403)
  t294 = extract<39:32>(v2403)
  t295 = extract<31:24>(v2403)
  t296 = extract<23:16>(v2403)
  t297 = extract<15:8>(v2403)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2049)
  t306 = extract<55:48>(v2049)
  t307 = extract<47:40>(v2049)
  t308 = extract<39:32>(v2049)
  t309 = extract<31:24>(v2049)
  t310 = extract<23:16>(v2049)
  t311 = extract<15:8>(v2049)
  t312 = extract<63:56>(v2967)
  t313 = extract<55:48>(v2967)
  t314 = extract<47:40>(v2967)
  t315 = extract<39:32>(v2967)
  t316 = extract<31:24>(v2967)
  t317 = extract<23:16>(v2967)
  t318 = extract<15:8>(v2967)
  t319 = extract<63:56>(v2980)
  t320 = extract<55:48>(v2980)
  t321 = extract<47:40>(v2980)
  t322 = extract<39:32>(v2980)
  t323 = extract<31:24>(v2980)
  t324 = extract<23:16>(v2980)
  t325 = extract<15:8>(v2980)
  t326 = extract<63:56>(v2993)
  t327 = extract<55:48>(v2993)
  t328 = extract<47:40>(v2993)
  t329 = extract<39:32>(v2993)
  t330 = extract<31:24>(v2993)
  t331 = extract<23:16>(v2993)
  t332 = extract<15:8>(v2993)
  t333 = extract<63:56>(v3006)
  t334 = extract<55:48>(v3006)
  t335 = extract<47:40>(v3006)
  t336 = extract<39:32>(v3006)
  t337 = extract<31:24>(v3006)
  t338 = extract<23:16>(v3006)
  t339 = extract<15:8>(v3006)
  t340 = extract<63:56>(v3019)
  t341 = extract<55:48>(v3019)
  t342 = extract<47:40>(v3019)
  t343 = extract<39:32>(v3019)
  t344 = extract<31:24>(v3019)
  t345 = extract<23:16>(v3019)
  t346 = extract<15:8>(v3019)
  t347 = extract<63:56>(v3034)
  t348 = extract<55:48>(v3034)
  t349 = extract<47:40>(v3034)
  t350 = extract<39:32>(v3034)
  t351 = extract<31:24>(v3034)
  t352 = extract<23:16>(v3034)
  t353 = extract<15:8>(v3034)
  t354 = extract<63:56>(v3047)
  t355 = extract<55:48>(v3047)
  t356 = extract<47:40>(v3047)
  t357 = extract<39:32>(v3047)
  t358 = extract<31:24>(v3047)
  t359 = extract<23:16>(v3047)
  t360 = extract<15:8>(v3047)
  t361 = extract<63:56>(v3060)
  t362 = extract<55:48>(v3060)
  t363 = extract<47:40>(v3060)
  t364 = extract<39:32>(v3060)
  t365 = extract<31:24>(v3060)
  t366 = extract<23:16>(v3060)
  t367 = extract<15:8>(v3060)
  t368 = extract<63:56>(v3073)
  t369 = extract<55:48>(v3073)
  t370 = extract<47:40>(v3073)
  t371 = extract<39:32>(v3073)
  t372 = extract<31:24>(v3073)
  t373 = extract<23:16>(v3073)
  t374 = extract<15:8>(v3073)
  t375 = extract<63:56>(v4330)
  t376 = extract<55:48>(v4330)
  t377 = extract<47:40>(v4330)
  t378 = extract<39:32>(v4330)
  t379 = extract<31:24>(v4330)
  t380 = extract<23:16>(v4330)
  t381 = extract<15:8>(v4330)
  t382 = (v4425 - v4432)
  t383 = (extract<31:0>(v4444) & extract<31:0>(v4372))
  t384 = extract<63:56>(v4447)
  t385 = extract<55:48>(v4447)
  t386 = extract<47:40>(v4447)
  t387 = extract<39:32>(v4447)
  t388 = extract<31:24>(v4446)
  t389 = extract<23:16>(v4446)
  t390 = extract<15:8>(v4446)
  t391 = extract<63:56>(v5294)
  t392 = extract<55:48>(v5294)
  t393 = extract<47:40>(v5294)
  t394 = extract<39:32>(v5294)
  t395 = extract<31:24>(v5294)
  t396 = extract<23:16>(v5294)
  t397 = extract<15:8>(v5294)
  t398 = extract<63:56>(v5753)
  t399 = extract<55:48>(v5753)
  t400 = extract<47:40>(v5753)
  t401 = extract<39:32>(v5753)
  t402 = extract<31:24>(v5753)
  t403 = extract<23:16>(v5753)
  t404 = extract<15:8>(v5753)
  t405 = extract<63:56>(v5920)
  t406 = extract<55:48>(v5920)
  t407 = extract<47:40>(v5920)
  t408 = extract<39:32>(v5920)
  t409 = extract<31:24>(v5920)
  t410 = extract<23:16>(v5920)
  t411 = extract<15:8>(v5920)
  t412 = (extract<31:0>(v5623) & extract<31:0>(v5985))
  t413 = extract<63:56>(v5997)
  t414 = extract<55:48>(v5997)
  t415 = extract<47:40>(v5997)
  t416 = extract<39:32>(v5997)
  t417 = extract<31:24>(v5997)
  t418 = extract<23:16>(v5997)
  t419 = extract<15:8>(v5997)
  t420 = extract<63:56>(v6021)
  t421 = extract<55:48>(v6021)
  t422 = extract<47:40>(v6021)
  t423 = extract<39:32>(v6021)
  t424 = extract<31:24>(v6021)
  t425 = extract<23:16>(v6021)
  t426 = extract<15:8>(v6021)
  t427 = extract<63:56>(v6072)
  t428 = extract<55:48>(v6072)
  t429 = extract<47:40>(v6072)
  t430 = extract<39:32>(v6072)
  t431 = extract<31:24>(v6072)
  t432 = extract<23:16>(v6072)
  t433 = extract<15:8>(v6072)
  t434 = extract<31:0>(v6093)
  t435 = (v6118 & 0x1fffff)
  t436 = (v6103 & 0x1fffff)
  t437 = extract<31:0>(v6146)
  t438 = (v6153 & 0x1fffff)
  t439 = -(v6129)
  t440 = (((~(v6210) & ~(v6214)) == 1) ? 0x1 : 0x0)
  t441 = extract<31:0>(v6216)
  t442 = -(extract<31:0>(v6216))
  t443 = (v6173 & 0x1fffff)
  t444 = (v6243 & 0x1fffff)
  t445 = extract<31:0>(v6293)
  t446 = (v6300 & 0x1fffff)
  t447 = extract<31:24>(v6303)
  t448 = extract<23:16>(v6303)
  t449 = extract<15:8>(v6303)
  t450 = extract<7:0>(v6303)
  t451 = (v6276 - v6268)
  t452 = (v6176 + v6410)
  t453 = -(v6413)
  t454 = (v6422 & 0x1fffff)
  t455 = extract<31:0>(v6445)
  t456 = (v6456 & v6410)
  t457 = (v6459 | extract<31:0>(v6408))
  t458 = (v6318 & 0x1fffff)
  t459 = -(v6467)
  t460 = (0x1fffff & v6501)
  t461 = extract<31:0>(v6532)
  t462 = (v6510 - v6485)
  t463 = extract<63:56>(v6650)
  t464 = extract<55:48>(v6650)
  t465 = extract<47:40>(v6650)
  t466 = extract<39:32>(v6650)
  t467 = extract<31:24>(v6650)
  t468 = extract<23:16>(v6650)
  t469 = extract<15:8>(v6650)
  t470 = extract<63:56>(v6663)
  t471 = extract<55:48>(v6663)
  t472 = extract<47:40>(v6663)
  t473 = extract<39:32>(v6663)
  t474 = extract<31:24>(v6663)
  t475 = extract<23:16>(v6663)
  t476 = extract<15:8>(v6663)
  t477 = extract<63:56>(v6676)
  t478 = extract<55:48>(v6676)
  t479 = extract<47:40>(v6676)
  t480 = extract<39:32>(v6676)
  t481 = extract<31:24>(v6676)
  t482 = extract<23:16>(v6676)
  t483 = extract<15:8>(v6676)
  t484 = extract<63:56>(v6689)
  t485 = extract<55:48>(v6689)
  t486 = extract<47:40>(v6689)
  t487 = extract<39:32>(v6689)
  t488 = extract<31:24>(v6689)
  t489 = extract<23:16>(v6689)
  t490 = extract<15:8>(v6689)
  t491 = (v6467 + v6321)
  t492 = -(v6718)
  t493 = (v6727 & 0x1fffff)
  t494 = (((((v6741 == 1) ? 0x1 : 0x0) & ((((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0) | (((v6443 == 1) ? 0x1 : 0x0) & v6222))) | (((~(v6636) & ~(v6640)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v6558) ^ extract<7:0>(v6532)))
  t495 = zext<?>(v6766)
  t496 = extract<63:56>(v6803)
  t497 = extract<55:48>(v6803)
  t498 = extract<47:40>(v6803)
  t499 = extract<39:32>(v6803)
  t500 = extract<31:24>(v6803)
  t501 = extract<23:16>(v6803)
  t502 = extract<15:8>(v6803)
  t503 = extract<63:56>(v6960)
  t504 = extract<55:48>(v6960)
  t505 = extract<47:40>(v6960)
  t506 = extract<39:32>(v6960)
  t507 = extract<31:24>(v6960)
  t508 = extract<23:16>(v6960)
  t509 = extract<15:8>(v6960)
  t510 = extract<63:56>(v6991)
  t511 = extract<55:48>(v6991)
  t512 = extract<47:40>(v6991)
  t513 = extract<39:32>(v6991)
  t514 = extract<31:24>(v6991)
  t515 = extract<23:16>(v6991)
  t516 = extract<15:8>(v6991)
  t517 = extract<63:56>(v7026)
  t518 = extract<55:48>(v7026)
  t519 = extract<47:40>(v7026)
  t520 = extract<39:32>(v7026)
  t521 = extract<31:24>(v7026)
  t522 = extract<23:16>(v7026)
  t523 = extract<15:8>(v7026)
  t524 = extract<63:56>(v7206)
  t525 = extract<55:48>(v7206)
  t526 = extract<47:40>(v7206)
  t527 = extract<39:32>(v7206)
  t528 = extract<31:24>(v7206)
  t529 = extract<23:16>(v7206)
  t530 = extract<15:8>(v7206)
  t531 = extract<7:0>(v7493)
  t532 = (0x2 * extract<7:0>(v7493))
  t533 = (0x3 * extract<7:0>(v7493))
  t534 = (0x4 * extract<7:0>(v7493))
  t535 = (0x5 * extract<7:0>(v7493))
  t536 = (0x6 * extract<7:0>(v7493))
  t537 = (0x7 * extract<7:0>(v7493))
  t538 = (0x8 * extract<7:0>(v7493))
  t539 = (0x9 * extract<7:0>(v7493))
  t540 = (0xa * extract<7:0>(v7493))
  t541 = (0xb * extract<7:0>(v7493))
  t542 = (0xc * extract<7:0>(v7493))
  t543 = (0xd * extract<7:0>(v7493))
  t544 = (0xe * extract<7:0>(v7493))
  t545 = (0xf * extract<7:0>(v7493))
  t546 = (0x10 * extract<7:0>(v7493))
  t547 = (0x11 * extract<7:0>(v7493))
  t548 = (0x12 * extract<7:0>(v7493))
  t549 = (0x13 * extract<7:0>(v7493))
  t550 = (0x14 * extract<7:0>(v7493))
  t551 = (0x15 * extract<7:0>(v7493))
  t552 = (0x16 * extract<7:0>(v7493))
  t553 = (0x17 * extract<7:0>(v7493))
  t554 = (0x18 * extract<7:0>(v7493))
  t555 = (0x19 * extract<7:0>(v7493))
  t556 = (0x1a * extract<7:0>(v7493))
  t557 = (0x1b * extract<7:0>(v7493))
  t558 = (0x1c * extract<7:0>(v7493))
  t559 = (0x1d * extract<7:0>(v7493))
  t560 = (0x1e * extract<7:0>(v7493))
  t561 = (0x1f * extract<7:0>(v7493))
  t562 = (0x20 * extract<7:0>(v7493))
  t563 = (0x21 * extract<7:0>(v7493))
  t564 = (0x22 * extract<7:0>(v7493))
  t565 = (0x23 * extract<7:0>(v7493))
  t566 = (0x24 * extract<7:0>(v7493))
  t567 = (0x25 * extract<7:0>(v7493))
  t568 = (0x26 * extract<7:0>(v7493))
  t569 = (0x27 * extract<7:0>(v7493))
  t570 = (0x28 * extract<7:0>(v7493))
  t571 = (0x29 * extract<7:0>(v7493))
  t572 = (0x2a * extract<7:0>(v7493))
  t573 = (0x2b * extract<7:0>(v7493))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e2c9b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405d7f8d: mov rbp, rsp
    rbp = v2770;

    // 0x1405d7f97: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1405d7f9f: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1405d7fa7: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1405d7fdb: mov rax, r13
    rax = v2792;

    // 0x1405d8012: mov rdi, rdx
    rdi = v2879;

    // 0x1405d801f: mov r10, rdi
    r10 = v2894;

    // 0x1405d8032: mov r10, r9
    r10 = v2794;

    // 0x1405d804c: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1405d8057: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1405d8060: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1405d8069: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1405d8072: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1405d807e: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1405d808d: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1405d8095: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1405d80a4: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1405d80b3: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1405d80bf: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1405d80e9: add rbx, rsi
    rbx = v2942;

    // 0x1405d8124: add r12, rsi
    r12 = v3182;

    // 0x1405d8137: mov rsi, rdx
    rsi = v3211;

    // 0x1405d815e: add rax, rdi
    rax = v3249;

    // 0x1405d816d: mov rdi, r11
    rdi = v2829;

    // 0x1405d81b7: mov r11, rsi
    r11 = v3349;

    // 0x1405d81cd: mov rcx, r14
    rcx = v3388;

    // 0x1405d8204: add rcx, rsi
    rcx = v3447;

    // 0x1405d820b: sub rcx, rax
    rcx = v3455;

    // 0x1405d821e: add r10, rax
    r10 = v3485;

    // 0x1405d8225: mov r11, rdi
    r11 = v3281;

    // 0x1405d822c: add r10, rdx
    r10 = v3493;

    // 0x1405d8237: mov rax, r9
    rax = v3032;

    // 0x1405d8267: add rdx, rcx
    rdx = v3559;

    // 0x1405d8290: mov rax, rdx
    rax = v3578;

    // 0x1405d8297: mov r12, rdx
    r12 = v3578;

    // 0x1405d82dd: mov rdi, rdx
    rdi = v3578;

    // 0x1405d8377: add rbx, rcx
    rbx = v3937;

    // 0x1405d83b0: mov r14, rcx
    r14 = v4028;

    // 0x1405d83b7: imul rax, rcx
    rax = v4040;

    // 0x1405d83d3: mov r13, qword ptr [rbp - 0x30]
    r13 = v3060;

    // 0x1405d83d7: mov rsi, r13
    rsi = v4094;

    // 0x1405d83da: xor rsi, rax
    rsi = t1;

    // 0x1405d83dd: imul rsi, rax
    rsi = t2;

    // 0x1405d83e1: mov rcx, rsi
    rcx = v4105;

    // 0x1405d83e4: shr rcx, 0x3c
    rcx = t3;

    // 0x1405d83e8: mov r9, rsi
    r9 = v4105;

    // 0x1405d83eb: shr r9, 0x20
    r9 = t4;

    // 0x1405d83ef: shr r9, cl
    r9 = t5;

    // 0x1405d83fc: mov r8, r13
    r8 = v4094;

    // 0x1405d83ff: xor r8, rdi
    r8 = t6;

    // 0x1405d8402: imul r8, rdi
    r8 = t7;

    // 0x1405d8406: mov rcx, r8
    rcx = v4145;

    // 0x1405d8409: shr rcx, 0x3c
    rcx = t8;

    // 0x1405d840d: mov rdx, r8
    rdx = v4145;

    // 0x1405d8410: shr rdx, 0x20
    rdx = t9;

    // 0x1405d8414: shr rdx, cl
    rdx = t10;

    // 0x1405d8417: xor r9, rsi
    r9 = t11;

    // 0x1405d841a: imul r9, rax
    r9 = t12;

    // 0x1405d841e: xor rdx, r8
    rdx = t13;

    // 0x1405d8421: imul rdx, rdi
    rdx = t14;

    // 0x1405d842f: mov rdi, r13
    rdi = v4094;

    // 0x1405d8432: xor rdi, rsi
    rdi = t15;

    // 0x1405d8435: imul rdi, rsi
    rdi = t16;

    // 0x1405d8439: mov rcx, rdi
    rcx = v4207;

    // 0x1405d843c: shr rcx, 0x3c
    rcx = t17;

    // 0x1405d8440: mov rax, rdi
    rax = v4207;

    // 0x1405d8443: shr rax, 0x20
    rax = t18;

    // 0x1405d8447: shr rax, cl
    rax = t19;

    // 0x1405d844a: xor rax, rdi
    rax = t20;

    // 0x1405d844d: imul rax, rsi
    rax = t21;

    // 0x1405d8451: xor rax, rdx
    rax = t22;

    // 0x1405d845e: mov rdi, r13
    rdi = v4094;

    // 0x1405d8461: xor rdi, rsi
    rdi = t23;

    // 0x1405d8464: imul rdi, rsi
    rdi = t24;

    // 0x1405d8468: mov rcx, rdi
    rcx = v4265;

    // 0x1405d846b: shr rcx, 0x3c
    rcx = t25;

    // 0x1405d846f: mov r8, rdi
    r8 = v4265;

    // 0x1405d8472: shr r8, 0x20
    r8 = t26;

    // 0x1405d8476: shr r8, cl
    r8 = t27;

    // 0x1405d8483: xor rcx, rax
    rcx = t28;

    // 0x1405d8486: xor r8, rdi
    r8 = t29;

    // 0x1405d8489: imul r8, rsi
    r8 = t30;

    // 0x1405d848d: xor r8, rdx
    r8 = t31;

    // 0x1405d849a: xor rdi, r8
    rdi = t32;

    // 0x1405d849d: xor r9, rdx
    r9 = t33;

    // 0x1405d84b1: add r11, r9
    r11 = t34;

    // 0x1405d84b6: or rdi, rcx
    rdi = t35;

    // 0x1405d84b9: sete sil
    rsi = t36;

    // 0x1405d84c7: mov r8, r13
    r8 = v4094;

    // 0x1405d84ca: xor r8, rdi
    r8 = t37;

    // 0x1405d84cd: imul r8, rdi
    r8 = t38;

    // 0x1405d84d1: mov rcx, r8
    rcx = v4385;

    // 0x1405d84d4: shr rcx, 0x3c
    rcx = t39;

    // 0x1405d84d8: mov r9, r8
    r9 = v4385;

    // 0x1405d84db: shr r9, 0x20
    r9 = t40;

    // 0x1405d84df: shr r9, cl
    r9 = t41;

    // 0x1405d84e2: xor r9, r8
    r9 = t42;

    // 0x1405d84e5: imul r9, rdi
    r9 = t43;

    // 0x1405d84e9: xor r9, rdx
    r9 = t44;

    // 0x1405d84fe: sete cl
    rcx = t45;

    // 0x1405d8501: and ecx, esi
    rcx = t46;

    // 0x1405d8503: mov r12, rcx
    r12 = v4447;

    // 0x1405d8514: mov rax, qword ptr [rbp - 0x80]
    rax = v3032;

    // 0x1405d8518: mov r8, rax
    r8 = v4469;

    // 0x1405d851b: xor r8, rdi
    r8 = v4467;

    // 0x1405d8522: mov rcx, r8
    rcx = v4480;

    // 0x1405d8529: mov rsi, r8
    rsi = v4480;

    // 0x1405d853d: mov r10, rax
    r10 = v4469;

    // 0x1405d8540: xor r10, r9
    r10 = v4509;

    // 0x1405d8547: mov rcx, r10
    rcx = v4520;

    // 0x1405d854e: mov rdx, r10
    rdx = v4520;

    // 0x1405d8580: mov r10, rax
    r10 = v4469;

    // 0x1405d8583: mov r8, rax
    r8 = v4469;

    // 0x1405d8586: xor r8, rsi
    r8 = v4587;

    // 0x1405d858d: mov rcx, r8
    rcx = v4600;

    // 0x1405d8594: mov r9, r8
    r9 = v4600;

    // 0x1405d85b5: imul r11, r12
    r11 = t47;

    // 0x1405d85bc: mov r12, qword ptr [rbp - 0x18]
    r12 = v3349;

    // 0x1405d85d1: sub r8, r11
    r8 = t48;

    // 0x1405d85e9: mov r9, r10
    r9 = v4589;

    // 0x1405d85ec: mov rax, r10
    rax = v4589;

    // 0x1405d85ef: xor r9, rdi
    r9 = v4705;

    // 0x1405d85f6: mov rcx, r9
    rcx = v4718;

    // 0x1405d85fd: mov r10, r9
    r10 = v4718;

    // 0x1405d860e: mov rdi, r12
    rdi = v4662;

    // 0x1405d8633: mov r10, rsi
    r10 = v4790;

    // 0x1405d8644: mov rdi, rax
    rdi = v4709;

    // 0x1405d8647: xor rdi, rsi
    rdi = v4810;

    // 0x1405d864e: mov rcx, rdi
    rcx = v4821;

    // 0x1405d8655: mov r9, rdi
    r9 = v4821;

    // 0x1405d8669: add r8, r11
    r8 = v4656;

    // 0x1405d866c: sub r9, r8
    r9 = t49;

    // 0x1405d8679: add rdx, r9
    rdx = t50;

    // 0x1405d868a: mov r11, qword ptr [rbp - 0x40]
    r11 = v2993;

    // 0x1405d868e: mov rdi, r11
    rdi = v4900;

    // 0x1405d8691: xor rdi, rsi
    rdi = t51;

    // 0x1405d8694: imul rdi, rsi
    rdi = t52;

    // 0x1405d8698: mov rcx, rdi
    rcx = v4911;

    // 0x1405d869b: shr rcx, 0x3c
    rcx = t53;

    // 0x1405d869f: mov rax, rdi
    rax = v4911;

    // 0x1405d86a2: shr rax, 0x20
    rax = t54;

    // 0x1405d86a6: shr rax, cl
    rax = t55;

    // 0x1405d86a9: add rdx, r8
    rdx = v4868;

    // 0x1405d86ac: xor rax, rdi
    rax = t56;

    // 0x1405d86af: imul rax, rsi
    rax = t57;

    // 0x1405d86bd: mov rdi, r11
    rdi = v4900;

    // 0x1405d86c0: xor rdi, rsi
    rdi = t58;

    // 0x1405d86c3: imul rdi, rsi
    rdi = t59;

    // 0x1405d86c7: mov rcx, rdi
    rcx = v4970;

    // 0x1405d86ca: shr rcx, 0x3c
    rcx = t60;

    // 0x1405d86ce: mov r8, rdi
    r8 = v4970;

    // 0x1405d86d1: shr r8, 0x20
    r8 = t61;

    // 0x1405d86d5: shr r8, cl
    r8 = t62;

    // 0x1405d86d8: xor r8, rdi
    r8 = t63;

    // 0x1405d86db: imul r8, rsi
    r8 = t64;

    // 0x1405d86df: xor r8, rax
    r8 = t65;

    // 0x1405d86ec: xor rsi, r8
    rsi = t66;

    // 0x1405d86f9: mov r9, r11
    r9 = v4900;

    // 0x1405d86fc: xor r9, r8
    r9 = t67;

    // 0x1405d86ff: imul r9, r8
    r9 = t68;

    // 0x1405d8703: mov rcx, r9
    rcx = v5037;

    // 0x1405d8706: shr rcx, 0x3c
    rcx = t69;

    // 0x1405d870a: mov rdi, r9
    rdi = v5037;

    // 0x1405d870d: shr rdi, 0x20
    rdi = t70;

    // 0x1405d8711: shr rdi, cl
    rdi = t71;

    // 0x1405d8714: xor rdi, r9
    rdi = t72;

    // 0x1405d8717: imul rdi, r8
    rdi = t73;

    // 0x1405d871b: xor rdi, rax
    rdi = t74;

    // 0x1405d8728: mov r9, r11
    r9 = v4900;

    // 0x1405d872b: xor r9, r8
    r9 = t75;

    // 0x1405d872e: imul r9, r8
    r9 = t76;

    // 0x1405d8732: mov rcx, r9
    rcx = v5095;

    // 0x1405d8735: shr rcx, 0x3c
    rcx = t77;

    // 0x1405d8739: mov r10, r9
    r10 = v5095;

    // 0x1405d873c: shr r10, 0x20
    r10 = t78;

    // 0x1405d8740: shr r10, cl
    r10 = t79;

    // 0x1405d874d: xor rcx, rdi
    rcx = t80;

    // 0x1405d8750: or rcx, rsi
    rcx = t81;

    // 0x1405d8753: xor r10, r9
    r10 = t82;

    // 0x1405d8756: imul r10, r8
    r10 = t83;

    // 0x1405d875a: xor r10, rax
    r10 = t84;

    // 0x1405d8767: xor rsi, r10
    rsi = t85;

    // 0x1405d876a: mov r12, r14
    r12 = v4057;

    // 0x1405d877d: sub r14, rdx
    r14 = t86;

    // 0x1405d878e: or rsi, rcx
    rsi = t87;

    // 0x1405d8791: sete dil
    rdi = t88;

    // 0x1405d879f: mov r9, r11
    r9 = v4900;

    // 0x1405d87a2: xor r9, rsi
    r9 = t89;

    // 0x1405d87a5: imul r9, rsi
    r9 = t90;

    // 0x1405d87a9: mov rcx, r9
    rcx = v5232;

    // 0x1405d87ac: shr rcx, 0x3c
    rcx = t91;

    // 0x1405d87b0: mov r11, r9
    r11 = v5232;

    // 0x1405d87b3: shr r11, 0x20
    r11 = t92;

    // 0x1405d87b7: shr r11, cl
    r11 = t93;

    // 0x1405d87c4: mov r10, qword ptr [rbp - 0x48]
    r10 = v3518;

    // 0x1405d87cf: xor r11, r9
    r11 = t94;

    // 0x1405d87d2: imul r11, rsi
    r11 = t95;

    // 0x1405d87d6: xor r11, rax
    r11 = t96;

    // 0x1405d87dd: mov rsi, r11
    rsi = v5294;

    // 0x1405d87e0: sub rsi, rdx
    rsi = t97;

    // 0x1405d87e3: sub rsi, r14
    rsi = v5314;

    // 0x1405d87f0: mov r8, r13
    r8 = v4094;

    // 0x1405d87f3: xor r8, rdi
    r8 = t98;

    // 0x1405d87f6: imul r8, rdi
    r8 = t99;

    // 0x1405d87fa: mov rcx, r8
    rcx = v5341;

    // 0x1405d87fd: shr rcx, 0x3c
    rcx = t100;

    // 0x1405d8801: mov rax, r8
    rax = v5341;

    // 0x1405d8804: shr rax, 0x20
    rax = t101;

    // 0x1405d8808: shr rax, cl
    rax = t102;

    // 0x1405d8815: add r11, rsi
    r11 = t103;

    // 0x1405d8818: xor rax, r8
    rax = t104;

    // 0x1405d881b: imul rax, rdi
    rax = t105;

    // 0x1405d8829: mov r8, r13
    r8 = v4094;

    // 0x1405d882c: xor r8, rsi
    r8 = t106;

    // 0x1405d882f: imul r8, rsi
    r8 = t107;

    // 0x1405d8833: mov rcx, r8
    rcx = v5402;

    // 0x1405d8836: shr rcx, 0x3c
    rcx = t108;

    // 0x1405d883a: mov rdi, r8
    rdi = v5402;

    // 0x1405d883d: shr rdi, 0x20
    rdi = t109;

    // 0x1405d8841: shr rdi, cl
    rdi = t110;

    // 0x1405d8844: xor rdi, r8
    rdi = t111;

    // 0x1405d8847: imul rdi, rsi
    rdi = t112;

    // 0x1405d884b: xor rax, rdi
    rax = t113;

    // 0x1405d8858: mov r9, r13
    r9 = v4094;

    // 0x1405d885b: xor r9, r8
    r9 = t114;

    // 0x1405d885e: imul r9, r8
    r9 = t115;

    // 0x1405d8862: mov rcx, r9
    rcx = v5460;

    // 0x1405d8865: shr rcx, 0x3c
    rcx = t116;

    // 0x1405d8869: mov rsi, r9
    rsi = v5460;

    // 0x1405d886c: shr rsi, 0x20
    rsi = t117;

    // 0x1405d8870: shr rsi, cl
    rsi = t118;

    // 0x1405d887d: xor r10, rax
    r10 = t119;

    // 0x1405d8880: xor rsi, r9
    rsi = t120;

    // 0x1405d8883: imul rsi, r8
    rsi = t121;

    // 0x1405d8887: xor rsi, rdi
    rsi = t122;

    // 0x1405d8894: mov rax, r13
    rax = v4094;

    // 0x1405d8897: xor rax, r8
    rax = t123;

    // 0x1405d889a: imul rax, r8
    rax = t124;

    // 0x1405d889e: mov rcx, rax
    rcx = v5527;

    // 0x1405d88a1: shr rcx, 0x3c
    rcx = t125;

    // 0x1405d88a5: mov r9, rax
    r9 = v5527;

    // 0x1405d88a8: mov rbx, rax
    rbx = v5527;

    // 0x1405d88ab: shr r9, 0x20
    r9 = t126;

    // 0x1405d88af: shr r9, cl
    r9 = t127;

    // 0x1405d88bc: xor rax, rsi
    rax = t128;

    // 0x1405d88bf: or rax, r10
    rax = t129;

    // 0x1405d88c2: xor r9, rbx
    r9 = t130;

    // 0x1405d88c5: imul r9, r8
    r9 = t131;

    // 0x1405d88c9: xor r9, rdi
    r9 = t132;

    // 0x1405d88e0: xor rcx, r9
    rcx = t133;

    // 0x1405d88e3: sete bl
    rbx = t134;

    // 0x1405d88e8: or rcx, rax
    rcx = t135;

    // 0x1405d88eb: setne sil
    rsi = t136;

    // 0x1405d88ef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3281;

    // 0x1405d88f5: mov rdi, rsi
    rdi = v5643;

    // 0x1405d88fb: mov r8, rcx
    r8 = v5652;

    // 0x1405d88fe: lea rcx, [rdx + r14]
    rcx = v4940;

    // 0x1405d8902: add rcx, r11
    rcx = v5661;

    // 0x1405d890f: sub rsi, rcx
    rsi = t137;

    // 0x1405d8916: mov r10, rdi
    r10 = v5650;

    // 0x1405d8919: add rcx, rsi
    rcx = v5663;

    // 0x1405d8926: sub rdi, rcx
    rdi = t138;

    // 0x1405d8929: add rdx, qword ptr [rbp - 0x98]
    rdx = t139;

    // 0x1405d8930: add rdx, r14
    rdx = v5705;

    // 0x1405d8933: add rdx, r11
    rdx = v5713;

    // 0x1405d8936: add rdx, rsi
    rdx = v5721;

    // 0x1405d8943: add rcx, rdx
    rcx = t140;

    // 0x1405d894e: add rcx, rdi
    rcx = v5739;

    // 0x1405d8955: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3034;

    // 0x1405d895c: mov r8, qword ptr [rbp - 0x60]
    r8 = v2967;

    // 0x1405d8960: sub r8, rdi
    r8 = t141;

    // 0x1405d8963: or r12, qword ptr [rbp - 0x78]
    r12 = v5188;

    // 0x1405d8967: or r12, qword ptr [rbp - 0x18]
    r12 = v4790;

    // 0x1405d896f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4664;

    // 0x1405d8973: or rdx, qword ptr [rbp - 0x20]
    rdx = v4447;

    // 0x1405d8977: or rdx, r12
    rdx = v5811;

    // 0x1405d897a: imul rdx, r8
    rdx = t142;

    // 0x1405d8986: mov r12, qword ptr [rbp - 0x88]
    r12 = v3323;

    // 0x1405d898d: mov rsi, r12
    rsi = v5844;

    // 0x1405d8996: sub rsi, rdi
    rsi = t143;

    // 0x1405d8999: sub rsi, rdx
    rsi = t144;

    // 0x1405d899c: sub r8, rdx
    r8 = t145;

    // 0x1405d899f: lea rcx, [rdx + rdi]
    rcx = t146;

    // 0x1405d89ae: add rcx, rsi
    rcx = v5881;

    // 0x1405d89b1: mov rdx, r8
    rdx = v5873;

    // 0x1405d89b4: sub rdx, rsi
    rdx = v5906;

    // 0x1405d89bb: add rdx, rcx
    rdx = v5898;

    // 0x1405d89cc: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2980;

    // 0x1405d89d0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3364;

    // 0x1405d89d4: sub rsi, rdi
    rsi = v5959;

    // 0x1405d89dc: sete dl
    rdx = t147;

    // 0x1405d89df: and ebx, edx
    rbx = t148;

    // 0x1405d89e4: or rbx, rax
    rbx = t149;

    // 0x1405d89ee: mov rax, rsi
    rax = v5963;

    // 0x1405d89f1: imul rax, rbx
    rax = t150;

    // 0x1405d89f5: add rax, rdi
    rax = v6017;

    // 0x1405d89fc: mov rcx, r10
    rcx = v5685;

    // 0x1405d89ff: or rcx, r11
    rcx = v5747;

    // 0x1405d8a10: mov rax, qword ptr [rbp - 0x58]
    rax = v3006;

    // 0x1405d8a14: imul rdx, rax
    rdx = t151;

    // 0x1405d8a1c: add rdx, rax
    rdx = v6062;

    // 0x1405d8a26: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3047;

    // 0x1405d8a2d: or eax, r15d
    rax = t152;

    // 0x1405d8a30: lea esi, [r12 + r15]
    rsi = t153;

    // 0x1405d8a34: mov r8d, esi
    r8 = t153;

    // 0x1405d8a3e: mov eax, r15d
    rax = t154;

    // 0x1405d8a41: and eax, ebx
    rax = t155;

    // 0x1405d8a43: and r8d, ebx
    r8 = t156;

    // 0x1405d8a48: mov rcx, r15
    rcx = v6093;

    // 0x1405d8a4b: shr rcx, 0x15
    rcx = t157;

    // 0x1405d8a4f: mov edi, ecx
    rdi = t158;

    // 0x1405d8a51: and edi, ebx
    rdi = t159;

    // 0x1405d8a53: mov rdx, r12
    rdx = v5844;

    // 0x1405d8a5a: lea r9d, [rdx + rcx]
    r9 = t160;

    // 0x1405d8a5e: or ecx, edx
    rcx = t161;

    // 0x1405d8a6f: seta al
    rax = t162;

    // 0x1405d8a75: add r9d, r13d
    r9 = t160;

    // 0x1405d8a78: mov r8d, r9d
    r8 = t160;

    // 0x1405d8a7e: sub r9d, eax
    r9 = t163;

    // 0x1405d8a81: mov r10d, r9d
    r10 = t163;

    // 0x1405d8a84: shl r9, 0x15
    r9 = t164;

    // 0x1405d8a88: or rsi, r9
    rsi = v6254;

    // 0x1405d8a8b: and r8d, ebx
    r8 = t165;

    // 0x1405d8a8e: and r10d, ebx
    r10 = t166;

    // 0x1405d8a95: mov r11, r15
    r11 = v6093;

    // 0x1405d8a98: shr r11, 0x2a
    r11 = t167;

    // 0x1405d8a9c: mov eax, r11d
    rax = t168;

    // 0x1405d8a9f: and eax, ebx
    rax = t169;

    // 0x1405d8aa4: lea eax, [r12 + r11]
    rax = t170;

    // 0x1405d8aa8: or r11d, r12d
    r11 = t171;

    // 0x1405d8ad6: seta r13b
    r13 = t172;

    // 0x1405d8ada: mov r10d, dword ptr [rbp - 4]
    r10 = t173;

    // 0x1405d8ade: add ecx, r10d
    rcx = t174;

    // 0x1405d8ae1: neg ecx
    rcx = t175;

    // 0x1405d8aec: sete r9b
    r9 = t176;

    // 0x1405d8afa: and r8, rsi
    r8 = t177;

    // 0x1405d8afd: mov esi, r9d
    rsi = t178;

    // 0x1405d8b00: and esi, r10d
    rsi = t179;

    // 0x1405d8b03: or esi, r13d
    rsi = t180;

    // 0x1405d8b06: add eax, edx
    rax = t170;

    // 0x1405d8b08: mov r10d, eax
    r10 = t170;

    // 0x1405d8b0b: and r10d, ebx
    r10 = t181;

    // 0x1405d8b11: sub eax, esi
    rax = t182;

    // 0x1405d8b13: and ebx, eax
    rbx = t183;

    // 0x1405d8b15: shl rax, 0x2a
    rax = t184;

    // 0x1405d8b19: or r8, rax
    r8 = t185;

    // 0x1405d8b1c: shr r15, 0x3f
    r15 = t186;

    // 0x1405d8b20: mov rax, qword ptr [rbp - 0x88]
    rax = v3323;

    // 0x1405d8b2b: mov ecx, r15d
    rcx = t187;

    // 0x1405d8b2e: xor cl, al
    rcx = t188;

    // 0x1405d8b30: or r15b, al
    r15 = v6532;

    // 0x1405d8b33: xor r15b, cl
    r15 = t189;

    // 0x1405d8b55: xor dl, r15b
    rdx = t190;

    // 0x1405d8b65: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4073;

    // 0x1405d8b70: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x1405d8b77: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5753;

    // 0x1405d8b7f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5920;

    // 0x1405d8b88: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6021;

    // 0x1405d8b91: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6072;

    // 0x1405d8b9d: seta bl
    rbx = t191;

    // 0x1405d8ba0: and r9b, byte ptr [rbp - 4]
    r9 = t192;

    // 0x1405d8ba4: or r13b, r9b
    r13 = t193;

    // 0x1405d8ba7: add esi, r11d
    rsi = t194;

    // 0x1405d8baa: neg esi
    rsi = t195;

    // 0x1405d8bb2: sete sil
    rsi = t196;

    // 0x1405d8bb6: and sil, r13b
    rsi = t197;

    // 0x1405d8bb9: or sil, bl
    rsi = t198;

    // 0x1405d8bbc: xor sil, dl
    rsi = t199;

    // 0x1405d8bbf: movzx edx, sil
    rdx = t200;

    // 0x1405d8bc3: shl rdx, 0x3f
    rdx = t201;

    // 0x1405d8bc7: btr r8, 0x3f
    r8 = t202;

    // 0x1405d8bcc: or r8, rdx
    r8 = t203;

    // 0x1405d8bcf: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3019;

    // 0x1405d8bd6: sub rdx, r8
    rdx = t204;

    // 0x1405d8bd9: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5997;

    // 0x1405d8be0: imul rdx, r9
    rdx = t205;

    // 0x1405d8be4: add rdx, r8
    rdx = t206;

    // 0x1405d8bef: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3032;

    // 0x1405d8bf3: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3937;

    // 0x1405d8bfd: mov rcx, rdx
    rcx = v6826;

    // 0x1405d8c00: mov r10, qword ptr [rbp - 0x20]
    r10 = v4447;

    // 0x1405d8c04: imul rcx, r10
    rcx = t207;

    // 0x1405d8c08: add rsi, rcx
    rsi = t208;

    // 0x1405d8c0b: sub rax, rsi
    rax = t209;

    // 0x1405d8c0e: mov rdi, rsi
    rdi = v6842;

    // 0x1405d8c11: mov r8, qword ptr [rbp - 0x28]
    r8 = v4664;

    // 0x1405d8c19: add rcx, rax
    rcx = v6838;

    // 0x1405d8c1c: sub rdx, rcx
    rdx = t210;

    // 0x1405d8c1f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3086;

    // 0x1405d8c26: sub rsi, rdi
    rsi = t211;

    // 0x1405d8c29: lea rcx, [rdi + rax]
    rcx = v6858;

    // 0x1405d8c2d: sub rsi, rax
    rsi = v6884;

    // 0x1405d8c30: mov rax, qword ptr [rbp - 0x38]
    rax = v5791;

    // 0x1405d8c38: add rcx, rax
    rcx = v6892;

    // 0x1405d8c3b: sub rsi, rax
    rsi = v6894;

    // 0x1405d8c3e: sub rdx, rax
    rdx = v6874;

    // 0x1405d8c41: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5685;

    // 0x1405d8c4c: add rcx, rsi
    rcx = v6908;

    // 0x1405d8c4f: sub rdx, rsi
    rdx = v6924;

    // 0x1405d8c52: mov r13, qword ptr [rbp - 0x30]
    r13 = v5747;

    // 0x1405d8c5a: add rdx, rcx
    rdx = v6938;

    // 0x1405d8c6f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3034;

    // 0x1405d8c76: imul rax, rcx
    rax = t212;

    // 0x1405d8c7f: add rax, rcx
    rax = v6981;

    // 0x1405d8c8a: mov rax, qword ptr [rbp - 0xf8]
    rax = v3073;

    // 0x1405d8c91: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3336;

    // 0x1405d8c98: sub rax, rcx
    rax = v7010;

    // 0x1405d8c9b: imul rax, r9
    rax = t213;

    // 0x1405d8c9f: add rax, rcx
    rax = v7022;

    // 0x1405d8caa: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2794;

    // 0x1405d8cb1: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2954;

    // 0x1405d8cd2: add rcx, qword ptr [rbp - 0x48]
    rcx = t214;

    // 0x1405d8cda: mov r9, r8
    r9 = v6860;

    // 0x1405d8cea: sub rsi, rax
    rsi = v7047;

    // 0x1405d8cfa: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5188;

    // 0x1405d8d02: sub rsi, rdi
    rsi = v7093;

    // 0x1405d8d05: add rcx, rsi
    rcx = t215;

    // 0x1405d8d08: mov r15, qword ptr [rbp - 0x40]
    r15 = v5276;

    // 0x1405d8d10: sub rsi, rcx
    rsi = v7117;

    // 0x1405d8d20: add rdi, rax
    rdi = v7077;

    // 0x1405d8d23: add rdi, rcx
    rdi = v7135;

    // 0x1405d8d30: add rax, rdi
    rax = v7173;

    // 0x1405d8d37: add rax, r8
    rax = v7175;

    // 0x1405d8d42: add rdx, qword ptr [rbp - 0xc8]
    rdx = t216;

    // 0x1405d8d5b: imul rax, r10
    rax = t217;

    // 0x1405d8d69: imul rdx, r10
    rdx = t218;

    // 0x1405d8d77: add rcx, rdx
    rcx = t219;

    // 0x1405d8d7e: sub rdx, rcx
    rdx = v7233;

    // 0x1405d8d8b: add rsi, rdx
    rsi = t220;

    // 0x1405d8d93: sub rdx, rsi
    rdx = v7251;

    // 0x1405d8da0: add rdi, rdx
    rdi = t221;

    // 0x1405d8da7: sub rdx, rdi
    rdx = v7273;

    // 0x1405d8db4: add r8, rdx
    r8 = t222;

    // 0x1405d8dbb: sub rdx, r8
    rdx = v7295;

    // 0x1405d8dc8: add r9, rdx
    r9 = t223;

    // 0x1405d8dcf: sub rdx, r9
    rdx = v7317;

    // 0x1405d8ddc: add r10, rdx
    r10 = t224;

    // 0x1405d8de3: add rax, r11
    rax = t225;

    // 0x1405d8de6: add rax, rcx
    rax = v7361;

    // 0x1405d8de9: add rax, rsi
    rax = v7369;

    // 0x1405d8dec: add rax, rdi
    rax = v7377;

    // 0x1405d8def: add rax, r8
    rax = v7385;

    // 0x1405d8df2: add rax, r9
    rax = v7393;

    // 0x1405d8df5: add rax, r10
    rax = v7401;

    // 0x1405d8e02: add rcx, rax
    rcx = t226;

    // 0x1405d8e05: add rcx, qword ptr [rbp - 0x10]
    rcx = t227;

    // 0x1405d8e10: pop rbp
    rbp = v2057;

    // 0x1403c79d6: mov rsp, r12
    rsp = v6648;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6663;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6676;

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
    rsi = v6689;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6803;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6960;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6991;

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
    rdx = v7026;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c79e6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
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
    *(uint8_t*)0x7fff001fee77 = t235;
    *(uint8_t*)0x7fff001fee76 = t236;
    *(uint8_t*)0x7fff001fee75 = t237;
    *(uint8_t*)0x7fff001fee74 = t238;
    *(uint8_t*)0x7fff001fee73 = t239;
    *(uint8_t*)0x7fff001fee72 = t240;
    *(uint8_t*)0x7fff001fee71 = t241;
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
    *(uint8_t*)0x7fff001fee97 = t242;
    *(uint8_t*)0x7fff001fee96 = t243;
    *(uint8_t*)0x7fff001fee95 = t244;
    *(uint8_t*)0x7fff001fee94 = t245;
    *(uint8_t*)0x7fff001fee93 = t246;
    *(uint8_t*)0x7fff001fee92 = t247;
    *(uint8_t*)0x7fff001fee91 = t248;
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
    *(uint8_t*)0x7fff001feecf = t249;
    *(uint8_t*)0x7fff001feece = t250;
    *(uint8_t*)0x7fff001feecd = t251;
    *(uint8_t*)0x7fff001feecc = t252;
    *(uint8_t*)0x7fff001feecb = t253;
    *(uint8_t*)0x7fff001feeca = t254;
    *(uint8_t*)0x7fff001feec9 = t255;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t256;
    *(uint8_t*)0x7fff001fee26 = t257;
    *(uint8_t*)0x7fff001fee25 = t258;
    *(uint8_t*)0x7fff001fee24 = t259;
    *(uint8_t*)0x7fff001fee23 = t260;
    *(uint8_t*)0x7fff001fee22 = t261;
    *(uint8_t*)0x7fff001fee21 = t262;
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
    *(uint8_t*)0x7fff001fef2f = t263;
    *(uint8_t*)0x7fff001fef2e = t264;
    *(uint8_t*)0x7fff001fef2d = t265;
    *(uint8_t*)0x7fff001fef2c = t266;
    *(uint8_t*)0x7fff001fef2b = t267;
    *(uint8_t*)0x7fff001fef2a = t268;
    *(uint8_t*)0x7fff001fef29 = t269;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t270;
    *(uint8_t*)0x7fff001fef3e = t271;
    *(uint8_t*)0x7fff001fef3d = t272;
    *(uint8_t*)0x7fff001fef3c = t273;
    *(uint8_t*)0x7fff001fef3b = t274;
    *(uint8_t*)0x7fff001fef3a = t275;
    *(uint8_t*)0x7fff001fef39 = t276;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t277;
    *(uint8_t*)0x7fff001fef46 = t278;
    *(uint8_t*)0x7fff001fef45 = t279;
    *(uint8_t*)0x7fff001fef44 = t280;
    *(uint8_t*)0x7fff001fef43 = t281;
    *(uint8_t*)0x7fff001fef42 = t282;
    *(uint8_t*)0x7fff001fef41 = t283;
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
    *(uint8_t*)0x7fff001fef67 = t284;
    *(uint8_t*)0x7fff001fef66 = t285;
    *(uint8_t*)0x7fff001fef65 = t286;
    *(uint8_t*)0x7fff001fef64 = t287;
    *(uint8_t*)0x7fff001fef63 = t288;
    *(uint8_t*)0x7fff001fef62 = t289;
    *(uint8_t*)0x7fff001fef61 = t290;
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
    *(uint8_t*)0x7fff001fef97 = t291;
    *(uint8_t*)0x7fff001fef96 = t292;
    *(uint8_t*)0x7fff001fef95 = t293;
    *(uint8_t*)0x7fff001fef94 = t294;
    *(uint8_t*)0x7fff001fef93 = t295;
    *(uint8_t*)0x7fff001fef92 = t296;
    *(uint8_t*)0x7fff001fef91 = t297;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t298;
    *(uint8_t*)0x7fff001fef9e = t299;
    *(uint8_t*)0x7fff001fef9d = t300;
    *(uint8_t*)0x7fff001fef9c = t301;
    *(uint8_t*)0x7fff001fef9b = t302;
    *(uint8_t*)0x7fff001fef9a = t303;
    *(uint8_t*)0x7fff001fef99 = t304;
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
    *(uint8_t*)0x7fff001fefb7 = t305;
    *(uint8_t*)0x7fff001fefb6 = t306;
    *(uint8_t*)0x7fff001fefb5 = t307;
    *(uint8_t*)0x7fff001fefb4 = t308;
    *(uint8_t*)0x7fff001fefb3 = t309;
    *(uint8_t*)0x7fff001fefb2 = t310;
    *(uint8_t*)0x7fff001fefb1 = t311;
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

    // 0x1403db53a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e2c9c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e2c9d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405d7f8c: push rbp
    *(uint8_t*)0x7fff001fee37 = t284;
    *(uint8_t*)0x7fff001fee36 = t285;
    *(uint8_t*)0x7fff001fee35 = t286;
    *(uint8_t*)0x7fff001fee34 = t287;
    *(uint8_t*)0x7fff001fee33 = t288;
    *(uint8_t*)0x7fff001fee32 = t289;
    *(uint8_t*)0x7fff001fee31 = t290;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405d7fb9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x360f9862948cb37d;

    // 0x1405d7fcd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x360f9862948cb37e;

    // 0x1405d8015: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1405d8050: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xbf;
    *(uint8_t*)0x7fff001fed9e = 0x63;
    *(uint8_t*)0x7fff001fed9d = 0xa5;
    *(uint8_t*)0x7fff001fed9c = 0x31;
    *(uint8_t*)0x7fff001fed9b = 0xc6;
    *(uint8_t*)0x7fff001fed9a = 0x5a;
    *(uint8_t*)0x7fff001fed99 = 0x23;
    *(uint64_t*)0x7fff001fed98 = v2954;

    // 0x1405d805c: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t312;
    *(uint8_t*)0x7fff001fedd6 = t313;
    *(uint8_t*)0x7fff001fedd5 = t314;
    *(uint8_t*)0x7fff001fedd4 = t315;
    *(uint8_t*)0x7fff001fedd3 = t316;
    *(uint8_t*)0x7fff001fedd2 = t317;
    *(uint8_t*)0x7fff001fedd1 = t318;
    *(uint64_t*)0x7fff001fedd0 = v2967;

    // 0x1405d8065: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t319;
    *(uint8_t*)0x7fff001fedce = t320;
    *(uint8_t*)0x7fff001fedcd = t321;
    *(uint8_t*)0x7fff001fedcc = t322;
    *(uint8_t*)0x7fff001fedcb = t323;
    *(uint8_t*)0x7fff001fedca = t324;
    *(uint8_t*)0x7fff001fedc9 = t325;
    *(uint64_t*)0x7fff001fedc8 = v2980;

    // 0x1405d806e: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t326;
    *(uint8_t*)0x7fff001fedf6 = t327;
    *(uint8_t*)0x7fff001fedf5 = t328;
    *(uint8_t*)0x7fff001fedf4 = t329;
    *(uint8_t*)0x7fff001fedf3 = t330;
    *(uint8_t*)0x7fff001fedf2 = t331;
    *(uint8_t*)0x7fff001fedf1 = t332;
    *(uint64_t*)0x7fff001fedf0 = v2993;

    // 0x1405d807a: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t333;
    *(uint8_t*)0x7fff001fedde = t334;
    *(uint8_t*)0x7fff001feddd = t335;
    *(uint8_t*)0x7fff001feddc = t336;
    *(uint8_t*)0x7fff001feddb = t337;
    *(uint8_t*)0x7fff001fedda = t338;
    *(uint8_t*)0x7fff001fedd9 = t339;
    *(uint64_t*)0x7fff001fedd8 = v3006;

    // 0x1405d8086: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t340;
    *(uint8_t*)0x7fff001fed4e = t341;
    *(uint8_t*)0x7fff001fed4d = t342;
    *(uint8_t*)0x7fff001fed4c = t343;
    *(uint8_t*)0x7fff001fed4b = t344;
    *(uint8_t*)0x7fff001fed4a = t345;
    *(uint8_t*)0x7fff001fed49 = t346;
    *(uint64_t*)0x7fff001fed48 = v3019;

    // 0x1405d809d: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t347;
    *(uint8_t*)0x7fff001feda6 = t348;
    *(uint8_t*)0x7fff001feda5 = t349;
    *(uint8_t*)0x7fff001feda4 = t350;
    *(uint8_t*)0x7fff001feda3 = t351;
    *(uint8_t*)0x7fff001feda2 = t352;
    *(uint8_t*)0x7fff001feda1 = t353;
    *(uint64_t*)0x7fff001feda0 = v3034;

    // 0x1405d80ac: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t354;
    *(uint8_t*)0x7fff001fed66 = t355;
    *(uint8_t*)0x7fff001fed65 = t356;
    *(uint8_t*)0x7fff001fed64 = t357;
    *(uint8_t*)0x7fff001fed63 = t358;
    *(uint8_t*)0x7fff001fed62 = t359;
    *(uint8_t*)0x7fff001fed61 = t360;
    *(uint64_t*)0x7fff001fed60 = v3047;

    // 0x1405d80bb: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t361;
    *(uint8_t*)0x7fff001fee06 = t362;
    *(uint8_t*)0x7fff001fee05 = t363;
    *(uint8_t*)0x7fff001fee04 = t364;
    *(uint8_t*)0x7fff001fee03 = t365;
    *(uint8_t*)0x7fff001fee02 = t366;
    *(uint8_t*)0x7fff001fee01 = t367;
    *(uint64_t*)0x7fff001fee00 = v3060;

    // 0x1405d80c7: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t368;
    *(uint8_t*)0x7fff001fed3e = t369;
    *(uint8_t*)0x7fff001fed3d = t370;
    *(uint8_t*)0x7fff001fed3c = t371;
    *(uint8_t*)0x7fff001fed3b = t372;
    *(uint8_t*)0x7fff001fed3a = t373;
    *(uint8_t*)0x7fff001fed39 = t374;
    *(uint64_t*)0x7fff001fed38 = v3073;

    // 0x1405d80d2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3086;

    // 0x1405d80db: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1405d810c: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1405d8187: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa7efa80a19f03d73;

    // 0x1405d819a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa7efa80a19f03d74;

    // 0x1405d81a1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3323;

    // 0x1405d81ac: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3336;

    // 0x1405d81ba: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3349;

    // 0x1405d81c2: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3364;

    // 0x1405d81c6: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x1405d8228: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3281;

    // 0x1405d822f: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3518;

    // 0x1405d8233: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3032;

    // 0x1405d82a8: cmp esi, 0xb8e8ba
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d82b5: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d82f0: cmp esi, 0xabe79d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d82fb: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d830c: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d8319: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d8348: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x1;
    *(uint8_t*)0x7fff001fed76 = 0x52;
    *(uint8_t*)0x7fff001fed75 = 0xab;
    *(uint8_t*)0x7fff001fed74 = 0xe7;
    *(uint8_t*)0x7fff001fed73 = 0x9d;
    *(uint8_t*)0x7fff001fed72 = 0xb8;
    *(uint8_t*)0x7fff001fed71 = 0xe8;
    *(uint64_t*)0x7fff001fed70 = v3937;

    // 0x1405d8393: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9aaa8b0bc504337c;

    // 0x1405d83c2: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xfe;
    *(uint8_t*)0x7fff001fed7e = 0xbf;
    *(uint8_t*)0x7fff001fed7d = 0x5b;
    *(uint8_t*)0x7fff001fed7c = 0xc6;
    *(uint8_t*)0x7fff001fed7b = 0xc3;
    *(uint8_t*)0x7fff001fed7a = 0x7c;
    *(uint8_t*)0x7fff001fed79 = 0xde;
    *(uint64_t*)0x7fff001fed78 = v4073;

    // 0x1405d84a0: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t375;
    *(uint8_t*)0x7fff001fed6e = t376;
    *(uint8_t*)0x7fff001fed6d = t377;
    *(uint8_t*)0x7fff001fed6c = t378;
    *(uint8_t*)0x7fff001fed6b = t379;
    *(uint8_t*)0x7fff001fed6a = t380;
    *(uint8_t*)0x7fff001fed69 = t381;
    *(uint64_t*)0x7fff001fed68 = v4330;

    // 0x1405d84f6: cmp r9, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x1405d8501: and ecx, esi
    *(bytes<0>*)<sym> = t383;

    // 0x1405d8506: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t384;
    *(uint8_t*)0x7fff001fee16 = t385;
    *(uint8_t*)0x7fff001fee15 = t386;
    *(uint8_t*)0x7fff001fee14 = t387;
    *(uint8_t*)0x7fff001fee13 = t388;
    *(uint8_t*)0x7fff001fee12 = t389;
    *(uint8_t*)0x7fff001fee11 = t390;
    *(uint64_t*)0x7fff001fee10 = v4447;

    // 0x1405d85c3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4664;

    // 0x1405d8621: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7ed78ea244cda30;

    // 0x1405d8636: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4790;

    // 0x1405d8784: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5188;

    // 0x1405d87c8: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0xe7;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0xe8;
    *(uint64_t*)0x7fff001ff008 = v3994;

    // 0x1405d87d9: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t391;
    *(uint8_t*)0x7fff001fedee = t392;
    *(uint8_t*)0x7fff001feded = t393;
    *(uint8_t*)0x7fff001fedec = t394;
    *(uint8_t*)0x7fff001fedeb = t395;
    *(uint8_t*)0x7fff001fedea = t396;
    *(uint8_t*)0x7fff001fede9 = t397;
    *(uint64_t*)0x7fff001fede8 = v5294;

    // 0x1405d88cc: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5276;

    // 0x1405d8951: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
    *(uint64_t*)0x7fff001fee20 = v5753;

    // 0x1405d896b: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5791;

    // 0x1405d89a3: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5685;

    // 0x1405d89be: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t405;
    *(uint8_t*)0x7fff001fedd6 = t406;
    *(uint8_t*)0x7fff001fedd5 = t407;
    *(uint8_t*)0x7fff001fedd4 = t408;
    *(uint8_t*)0x7fff001fedd3 = t409;
    *(uint8_t*)0x7fff001fedd2 = t410;
    *(uint8_t*)0x7fff001fedd1 = t411;
    *(uint64_t*)0x7fff001fedd0 = v5920;

    // 0x1405d89c5: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5747;

    // 0x1405d89d9: test rax, rax
    *(bytes<0>*)<sym> = v5567;

    // 0x1405d89df: and ebx, edx
    *(bytes<0>*)<sym> = t412;

    // 0x1405d89e7: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t413;
    *(uint8_t*)0x7fff001fed8e = t414;
    *(uint8_t*)0x7fff001fed8d = t415;
    *(uint8_t*)0x7fff001fed8c = t416;
    *(uint8_t*)0x7fff001fed8b = t417;
    *(uint8_t*)0x7fff001fed8a = t418;
    *(uint8_t*)0x7fff001fed89 = t419;
    *(uint64_t*)0x7fff001fed88 = v5997;

    // 0x1405d89f8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t420;
    *(uint8_t*)0x7fff001fedce = t421;
    *(uint8_t*)0x7fff001fedcd = t422;
    *(uint8_t*)0x7fff001fedcc = t423;
    *(uint8_t*)0x7fff001fedcb = t424;
    *(uint8_t*)0x7fff001fedca = t425;
    *(uint8_t*)0x7fff001fedc9 = t426;
    *(uint64_t*)0x7fff001fedc8 = v6021;

    // 0x1405d8a02: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6042;

    // 0x1405d8a1f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t427;
    *(uint8_t*)0x7fff001fedde = t428;
    *(uint8_t*)0x7fff001feddd = t429;
    *(uint8_t*)0x7fff001feddc = t430;
    *(uint8_t*)0x7fff001feddb = t431;
    *(uint8_t*)0x7fff001fedda = t432;
    *(uint8_t*)0x7fff001fedd9 = t433;
    *(uint64_t*)0x7fff001fedd8 = v6072;

    // 0x1405d8a2d: or eax, r15d
    *(bytes<0>*)<sym> = t434;

    // 0x1405d8a30: lea esi, [r12 + r15]
    *(bytes<0>*)<sym> = t434;

    // 0x1405d8a3e: mov eax, r15d
    *(bytes<0>*)<sym> = t434;

    // 0x1405d8a41: and eax, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x1405d8a43: and r8d, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x1405d8a4f: mov edi, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x1405d8a51: and edi, ebx
    *(bytes<0>*)<sym> = t438;

    // 0x1405d8a5a: lea r9d, [rdx + rcx]
    *(bytes<0>*)<sym> = t437;

    // 0x1405d8a5e: or ecx, edx
    *(bytes<0>*)<sym> = t437;

    // 0x1405d8a63: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d8a6c: cmp esi, r8d
    *(bytes<0>*)<sym> = t439;

    // 0x1405d8a72: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = t440;
    *(uint32_t*)0x7fff001fee2c = t441;

    // 0x1405d8a7e: sub r9d, eax
    *(bytes<0>*)<sym> = t442;

    // 0x1405d8a8b: and r8d, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x1405d8a8e: and r10d, ebx
    *(bytes<0>*)<sym> = t444;

    // 0x1405d8a9c: mov eax, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x1405d8a9f: and eax, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x1405d8aa1: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = t447;
    *(uint8_t*)0x7fff001fedc2 = t448;
    *(uint8_t*)0x7fff001fedc1 = t449;
    *(uint8_t*)0x7fff001fedc0 = t450;
    *(uint32_t*)0x7fff001fedc0 = v6303;

    // 0x1405d8aa4: lea eax, [r12 + r11]
    *(bytes<0>*)<sym> = t445;

    // 0x1405d8aa8: or r11d, r12d
    *(bytes<0>*)<sym> = t445;

    // 0x1405d8aae: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d8ab5: mov dword ptr [rbp - 0x6c], r13d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1405d8abe: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d8ad3: cmp r10d, r8d
    *(bytes<0>*)<sym> = t451;

    // 0x1405d8ada: mov r10d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t441;

    // 0x1405d8ade: add ecx, r10d
    *(bytes<0>*)<sym> = t452;

    // 0x1405d8ae1: neg ecx
    *(bytes<0>*)<sym> = t453;

    // 0x1405d8ae6: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t454;

    // 0x1405d8afd: mov esi, r9d
    *(bytes<0>*)<sym> = t455;

    // 0x1405d8b00: and esi, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x1405d8b03: or esi, r13d
    *(bytes<0>*)<sym> = t457;

    // 0x1405d8b0b: and r10d, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x1405d8b11: sub eax, esi
    *(bytes<0>*)<sym> = t459;

    // 0x1405d8b13: and ebx, eax
    *(bytes<0>*)<sym> = t460;

    // 0x1405d8b2b: mov ecx, r15d
    *(bytes<0>*)<sym> = t461;

    // 0x1405d8b36: cmp dword ptr [rbp - 0x70], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d8b47: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405d8b58: cmp ebx, r10d
    *(bytes<0>*)<sym> = t462;

    // 0x1405d8b7b: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t463;
    *(uint8_t*)0x7fff001fee46 = t464;
    *(uint8_t*)0x7fff001fee45 = t465;
    *(uint8_t*)0x7fff001fee44 = t466;
    *(uint8_t*)0x7fff001fee43 = t467;
    *(uint8_t*)0x7fff001fee42 = t468;
    *(uint8_t*)0x7fff001fee41 = t469;
    *(uint64_t*)0x7fff001fee40 = v6650;

    // 0x1405d8b83: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t470;
    *(uint8_t*)0x7fff001fee4e = t471;
    *(uint8_t*)0x7fff001fee4d = t472;
    *(uint8_t*)0x7fff001fee4c = t473;
    *(uint8_t*)0x7fff001fee4b = t474;
    *(uint8_t*)0x7fff001fee4a = t475;
    *(uint8_t*)0x7fff001fee49 = t476;
    *(uint64_t*)0x7fff001fee48 = v6663;

    // 0x1405d8b8c: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t477;
    *(uint8_t*)0x7fff001fee76 = t478;
    *(uint8_t*)0x7fff001fee75 = t479;
    *(uint8_t*)0x7fff001fee74 = t480;
    *(uint8_t*)0x7fff001fee73 = t481;
    *(uint8_t*)0x7fff001fee72 = t482;
    *(uint8_t*)0x7fff001fee71 = t483;
    *(uint64_t*)0x7fff001fee70 = v6676;

    // 0x1405d8b95: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t484;
    *(uint8_t*)0x7fff001feece = t485;
    *(uint8_t*)0x7fff001feecd = t486;
    *(uint8_t*)0x7fff001feecc = t487;
    *(uint8_t*)0x7fff001feecb = t488;
    *(uint8_t*)0x7fff001feeca = t489;
    *(uint8_t*)0x7fff001feec9 = t490;
    *(uint64_t*)0x7fff001feec8 = v6689;

    // 0x1405d8ba7: add esi, r11d
    *(bytes<0>*)<sym> = t491;

    // 0x1405d8baa: neg esi
    *(bytes<0>*)<sym> = t492;

    // 0x1405d8bac: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t493;

    // 0x1405d8bbf: movzx edx, sil
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x1405d8be7: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t496;
    *(uint8_t*)0x7fff001fef2e = t497;
    *(uint8_t*)0x7fff001fef2d = t498;
    *(uint8_t*)0x7fff001fef2c = t499;
    *(uint8_t*)0x7fff001fef2b = t500;
    *(uint8_t*)0x7fff001fef2a = t501;
    *(uint8_t*)0x7fff001fef29 = t502;
    *(uint64_t*)0x7fff001fef28 = v6803;

    // 0x1405d8c5d: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t503;
    *(uint8_t*)0x7fff001fef36 = t504;
    *(uint8_t*)0x7fff001fef35 = t505;
    *(uint8_t*)0x7fff001fef34 = t506;
    *(uint8_t*)0x7fff001fef33 = t507;
    *(uint8_t*)0x7fff001fef32 = t508;
    *(uint8_t*)0x7fff001fef31 = t509;
    *(uint64_t*)0x7fff001fef30 = v6960;

    // 0x1405d8c82: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t510;
    *(uint8_t*)0x7fff001fef66 = t511;
    *(uint8_t*)0x7fff001fef65 = t512;
    *(uint8_t*)0x7fff001fef64 = t513;
    *(uint8_t*)0x7fff001fef63 = t514;
    *(uint8_t*)0x7fff001fef62 = t515;
    *(uint8_t*)0x7fff001fef61 = t516;
    *(uint64_t*)0x7fff001fef60 = v6991;

    // 0x1405d8ca2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t517;
    *(uint8_t*)0x7fff001fefb6 = t518;
    *(uint8_t*)0x7fff001fefb5 = t519;
    *(uint8_t*)0x7fff001fefb4 = t520;
    *(uint8_t*)0x7fff001fefb3 = t521;
    *(uint8_t*)0x7fff001fefb2 = t522;
    *(uint8_t*)0x7fff001fefb1 = t523;
    *(uint64_t*)0x7fff001fefb0 = v7026;

    // 0x1405d8d3a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf5;
    *(uint8_t*)0x7fff001fefde = 0x4e;
    *(uint8_t*)0x7fff001fefdd = 0xea;
    *(uint8_t*)0x7fff001fefdc = 0x9d;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x25;
    *(uint8_t*)0x7fff001fefd9 = 0x8e;
    *(uint64_t*)0x7fff001fefd8 = v7187;

    // 0x1405d8d49: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t524;
    *(uint8_t*)0x7fff001fefe6 = t525;
    *(uint8_t*)0x7fff001fefe5 = t526;
    *(uint8_t*)0x7fff001fefe4 = t527;
    *(uint8_t*)0x7fff001fefe3 = t528;
    *(uint8_t*)0x7fff001fefe2 = t529;
    *(uint8_t*)0x7fff001fefe1 = t530;
    *(uint64_t*)0x7fff001fefe0 = v7206;

    // 0x1403c79d9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1403c79de;

    // 0x1403c79e6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x1403c79ea;

    // 0x152abe79db8e8ba: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t531;
    *(uint8_t*)0x152abe79db8e8ba = t531;

    // 0x152abe79db8e8bc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t532;
    *(uint8_t*)0x152abe79db8e8ba = t532;

    // 0x152abe79db8e8be: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t533;
    *(uint8_t*)0x152abe79db8e8ba = t533;

    // 0x152abe79db8e8c0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t534;
    *(uint8_t*)0x152abe79db8e8ba = t534;

    // 0x152abe79db8e8c2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t535;
    *(uint8_t*)0x152abe79db8e8ba = t535;

    // 0x152abe79db8e8c4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t536;
    *(uint8_t*)0x152abe79db8e8ba = t536;

    // 0x152abe79db8e8c6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t537;
    *(uint8_t*)0x152abe79db8e8ba = t537;

    // 0x152abe79db8e8c8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t538;
    *(uint8_t*)0x152abe79db8e8ba = t538;

    // 0x152abe79db8e8ca: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t539;
    *(uint8_t*)0x152abe79db8e8ba = t539;

    // 0x152abe79db8e8cc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t540;
    *(uint8_t*)0x152abe79db8e8ba = t540;

    // 0x152abe79db8e8ce: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t541;
    *(uint8_t*)0x152abe79db8e8ba = t541;

    // 0x152abe79db8e8d0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t542;
    *(uint8_t*)0x152abe79db8e8ba = t542;

    // 0x152abe79db8e8d2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t543;
    *(uint8_t*)0x152abe79db8e8ba = t543;

    // 0x152abe79db8e8d4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t544;
    *(uint8_t*)0x152abe79db8e8ba = t544;

    // 0x152abe79db8e8d6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t545;
    *(uint8_t*)0x152abe79db8e8ba = t545;

    // 0x152abe79db8e8d8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t546;
    *(uint8_t*)0x152abe79db8e8ba = t546;

    // 0x152abe79db8e8da: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t547;
    *(uint8_t*)0x152abe79db8e8ba = t547;

    // 0x152abe79db8e8dc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t548;
    *(uint8_t*)0x152abe79db8e8ba = t548;

    // 0x152abe79db8e8de: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t549;
    *(uint8_t*)0x152abe79db8e8ba = t549;

    // 0x152abe79db8e8e0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t550;
    *(uint8_t*)0x152abe79db8e8ba = t550;

    // 0x152abe79db8e8e2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t551;
    *(uint8_t*)0x152abe79db8e8ba = t551;

    // 0x152abe79db8e8e4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t552;
    *(uint8_t*)0x152abe79db8e8ba = t552;

    // 0x152abe79db8e8e6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t553;
    *(uint8_t*)0x152abe79db8e8ba = t553;

    // 0x152abe79db8e8e8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t554;
    *(uint8_t*)0x152abe79db8e8ba = t554;

    // 0x152abe79db8e8ea: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t555;
    *(uint8_t*)0x152abe79db8e8ba = t555;

    // 0x152abe79db8e8ec: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t556;
    *(uint8_t*)0x152abe79db8e8ba = t556;

    // 0x152abe79db8e8ee: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t557;
    *(uint8_t*)0x152abe79db8e8ba = t557;

    // 0x152abe79db8e8f0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t558;
    *(uint8_t*)0x152abe79db8e8ba = t558;

    // 0x152abe79db8e8f2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t559;
    *(uint8_t*)0x152abe79db8e8ba = t559;

    // 0x152abe79db8e8f4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t560;
    *(uint8_t*)0x152abe79db8e8ba = t560;

    // 0x152abe79db8e8f6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t561;
    *(uint8_t*)0x152abe79db8e8ba = t561;

    // 0x152abe79db8e8f8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t562;
    *(uint8_t*)0x152abe79db8e8ba = t562;

    // 0x152abe79db8e8fa: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t563;
    *(uint8_t*)0x152abe79db8e8ba = t563;

    // 0x152abe79db8e8fc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t564;
    *(uint8_t*)0x152abe79db8e8ba = t564;

    // 0x152abe79db8e8fe: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t565;
    *(uint8_t*)0x152abe79db8e8ba = t565;

    // 0x152abe79db8e900: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t566;
    *(uint8_t*)0x152abe79db8e8ba = t566;

    // 0x152abe79db8e902: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t567;
    *(uint8_t*)0x152abe79db8e8ba = t567;

    // 0x152abe79db8e904: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t568;
    *(uint8_t*)0x152abe79db8e8ba = t568;

    // 0x152abe79db8e906: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t569;
    *(uint8_t*)0x152abe79db8e8ba = t569;

    // 0x152abe79db8e908: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t570;
    *(uint8_t*)0x152abe79db8e8ba = t570;

    // 0x152abe79db8e90a: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t571;
    *(uint8_t*)0x152abe79db8e8ba = t571;

    // 0x152abe79db8e90c: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t572;
    *(uint8_t*)0x152abe79db8e8ba = t572;

    // 0x152abe79db8e90e: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t573;
    *(uint8_t*)0x152abe79db8e8ba = t573;
```

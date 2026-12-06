# Devirtualized pseudocode — chain driver_140409d35

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140409d35` |
| seed | `0x2114a0ac7f9e7b0e` |
| insns_emulated | `3470` |
| expected_insns | `830` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x189c8a9ef254f05d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 785 |
| raw mem_writes | 6224 |
| stmts after lifting | 1937 |
| constant-only writes before fold | 1088 |
| constant-only writes after fold  | 1088 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 540 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.30 |

## Final register state (meta.final_regs)

```
   rax = 0x189c8a9ef254dc39
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x189c8a9ef254f05f
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3788)
    t2 = zext<?>(v3815)
    t3 = (v4476 * v3838)
    t4 = (v4484 ^ v4457)
    t5 = (v4488 + v4497)
    t6 = (v4531 - v4504)
    t7 = (v4523 + v4533)
    t8 = (v4649 + v4504)
    t9 = (v5041 - v5033)
   t10 = (v5051 + v5043)
   t11 = (v5061 + v5033)
   t12 = (v5063 + v5073)
   t13 = (v5278 ^ v5274)
   t14 = (v5280 * v5274)
   t15 = (v5291 >> 0x3c)
   t16 = (v5300 >> 0x20)
   t17 = (v5302 >> (zext<64>(extract<7:0>(v5293)) & 0x3f))
   t18 = (v5309 ^ v5287)
   t19 = (v5325 ^ v5323)
   t20 = (v5327 * v5323)
   t21 = (v5338 >> 0x3c)
   t22 = (v5347 >> 0x20)
   t23 = (v5349 >> (zext<64>(extract<7:0>(v5340)) & 0x3f))
   t24 = (v5316 * v5274)
   t25 = (v5356 ^ v5334)
   t26 = (v5367 * v5323)
   t27 = (v5363 ^ v5374)
   t28 = (v5387 ^ v5385)
   t29 = (v5389 * v5385)
   t30 = (v5400 >> 0x3c)
   t31 = (v5409 >> 0x20)
   t32 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
   t33 = (v5425 ^ v5378)
   t34 = (v5418 ^ v5396)
   t35 = (v5434 * v5385)
   t36 = (v5441 ^ v5374)
   t37 = (v5452 ^ v5445)
   t38 = (v5454 | v5427)
   t39 = (v5470 ^ v5468)
   t40 = (v5472 * v5468)
   t41 = (v5483 >> 0x3c)
   t42 = (v5492 >> 0x20)
   t43 = (v5494 >> (zext<64>(extract<7:0>(v5485)) & 0x3f))
   t44 = (v5501 ^ v5479)
   t45 = (v5508 * v5468)
   t46 = (v5515 ^ v5374)
   t47 = (v5526 ^ v5519)
   t48 = (v5528 | v5461)
   t49 = concat(0x0, ((v5568 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v5574)
   t51 = (v5586 ^ v5584)
   t52 = (v5588 * v5584)
   t53 = (v5599 >> 0x3c)
   t54 = (v5608 >> 0x20)
   t55 = (v5610 >> (zext<64>(extract<7:0>(v5601)) & 0x3f))
   t56 = (v5617 ^ v5595)
   t57 = (v5624 * v5584)
   t58 = (v5631 ^ v5374)
   t59 = (v5635 - v5226)
   t60 = (v5642 - v5252)
   t61 = (v5650 - v5559)
   t62 = (v5666 + v5658)
   t63 = (v5668 * v5582)
   t64 = (v5710 + v5740)
   t65 = -(v5763)
   t66 = (v5799 - v5763)
   t67 = (v5801 - v5782)
   t68 = (v5817 + v5782)
   t69 = (v5763 + v5821)
   t70 = -(v5821)
   t71 = (v5837 * v5582)
   t72 = (v5845 + v5829)
   t73 = (v5889 - v5887)
   t74 = -(v5887)
   t75 = (v5905 - v5899)
   t76 = (v5932 + v5899)
   t77 = (v5887 + v5936)
   t78 = -(v5936)
   t79 = (v5952 * v5582)
   t80 = (v5971 + v5944)
   t81 = (v6044 | v5582)
   t82 = (v6051 * v5987)
   t83 = zext<?>(v6074)
   t84 = zext<?>(v6082)
   t85 = zext<?>(v6097)
   t86 = zext<?>(v6100)
   t87 = zext<?>(v6108)
   t88 = (v6123 >> 0x1c)
   t89 = zext<?>(v6132)
   t90 = zext<?>(v6135)
   t91 = zext<?>(v6152)
   t92 = zext<?>(v6155)
   t93 = concat(0x0, (((~(v6189) & ~(v6193)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v6207)
   t95 = zext<?>(v6223)
   t96 = zext<?>(v6232)
   t97 = (v6224 << 0x1c)
   t98 = (v6254 >> 0x38)
   t99 = concat(0x0, extract<7:0>(v6256))
  t100 = concat(extract<63:8>(v6136), 0x0)
  t101 = concat(extract<63:8>(v6343), (((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v6380)
  t103 = zext<?>(v6389)
  t104 = concat(extract<63:8>(v6390), ((v6403 == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, ((((~(v6189) & ~(v6193)) == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0)))
  t106 = concat(0x0, (((((~(v6189) & ~(v6193)) == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0)) | (((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0)))
  t107 = concat(0x0, ((((((~(v6189) & ~(v6193)) == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0)) | (((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6256)))
  t108 = concat(0x0, (extract<7:0>(v6256) - ((((((~(v6189) & ~(v6193)) == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0)) | (((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6256))))
  t109 = (v6453 & v6247)
  t110 = zext<?>(v6463)
  t111 = (v6464 << 0x38)
  t112 = (v6455 | v6466)
  t113 = (v6511 | v6513)
  t114 = (v6531 - v6473)
  t115 = (v6533 * v6524)
  t116 = (v6541 + v6473)
  t117 = (v6473 - v6553)
  t118 = (v6569 - v6553)
  t119 = (v6571 - v6565)
  t120 = (v6587 + v6565)
  t121 = (v6553 + v6591)
  t122 = -(v6591)
  t123 = (v6607 * v6509)
  t124 = (v6615 + v6599)
  t125 = (v6665 | v6645)
  t126 = (v6672 * v6683)
  t127 = (v6707 * v6654)
  t128 = (v6715 + v6705)
  t129 = -(v6760)
  t130 = (v6776 - v6772)
  t131 = (v6792 + v6772)
  t132 = (v6760 + v6796)
  t133 = -(v6796)
  t134 = (v6812 * v6509)
  t135 = (v6820 + v6804)
  t136 = (v6938 * v6515)
  t137 = (v6958 + v6946)
  t138 = (v6974 + v6966)
  t139 = (v6976 + v6330)
  t140 = extract<63:56>(v2048)
  t141 = extract<55:48>(v2048)
  t142 = extract<47:40>(v2048)
  t143 = extract<39:32>(v2048)
  t144 = extract<31:24>(v2048)
  t145 = extract<23:16>(v2048)
  t146 = extract<15:8>(v2048)
  t147 = extract<63:56>(v2050)
  t148 = extract<55:48>(v2050)
  t149 = extract<47:40>(v2050)
  t150 = extract<39:32>(v2050)
  t151 = extract<31:24>(v2050)
  t152 = extract<23:16>(v2050)
  t153 = extract<15:8>(v2050)
  t154 = extract<63:56>(v2054)
  t155 = extract<55:48>(v2054)
  t156 = extract<47:40>(v2054)
  t157 = extract<39:32>(v2054)
  t158 = extract<31:24>(v2054)
  t159 = extract<23:16>(v2054)
  t160 = extract<15:8>(v2054)
  t161 = extract<63:56>(v2058)
  t162 = extract<55:48>(v2058)
  t163 = extract<47:40>(v2058)
  t164 = extract<39:32>(v2058)
  t165 = extract<31:24>(v2058)
  t166 = extract<23:16>(v2058)
  t167 = extract<15:8>(v2058)
  t168 = extract<63:56>(v2056)
  t169 = extract<55:48>(v2056)
  t170 = extract<47:40>(v2056)
  t171 = extract<39:32>(v2056)
  t172 = extract<31:24>(v2056)
  t173 = extract<23:16>(v2056)
  t174 = extract<15:8>(v2056)
  t175 = extract<63:56>(v2051)
  t176 = extract<55:48>(v2051)
  t177 = extract<47:40>(v2051)
  t178 = extract<39:32>(v2051)
  t179 = extract<31:24>(v2051)
  t180 = extract<23:16>(v2051)
  t181 = extract<15:8>(v2051)
  t182 = extract<63:56>(v2053)
  t183 = extract<55:48>(v2053)
  t184 = extract<47:40>(v2053)
  t185 = extract<39:32>(v2053)
  t186 = extract<31:24>(v2053)
  t187 = extract<23:16>(v2053)
  t188 = extract<15:8>(v2053)
  t189 = extract<63:56>(v2055)
  t190 = extract<55:48>(v2055)
  t191 = extract<47:40>(v2055)
  t192 = extract<39:32>(v2055)
  t193 = extract<31:24>(v2055)
  t194 = extract<23:16>(v2055)
  t195 = extract<15:8>(v2055)
  t196 = extract<63:56>(v2057)
  t197 = extract<55:48>(v2057)
  t198 = extract<47:40>(v2057)
  t199 = extract<39:32>(v2057)
  t200 = extract<31:24>(v2057)
  t201 = extract<23:16>(v2057)
  t202 = extract<15:8>(v2057)
  t203 = extract<63:56>(v2403)
  t204 = extract<55:48>(v2403)
  t205 = extract<47:40>(v2403)
  t206 = extract<39:32>(v2403)
  t207 = extract<31:24>(v2403)
  t208 = extract<23:16>(v2403)
  t209 = extract<15:8>(v2403)
  t210 = extract<63:56>(v2059)
  t211 = extract<55:48>(v2059)
  t212 = extract<47:40>(v2059)
  t213 = extract<39:32>(v2059)
  t214 = extract<31:24>(v2059)
  t215 = extract<23:16>(v2059)
  t216 = extract<15:8>(v2059)
  t217 = extract<63:56>(v2049)
  t218 = extract<55:48>(v2049)
  t219 = extract<47:40>(v2049)
  t220 = extract<39:32>(v2049)
  t221 = extract<31:24>(v2049)
  t222 = extract<23:16>(v2049)
  t223 = extract<15:8>(v2049)
  t224 = extract<63:56>(v3708)
  t225 = extract<55:48>(v3708)
  t226 = extract<47:40>(v3708)
  t227 = extract<39:32>(v3708)
  t228 = extract<31:24>(v3708)
  t229 = extract<23:16>(v3708)
  t230 = extract<15:8>(v3708)
  t231 = extract<63:56>(v3721)
  t232 = extract<55:48>(v3721)
  t233 = extract<47:40>(v3721)
  t234 = extract<39:32>(v3721)
  t235 = extract<31:24>(v3721)
  t236 = extract<23:16>(v3721)
  t237 = extract<15:8>(v3721)
  t238 = extract<63:56>(v3734)
  t239 = extract<55:48>(v3734)
  t240 = extract<47:40>(v3734)
  t241 = extract<39:32>(v3734)
  t242 = extract<31:24>(v3734)
  t243 = extract<23:16>(v3734)
  t244 = extract<15:8>(v3734)
  t245 = extract<63:56>(v3747)
  t246 = extract<55:48>(v3747)
  t247 = extract<47:40>(v3747)
  t248 = extract<39:32>(v3747)
  t249 = extract<31:24>(v3747)
  t250 = extract<23:16>(v3747)
  t251 = extract<15:8>(v3747)
  t252 = extract<63:56>(v3762)
  t253 = extract<55:48>(v3762)
  t254 = extract<47:40>(v3762)
  t255 = extract<39:32>(v3762)
  t256 = extract<31:24>(v3762)
  t257 = extract<23:16>(v3762)
  t258 = extract<15:8>(v3762)
  t259 = extract<63:56>(v3775)
  t260 = extract<55:48>(v3775)
  t261 = extract<47:40>(v3775)
  t262 = extract<39:32>(v3775)
  t263 = extract<31:24>(v3775)
  t264 = extract<23:16>(v3775)
  t265 = extract<15:8>(v3775)
  t266 = extract<31:0>(v2057)
  t267 = extract<63:56>(v3789)
  t268 = extract<55:48>(v3789)
  t269 = extract<47:40>(v3789)
  t270 = extract<39:32>(v3789)
  t271 = extract<63:56>(v3802)
  t272 = extract<55:48>(v3802)
  t273 = extract<47:40>(v3802)
  t274 = extract<39:32>(v3802)
  t275 = extract<31:24>(v3802)
  t276 = extract<23:16>(v3802)
  t277 = extract<15:8>(v3802)
  t278 = extract<31:0>(v2059)
  t279 = extract<63:56>(v3825)
  t280 = extract<55:48>(v3825)
  t281 = extract<47:40>(v3825)
  t282 = extract<39:32>(v3825)
  t283 = extract<31:24>(v3825)
  t284 = extract<23:16>(v3825)
  t285 = extract<15:8>(v3825)
  t286 = extract<63:56>(v3838)
  t287 = extract<55:48>(v3838)
  t288 = extract<47:40>(v3838)
  t289 = extract<39:32>(v3838)
  t290 = extract<31:24>(v3838)
  t291 = extract<23:16>(v3838)
  t292 = extract<15:8>(v3838)
  t293 = extract<7:0>(v2059)
  t294 = extract<63:56>(v5077)
  t295 = extract<55:48>(v5077)
  t296 = extract<47:40>(v5077)
  t297 = extract<39:32>(v5077)
  t298 = extract<31:24>(v5077)
  t299 = extract<23:16>(v5077)
  t300 = extract<15:8>(v5077)
  t301 = (extract<31:0>(v5572) & 0x1)
  t302 = extract<63:56>(v5744)
  t303 = extract<55:48>(v5744)
  t304 = extract<47:40>(v5744)
  t305 = extract<39:32>(v5744)
  t306 = extract<31:24>(v5744)
  t307 = extract<23:16>(v5744)
  t308 = extract<15:8>(v5744)
  t309 = extract<63:56>(v5849)
  t310 = extract<55:48>(v5849)
  t311 = extract<47:40>(v5849)
  t312 = extract<39:32>(v5849)
  t313 = extract<31:24>(v5849)
  t314 = extract<23:16>(v5849)
  t315 = extract<15:8>(v5849)
  t316 = extract<63:56>(v5582)
  t317 = extract<55:48>(v5582)
  t318 = extract<47:40>(v5582)
  t319 = extract<39:32>(v5582)
  t320 = extract<31:24>(v5574)
  t321 = extract<23:16>(v5574)
  t322 = extract<15:8>(v5574)
  t323 = extract<31:0>(v6072)
  t324 = (v6097 & 0xfffffff)
  t325 = (v6082 & 0xfffffff)
  t326 = extract<31:0>(v6125)
  t327 = (v6132 & 0xfffffff)
  t328 = -(v6108)
  t329 = (v6152 & 0xfffffff)
  t330 = -(extract<31:0>(v6195))
  t331 = (0xfffffff & v6223)
  t332 = (v6232 - v6207)
  t333 = extract<63:56>(v6330)
  t334 = extract<55:48>(v6330)
  t335 = extract<47:40>(v6330)
  t336 = extract<39:32>(v6330)
  t337 = extract<31:24>(v6330)
  t338 = extract<23:16>(v6330)
  t339 = extract<15:8>(v6330)
  t340 = extract<63:56>(v6343)
  t341 = extract<55:48>(v6343)
  t342 = extract<47:40>(v6343)
  t343 = extract<39:32>(v6343)
  t344 = extract<31:24>(v6343)
  t345 = extract<23:16>(v6343)
  t346 = extract<15:8>(v6343)
  t347 = extract<63:56>(v5975)
  t348 = extract<55:48>(v5975)
  t349 = extract<47:40>(v5975)
  t350 = extract<39:32>(v5975)
  t351 = extract<31:24>(v5975)
  t352 = extract<23:16>(v5975)
  t353 = extract<15:8>(v5975)
  t354 = extract<63:56>(v6062)
  t355 = extract<55:48>(v6062)
  t356 = extract<47:40>(v6062)
  t357 = extract<39:32>(v6062)
  t358 = extract<31:24>(v6062)
  t359 = extract<23:16>(v6062)
  t360 = extract<15:8>(v6062)
  t361 = (v6155 + extract<31:0>(v6195))
  t362 = -(v6380)
  t363 = (v6389 & 0xfffffff)
  t364 = (extract<7:0>(v6256) - ((((((~(v6189) & ~(v6193)) == 1) ? 0x1 : 0x0) & ((v6403 == 1) ? 0x1 : 0x0)) | (((~(v6322) & ~(v6326)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6256)))
  t365 = zext<?>(v6462)
  t366 = extract<63:56>(v6619)
  t367 = extract<55:48>(v6619)
  t368 = extract<47:40>(v6619)
  t369 = extract<39:32>(v6619)
  t370 = extract<31:24>(v6619)
  t371 = extract<23:16>(v6619)
  t372 = extract<15:8>(v6619)
  t373 = extract<63:56>(v6719)
  t374 = extract<55:48>(v6719)
  t375 = extract<47:40>(v6719)
  t376 = extract<39:32>(v6719)
  t377 = extract<31:24>(v6719)
  t378 = extract<23:16>(v6719)
  t379 = extract<15:8>(v6719)
  t380 = extract<63:56>(v6695)
  t381 = extract<55:48>(v6695)
  t382 = extract<47:40>(v6695)
  t383 = extract<39:32>(v6695)
  t384 = extract<31:24>(v6695)
  t385 = extract<23:16>(v6695)
  t386 = extract<15:8>(v6695)
  t387 = extract<63:56>(v6545)
  t388 = extract<55:48>(v6545)
  t389 = extract<47:40>(v6545)
  t390 = extract<39:32>(v6545)
  t391 = extract<31:24>(v6545)
  t392 = extract<23:16>(v6545)
  t393 = extract<15:8>(v6545)
  t394 = extract<63:56>(v6824)
  t395 = extract<55:48>(v6824)
  t396 = extract<47:40>(v6824)
  t397 = extract<39:32>(v6824)
  t398 = extract<31:24>(v6824)
  t399 = extract<23:16>(v6824)
  t400 = extract<15:8>(v6824)
  t401 = extract<7:0>(v7052)
  t402 = (0x2 * extract<7:0>(v7052))
  t403 = (0x3 * extract<7:0>(v7052))
  t404 = (0x4 * extract<7:0>(v7052))
  t405 = (0x5 * extract<7:0>(v7052))
  t406 = (0x6 * extract<7:0>(v7052))
  t407 = (0x7 * extract<7:0>(v7052))
  t408 = (0x8 * extract<7:0>(v7052))
  t409 = (0x9 * extract<7:0>(v7052))
  t410 = (0xa * extract<7:0>(v7052))
  t411 = (0xb * extract<7:0>(v7052))
  t412 = (0xc * extract<7:0>(v7052))
  t413 = (0xd * extract<7:0>(v7052))
  t414 = (0xe * extract<7:0>(v7052))
  t415 = (0xf * extract<7:0>(v7052))
  t416 = (0x10 * extract<7:0>(v7052))
  t417 = (0x11 * extract<7:0>(v7052))
  t418 = (0x12 * extract<7:0>(v7052))
  t419 = (0x13 * extract<7:0>(v7052))
  t420 = (0x14 * extract<7:0>(v7052))
  t421 = (0x15 * extract<7:0>(v7052))
  t422 = (0x16 * extract<7:0>(v7052))
  t423 = (0x17 * extract<7:0>(v7052))
  t424 = (0x18 * extract<7:0>(v7052))
  t425 = (0x19 * extract<7:0>(v7052))
  t426 = (0x1a * extract<7:0>(v7052))
  t427 = (0x1b * extract<7:0>(v7052))
  t428 = (0x1c * extract<7:0>(v7052))
  t429 = (0x1d * extract<7:0>(v7052))
  t430 = (0x1e * extract<7:0>(v7052))
  t431 = (0x1f * extract<7:0>(v7052))
  t432 = (0x20 * extract<7:0>(v7052))
  t433 = (0x21 * extract<7:0>(v7052))
  t434 = (0x22 * extract<7:0>(v7052))
  t435 = (0x23 * extract<7:0>(v7052))
  t436 = (0x24 * extract<7:0>(v7052))
  t437 = (0x25 * extract<7:0>(v7052))
  t438 = (0x26 * extract<7:0>(v7052))
  t439 = (0x27 * extract<7:0>(v7052))
  t440 = (0x28 * extract<7:0>(v7052))
  t441 = (0x29 * extract<7:0>(v7052))
  t442 = (0x2a * extract<7:0>(v7052))
  t443 = (0x2b * extract<7:0>(v7052))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426a7266: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aa9af9: mov rbp, rsp
    rbp = v2770;

    // 0x140aa9b03: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140aa9b0f: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140aa9b17: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140aa9b50: mov r8, r14
    r8 = v2805;

    // 0x140aa9b53: xor r8, rdi
    r8 = v2846;

    // 0x140aa9b5a: mov rcx, r8
    rcx = v2857;

    // 0x140aa9b61: mov rdx, r8
    rdx = v2857;

    // 0x140aa9b75: mov r10, r14
    r10 = v2805;

    // 0x140aa9b78: xor r10, r9
    r10 = v2886;

    // 0x140aa9b7f: mov rcx, r10
    rcx = v2897;

    // 0x140aa9b86: mov rax, r10
    rax = v2897;

    // 0x140aa9ba1: mov r9, rax
    r9 = v2944;

    // 0x140aa9bc2: mov rdi, r14
    rdi = v2805;

    // 0x140aa9bc5: xor rdi, rdx
    rdi = v2977;

    // 0x140aa9bcc: mov rcx, rdi
    rcx = v2988;

    // 0x140aa9bd3: mov r8, rdi
    r8 = v2988;

    // 0x140aa9be7: mov r10, r9
    r10 = v2955;

    // 0x140aa9c01: or rcx, rax
    rcx = v2959;

    // 0x140aa9c11: mov r8, r14
    r8 = v2805;

    // 0x140aa9c14: xor r8, rdi
    r8 = v3077;

    // 0x140aa9c1b: mov rcx, r8
    rcx = v3088;

    // 0x140aa9c22: mov r9, r8
    r9 = v3088;

    // 0x140aa9c58: imul rsi, rax
    rsi = v2838;

    // 0x140aa9cb5: mov rax, rdx
    rax = v3288;

    // 0x140aa9cc6: mov r8, r14
    r8 = v2805;

    // 0x140aa9cc9: xor r8, rdi
    r8 = v3303;

    // 0x140aa9cd0: mov rcx, r8
    rcx = v3314;

    // 0x140aa9cd7: mov rdx, r8
    rdx = v3314;

    // 0x140aa9ceb: mov r10, r14
    r10 = v2805;

    // 0x140aa9cee: xor r10, r9
    r10 = v3343;

    // 0x140aa9cf5: mov rcx, r10
    rcx = v3354;

    // 0x140aa9cfc: mov rbx, r10
    rbx = v3354;

    // 0x140aa9d32: mov rdi, r14
    rdi = v2805;

    // 0x140aa9d35: mov r8, r14
    r8 = v2805;

    // 0x140aa9d38: xor r8, rdx
    r8 = v3433;

    // 0x140aa9d3f: mov rcx, r8
    rcx = v3446;

    // 0x140aa9d46: mov r9, r8
    r9 = v3446;

    // 0x140aa9d71: mov r8, rdi
    r8 = v3435;

    // 0x140aa9d78: xor r8, rdx
    r8 = v3502;

    // 0x140aa9d7f: mov rcx, r8
    rcx = v3524;

    // 0x140aa9d86: mov r9, r8
    r9 = v3524;

    // 0x140aa9da7: mov rdx, rax
    rdx = v3290;

    // 0x140aa9daa: or rdx, r11
    rdx = v3228;

    // 0x140aa9db4: mov r8, r15
    r8 = v2818;

    // 0x140aa9dbd: imul r10, rdx
    r10 = v3601;

    // 0x140aa9dd5: mov r15, rdi
    r15 = v3435;

    // 0x140aa9dd8: xor r15, r14
    r15 = v3629;

    // 0x140aa9ddf: mov rcx, r15
    rcx = v3640;

    // 0x140aa9de6: mov rax, r12
    rax = v2673;

    // 0x140aa9de9: mov r12, r15
    r12 = v3640;

    // 0x140aa9e10: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140aa9e1b: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140aa9e23: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x140aa9e2e: mov r8, qword ptr [rax + 0x88]
    r8 = v2058;

    // 0x140aa9e3c: mov rbx, qword ptr [rax + 0xc0]
    rbx = v2390;

    // 0x140aa9e43: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140aa9e51: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x140aa9e5c: mov ecx, dword ptr [rax + 0x120]
    rcx = t1;

    // 0x140aa9e69: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x140aa9e74: mov ecx, dword ptr [rax + 0x158]
    rcx = t2;

    // 0x140aa9e7d: mov r14, qword ptr [rax + 0x170]
    r14 = v2049;

    // 0x140aa9e8b: mov r14, qword ptr [rax + 0x100]
    r14 = v2055;

    // 0x140aa9e9d: mov r15, qword ptr [rax]
    r15 = v2710;

    // 0x140aa9ec9: mov r12, r13
    r12 = v2807;

    // 0x140aa9edc: mov r13, qword ptr [rbp - 8]
    r13 = v3159;

    // 0x140aa9ee0: imul r11, r13
    r11 = v3909;

    // 0x140aa9eeb: mov rsi, rcx
    rsi = v3923;

    // 0x140aa9eee: mov rax, rbx
    rax = v3760;

    // 0x140aa9ef4: mov rbx, rsi
    rbx = v3929;

    // 0x140aa9f10: imul r14, rdx
    r14 = v3957;

    // 0x140aa9f56: imul rbx, r13
    rbx = v4036;

    // 0x140aa9f6d: imul r11, rdx
    r11 = v4066;

    // 0x140aa9f8f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2792;

    // 0x140aa9f93: mov rdx, rbx
    rdx = v4117;

    // 0x140aa9fb6: mov r11, qword ptr [rbp - 0x10]
    r11 = v3228;

    // 0x140aa9fba: imul r10, r11
    r10 = v4148;

    // 0x140aa9fc2: mov r14, rcx
    r14 = v3923;

    // 0x140aa9fe2: imul r10, r11
    r10 = v4194;

    // 0x140aa9fe6: mov ecx, dword ptr [rbp - 0x38]
    rcx = t2;

    // 0x140aaa00a: imul rdx, r11
    rdx = v4234;

    // 0x140aaa023: mov r8, rdi
    r8 = v4274;

    // 0x140aaa044: mov rsi, rax
    rsi = v3927;

    // 0x140aaa047: mov rax, rbx
    rax = v4117;

    // 0x140aaa070: mov r13, qword ptr [rbp - 0x18]
    r13 = v3258;

    // 0x140aaa074: imul rdx, r13
    rdx = v4339;

    // 0x140aaa098: imul rax, r11
    rax = v4388;

    // 0x140aaa0d7: imul r10, qword ptr [rbp - 0x78]
    r10 = t3;

    // 0x140aaa0dc: xor r10, rcx
    r10 = t4;

    // 0x140aaa0ec: add r10, rax
    r10 = t5;

    // 0x140aaa109: mov rax, rsi
    rax = v4309;

    // 0x140aaa10c: sub rax, r10
    rax = t6;

    // 0x140aaa10f: add r9, rax
    r9 = t7;

    // 0x140aaa112: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3435;

    // 0x140aaa116: mov rsi, rdi
    rsi = v4549;

    // 0x140aaa127: mov rax, rsi
    rax = v4553;

    // 0x140aaa12d: mov rcx, rax
    rcx = v4564;

    // 0x140aaa142: mov rdx, rdi
    rdx = v4549;

    // 0x140aaa15c: mov r12, rax
    r12 = v4613;

    // 0x140aaa15f: mov rdi, rdx
    rdi = v4614;

    // 0x140aaa164: add r15, r8
    r15 = v3862;

    // 0x140aaa16b: imul r9, r13
    r9 = v4541;

    // 0x140aaa16f: add r12, rcx
    r12 = v4569;

    // 0x140aaa1a1: mov rdx, r12
    rdx = v4653;

    // 0x140aaa1ae: mov rcx, r12
    rcx = v4653;

    // 0x140aaa1df: mov rax, r12
    rax = v4653;

    // 0x140aaa23d: add r9, r10
    r9 = t8;

    // 0x140aaa240: mov rax, rcx
    rax = v5015;

    // 0x140aaa243: sub rax, r9
    rax = t9;

    // 0x140aaa250: add rcx, rax
    rcx = t10;

    // 0x140aaa25d: add rax, r9
    rax = t11;

    // 0x140aaa260: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3228;

    // 0x140aaa264: imul rcx, rbx
    rcx = v5053;

    // 0x140aaa268: add rax, rcx
    rax = t12;

    // 0x140aaa279: mov r13, qword ptr [rbp - 0x70]
    r13 = v3897;

    // 0x140aaa280: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3258;

    // 0x140aaa286: mov rdi, rax
    rdi = v5104;

    // 0x140aaa28d: mov r9, qword ptr [rbp - 8]
    r9 = v3159;

    // 0x140aaa2a2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3435;

    // 0x140aaa2a6: xor rdx, rax
    rdx = v5144;

    // 0x140aaa2ad: mov rcx, rdx
    rcx = v5155;

    // 0x140aaa2b4: mov rsi, rdx
    rsi = v5155;

    // 0x140aaa2d3: mov r15, qword ptr [rbp - 0x30]
    r15 = v4274;

    // 0x140aaa2d7: sub r8, r15
    r8 = v5202;

    // 0x140aaa2e1: imul r8, rdi
    r8 = v5214;

    // 0x140aaa2e5: add r15, r8
    r15 = v5222;

    // 0x140aaa2f8: imul rdi, r9
    rdi = v5244;

    // 0x140aaa316: mov r14, qword ptr [rbp - 0x90]
    r14 = v3734;

    // 0x140aaa31d: mov rax, r14
    rax = v5276;

    // 0x140aaa320: xor rax, rsi
    rax = t13;

    // 0x140aaa323: imul rax, rsi
    rax = t14;

    // 0x140aaa327: mov rcx, rax
    rcx = v5287;

    // 0x140aaa32a: shr rcx, 0x3c
    rcx = t15;

    // 0x140aaa32e: mov rdx, rax
    rdx = v5287;

    // 0x140aaa331: shr rdx, 0x20
    rdx = t16;

    // 0x140aaa335: shr rdx, cl
    rdx = t17;

    // 0x140aaa338: xor rdx, rax
    rdx = t18;

    // 0x140aaa345: mov r11, r14
    r11 = v5276;

    // 0x140aaa348: xor r11, r10
    r11 = t19;

    // 0x140aaa34b: imul r11, r10
    r11 = t20;

    // 0x140aaa34f: mov rcx, r11
    rcx = v5334;

    // 0x140aaa352: shr rcx, 0x3c
    rcx = t21;

    // 0x140aaa356: mov rax, r11
    rax = v5334;

    // 0x140aaa359: shr rax, 0x20
    rax = t22;

    // 0x140aaa35d: shr rax, cl
    rax = t23;

    // 0x140aaa360: imul rdx, rsi
    rdx = t24;

    // 0x140aaa364: xor rax, r11
    rax = t25;

    // 0x140aaa367: imul rax, r10
    rax = t26;

    // 0x140aaa36b: xor rdx, rax
    rdx = t27;

    // 0x140aaa378: mov r10, r14
    r10 = v5276;

    // 0x140aaa37b: xor r10, rsi
    r10 = t28;

    // 0x140aaa37e: imul r10, rsi
    r10 = t29;

    // 0x140aaa382: mov rcx, r10
    rcx = v5396;

    // 0x140aaa385: shr rcx, 0x3c
    rcx = t30;

    // 0x140aaa389: mov r11, r10
    r11 = v5396;

    // 0x140aaa38c: shr r11, 0x20
    r11 = t31;

    // 0x140aaa390: shr r11, cl
    r11 = t32;

    // 0x140aaa39d: xor rcx, rdx
    rcx = t33;

    // 0x140aaa3a0: xor r11, r10
    r11 = t34;

    // 0x140aaa3a3: imul r11, rsi
    r11 = t35;

    // 0x140aaa3a7: xor r11, rax
    r11 = t36;

    // 0x140aaa3b4: xor rdx, r11
    rdx = t37;

    // 0x140aaa3b7: or rdx, rcx
    rdx = t38;

    // 0x140aaa3c4: mov r10, r14
    r10 = v5276;

    // 0x140aaa3c7: xor r10, rsi
    r10 = t39;

    // 0x140aaa3ca: imul r10, rsi
    r10 = t40;

    // 0x140aaa3ce: mov rcx, r10
    rcx = v5479;

    // 0x140aaa3d1: shr rcx, 0x3c
    rcx = t41;

    // 0x140aaa3d5: mov r11, r10
    r11 = v5479;

    // 0x140aaa3d8: shr r11, 0x20
    r11 = t42;

    // 0x140aaa3dc: shr r11, cl
    r11 = t43;

    // 0x140aaa3df: xor r11, r10
    r11 = t44;

    // 0x140aaa3e2: imul r11, rsi
    r11 = t45;

    // 0x140aaa3e6: xor r11, rax
    r11 = t46;

    // 0x140aaa3f3: xor rcx, r11
    rcx = t47;

    // 0x140aaa401: mov rsi, rbx
    rsi = v5071;

    // 0x140aaa40b: imul r9, r12
    r9 = v5266;

    // 0x140aaa40f: or rcx, rdx
    rcx = t48;

    // 0x140aaa417: sete cl
    rcx = t49;

    // 0x140aaa41a: and ecx, esi
    rcx = t50;

    // 0x140aaa41c: mov rbx, rcx
    rbx = v5575;

    // 0x140aaa429: mov rsi, r14
    rsi = v5276;

    // 0x140aaa42c: xor rsi, rdx
    rsi = t51;

    // 0x140aaa42f: imul rsi, rdx
    rsi = t52;

    // 0x140aaa433: mov rcx, rsi
    rcx = v5595;

    // 0x140aaa436: shr rcx, 0x3c
    rcx = t53;

    // 0x140aaa43a: mov r10, rsi
    r10 = v5595;

    // 0x140aaa43d: shr r10, 0x20
    r10 = t54;

    // 0x140aaa441: shr r10, cl
    r10 = t55;

    // 0x140aaa444: xor r10, rsi
    r10 = t56;

    // 0x140aaa447: imul r10, rdx
    r10 = t57;

    // 0x140aaa44b: xor r10, rax
    r10 = t58;

    // 0x140aaa44e: sub r10, r15
    r10 = t59;

    // 0x140aaa451: sub r10, rdi
    r10 = t60;

    // 0x140aaa454: sub r10, r9
    r10 = t61;

    // 0x140aaa461: add rax, r10
    rax = t62;

    // 0x140aaa47b: mov rsi, rcx
    rsi = v5702;

    // 0x140aaa487: mov r11, qword ptr [rbp - 0x98]
    r11 = v3995;

    // 0x140aaa48e: mov rdx, r11
    rdx = v5729;

    // 0x140aaa494: imul rax, rbx
    rax = t63;

    // 0x140aaa498: add rsi, rax
    rsi = t64;

    // 0x140aaa4a2: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3708;

    // 0x140aaa4a9: sub rdx, rcx
    rdx = t65;

    // 0x140aaa4ac: mov rax, qword ptr [rbp - 8]
    rax = v5126;

    // 0x140aaa4b4: imul rdx, rax
    rdx = v5765;

    // 0x140aaa4b8: mov rsi, rax
    rsi = v5775;

    // 0x140aaa4bf: mov rax, qword ptr [rbp - 0x58]
    rax = v3775;

    // 0x140aaa4c3: sub rax, rcx
    rax = t66;

    // 0x140aaa4c6: sub rax, rdx
    rax = t67;

    // 0x140aaa4c9: imul rax, r12
    rax = v5809;

    // 0x140aaa4cd: add rax, rdx
    rax = t68;

    // 0x140aaa4d0: add rcx, rax
    rcx = t69;

    // 0x140aaa4d3: neg rax
    rax = t70;

    // 0x140aaa4d6: imul rax, rbx
    rax = t71;

    // 0x140aaa4da: add rax, rcx
    rax = t72;

    // 0x140aaa4fb: mov rax, qword ptr [rbp - 0x48]
    rax = v3721;

    // 0x140aaa4ff: mov rcx, r14
    rcx = v5276;

    // 0x140aaa502: sub rcx, rax
    rcx = t73;

    // 0x140aaa505: imul rcx, rsi
    rcx = v5891;

    // 0x140aaa509: mov r8, r15
    r8 = v5879;

    // 0x140aaa50c: sub r8, rax
    r8 = t74;

    // 0x140aaa50f: sub r8, rcx
    r8 = t75;

    // 0x140aaa516: imul r8, r12
    r8 = v5913;

    // 0x140aaa51a: add r8, rcx
    r8 = t76;

    // 0x140aaa51d: add rax, r8
    rax = t77;

    // 0x140aaa520: neg r8
    r8 = t78;

    // 0x140aaa527: imul r8, rbx
    r8 = t79;

    // 0x140aaa52b: add r8, rax
    r8 = t80;

    // 0x140aaa52e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3747;

    // 0x140aaa535: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3864;

    // 0x140aaa53c: sub rcx, rdx
    rcx = v5983;

    // 0x140aaa53f: or r12, qword ptr [rbp - 0x80]
    r12 = v5557;

    // 0x140aaa547: mov rax, qword ptr [rbp - 0xd0]
    rax = v3137;

    // 0x140aaa54e: or rax, qword ptr [rbp - 0xd8]
    rax = v2959;

    // 0x140aaa563: or r13, r12
    r13 = v5995;

    // 0x140aaa566: or r13, rbx
    r13 = t81;

    // 0x140aaa569: imul r13, rcx
    r13 = t82;

    // 0x140aaa56d: add r13, rdx
    r13 = v6058;

    // 0x140aaa573: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3802;

    // 0x140aaa577: or eax, edx
    rax = t83;

    // 0x140aaa579: lea ebx, [r11 + rdx]
    rbx = t84;

    // 0x140aaa57d: mov edi, ebx
    rdi = t84;

    // 0x140aaa586: mov ecx, edx
    rcx = t85;

    // 0x140aaa588: and ecx, esi
    rcx = t86;

    // 0x140aaa58a: and edi, esi
    rdi = t87;

    // 0x140aaa58e: mov rax, rdx
    rax = v6072;

    // 0x140aaa591: shr rax, 0x1c
    rax = t88;

    // 0x140aaa595: mov r14d, eax
    r14 = t89;

    // 0x140aaa598: and r14d, esi
    r14 = t90;

    // 0x140aaa59b: mov r10, r11
    r10 = v5729;

    // 0x140aaa5a2: lea r9d, [r10 + rax]
    r9 = t91;

    // 0x140aaa5a6: or eax, r10d
    rax = t92;

    // 0x140aaa5b4: seta cl
    rcx = t93;

    // 0x140aaa5b7: add r9d, edx
    r9 = t91;

    // 0x140aaa5ba: mov edi, r9d
    rdi = t91;

    // 0x140aaa5bd: and edi, esi
    rdi = t94;

    // 0x140aaa5c2: sub r9d, ecx
    r9 = t95;

    // 0x140aaa5c5: and esi, r9d
    rsi = t96;

    // 0x140aaa5c8: shl r9, 0x1c
    r9 = t97;

    // 0x140aaa5cc: or rbx, r9
    rbx = v6240;

    // 0x140aaa5cf: mov r12, qword ptr [rbp - 0x68]
    r12 = v3802;

    // 0x140aaa5d3: shr r12, 0x38
    r12 = t98;

    // 0x140aaa5de: or r9b, r12b
    r9 = t99;

    // 0x140aaa5e4: seta r14b
    r14 = t100;

    // 0x140aaa5fe: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3653;

    // 0x140aaa605: mov r14, qword ptr [rbp - 0x88]
    r14 = v5744;

    // 0x140aaa60f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5849;

    // 0x140aaa622: seta sil
    rsi = t101;

    // 0x140aaa626: add eax, ecx
    rax = t102;

    // 0x140aaa628: neg eax
    rax = t103;

    // 0x140aaa62f: sete al
    rax = t104;

    // 0x140aaa632: add r11b, r12b
    r11 = t99;

    // 0x140aaa635: add r11b, dl
    r11 = t99;

    // 0x140aaa638: and cl, al
    rcx = t105;

    // 0x140aaa63a: or cl, sil
    rcx = t106;

    // 0x140aaa63d: add cl, r9b
    rcx = t107;

    // 0x140aaa640: sub r11b, cl
    r11 = t108;

    // 0x140aaa64d: and r8, rbx
    r8 = t109;

    // 0x140aaa650: movzx eax, r11b
    rax = t110;

    // 0x140aaa654: shl rax, 0x38
    rax = t111;

    // 0x140aaa658: or r8, rax
    r8 = t112;

    // 0x140aaa661: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3288;

    // 0x140aaa667: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6031;

    // 0x140aaa671: mov r10, qword ptr [rbp - 0x30]
    r10 = v5582;

    // 0x140aaa675: mov rax, r10
    rax = v6509;

    // 0x140aaa678: mov r11, qword ptr [rbp - 0x40]
    r11 = v5557;

    // 0x140aaa67c: or rax, r11
    rax = t113;

    // 0x140aaa683: or rdx, rax
    rdx = v6515;

    // 0x140aaa686: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3802;

    // 0x140aaa68a: sub rsi, r8
    rsi = t114;

    // 0x140aaa68d: imul rsi, rdx
    rsi = t115;

    // 0x140aaa691: add rsi, r8
    rsi = t116;

    // 0x140aaa694: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3762;

    // 0x140aaa69b: sub r8, rdx
    r8 = t117;

    // 0x140aaa69e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5775;

    // 0x140aaa6a2: imul r8, rbx
    r8 = v6555;

    // 0x140aaa6a6: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3789;

    // 0x140aaa6ad: sub r9, rdx
    r9 = t118;

    // 0x140aaa6b0: sub r9, r8
    r9 = t119;

    // 0x140aaa6b3: imul r9, r11
    r9 = v6579;

    // 0x140aaa6b7: add r9, r8
    r9 = t120;

    // 0x140aaa6ba: add rdx, r9
    rdx = t121;

    // 0x140aaa6bd: neg r9
    r9 = t122;

    // 0x140aaa6c0: imul r9, r10
    r9 = t123;

    // 0x140aaa6c4: add r9, rdx
    r9 = t124;

    // 0x140aaa6d1: or rcx, r10
    rcx = v6509;

    // 0x140aaa6d4: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3198;

    // 0x140aaa6db: or rdx, rcx
    rdx = v6645;

    // 0x140aaa6de: mov r9, qword ptr [rbp - 8]
    r9 = v5126;

    // 0x140aaa6e2: mov r12, qword ptr [rbp - 0x48]
    r12 = v5995;

    // 0x140aaa6e9: or r12, rcx
    r12 = t125;

    // 0x140aaa6ec: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3838;

    // 0x140aaa6f0: mov r8, qword ptr [rbp - 0x60]
    r8 = v3435;

    // 0x140aaa6f4: sub rcx, r8
    rcx = v6679;

    // 0x140aaa6f7: imul r12, rcx
    r12 = t126;

    // 0x140aaa6fb: add r12, r8
    r12 = v6691;

    // 0x140aaa6fe: mov rcx, r8
    rcx = v6681;

    // 0x140aaa701: mov r8, qword ptr [rbp - 0x38]
    r8 = v5015;

    // 0x140aaa708: imul rcx, rdx
    rcx = t127;

    // 0x140aaa70c: add rcx, r8
    rcx = t128;

    // 0x140aaa724: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3825;

    // 0x140aaa72b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4104;

    // 0x140aaa732: sub rdx, rcx
    rdx = t129;

    // 0x140aaa735: imul rdx, rbx
    rdx = v6764;

    // 0x140aaa739: sub r15, rcx
    r15 = t129;

    // 0x140aaa73c: sub r15, rdx
    r15 = t130;

    // 0x140aaa73f: imul r15, r11
    r15 = v6784;

    // 0x140aaa743: add r15, rdx
    r15 = t131;

    // 0x140aaa746: add rcx, r15
    rcx = t132;

    // 0x140aaa749: neg r15
    r15 = t133;

    // 0x140aaa74c: imul r15, r10
    r15 = t134;

    // 0x140aaa750: add r15, rcx
    r15 = t135;

    // 0x140aaa75a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3897;

    // 0x140aaa77a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4309;

    // 0x140aaa799: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5104;

    // 0x140aaa79d: imul rcx, rsi
    rcx = v6898;

    // 0x140aaa7ab: imul rsi, rdx
    rsi = v6906;

    // 0x140aaa7bc: imul rdx, r9
    rdx = v6914;

    // 0x140aaa7c3: mov r9, rsi
    r9 = v6926;

    // 0x140aaa7d3: imul rsi, rax
    rsi = t136;

    // 0x140aaa7dd: add rcx, rsi
    rcx = t137;

    // 0x140aaa7ea: add rax, rcx
    rax = t138;

    // 0x140aaa7ed: add rax, r14
    rax = t139;

    // 0x140aaa7f0: mov r12, rdi
    r12 = v6328;

    // 0x140aaa7fa: pop rbp
    rbp = v2057;

    // 0x1403a8da7: mov rsp, r12
    rsp = v6992;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6343;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5975;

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
    rsi = v6062;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6619;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6719;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6695;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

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
    rbx = v6545;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6824;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a8db7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t140;
    *(uint8_t*)0x7fff001fee4e = t141;
    *(uint8_t*)0x7fff001fee4d = t142;
    *(uint8_t*)0x7fff001fee4c = t143;
    *(uint8_t*)0x7fff001fee4b = t144;
    *(uint8_t*)0x7fff001fee4a = t145;
    *(uint8_t*)0x7fff001fee49 = t146;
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
    *(uint8_t*)0x7fff001fee77 = t147;
    *(uint8_t*)0x7fff001fee76 = t148;
    *(uint8_t*)0x7fff001fee75 = t149;
    *(uint8_t*)0x7fff001fee74 = t150;
    *(uint8_t*)0x7fff001fee73 = t151;
    *(uint8_t*)0x7fff001fee72 = t152;
    *(uint8_t*)0x7fff001fee71 = t153;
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
    *(uint8_t*)0x7fff001fee97 = t154;
    *(uint8_t*)0x7fff001fee96 = t155;
    *(uint8_t*)0x7fff001fee95 = t156;
    *(uint8_t*)0x7fff001fee94 = t157;
    *(uint8_t*)0x7fff001fee93 = t158;
    *(uint8_t*)0x7fff001fee92 = t159;
    *(uint8_t*)0x7fff001fee91 = t160;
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
    *(uint8_t*)0x7fff001feecf = t161;
    *(uint8_t*)0x7fff001feece = t162;
    *(uint8_t*)0x7fff001feecd = t163;
    *(uint8_t*)0x7fff001feecc = t164;
    *(uint8_t*)0x7fff001feecb = t165;
    *(uint8_t*)0x7fff001feeca = t166;
    *(uint8_t*)0x7fff001feec9 = t167;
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
    *(uint8_t*)0x7fff001fee27 = t168;
    *(uint8_t*)0x7fff001fee26 = t169;
    *(uint8_t*)0x7fff001fee25 = t170;
    *(uint8_t*)0x7fff001fee24 = t171;
    *(uint8_t*)0x7fff001fee23 = t172;
    *(uint8_t*)0x7fff001fee22 = t173;
    *(uint8_t*)0x7fff001fee21 = t174;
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
    *(uint8_t*)0x7fff001fef2f = t175;
    *(uint8_t*)0x7fff001fef2e = t176;
    *(uint8_t*)0x7fff001fef2d = t177;
    *(uint8_t*)0x7fff001fef2c = t178;
    *(uint8_t*)0x7fff001fef2b = t179;
    *(uint8_t*)0x7fff001fef2a = t180;
    *(uint8_t*)0x7fff001fef29 = t181;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t182;
    *(uint8_t*)0x7fff001fef3e = t183;
    *(uint8_t*)0x7fff001fef3d = t184;
    *(uint8_t*)0x7fff001fef3c = t185;
    *(uint8_t*)0x7fff001fef3b = t186;
    *(uint8_t*)0x7fff001fef3a = t187;
    *(uint8_t*)0x7fff001fef39 = t188;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t189;
    *(uint8_t*)0x7fff001fef46 = t190;
    *(uint8_t*)0x7fff001fef45 = t191;
    *(uint8_t*)0x7fff001fef44 = t192;
    *(uint8_t*)0x7fff001fef43 = t193;
    *(uint8_t*)0x7fff001fef42 = t194;
    *(uint8_t*)0x7fff001fef41 = t195;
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
    *(uint8_t*)0x7fff001fef67 = t196;
    *(uint8_t*)0x7fff001fef66 = t197;
    *(uint8_t*)0x7fff001fef65 = t198;
    *(uint8_t*)0x7fff001fef64 = t199;
    *(uint8_t*)0x7fff001fef63 = t200;
    *(uint8_t*)0x7fff001fef62 = t201;
    *(uint8_t*)0x7fff001fef61 = t202;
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
    *(uint8_t*)0x7fff001fef97 = t203;
    *(uint8_t*)0x7fff001fef96 = t204;
    *(uint8_t*)0x7fff001fef95 = t205;
    *(uint8_t*)0x7fff001fef94 = t206;
    *(uint8_t*)0x7fff001fef93 = t207;
    *(uint8_t*)0x7fff001fef92 = t208;
    *(uint8_t*)0x7fff001fef91 = t209;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t210;
    *(uint8_t*)0x7fff001fef9e = t211;
    *(uint8_t*)0x7fff001fef9d = t212;
    *(uint8_t*)0x7fff001fef9c = t213;
    *(uint8_t*)0x7fff001fef9b = t214;
    *(uint8_t*)0x7fff001fef9a = t215;
    *(uint8_t*)0x7fff001fef99 = t216;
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
    *(uint8_t*)0x7fff001fefb7 = t217;
    *(uint8_t*)0x7fff001fefb6 = t218;
    *(uint8_t*)0x7fff001fefb5 = t219;
    *(uint8_t*)0x7fff001fefb4 = t220;
    *(uint8_t*)0x7fff001fefb3 = t221;
    *(uint8_t*)0x7fff001fefb2 = t222;
    *(uint8_t*)0x7fff001fefb1 = t223;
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

    // 0x140409d4c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426a7277: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426a7288: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aa9af8: push rbp
    *(uint8_t*)0x7fff001fee37 = t196;
    *(uint8_t*)0x7fff001fee36 = t197;
    *(uint8_t*)0x7fff001fee35 = t198;
    *(uint8_t*)0x7fff001fee34 = t199;
    *(uint8_t*)0x7fff001fee33 = t200;
    *(uint8_t*)0x7fff001fee32 = t201;
    *(uint8_t*)0x7fff001fee31 = t202;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aa9b0b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x140aa9bb1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2959;

    // 0x140aa9bea: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2955;

    // 0x140aa9c43: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3137;

    // 0x140aa9c54: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3159;

    // 0x140aa9c68: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4e073a8042fe473;

    // 0x140aa9c6e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3198;

    // 0x140aa9c82: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4e073a8042fe474;

    // 0x140aa9c89: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3228;

    // 0x140aa9c99: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x56d0193df1b3e034;

    // 0x140aa9c9f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3258;

    // 0x140aa9caf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x56d0193df1b3e033;

    // 0x140aa9cb8: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3288;

    // 0x140aa9d24: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3414;

    // 0x140aa9d74: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3435;

    // 0x140aa9e09: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x93038c93f872fd7f;

    // 0x140aa9e14: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t224;
    *(uint8_t*)0x7fff001fed8e = t225;
    *(uint8_t*)0x7fff001fed8d = t226;
    *(uint8_t*)0x7fff001fed8c = t227;
    *(uint8_t*)0x7fff001fed8b = t228;
    *(uint8_t*)0x7fff001fed8a = t229;
    *(uint8_t*)0x7fff001fed89 = t230;
    *(uint64_t*)0x7fff001fed88 = v3708;

    // 0x140aa9e1f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t231;
    *(uint8_t*)0x7fff001fedee = t232;
    *(uint8_t*)0x7fff001feded = t233;
    *(uint8_t*)0x7fff001fedec = t234;
    *(uint8_t*)0x7fff001fedeb = t235;
    *(uint8_t*)0x7fff001fedea = t236;
    *(uint8_t*)0x7fff001fede9 = t237;
    *(uint64_t*)0x7fff001fede8 = v3721;

    // 0x140aa9e27: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t238;
    *(uint8_t*)0x7fff001feda6 = t239;
    *(uint8_t*)0x7fff001feda5 = t240;
    *(uint8_t*)0x7fff001feda4 = t241;
    *(uint8_t*)0x7fff001feda3 = t242;
    *(uint8_t*)0x7fff001feda2 = t243;
    *(uint8_t*)0x7fff001feda1 = t244;
    *(uint64_t*)0x7fff001feda0 = v3734;

    // 0x140aa9e35: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t245;
    *(uint8_t*)0x7fff001fed96 = t246;
    *(uint8_t*)0x7fff001fed95 = t247;
    *(uint8_t*)0x7fff001fed94 = t248;
    *(uint8_t*)0x7fff001fed93 = t249;
    *(uint8_t*)0x7fff001fed92 = t250;
    *(uint8_t*)0x7fff001fed91 = t251;
    *(uint64_t*)0x7fff001fed90 = v3747;

    // 0x140aa9e4a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t252;
    *(uint8_t*)0x7fff001fed4e = t253;
    *(uint8_t*)0x7fff001fed4d = t254;
    *(uint8_t*)0x7fff001fed4c = t255;
    *(uint8_t*)0x7fff001fed4b = t256;
    *(uint8_t*)0x7fff001fed4a = t257;
    *(uint8_t*)0x7fff001fed49 = t258;
    *(uint64_t*)0x7fff001fed48 = v3762;

    // 0x140aa9e58: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t259;
    *(uint8_t*)0x7fff001fedde = t260;
    *(uint8_t*)0x7fff001feddd = t261;
    *(uint8_t*)0x7fff001feddc = t262;
    *(uint8_t*)0x7fff001feddb = t263;
    *(uint8_t*)0x7fff001fedda = t264;
    *(uint8_t*)0x7fff001fedd9 = t265;
    *(uint64_t*)0x7fff001fedd8 = v3775;

    // 0x140aa9e5c: mov ecx, dword ptr [rax + 0x120]
    *(bytes<0>*)<sym> = t266;

    // 0x140aa9e62: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t267;
    *(uint8_t*)0x7fff001fed56 = t268;
    *(uint8_t*)0x7fff001fed55 = t269;
    *(uint8_t*)0x7fff001fed54 = t270;
    *(uint8_t*)0x7fff001fed53 = t200;
    *(uint8_t*)0x7fff001fed52 = t201;
    *(uint8_t*)0x7fff001fed51 = t202;
    *(uint64_t*)0x7fff001fed50 = v3789;

    // 0x140aa9e70: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t271;
    *(uint8_t*)0x7fff001fedce = t272;
    *(uint8_t*)0x7fff001fedcd = t273;
    *(uint8_t*)0x7fff001fedcc = t274;
    *(uint8_t*)0x7fff001fedcb = t275;
    *(uint8_t*)0x7fff001fedca = t276;
    *(uint8_t*)0x7fff001fedc9 = t277;
    *(uint64_t*)0x7fff001fedc8 = v3802;

    // 0x140aa9e74: mov ecx, dword ptr [rax + 0x158]
    *(bytes<0>*)<sym> = t278;

    // 0x140aa9e7a: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t214;
    *(uint8_t*)0x7fff001fedfa = t215;
    *(uint8_t*)0x7fff001fedf9 = t216;
    *(uint32_t*)0x7fff001fedf8 = v3815;

    // 0x140aa9e84: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t279;
    *(uint8_t*)0x7fff001fed46 = t280;
    *(uint8_t*)0x7fff001fed45 = t281;
    *(uint8_t*)0x7fff001fed44 = t282;
    *(uint8_t*)0x7fff001fed43 = t283;
    *(uint8_t*)0x7fff001fed42 = t284;
    *(uint8_t*)0x7fff001fed41 = t285;
    *(uint64_t*)0x7fff001fed40 = v3825;

    // 0x140aa9e92: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t286;
    *(uint8_t*)0x7fff001fedbe = t287;
    *(uint8_t*)0x7fff001fedbd = t288;
    *(uint8_t*)0x7fff001fedbc = t289;
    *(uint8_t*)0x7fff001fedbb = t290;
    *(uint8_t*)0x7fff001fedba = t291;
    *(uint8_t*)0x7fff001fedb9 = t292;
    *(uint64_t*)0x7fff001fedb8 = v3838;

    // 0x140aa9e96: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3653;

    // 0x140aa9ea4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3864;

    // 0x140aa9f25: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3995;

    // 0x140aa9f88: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4104;

    // 0x140aa9fbe: mov qword ptr [r10 + rcx], r8
    *(uint8_t*)0x7fff001ff037 = t245;
    *(uint8_t*)0x7fff001ff036 = t246;
    *(uint8_t*)0x7fff001ff035 = t247;
    *(uint8_t*)0x7fff001ff034 = t248;
    *(uint8_t*)0x7fff001ff033 = t249;
    *(uint8_t*)0x7fff001ff032 = t250;
    *(uint8_t*)0x7fff001ff031 = t251;
    *(uint64_t*)0x7fff001ff030 = v3747;

    // 0x140aa9fe9: mov dword ptr [r10 + r14], ecx
    *(uint8_t*)0x7fff001ff023 = t214;
    *(uint8_t*)0x7fff001ff022 = t215;
    *(uint8_t*)0x7fff001ff021 = t216;
    *(uint8_t*)0x7fff001ff020 = t293;
    *(uint32_t*)0x7fff001ff020 = v3815;

    // 0x140aaa017: mov byte ptr [rdx + r14], cl
    *(uint8_t*)0x7fff001ff028 = 0x0;

    // 0x140aaa026: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4274;

    // 0x140aaa08e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v4309;

    // 0x140aaa0a9: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0xdc;
    *(uint8_t*)0x7fff001fedc6 = 0xcc;
    *(uint8_t*)0x7fff001fedc5 = 0x2d;
    *(uint8_t*)0x7fff001fedc4 = 0xbe;
    *(uint8_t*)0x7fff001fedc3 = 0x9d;
    *(uint8_t*)0x7fff001fedc2 = 0x8f;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3897;

    // 0x140aaa167: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0xb2;
    *(uint8_t*)0x7fff001fee0e = 0x61;
    *(uint8_t*)0x7fff001fee0d = 0x9c;
    *(uint8_t*)0x7fff001fee0c = 0x81;
    *(uint8_t*)0x7fff001fee0b = 0x34;
    *(uint8_t*)0x7fff001fee0a = 0xbf;
    *(uint8_t*)0x7fff001fee09 = 0x86;
    *(uint64_t*)0x7fff001fee08 = v4630;

    // 0x140aaa1bd: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aaa1c3: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x14dc39;

    // 0x140aaa1ff: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aaa20d: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aaa218: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x2a7bc9;

    // 0x140aaa239: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x18;
    *(uint8_t*)0x7fff001fedfe = 0x9c;
    *(uint8_t*)0x7fff001fedfd = 0x8a;
    *(uint8_t*)0x7fff001fedfc = 0x9e;
    *(uint8_t*)0x7fff001fedfb = 0xf2;
    *(uint8_t*)0x7fff001fedfa = 0x54;
    *(uint8_t*)0x7fff001fedf9 = 0xdc;
    *(uint64_t*)0x7fff001fedf8 = v5015;

    // 0x140aaa275: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = t294;
    *(uint8_t*)0x7fff001ff00e = t295;
    *(uint8_t*)0x7fff001ff00d = t296;
    *(uint8_t*)0x7fff001ff00c = t297;
    *(uint8_t*)0x7fff001ff00b = t298;
    *(uint8_t*)0x7fff001ff00a = t299;
    *(uint8_t*)0x7fff001ff009 = t300;
    *(uint64_t*)0x7fff001ff008 = v5077;

    // 0x140aaa289: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5104;

    // 0x140aaa294: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5126;

    // 0x140aaa41a: and ecx, esi
    *(bytes<0>*)<sym> = t301;

    // 0x140aaa49b: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t302;
    *(uint8_t*)0x7fff001fedae = t303;
    *(uint8_t*)0x7fff001fedad = t304;
    *(uint8_t*)0x7fff001fedac = t305;
    *(uint8_t*)0x7fff001fedab = t306;
    *(uint8_t*)0x7fff001fedaa = t307;
    *(uint8_t*)0x7fff001feda9 = t308;
    *(uint64_t*)0x7fff001feda8 = v5744;

    // 0x140aaa4bb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5775;

    // 0x140aaa4dd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t309;
    *(uint8_t*)0x7fff001fedde = t310;
    *(uint8_t*)0x7fff001feddd = t311;
    *(uint8_t*)0x7fff001feddc = t312;
    *(uint8_t*)0x7fff001feddb = t313;
    *(uint8_t*)0x7fff001fedda = t314;
    *(uint8_t*)0x7fff001fedd9 = t315;
    *(uint64_t*)0x7fff001fedd8 = v5849;

    // 0x140aaa512: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5557;

    // 0x140aaa523: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t316;
    *(uint8_t*)0x7fff001fee06 = t317;
    *(uint8_t*)0x7fff001fee05 = t318;
    *(uint8_t*)0x7fff001fee04 = t319;
    *(uint8_t*)0x7fff001fee03 = t320;
    *(uint8_t*)0x7fff001fee02 = t321;
    *(uint8_t*)0x7fff001fee01 = t322;
    *(uint64_t*)0x7fff001fee00 = v5582;

    // 0x140aaa543: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5995;

    // 0x140aaa55f: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6031;

    // 0x140aaa577: or eax, edx
    *(bytes<0>*)<sym> = t323;

    // 0x140aaa579: lea ebx, [r11 + rdx]
    *(bytes<0>*)<sym> = t323;

    // 0x140aaa586: mov ecx, edx
    *(bytes<0>*)<sym> = t323;

    // 0x140aaa588: and ecx, esi
    *(bytes<0>*)<sym> = t324;

    // 0x140aaa58a: and edi, esi
    *(bytes<0>*)<sym> = t325;

    // 0x140aaa595: mov r14d, eax
    *(bytes<0>*)<sym> = t326;

    // 0x140aaa598: and r14d, esi
    *(bytes<0>*)<sym> = t327;

    // 0x140aaa5a2: lea r9d, [r10 + rax]
    *(bytes<0>*)<sym> = t326;

    // 0x140aaa5a6: or eax, r10d
    *(bytes<0>*)<sym> = t326;

    // 0x140aaa5ab: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aaa5b2: cmp ebx, edi
    *(bytes<0>*)<sym> = t328;

    // 0x140aaa5bd: and edi, esi
    *(bytes<0>*)<sym> = t329;

    // 0x140aaa5c2: sub r9d, ecx
    *(bytes<0>*)<sym> = t330;

    // 0x140aaa5c5: and esi, r9d
    *(bytes<0>*)<sym> = t331;

    // 0x140aaa5e1: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aaa5eb: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aaa5fc: cmp esi, edi
    *(bytes<0>*)<sym> = t332;

    // 0x140aaa60c: mov qword ptr [rdi], r14
    *(uint8_t*)0x7fff001fee47 = t333;
    *(uint8_t*)0x7fff001fee46 = t334;
    *(uint8_t*)0x7fff001fee45 = t335;
    *(uint8_t*)0x7fff001fee44 = t336;
    *(uint8_t*)0x7fff001fee43 = t337;
    *(uint8_t*)0x7fff001fee42 = t338;
    *(uint8_t*)0x7fff001fee41 = t339;
    *(uint64_t*)0x7fff001fee40 = v6330;

    // 0x140aaa613: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
    *(uint64_t*)0x7fff001fee48 = v6343;

    // 0x140aaa617: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t347;
    *(uint8_t*)0x7fff001fee76 = t348;
    *(uint8_t*)0x7fff001fee75 = t349;
    *(uint8_t*)0x7fff001fee74 = t350;
    *(uint8_t*)0x7fff001fee73 = t351;
    *(uint8_t*)0x7fff001fee72 = t352;
    *(uint8_t*)0x7fff001fee71 = t353;
    *(uint64_t*)0x7fff001fee70 = v5975;

    // 0x140aaa61b: mov qword ptr [rdi + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t354;
    *(uint8_t*)0x7fff001feece = t355;
    *(uint8_t*)0x7fff001feecd = t356;
    *(uint8_t*)0x7fff001feecc = t357;
    *(uint8_t*)0x7fff001feecb = t358;
    *(uint8_t*)0x7fff001feeca = t359;
    *(uint8_t*)0x7fff001feec9 = t360;
    *(uint64_t*)0x7fff001feec8 = v6062;

    // 0x140aaa626: add eax, ecx
    *(bytes<0>*)<sym> = t361;

    // 0x140aaa628: neg eax
    *(bytes<0>*)<sym> = t362;

    // 0x140aaa62a: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t363;

    // 0x140aaa650: movzx eax, r11b
    *(bytes<0>*)<sym> = t364;
    *(bytes<0>*)<sym> = t365;

    // 0x140aaa6c7: mov qword ptr [rdi + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t366;
    *(uint8_t*)0x7fff001fef2e = t367;
    *(uint8_t*)0x7fff001fef2d = t368;
    *(uint8_t*)0x7fff001fef2c = t369;
    *(uint8_t*)0x7fff001fef2b = t370;
    *(uint8_t*)0x7fff001fef2a = t371;
    *(uint8_t*)0x7fff001fef29 = t372;
    *(uint64_t*)0x7fff001fef28 = v6619;

    // 0x140aaa70f: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t373;
    *(uint8_t*)0x7fff001fef36 = t374;
    *(uint8_t*)0x7fff001fef35 = t375;
    *(uint8_t*)0x7fff001fef34 = t376;
    *(uint8_t*)0x7fff001fef33 = t377;
    *(uint8_t*)0x7fff001fef32 = t378;
    *(uint8_t*)0x7fff001fef31 = t379;
    *(uint64_t*)0x7fff001fef30 = v6719;

    // 0x140aaa716: mov qword ptr [rdi + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t380;
    *(uint8_t*)0x7fff001fef46 = t381;
    *(uint8_t*)0x7fff001fef45 = t382;
    *(uint8_t*)0x7fff001fef44 = t383;
    *(uint8_t*)0x7fff001fef43 = t384;
    *(uint8_t*)0x7fff001fef42 = t385;
    *(uint8_t*)0x7fff001fef41 = t386;
    *(uint64_t*)0x7fff001fef40 = v6695;

    // 0x140aaa71d: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t387;
    *(uint8_t*)0x7fff001fef96 = t388;
    *(uint8_t*)0x7fff001fef95 = t389;
    *(uint8_t*)0x7fff001fef94 = t390;
    *(uint8_t*)0x7fff001fef93 = t391;
    *(uint8_t*)0x7fff001fef92 = t392;
    *(uint8_t*)0x7fff001fef91 = t393;
    *(uint64_t*)0x7fff001fef90 = v6545;

    // 0x140aaa753: mov qword ptr [rdi + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t394;
    *(uint8_t*)0x7fff001fefb6 = t395;
    *(uint8_t*)0x7fff001fefb5 = t396;
    *(uint8_t*)0x7fff001fefb4 = t397;
    *(uint8_t*)0x7fff001fefb3 = t398;
    *(uint8_t*)0x7fff001fefb2 = t399;
    *(uint8_t*)0x7fff001fefb1 = t400;
    *(uint64_t*)0x7fff001fefb0 = v6824;

    // 0x140aaa76a: mov dword ptr [rdi + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = 0xcc;
    *(uint8_t*)0x7fff001fefda = 0x9f;
    *(uint8_t*)0x7fff001fefd9 = 0x9c;
    *(uint32_t*)0x7fff001fefd8 = 0xcc9f9cfa;

    // 0x140aaa788: mov qword ptr [rdi + 0x19c], rcx
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefe0 = 0x1;
    *(uint8_t*)0x7fff001fefdf = 0x40;
    *(uint8_t*)0x7fff001fefde = 0x49;
    *(uint8_t*)0x7fff001fefdd = 0x5;
    *(uint64_t*)0x7fff001fefdc = v6879;

    // 0x1403a8daa: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x8d;
    *(uint64_t*)0x7fff001fee38 = 0x1403a8daf;

    // 0x1403a8db7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x8d;
    *(uint64_t*)0x7fff001feff8 = 0x1403a8dbb;

    // 0x189c8a9ef254dc39: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t401;
    *(uint8_t*)0x189c8a9ef254dc39 = t401;

    // 0x189c8a9ef254dc3b: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t402;
    *(uint8_t*)0x189c8a9ef254dc39 = t402;

    // 0x189c8a9ef254dc3d: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t403;
    *(uint8_t*)0x189c8a9ef254dc39 = t403;

    // 0x189c8a9ef254dc3f: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t404;
    *(uint8_t*)0x189c8a9ef254dc39 = t404;

    // 0x189c8a9ef254dc41: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t405;
    *(uint8_t*)0x189c8a9ef254dc39 = t405;

    // 0x189c8a9ef254dc43: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t406;
    *(uint8_t*)0x189c8a9ef254dc39 = t406;

    // 0x189c8a9ef254dc45: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t407;
    *(uint8_t*)0x189c8a9ef254dc39 = t407;

    // 0x189c8a9ef254dc47: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t408;
    *(uint8_t*)0x189c8a9ef254dc39 = t408;

    // 0x189c8a9ef254dc49: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t409;
    *(uint8_t*)0x189c8a9ef254dc39 = t409;

    // 0x189c8a9ef254dc4b: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t410;
    *(uint8_t*)0x189c8a9ef254dc39 = t410;

    // 0x189c8a9ef254dc4d: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t411;
    *(uint8_t*)0x189c8a9ef254dc39 = t411;

    // 0x189c8a9ef254dc4f: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t412;
    *(uint8_t*)0x189c8a9ef254dc39 = t412;

    // 0x189c8a9ef254dc51: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t413;
    *(uint8_t*)0x189c8a9ef254dc39 = t413;

    // 0x189c8a9ef254dc53: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t414;
    *(uint8_t*)0x189c8a9ef254dc39 = t414;

    // 0x189c8a9ef254dc55: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t415;
    *(uint8_t*)0x189c8a9ef254dc39 = t415;

    // 0x189c8a9ef254dc57: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t416;
    *(uint8_t*)0x189c8a9ef254dc39 = t416;

    // 0x189c8a9ef254dc59: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t417;
    *(uint8_t*)0x189c8a9ef254dc39 = t417;

    // 0x189c8a9ef254dc5b: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t418;
    *(uint8_t*)0x189c8a9ef254dc39 = t418;

    // 0x189c8a9ef254dc5d: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t419;
    *(uint8_t*)0x189c8a9ef254dc39 = t419;

    // 0x189c8a9ef254dc5f: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t420;
    *(uint8_t*)0x189c8a9ef254dc39 = t420;

    // 0x189c8a9ef254dc61: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t421;
    *(uint8_t*)0x189c8a9ef254dc39 = t421;

    // 0x189c8a9ef254dc63: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t422;
    *(uint8_t*)0x189c8a9ef254dc39 = t422;

    // 0x189c8a9ef254dc65: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t423;
    *(uint8_t*)0x189c8a9ef254dc39 = t423;

    // 0x189c8a9ef254dc67: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t424;
    *(uint8_t*)0x189c8a9ef254dc39 = t424;

    // 0x189c8a9ef254dc69: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t425;
    *(uint8_t*)0x189c8a9ef254dc39 = t425;

    // 0x189c8a9ef254dc6b: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t426;
    *(uint8_t*)0x189c8a9ef254dc39 = t426;

    // 0x189c8a9ef254dc6d: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t427;
    *(uint8_t*)0x189c8a9ef254dc39 = t427;

    // 0x189c8a9ef254dc6f: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t428;
    *(uint8_t*)0x189c8a9ef254dc39 = t428;

    // 0x189c8a9ef254dc71: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t429;
    *(uint8_t*)0x189c8a9ef254dc39 = t429;

    // 0x189c8a9ef254dc73: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t430;
    *(uint8_t*)0x189c8a9ef254dc39 = t430;

    // 0x189c8a9ef254dc75: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t431;
    *(uint8_t*)0x189c8a9ef254dc39 = t431;

    // 0x189c8a9ef254dc77: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t432;
    *(uint8_t*)0x189c8a9ef254dc39 = t432;

    // 0x189c8a9ef254dc79: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t433;
    *(uint8_t*)0x189c8a9ef254dc39 = t433;

    // 0x189c8a9ef254dc7b: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t434;
    *(uint8_t*)0x189c8a9ef254dc39 = t434;

    // 0x189c8a9ef254dc7d: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t435;
    *(uint8_t*)0x189c8a9ef254dc39 = t435;

    // 0x189c8a9ef254dc7f: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t436;
    *(uint8_t*)0x189c8a9ef254dc39 = t436;

    // 0x189c8a9ef254dc81: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t437;
    *(uint8_t*)0x189c8a9ef254dc39 = t437;

    // 0x189c8a9ef254dc83: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t438;
    *(uint8_t*)0x189c8a9ef254dc39 = t438;

    // 0x189c8a9ef254dc85: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t439;
    *(uint8_t*)0x189c8a9ef254dc39 = t439;

    // 0x189c8a9ef254dc87: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t440;
    *(uint8_t*)0x189c8a9ef254dc39 = t440;

    // 0x189c8a9ef254dc89: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t441;
    *(uint8_t*)0x189c8a9ef254dc39 = t441;

    // 0x189c8a9ef254dc8b: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t442;
    *(uint8_t*)0x189c8a9ef254dc39 = t442;

    // 0x189c8a9ef254dc8d: add byte ptr [rax], al
    *(uint8_t*)0x189c8a9ef254dc39 = t443;
    *(uint8_t*)0x189c8a9ef254dc39 = t443;
```

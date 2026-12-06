# Devirtualized pseudocode — chain driver_140462ea5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140462ea5` |
| seed | `0xf975991de3fce049` |
| insns_emulated | `3688` |
| expected_insns | `1015` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8cef9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 959 |
| raw mem_writes | 6288 |
| stmts after lifting | 2109 |
| constant-only writes before fold | 1230 |
| constant-only writes after fold  | 1230 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 674 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cefb
```

## CSE common sub-expressions

```
    t1 = (v4522 ^ v4518)
    t2 = (v4524 * v4518)
    t3 = (v4535 >> 0x3c)
    t4 = (v4544 >> 0x20)
    t5 = (v4546 >> (zext<64>(extract<7:0>(v4537)) & 0x3f))
    t6 = (v4553 ^ v4531)
    t7 = (v4570 * v4518)
    t8 = (v4585 ^ v4583)
    t9 = (v4587 * v4583)
   t10 = (v4598 >> 0x3c)
   t11 = (v4607 >> 0x20)
   t12 = (v4609 >> (zext<64>(extract<7:0>(v4600)) & 0x3f))
   t13 = (v4625 ^ v4623)
   t14 = (v4627 * v4623)
   t15 = (v4638 >> 0x3c)
   t16 = (v4647 >> 0x20)
   t17 = (v4649 >> (zext<64>(extract<7:0>(v4640)) & 0x3f))
   t18 = (v4616 ^ v4594)
   t19 = (v4663 * v4583)
   t20 = (v4656 ^ v4634)
   t21 = (v4674 * v4623)
   t22 = (v4681 ^ v4670)
   t23 = (v4692 ^ v4685)
   t24 = (v4703 ^ v4701)
   t25 = (v4705 * v4701)
   t26 = (v4716 >> 0x3c)
   t27 = (v4725 >> 0x20)
   t28 = (v4727 >> (zext<64>(extract<7:0>(v4718)) & 0x3f))
   t29 = (v4734 ^ v4712)
   t30 = (v4741 * v4701)
   t31 = (v4748 ^ v4670)
   t32 = (v4759 ^ v4752)
   t33 = (v4581 ^ v4670)
   t34 = (v4811 + v4793)
   t35 = (v4761 | v4694)
   t36 = concat(0x0, ((v4833 == 1) ? 0x1 : 0x0))
   t37 = (v4520 ^ v4837)
   t38 = (v4839 * v4837)
   t39 = (v4850 >> 0x3c)
   t40 = (v4859 >> 0x20)
   t41 = (v4861 >> (zext<64>(extract<7:0>(v4852)) & 0x3f))
   t42 = (v4868 ^ v4846)
   t43 = (v4875 * v4837)
   t44 = (v4882 ^ v4670)
   t45 = concat(0x0, ((v4908 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4960)
   t47 = (v4813 * v4968)
   t48 = (v5067 - v5043)
   t49 = (v5369 - v5361)
   t50 = (v5379 + v5371)
   t51 = (v5470 - v5433)
   t52 = (v5522 + v5472)
   t53 = (v5742 - v5716)
   t54 = (v5941 - v5433)
   t55 = (v5972 + v5964)
   t56 = zext<?>(v5988)
   t57 = zext<?>(v6018)
   t58 = (v6026 >> 0x1f)
   t59 = concat(0x0, (((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v6090)
   t61 = (v6109 << 0x1f)
   t62 = (v6019 | v6119)
   t63 = zext<?>(v6133)
   t64 = (v5986 >> 0x3e)
   t65 = concat(extract<63:8>(v6134), (((~(v6182) & ~(v6186)) == 1) ? 0x1 : 0x0))
   t66 = concat(extract<63:8>(v6091), ((v6195 == 1) ? 0x1 : 0x0))
   t67 = concat(0x0, ((((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0) & ((v6195 == 1) ? 0x1 : 0x0)))
   t68 = concat(0x0, (((((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0) & ((v6195 == 1) ? 0x1 : 0x0)) | (((~(v6182) & ~(v6186)) == 1) ? 0x1 : 0x0)))
   t69 = concat(extract<63:8>(v6091), 0x0)
   t70 = concat(0x0, ((((((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0) & ((v6195 == 1) ? 0x1 : 0x0)) | (((~(v6182) & ~(v6186)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6164)))
   t71 = (v6262 & v6126)
   t72 = zext<?>(v6272)
   t73 = (v6273 << 0x3e)
   t74 = (v6264 | v6275)
   t75 = (v6291 ^ v6289)
   t76 = (v6293 * v6289)
   t77 = (v6304 >> 0x3c)
   t78 = (v6313 >> 0x20)
   t79 = (v6315 >> (zext<64>(extract<7:0>(v6306)) & 0x3f))
   t80 = (v6322 ^ v6300)
   t81 = (v6346 * v6289)
   t82 = (v6359 ^ v6357)
   t83 = (v6361 * v6357)
   t84 = (v6372 >> 0x3c)
   t85 = (v6381 >> 0x20)
   t86 = (v6383 >> (zext<64>(extract<7:0>(v6374)) & 0x3f))
   t87 = (v6390 ^ v6368)
   t88 = (v6397 * v6357)
   t89 = (v6353 ^ v6404)
   t90 = (v6415 ^ v6408)
   t91 = (v6426 ^ v6424)
   t92 = (v6428 * v6424)
   t93 = (v6439 >> 0x3c)
   t94 = (v6448 >> 0x20)
   t95 = (v6450 >> (zext<64>(extract<7:0>(v6441)) & 0x3f))
   t96 = (v6457 ^ v6435)
   t97 = (v6464 * v6424)
   t98 = (v6471 ^ v6404)
   t99 = (v6482 ^ v6475)
  t100 = (v6484 | v6417)
  t101 = concat(0xb25d5329564b13, ((v6496 == 1) ? 0x1 : 0x0))
  t102 = (v6509 ^ v6507)
  t103 = (v6511 * v6507)
  t104 = (v6522 >> 0x3c)
  t105 = (v6531 >> 0x20)
  t106 = (v6533 >> (zext<64>(extract<7:0>(v6524)) & 0x3f))
  t107 = (v6540 ^ v6518)
  t108 = (v6547 * v6507)
  t109 = (v6554 ^ v6404)
  t110 = concat(0x0, ((v6580 == 1) ? 0x1 : 0x0))
  t111 = (v6282 ^ v6593)
  t112 = (v6595 * v6593)
  t113 = (v6606 >> 0x3c)
  t114 = (v6615 >> 0x20)
  t115 = (v6617 >> (zext<64>(extract<7:0>(v6608)) & 0x3f))
  t116 = (v6624 ^ v6602)
  t117 = (v6631 * v6593)
  t118 = (v6638 ^ v6404)
  t119 = (v6649 - v5716)
  t120 = (v6675 + v6667)
  t121 = (v5433 + v2792)
  t122 = (v6729 - v6731)
  t123 = (v6769 * v6733)
  t124 = -(v6731)
  t125 = (v6731 + v6771)
  t126 = (v6775 - v6771)
  t127 = (v6733 - v6771)
  t128 = (v6910 - v6912)
  t129 = (v6963 + v6912)
  t130 = (0xd79e2 + (v7214 + v6721))
  t131 = (v7414 * v7418)
  t132 = (v7424 - v7420)
  t133 = (v7440 + v7432)
  t134 = (v7420 + v7404)
  t135 = (v7416 - v7420)
  t136 = (v7544 - v7542)
  t137 = (v7554 + v7546)
  t138 = (v7578 - v7570)
  t139 = (v7588 + v7580)
  t140 = (v7612 - v7604)
  t141 = (v6642 - v7604)
  t142 = (v7644 + v7636)
  t143 = (v7604 + v2792)
  t144 = (v7670 + v7662)
  t145 = (v7703 * v7418)
  t146 = (v7709 * v7418)
  t147 = (v7715 + v7711)
  t148 = (v7214 + v7729)
  t149 = (v7757 + v7749)
  t150 = (v7779 + v7771)
  t151 = (v7801 + v7793)
  t152 = (v7823 + v7815)
  t153 = (v7705 + v2908)
  t154 = (v7893 + v7885)
  t155 = (v7895 + v7216)
  t156 = extract<63:56>(v2048)
  t157 = extract<55:48>(v2048)
  t158 = extract<47:40>(v2048)
  t159 = extract<39:32>(v2048)
  t160 = extract<31:24>(v2048)
  t161 = extract<23:16>(v2048)
  t162 = extract<15:8>(v2048)
  t163 = extract<63:56>(v2050)
  t164 = extract<55:48>(v2050)
  t165 = extract<47:40>(v2050)
  t166 = extract<39:32>(v2050)
  t167 = extract<31:24>(v2050)
  t168 = extract<23:16>(v2050)
  t169 = extract<15:8>(v2050)
  t170 = extract<63:56>(v2054)
  t171 = extract<55:48>(v2054)
  t172 = extract<47:40>(v2054)
  t173 = extract<39:32>(v2054)
  t174 = extract<31:24>(v2054)
  t175 = extract<23:16>(v2054)
  t176 = extract<15:8>(v2054)
  t177 = extract<63:56>(v2058)
  t178 = extract<55:48>(v2058)
  t179 = extract<47:40>(v2058)
  t180 = extract<39:32>(v2058)
  t181 = extract<31:24>(v2058)
  t182 = extract<23:16>(v2058)
  t183 = extract<15:8>(v2058)
  t184 = extract<63:56>(v2056)
  t185 = extract<55:48>(v2056)
  t186 = extract<47:40>(v2056)
  t187 = extract<39:32>(v2056)
  t188 = extract<31:24>(v2056)
  t189 = extract<23:16>(v2056)
  t190 = extract<15:8>(v2056)
  t191 = extract<63:56>(v2051)
  t192 = extract<55:48>(v2051)
  t193 = extract<47:40>(v2051)
  t194 = extract<39:32>(v2051)
  t195 = extract<31:24>(v2051)
  t196 = extract<23:16>(v2051)
  t197 = extract<15:8>(v2051)
  t198 = extract<63:56>(v2053)
  t199 = extract<55:48>(v2053)
  t200 = extract<47:40>(v2053)
  t201 = extract<39:32>(v2053)
  t202 = extract<31:24>(v2053)
  t203 = extract<23:16>(v2053)
  t204 = extract<15:8>(v2053)
  t205 = extract<63:56>(v2055)
  t206 = extract<55:48>(v2055)
  t207 = extract<47:40>(v2055)
  t208 = extract<39:32>(v2055)
  t209 = extract<31:24>(v2055)
  t210 = extract<23:16>(v2055)
  t211 = extract<15:8>(v2055)
  t212 = extract<63:56>(v2057)
  t213 = extract<55:48>(v2057)
  t214 = extract<47:40>(v2057)
  t215 = extract<39:32>(v2057)
  t216 = extract<31:24>(v2057)
  t217 = extract<23:16>(v2057)
  t218 = extract<15:8>(v2057)
  t219 = extract<63:56>(v2403)
  t220 = extract<55:48>(v2403)
  t221 = extract<47:40>(v2403)
  t222 = extract<39:32>(v2403)
  t223 = extract<31:24>(v2403)
  t224 = extract<23:16>(v2403)
  t225 = extract<15:8>(v2403)
  t226 = extract<63:56>(v2059)
  t227 = extract<55:48>(v2059)
  t228 = extract<47:40>(v2059)
  t229 = extract<39:32>(v2059)
  t230 = extract<31:24>(v2059)
  t231 = extract<23:16>(v2059)
  t232 = extract<15:8>(v2059)
  t233 = extract<63:56>(v2049)
  t234 = extract<55:48>(v2049)
  t235 = extract<47:40>(v2049)
  t236 = extract<39:32>(v2049)
  t237 = extract<31:24>(v2049)
  t238 = extract<23:16>(v2049)
  t239 = extract<15:8>(v2049)
  t240 = extract<63:56>(v3021)
  t241 = extract<55:48>(v3021)
  t242 = extract<47:40>(v3021)
  t243 = extract<39:32>(v3021)
  t244 = extract<31:24>(v3021)
  t245 = extract<23:16>(v3021)
  t246 = extract<15:8>(v3021)
  t247 = extract<63:56>(v3034)
  t248 = extract<55:48>(v3034)
  t249 = extract<47:40>(v3034)
  t250 = extract<39:32>(v3034)
  t251 = extract<31:24>(v3034)
  t252 = extract<23:16>(v3034)
  t253 = extract<15:8>(v3034)
  t254 = extract<63:56>(v3073)
  t255 = extract<55:48>(v3073)
  t256 = extract<47:40>(v3073)
  t257 = extract<39:32>(v3073)
  t258 = extract<31:24>(v3073)
  t259 = extract<23:16>(v3073)
  t260 = extract<15:8>(v3073)
  t261 = extract<63:56>(v3099)
  t262 = extract<55:48>(v3099)
  t263 = extract<47:40>(v3099)
  t264 = extract<39:32>(v3099)
  t265 = extract<31:24>(v3099)
  t266 = extract<23:16>(v3099)
  t267 = extract<15:8>(v3099)
  t268 = extract<63:56>(v3112)
  t269 = extract<55:48>(v3112)
  t270 = extract<47:40>(v3112)
  t271 = extract<39:32>(v3112)
  t272 = extract<31:24>(v3112)
  t273 = extract<23:16>(v3112)
  t274 = extract<15:8>(v3112)
  t275 = extract<63:56>(v3125)
  t276 = extract<55:48>(v3125)
  t277 = extract<47:40>(v3125)
  t278 = extract<39:32>(v3125)
  t279 = extract<31:24>(v3125)
  t280 = extract<23:16>(v3125)
  t281 = extract<15:8>(v3125)
  t282 = extract<63:56>(v3138)
  t283 = extract<55:48>(v3138)
  t284 = extract<47:40>(v3138)
  t285 = extract<39:32>(v3138)
  t286 = extract<31:24>(v3138)
  t287 = extract<23:16>(v3138)
  t288 = extract<15:8>(v3138)
  t289 = extract<63:56>(v4793)
  t290 = extract<55:48>(v4793)
  t291 = extract<47:40>(v4793)
  t292 = extract<39:32>(v4793)
  t293 = extract<31:24>(v4793)
  t294 = extract<23:16>(v4793)
  t295 = extract<15:8>(v4793)
  t296 = (v4886 - v4893)
  t297 = (extract<31:0>(v4918) & extract<31:0>(v4835))
  t298 = extract<63:56>(v4961)
  t299 = extract<55:48>(v4961)
  t300 = extract<47:40>(v4961)
  t301 = extract<39:32>(v4961)
  t302 = extract<31:24>(v4960)
  t303 = extract<23:16>(v4960)
  t304 = extract<15:8>(v4960)
  t305 = extract<63:56>(v5716)
  t306 = extract<55:48>(v5716)
  t307 = extract<47:40>(v5716)
  t308 = extract<39:32>(v5716)
  t309 = extract<31:24>(v5716)
  t310 = extract<23:16>(v5716)
  t311 = extract<15:8>(v5716)
  t312 = extract<31:0>(v5986)
  t313 = (v5988 & 0x7fffffff)
  t314 = -(v6018)
  t315 = (extract<31:0>(v6028) + extract<31:0>(v6088))
  t316 = (v6090 & 0x7fffffff)
  t317 = -(v6133)
  t318 = ((((((~(v6082) & ~(v6086)) == 1) ? 0x1 : 0x0) & ((v6195 == 1) ? 0x1 : 0x0)) | (((~(v6182) & ~(v6186)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6164))
  t319 = zext<?>(v6271)
  t320 = (v6558 - v6565)
  t321 = extract<63:56>(v6871)
  t322 = extract<55:48>(v6871)
  t323 = extract<47:40>(v6871)
  t324 = extract<39:32>(v6871)
  t325 = extract<31:24>(v6871)
  t326 = extract<23:16>(v6871)
  t327 = extract<15:8>(v6871)
  t328 = extract<63:56>(v6967)
  t329 = extract<55:48>(v6967)
  t330 = extract<47:40>(v6967)
  t331 = extract<39:32>(v6967)
  t332 = extract<31:24>(v6967)
  t333 = extract<23:16>(v6967)
  t334 = extract<15:8>(v6967)
  t335 = extract<63:56>(v7216)
  t336 = extract<55:48>(v7216)
  t337 = extract<47:40>(v7216)
  t338 = extract<39:32>(v7216)
  t339 = extract<31:24>(v7216)
  t340 = extract<23:16>(v7216)
  t341 = extract<15:8>(v7216)
  t342 = extract<63:56>(v7242)
  t343 = extract<55:48>(v7242)
  t344 = extract<47:40>(v7242)
  t345 = extract<39:32>(v7242)
  t346 = extract<31:24>(v7242)
  t347 = extract<23:16>(v7242)
  t348 = extract<15:8>(v7242)
  t349 = extract<63:56>(v7255)
  t350 = extract<55:48>(v7255)
  t351 = extract<47:40>(v7255)
  t352 = extract<39:32>(v7255)
  t353 = extract<31:24>(v7255)
  t354 = extract<23:16>(v7255)
  t355 = extract<15:8>(v7255)
  t356 = extract<63:56>(v7374)
  t357 = extract<55:48>(v7374)
  t358 = extract<47:40>(v7374)
  t359 = extract<39:32>(v7374)
  t360 = extract<31:24>(v7374)
  t361 = extract<23:16>(v7374)
  t362 = extract<15:8>(v7374)
  t363 = extract<63:56>(v7488)
  t364 = extract<55:48>(v7488)
  t365 = extract<47:40>(v7488)
  t366 = extract<39:32>(v7488)
  t367 = extract<31:24>(v7488)
  t368 = extract<23:16>(v7488)
  t369 = extract<15:8>(v7488)
  t370 = extract<63:56>(v7523)
  t371 = extract<55:48>(v7523)
  t372 = extract<47:40>(v7523)
  t373 = extract<39:32>(v7523)
  t374 = extract<31:24>(v7523)
  t375 = extract<23:16>(v7523)
  t376 = extract<15:8>(v7523)
  t377 = extract<63:56>(v7684)
  t378 = extract<55:48>(v7684)
  t379 = extract<47:40>(v7684)
  t380 = extract<39:32>(v7684)
  t381 = extract<31:24>(v7684)
  t382 = extract<23:16>(v7684)
  t383 = extract<15:8>(v7684)
  t384 = extract<7:0>(v7971)
  t385 = (0x2 * extract<7:0>(v7971))
  t386 = (0x3 * extract<7:0>(v7971))
  t387 = (0x4 * extract<7:0>(v7971))
  t388 = (0x5 * extract<7:0>(v7971))
  t389 = (0x6 * extract<7:0>(v7971))
  t390 = (0x7 * extract<7:0>(v7971))
  t391 = (0x8 * extract<7:0>(v7971))
  t392 = (0x9 * extract<7:0>(v7971))
  t393 = (0xa * extract<7:0>(v7971))
  t394 = (0xb * extract<7:0>(v7971))
  t395 = (0xc * extract<7:0>(v7971))
  t396 = (0xd * extract<7:0>(v7971))
  t397 = (0xe * extract<7:0>(v7971))
  t398 = (0xf * extract<7:0>(v7971))
  t399 = (0x10 * extract<7:0>(v7971))
  t400 = (0x11 * extract<7:0>(v7971))
  t401 = (0x12 * extract<7:0>(v7971))
  t402 = (0x13 * extract<7:0>(v7971))
  t403 = (0x14 * extract<7:0>(v7971))
  t404 = (0x15 * extract<7:0>(v7971))
  t405 = (0x16 * extract<7:0>(v7971))
  t406 = (0x17 * extract<7:0>(v7971))
  t407 = (0x18 * extract<7:0>(v7971))
  t408 = (0x19 * extract<7:0>(v7971))
  t409 = (0x1a * extract<7:0>(v7971))
  t410 = (0x1b * extract<7:0>(v7971))
  t411 = (0x1c * extract<7:0>(v7971))
  t412 = (0x1d * extract<7:0>(v7971))
  t413 = (0x1e * extract<7:0>(v7971))
  t414 = (0x1f * extract<7:0>(v7971))
  t415 = (0x20 * extract<7:0>(v7971))
  t416 = (0x21 * extract<7:0>(v7971))
  t417 = (0x22 * extract<7:0>(v7971))
  t418 = (0x23 * extract<7:0>(v7971))
  t419 = (0x24 * extract<7:0>(v7971))
  t420 = (0x25 * extract<7:0>(v7971))
  t421 = (0x26 * extract<7:0>(v7971))
  t422 = (0x27 * extract<7:0>(v7971))
  t423 = (0x28 * extract<7:0>(v7971))
  t424 = (0x29 * extract<7:0>(v7971))
  t425 = (0x2a * extract<7:0>(v7971))
  t426 = (0x2b * extract<7:0>(v7971))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d1079f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405f0d8c: mov rbp, rsp
    rbp = v2770;

    // 0x1405f0d96: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1405f0da1: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1405f0de3: mov r10, rsi
    r10 = v2863;

    // 0x1405f0e01: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1405f0e1c: mov r8, rdi
    r8 = v2927;

    // 0x1405f0e2a: mov rax, r11
    rax = v2942;

    // 0x1405f0e44: or r8, r10
    r8 = v2929;

    // 0x1405f0e4b: imul rdx, r8
    rdx = v2975;

    // 0x1405f0e55: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1405f0e5e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1405f0e73: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1405f0e7f: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1405f0e8e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1405f0e9a: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1405f0ea6: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1405f0eb5: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1405f0ec1: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1405f0f10: mov r14, r9
    r14 = v3194;

    // 0x1405f0f41: mov r12, r10
    r12 = v3153;

    // 0x1405f0f48: mov rcx, rax
    rcx = v3227;

    // 0x1405f0fb1: mov r10, rsi
    r10 = v3438;

    // 0x1405f0fb4: mov rdi, rsi
    rdi = v3438;

    // 0x1405f0fbe: mov rcx, r10
    rcx = v3458;

    // 0x1405f0fc5: mov r13, r10
    r13 = v3458;

    // 0x1405f0fe0: mov rcx, rsi
    rcx = v3496;

    // 0x1405f0fe7: mov r12, rsi
    r12 = v3496;

    // 0x1405f101d: mov rsi, rdi
    rsi = v3449;

    // 0x1405f1027: mov rcx, rsi
    rcx = v3585;

    // 0x1405f102e: mov r10, rsi
    r10 = v3585;

    // 0x1405f1061: mov rsi, rdi
    rsi = v3449;

    // 0x1405f106b: mov rcx, rsi
    rcx = v3668;

    // 0x1405f1072: mov r10, rsi
    r10 = v3668;

    // 0x1405f10a9: mov rsi, rcx
    rsi = v3729;

    // 0x1405f10ac: sub r15, rax
    r15 = v3738;

    // 0x1405f10af: imul r15, qword ptr [rbp - 0x50]
    r15 = v3752;

    // 0x1405f10b4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2908;

    // 0x1405f10bb: add r8, rax
    r8 = v3766;

    // 0x1405f10cf: mov r8, qword ptr [rbp - 0x38]
    r8 = v2805;

    // 0x1405f1101: add rdi, rcx
    rdi = v3848;

    // 0x1405f110e: mov rdx, r8
    rdx = v3803;

    // 0x1405f1114: mov r14, qword ptr [rbp - 0x28]
    r14 = v3060;

    // 0x1405f1118: mov rcx, r14
    rcx = v3890;

    // 0x1405f1121: mov r8, qword ptr [rbp - 0x10]
    r8 = v2895;

    // 0x1405f1129: sub rcx, rdi
    rcx = v3902;

    // 0x1405f112c: mov r10, rdi
    r10 = v3912;

    // 0x1405f117d: add rdx, rcx
    rdx = v3990;

    // 0x1405f1180: add r10, r11
    r10 = v2942;

    // 0x1405f1191: sub r11, rdx
    r11 = v4041;

    // 0x1405f11a4: add rdi, rdx
    rdi = v4067;

    // 0x1405f11a7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2863;

    // 0x1405f11af: add rdi, rax
    rdi = v4075;

    // 0x1405f11be: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3086;

    // 0x1405f11c2: mov r12, rdx
    r12 = v4110;

    // 0x1405f11c8: mov rax, rdx
    rax = v4110;

    // 0x1405f11cb: mov r14, rdx
    r14 = v4110;

    // 0x1405f11dc: mov rcx, r15
    rcx = v4139;

    // 0x1405f11ea: mov r11, rdi
    r11 = v4152;

    // 0x1405f11f8: add r11, r9
    r11 = v4165;

    // 0x1405f11fb: mov r10, r11
    r10 = v4169;

    // 0x1405f11fe: add r11, rcx
    r11 = v4145;

    // 0x1405f120e: add rdx, rdx
    rdx = v4189;

    // 0x1405f121b: add rcx, r11
    rcx = v4204;

    // 0x1405f121e: mov r8, rcx
    r8 = v4206;

    // 0x1405f1221: sub rcx, rdx
    rcx = v4206;

    // 0x1405f1234: mov rax, r14
    rax = v4123;

    // 0x1405f1267: mov rdx, r11
    rdx = v4179;

    // 0x1405f127a: mov r15, rax
    r15 = v4315;

    // 0x1405f12c9: mov r14, qword ptr [rbp - 0x38]
    r14 = v2805;

    // 0x1405f12e8: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3125;

    // 0x1405f12ec: mov rsi, rbx
    rsi = v4520;

    // 0x1405f12ef: xor rsi, rdx
    rsi = t1;

    // 0x1405f12f2: imul rsi, rdx
    rsi = t2;

    // 0x1405f12f6: mov rcx, rsi
    rcx = v4531;

    // 0x1405f12f9: shr rcx, 0x3c
    rcx = t3;

    // 0x1405f12fd: mov rdi, rsi
    rdi = v4531;

    // 0x1405f1300: shr rdi, 0x20
    rdi = t4;

    // 0x1405f1304: shr rdi, cl
    rdi = t5;

    // 0x1405f1314: xor rdi, rsi
    rdi = t6;

    // 0x1405f1317: imul rdi, rdx
    rdi = t7;

    // 0x1405f131b: mov r10, rdi
    r10 = v4577;

    // 0x1405f1328: mov r8, rbx
    r8 = v4520;

    // 0x1405f132b: xor r8, rax
    r8 = t8;

    // 0x1405f132e: imul r8, rax
    r8 = t9;

    // 0x1405f1332: mov rcx, r8
    rcx = v4594;

    // 0x1405f1335: shr rcx, 0x3c
    rcx = t10;

    // 0x1405f1339: mov rdi, r8
    rdi = v4594;

    // 0x1405f133c: shr rdi, 0x20
    rdi = t11;

    // 0x1405f1340: shr rdi, cl
    rdi = t12;

    // 0x1405f134d: mov rsi, rbx
    rsi = v4520;

    // 0x1405f1350: xor rsi, rdx
    rsi = t13;

    // 0x1405f1353: imul rsi, rdx
    rsi = t14;

    // 0x1405f1357: mov rcx, rsi
    rcx = v4634;

    // 0x1405f135a: shr rcx, 0x3c
    rcx = t15;

    // 0x1405f135e: mov r9, rsi
    r9 = v4634;

    // 0x1405f1361: shr r9, 0x20
    r9 = t16;

    // 0x1405f1365: shr r9, cl
    r9 = t17;

    // 0x1405f1368: xor rdi, r8
    rdi = t18;

    // 0x1405f136b: imul rdi, rax
    rdi = t19;

    // 0x1405f136f: xor r9, rsi
    r9 = t20;

    // 0x1405f1372: imul r9, rdx
    r9 = t21;

    // 0x1405f1376: xor r9, rdi
    r9 = t22;

    // 0x1405f1383: xor rax, r9
    rax = t23;

    // 0x1405f1390: mov rsi, rbx
    rsi = v4520;

    // 0x1405f1393: xor rsi, rdx
    rsi = t24;

    // 0x1405f1396: imul rsi, rdx
    rsi = t25;

    // 0x1405f139a: mov rcx, rsi
    rcx = v4712;

    // 0x1405f139d: shr rcx, 0x3c
    rcx = t26;

    // 0x1405f13a1: mov r8, rsi
    r8 = v4712;

    // 0x1405f13a4: shr r8, 0x20
    r8 = t27;

    // 0x1405f13a8: shr r8, cl
    r8 = t28;

    // 0x1405f13ab: xor r8, rsi
    r8 = t29;

    // 0x1405f13ae: imul r8, rdx
    r8 = t30;

    // 0x1405f13b2: xor r8, rdi
    r8 = t31;

    // 0x1405f13bf: xor rcx, r8
    rcx = t32;

    // 0x1405f13c2: mov r12, qword ptr [rbp - 0x10]
    r12 = v2895;

    // 0x1405f13ca: add r11, r15
    r11 = v4473;

    // 0x1405f13d4: xor r10, rdi
    r10 = t33;

    // 0x1405f13e5: add r8, r10
    r8 = t34;

    // 0x1405f13eb: or rcx, rax
    rcx = t35;

    // 0x1405f13ee: sete r10b
    r10 = t36;

    // 0x1405f13fc: xor rbx, rax
    rbx = t37;

    // 0x1405f13ff: imul rbx, rax
    rbx = t38;

    // 0x1405f1403: mov rcx, rbx
    rcx = v4846;

    // 0x1405f1406: shr rcx, 0x3c
    rcx = t39;

    // 0x1405f140a: mov rdx, rbx
    rdx = v4846;

    // 0x1405f140d: shr rdx, 0x20
    rdx = t40;

    // 0x1405f1411: shr rdx, cl
    rdx = t41;

    // 0x1405f1414: xor rdx, rbx
    rdx = t42;

    // 0x1405f1417: imul rdx, rax
    rdx = t43;

    // 0x1405f141b: xor rdx, rdi
    rdx = t44;

    // 0x1405f1437: mov rdx, qword ptr [rbp - 8]
    rdx = v3782;

    // 0x1405f143f: sete cl
    rcx = t45;

    // 0x1405f1442: mov rsi, rcx
    rsi = v4916;

    // 0x1405f144f: mov rdx, r15
    rdx = v4914;

    // 0x1405f1452: xor rdx, rax
    rdx = v4920;

    // 0x1405f1459: mov rcx, rdx
    rcx = v4931;

    // 0x1405f1460: mov r11, rdx
    r11 = v4931;

    // 0x1405f146a: and esi, r10d
    rsi = t46;

    // 0x1405f146d: mov rdi, rsi
    rdi = v4961;

    // 0x1405f1485: mov rsi, r15
    rsi = v4914;

    // 0x1405f1488: xor rsi, rax
    rsi = v4992;

    // 0x1405f148f: mov rcx, rsi
    rcx = v5003;

    // 0x1405f1496: mov rdx, rsi
    rdx = v5003;

    // 0x1405f14a7: imul r8, rdi
    r8 = t47;

    // 0x1405f14bf: sub rax, r8
    rax = t48;

    // 0x1405f14e6: mov r9, r15
    r9 = v4914;

    // 0x1405f14e9: xor r9, rsi
    r9 = v5107;

    // 0x1405f14f0: mov rcx, r9
    rcx = v5118;

    // 0x1405f14f7: mov r11, r9
    r11 = v5118;

    // 0x1405f152c: mov r9, r15
    r9 = v4914;

    // 0x1405f152f: xor r9, rsi
    r9 = v5191;

    // 0x1405f1536: mov rcx, r9
    rcx = v5202;

    // 0x1405f153d: mov r11, r9
    r11 = v5202;

    // 0x1405f1569: mov r11, rcx
    r11 = v5263;

    // 0x1405f1576: mov r9, r15
    r9 = v4914;

    // 0x1405f1579: xor r9, rsi
    r9 = v5272;

    // 0x1405f1580: mov rcx, r9
    rcx = v5283;

    // 0x1405f1587: mov r10, r9
    r10 = v5283;

    // 0x1405f1594: mov rbx, r11
    rbx = v5312;

    // 0x1405f15ac: add rax, r8
    rax = v5043;

    // 0x1405f15af: mov rcx, r10
    rcx = v5343;

    // 0x1405f15b2: sub rcx, rax
    rcx = t49;

    // 0x1405f15bf: add r11, rcx
    r11 = t50;

    // 0x1405f15cc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3449;

    // 0x1405f15d7: mov rcx, rdi
    rcx = v5400;

    // 0x1405f15de: mov rsi, rdi
    rsi = v5400;

    // 0x1405f15ec: add r11, rax
    r11 = v5361;

    // 0x1405f1600: mov rax, rsi
    rax = v5452;

    // 0x1405f1603: sub rax, r11
    rax = t51;

    // 0x1405f1610: mov r8, qword ptr [rbp - 0x58]
    r8 = v3086;

    // 0x1405f1614: mov rdi, r8
    rdi = v5482;

    // 0x1405f1617: xor rdi, rsi
    rdi = v5480;

    // 0x1405f161e: mov rcx, rdi
    rcx = v5493;

    // 0x1405f1625: mov rdx, rdi
    rdx = v5493;

    // 0x1405f1639: add rbx, rax
    rbx = t52;

    // 0x1405f163c: mov r10, qword ptr [rbp - 0x40]
    r10 = v3750;

    // 0x1405f1658: mov rdi, r8
    rdi = v5482;

    // 0x1405f165b: xor rdi, rsi
    rdi = v5563;

    // 0x1405f1662: mov rcx, rdi
    rcx = v5574;

    // 0x1405f1669: mov rax, rdi
    rax = v5574;

    // 0x1405f1687: mov rdi, r8
    rdi = v5482;

    // 0x1405f168a: mov r12, r8
    r12 = v5482;

    // 0x1405f168d: xor rdi, rsi
    rdi = v5621;

    // 0x1405f1694: mov rcx, rdi
    rcx = v5634;

    // 0x1405f169b: mov r9, rdi
    r9 = v5634;

    // 0x1405f16c9: mov rsi, rbx
    rsi = v5524;

    // 0x1405f16d3: mov r8, qword ptr [rbp - 0x18]
    r8 = v2863;

    // 0x1405f16da: lea rdi, [r11 + rsi]
    rdi = v5433;

    // 0x1405f16e5: mov r13, rsi
    r13 = v5701;

    // 0x1405f16f9: sub r10, rdi
    r10 = t53;

    // 0x1405f1717: mov rdi, r12
    rdi = v5625;

    // 0x1405f171a: xor rdi, rsi
    rdi = v5778;

    // 0x1405f1721: mov rcx, rdi
    rcx = v5789;

    // 0x1405f1728: mov r9, rdi
    r9 = v5789;

    // 0x1405f174e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4010;

    // 0x1405f1752: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4291;

    // 0x1405f1761: mov rbx, rsi
    rbx = v5866;

    // 0x1405f176e: mov rdi, r12
    rdi = v5625;

    // 0x1405f1771: xor rdi, rsi
    rdi = v5870;

    // 0x1405f1778: mov rcx, rdi
    rcx = v5881;

    // 0x1405f177f: mov r9, rdi
    r9 = v5881;

    // 0x1405f179c: sub r9, r11
    r9 = t54;

    // 0x1405f179f: sub r9, r13
    r9 = v5948;

    // 0x1405f17a2: sub r9, r10
    r9 = v5956;

    // 0x1405f17af: add r13, r9
    r13 = t55;

    // 0x1405f17b6: mov r8, qword ptr [rbp - 0x80]
    r8 = v3099;

    // 0x1405f17ba: mov esi, r8d
    rsi = t56;

    // 0x1405f17bd: sub esi, r14d
    rsi = t56;

    // 0x1405f17ce: and esi, edi
    rsi = t57;

    // 0x1405f17d0: mov rcx, r8
    rcx = v5986;

    // 0x1405f17d3: shr rcx, 0x1f
    rcx = t58;

    // 0x1405f17d7: mov rbx, r14
    rbx = v5864;

    // 0x1405f17da: mov r12, r14
    r12 = v5864;

    // 0x1405f17f2: seta dl
    rdx = t59;

    // 0x1405f17f5: add ecx, edx
    rcx = t60;

    // 0x1405f17f7: mov r9d, ecx
    r9 = t60;

    // 0x1405f17fa: sub r9d, ebx
    r9 = t60;

    // 0x1405f17fd: sub r9d, eax
    r9 = t60;

    // 0x1405f1800: mov r14d, r9d
    r14 = t60;

    // 0x1405f1803: shl r9, 0x1f
    r9 = t61;

    // 0x1405f1807: or rsi, r9
    rsi = t62;

    // 0x1405f180a: and r14d, edi
    r14 = t63;

    // 0x1405f1813: shr r8, 0x3e
    r8 = t64;

    // 0x1405f1817: mov r9, r12
    r9 = v6037;

    // 0x1405f1821: seta r14b
    r14 = t65;

    // 0x1405f182b: sete cl
    rcx = t66;

    // 0x1405f182e: and dl, cl
    rdx = t67;

    // 0x1405f1830: or dl, r14b
    rdx = t68;

    // 0x1405f1835: setne cl
    rcx = t69;

    // 0x1405f1842: add dl, r8b
    rdx = t70;

    // 0x1405f1845: sub dl, al
    rdx = t70;

    // 0x1405f1851: and rax, rsi
    rax = t71;

    // 0x1405f1854: movzx ecx, dl
    rcx = t72;

    // 0x1405f1857: shl rcx, 0x3e
    rcx = t73;

    // 0x1405f185b: or rax, rcx
    rax = t74;

    // 0x1405f1868: mov rdi, rax
    rdi = v6282;

    // 0x1405f186b: xor rdi, rsi
    rdi = t75;

    // 0x1405f186e: imul rdi, rsi
    rdi = t76;

    // 0x1405f1872: mov rcx, rdi
    rcx = v6300;

    // 0x1405f1875: shr rcx, 0x3c
    rcx = t77;

    // 0x1405f1879: mov rdx, rdi
    rdx = v6300;

    // 0x1405f187c: shr rdx, 0x20
    rdx = t78;

    // 0x1405f1880: shr rdx, cl
    rdx = t79;

    // 0x1405f188d: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4089;

    // 0x1405f1894: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4774;

    // 0x1405f189f: xor rdx, rdi
    rdx = t80;

    // 0x1405f18a2: imul rdx, rsi
    rdx = t81;

    // 0x1405f18b0: mov rdi, rax
    rdi = v6282;

    // 0x1405f18b3: xor rdi, rsi
    rdi = t82;

    // 0x1405f18b6: imul rdi, rsi
    rdi = t83;

    // 0x1405f18ba: mov rcx, rdi
    rcx = v6368;

    // 0x1405f18bd: shr rcx, 0x3c
    rcx = t84;

    // 0x1405f18c1: mov r14, rdi
    r14 = v6368;

    // 0x1405f18c4: shr r14, 0x20
    r14 = t85;

    // 0x1405f18c8: shr r14, cl
    r14 = t86;

    // 0x1405f18cb: xor r14, rdi
    r14 = t87;

    // 0x1405f18ce: imul r14, rsi
    r14 = t88;

    // 0x1405f18d2: xor rdx, r14
    rdx = t89;

    // 0x1405f18df: xor rsi, rdx
    rsi = t90;

    // 0x1405f18ec: mov rdi, rax
    rdi = v6282;

    // 0x1405f18ef: xor rdi, rdx
    rdi = t91;

    // 0x1405f18f2: imul rdi, rdx
    rdi = t92;

    // 0x1405f18f6: mov rcx, rdi
    rcx = v6435;

    // 0x1405f18f9: shr rcx, 0x3c
    rcx = t93;

    // 0x1405f18fd: mov r9, rdi
    r9 = v6435;

    // 0x1405f1900: shr r9, 0x20
    r9 = t94;

    // 0x1405f1904: shr r9, cl
    r9 = t95;

    // 0x1405f1907: xor r9, rdi
    r9 = t96;

    // 0x1405f190a: imul r9, rdx
    r9 = t97;

    // 0x1405f190e: xor r9, r14
    r9 = t98;

    // 0x1405f191b: xor rcx, r9
    rcx = t99;

    // 0x1405f191e: or rcx, rsi
    rcx = t100;

    // 0x1405f1921: sete dl
    rdx = t101;

    // 0x1405f1931: mov rdi, rax
    rdi = v6282;

    // 0x1405f1934: xor rdi, rsi
    rdi = t102;

    // 0x1405f1937: imul rdi, rsi
    rdi = t103;

    // 0x1405f193b: mov rcx, rdi
    rcx = v6518;

    // 0x1405f193e: shr rcx, 0x3c
    rcx = t104;

    // 0x1405f1942: mov r9, rdi
    r9 = v6518;

    // 0x1405f1945: shr r9, 0x20
    r9 = t105;

    // 0x1405f1949: shr r9, cl
    r9 = t106;

    // 0x1405f194c: xor r9, rdi
    r9 = t107;

    // 0x1405f194f: imul r9, rsi
    r9 = t108;

    // 0x1405f1953: xor r9, r14
    r9 = t109;

    // 0x1405f1966: sete r12b
    r12 = t110;

    // 0x1405f197a: xor rax, rdx
    rax = t111;

    // 0x1405f197d: imul rax, rdx
    rax = t112;

    // 0x1405f1981: mov rcx, rax
    rcx = v6602;

    // 0x1405f1984: shr rcx, 0x3c
    rcx = t113;

    // 0x1405f1988: mov r8, rax
    r8 = v6602;

    // 0x1405f198b: shr r8, 0x20
    r8 = t114;

    // 0x1405f198f: shr r8, cl
    r8 = t115;

    // 0x1405f1992: xor r8, rax
    r8 = t116;

    // 0x1405f1995: imul r8, rdx
    r8 = t117;

    // 0x1405f1999: xor r8, r14
    r8 = t118;

    // 0x1405f199c: mov rax, r8
    rax = v6642;

    // 0x1405f199f: sub rax, qword ptr [rbp - 0x98]
    rax = t119;

    // 0x1405f19a6: sub rax, r10
    rax = v6651;

    // 0x1405f19a9: sub rax, r13
    rax = v6659;

    // 0x1405f19b6: add rcx, rax
    rcx = t120;

    // 0x1405f19b9: add r11, qword ptr [rbp - 0x88]
    r11 = t121;

    // 0x1405f19c0: add r11, qword ptr [rbp - 0x90]
    r11 = v6685;

    // 0x1405f19c7: add r11, r10
    r11 = v6693;

    // 0x1405f19ca: add r11, r13
    r11 = v6701;

    // 0x1405f19d1: add r11, rcx
    r11 = v6709;

    // 0x1405f19d4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3021;

    // 0x1405f19d8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3099;

    // 0x1405f19dc: sub rsi, rdx
    rsi = t122;

    // 0x1405f19df: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2805;

    // 0x1405f19eb: mov rax, r15
    rax = v4914;

    // 0x1405f19f1: mov rcx, qword ptr [rbp - 8]
    rcx = v4961;

    // 0x1405f19f5: imul rcx, rsi
    rcx = t123;

    // 0x1405f19f9: sub rax, rdx
    rax = t124;

    // 0x1405f19fc: add rdx, rcx
    rdx = t125;

    // 0x1405f19ff: sub rax, rcx
    rax = t126;

    // 0x1405f1a02: sub rsi, rcx
    rsi = t127;

    // 0x1405f1a05: mov rcx, rsi
    rcx = v6799;

    // 0x1405f1a0d: add rdx, rax
    rdx = v6783;

    // 0x1405f1a10: sub rcx, rax
    rcx = v6807;

    // 0x1405f1a13: mov rax, r12
    rax = v6586;

    // 0x1405f1a16: or rax, qword ptr [rbp - 0x10]
    rax = v5912;

    // 0x1405f1a1a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5752;

    // 0x1405f1a1e: mov r9, rbx
    r9 = v6838;

    // 0x1405f1a21: mov r10, qword ptr [rbp - 0x28]
    r10 = v5312;

    // 0x1405f1a25: or r9, r10
    r9 = v6842;

    // 0x1405f1a28: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5534;

    // 0x1405f1a2c: or r9, rsi
    r9 = v6851;

    // 0x1405f1a2f: or r9, rax
    r9 = v6831;

    // 0x1405f1a36: add rcx, rdx
    rcx = v6813;

    // 0x1405f1a47: or rcx, rax
    rcx = v6831;

    // 0x1405f1a4a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3034;

    // 0x1405f1a4e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3112;

    // 0x1405f1a55: sub rdx, rdi
    rdx = t128;

    // 0x1405f1a58: mov rax, qword ptr [rbp - 0x70]
    rax = v2927;

    // 0x1405f1a5c: or rax, rbx
    rax = v6922;

    // 0x1405f1a5f: or rax, r10
    rax = v6924;

    // 0x1405f1a62: or rax, rsi
    rax = v6931;

    // 0x1405f1a65: or rax, rcx
    rax = v6938;

    // 0x1405f1a6c: imul rdx, rax
    rdx = v6914;

    // 0x1405f1a70: add rdx, rdi
    rdx = t129;

    // 0x1405f1a77: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2833;

    // 0x1405f1a7e: or rdx, rcx
    rdx = v6986;

    // 0x1405f1a8b: imul rax, rdx
    rax = v6995;

    // 0x1405f1a9c: imul rdi, qword ptr [rbp - 0xd8]
    rdi = v3047;

    // 0x1405f1aae: mov r10, r15
    r10 = v4914;

    // 0x1405f1af4: or r15, rcx
    r15 = v7131;

    // 0x1405f1b20: lea rax, [r14 + r11 + 0xd79e2]
    rax = t130;

    // 0x1405f1b2c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2673;

    // 0x1405f1b36: mov rax, qword ptr [rbp - 0x60]
    rax = v6871;

    // 0x1405f1b3e: mov rax, qword ptr [rbp - 0x68]
    rax = v6967;

    // 0x1405f1b77: or r15, r10
    r15 = v7344;

    // 0x1405f1b7a: mov rax, qword ptr [rbp - 0xf0]
    rax = v3073;

    // 0x1405f1b81: sub rax, r15
    rax = v7358;

    // 0x1405f1b84: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6945;

    // 0x1405f1b88: imul rax, rbx
    rax = v7360;

    // 0x1405f1b8c: add rax, r15
    rax = v7370;

    // 0x1405f1ba4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3086;

    // 0x1405f1ba8: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4473;

    // 0x1405f1bb2: mov rcx, rdx
    rcx = v7406;

    // 0x1405f1bb5: mov rsi, rdx
    rsi = v7406;

    // 0x1405f1bb8: mov r10, qword ptr [rbp - 8]
    r10 = v4961;

    // 0x1405f1bbc: imul rcx, r10
    rcx = t131;

    // 0x1405f1bc3: sub rax, rcx
    rax = t132;

    // 0x1405f1bd0: add rdx, rax
    rdx = t133;

    // 0x1405f1bd3: lea rax, [rcx + rdi]
    rax = t134;

    // 0x1405f1bd7: sub rsi, rcx
    rsi = t135;

    // 0x1405f1bda: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5049;

    // 0x1405f1be2: add rax, rdx
    rax = v7450;

    // 0x1405f1be5: mov rcx, rsi
    rcx = v7452;

    // 0x1405f1be8: sub rcx, rdx
    rcx = v7474;

    // 0x1405f1bef: add rcx, rax
    rcx = v7466;

    // 0x1405f1bf9: mov rax, qword ptr [rbp - 0xf8]
    rax = v3138;

    // 0x1405f1c00: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5864;

    // 0x1405f1c04: sub rax, rcx
    rax = v7507;

    // 0x1405f1c07: imul rax, rbx
    rax = v7511;

    // 0x1405f1c0b: add rax, rcx
    rax = v7519;

    // 0x1405f1c15: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4793;

    // 0x1405f1c19: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5343;

    // 0x1405f1c20: sub rdx, rcx
    rdx = t136;

    // 0x1405f1c2d: add rax, rdx
    rax = t137;

    // 0x1405f1c30: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5312;

    // 0x1405f1c38: add rax, rcx
    rax = v7542;

    // 0x1405f1c3b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5452;

    // 0x1405f1c42: sub rdx, rax
    rdx = t138;

    // 0x1405f1c4f: add rcx, rdx
    rcx = t139;

    // 0x1405f1c52: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5534;

    // 0x1405f1c5a: add rcx, rax
    rcx = v7570;

    // 0x1405f1c67: sub rax, rcx
    rax = t140;

    // 0x1405f1c6a: mov r9, qword ptr [rbp - 0x20]
    r9 = v5752;

    // 0x1405f1c72: sub r8, rcx
    r8 = t141;

    // 0x1405f1c75: sub r8, rax
    r8 = v7628;

    // 0x1405f1c82: add rdx, r8
    rdx = t142;

    // 0x1405f1c85: add rcx, qword ptr [rbp - 0x88]
    rcx = t143;

    // 0x1405f1c8c: add rcx, rax
    rcx = v7654;

    // 0x1405f1c99: add rax, rcx
    rax = t144;

    // 0x1405f1ca0: add rax, rdx
    rax = v7672;

    // 0x1405f1cb4: imul rax, r10
    rax = t145;

    // 0x1405f1cc2: imul rdx, r10
    rdx = t146;

    // 0x1405f1cd0: add rcx, rdx
    rcx = t147;

    // 0x1405f1cd7: sub rdx, rcx
    rdx = v7711;

    // 0x1405f1cda: add r14, rdx
    r14 = t148;

    // 0x1405f1ce1: sub rdx, r14
    rdx = v7729;

    // 0x1405f1cee: add rsi, rdx
    rsi = t149;

    // 0x1405f1cf5: sub rdx, rsi
    rdx = v7749;

    // 0x1405f1d02: add rdi, rdx
    rdi = t150;

    // 0x1405f1d09: sub rdx, rdi
    rdx = v7771;

    // 0x1405f1d16: add r8, rdx
    r8 = t151;

    // 0x1405f1d1e: sub rdx, r8
    rdx = v7793;

    // 0x1405f1d2b: add r10, rdx
    r10 = t152;

    // 0x1405f1d32: add rax, qword ptr [rbp - 0x78]
    rax = t153;

    // 0x1405f1d36: add rax, rcx
    rax = v7837;

    // 0x1405f1d39: add rax, r14
    rax = v7845;

    // 0x1405f1d3c: add rax, rsi
    rax = v7853;

    // 0x1405f1d3f: add rax, rdi
    rax = v7861;

    // 0x1405f1d42: add rax, r8
    rax = v7869;

    // 0x1405f1d45: add rax, r10
    rax = v7877;

    // 0x1405f1d52: add rcx, rax
    rcx = t154;

    // 0x1405f1d55: add rcx, qword ptr [rbp - 0x18]
    rcx = t155;

    // 0x1405f1d59: mov r12, r11
    r12 = v7229;

    // 0x1405f1d63: pop rbp
    rbp = v2057;

    // 0x1404724d4: mov rsp, r12
    rsp = v7911;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7242;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7255;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7011;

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
    r9 = v7374;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7488;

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
    rdx = v7523;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404724e4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t156;
    *(uint8_t*)0x7fff001fee4e = t157;
    *(uint8_t*)0x7fff001fee4d = t158;
    *(uint8_t*)0x7fff001fee4c = t159;
    *(uint8_t*)0x7fff001fee4b = t160;
    *(uint8_t*)0x7fff001fee4a = t161;
    *(uint8_t*)0x7fff001fee49 = t162;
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
    *(uint8_t*)0x7fff001fee77 = t163;
    *(uint8_t*)0x7fff001fee76 = t164;
    *(uint8_t*)0x7fff001fee75 = t165;
    *(uint8_t*)0x7fff001fee74 = t166;
    *(uint8_t*)0x7fff001fee73 = t167;
    *(uint8_t*)0x7fff001fee72 = t168;
    *(uint8_t*)0x7fff001fee71 = t169;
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
    *(uint8_t*)0x7fff001fee97 = t170;
    *(uint8_t*)0x7fff001fee96 = t171;
    *(uint8_t*)0x7fff001fee95 = t172;
    *(uint8_t*)0x7fff001fee94 = t173;
    *(uint8_t*)0x7fff001fee93 = t174;
    *(uint8_t*)0x7fff001fee92 = t175;
    *(uint8_t*)0x7fff001fee91 = t176;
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
    *(uint8_t*)0x7fff001feecf = t177;
    *(uint8_t*)0x7fff001feece = t178;
    *(uint8_t*)0x7fff001feecd = t179;
    *(uint8_t*)0x7fff001feecc = t180;
    *(uint8_t*)0x7fff001feecb = t181;
    *(uint8_t*)0x7fff001feeca = t182;
    *(uint8_t*)0x7fff001feec9 = t183;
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
    *(uint8_t*)0x7fff001fee27 = t184;
    *(uint8_t*)0x7fff001fee26 = t185;
    *(uint8_t*)0x7fff001fee25 = t186;
    *(uint8_t*)0x7fff001fee24 = t187;
    *(uint8_t*)0x7fff001fee23 = t188;
    *(uint8_t*)0x7fff001fee22 = t189;
    *(uint8_t*)0x7fff001fee21 = t190;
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
    *(uint8_t*)0x7fff001fef2f = t191;
    *(uint8_t*)0x7fff001fef2e = t192;
    *(uint8_t*)0x7fff001fef2d = t193;
    *(uint8_t*)0x7fff001fef2c = t194;
    *(uint8_t*)0x7fff001fef2b = t195;
    *(uint8_t*)0x7fff001fef2a = t196;
    *(uint8_t*)0x7fff001fef29 = t197;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t198;
    *(uint8_t*)0x7fff001fef3e = t199;
    *(uint8_t*)0x7fff001fef3d = t200;
    *(uint8_t*)0x7fff001fef3c = t201;
    *(uint8_t*)0x7fff001fef3b = t202;
    *(uint8_t*)0x7fff001fef3a = t203;
    *(uint8_t*)0x7fff001fef39 = t204;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t205;
    *(uint8_t*)0x7fff001fef46 = t206;
    *(uint8_t*)0x7fff001fef45 = t207;
    *(uint8_t*)0x7fff001fef44 = t208;
    *(uint8_t*)0x7fff001fef43 = t209;
    *(uint8_t*)0x7fff001fef42 = t210;
    *(uint8_t*)0x7fff001fef41 = t211;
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
    *(uint8_t*)0x7fff001fef67 = t212;
    *(uint8_t*)0x7fff001fef66 = t213;
    *(uint8_t*)0x7fff001fef65 = t214;
    *(uint8_t*)0x7fff001fef64 = t215;
    *(uint8_t*)0x7fff001fef63 = t216;
    *(uint8_t*)0x7fff001fef62 = t217;
    *(uint8_t*)0x7fff001fef61 = t218;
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
    *(uint8_t*)0x7fff001fef97 = t219;
    *(uint8_t*)0x7fff001fef96 = t220;
    *(uint8_t*)0x7fff001fef95 = t221;
    *(uint8_t*)0x7fff001fef94 = t222;
    *(uint8_t*)0x7fff001fef93 = t223;
    *(uint8_t*)0x7fff001fef92 = t224;
    *(uint8_t*)0x7fff001fef91 = t225;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t226;
    *(uint8_t*)0x7fff001fef9e = t227;
    *(uint8_t*)0x7fff001fef9d = t228;
    *(uint8_t*)0x7fff001fef9c = t229;
    *(uint8_t*)0x7fff001fef9b = t230;
    *(uint8_t*)0x7fff001fef9a = t231;
    *(uint8_t*)0x7fff001fef99 = t232;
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
    *(uint8_t*)0x7fff001fefb7 = t233;
    *(uint8_t*)0x7fff001fefb6 = t234;
    *(uint8_t*)0x7fff001fefb5 = t235;
    *(uint8_t*)0x7fff001fefb4 = t236;
    *(uint8_t*)0x7fff001fefb3 = t237;
    *(uint8_t*)0x7fff001fefb2 = t238;
    *(uint8_t*)0x7fff001fefb1 = t239;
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

    // 0x140462ebc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d107b0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d107c1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405f0d8b: push rbp
    *(uint8_t*)0x7fff001fee37 = t212;
    *(uint8_t*)0x7fff001fee36 = t213;
    *(uint8_t*)0x7fff001fee35 = t214;
    *(uint8_t*)0x7fff001fee34 = t215;
    *(uint8_t*)0x7fff001fee33 = t216;
    *(uint8_t*)0x7fff001fee32 = t217;
    *(uint8_t*)0x7fff001fee31 = t218;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405f0d9a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x3e;
    *(uint8_t*)0x7fff001fedae = 0x20;
    *(uint8_t*)0x7fff001fedad = 0xb2;
    *(uint8_t*)0x7fff001fedac = 0x6a;
    *(uint8_t*)0x7fff001fedab = 0x1b;
    *(uint8_t*)0x7fff001fedaa = 0x3;
    *(uint8_t*)0x7fff001feda9 = 0xab;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1405f0dc2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7ebaa649b79a2081;

    // 0x1405f0dc9: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2833;

    // 0x1405f0ddc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7ebaa649b79a2082;

    // 0x1405f0de6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2863;

    // 0x1405f0df6: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe82b99e159d69d4a;

    // 0x1405f0dfd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2895;

    // 0x1405f0e15: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe82b99e159d69d49;

    // 0x1405f0e1f: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v2927;

    // 0x1405f0e30: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2946;

    // 0x1405f0e47: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2983;

    // 0x1405f0e5a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t240;
    *(uint8_t*)0x7fff001fedd6 = t241;
    *(uint8_t*)0x7fff001fedd5 = t242;
    *(uint8_t*)0x7fff001fedd4 = t243;
    *(uint8_t*)0x7fff001fedd3 = t244;
    *(uint8_t*)0x7fff001fedd2 = t245;
    *(uint8_t*)0x7fff001fedd1 = t246;
    *(uint64_t*)0x7fff001fedd0 = v3021;

    // 0x1405f0e63: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t247;
    *(uint8_t*)0x7fff001fedce = t248;
    *(uint8_t*)0x7fff001fedcd = t249;
    *(uint8_t*)0x7fff001fedcc = t250;
    *(uint8_t*)0x7fff001fedcb = t251;
    *(uint8_t*)0x7fff001fedca = t252;
    *(uint8_t*)0x7fff001fedc9 = t253;
    *(uint64_t*)0x7fff001fedc8 = v3034;

    // 0x1405f0e6c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v3047;

    // 0x1405f0e7b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3060;

    // 0x1405f0e87: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t254;
    *(uint8_t*)0x7fff001fed46 = t255;
    *(uint8_t*)0x7fff001fed45 = t256;
    *(uint8_t*)0x7fff001fed44 = t257;
    *(uint8_t*)0x7fff001fed43 = t258;
    *(uint8_t*)0x7fff001fed42 = t259;
    *(uint8_t*)0x7fff001fed41 = t260;
    *(uint64_t*)0x7fff001fed40 = v3073;

    // 0x1405f0e96: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3086;

    // 0x1405f0ea2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t261;
    *(uint8_t*)0x7fff001fedb6 = t262;
    *(uint8_t*)0x7fff001fedb5 = t263;
    *(uint8_t*)0x7fff001fedb4 = t264;
    *(uint8_t*)0x7fff001fedb3 = t265;
    *(uint8_t*)0x7fff001fedb2 = t266;
    *(uint8_t*)0x7fff001fedb1 = t267;
    *(uint64_t*)0x7fff001fedb0 = v3099;

    // 0x1405f0eae: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t268;
    *(uint8_t*)0x7fff001fed66 = t269;
    *(uint8_t*)0x7fff001fed65 = t270;
    *(uint8_t*)0x7fff001fed64 = t271;
    *(uint8_t*)0x7fff001fed63 = t272;
    *(uint8_t*)0x7fff001fed62 = t273;
    *(uint8_t*)0x7fff001fed61 = t274;
    *(uint64_t*)0x7fff001fed60 = v3112;

    // 0x1405f0ebd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t275;
    *(uint8_t*)0x7fff001fee06 = t276;
    *(uint8_t*)0x7fff001fee05 = t277;
    *(uint8_t*)0x7fff001fee04 = t278;
    *(uint8_t*)0x7fff001fee03 = t279;
    *(uint8_t*)0x7fff001fee02 = t280;
    *(uint8_t*)0x7fff001fee01 = t281;
    *(uint64_t*)0x7fff001fee00 = v3125;

    // 0x1405f0ec9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t282;
    *(uint8_t*)0x7fff001fed3e = t283;
    *(uint8_t*)0x7fff001fed3d = t284;
    *(uint8_t*)0x7fff001fed3c = t285;
    *(uint8_t*)0x7fff001fed3b = t286;
    *(uint8_t*)0x7fff001fed3a = t287;
    *(uint8_t*)0x7fff001fed39 = t288;
    *(uint64_t*)0x7fff001fed38 = v3138;

    // 0x1405f0ee8: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x48;
    *(uint8_t*)0x7fff001fedfe = 0x6d;
    *(uint8_t*)0x7fff001fedfd = 0x26;
    *(uint8_t*)0x7fff001fedfc = 0xd6;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0x12;
    *(uint8_t*)0x7fff001fedf9 = 0xc8;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1405f0f13: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2908;

    // 0x1405f0f3a: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1405f0f57: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f0f7b: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f0f83: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f1019: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3449;

    // 0x1405f1090: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x51b611bc37013859;

    // 0x1405f10c1: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3782;

    // 0x1405f10f9: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3750;

    // 0x1405f1183: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4010;

    // 0x1405f11b2: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xd9;
    *(uint8_t*)0x7fff001fed76 = 0x2c;
    *(uint8_t*)0x7fff001fed75 = 0xfd;
    *(uint8_t*)0x7fff001fed74 = 0xc5;
    *(uint8_t*)0x7fff001fed73 = 0x35;
    *(uint8_t*)0x7fff001fed72 = 0x78;
    *(uint8_t*)0x7fff001fed71 = 0x83;
    *(uint64_t*)0x7fff001fed70 = v4089;

    // 0x1405f1250: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4291;

    // 0x1405f1283: cmp r9, r10
    *(bytes<0>*)<sym> = v4165;

    // 0x1405f128a: cmp rax, r10
    *(bytes<0>*)<sym> = v4315;

    // 0x1405f12a2: cmp r8, rdx
    *(bytes<0>*)<sym> = v4333;

    // 0x1405f12ab: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f12d7: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0xb4;
    *(uint8_t*)0x7fff001fed6e = 0x73;
    *(uint8_t*)0x7fff001fed6d = 0xee;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0xc7;
    *(uint8_t*)0x7fff001fed6a = 0xc8;
    *(uint8_t*)0x7fff001fed69 = 0xba;
    *(uint64_t*)0x7fff001fed68 = v4473;

    // 0x1405f13cd: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xb4;
    *(uint8_t*)0x7fff001fed96 = 0x73;
    *(uint8_t*)0x7fff001fed95 = 0xee;
    *(uint8_t*)0x7fff001fed94 = 0x7a;
    *(uint8_t*)0x7fff001fed93 = 0xc7;
    *(uint8_t*)0x7fff001fed92 = 0xc8;
    *(uint8_t*)0x7fff001fed91 = 0xba;
    *(uint64_t*)0x7fff001fed90 = v4774;

    // 0x1405f13d7: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t289;
    *(uint8_t*)0x7fff001fede6 = t290;
    *(uint8_t*)0x7fff001fede5 = t291;
    *(uint8_t*)0x7fff001fede4 = t292;
    *(uint8_t*)0x7fff001fede3 = t293;
    *(uint8_t*)0x7fff001fede2 = t294;
    *(uint8_t*)0x7fff001fede1 = t295;
    *(uint64_t*)0x7fff001fede0 = v4793;

    // 0x1405f142a: cmp rdx, rax
    *(bytes<0>*)<sym> = t296;

    // 0x1405f146a: and esi, r10d
    *(bytes<0>*)<sym> = t297;

    // 0x1405f1470: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t298;
    *(uint8_t*)0x7fff001fee2e = t299;
    *(uint8_t*)0x7fff001fee2d = t300;
    *(uint8_t*)0x7fff001fee2c = t301;
    *(uint8_t*)0x7fff001fee2b = t302;
    *(uint8_t*)0x7fff001fee2a = t303;
    *(uint8_t*)0x7fff001fee29 = t304;
    *(uint64_t*)0x7fff001fee28 = v4961;

    // 0x1405f14b1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5049;

    // 0x1405f14d5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8a52e590a76cce37;

    // 0x1405f151b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x702f5ef9fb8845;

    // 0x1405f155b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x52161b1f5b065275;

    // 0x1405f1597: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5312;

    // 0x1405f15a5: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x1e;
    *(uint8_t*)0x7fff001fed7e = 0xce;
    *(uint8_t*)0x7fff001fed7d = 0xb1;
    *(uint8_t*)0x7fff001fed7c = 0xa0;
    *(uint8_t*)0x7fff001fed7b = 0x6f;
    *(uint8_t*)0x7fff001fed7a = 0x7f;
    *(uint8_t*)0x7fff001fed79 = 0x72;
    *(uint64_t*)0x7fff001fed78 = v5343;

    // 0x1405f15f9: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x91;
    *(uint8_t*)0x7fff001fed86 = 0xc1;
    *(uint8_t*)0x7fff001fed85 = 0xa2;
    *(uint8_t*)0x7fff001fed84 = 0x27;
    *(uint8_t*)0x7fff001fed83 = 0xaf;
    *(uint8_t*)0x7fff001fed82 = 0xd;
    *(uint8_t*)0x7fff001fed81 = 0xc2;
    *(uint64_t*)0x7fff001fed80 = v5452;

    // 0x1405f1643: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5534;

    // 0x1405f16de: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t305;
    *(uint8_t*)0x7fff001fed9e = t306;
    *(uint8_t*)0x7fff001fed9d = t307;
    *(uint8_t*)0x7fff001fed9c = t308;
    *(uint8_t*)0x7fff001fed9b = t309;
    *(uint8_t*)0x7fff001fed9a = t310;
    *(uint8_t*)0x7fff001fed99 = t311;
    *(uint64_t*)0x7fff001fed98 = v5716;

    // 0x1405f16e8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5701;

    // 0x1405f16ff: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5752;

    // 0x1405f174b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x168a161f03d62b7f;

    // 0x1405f178e: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5912;

    // 0x1405f17ba: mov esi, r8d
    *(bytes<0>*)<sym> = t312;

    // 0x1405f17ce: and esi, edi
    *(bytes<0>*)<sym> = t313;

    // 0x1405f17dd: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5864;

    // 0x1405f17e7: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f17ef: cmp r9d, esi
    *(bytes<0>*)<sym> = t314;

    // 0x1405f17f5: add ecx, edx
    *(bytes<0>*)<sym> = t315;

    // 0x1405f180a: and r14d, edi
    *(bytes<0>*)<sym> = t316;

    // 0x1405f181e: cmp ebx, r14d
    *(bytes<0>*)<sym> = t317;

    // 0x1405f1825: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t316;

    // 0x1405f1833: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f1854: movzx ecx, dl
    *(bytes<0>*)<sym> = t318;
    *(bytes<0>*)<sym> = t319;

    // 0x1405f189b: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6333;

    // 0x1405f1963: cmp r9, rcx
    *(bytes<0>*)<sym> = t320;

    // 0x1405f1a39: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t321;
    *(uint8_t*)0x7fff001fedd6 = t322;
    *(uint8_t*)0x7fff001fedd5 = t323;
    *(uint8_t*)0x7fff001fedd4 = t324;
    *(uint8_t*)0x7fff001fedd3 = t325;
    *(uint8_t*)0x7fff001fedd2 = t326;
    *(uint8_t*)0x7fff001fedd1 = t327;
    *(uint64_t*)0x7fff001fedd0 = v6871;

    // 0x1405f1a68: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6945;

    // 0x1405f1a73: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t328;
    *(uint8_t*)0x7fff001fedce = t329;
    *(uint8_t*)0x7fff001fedcd = t330;
    *(uint8_t*)0x7fff001fedcc = t331;
    *(uint8_t*)0x7fff001fedcb = t332;
    *(uint8_t*)0x7fff001fedca = t333;
    *(uint8_t*)0x7fff001fedc9 = t334;
    *(uint64_t*)0x7fff001fedc8 = v6967;

    // 0x1405f1ac9: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f1ad1: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x1405f1af9: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f1b09: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f1b14: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1405f1b28: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t335;
    *(uint8_t*)0x7fff001fee1e = t336;
    *(uint8_t*)0x7fff001fee1d = t337;
    *(uint8_t*)0x7fff001fee1c = t338;
    *(uint8_t*)0x7fff001fee1b = t339;
    *(uint8_t*)0x7fff001fee1a = t340;
    *(uint8_t*)0x7fff001fee19 = t341;
    *(uint64_t*)0x7fff001fee18 = v7216;

    // 0x1405f1b33: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t335;
    *(uint8_t*)0x7fff001fee46 = t336;
    *(uint8_t*)0x7fff001fee45 = t337;
    *(uint8_t*)0x7fff001fee44 = t338;
    *(uint8_t*)0x7fff001fee43 = t339;
    *(uint8_t*)0x7fff001fee42 = t340;
    *(uint8_t*)0x7fff001fee41 = t341;
    *(uint64_t*)0x7fff001fee40 = v7216;

    // 0x1405f1b3a: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t342;
    *(uint8_t*)0x7fff001fee4e = t343;
    *(uint8_t*)0x7fff001fee4d = t344;
    *(uint8_t*)0x7fff001fee4c = t345;
    *(uint8_t*)0x7fff001fee4b = t346;
    *(uint8_t*)0x7fff001fee4a = t347;
    *(uint8_t*)0x7fff001fee49 = t348;
    *(uint64_t*)0x7fff001fee48 = v7242;

    // 0x1405f1b42: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t349;
    *(uint8_t*)0x7fff001fee76 = t350;
    *(uint8_t*)0x7fff001fee75 = t351;
    *(uint8_t*)0x7fff001fee74 = t352;
    *(uint8_t*)0x7fff001fee73 = t353;
    *(uint8_t*)0x7fff001fee72 = t354;
    *(uint8_t*)0x7fff001fee71 = t355;
    *(uint64_t*)0x7fff001fee70 = v7255;

    // 0x1405f1b46: mov qword ptr [r11 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7011;

    // 0x1405f1b55: test r13d, 0x3c00001
    *(bytes<0>*)<sym> = 0x3c00001;

    // 0x1405f1b8f: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t356;
    *(uint8_t*)0x7fff001fef2e = t357;
    *(uint8_t*)0x7fff001fef2d = t358;
    *(uint8_t*)0x7fff001fef2c = t359;
    *(uint8_t*)0x7fff001fef2b = t360;
    *(uint8_t*)0x7fff001fef2a = t361;
    *(uint8_t*)0x7fff001fef29 = t362;
    *(uint64_t*)0x7fff001fef28 = v7374;

    // 0x1405f1bf2: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t363;
    *(uint8_t*)0x7fff001fef36 = t364;
    *(uint8_t*)0x7fff001fef35 = t365;
    *(uint8_t*)0x7fff001fef34 = t366;
    *(uint8_t*)0x7fff001fef33 = t367;
    *(uint8_t*)0x7fff001fef32 = t368;
    *(uint8_t*)0x7fff001fef31 = t369;
    *(uint64_t*)0x7fff001fef30 = v7488;

    // 0x1405f1c0e: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t370;
    *(uint8_t*)0x7fff001fefb6 = t371;
    *(uint8_t*)0x7fff001fefb5 = t372;
    *(uint8_t*)0x7fff001fefb4 = t373;
    *(uint8_t*)0x7fff001fefb3 = t374;
    *(uint8_t*)0x7fff001fefb2 = t375;
    *(uint8_t*)0x7fff001fefb1 = t376;
    *(uint64_t*)0x7fff001fefb0 = v7523;

    // 0x1405f1ca3: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t377;
    *(uint8_t*)0x7fff001fefde = t378;
    *(uint8_t*)0x7fff001fefdd = t379;
    *(uint8_t*)0x7fff001fefdc = t380;
    *(uint8_t*)0x7fff001fefdb = t381;
    *(uint8_t*)0x7fff001fefda = t382;
    *(uint8_t*)0x7fff001fefd9 = t383;
    *(uint64_t*)0x7fff001fefd8 = v7684;

    // 0x1404724d7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1404724dc;

    // 0x1404724e4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1404724e8;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t384;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t384;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t385;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t385;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t386;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t386;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t387;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t387;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t388;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t388;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t389;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t389;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t390;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t390;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t391;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t391;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t392;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t392;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t393;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t393;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t394;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t394;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t395;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t395;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t396;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t396;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t397;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t397;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t398;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t398;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t399;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t399;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t400;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t400;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t401;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t401;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t402;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t402;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t403;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t403;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t404;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t404;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t405;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t405;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t406;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t406;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t407;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t407;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t408;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t408;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t409;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t409;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t410;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t410;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t411;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t411;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t412;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t412;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t413;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t413;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t414;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t414;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t415;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t415;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t416;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t416;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t417;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t417;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t418;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t418;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t419;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t419;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t420;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t420;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t421;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t421;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t422;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t422;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t423;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t423;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t424;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t424;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t425;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t425;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t426;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t426;
```

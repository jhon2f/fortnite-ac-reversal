# Devirtualized pseudocode — chain bdll_1803ca405

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ca405` |
| seed | `0xce3e691f181b970c` |
| insns_emulated | `3688` |
| expected_insns | `954` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1ddfb82cc178014d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 960 |
| raw mem_writes | 6530 |
| stmts after lifting | 2372 |
| constant-only writes before fold | 1355 |
| constant-only writes after fold  | 1355 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 749 |
| CSE duplicate RHS avoided | 80 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x9249d62819f019e0
   rcx = 0xd2bf56deb738fbdf
   rdx = 0x82
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0x1ddfb82cc178014f
```

## CSE common sub-expressions

```
    t1 = (v4455 ^ v4451)
    t2 = (v4457 * v4451)
    t3 = (v4468 >> 0x3c)
    t4 = (v4477 >> 0x20)
    t5 = (v4479 >> (zext<64>(extract<7:0>(v4470)) & 0x3f))
    t6 = (v4486 ^ v4464)
    t7 = (v4526 * v4451)
    t8 = (v4537 ^ v4539)
    t9 = (v4541 * v4539)
   t10 = (v4552 >> 0x3c)
   t11 = (v4561 >> 0x20)
   t12 = (v4563 >> (zext<64>(extract<7:0>(v4554)) & 0x3f))
   t13 = (v4570 ^ v4548)
   t14 = (v4577 * v4539)
   t15 = (v4584 ^ v4533)
   t16 = (v4659 ^ v4661)
   t17 = (v4663 * v4661)
   t18 = (v4674 >> 0x3c)
   t19 = (v4683 >> 0x20)
   t20 = (v4685 >> (zext<64>(extract<7:0>(v4676)) & 0x3f))
   t21 = (v4692 ^ v4670)
   t22 = (v4712 * v4661)
   t23 = (v4719 ^ v4533)
   t24 = concat(0x726e625d1aa88b, ((v4738 == 1) ? 0x1 : 0x0))
   t25 = (v4746 ^ v4748)
   t26 = (v4750 * v4748)
   t27 = (v4761 >> 0x3c)
   t28 = (v4770 >> 0x20)
   t29 = (v4772 >> (zext<64>(extract<7:0>(v4763)) & 0x3f))
   t30 = (v4779 ^ v4757)
   t31 = (v4792 * v4748)
   t32 = (v4799 ^ v4533)
   t33 = concat(extract<63:8>(v4803), ((v4818 == 1) ? 0x1 : 0x0))
   t34 = (v4826 ^ v4828)
   t35 = (v4830 * v4828)
   t36 = (v4841 >> 0x3c)
   t37 = (v4850 >> 0x20)
   t38 = (v4852 >> (zext<64>(extract<7:0>(v4843)) & 0x3f))
   t39 = (v4859 ^ v4837)
   t40 = (v4866 * v4828)
   t41 = (v4873 ^ v4533)
   t42 = (v4900 + v4892)
   t43 = zext<?>(v4910)
   t44 = concat(extract<63:8>(v4911), (((v4738 == 1) ? 0x1 : 0x0) & ((v4653 == 1) ? 0x1 : 0x0)))
   t45 = concat(extract<63:8>(v4911), ((((v4738 == 1) ? 0x1 : 0x0) & ((v4653 == 1) ? 0x1 : 0x0)) & ((v4818 == 1) ? 0x1 : 0x0)))
   t46 = zext<?>(v4928)
   t47 = (v5453 ^ v5449)
   t48 = (v5455 * v5449)
   t49 = (v5466 >> 0x3c)
   t50 = (v5475 >> 0x20)
   t51 = (v5477 >> (zext<64>(extract<7:0>(v5468)) & 0x3f))
   t52 = (v5484 ^ v5462)
   t53 = (v5500 ^ v5498)
   t54 = (v5504 * v5498)
   t55 = (v5515 >> 0x3c)
   t56 = (v5524 >> 0x20)
   t57 = (v5526 >> (zext<64>(extract<7:0>(v5517)) & 0x3f))
   t58 = (v5491 * v5449)
   t59 = (v5533 ^ v5511)
   t60 = (v5544 * v5498)
   t61 = (v5540 ^ v5551)
   t62 = (v5564 ^ v5562)
   t63 = (v5566 * v5562)
   t64 = (v5577 >> 0x3c)
   t65 = (v5586 >> 0x20)
   t66 = (v5588 >> (zext<64>(extract<7:0>(v5579)) & 0x3f))
   t67 = (v5602 ^ v5555)
   t68 = (v5595 ^ v5573)
   t69 = (v5611 * v5562)
   t70 = (v5618 ^ v5551)
   t71 = (v5629 ^ v5622)
   t72 = (v5631 | v5604)
   t73 = (v5647 ^ v5645)
   t74 = (v5649 * v5645)
   t75 = (v5660 >> 0x3c)
   t76 = (v5669 >> 0x20)
   t77 = (v5671 >> (zext<64>(extract<7:0>(v5662)) & 0x3f))
   t78 = (v5678 ^ v5656)
   t79 = (v5685 * v5645)
   t80 = (v5692 ^ v5551)
   t81 = (v5703 ^ v5696)
   t82 = (v5705 | v5638)
   t83 = concat(0x0, ((v5781 == 1) ? 0x1 : 0x0))
   t84 = (v5502 ^ v5785)
   t85 = (v5787 * v5785)
   t86 = (v5798 >> 0x3c)
   t87 = (v5807 >> 0x20)
   t88 = (v5809 >> (zext<64>(extract<7:0>(v5800)) & 0x3f))
   t89 = (v5816 ^ v5794)
   t90 = (v5829 * v5785)
   t91 = (v5836 ^ v5551)
   t92 = (v5890 + v5882)
   t93 = (v5969 + v2914)
   t94 = (v5971 + v5983)
   t95 = (v6003 + v6081)
   t96 = (v6117 - v6119)
   t97 = (v6197 - v6190)
   t98 = (v6207 + v6199)
   t99 = (v6355 - v6357)
  t100 = (v6359 - v6348)
  t101 = (v6375 + v6367)
  t102 = (v6396 ^ v3090)
  t103 = (v6411 - v6404)
  t104 = (v6475 - v6404)
  t105 = (v6491 - v6404)
  t106 = concat(0x0, ((v4738 == 1) ? 0x1 : 0x0))
  t107 = concat(0x0, (((v4738 == 1) ? 0x1 : 0x0) & ((v4818 == 1) ? 0x1 : 0x0)))
  t108 = concat(0x0, ((((v4738 == 1) ? 0x1 : 0x0) & ((v4818 == 1) ? 0x1 : 0x0)) & ((v4653 == 1) ? 0x1 : 0x0)))
  t109 = zext<?>(v6698)
  t110 = zext<?>(v6854)
  t111 = (v6857 * v6855)
  t112 = (v6863 * v6855)
  t113 = (v6865 + v3155)
  t114 = (v6877 + v6859)
  t115 = (v7106 + v5840)
  t116 = (v7146 + v7138)
  t117 = (v7773 * v7771)
  t118 = (v7779 >> 0x20)
  t119 = (v7788 >> 0x3c)
  t120 = (v7781 >> (zext<64>(extract<7:0>(v7790)) & 0x3f))
  t121 = (v7775 ^ v7797)
  t122 = (v7835 * v7771)
  t123 = (v7842 ^ v7609)
  t124 = (v7897 * v7846)
  t125 = (v7903 ^ v7899)
  t126 = zext<?>(v7925)
  t127 = (v7935 * v7846)
  t128 = (v7941 ^ v7937)
  t129 = (((~(v7990) & ~(v7994)) == 1) ? v7943 : v7986)
  t130 = (v7998 * v7846)
  t131 = (v8004 ^ v7609)
  t132 = (v8017 ^ v8000)
  t133 = (v8031 * v7846)
  t134 = (v8037 - v8033)
  t135 = extract<63:56>(v2059)
  t136 = extract<55:48>(v2059)
  t137 = extract<47:40>(v2059)
  t138 = extract<39:32>(v2059)
  t139 = extract<31:24>(v2059)
  t140 = extract<23:16>(v2059)
  t141 = extract<15:8>(v2059)
  t142 = extract<63:56>(v2050)
  t143 = extract<55:48>(v2050)
  t144 = extract<47:40>(v2050)
  t145 = extract<39:32>(v2050)
  t146 = extract<31:24>(v2050)
  t147 = extract<23:16>(v2050)
  t148 = extract<15:8>(v2050)
  t149 = extract<63:56>(v2056)
  t150 = extract<55:48>(v2056)
  t151 = extract<47:40>(v2056)
  t152 = extract<39:32>(v2056)
  t153 = extract<31:24>(v2056)
  t154 = extract<23:16>(v2056)
  t155 = extract<15:8>(v2056)
  t156 = extract<63:56>(v2048)
  t157 = extract<55:48>(v2048)
  t158 = extract<47:40>(v2048)
  t159 = extract<39:32>(v2048)
  t160 = extract<31:24>(v2048)
  t161 = extract<23:16>(v2048)
  t162 = extract<15:8>(v2048)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v2055)
  t171 = extract<55:48>(v2055)
  t172 = extract<47:40>(v2055)
  t173 = extract<39:32>(v2055)
  t174 = extract<31:24>(v2055)
  t175 = extract<23:16>(v2055)
  t176 = extract<15:8>(v2055)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2247)
  t192 = extract<55:48>(v2247)
  t193 = extract<47:40>(v2247)
  t194 = extract<39:32>(v2247)
  t195 = extract<31:24>(v2247)
  t196 = extract<23:16>(v2247)
  t197 = extract<15:8>(v2247)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2057)
  t213 = extract<55:48>(v2057)
  t214 = extract<47:40>(v2057)
  t215 = extract<39:32>(v2057)
  t216 = extract<31:24>(v2057)
  t217 = extract<23:16>(v2057)
  t218 = extract<15:8>(v2057)
  t219 = extract<63:56>(v2914)
  t220 = extract<55:48>(v2914)
  t221 = extract<47:40>(v2914)
  t222 = extract<39:32>(v2914)
  t223 = extract<31:24>(v2914)
  t224 = extract<23:16>(v2914)
  t225 = extract<15:8>(v2914)
  t226 = extract<63:56>(v2995)
  t227 = extract<55:48>(v2995)
  t228 = extract<47:40>(v2995)
  t229 = extract<39:32>(v2995)
  t230 = extract<31:24>(v2995)
  t231 = extract<23:16>(v2995)
  t232 = extract<15:8>(v2995)
  t233 = extract<63:56>(v3021)
  t234 = extract<55:48>(v3021)
  t235 = extract<47:40>(v3021)
  t236 = extract<39:32>(v3021)
  t237 = extract<31:24>(v3021)
  t238 = extract<23:16>(v3021)
  t239 = extract<15:8>(v3021)
  t240 = extract<63:56>(v3034)
  t241 = extract<55:48>(v3034)
  t242 = extract<47:40>(v3034)
  t243 = extract<39:32>(v3034)
  t244 = extract<31:24>(v3034)
  t245 = extract<23:16>(v3034)
  t246 = extract<15:8>(v3034)
  t247 = extract<63:56>(v3047)
  t248 = extract<55:48>(v3047)
  t249 = extract<47:40>(v3047)
  t250 = extract<39:32>(v3047)
  t251 = extract<31:24>(v3047)
  t252 = extract<23:16>(v3047)
  t253 = extract<15:8>(v3047)
  t254 = extract<63:56>(v3062)
  t255 = extract<55:48>(v3062)
  t256 = extract<47:40>(v3062)
  t257 = extract<39:32>(v3062)
  t258 = extract<31:24>(v3062)
  t259 = extract<23:16>(v3062)
  t260 = extract<15:8>(v3062)
  t261 = extract<63:56>(v3075)
  t262 = extract<55:48>(v3075)
  t263 = extract<47:40>(v3075)
  t264 = extract<39:32>(v3075)
  t265 = extract<31:24>(v3075)
  t266 = extract<23:16>(v3075)
  t267 = extract<15:8>(v3075)
  t268 = extract<63:56>(v3090)
  t269 = extract<55:48>(v3090)
  t270 = extract<47:40>(v3090)
  t271 = extract<39:32>(v3090)
  t272 = extract<31:24>(v3090)
  t273 = extract<23:16>(v3090)
  t274 = extract<15:8>(v3090)
  t275 = extract<63:56>(v3103)
  t276 = extract<55:48>(v3103)
  t277 = extract<47:40>(v3103)
  t278 = extract<39:32>(v3103)
  t279 = extract<31:24>(v3103)
  t280 = extract<23:16>(v3103)
  t281 = extract<15:8>(v3103)
  t282 = extract<63:56>(v3155)
  t283 = extract<55:48>(v3155)
  t284 = extract<47:40>(v3155)
  t285 = extract<39:32>(v3155)
  t286 = extract<31:24>(v3155)
  t287 = extract<23:16>(v3155)
  t288 = extract<15:8>(v3155)
  t289 = extract<63:56>(v3060)
  t290 = extract<55:48>(v3060)
  t291 = extract<47:40>(v3060)
  t292 = extract<39:32>(v3060)
  t293 = extract<31:24>(v3060)
  t294 = extract<23:16>(v3060)
  t295 = extract<15:8>(v3060)
  t296 = extract<63:56>(v3506)
  t297 = extract<55:48>(v3506)
  t298 = extract<47:40>(v3506)
  t299 = extract<39:32>(v3506)
  t300 = extract<31:24>(v3506)
  t301 = extract<23:16>(v3506)
  t302 = extract<15:8>(v3506)
  t303 = extract<63:56>(v3632)
  t304 = extract<55:48>(v3632)
  t305 = extract<47:40>(v3632)
  t306 = extract<39:32>(v3632)
  t307 = extract<31:24>(v3632)
  t308 = extract<23:16>(v3632)
  t309 = extract<15:8>(v3632)
  t310 = (v4638 - v4645)
  t311 = (v4723 - v4730)
  t312 = ((v4738 == 1) ? 0x1 : 0x0)
  t313 = (v4803 - v4810)
  t314 = ((v4818 == 1) ? 0x1 : 0x0)
  t315 = extract<31:0>(v4740)
  t316 = ((((v4738 == 1) ? 0x1 : 0x0) & ((v4653 == 1) ? 0x1 : 0x0)) & ((v4818 == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v4927)
  t318 = extract<63:56>(v5840)
  t319 = extract<55:48>(v5840)
  t320 = extract<47:40>(v5840)
  t321 = extract<39:32>(v5840)
  t322 = extract<31:24>(v5840)
  t323 = extract<23:16>(v5840)
  t324 = extract<15:8>(v5840)
  t325 = extract<63:56>(v6085)
  t326 = extract<55:48>(v6085)
  t327 = extract<47:40>(v6085)
  t328 = extract<39:32>(v6085)
  t329 = extract<31:24>(v6085)
  t330 = extract<23:16>(v6085)
  t331 = extract<15:8>(v6085)
  t332 = extract<63:56>(v6167)
  t333 = extract<55:48>(v6167)
  t334 = extract<47:40>(v6167)
  t335 = extract<39:32>(v6167)
  t336 = extract<31:24>(v6167)
  t337 = extract<23:16>(v6167)
  t338 = extract<15:8>(v6167)
  t339 = extract<63:56>(v6521)
  t340 = extract<55:48>(v6521)
  t341 = extract<47:40>(v6521)
  t342 = extract<39:32>(v6521)
  t343 = extract<31:24>(v6521)
  t344 = extract<23:16>(v6521)
  t345 = extract<15:8>(v6521)
  t346 = ((((v4738 == 1) ? 0x1 : 0x0) & ((v4818 == 1) ? 0x1 : 0x0)) & ((v4653 == 1) ? 0x1 : 0x0))
  t347 = zext<?>(v6697)
  t348 = extract<63:56>(v6595)
  t349 = extract<55:48>(v6595)
  t350 = extract<47:40>(v6595)
  t351 = extract<39:32>(v6595)
  t352 = extract<31:24>(v6595)
  t353 = extract<23:16>(v6595)
  t354 = extract<15:8>(v6595)
  t355 = extract<31:0>(v3021)
  t356 = extract<63:56>(v6881)
  t357 = extract<55:48>(v6881)
  t358 = extract<47:40>(v6881)
  t359 = extract<39:32>(v6881)
  t360 = extract<31:24>(v6881)
  t361 = extract<23:16>(v6881)
  t362 = extract<15:8>(v6881)
  t363 = extract<63:56>(v7603)
  t364 = extract<55:48>(v7603)
  t365 = extract<47:40>(v7603)
  t366 = extract<39:32>(v7603)
  t367 = extract<31:24>(v7603)
  t368 = extract<23:16>(v7603)
  t369 = extract<15:8>(v7603)
  t370 = extract<63:56>(v7607)
  t371 = extract<55:48>(v7607)
  t372 = extract<47:40>(v7607)
  t373 = extract<39:32>(v7607)
  t374 = extract<31:24>(v7607)
  t375 = extract<23:16>(v7607)
  t376 = extract<15:8>(v7607)
  t377 = extract<63:56>(v7627)
  t378 = extract<55:48>(v7627)
  t379 = extract<47:40>(v7627)
  t380 = extract<39:32>(v7627)
  t381 = extract<31:24>(v7627)
  t382 = extract<23:16>(v7627)
  t383 = extract<15:8>(v7627)
  t384 = extract<63:56>(v7623)
  t385 = extract<55:48>(v7623)
  t386 = extract<47:40>(v7623)
  t387 = extract<39:32>(v7623)
  t388 = extract<31:24>(v7623)
  t389 = extract<23:16>(v7623)
  t390 = extract<15:8>(v7623)
  t391 = extract<63:56>(v7581)
  t392 = extract<55:48>(v7581)
  t393 = extract<47:40>(v7581)
  t394 = extract<39:32>(v7581)
  t395 = extract<31:24>(v7581)
  t396 = extract<23:16>(v7581)
  t397 = extract<15:8>(v7581)
  t398 = extract<63:56>(v7637)
  t399 = extract<55:48>(v7637)
  t400 = extract<47:40>(v7637)
  t401 = extract<39:32>(v7637)
  t402 = extract<31:24>(v7637)
  t403 = extract<23:16>(v7637)
  t404 = extract<15:8>(v7637)
  t405 = extract<63:56>(v7615)
  t406 = extract<55:48>(v7615)
  t407 = extract<47:40>(v7615)
  t408 = extract<39:32>(v7615)
  t409 = extract<31:24>(v7615)
  t410 = extract<23:16>(v7615)
  t411 = extract<15:8>(v7615)
  t412 = extract<63:56>(v7763)
  t413 = extract<55:48>(v7763)
  t414 = extract<47:40>(v7763)
  t415 = extract<39:32>(v7763)
  t416 = extract<31:24>(v7763)
  t417 = extract<23:16>(v7763)
  t418 = extract<15:8>(v7763)
  t419 = extract<31:0>(v7905)
  t420 = -(v7952)
  t421 = extract<63:56>(v7609)
  t422 = extract<55:48>(v7609)
  t423 = extract<47:40>(v7609)
  t424 = extract<39:32>(v7609)
  t425 = extract<31:24>(v7609)
  t426 = extract<23:16>(v7609)
  t427 = extract<15:8>(v7609)
  t428 = extract<7:0>(v8033)
  t429 = (0x2 * extract<7:0>(v8033))
  t430 = (0x3 * extract<7:0>(v8033))
  t431 = (0x4 * extract<7:0>(v8033))
  t432 = (0x5 * extract<7:0>(v8033))
  t433 = (0x6 * extract<7:0>(v8033))
  t434 = (0x7 * extract<7:0>(v8033))
  t435 = (0x8 * extract<7:0>(v8033))
  t436 = (0x9 * extract<7:0>(v8033))
  t437 = (0xa * extract<7:0>(v8033))
  t438 = (0xb * extract<7:0>(v8033))
  t439 = (0xc * extract<7:0>(v8033))
  t440 = (0xd * extract<7:0>(v8033))
  t441 = (0xe * extract<7:0>(v8033))
  t442 = (0xf * extract<7:0>(v8033))
  t443 = (0x10 * extract<7:0>(v8033))
  t444 = (0x11 * extract<7:0>(v8033))
  t445 = (0x12 * extract<7:0>(v8033))
  t446 = (0x13 * extract<7:0>(v8033))
  t447 = (0x14 * extract<7:0>(v8033))
  t448 = (0x15 * extract<7:0>(v8033))
  t449 = (0x16 * extract<7:0>(v8033))
  t450 = (0x17 * extract<7:0>(v8033))
  t451 = (0x18 * extract<7:0>(v8033))
  t452 = (0x19 * extract<7:0>(v8033))
  t453 = (0x1a * extract<7:0>(v8033))
  t454 = (0x1b * extract<7:0>(v8033))
  t455 = (0x1c * extract<7:0>(v8033))
  t456 = (0x1d * extract<7:0>(v8033))
  t457 = (0x1e * extract<7:0>(v8033))
  t458 = (0x1f * extract<7:0>(v8033))
  t459 = (0x20 * extract<7:0>(v8033))
  t460 = (0x21 * extract<7:0>(v8033))
  t461 = (0x22 * extract<7:0>(v8033))
  t462 = (0x23 * extract<7:0>(v8033))
  t463 = (0x24 * extract<7:0>(v8033))
  t464 = (0x25 * extract<7:0>(v8033))
  t465 = (0x26 * extract<7:0>(v8033))
  t466 = (0x27 * extract<7:0>(v8033))
  t467 = (0x28 * extract<7:0>(v8033))
  t468 = (0x29 * extract<7:0>(v8033))
  t469 = (0x2a * extract<7:0>(v8033))
  t470 = (0x2b * extract<7:0>(v8033))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f973b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18169d597: mov rbp, rsp
    rbp = v2770;

    // 0x18169d5a1: mov r9, r12
    r9 = v2673;

    // 0x18169d5a4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18169d5af: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18169d5b7: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18169d5d3: mov rsi, r12
    rsi = v2820;

    // 0x18169d5d9: mov rdx, rsi
    rdx = v2824;

    // 0x18169d600: mov r10, r8
    r10 = v2869;

    // 0x18169d61f: mov rdx, qword ptr [r9 + 8]
    rdx = v2059;

    // 0x18169d642: or r8, r10
    r8 = v2944;

    // 0x18169d645: imul rax, r8
    rax = v2844;

    // 0x18169d656: mov rax, qword ptr [r9 + 0x38]
    rax = v2050;

    // 0x18169d65e: mov rax, qword ptr [r9 + 0x50]
    rax = v2234;

    // 0x18169d666: mov rax, qword ptr [r9 + 0x78]
    rax = v2048;

    // 0x18169d66e: mov rax, qword ptr [r9 + 0x80]
    rax = v2049;

    // 0x18169d679: mov r11, qword ptr [r9 + 0xa0]
    r11 = v2055;

    // 0x18169d687: mov rdx, qword ptr [r9 + 0xb8]
    rdx = v2054;

    // 0x18169d68e: mov rax, qword ptr [r9 + 0xc8]
    rax = v2051;

    // 0x18169d69c: mov rax, qword ptr [r9 + 0xf0]
    rax = v2247;

    // 0x18169d6ae: mov rbx, qword ptr [r9 + 0x120]
    rbx = v2058;

    // 0x18169d6bc: mov rax, qword ptr [r9 + 0x138]
    rax = v2053;

    // 0x18169d6e6: mov r10, qword ptr [r9 + 0x170]
    r10 = v2411;

    // 0x18169d6f1: mov r14, qword ptr [r9 + 0x178]
    r14 = v2057;

    // 0x18169d736: mov r10, rsi
    r10 = v2824;

    // 0x18169d749: imul r11, r8
    r11 = v3228;

    // 0x18169d76e: mov r9, rsi
    r9 = v2824;

    // 0x18169d781: imul r10, r8
    r10 = v3290;

    // 0x18169d7a6: mov r9, rsi
    r9 = v2824;

    // 0x18169d7b9: imul r10, r8
    r10 = v3352;

    // 0x18169d7de: mov rdi, rsi
    rdi = v2824;

    // 0x18169d7f1: imul r9, r8
    r9 = v3414;

    // 0x18169d816: mov rdi, rsi
    rdi = v2824;

    // 0x18169d829: imul r9, r8
    r9 = v3476;

    // 0x18169d83d: mov rax, qword ptr [rbp - 0x28]
    rax = v2914;

    // 0x18169d852: mov rdi, rsi
    rdi = v2824;

    // 0x18169d865: imul r9, r8
    r9 = v3540;

    // 0x18169d88a: mov rdi, rsi
    rdi = v2824;

    // 0x18169d89d: imul r9, r8
    r9 = v3602;

    // 0x18169d8b1: mov rax, qword ptr [rbp - 0x10]
    rax = v3075;

    // 0x18169d8c6: mov rdx, rsi
    rdx = v2824;

    // 0x18169d90b: imul rdi, r8
    rdi = v3666;

    // 0x18169d920: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3008;

    // 0x18169d927: mov rax, r12
    rax = v3759;

    // 0x18169d93a: imul r9, r8
    r9 = v3779;

    // 0x18169d96e: mov rax, qword ptr [rbp - 0x40]
    rax = v2901;

    // 0x18169d979: sub rsi, r10
    rsi = v3849;

    // 0x18169d98c: add rdx, r10
    rdx = v3875;

    // 0x18169d994: add rdx, r9
    rdx = v3883;

    // 0x18169d9d9: add r9, r10
    r9 = v3952;

    // 0x18169d9e9: mov r10, r12
    r10 = v3759;

    // 0x18169d9fc: imul r11, r8
    r11 = v3993;

    // 0x18169da27: imul r10, r8
    r10 = v4051;

    // 0x18169da3f: mov rax, qword ptr [rbp - 0x38]
    rax = v3142;

    // 0x18169da43: mov r10, rax
    r10 = v4092;

    // 0x18169da46: xor r10, r8
    r10 = v4090;

    // 0x18169da4d: mov rcx, r10
    rcx = v4103;

    // 0x18169da54: mov r11, r10
    r11 = v4103;

    // 0x18169da68: mov r13, rax
    r13 = v4092;

    // 0x18169da6b: mov rsi, rax
    rsi = v4092;

    // 0x18169da6e: xor r13, rbx
    r13 = v4132;

    // 0x18169da75: mov rcx, r13
    rcx = v4145;

    // 0x18169da7c: mov rax, r13
    rax = v4145;

    // 0x18169da9e: mov rbx, rsi
    rbx = v4136;

    // 0x18169daa1: xor rbx, r10
    rbx = v4196;

    // 0x18169daa8: mov rcx, rbx
    rcx = v4207;

    // 0x18169daaf: mov r8, rbx
    r8 = v4207;

    // 0x18169dacd: mov rbx, rsi
    rbx = v4136;

    // 0x18169dad0: xor rbx, r10
    rbx = v4254;

    // 0x18169dad7: mov rcx, rbx
    rcx = v4265;

    // 0x18169dade: mov r13, rbx
    r13 = v4265;

    // 0x18169db37: mov rax, rsi
    rax = v4136;

    // 0x18169db3a: xor rax, rbx
    rax = v4374;

    // 0x18169db41: mov rcx, rax
    rcx = v4385;

    // 0x18169db48: mov r13, rax
    r13 = v4385;

    // 0x18169db79: mov r13, qword ptr [rbp - 0x50]
    r13 = v3021;

    // 0x18169db7d: mov r11, r13
    r11 = v4453;

    // 0x18169db80: xor r11, rax
    r11 = t1;

    // 0x18169db83: imul r11, rax
    r11 = t2;

    // 0x18169db87: mov rcx, r11
    rcx = v4464;

    // 0x18169db8a: shr rcx, 0x3c
    rcx = t3;

    // 0x18169db8e: mov rbx, r11
    rbx = v4464;

    // 0x18169db91: shr rbx, 0x20
    rbx = t4;

    // 0x18169db95: shr rbx, cl
    rbx = t5;

    // 0x18169dba2: mov r12, qword ptr [rbp - 0x10]
    r12 = v3695;

    // 0x18169dbb1: xor rbx, r11
    rbx = t6;

    // 0x18169dbb4: imul rbx, rax
    rbx = t7;

    // 0x18169dbb8: mov rax, r13
    rax = v4453;

    // 0x18169dbc5: xor rax, rdi
    rax = t8;

    // 0x18169dbc8: imul rax, rdi
    rax = t9;

    // 0x18169dbcc: mov rcx, rax
    rcx = v4548;

    // 0x18169dbcf: shr rcx, 0x3c
    rcx = t10;

    // 0x18169dbd3: mov r10, rax
    r10 = v4548;

    // 0x18169dbd6: shr r10, 0x20
    r10 = t11;

    // 0x18169dbda: shr r10, cl
    r10 = t12;

    // 0x18169dbdd: xor r10, rax
    r10 = t13;

    // 0x18169dbe0: imul r10, rdi
    r10 = t14;

    // 0x18169dbe8: mov r14, qword ptr [rbp - 0x40]
    r14 = v2901;

    // 0x18169dbfc: sub rdi, r8
    rdi = v4603;

    // 0x18169dc14: xor r10, rbx
    r10 = t15;

    // 0x18169dc28: mov rax, r13
    rax = v4453;

    // 0x18169dc35: xor rax, r10
    rax = t16;

    // 0x18169dc38: imul rax, r10
    rax = t17;

    // 0x18169dc3c: mov rcx, rax
    rcx = v4670;

    // 0x18169dc3f: shr rcx, 0x3c
    rcx = t18;

    // 0x18169dc43: mov r11, rax
    r11 = v4670;

    // 0x18169dc46: shr r11, 0x20
    r11 = t19;

    // 0x18169dc4a: shr r11, cl
    r11 = t20;

    // 0x18169dc5b: xor r11, rax
    r11 = t21;

    // 0x18169dc5e: imul r11, r10
    r11 = t22;

    // 0x18169dc62: xor r11, rbx
    r11 = t23;

    // 0x18169dc72: sete r10b
    r10 = t24;

    // 0x18169dc7a: mov rax, r13
    rax = v4453;

    // 0x18169dc87: xor rax, rdx
    rax = t25;

    // 0x18169dc8a: imul rax, rdx
    rax = t26;

    // 0x18169dc8e: mov rcx, rax
    rcx = v4757;

    // 0x18169dc91: shr rcx, 0x3c
    rcx = t27;

    // 0x18169dc95: mov r9, rax
    r9 = v4757;

    // 0x18169dc98: shr r9, 0x20
    r9 = t28;

    // 0x18169dc9c: shr r9, cl
    r9 = t29;

    // 0x18169dca9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4013;

    // 0x18169dcb2: xor r9, rax
    r9 = t30;

    // 0x18169dcb5: imul r9, rdx
    r9 = t31;

    // 0x18169dcb9: xor r9, rbx
    r9 = t32;

    // 0x18169dcc9: sete r9b
    r9 = t33;

    // 0x18169dcd1: mov rax, r13
    rax = v4453;

    // 0x18169dcde: xor rax, rdx
    rax = t34;

    // 0x18169dce1: imul rax, rdx
    rax = t35;

    // 0x18169dce5: mov rcx, rax
    rcx = v4837;

    // 0x18169dce8: shr rcx, 0x3c
    rcx = t36;

    // 0x18169dcec: mov rsi, rax
    rsi = v4837;

    // 0x18169dcef: shr rsi, 0x20
    rsi = t37;

    // 0x18169dcf3: shr rsi, cl
    rsi = t38;

    // 0x18169dcf6: xor rsi, rax
    rsi = t39;

    // 0x18169dcf9: imul rsi, rdx
    rsi = t40;

    // 0x18169dcfd: xor rsi, rbx
    rsi = t41;

    // 0x18169dd00: add rdi, r8
    rdi = v4588;

    // 0x18169dd03: sub rsi, rdi
    rsi = v4877;

    // 0x18169dd10: add r12, rsi
    r12 = t42;

    // 0x18169dd13: mov eax, r10d
    rax = t43;

    // 0x18169dd16: and al, byte ptr [rbp - 0x10]
    rax = t44;

    // 0x18169dd19: and al, r9b
    rax = t45;

    // 0x18169dd1c: movzx eax, al
    rax = t46;

    // 0x18169dd34: mov r9, qword ptr [rbp - 0x38]
    r9 = v3142;

    // 0x18169dd38: mov rdx, r9
    rdx = v4955;

    // 0x18169dd3b: xor rdx, rax
    rdx = v4953;

    // 0x18169dd42: mov rcx, rdx
    rcx = v4966;

    // 0x18169dd49: mov rsi, rdx
    rsi = v4966;

    // 0x18169dd53: add r12, rdi
    r12 = v4884;

    // 0x18169dd67: mov rdi, r9
    rdi = v4955;

    // 0x18169dd6a: mov r11, r9
    r11 = v4955;

    // 0x18169dd6d: xor rdi, rdx
    rdi = v5014;

    // 0x18169dd74: mov rcx, rdi
    rcx = v5027;

    // 0x18169dd7b: mov rax, rdi
    rax = v5027;

    // 0x18169dda6: mov rdi, r9
    rdi = v4955;

    // 0x18169dda9: xor rdi, rsi
    rdi = v5083;

    // 0x18169ddb0: mov rcx, rdi
    rcx = v5094;

    // 0x18169ddb7: mov r9, rdi
    r9 = v5094;

    // 0x18169ddbe: shr r9, cl
    r9 = v5109;

    // 0x18169dde4: mov r14, r15
    r14 = v2809;

    // 0x18169dde7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2869;

    // 0x18169ddf8: sub r15, r12
    r15 = v5176;

    // 0x18169de16: mov rsi, r11
    rsi = v5018;

    // 0x18169de19: xor rsi, rdx
    rsi = v5212;

    // 0x18169de20: mov rcx, rsi
    rcx = v5223;

    // 0x18169de27: mov r9, rsi
    r9 = v5223;

    // 0x18169de5c: mov rsi, r11
    rsi = v5018;

    // 0x18169de5f: xor rsi, rdx
    rsi = v5296;

    // 0x18169de66: mov rcx, rsi
    rcx = v5307;

    // 0x18169de6d: mov rdi, rsi
    rdi = v5307;

    // 0x18169de88: mov rax, rdi
    rax = v5347;

    // 0x18169de8b: sub rax, r12
    rax = v5365;

    // 0x18169de8e: sub rax, r15
    rax = v5367;

    // 0x18169debe: mov rdi, r14
    rdi = v5165;

    // 0x18169ded5: mov r9, qword ptr [rbp - 0x78]
    r9 = v3034;

    // 0x18169ded9: mov rax, r9
    rax = v5451;

    // 0x18169dedc: xor rax, r10
    rax = t47;

    // 0x18169dedf: imul rax, r10
    rax = t48;

    // 0x18169dee3: mov rcx, rax
    rcx = v5462;

    // 0x18169dee6: shr rcx, 0x3c
    rcx = t49;

    // 0x18169deea: mov rdx, rax
    rdx = v5462;

    // 0x18169deed: shr rdx, 0x20
    rdx = t50;

    // 0x18169def1: shr rdx, cl
    rdx = t51;

    // 0x18169def4: xor rdx, rax
    rdx = t52;

    // 0x18169df01: mov r14, r9
    r14 = v5451;

    // 0x18169df04: mov rax, r9
    rax = v5451;

    // 0x18169df07: xor r14, r11
    r14 = t53;

    // 0x18169df0a: imul r14, r11
    r14 = t54;

    // 0x18169df0e: mov rcx, r14
    rcx = v5511;

    // 0x18169df11: shr rcx, 0x3c
    rcx = t55;

    // 0x18169df15: mov rsi, r14
    rsi = v5511;

    // 0x18169df18: shr rsi, 0x20
    rsi = t56;

    // 0x18169df1c: shr rsi, cl
    rsi = t57;

    // 0x18169df1f: imul rdx, r10
    rdx = t58;

    // 0x18169df23: xor rsi, r14
    rsi = t59;

    // 0x18169df26: imul rsi, r11
    rsi = t60;

    // 0x18169df2a: xor rdx, rsi
    rdx = t61;

    // 0x18169df37: mov r11, r9
    r11 = v5451;

    // 0x18169df3a: xor r11, r10
    r11 = t62;

    // 0x18169df3d: imul r11, r10
    r11 = t63;

    // 0x18169df41: mov rcx, r11
    rcx = v5573;

    // 0x18169df44: shr rcx, 0x3c
    rcx = t64;

    // 0x18169df48: mov r14, r11
    r14 = v5573;

    // 0x18169df4b: shr r14, 0x20
    r14 = t65;

    // 0x18169df4f: shr r14, cl
    r14 = t66;

    // 0x18169df5c: xor rcx, rdx
    rcx = t67;

    // 0x18169df5f: xor r14, r11
    r14 = t68;

    // 0x18169df62: imul r14, r10
    r14 = t69;

    // 0x18169df66: xor r14, rsi
    r14 = t70;

    // 0x18169df73: xor r11, r14
    r11 = t71;

    // 0x18169df76: or r11, rcx
    r11 = t72;

    // 0x18169df83: mov r10, r9
    r10 = v5451;

    // 0x18169df86: xor r10, rdx
    r10 = t73;

    // 0x18169df89: imul r10, rdx
    r10 = t74;

    // 0x18169df8d: mov rcx, r10
    rcx = v5656;

    // 0x18169df90: shr rcx, 0x3c
    rcx = t75;

    // 0x18169df94: mov r14, r10
    r14 = v5656;

    // 0x18169df97: shr r14, 0x20
    r14 = t76;

    // 0x18169df9b: shr r14, cl
    r14 = t77;

    // 0x18169df9e: xor r14, r10
    r14 = t78;

    // 0x18169dfa1: imul r14, rdx
    r14 = t79;

    // 0x18169dfa5: xor r14, rsi
    r14 = t80;

    // 0x18169dfb2: xor rcx, r14
    rcx = t81;

    // 0x18169dfc6: add r10, r12
    r10 = v4995;

    // 0x18169dfd3: sub rdx, r10
    rdx = v5742;

    // 0x18169dfe5: or rcx, r11
    rcx = t82;

    // 0x18169dfe8: sete r13b
    r13 = t83;

    // 0x18169dff6: xor rax, r14
    rax = t84;

    // 0x18169dff9: imul rax, r14
    rax = t85;

    // 0x18169dffd: mov rcx, rax
    rcx = v5794;

    // 0x18169e000: shr rcx, 0x3c
    rcx = t86;

    // 0x18169e004: mov r11, rax
    r11 = v5794;

    // 0x18169e007: shr r11, 0x20
    r11 = t87;

    // 0x18169e00b: shr r11, cl
    r11 = t88;

    // 0x18169e018: mov r9, qword ptr [rbp - 0x18]
    r9 = v4071;

    // 0x18169e022: xor r11, rax
    r11 = t89;

    // 0x18169e025: imul r11, r14
    r11 = t90;

    // 0x18169e029: xor r11, rsi
    r11 = t91;

    // 0x18169e033: sub r11, r12
    r11 = v5840;

    // 0x18169e036: sub r11, r15
    r11 = v5858;

    // 0x18169e039: sub r11, r8
    r11 = v5866;

    // 0x18169e03c: sub r11, rdx
    r11 = v5874;

    // 0x18169e049: add rcx, r11
    rcx = t92;

    // 0x18169e04c: add r10, qword ptr [rbp - 0x90]
    r10 = v2794;

    // 0x18169e053: add r10, rdx
    r10 = v5900;

    // 0x18169e06e: add rax, rcx
    rax = v5918;

    // 0x18169e071: mov r9, rax
    r9 = v5948;

    // 0x18169e085: add rcx, qword ptr [rbp - 0x28]
    rcx = t93;

    // 0x18169e093: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2807;

    // 0x18169e09b: add rcx, rax
    rcx = t94;

    // 0x18169e0c6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4931;

    // 0x18169e0ca: or rsi, r13
    rsi = v5926;

    // 0x18169e0cd: or r14, qword ptr [rbp - 0x88]
    r14 = v2944;

    // 0x18169e0d4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5186;

    // 0x18169e0d8: or r14, rdi
    r14 = v6040;

    // 0x18169e0db: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5752;

    // 0x18169e0df: or r14, rbx
    r14 = v6049;

    // 0x18169e0e2: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5395;

    // 0x18169e0e9: or r14, r10
    r14 = v6058;

    // 0x18169e0ec: or r14, rsi
    r14 = v6067;

    // 0x18169e0ef: imul rcx, r14
    rcx = v5987;

    // 0x18169e0f3: add rdx, rcx
    rdx = t95;

    // 0x18169e0f6: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2792;

    // 0x18169e106: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2995;

    // 0x18169e10a: mov rax, qword ptr [rbp - 0xd0]
    rax = v3103;

    // 0x18169e111: sub rcx, rax
    rcx = t96;

    // 0x18169e114: mov r9, rbx
    r9 = v6056;

    // 0x18169e117: or r9, rdi
    r9 = v6047;

    // 0x18169e11a: mov rdx, r9
    rdx = v6131;

    // 0x18169e11d: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4621;

    // 0x18169e124: or rdx, rbx
    rdx = v6140;

    // 0x18169e127: or rdx, r10
    rdx = v6065;

    // 0x18169e12a: or rdx, rsi
    rdx = v6033;

    // 0x18169e131: add rcx, rax
    rcx = v6119;

    // 0x18169e143: mov r15, qword ptr [rbp - 0x98]
    r15 = v5165;

    // 0x18169e14d: mov r8, qword ptr [rbp - 0x50]
    r8 = v3021;

    // 0x18169e151: sub r8, rdi
    r8 = t97;

    // 0x18169e15e: add rcx, r8
    rcx = t98;

    // 0x18169e161: mov r13, qword ptr [rbp - 0x68]
    r13 = v4508;

    // 0x18169e165: mov r8, r13
    r8 = v6217;

    // 0x18169e17e: sub r11, r8
    r11 = v6231;

    // 0x18169e18e: or r9, r10
    r9 = v6065;

    // 0x18169e191: mov r11, r10
    r11 = v6065;

    // 0x18169e194: or r9, rsi
    r9 = v6033;

    // 0x18169e197: sub rcx, r8
    rcx = v6209;

    // 0x18169e19a: add r8, rdi
    r8 = v6190;

    // 0x18169e1a1: mov r10, rbx
    r10 = v6140;

    // 0x18169e1a4: sub rcx, rax
    rcx = v6273;

    // 0x18169e1a7: add r8, rax
    r8 = v6281;

    // 0x18169e1bb: add rax, rcx
    rax = v6321;

    // 0x18169e1cd: mov rbx, r15
    rbx = v6188;

    // 0x18169e1d3: mov rax, qword ptr [rbp - 0x78]
    rax = v3034;

    // 0x18169e1d7: mov r15, qword ptr [rbp - 0x70]
    r15 = v2807;

    // 0x18169e1db: sub rax, r15
    rax = t99;

    // 0x18169e1de: sub rax, rdi
    rax = t100;

    // 0x18169e1eb: add rcx, rax
    rcx = t101;

    // 0x18169e208: xor rax, qword ptr [rbp - 0xe0]
    rax = t102;

    // 0x18169e20f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3062;

    // 0x18169e216: sub r8, rax
    r8 = t103;

    // 0x18169e21d: or rdx, r13
    rdx = v6217;

    // 0x18169e224: mov rsi, r15
    rsi = v6357;

    // 0x18169e237: add rcx, rdx
    rcx = v6448;

    // 0x18169e242: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2995;

    // 0x18169e246: sub rcx, rax
    rcx = t104;

    // 0x18169e24d: mov r15, r10
    r15 = v6293;

    // 0x18169e250: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3047;

    // 0x18169e257: sub rdx, rax
    rdx = t105;

    // 0x18169e25a: sub rdx, rcx
    rdx = v6493;

    // 0x18169e261: add rcx, rax
    rcx = v6404;

    // 0x18169e264: add rdx, rcx
    rdx = v6513;

    // 0x18169e2a5: imul rsi, r14
    rsi = v6554;

    // 0x18169e2b4: add r8, rax
    r8 = v6404;

    // 0x18169e2c1: mov rax, qword ptr [rbp - 0x110]
    rax = v3129;

    // 0x18169e2d0: mov r9, qword ptr [rbp - 0x118]
    r9 = v3116;

    // 0x18169e2da: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6011;

    // 0x18169e2ea: mov r10, rbx
    r10 = v6346;

    // 0x18169e2ed: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5447;

    // 0x18169e2f7: or rdx, rcx
    rdx = v6640;

    // 0x18169e2fa: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2869;

    // 0x18169e301: or rcx, rdx
    rcx = v6658;

    // 0x18169e304: mov dl, byte ptr [rbp - 3]
    rdx = t106;

    // 0x18169e307: and dl, byte ptr [rbp - 2]
    rdx = t107;

    // 0x18169e30a: and dl, byte ptr [rbp - 0x10]
    rdx = t108;

    // 0x18169e30d: movzx edx, dl
    rdx = t109;

    // 0x18169e313: or rdx, rcx
    rdx = v6674;

    // 0x18169e316: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5926;

    // 0x18169e31a: or rcx, r11
    rcx = v6264;

    // 0x18169e31d: or rcx, rdx
    rcx = v6708;

    // 0x18169e320: mul rcx
    rax = v6609;

    // 0x18169e32b: mov r8, r9
    r8 = v6621;

    // 0x18169e32e: imul r8, rcx
    r8 = v6747;

    // 0x18169e332: add r8, rdx
    r8 = v6749;

    // 0x18169e34b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3142;

    // 0x18169e34f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3914;

    // 0x18169e373: imul rax, r14
    rax = v6813;

    // 0x18169e382: mov eax, dword ptr [rbp - 0x50]
    rax = t110;

    // 0x18169e38f: imul rdx, rax
    rdx = t111;

    // 0x18169e39d: imul rsi, rax
    rsi = t112;

    // 0x18169e3a1: add rsi, qword ptr [rbp - 0x108]
    rsi = t113;

    // 0x18169e3a8: imul rsi, r14
    rsi = v6869;

    // 0x18169e3ac: add rsi, rdx
    rsi = t114;

    // 0x18169e3b9: mov rax, qword ptr [rbp - 0x120]
    rax = v3181;

    // 0x18169e3c8: mov r9, qword ptr [rbp - 0x128]
    r9 = v3168;

    // 0x18169e3da: mul rcx
    rax = v6895;

    // 0x18169e3dd: mov rsi, r9
    rsi = v6907;

    // 0x18169e3e0: imul rsi, rcx
    rsi = v6931;

    // 0x18169e3e4: add rsi, rdx
    rsi = v6933;

    // 0x18169e407: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4330;

    // 0x18169e411: mov rsi, r15
    rsi = v6489;

    // 0x18169e418: add rax, rcx
    rax = v6985;

    // 0x18169e428: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5186;

    // 0x18169e430: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5347;

    // 0x18169e43a: sub rcx, rdx
    rcx = v7027;

    // 0x18169e44e: mov r13, r11
    r13 = v6264;

    // 0x18169e451: or r13, rdi
    r13 = v7019;

    // 0x18169e46c: add rcx, r9
    rcx = v7072;

    // 0x18169e46f: mov r15, qword ptr [rbp - 0x90]
    r15 = v2794;

    // 0x18169e476: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3008;

    // 0x18169e47d: add r9, rdi
    r9 = v7086;

    // 0x18169e484: sub r9, rcx
    r9 = v7094;

    // 0x18169e494: add r9, qword ptr [rbp - 0xb8]
    r9 = t115;

    // 0x18169e49b: mov r11, qword ptr [rbp - 0x60]
    r11 = v5752;

    // 0x18169e4a3: sub r9, rdi
    r9 = v7124;

    // 0x18169e4b0: add r8, r9
    r8 = t116;

    // 0x18169e4b3: mov r14, qword ptr [rbp - 0x18]
    r14 = v5926;

    // 0x18169e4bb: or r14, r11
    r14 = v7132;

    // 0x18169e4e3: add r11, r10
    r11 = v7184;

    // 0x18169e4e6: add r9, r10
    r9 = v7171;

    // 0x18169e4ed: sub r9, r11
    r9 = v7194;

    // 0x18169e50b: add r11, r9
    r11 = v7226;

    // 0x18169e518: add r9, r11
    r9 = v7238;

    // 0x18169e51f: add r9, r10
    r9 = v7240;

    // 0x18169e538: add rcx, r9
    rcx = v7273;

    // 0x18169e53b: add rcx, rdi
    rcx = v7134;

    // 0x18169e548: add rdi, rcx
    rdi = v7293;

    // 0x18169e54b: add rdi, r8
    rdi = v7295;

    // 0x18169e56e: add rdi, rcx
    rdi = v7328;

    // 0x18169e57f: mov r10, rsi
    r10 = v6995;

    // 0x18169e58c: add r8, rcx
    r8 = v7346;

    // 0x18169e593: add r8, rdi
    r8 = v7348;

    // 0x18169e5a1: add rax, rdx
    rax = v7379;

    // 0x18169e5b1: add rcx, rbx
    rcx = v7397;

    // 0x18169e5bc: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4508;

    // 0x18169e5c0: or rsi, r10
    rsi = v7344;

    // 0x18169e5e9: add rcx, rsi
    rcx = v7445;

    // 0x18169e5f1: sub rsi, rcx
    rsi = v7441;

    // 0x18169e5fe: add rdx, rsi
    rdx = v7467;

    // 0x18169e605: sub rsi, rdx
    rsi = v7459;

    // 0x18169e608: mov rdi, rsi
    rdi = v7481;

    // 0x18169e615: add rsi, rdi
    rsi = v7491;

    // 0x18169e61c: add rax, qword ptr [rbp - 0x30]
    rax = v3008;

    // 0x18169e620: add rax, rcx
    rax = v7505;

    // 0x18169e623: add rax, rdx
    rax = v7513;

    // 0x18169e626: add rax, rsi
    rax = v7521;

    // 0x18169e644: pop rbp
    rbp = v2057;

    // 0x1803a88d3: mov rsp, r12
    rsp = v6093;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6085;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6167;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6325;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6456;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6521;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6595;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6835;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6881;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7587;

    // 0x180019c53: mov rbp, rdx
    rbp = v7597;

    // 0x180019c56: mov rsi, rcx
    rsi = v7595;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v3964;

    // 0x180019c6b: mov rdi, r9
    rdi = v7609;

    // 0x180019c6e: imul rdi, rdx
    rdi = t117;

    // 0x180019c72: mov r8, rdi
    r8 = v7775;

    // 0x180019c75: shr r8, 0x20
    r8 = t118;

    // 0x180019c79: mov rcx, rdi
    rcx = v7775;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t119;

    // 0x180019c80: shr r8, cl
    r8 = t120;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7814;

    // 0x180019c97: sub rcx, r12
    rcx = v7816;

    // 0x180019ca3: xor rdi, r8
    rdi = t121;

    // 0x180019ca6: imul rdi, rdx
    rdi = t122;

    // 0x180019caa: xor rdi, r9
    rdi = t123;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7812;

    // 0x180019cb8: sub rcx, r13
    rcx = v7866;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7769;

    // 0x180019cc4: sub rax, r13
    rax = v7814;

    // 0x180019cd1: imul rcx, rdi
    rcx = t124;

    // 0x180019cdf: xor r15, rcx
    r15 = t125;

    // 0x180019ce7: mov rbp, rax
    rbp = v7889;

    // 0x180019cea: mov ecx, r15d
    rcx = t126;

    // 0x180019cfa: imul rcx, rdi
    rcx = t127;

    // 0x180019d08: xor rdx, rcx
    rdx = t128;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7943;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7950;

    // 0x180019d11: add rbp, rax
    rbp = v7889;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7887;

    // 0x180019d23: cmova rbp, rdx
    rbp = t129;

    // 0x180019d31: imul rax, rdi
    rax = t130;

    // 0x180019d44: xor rcx, r9
    rcx = t131;

    // 0x180019d47: xor rcx, rax
    rcx = t132;

    // 0x180019d54: imul rax, rdi
    rax = t133;

    // 0x180019d5f: sub r8, rax
    r8 = t134;

    // 0x180019d62: mov rdx, rbp
    rdx = v7996;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t135;
    *(uint8_t*)0x7fff001fee4e = t136;
    *(uint8_t*)0x7fff001fee4d = t137;
    *(uint8_t*)0x7fff001fee4c = t138;
    *(uint8_t*)0x7fff001fee4b = t139;
    *(uint8_t*)0x7fff001fee4a = t140;
    *(uint8_t*)0x7fff001fee49 = t141;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t142;
    *(uint8_t*)0x7fff001fee7e = t143;
    *(uint8_t*)0x7fff001fee7d = t144;
    *(uint8_t*)0x7fff001fee7c = t145;
    *(uint8_t*)0x7fff001fee7b = t146;
    *(uint8_t*)0x7fff001fee7a = t147;
    *(uint8_t*)0x7fff001fee79 = t148;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t149;
    *(uint8_t*)0x7fff001fee26 = t150;
    *(uint8_t*)0x7fff001fee25 = t151;
    *(uint8_t*)0x7fff001fee24 = t152;
    *(uint8_t*)0x7fff001fee23 = t153;
    *(uint8_t*)0x7fff001fee22 = t154;
    *(uint8_t*)0x7fff001fee21 = t155;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t156;
    *(uint8_t*)0x7fff001feebe = t157;
    *(uint8_t*)0x7fff001feebd = t158;
    *(uint8_t*)0x7fff001feebc = t159;
    *(uint8_t*)0x7fff001feebb = t160;
    *(uint8_t*)0x7fff001feeba = t161;
    *(uint8_t*)0x7fff001feeb9 = t162;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t163;
    *(uint8_t*)0x7fff001feec6 = t164;
    *(uint8_t*)0x7fff001feec5 = t165;
    *(uint8_t*)0x7fff001feec4 = t166;
    *(uint8_t*)0x7fff001feec3 = t167;
    *(uint8_t*)0x7fff001feec2 = t168;
    *(uint8_t*)0x7fff001feec1 = t169;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t170;
    *(uint8_t*)0x7fff001feee6 = t171;
    *(uint8_t*)0x7fff001feee5 = t172;
    *(uint8_t*)0x7fff001feee4 = t173;
    *(uint8_t*)0x7fff001feee3 = t174;
    *(uint8_t*)0x7fff001feee2 = t175;
    *(uint8_t*)0x7fff001feee1 = t176;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t177;
    *(uint8_t*)0x7fff001feefe = t178;
    *(uint8_t*)0x7fff001feefd = t179;
    *(uint8_t*)0x7fff001feefc = t180;
    *(uint8_t*)0x7fff001feefb = t181;
    *(uint8_t*)0x7fff001feefa = t182;
    *(uint8_t*)0x7fff001feef9 = t183;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t184;
    *(uint8_t*)0x7fff001fef0e = t185;
    *(uint8_t*)0x7fff001fef0d = t186;
    *(uint8_t*)0x7fff001fef0c = t187;
    *(uint8_t*)0x7fff001fef0b = t188;
    *(uint8_t*)0x7fff001fef0a = t189;
    *(uint8_t*)0x7fff001fef09 = t190;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t191;
    *(uint8_t*)0x7fff001fef36 = t192;
    *(uint8_t*)0x7fff001fef35 = t193;
    *(uint8_t*)0x7fff001fef34 = t194;
    *(uint8_t*)0x7fff001fef33 = t195;
    *(uint8_t*)0x7fff001fef32 = t196;
    *(uint8_t*)0x7fff001fef31 = t197;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t198;
    *(uint8_t*)0x7fff001fef66 = t199;
    *(uint8_t*)0x7fff001fef65 = t200;
    *(uint8_t*)0x7fff001fef64 = t201;
    *(uint8_t*)0x7fff001fef63 = t202;
    *(uint8_t*)0x7fff001fef62 = t203;
    *(uint8_t*)0x7fff001fef61 = t204;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t205;
    *(uint8_t*)0x7fff001fef7e = t206;
    *(uint8_t*)0x7fff001fef7d = t207;
    *(uint8_t*)0x7fff001fef7c = t208;
    *(uint8_t*)0x7fff001fef7b = t209;
    *(uint8_t*)0x7fff001fef7a = t210;
    *(uint8_t*)0x7fff001fef79 = t211;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t212;
    *(uint8_t*)0x7fff001fefbe = t213;
    *(uint8_t*)0x7fff001fefbd = t214;
    *(uint8_t*)0x7fff001fefbc = t215;
    *(uint8_t*)0x7fff001fefbb = t216;
    *(uint8_t*)0x7fff001fefba = t217;
    *(uint8_t*)0x7fff001fefb9 = t218;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ca41c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f973c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f973d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18169d596: push rbp
    *(uint8_t*)0x7fff001fee37 = t212;
    *(uint8_t*)0x7fff001fee36 = t213;
    *(uint8_t*)0x7fff001fee35 = t214;
    *(uint8_t*)0x7fff001fee34 = t215;
    *(uint8_t*)0x7fff001fee33 = t216;
    *(uint8_t*)0x7fff001fee32 = t217;
    *(uint8_t*)0x7fff001fee31 = t218;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18169d5a8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x28;
    *(uint8_t*)0x7fff001feda6 = 0x55;
    *(uint8_t*)0x7fff001feda5 = 0x9d;
    *(uint8_t*)0x7fff001feda4 = 0xb2;
    *(uint8_t*)0x7fff001feda3 = 0xff;
    *(uint8_t*)0x7fff001feda2 = 0xd3;
    *(uint8_t*)0x7fff001feda1 = 0x16;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x18169d5f9: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x51b7bba2da07e094;

    // 0x18169d603: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2869;

    // 0x18169d614: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xed0767b624dd188e;

    // 0x18169d61b: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2901;

    // 0x18169d623: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t219;
    *(uint8_t*)0x7fff001fee0e = t220;
    *(uint8_t*)0x7fff001fee0d = t221;
    *(uint8_t*)0x7fff001fee0c = t222;
    *(uint8_t*)0x7fff001fee0b = t223;
    *(uint8_t*)0x7fff001fee0a = t224;
    *(uint8_t*)0x7fff001fee09 = t225;
    *(uint64_t*)0x7fff001fee08 = v2914;

    // 0x18169d634: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xed0767b624dd188d;

    // 0x18169d63b: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2944;

    // 0x18169d64f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x18169d65a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t226;
    *(uint8_t*)0x7fff001fedb6 = t227;
    *(uint8_t*)0x7fff001fedb5 = t228;
    *(uint8_t*)0x7fff001fedb4 = t229;
    *(uint8_t*)0x7fff001fedb3 = t230;
    *(uint8_t*)0x7fff001fedb2 = t231;
    *(uint8_t*)0x7fff001fedb1 = t232;
    *(uint64_t*)0x7fff001fedb0 = v2995;

    // 0x18169d662: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x7f;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xb6;
    *(uint64_t*)0x7fff001fee00 = v3008;

    // 0x18169d66a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t233;
    *(uint8_t*)0x7fff001fede6 = t234;
    *(uint8_t*)0x7fff001fede5 = t235;
    *(uint8_t*)0x7fff001fede4 = t236;
    *(uint8_t*)0x7fff001fede3 = t237;
    *(uint8_t*)0x7fff001fede2 = t238;
    *(uint8_t*)0x7fff001fede1 = t239;
    *(uint64_t*)0x7fff001fede0 = v3021;

    // 0x18169d675: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t240;
    *(uint8_t*)0x7fff001fedbe = t241;
    *(uint8_t*)0x7fff001fedbd = t242;
    *(uint8_t*)0x7fff001fedbc = t243;
    *(uint8_t*)0x7fff001fedbb = t244;
    *(uint8_t*)0x7fff001fedba = t245;
    *(uint8_t*)0x7fff001fedb9 = t246;
    *(uint64_t*)0x7fff001fedb8 = v3034;

    // 0x18169d680: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t247;
    *(uint8_t*)0x7fff001fed36 = t248;
    *(uint8_t*)0x7fff001fed35 = t249;
    *(uint8_t*)0x7fff001fed34 = t250;
    *(uint8_t*)0x7fff001fed33 = t251;
    *(uint8_t*)0x7fff001fed32 = t252;
    *(uint8_t*)0x7fff001fed31 = t253;
    *(uint64_t*)0x7fff001fed30 = v3047;

    // 0x18169d695: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t254;
    *(uint8_t*)0x7fff001fed3e = t255;
    *(uint8_t*)0x7fff001fed3d = t256;
    *(uint8_t*)0x7fff001fed3c = t257;
    *(uint8_t*)0x7fff001fed3b = t258;
    *(uint8_t*)0x7fff001fed3a = t259;
    *(uint8_t*)0x7fff001fed39 = t260;
    *(uint64_t*)0x7fff001fed38 = v3062;

    // 0x18169d6a3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
    *(uint64_t*)0x7fff001fee20 = v3075;

    // 0x18169d6b5: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t268;
    *(uint8_t*)0x7fff001fed56 = t269;
    *(uint8_t*)0x7fff001fed55 = t270;
    *(uint8_t*)0x7fff001fed54 = t271;
    *(uint8_t*)0x7fff001fed53 = t272;
    *(uint8_t*)0x7fff001fed52 = t273;
    *(uint8_t*)0x7fff001fed51 = t274;
    *(uint64_t*)0x7fff001fed50 = v3090;

    // 0x18169d6c3: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t275;
    *(uint8_t*)0x7fff001fed66 = t276;
    *(uint8_t*)0x7fff001fed65 = t277;
    *(uint8_t*)0x7fff001fed64 = t278;
    *(uint8_t*)0x7fff001fed63 = t279;
    *(uint8_t*)0x7fff001fed62 = t280;
    *(uint8_t*)0x7fff001fed61 = t281;
    *(uint64_t*)0x7fff001fed60 = v3103;

    // 0x18169d6d1: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3116;

    // 0x18169d6df: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3129;

    // 0x18169d6ed: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3142;

    // 0x18169d6f8: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t282;
    *(uint8_t*)0x7fff001fed2e = t283;
    *(uint8_t*)0x7fff001fed2d = t284;
    *(uint8_t*)0x7fff001fed2c = t285;
    *(uint8_t*)0x7fff001fed2b = t286;
    *(uint8_t*)0x7fff001fed2a = t287;
    *(uint8_t*)0x7fff001fed29 = t288;
    *(uint64_t*)0x7fff001fed28 = v3155;

    // 0x18169d706: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3168;

    // 0x18169d714: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3181;

    // 0x18169d725: mov qword ptr [r10 + rdi], r11
    *(uint8_t*)0x7fff001fecf7 = t247;
    *(uint8_t*)0x7fff001fecf6 = t248;
    *(uint8_t*)0x7fff001fecf5 = t249;
    *(uint8_t*)0x7fff001fecf4 = t250;
    *(uint8_t*)0x7fff001fecf3 = t251;
    *(uint8_t*)0x7fff001fecf2 = t252;
    *(uint8_t*)0x7fff001fecf1 = t253;
    *(uint64_t*)0x7fff001fecf0 = v3047;

    // 0x18169d75d: mov qword ptr [r10 + rdi], rdx
    *(uint8_t*)0x7fff001fecf7 = t289;
    *(uint8_t*)0x7fff001fecf6 = t290;
    *(uint8_t*)0x7fff001fecf5 = t291;
    *(uint8_t*)0x7fff001fecf4 = t292;
    *(uint8_t*)0x7fff001fecf3 = t293;
    *(uint8_t*)0x7fff001fecf2 = t294;
    *(uint8_t*)0x7fff001fecf1 = t295;
    *(uint64_t*)0x7fff001fecf0 = v3060;

    // 0x18169d795: mov qword ptr [r9 + rdi], rax
    *(uint8_t*)0x7fff001fecf7 = t275;
    *(uint8_t*)0x7fff001fecf6 = t276;
    *(uint8_t*)0x7fff001fecf5 = t277;
    *(uint8_t*)0x7fff001fecf4 = t278;
    *(uint8_t*)0x7fff001fecf3 = t279;
    *(uint8_t*)0x7fff001fecf2 = t280;
    *(uint8_t*)0x7fff001fecf1 = t281;
    *(uint64_t*)0x7fff001fecf0 = v3103;

    // 0x18169d7cd: mov qword ptr [r9 + rdi], r13
    *(uint64_t*)0x7fff001fecf0 = v3088;

    // 0x18169d805: mov qword ptr [rdi + rdx], rbx
    *(uint8_t*)0x7fff001fecf7 = t268;
    *(uint8_t*)0x7fff001fecf6 = t269;
    *(uint8_t*)0x7fff001fecf5 = t270;
    *(uint8_t*)0x7fff001fecf4 = t271;
    *(uint8_t*)0x7fff001fecf3 = t272;
    *(uint8_t*)0x7fff001fecf2 = t273;
    *(uint8_t*)0x7fff001fecf1 = t274;
    *(uint64_t*)0x7fff001fecf0 = v3090;

    // 0x18169d841: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fecf7 = t296;
    *(uint8_t*)0x7fff001fecf6 = t297;
    *(uint8_t*)0x7fff001fecf5 = t298;
    *(uint8_t*)0x7fff001fecf4 = t299;
    *(uint8_t*)0x7fff001fecf3 = t300;
    *(uint8_t*)0x7fff001fecf2 = t301;
    *(uint8_t*)0x7fff001fecf1 = t302;
    *(uint64_t*)0x7fff001fecf0 = v3506;

    // 0x18169d879: mov qword ptr [rdi + rdx], r14
    *(uint8_t*)0x7fff001fecf7 = t282;
    *(uint8_t*)0x7fff001fecf6 = t283;
    *(uint8_t*)0x7fff001fecf5 = t284;
    *(uint8_t*)0x7fff001fecf4 = t285;
    *(uint8_t*)0x7fff001fecf3 = t286;
    *(uint8_t*)0x7fff001fecf2 = t287;
    *(uint8_t*)0x7fff001fecf1 = t288;
    *(uint64_t*)0x7fff001fecf0 = v3155;

    // 0x18169d8b5: mov qword ptr [rdi + rdx], rax
    *(uint8_t*)0x7fff001fecf7 = t303;
    *(uint8_t*)0x7fff001fecf6 = t304;
    *(uint8_t*)0x7fff001fecf5 = t305;
    *(uint8_t*)0x7fff001fecf4 = t306;
    *(uint8_t*)0x7fff001fecf3 = t307;
    *(uint8_t*)0x7fff001fecf2 = t308;
    *(uint8_t*)0x7fff001fecf1 = t309;
    *(uint64_t*)0x7fff001fecf0 = v3632;

    // 0x18169d8e6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x18169d8ed: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xa8;
    *(uint8_t*)0x7fff001fee26 = 0x17;
    *(uint8_t*)0x7fff001fee25 = 0x5e;
    *(uint8_t*)0x7fff001fee24 = 0x92;
    *(uint8_t*)0x7fff001fee23 = 0x11;
    *(uint8_t*)0x7fff001fee22 = 0x78;
    *(uint8_t*)0x7fff001fee21 = 0x31;
    *(uint64_t*)0x7fff001fee20 = v3695;

    // 0x18169d90f: mov qword ptr [rdi + rdx], r9
    *(uint64_t*)0x7fff001fecf0 = v3725;

    // 0x18169d9b1: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xaf;
    *(uint8_t*)0x7fff001fed4e = 0x20;
    *(uint8_t*)0x7fff001fed4d = 0xdb;
    *(uint8_t*)0x7fff001fed4c = 0xc6;
    *(uint8_t*)0x7fff001fed4b = 0x5d;
    *(uint8_t*)0x7fff001fed4a = 0x30;
    *(uint8_t*)0x7fff001fed49 = 0xb4;
    *(uint64_t*)0x7fff001fed48 = v3914;

    // 0x18169da06: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4013;

    // 0x18169da31: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4071;

    // 0x18169db0f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x79;
    *(uint8_t*)0x7fff001fed46 = 0x18;
    *(uint8_t*)0x7fff001fed45 = 0x6c;
    *(uint8_t*)0x7fff001fed44 = 0x8c;
    *(uint8_t*)0x7fff001fed43 = 0xdf;
    *(uint8_t*)0x7fff001fed42 = 0xdf;
    *(uint8_t*)0x7fff001fed41 = 0x8e;
    *(uint64_t*)0x7fff001fed40 = v4330;

    // 0x18169db68: cmp r13, rax
    *(bytes<0>*)<sym> = 0x19f0233e932654a4;

    // 0x18169dba6: mov qword ptr [rcx + rdi], r12
    *(uint8_t*)0x7fff001fecf7 = 0xa8;
    *(uint8_t*)0x7fff001fecf6 = 0x17;
    *(uint8_t*)0x7fff001fecf5 = 0x5e;
    *(uint8_t*)0x7fff001fecf4 = 0x92;
    *(uint8_t*)0x7fff001fecf3 = 0x11;
    *(uint8_t*)0x7fff001fecf2 = 0x78;
    *(uint8_t*)0x7fff001fecf1 = 0x31;
    *(uint64_t*)0x7fff001fecf0 = v4495;

    // 0x18169dbad: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4508;

    // 0x18169dc09: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4621;

    // 0x18169dc21: cmp r10, rax
    *(bytes<0>*)<sym> = t310;

    // 0x18169dc57: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3964;

    // 0x18169dc6f: cmp r11, rax
    *(bytes<0>*)<sym> = t311;

    // 0x18169dc76: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t312;
    *(uint8_t*)0x7fff001fee2d = t312;

    // 0x18169dcc6: cmp r9, rax
    *(bytes<0>*)<sym> = t313;

    // 0x18169dccd: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t314;
    *(uint8_t*)0x7fff001fee2e = t314;

    // 0x18169dd13: mov eax, r10d
    *(bytes<0>*)<sym> = t315;

    // 0x18169dd1c: movzx eax, al
    *(bytes<0>*)<sym> = t316;
    *(bytes<0>*)<sym> = t317;

    // 0x18169dd22: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4931;

    // 0x18169ddde: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xd8;

    // 0x18169ddfe: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5186;

    // 0x18169de4b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3d36e6e0ca824c60;

    // 0x18169de81: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xb6;
    *(uint8_t*)0x7fff001fed76 = 0x46;
    *(uint8_t*)0x7fff001fed75 = 0xc6;
    *(uint8_t*)0x7fff001fed74 = 0x21;
    *(uint8_t*)0x7fff001fed73 = 0xb7;
    *(uint8_t*)0x7fff001fed72 = 0x44;
    *(uint8_t*)0x7fff001fed71 = 0x1f;
    *(uint64_t*)0x7fff001fed70 = v5347;

    // 0x18169dea4: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5395;

    // 0x18169debb: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2c908443a65b128a;

    // 0x18169dec1: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x1a;
    *(uint8_t*)0x7fff001fed9e = 0x9f;
    *(uint8_t*)0x7fff001fed9d = 0x93;
    *(uint8_t*)0x7fff001fed9c = 0x5f;
    *(uint8_t*)0x7fff001fed9b = 0x2c;
    *(uint8_t*)0x7fff001fed9a = 0x86;
    *(uint8_t*)0x7fff001fed99 = 0x26;
    *(uint64_t*)0x7fff001fed98 = v5165;

    // 0x18169dfbb: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5447;

    // 0x18169dfda: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5752;

    // 0x18169e02c: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t318;
    *(uint8_t*)0x7fff001fed7e = t319;
    *(uint8_t*)0x7fff001fed7d = t320;
    *(uint8_t*)0x7fff001fed7c = t321;
    *(uint8_t*)0x7fff001fed7b = t322;
    *(uint8_t*)0x7fff001fed7a = t323;
    *(uint8_t*)0x7fff001fed79 = t324;
    *(uint64_t*)0x7fff001fed78 = v5840;

    // 0x18169e06a: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5926;

    // 0x18169e074: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xb6;
    *(uint8_t*)0x7fff001fed6e = 0xf3;
    *(uint8_t*)0x7fff001fed6d = 0xb3;
    *(uint8_t*)0x7fff001fed6c = 0xdc;
    *(uint8_t*)0x7fff001fed6b = 0x49;
    *(uint8_t*)0x7fff001fed6a = 0xc6;
    *(uint8_t*)0x7fff001fed69 = 0x2c;
    *(uint64_t*)0x7fff001fed68 = v5948;

    // 0x18169e0be: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6011;

    // 0x18169e0fd: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0xb6;
    *(uint8_t*)0x7fff001fee46 = 0xf3;
    *(uint8_t*)0x7fff001fee45 = 0xb3;
    *(uint8_t*)0x7fff001fee44 = 0xdc;
    *(uint8_t*)0x7fff001fee43 = 0x49;
    *(uint8_t*)0x7fff001fee42 = 0xc6;
    *(uint8_t*)0x7fff001fee41 = 0x2c;
    *(uint64_t*)0x7fff001fee40 = v5956;

    // 0x18169e101: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t325;
    *(uint8_t*)0x7fff001fee4e = t326;
    *(uint8_t*)0x7fff001fee4d = t327;
    *(uint8_t*)0x7fff001fee4c = t328;
    *(uint8_t*)0x7fff001fee4b = t329;
    *(uint8_t*)0x7fff001fee4a = t330;
    *(uint8_t*)0x7fff001fee49 = t331;
    *(uint64_t*)0x7fff001fee48 = v6085;

    // 0x18169e134: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t332;
    *(uint8_t*)0x7fff001fee7e = t333;
    *(uint8_t*)0x7fff001fee7d = t334;
    *(uint8_t*)0x7fff001fee7c = t335;
    *(uint8_t*)0x7fff001fee7b = t336;
    *(uint8_t*)0x7fff001fee7a = t337;
    *(uint8_t*)0x7fff001fee79 = t338;
    *(uint64_t*)0x7fff001fee78 = v6167;

    // 0x18169e1be: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6325;

    // 0x18169e23a: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v6456;

    // 0x18169e267: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t339;
    *(uint8_t*)0x7fff001feee6 = t340;
    *(uint8_t*)0x7fff001feee5 = t341;
    *(uint8_t*)0x7fff001feee4 = t342;
    *(uint8_t*)0x7fff001feee3 = t343;
    *(uint8_t*)0x7fff001feee2 = t344;
    *(uint8_t*)0x7fff001feee1 = t345;
    *(uint64_t*)0x7fff001feee0 = v6521;

    // 0x18169e2ac: mov qword ptr [r12 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6576;

    // 0x18169e30d: movzx edx, dl
    *(bytes<0>*)<sym> = t346;
    *(bytes<0>*)<sym> = t347;

    // 0x18169e323: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t348;
    *(uint8_t*)0x7fff001fef0e = t349;
    *(uint8_t*)0x7fff001fef0d = t350;
    *(uint8_t*)0x7fff001fef0c = t351;
    *(uint8_t*)0x7fff001fef0b = t352;
    *(uint8_t*)0x7fff001fef0a = t353;
    *(uint8_t*)0x7fff001fef09 = t354;
    *(uint64_t*)0x7fff001fef08 = v6595;

    // 0x18169e33b: mov qword ptr [r12 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v6761;

    // 0x18169e343: mov qword ptr [r12 + 0x148], r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v6769;

    // 0x18169e37a: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v6835;

    // 0x18169e382: mov eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t355;

    // 0x18169e3d2: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t356;
    *(uint8_t*)0x7fff001fefbe = t357;
    *(uint8_t*)0x7fff001fefbd = t358;
    *(uint8_t*)0x7fff001fefbc = t359;
    *(uint8_t*)0x7fff001fefbb = t360;
    *(uint8_t*)0x7fff001fefba = t361;
    *(uint8_t*)0x7fff001fefb9 = t362;
    *(uint64_t*)0x7fff001fefb8 = v6881;

    // 0x18169e3ed: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v6945;

    // 0x18169e3f5: mov qword ptr [r12 + 0x188], rsi
    *(uint64_t*)0x7fff001fefc8 = v6953;

    // 0x18169e522: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v7252;

    // 0x18169e54e: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v7303;

    // 0x18169e596: mov qword ptr [r12 + 0x1a8], r8
    *(uint64_t*)0x7fff001fefe8 = v7360;

    // 0x18169e5b4: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v7405;

    // 0x1803a88d6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x88;
    *(uint64_t*)0x7fff001fee38 = 0x1803a88db;

    // 0x1803a88e3: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x88;
    *(uint64_t*)0x7fff001feff8 = 0x1803a88e8;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t363;
    *(uint8_t*)0x7fff001feff6 = t364;
    *(uint8_t*)0x7fff001feff5 = t365;
    *(uint8_t*)0x7fff001feff4 = t366;
    *(uint8_t*)0x7fff001feff3 = t367;
    *(uint8_t*)0x7fff001feff2 = t368;
    *(uint8_t*)0x7fff001feff1 = t369;
    *(uint64_t*)0x7fff001feff0 = v7603;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t370;
    *(uint8_t*)0x7fff001fefee = t371;
    *(uint8_t*)0x7fff001fefed = t372;
    *(uint8_t*)0x7fff001fefec = t373;
    *(uint8_t*)0x7fff001fefeb = t374;
    *(uint8_t*)0x7fff001fefea = t375;
    *(uint8_t*)0x7fff001fefe9 = t376;
    *(uint64_t*)0x7fff001fefe8 = v7607;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t377;
    *(uint8_t*)0x7fff001fefe6 = t378;
    *(uint8_t*)0x7fff001fefe5 = t379;
    *(uint8_t*)0x7fff001fefe4 = t380;
    *(uint8_t*)0x7fff001fefe3 = t381;
    *(uint8_t*)0x7fff001fefe2 = t382;
    *(uint8_t*)0x7fff001fefe1 = t383;
    *(uint64_t*)0x7fff001fefe0 = v7627;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7617;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t384;
    *(uint8_t*)0x7fff001fefd6 = t385;
    *(uint8_t*)0x7fff001fefd5 = t386;
    *(uint8_t*)0x7fff001fefd4 = t387;
    *(uint8_t*)0x7fff001fefd3 = t388;
    *(uint8_t*)0x7fff001fefd2 = t389;
    *(uint8_t*)0x7fff001fefd1 = t390;
    *(uint64_t*)0x7fff001fefd0 = v7623;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t391;
    *(uint8_t*)0x7fff001fefce = t392;
    *(uint8_t*)0x7fff001fefcd = t393;
    *(uint8_t*)0x7fff001fefcc = t394;
    *(uint8_t*)0x7fff001fefcb = t395;
    *(uint8_t*)0x7fff001fefca = t396;
    *(uint8_t*)0x7fff001fefc9 = t397;
    *(uint64_t*)0x7fff001fefc8 = v7581;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t398;
    *(uint8_t*)0x7fff001fefc6 = t399;
    *(uint8_t*)0x7fff001fefc5 = t400;
    *(uint8_t*)0x7fff001fefc4 = t401;
    *(uint8_t*)0x7fff001fefc3 = t402;
    *(uint8_t*)0x7fff001fefc2 = t403;
    *(uint8_t*)0x7fff001fefc1 = t404;
    *(uint64_t*)0x7fff001fefc0 = v7637;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t405;
    *(uint8_t*)0x7fff001fefbe = t406;
    *(uint8_t*)0x7fff001fefbd = t407;
    *(uint8_t*)0x7fff001fefbc = t408;
    *(uint8_t*)0x7fff001fefbb = t409;
    *(uint8_t*)0x7fff001fefba = t410;
    *(uint8_t*)0x7fff001fefb9 = t411;
    *(uint64_t*)0x7fff001fefb8 = v7615;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7769;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7769;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t412;
    *(uint8_t*)0x7fff001fefb6 = t413;
    *(uint8_t*)0x7fff001fefb5 = t414;
    *(uint8_t*)0x7fff001fefb4 = t415;
    *(uint8_t*)0x7fff001fefb3 = t416;
    *(uint8_t*)0x7fff001fefb2 = t417;
    *(uint8_t*)0x7fff001fefb1 = t418;
    *(uint64_t*)0x7fff001fefb0 = v7763;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7868;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v7765;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t419;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffff7e;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7887;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t420;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t421;
    *(uint8_t*)0x7fff001fefa6 = t422;
    *(uint8_t*)0x7fff001fefa5 = t423;
    *(uint8_t*)0x7fff001fefa4 = t424;
    *(uint8_t*)0x7fff001fefa3 = t425;
    *(uint8_t*)0x7fff001fefa2 = t426;
    *(uint8_t*)0x7fff001fefa1 = t427;
    *(uint64_t*)0x7fff001fefa0 = v7609;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0x1ddfb82cc177ecfb: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t428;
    *(uint8_t*)0x9249d62819f019e0 = t428;

    // 0x1ddfb82cc177ecfd: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t429;
    *(uint8_t*)0x9249d62819f019e0 = t429;

    // 0x1ddfb82cc177ecff: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t430;
    *(uint8_t*)0x9249d62819f019e0 = t430;

    // 0x1ddfb82cc177ed01: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t431;
    *(uint8_t*)0x9249d62819f019e0 = t431;

    // 0x1ddfb82cc177ed03: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t432;
    *(uint8_t*)0x9249d62819f019e0 = t432;

    // 0x1ddfb82cc177ed05: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t433;
    *(uint8_t*)0x9249d62819f019e0 = t433;

    // 0x1ddfb82cc177ed07: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t434;
    *(uint8_t*)0x9249d62819f019e0 = t434;

    // 0x1ddfb82cc177ed09: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t435;
    *(uint8_t*)0x9249d62819f019e0 = t435;

    // 0x1ddfb82cc177ed0b: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t436;
    *(uint8_t*)0x9249d62819f019e0 = t436;

    // 0x1ddfb82cc177ed0d: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t437;
    *(uint8_t*)0x9249d62819f019e0 = t437;

    // 0x1ddfb82cc177ed0f: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t438;
    *(uint8_t*)0x9249d62819f019e0 = t438;

    // 0x1ddfb82cc177ed11: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t439;
    *(uint8_t*)0x9249d62819f019e0 = t439;

    // 0x1ddfb82cc177ed13: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t440;
    *(uint8_t*)0x9249d62819f019e0 = t440;

    // 0x1ddfb82cc177ed15: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t441;
    *(uint8_t*)0x9249d62819f019e0 = t441;

    // 0x1ddfb82cc177ed17: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t442;
    *(uint8_t*)0x9249d62819f019e0 = t442;

    // 0x1ddfb82cc177ed19: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t443;
    *(uint8_t*)0x9249d62819f019e0 = t443;

    // 0x1ddfb82cc177ed1b: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t444;
    *(uint8_t*)0x9249d62819f019e0 = t444;

    // 0x1ddfb82cc177ed1d: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t445;
    *(uint8_t*)0x9249d62819f019e0 = t445;

    // 0x1ddfb82cc177ed1f: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t446;
    *(uint8_t*)0x9249d62819f019e0 = t446;

    // 0x1ddfb82cc177ed21: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t447;
    *(uint8_t*)0x9249d62819f019e0 = t447;

    // 0x1ddfb82cc177ed23: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t448;
    *(uint8_t*)0x9249d62819f019e0 = t448;

    // 0x1ddfb82cc177ed25: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t449;
    *(uint8_t*)0x9249d62819f019e0 = t449;

    // 0x1ddfb82cc177ed27: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t450;
    *(uint8_t*)0x9249d62819f019e0 = t450;

    // 0x1ddfb82cc177ed29: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t451;
    *(uint8_t*)0x9249d62819f019e0 = t451;

    // 0x1ddfb82cc177ed2b: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t452;
    *(uint8_t*)0x9249d62819f019e0 = t452;

    // 0x1ddfb82cc177ed2d: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t453;
    *(uint8_t*)0x9249d62819f019e0 = t453;

    // 0x1ddfb82cc177ed2f: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t454;
    *(uint8_t*)0x9249d62819f019e0 = t454;

    // 0x1ddfb82cc177ed31: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t455;
    *(uint8_t*)0x9249d62819f019e0 = t455;

    // 0x1ddfb82cc177ed33: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t456;
    *(uint8_t*)0x9249d62819f019e0 = t456;

    // 0x1ddfb82cc177ed35: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t457;
    *(uint8_t*)0x9249d62819f019e0 = t457;

    // 0x1ddfb82cc177ed37: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t458;
    *(uint8_t*)0x9249d62819f019e0 = t458;

    // 0x1ddfb82cc177ed39: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t459;
    *(uint8_t*)0x9249d62819f019e0 = t459;

    // 0x1ddfb82cc177ed3b: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t460;
    *(uint8_t*)0x9249d62819f019e0 = t460;

    // 0x1ddfb82cc177ed3d: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t461;
    *(uint8_t*)0x9249d62819f019e0 = t461;

    // 0x1ddfb82cc177ed3f: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t462;
    *(uint8_t*)0x9249d62819f019e0 = t462;

    // 0x1ddfb82cc177ed41: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t463;
    *(uint8_t*)0x9249d62819f019e0 = t463;

    // 0x1ddfb82cc177ed43: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t464;
    *(uint8_t*)0x9249d62819f019e0 = t464;

    // 0x1ddfb82cc177ed45: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t465;
    *(uint8_t*)0x9249d62819f019e0 = t465;

    // 0x1ddfb82cc177ed47: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t466;
    *(uint8_t*)0x9249d62819f019e0 = t466;

    // 0x1ddfb82cc177ed49: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t467;
    *(uint8_t*)0x9249d62819f019e0 = t467;

    // 0x1ddfb82cc177ed4b: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t468;
    *(uint8_t*)0x9249d62819f019e0 = t468;

    // 0x1ddfb82cc177ed4d: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t469;
    *(uint8_t*)0x9249d62819f019e0 = t469;

    // 0x1ddfb82cc177ed4f: add byte ptr [rax], al
    *(uint8_t*)0x9249d62819f019e0 = t470;
    *(uint8_t*)0x9249d62819f019e0 = t470;
```

# Devirtualized pseudocode — chain bdll_18039bc12

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039bc12` |
| seed | `0x790508e736ecffdc` |
| insns_emulated | `2603` |
| expected_insns | `2394` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2356 |
| raw mem_writes | 2173 |
| stmts after lifting | 4529 |
| constant-only writes before fold | 2775 |
| constant-only writes after fold  | 2775 |
| byte-stores coalesced | 223 |
| stmts killed by DCE | 2002 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.23 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xfcf5b5687199eb9c
   r13 = 0x18f2e14
   rsp = 0x7fff001fef80
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2843 * v2826)
    t2 = (v2845 - v2860)
    t3 = (v2813 - v2860)
    t4 = (v3268 * v3281)
    t5 = (v3298 * v3311)
    t6 = (v3313 + v2048)
    t7 = (v3336 + v3283)
    t8 = (v4842 ^ v4838)
    t9 = (v4844 * v4838)
   t10 = (v4855 >> 0x3c)
   t11 = (v4864 >> 0x20)
   t12 = (v4866 >> (zext<64>(extract<7:0>(v4857)) & 0x3f))
   t13 = (v4873 ^ v4851)
   t14 = (v4889 ^ v4887)
   t15 = (v4891 * v4887)
   t16 = (v4902 >> 0x3c)
   t17 = (v4911 >> 0x20)
   t18 = (v4913 >> (zext<64>(extract<7:0>(v4904)) & 0x3f))
   t19 = (v4880 * v4838)
   t20 = (v4920 ^ v4898)
   t21 = (v4931 * v4887)
   t22 = (v4938 ^ v4927)
   t23 = (v4951 ^ v4949)
   t24 = (v4953 * v4949)
   t25 = (v4964 >> 0x3c)
   t26 = (v4973 >> 0x20)
   t27 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
   t28 = (v4989 ^ v4942)
   t29 = (v4982 ^ v4960)
   t30 = (v4998 * v4949)
   t31 = (v5005 ^ v4927)
   t32 = (v5016 ^ v5009)
   t33 = (v5018 | v4991)
   t34 = concat(0xac17cc, ((v5093 == 1) ? 0x1 : 0x0))
   t35 = (v5099 ^ v5097)
   t36 = (v5101 * v5097)
   t37 = (v5112 >> 0x3c)
   t38 = (v5121 >> 0x20)
   t39 = (v5123 >> (zext<64>(extract<7:0>(v5114)) & 0x3f))
   t40 = (v5130 ^ v5108)
   t41 = (v5144 * v5097)
   t42 = (v5151 ^ v4927)
   t43 = concat(0x0, ((v5177 == 1) ? 0x1 : 0x0))
   t44 = (v4840 ^ v5183)
   t45 = (v5185 * v5183)
   t46 = (v5196 >> 0x3c)
   t47 = (v5205 >> 0x20)
   t48 = (v5207 >> (zext<64>(extract<7:0>(v5198)) & 0x3f))
   t49 = (v5214 ^ v5192)
   t50 = (v5230 * v5183)
   t51 = (v5237 ^ v4927)
   t52 = (v5293 + v5285)
   t53 = (v5365 * v3268)
   t54 = (v5410 + v5408)
   t55 = (v5412 - v5404)
   t56 = (v5402 - v5404)
   t57 = (v5404 + v5367)
   t58 = (v5560 * v5556)
   t59 = (v5408 + v5562)
   t60 = (v5574 - v5584)
   t61 = (v5566 - v5584)
   t62 = (v5584 + v5604)
   t63 = (v5659 * v5661)
   t64 = (v5552 + v5663)
   t65 = concat(extract<63:8>(v5648), 0x0)
   t66 = concat(extract<63:8>(v5648), 0x1)
   t67 = (v5764 * v3268)
   t68 = (v5775 + v5367)
   t69 = (v5798 * v5558)
   t70 = (v5809 + v5604)
   t71 = (v5843 - v5836)
   t72 = (v5853 + v5845)
   t73 = (v5836 + v5863)
   t74 = (v5875 - v5867)
   t75 = (v5891 - v5867)
   t76 = (v5914 + v5906)
   t77 = (v5855 - v5863)
   t78 = (v5968 + v5960)
   t79 = (v6007 * v5661)
   t80 = (v6018 + v5663)
   t81 = (v6776 - v6756)
   t82 = (v6800 + v6798)
   t83 = (v7168 & v7166)
   t84 = (0x28 + v7164)
   t85 = (v7188 & v7166)
   t86 = (v7197 >> 0x29)
   t87 = zext<?>(v7216)
   t88 = zext<?>(v7221)
   t89 = (v7222 << 0x29)
   t90 = (v7190 - v7237)
   t91 = (v7239 + v7230)
   t92 = -(v7264)
   t93 = (v7274 - v7257)
   t94 = (v7284 + v7276)
   t95 = (v7309 + v7286)
   t96 = (v7608 + v7199)
   t97 = (v7610 & v7166)
   t98 = zext<?>(v7629)
   t99 = zext<?>(v7632)
  t100 = (v7633 << 0x29)
  t101 = (v7612 - v7237)
  t102 = (v7648 + v7641)
  t103 = (0x58 + v7199)
  t104 = (v7668 & v7619)
  t105 = zext<?>(v7687)
  t106 = zext<?>(v7692)
  t107 = (v7693 << 0x29)
  t108 = (v7672 - v7237)
  t109 = (v7708 + v7701)
  t110 = (v7670 + v7728)
  t111 = (v7730 & v7619)
  t112 = zext<?>(v7749)
  t113 = zext<?>(v7763)
  t114 = (v7764 << 0x29)
  t115 = (v7732 - v7237)
  t116 = (v7779 + v7772)
  t117 = (0x100 + v7670)
  t118 = (v7810 & v7739)
  t119 = zext<?>(v7840)
  t120 = zext<?>(v7843)
  t121 = (v7844 << 0x29)
  t122 = (v7852 | v7825)
  t123 = (v7879 + v7812)
  t124 = (v7881 + v7257)
  t125 = (v7266 - v7910)
  t126 = (v7936 + v7928)
  t127 = (v7286 + v7866)
  t128 = (v7946 + v7106)
  t129 = (v8294 + 0xffffffffffffff60)
  t130 = (v9518 + v7938)
  t131 = (v9520 - v9556)
  t132 = (v9558 + v9539)
  t133 = (v9576 + v9574)
  t134 = (v9578 + v9556)
  t135 = (v9574 + v9614)
  t136 = (v9616 & v9156)
  t137 = zext<?>(v9641)
  t138 = (v9642 << 0x29)
  t139 = (v9650 | v9624)
  t140 = (v9666 - v9657)
  t141 = (v9657 - v9676)
  t142 = (v9686 + v9678)
  t143 = (v12191 ^ v12187)
  t144 = (v12193 * v12187)
  t145 = (v12204 >> 0x3c)
  t146 = (v12213 >> 0x20)
  t147 = (v12215 >> (zext<64>(extract<7:0>(v12206)) & 0x3f))
  t148 = (v12222 ^ v12200)
  t149 = (v12261 * v12187)
  t150 = (v12274 ^ v12272)
  t151 = (v12278 * v12272)
  t152 = (v12289 >> 0x3c)
  t153 = (v12298 >> 0x20)
  t154 = (v12300 >> (zext<64>(extract<7:0>(v12291)) & 0x3f))
  t155 = (v12307 ^ v12285)
  t156 = (v12314 * v12272)
  t157 = (v12268 ^ v12321)
  t158 = (v12332 ^ v12325)
  t159 = (v12343 ^ v12341)
  t160 = (v12345 * v12341)
  t161 = (v12356 >> 0x3c)
  t162 = (v12365 >> 0x20)
  t163 = (v12367 >> (zext<64>(extract<7:0>(v12358)) & 0x3f))
  t164 = (v12374 ^ v12352)
  t165 = (v12381 * v12341)
  t166 = (v12388 ^ v12321)
  t167 = (v12401 ^ v12399)
  t168 = (v12403 * v12399)
  t169 = (v12414 >> 0x3c)
  t170 = (v12423 >> 0x20)
  t171 = (v12425 >> (zext<64>(extract<7:0>(v12416)) & 0x3f))
  t172 = (v12439 ^ v12392)
  t173 = (v12441 | v12334)
  t174 = (v12432 ^ v12410)
  t175 = (v12455 * v12399)
  t176 = (v12462 ^ v12321)
  t177 = (v12473 ^ v12466)
  t178 = (v12475 | v12448)
  t179 = concat(0x0, ((v12522 == 1) ? 0x1 : 0x0))
  t180 = (v12276 ^ v12549)
  t181 = (v12551 * v12549)
  t182 = (v12562 >> 0x3c)
  t183 = (v12571 >> 0x20)
  t184 = (v12573 >> (zext<64>(extract<7:0>(v12564)) & 0x3f))
  t185 = (v12580 ^ v12558)
  t186 = (v12594 * v12549)
  t187 = (v12601 ^ v12321)
  t188 = (v12605 - v12179)
  t189 = (v12636 + v12628)
  t190 = (v12764 - v12766)
  t191 = (v12827 + v12766)
  t192 = (v13409 - v13403)
  t193 = (v13372 - v13403)
  t194 = (v13508 - v13403)
  t195 = (v13600 - v7382)
  t196 = (v13615 + v13607)
  t197 = zext<?>(v13770)
  t198 = zext<?>(v13773)
  t199 = (v13783 >> 0x1f)
  t200 = concat(0x0, (((~(v13823) & ~(v13827)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v13831)
  t202 = zext<?>(v13840)
  t203 = (v13841 << 0x1f)
  t204 = (v13774 | v13851)
  t205 = (v13785 >> 0x3e)
  t206 = concat(0x0, (0x3 + extract<7:0>(v13865)))
  t207 = zext<?>(v13887)
  t208 = concat(extract<63:8>(v13590), (((~(v13897) & ~(v13901)) == 1) ? 0x1 : 0x0))
  t209 = concat(extract<63:8>(v13832), ((v13947 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, ((((~(v13823) & ~(v13827)) == 1) ? 0x1 : 0x0) & ((v13947 == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, (((((~(v13823) & ~(v13827)) == 1) ? 0x1 : 0x0) & ((v13947 == 1) ? 0x1 : 0x0)) | (((~(v13897) & ~(v13901)) == 1) ? 0x1 : 0x0)))
  t212 = concat(0x0, ((((((~(v13823) & ~(v13827)) == 1) ? 0x1 : 0x0) & ((v13947 == 1) ? 0x1 : 0x0)) | (((~(v13897) & ~(v13901)) == 1) ? 0x1 : 0x0)) + (0x3 + extract<7:0>(v13865))))
  t213 = zext<?>(v13974)
  t214 = (v13975 << 0x3e)
  t215 = (v13858 & v13984)
  t216 = (v13993 + v13667)
  t217 = (v13986 - v13995)
  t218 = (v14003 + v13977)
  t219 = (v14023 - v13995)
  t220 = (v14025 - v14019)
  t221 = (v13667 + v14019)
  t222 = (v14019 + v13995)
  t223 = -(v14061)
  t224 = (v14247 * v14249)
  t225 = (v14249 - v14213)
  t226 = (v14251 - v14271)
  t227 = (v14367 - v14315)
  t228 = (v14255 - v14403)
  t229 = (v14395 - v14421)
  t230 = (v14411 - v14421)
  t231 = (v14843 - v14841)
  t232 = (v14857 - v14841)
  t233 = (v15004 + v7889)
  t234 = (v15027 - v14611)
  t235 = (v15037 + v15029)
  t236 = (v15058 + v15054)
  t237 = extract<63:56>(v2059)
  t238 = extract<55:48>(v2059)
  t239 = extract<47:40>(v2059)
  t240 = extract<39:32>(v2059)
  t241 = extract<31:24>(v2059)
  t242 = extract<23:16>(v2059)
  t243 = extract<15:8>(v2059)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2048)
  t259 = extract<55:48>(v2048)
  t260 = extract<47:40>(v2048)
  t261 = extract<39:32>(v2048)
  t262 = extract<31:24>(v2048)
  t263 = extract<23:16>(v2048)
  t264 = extract<15:8>(v2048)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2247)
  t294 = extract<55:48>(v2247)
  t295 = extract<47:40>(v2247)
  t296 = extract<39:32>(v2247)
  t297 = extract<31:24>(v2247)
  t298 = extract<23:16>(v2247)
  t299 = extract<15:8>(v2247)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2057)
  t315 = extract<55:48>(v2057)
  t316 = extract<47:40>(v2057)
  t317 = extract<39:32>(v2057)
  t318 = extract<31:24>(v2057)
  t319 = extract<23:16>(v2057)
  t320 = extract<15:8>(v2057)
  t321 = extract<63:56>(v2813)
  t322 = extract<55:48>(v2813)
  t323 = extract<47:40>(v2813)
  t324 = extract<39:32>(v2813)
  t325 = extract<31:24>(v2813)
  t326 = extract<23:16>(v2813)
  t327 = extract<15:8>(v2813)
  t328 = extract<63:56>(v2826)
  t329 = extract<55:48>(v2826)
  t330 = extract<47:40>(v2826)
  t331 = extract<39:32>(v2826)
  t332 = extract<31:24>(v2826)
  t333 = extract<23:16>(v2826)
  t334 = extract<15:8>(v2826)
  t335 = extract<63:56>(v2845)
  t336 = extract<55:48>(v2845)
  t337 = extract<47:40>(v2845)
  t338 = extract<39:32>(v2845)
  t339 = extract<31:24>(v2845)
  t340 = extract<23:16>(v2845)
  t341 = extract<15:8>(v2845)
  t342 = extract<63:56>(v3268)
  t343 = extract<55:48>(v3268)
  t344 = extract<47:40>(v3268)
  t345 = extract<39:32>(v3268)
  t346 = extract<31:24>(v3268)
  t347 = extract<23:16>(v3268)
  t348 = extract<15:8>(v3268)
  t349 = extract<63:56>(v3283)
  t350 = extract<55:48>(v3283)
  t351 = extract<47:40>(v3283)
  t352 = extract<39:32>(v3283)
  t353 = extract<31:24>(v3283)
  t354 = extract<23:16>(v3283)
  t355 = extract<15:8>(v3283)
  t356 = extract<63:56>(v3298)
  t357 = extract<55:48>(v3298)
  t358 = extract<47:40>(v3298)
  t359 = extract<39:32>(v3298)
  t360 = extract<31:24>(v3298)
  t361 = extract<23:16>(v3298)
  t362 = extract<15:8>(v3298)
  t363 = extract<63:56>(v3317)
  t364 = extract<55:48>(v3317)
  t365 = extract<47:40>(v3317)
  t366 = extract<39:32>(v3317)
  t367 = extract<31:24>(v3317)
  t368 = extract<23:16>(v3317)
  t369 = extract<15:8>(v3317)
  t370 = extract<63:56>(v3338)
  t371 = extract<55:48>(v3338)
  t372 = extract<47:40>(v3338)
  t373 = extract<39:32>(v3338)
  t374 = extract<31:24>(v3338)
  t375 = extract<23:16>(v3338)
  t376 = extract<15:8>(v3338)
  t377 = extract<63:56>(v3521)
  t378 = extract<55:48>(v3521)
  t379 = extract<47:40>(v3521)
  t380 = extract<39:32>(v3521)
  t381 = extract<31:24>(v3521)
  t382 = extract<23:16>(v3521)
  t383 = extract<15:8>(v3521)
  t384 = extract<63:56>(v3534)
  t385 = extract<55:48>(v3534)
  t386 = extract<47:40>(v3534)
  t387 = extract<39:32>(v3534)
  t388 = extract<31:24>(v3534)
  t389 = extract<23:16>(v3534)
  t390 = extract<15:8>(v3534)
  t391 = extract<63:56>(v3547)
  t392 = extract<55:48>(v3547)
  t393 = extract<47:40>(v3547)
  t394 = extract<39:32>(v3547)
  t395 = extract<31:24>(v3547)
  t396 = extract<23:16>(v3547)
  t397 = extract<15:8>(v3547)
  t398 = (v5155 - v5162)
  t399 = extract<63:56>(v5241)
  t400 = extract<55:48>(v5241)
  t401 = extract<47:40>(v5241)
  t402 = extract<39:32>(v5241)
  t403 = extract<31:24>(v5241)
  t404 = extract<23:16>(v5241)
  t405 = extract<15:8>(v5241)
  t406 = extract<63:56>(v5501)
  t407 = extract<55:48>(v5501)
  t408 = extract<47:40>(v5501)
  t409 = extract<39:32>(v5501)
  t410 = extract<31:24>(v5501)
  t411 = extract<23:16>(v5501)
  t412 = extract<15:8>(v5501)
  t413 = extract<63:56>(v5667)
  t414 = extract<55:48>(v5667)
  t415 = extract<47:40>(v5667)
  t416 = extract<39:32>(v5667)
  t417 = extract<31:24>(v5667)
  t418 = extract<23:16>(v5667)
  t419 = extract<15:8>(v5667)
  t420 = extract<63:56>(v5648)
  t421 = extract<55:48>(v5648)
  t422 = extract<47:40>(v5648)
  t423 = extract<39:32>(v5648)
  t424 = extract<31:24>(v5648)
  t425 = extract<23:16>(v5648)
  t426 = extract<15:8>(v5648)
  t427 = extract<63:56>(v5779)
  t428 = extract<55:48>(v5779)
  t429 = extract<47:40>(v5779)
  t430 = extract<39:32>(v5779)
  t431 = extract<31:24>(v5779)
  t432 = extract<23:16>(v5779)
  t433 = extract<15:8>(v5779)
  t434 = extract<63:56>(v5813)
  t435 = extract<55:48>(v5813)
  t436 = extract<47:40>(v5813)
  t437 = extract<39:32>(v5813)
  t438 = extract<31:24>(v5813)
  t439 = extract<23:16>(v5813)
  t440 = extract<15:8>(v5813)
  t441 = extract<63:56>(v5984)
  t442 = extract<55:48>(v5984)
  t443 = extract<47:40>(v5984)
  t444 = extract<39:32>(v5984)
  t445 = extract<31:24>(v5984)
  t446 = extract<23:16>(v5984)
  t447 = extract<15:8>(v5984)
  t448 = extract<63:56>(v6022)
  t449 = extract<55:48>(v6022)
  t450 = extract<47:40>(v6022)
  t451 = extract<39:32>(v6022)
  t452 = extract<31:24>(v6022)
  t453 = extract<23:16>(v6022)
  t454 = extract<15:8>(v6022)
  t455 = extract<63:56>(v6057)
  t456 = extract<55:48>(v6057)
  t457 = extract<47:40>(v6057)
  t458 = extract<39:32>(v6057)
  t459 = extract<31:24>(v6057)
  t460 = extract<23:16>(v6057)
  t461 = extract<15:8>(v6057)
  t462 = extract<63:56>(v7089)
  t463 = extract<55:48>(v7089)
  t464 = extract<47:40>(v7089)
  t465 = extract<39:32>(v7089)
  t466 = extract<31:24>(v7089)
  t467 = extract<23:16>(v7089)
  t468 = extract<15:8>(v7089)
  t469 = extract<63:56>(v7170)
  t470 = extract<55:48>(v7170)
  t471 = extract<47:40>(v7170)
  t472 = extract<39:32>(v7170)
  t473 = extract<31:24>(v7170)
  t474 = extract<23:16>(v7170)
  t475 = extract<15:8>(v7170)
  t476 = (v7190 - v7170)
  t477 = extract<31:0>(v7201)
  t478 = (v7216 + zext<?>(v7210))
  t479 = extract<63:56>(v7311)
  t480 = extract<55:48>(v7311)
  t481 = extract<47:40>(v7311)
  t482 = extract<39:32>(v7311)
  t483 = extract<31:24>(v7311)
  t484 = extract<23:16>(v7311)
  t485 = extract<15:8>(v7311)
  t486 = extract<63:56>(v7343)
  t487 = extract<55:48>(v7343)
  t488 = extract<47:40>(v7343)
  t489 = extract<39:32>(v7343)
  t490 = extract<31:24>(v7343)
  t491 = extract<23:16>(v7343)
  t492 = extract<15:8>(v7343)
  t493 = extract<63:56>(v7356)
  t494 = extract<55:48>(v7356)
  t495 = extract<47:40>(v7356)
  t496 = extract<39:32>(v7356)
  t497 = extract<31:24>(v7356)
  t498 = extract<23:16>(v7356)
  t499 = extract<15:8>(v7356)
  t500 = extract<63:56>(v7382)
  t501 = extract<55:48>(v7382)
  t502 = extract<47:40>(v7382)
  t503 = extract<39:32>(v7382)
  t504 = extract<31:24>(v7382)
  t505 = extract<23:16>(v7382)
  t506 = extract<15:8>(v7382)
  t507 = extract<63:56>(v7395)
  t508 = extract<55:48>(v7395)
  t509 = extract<47:40>(v7395)
  t510 = extract<39:32>(v7395)
  t511 = extract<31:24>(v7395)
  t512 = extract<23:16>(v7395)
  t513 = extract<15:8>(v7395)
  t514 = extract<63:56>(v7408)
  t515 = extract<55:48>(v7408)
  t516 = extract<47:40>(v7408)
  t517 = extract<39:32>(v7408)
  t518 = extract<31:24>(v7408)
  t519 = extract<23:16>(v7408)
  t520 = extract<15:8>(v7408)
  t521 = extract<63:56>(v7434)
  t522 = extract<55:48>(v7434)
  t523 = extract<47:40>(v7434)
  t524 = extract<39:32>(v7434)
  t525 = extract<31:24>(v7434)
  t526 = extract<23:16>(v7434)
  t527 = extract<15:8>(v7434)
  t528 = extract<63:56>(v7447)
  t529 = extract<55:48>(v7447)
  t530 = extract<47:40>(v7447)
  t531 = extract<39:32>(v7447)
  t532 = extract<31:24>(v7447)
  t533 = extract<23:16>(v7447)
  t534 = extract<15:8>(v7447)
  t535 = extract<63:56>(v7473)
  t536 = extract<55:48>(v7473)
  t537 = extract<47:40>(v7473)
  t538 = extract<39:32>(v7473)
  t539 = extract<31:24>(v7473)
  t540 = extract<23:16>(v7473)
  t541 = extract<15:8>(v7473)
  t542 = (v7612 - v7608)
  t543 = extract<31:0>(v7219)
  t544 = (v7629 + zext<?>(v7623))
  t545 = (v7672 - 0x58)
  t546 = (v7687 + zext<?>(v7681))
  t547 = (v7732 - v7728)
  t548 = extract<31:0>(v7690)
  t549 = extract<63:56>(v7690)
  t550 = extract<55:48>(v7690)
  t551 = extract<47:40>(v7690)
  t552 = extract<39:32>(v7690)
  t553 = extract<31:24>(v7690)
  t554 = extract<23:16>(v7690)
  t555 = extract<15:8>(v7690)
  t556 = (v7749 + zext<?>(v7743))
  t557 = extract<63:56>(v7670)
  t558 = extract<55:48>(v7670)
  t559 = extract<47:40>(v7670)
  t560 = extract<39:32>(v7670)
  t561 = extract<31:24>(v7670)
  t562 = extract<23:16>(v7670)
  t563 = extract<15:8>(v7670)
  t564 = (v7825 - v7170)
  t565 = (v7840 + zext<?>(v7834))
  t566 = extract<63:56>(v7859)
  t567 = extract<55:48>(v7859)
  t568 = extract<47:40>(v7859)
  t569 = extract<39:32>(v7859)
  t570 = extract<31:24>(v7859)
  t571 = extract<23:16>(v7859)
  t572 = extract<15:8>(v7859)
  t573 = extract<63:56>(v7889)
  t574 = extract<55:48>(v7889)
  t575 = extract<47:40>(v7889)
  t576 = extract<39:32>(v7889)
  t577 = extract<31:24>(v7889)
  t578 = extract<23:16>(v7889)
  t579 = extract<15:8>(v7889)
  t580 = extract<63:56>(v7938)
  t581 = extract<55:48>(v7938)
  t582 = extract<47:40>(v7938)
  t583 = extract<39:32>(v7938)
  t584 = extract<31:24>(v7938)
  t585 = extract<23:16>(v7938)
  t586 = extract<15:8>(v7938)
  t587 = extract<63:56>(v8304)
  t588 = extract<55:48>(v8304)
  t589 = extract<47:40>(v8304)
  t590 = extract<39:32>(v8304)
  t591 = extract<31:24>(v8304)
  t592 = extract<23:16>(v8304)
  t593 = extract<15:8>(v8304)
  t594 = (v9624 - v9614)
  t595 = (extract<31:0>(v9639) + zext<?>(v9633))
  t596 = extract<31:0>((v13768 + v13749))
  t597 = (v13770 & 0x7fffffff)
  t598 = (0x7fffffe8 - v13773)
  t599 = (extract<31:0>(v13787) + extract<31:0>(v13829))
  t600 = (0xffffffff + v13831)
  t601 = (v13840 & 0x7fffffff)
  t602 = (0x7fffffff - v13887)
  t603 = extract<63:56>(v12831)
  t604 = extract<55:48>(v12831)
  t605 = extract<47:40>(v12831)
  t606 = extract<39:32>(v12831)
  t607 = extract<31:24>(v12831)
  t608 = extract<23:16>(v12831)
  t609 = extract<15:8>(v12831)
  t610 = extract<63:56>(v13590)
  t611 = extract<55:48>(v13590)
  t612 = extract<47:40>(v13590)
  t613 = extract<39:32>(v13590)
  t614 = extract<31:24>(v13590)
  t615 = extract<23:16>(v13590)
  t616 = extract<15:8>(v13590)
  t617 = (v13831 & 0x7fffffff)
  t618 = ((((((~(v13823) & ~(v13827)) == 1) ? 0x1 : 0x0) & ((v13947 == 1) ? 0x1 : 0x0)) | (((~(v13897) & ~(v13901)) == 1) ? 0x1 : 0x0)) + (0x3 + extract<7:0>(v13865)))
  t619 = zext<?>(v13973)
  t620 = extract<63:56>(v14098)
  t621 = extract<55:48>(v14098)
  t622 = extract<47:40>(v14098)
  t623 = extract<39:32>(v14098)
  t624 = extract<31:24>(v14098)
  t625 = extract<23:16>(v14098)
  t626 = extract<15:8>(v14098)
  t627 = extract<63:56>(v14603)
  t628 = extract<55:48>(v14603)
  t629 = extract<47:40>(v14603)
  t630 = extract<39:32>(v14603)
  t631 = extract<31:24>(v14603)
  t632 = extract<23:16>(v14603)
  t633 = extract<15:8>(v14603)
  t634 = extract<63:56>(v14911)
  t635 = extract<55:48>(v14911)
  t636 = extract<47:40>(v14911)
  t637 = extract<39:32>(v14911)
  t638 = extract<31:24>(v14911)
  t639 = extract<23:16>(v14911)
  t640 = extract<15:8>(v14911)
  t641 = extract<63:56>(v15008)
  t642 = extract<55:48>(v15008)
  t643 = extract<47:40>(v15008)
  t644 = extract<39:32>(v15008)
  t645 = extract<31:24>(v15008)
  t646 = extract<23:16>(v15008)
  t647 = extract<15:8>(v15008)
  t648 = extract<63:56>(v15066)
  t649 = extract<55:48>(v15066)
  t650 = extract<47:40>(v15066)
  t651 = extract<39:32>(v15066)
  t652 = extract<31:24>(v15066)
  t653 = extract<23:16>(v15066)
  t654 = extract<15:8>(v15066)
  t655 = extract<63:56>(v15368)
  t656 = extract<55:48>(v15368)
  t657 = extract<47:40>(v15368)
  t658 = extract<39:32>(v15368)
  t659 = extract<31:24>(v15368)
  t660 = extract<23:16>(v15368)
  t661 = extract<15:8>(v15368)
  t662 = extract<63:56>(v15372)
  t663 = extract<55:48>(v15372)
  t664 = extract<47:40>(v15372)
  t665 = extract<39:32>(v15372)
  t666 = extract<31:24>(v15372)
  t667 = extract<23:16>(v15372)
  t668 = extract<15:8>(v15372)
  t669 = extract<63:56>(v15392)
  t670 = extract<55:48>(v15392)
  t671 = extract<47:40>(v15392)
  t672 = extract<39:32>(v15392)
  t673 = extract<31:24>(v15392)
  t674 = extract<23:16>(v15392)
  t675 = extract<15:8>(v15392)
  t676 = extract<63:56>(v15388)
  t677 = extract<55:48>(v15388)
  t678 = extract<47:40>(v15388)
  t679 = extract<39:32>(v15388)
  t680 = extract<31:24>(v15388)
  t681 = extract<23:16>(v15388)
  t682 = extract<15:8>(v15388)
  t683 = extract<63:56>(v15346)
  t684 = extract<55:48>(v15346)
  t685 = extract<47:40>(v15346)
  t686 = extract<39:32>(v15346)
  t687 = extract<31:24>(v15346)
  t688 = extract<23:16>(v15346)
  t689 = extract<15:8>(v15346)
  t690 = extract<63:56>(v15380)
  t691 = extract<55:48>(v15380)
  t692 = extract<47:40>(v15380)
  t693 = extract<39:32>(v15380)
  t694 = extract<31:24>(v15380)
  t695 = extract<23:16>(v15380)
  t696 = extract<15:8>(v15380)
  t697 = extract<63:56>(v15695)
  t698 = extract<55:48>(v15695)
  t699 = extract<47:40>(v15695)
  t700 = extract<39:32>(v15695)
  t701 = extract<31:24>(v15695)
  t702 = extract<23:16>(v15695)
  t703 = extract<15:8>(v15695)
  t704 = extract<63:56>(v15692)
  t705 = extract<55:48>(v15692)
  t706 = extract<47:40>(v15692)
  t707 = extract<39:32>(v15692)
  t708 = extract<31:24>(v15692)
  t709 = extract<23:16>(v15692)
  t710 = extract<15:8>(v15692)
  t711 = extract<63:56>(v15689)
  t712 = extract<55:48>(v15689)
  t713 = extract<47:40>(v15689)
  t714 = extract<39:32>(v15689)
  t715 = extract<31:24>(v15689)
  t716 = extract<23:16>(v15689)
  t717 = extract<15:8>(v15689)
  t718 = extract<63:56>(v15683)
  t719 = extract<55:48>(v15683)
  t720 = extract<47:40>(v15683)
  t721 = extract<39:32>(v15683)
  t722 = extract<31:24>(v15683)
  t723 = extract<23:16>(v15683)
  t724 = extract<15:8>(v15683)
  t725 = extract<63:56>(v15680)
  t726 = extract<55:48>(v15680)
  t727 = extract<47:40>(v15680)
  t728 = extract<39:32>(v15680)
  t729 = extract<31:24>(v15680)
  t730 = extract<23:16>(v15680)
  t731 = extract<15:8>(v15680)
  t732 = extract<63:56>(v15677)
  t733 = extract<55:48>(v15677)
  t734 = extract<47:40>(v15677)
  t735 = extract<39:32>(v15677)
  t736 = extract<31:24>(v15677)
  t737 = extract<23:16>(v15677)
  t738 = extract<15:8>(v15677)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811a1756: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807f10fb: mov rbp, rsp
    rbp = v2791;

    // 0x1807f1105: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x1807f1114: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1807f1120: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x1807f1128: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2752;

    // 0x1807f113a: imul rcx, rax
    rcx = t1;

    // 0x1807f1149: sub rcx, rax
    rcx = t2;

    // 0x1807f118b: sub rdi, rax
    rdi = t3;

    // 0x1807f118e: sub rdi, rcx
    rdi = v2937;

    // 0x1807f1195: add rdi, rcx
    rdi = v2903;

    // 0x1807f11ae: mov rbx, rcx
    rbx = v2993;

    // 0x1807f11bf: mov rdx, r8
    rdx = v2839;

    // 0x1807f11c2: xor r8, rax
    r8 = v3008;

    // 0x1807f11c9: mov rcx, r8
    rcx = v3019;

    // 0x1807f11d0: mov rsi, r8
    rsi = v3019;

    // 0x1807f11e4: mov r10, rdx
    r10 = v3010;

    // 0x1807f11e7: mov r11, rdx
    r11 = v3010;

    // 0x1807f11ea: xor r10, r9
    r10 = v3048;

    // 0x1807f11f1: mov rcx, r10
    rcx = v3061;

    // 0x1807f11f8: mov rdx, r10
    rdx = v3061;

    // 0x1807f121a: mov r9, r11
    r9 = v3052;

    // 0x1807f121d: xor r9, r8
    r9 = v3112;

    // 0x1807f1224: mov rcx, r9
    rcx = v3123;

    // 0x1807f122b: mov rax, r9
    rax = v3123;

    // 0x1807f1249: mov r9, r11
    r9 = v3052;

    // 0x1807f124c: xor r9, r8
    r9 = v3170;

    // 0x1807f1253: mov rcx, r9
    rcx = v3181;

    // 0x1807f125a: mov r10, r9
    r10 = v3181;

    // 0x1807f1288: lea r8, [rdi + rbp]
    r8 = v2803;

    // 0x1807f129a: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v2055;

    // 0x1807f12b0: imul rbx, r10
    rbx = t4;

    // 0x1807f12b8: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1807f12d1: imul rax, r10
    rax = t5;

    // 0x1807f12d5: add rax, qword ptr [r12 + 0x78]
    rax = t6;

    // 0x1807f12e1: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1807f12e6: add rax, rbx
    rax = t7;

    // 0x1807f12ed: mov rax, rdx
    rax = v3108;

    // 0x1807f1319: mov r10, r11
    r10 = v3052;

    // 0x1807f131c: mov r14, r11
    r14 = v3052;

    // 0x1807f1326: xor r10, r9
    r10 = v3403;

    // 0x1807f132d: mov rcx, r10
    rcx = v3427;

    // 0x1807f1334: mov r11, r10
    r11 = v3427;

    // 0x1807f135c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807f1364: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1807f1370: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1807f137f: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1807f138b: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1807f13e3: mov r9, r12
    r9 = v3599;

    // 0x1807f13e6: xor r9, r8
    r9 = v3623;

    // 0x1807f13ed: mov rcx, r9
    rcx = v3634;

    // 0x1807f13f4: mov rsi, r9
    rsi = v3634;

    // 0x1807f1408: mov rbx, r12
    rbx = v3599;

    // 0x1807f140b: xor rbx, r11
    rbx = v3663;

    // 0x1807f1412: mov rcx, rbx
    rcx = v3674;

    // 0x1807f1419: mov rdi, rbx
    rdi = v3674;

    // 0x1807f1441: mov r10, rcx
    r10 = v3734;

    // 0x1807f1455: mov r8, r12
    r8 = v3599;

    // 0x1807f1458: xor r8, rsi
    r8 = v3754;

    // 0x1807f145f: mov rcx, r8
    rcx = v3765;

    // 0x1807f1466: mov r9, r8
    r9 = v3765;

    // 0x1807f1487: mov r11, rcx
    r11 = v3814;

    // 0x1807f149b: mov r8, r12
    r8 = v3599;

    // 0x1807f149e: xor r8, rsi
    r8 = v3834;

    // 0x1807f14a5: mov rcx, r8
    rcx = v3845;

    // 0x1807f14ac: mov r9, r8
    r9 = v3845;

    // 0x1807f14cd: mov r8, rcx
    r8 = v3894;

    // 0x1807f14eb: sub rsi, rdx
    rsi = v3927;

    // 0x1807f14fc: mov rcx, r11
    rcx = v3821;

    // 0x1807f14ff: or rcx, r10
    rcx = v3741;

    // 0x1807f1502: or rcx, r8
    rcx = v3901;

    // 0x1807f1524: mov rbx, rax
    rbx = v3981;

    // 0x1807f1527: xor rbx, r9
    rbx = v3985;

    // 0x1807f152e: mov rcx, rbx
    rcx = v3996;

    // 0x1807f1535: mov r11, rbx
    r11 = v3996;

    // 0x1807f154c: mov r14, rax
    r14 = v3981;

    // 0x1807f154f: xor r14, r15
    r14 = v4032;

    // 0x1807f1556: mov rcx, r14
    rcx = v4043;

    // 0x1807f155d: mov rbx, r14
    rbx = v4043;

    // 0x1807f157f: mov r14, rax
    r14 = v3981;

    // 0x1807f1582: xor r14, r9
    r14 = v4094;

    // 0x1807f1589: mov rcx, r14
    rcx = v4105;

    // 0x1807f1590: mov r15, r14
    r15 = v4105;

    // 0x1807f15cb: xor rax, rbx
    rax = v4177;

    // 0x1807f15d2: mov rcx, rax
    rcx = v4186;

    // 0x1807f15d9: mov r14, rax
    r14 = v4186;

    // 0x1807f1611: mov r9, r12
    r9 = v3599;

    // 0x1807f1614: xor r9, r8
    r9 = v4262;

    // 0x1807f161b: mov rcx, r9
    rcx = v4273;

    // 0x1807f1622: mov r10, r9
    r10 = v4273;

    // 0x1807f1632: mov rcx, rax
    rcx = v4304;

    // 0x1807f164a: add rsi, rdx
    rsi = v3914;

    // 0x1807f164d: mov rax, r10
    rax = v4335;

    // 0x1807f1650: sub rax, rsi
    rax = v4361;

    // 0x1807f1664: add r14, rsi
    r14 = v4353;

    // 0x1807f1671: mov rsi, r12
    rsi = v3599;

    // 0x1807f1674: xor rsi, rdx
    rsi = v4393;

    // 0x1807f167b: mov rcx, rsi
    rcx = v4404;

    // 0x1807f1682: mov rax, rsi
    rax = v4404;

    // 0x1807f1696: mov r9, r12
    r9 = v3599;

    // 0x1807f1699: mov r15, r12
    r15 = v3599;

    // 0x1807f169c: xor r9, rdi
    r9 = v4433;

    // 0x1807f16a3: mov rcx, r9
    rcx = v4446;

    // 0x1807f16aa: mov r11, r9
    r11 = v4446;

    // 0x1807f16dc: mov rdi, r12
    rdi = v3599;

    // 0x1807f16df: xor rdi, rsi
    rdi = v4513;

    // 0x1807f16e6: mov rcx, rdi
    rcx = v4524;

    // 0x1807f16ed: mov r9, rdi
    r9 = v4524;

    // 0x1807f170e: mov r8, qword ptr [rbp - 0x10]
    r8 = v2924;

    // 0x1807f1715: mov r10, qword ptr [rbp - 0x58]
    r10 = v2841;

    // 0x1807f1726: sub r12, r14
    r12 = v4593;

    // 0x1807f174b: mov rdi, r15
    rdi = v4437;

    // 0x1807f174e: xor rdi, rsi
    rdi = v4629;

    // 0x1807f1755: mov rcx, rdi
    rcx = v4651;

    // 0x1807f175c: mov r11, rdi
    r11 = v4651;

    // 0x1807f178e: mov r13, rsi
    r13 = v4721;

    // 0x1807f179f: mov rsi, r15
    rsi = v4437;

    // 0x1807f17a2: xor rsi, rdx
    rsi = v4741;

    // 0x1807f17a9: mov rcx, rsi
    rcx = v4752;

    // 0x1807f17b0: mov rdi, rsi
    rdi = v4752;

    // 0x1807f17cb: mov rax, rdi
    rax = v4792;

    // 0x1807f17ce: sub rax, r14
    rax = v4810;

    // 0x1807f17d1: sub rax, r12
    rax = v4812;

    // 0x1807f17eb: mov r9, qword ptr [rbp - 0x30]
    r9 = v3534;

    // 0x1807f17ef: mov rsi, r9
    rsi = v4840;

    // 0x1807f17f2: xor rsi, rax
    rsi = t8;

    // 0x1807f17f5: imul rsi, rax
    rsi = t9;

    // 0x1807f17f9: mov rcx, rsi
    rcx = v4851;

    // 0x1807f17fc: shr rcx, 0x3c
    rcx = t10;

    // 0x1807f1800: mov rdx, rsi
    rdx = v4851;

    // 0x1807f1803: shr rdx, 0x20
    rdx = t11;

    // 0x1807f1807: shr rdx, cl
    rdx = t12;

    // 0x1807f180a: xor rdx, rsi
    rdx = t13;

    // 0x1807f1817: mov rbx, r9
    rbx = v4840;

    // 0x1807f181a: xor rbx, r11
    rbx = t14;

    // 0x1807f181d: imul rbx, r11
    rbx = t15;

    // 0x1807f1821: mov rcx, rbx
    rcx = v4898;

    // 0x1807f1824: shr rcx, 0x3c
    rcx = t16;

    // 0x1807f1828: mov rsi, rbx
    rsi = v4898;

    // 0x1807f182b: shr rsi, 0x20
    rsi = t17;

    // 0x1807f182f: shr rsi, cl
    rsi = t18;

    // 0x1807f1832: imul rdx, rax
    rdx = t19;

    // 0x1807f1836: xor rsi, rbx
    rsi = t20;

    // 0x1807f1839: imul rsi, r11
    rsi = t21;

    // 0x1807f183d: xor rsi, rdx
    rsi = t22;

    // 0x1807f184a: mov r11, r9
    r11 = v4840;

    // 0x1807f184d: xor r11, rax
    r11 = t23;

    // 0x1807f1850: imul r11, rax
    r11 = t24;

    // 0x1807f1854: mov rcx, r11
    rcx = v4960;

    // 0x1807f1857: shr rcx, 0x3c
    rcx = t25;

    // 0x1807f185b: mov rbx, r11
    rbx = v4960;

    // 0x1807f185e: shr rbx, 0x20
    rbx = t26;

    // 0x1807f1862: shr rbx, cl
    rbx = t27;

    // 0x1807f186f: xor rcx, rsi
    rcx = t28;

    // 0x1807f1872: xor rbx, r11
    rbx = t29;

    // 0x1807f1875: imul rbx, rax
    rbx = t30;

    // 0x1807f1879: xor rbx, rdx
    rbx = t31;

    // 0x1807f1886: xor r11, rbx
    r11 = t32;

    // 0x1807f188d: mov rax, r10
    rax = v4584;

    // 0x1807f1899: mov r15, qword ptr [rbp - 0x18]
    r15 = v2993;

    // 0x1807f18a4: add rsi, r14
    rsi = v4385;

    // 0x1807f18b1: sub rdi, rsi
    rdi = v5061;

    // 0x1807f18bf: or r11, rcx
    r11 = t33;

    // 0x1807f18c2: sete bl
    rbx = t34;

    // 0x1807f18cf: mov rax, r9
    rax = v4840;

    // 0x1807f18d2: xor rax, r11
    rax = t35;

    // 0x1807f18d5: imul rax, r11
    rax = t36;

    // 0x1807f18d9: mov rcx, rax
    rcx = v5108;

    // 0x1807f18dc: shr rcx, 0x3c
    rcx = t37;

    // 0x1807f18e0: mov r10, rax
    r10 = v5108;

    // 0x1807f18e3: shr r10, 0x20
    r10 = t38;

    // 0x1807f18e7: shr r10, cl
    r10 = t39;

    // 0x1807f18ed: xor r10, rax
    r10 = t40;

    // 0x1807f18f0: imul r10, r11
    r10 = t41;

    // 0x1807f18f4: xor r10, rdx
    r10 = t42;

    // 0x1807f1906: sete cl
    rcx = t43;

    // 0x1807f1909: mov r10, rcx
    r10 = v5179;

    // 0x1807f1916: xor r9, rax
    r9 = t44;

    // 0x1807f1919: imul r9, rax
    r9 = t45;

    // 0x1807f191d: mov rcx, r9
    rcx = v5192;

    // 0x1807f1920: shr rcx, 0x3c
    rcx = t46;

    // 0x1807f1924: mov r11, r9
    r11 = v5192;

    // 0x1807f1927: shr r11, 0x20
    r11 = t47;

    // 0x1807f192b: shr r11, cl
    r11 = t48;

    // 0x1807f1934: xor r11, r9
    r11 = t49;

    // 0x1807f1937: imul r11, rax
    r11 = t50;

    // 0x1807f193b: xor r11, rdx
    r11 = t51;

    // 0x1807f1942: mov rax, r11
    rax = v5241;

    // 0x1807f1945: sub rax, r14
    rax = v5259;

    // 0x1807f1948: sub rax, r12
    rax = v5261;

    // 0x1807f194b: sub rax, r8
    rax = v5269;

    // 0x1807f194e: sub rax, rdi
    rax = v5277;

    // 0x1807f195b: add rcx, rax
    rcx = t52;

    // 0x1807f195e: add rsi, qword ptr [rbp - 0x80]
    rsi = v3495;

    // 0x1807f1962: add rsi, rdi
    rsi = v5303;

    // 0x1807f1976: mov rbx, r10
    rbx = v5223;

    // 0x1807f1980: add rax, rcx
    rax = v5321;

    // 0x1807f1991: imul rsi, qword ptr [rbp - 0x20]
    rsi = t53;

    // 0x1807f19a5: mov r11, qword ptr [rbp - 0x68]
    r11 = v4304;

    // 0x1807f19a9: mov rdx, r11
    rdx = v5389;

    // 0x1807f19ac: or rdx, r8
    rdx = v5382;

    // 0x1807f19af: mov rax, rdx
    rax = v5393;

    // 0x1807f19b2: mov r14, qword ptr [rbp - 0x38]
    r14 = v3338;

    // 0x1807f19b6: imul rax, r14
    rax = v5402;

    // 0x1807f19ba: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2813;

    // 0x1807f19c1: mov r10, qword ptr [rbp - 0x40]
    r10 = v3283;

    // 0x1807f19c5: add r10, r13
    r10 = t54;

    // 0x1807f19c8: sub r10, rax
    r10 = t55;

    // 0x1807f19cb: sub r14, rax
    r14 = t56;

    // 0x1807f19ce: add rax, rsi
    rax = t57;

    // 0x1807f19d1: mov r9, qword ptr [rbp - 0x10]
    r9 = v4721;

    // 0x1807f19d5: mov r15, r9
    r15 = v5444;

    // 0x1807f19d8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4603;

    // 0x1807f19dc: or r15, rcx
    r15 = v5448;

    // 0x1807f19e3: mov r12, r15
    r12 = v5450;

    // 0x1807f19ea: add rax, r10
    rax = v5436;

    // 0x1807f19ed: sub r14, r10
    r14 = v5428;

    // 0x1807f19f0: or rbx, qword ptr [rbp - 0x70]
    rbx = v5071;

    // 0x1807f19f8: add r14, rax
    r14 = v5474;

    // 0x1807f19fb: mov r10, rbx
    r10 = v5490;

    // 0x1807f19fe: mov r15, rbx
    r15 = v5490;

    // 0x1807f1a05: or r10, rcx
    r10 = v5448;

    // 0x1807f1a08: or r10, r9
    r10 = v5444;

    // 0x1807f1a0b: or r8, r10
    r8 = v5382;

    // 0x1807f1a0e: or r8, r11
    r8 = v5538;

    // 0x1807f1a11: imul r8, qword ptr [rbp - 0xc8]
    r8 = v3317;

    // 0x1807f1a23: mov r11, qword ptr [rbp - 0x48]
    r11 = v2826;

    // 0x1807f1a27: mov rax, r11
    rax = v5558;

    // 0x1807f1a2a: imul rax, r9
    rax = t58;

    // 0x1807f1a2e: add r13, rax
    r13 = t59;

    // 0x1807f1a31: add rax, qword ptr [rbp - 0x90]
    rax = v5562;

    // 0x1807f1a38: mov rbx, rdx
    rbx = v5393;

    // 0x1807f1a3b: imul rbx, r13
    rbx = v5566;

    // 0x1807f1a3f: sub rax, rbx
    rax = t60;

    // 0x1807f1a42: sub r13, rbx
    r13 = t61;

    // 0x1807f1a45: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2845;

    // 0x1807f1a49: add rbx, rcx
    rbx = t62;

    // 0x1807f1a50: add rbx, rax
    rbx = v5606;

    // 0x1807f1a53: sub r13, rax
    r13 = v5596;

    // 0x1807f1a56: mov rax, r13
    rax = v5626;

    // 0x1807f1a5d: add rax, rbx
    rax = v5618;

    // 0x1807f1a60: mov rbx, rax
    rbx = v5640;

    // 0x1807f1a63: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3894;

    // 0x1807f1a6a: or r15, qword ptr [rbp - 0xa8]
    r15 = v3734;

    // 0x1807f1a7b: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3298;

    // 0x1807f1a82: imul rax, r13
    rax = t63;

    // 0x1807f1a86: add r8, rax
    r8 = t64;

    // 0x1807f1a89: or r15, qword ptr [rbp - 0xb0]
    r15 = v3814;

    // 0x1807f1a90: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x1807f1a97: mov r15, qword ptr [rbp - 0x18]
    r15 = v5346;

    // 0x1807f1ab1: setne bl
    rbx = t65;

    // 0x1807f1ab4: and bl, byte ptr [rbp - 1]
    rbx = t65;

    // 0x1807f1ab7: or bl, byte ptr [rbp - 0x28]
    rbx = t66;

    // 0x1807f1ac1: or rdi, r10
    rdi = v5753;

    // 0x1807f1ad1: imul r8, qword ptr [rbp - 0x20]
    r8 = t67;

    // 0x1807f1ad6: imul r8, rdi
    r8 = v5771;

    // 0x1807f1ada: add r8, rsi
    r8 = t68;

    // 0x1807f1ae8: imul r9, r11
    r9 = t69;

    // 0x1807f1aec: imul r9, rdi
    r9 = v5805;

    // 0x1807f1af0: add r9, rcx
    r9 = t70;

    // 0x1807f1b05: mov r11, qword ptr [rbp - 0x58]
    r11 = v2841;

    // 0x1807f1b0c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3521;

    // 0x1807f1b13: sub rcx, r8
    rcx = t71;

    // 0x1807f1b20: add rsi, rcx
    rsi = t72;

    // 0x1807f1b23: imul rdx, rsi
    rdx = v5855;

    // 0x1807f1b27: add r8, rdx
    r8 = t73;

    // 0x1807f1b34: sub r9, r8
    r9 = t74;

    // 0x1807f1b49: sub r10, r8
    r10 = t75;

    // 0x1807f1b4c: sub r10, r9
    r10 = v5898;

    // 0x1807f1b59: add rbx, r10
    rbx = t76;

    // 0x1807f1b5c: sub rsi, rdx
    rsi = t77;

    // 0x1807f1b5f: sub rsi, r9
    rsi = v5924;

    // 0x1807f1b62: add r9, r8
    r9 = v5867;

    // 0x1807f1b6a: sub rsi, rbx
    rsi = v5932;

    // 0x1807f1b6d: add r9, rbx
    r9 = v5940;

    // 0x1807f1b7a: add rdx, r9
    rdx = t78;

    // 0x1807f1b7d: mov r10, qword ptr [rbp - 0x38]
    r10 = v5490;

    // 0x1807f1b85: add rdx, rsi
    rdx = v5970;

    // 0x1807f1b88: mov r9, r12
    r9 = v5682;

    // 0x1807f1ba0: imul rcx, r13
    rcx = t79;

    // 0x1807f1ba4: imul rcx, rdi
    rcx = v6014;

    // 0x1807f1ba8: add rcx, rax
    rcx = t80;

    // 0x1807f1bbd: imul rax, rdi
    rax = v6041;

    // 0x1807f1bce: imul rdx, qword ptr [rbp - 0xf0]
    rdx = v3547;

    // 0x1807f1bde: mov rax, qword ptr [rbp - 0xd0]
    rax = v4335;

    // 0x1807f1c03: mov r13, qword ptr [rbp - 0x80]
    r13 = v3495;

    // 0x1807f1c0a: mov rax, qword ptr [rbp - 0x78]
    rax = v3605;

    // 0x1807f1c12: lea r12, [r11 + r13]
    r12 = v6094;

    // 0x1807f1c23: mov r14, qword ptr [rbp - 0x68]
    r14 = v4304;

    // 0x1807f1c6b: add rcx, r8
    rcx = v6172;

    // 0x1807f1c6e: mov rax, qword ptr [rbp - 0xf8]
    rax = v3937;

    // 0x1807f1c7d: sub r8, rcx
    r8 = v6168;

    // 0x1807f1c8a: add rcx, r8
    rcx = v6207;

    // 0x1807f1c95: or r14, rax
    r14 = v6182;

    // 0x1807f1c98: mov rax, qword ptr [rbp - 0x100]
    rax = v3052;

    // 0x1807f1cb1: add rsi, rax
    rsi = v6239;

    // 0x1807f1cd0: add rcx, rax
    rcx = v6267;

    // 0x1807f1cd8: add rsi, rcx
    rsi = v6279;

    // 0x1807f1cdb: sub rax, rcx
    rax = v6267;

    // 0x1807f1ce2: add rax, rsi
    rax = v6283;

    // 0x1807f1d04: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3560;

    // 0x1807f1d0b: sub rcx, rsi
    rcx = v6331;

    // 0x1807f1d0e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4603;

    // 0x1807f1d16: sub rax, rsi
    rax = v6324;

    // 0x1807f1d19: sub rax, rcx
    rax = v6349;

    // 0x1807f1d29: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4721;

    // 0x1807f1d31: add r14, rcx
    r14 = v6345;

    // 0x1807f1d34: add rsi, r14
    rsi = v6381;

    // 0x1807f1d3e: add r14, rsi
    r14 = v6389;

    // 0x1807f1d48: add r12, r15
    r12 = v6110;

    // 0x1807f1d4b: add r15, r11
    r15 = v6106;

    // 0x1807f1d5f: mov r11, rdx
    r11 = v6343;

    // 0x1807f1d62: mov rax, qword ptr [rbp - 0xc0]
    rax = v4792;

    // 0x1807f1d69: sub rax, r15
    rax = v6460;

    // 0x1807f1d6c: sub rax, rcx
    rax = v6462;

    // 0x1807f1d86: sub r14, r15
    r14 = v6488;

    // 0x1807f1d89: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3586;

    // 0x1807f1d9f: sub r15, rcx
    r15 = v6510;

    // 0x1807f1da2: sub r14, rcx
    r14 = v6520;

    // 0x1807f1da5: add rcx, r12
    rcx = v6428;

    // 0x1807f1dac: sub r15, rdx
    r15 = v6528;

    // 0x1807f1daf: sub r14, rdx
    r14 = v6536;

    // 0x1807f1db2: add rcx, rdx
    rcx = v6544;

    // 0x1807f1db5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5071;

    // 0x1807f1dbd: sub r14, r15
    r14 = v6564;

    // 0x1807f1dc0: add rcx, r15
    rcx = v6572;

    // 0x1807f1dd0: mov r15, qword ptr [rbp - 0x98]
    r15 = v5223;

    // 0x1807f1ddb: add rdx, r14
    rdx = v6604;

    // 0x1807f1df2: add rcx, rbx
    rcx = v6639;

    // 0x1807f1df9: mov r14, r11
    r14 = v6458;

    // 0x1807f1dfc: sub rbx, rcx
    rbx = v6147;

    // 0x1807f1e09: add rdx, rbx
    rdx = v6669;

    // 0x1807f1e0c: mov rdi, rdx
    rdi = v6671;

    // 0x1807f1e16: add rcx, qword ptr [rbp - 0x50]
    rcx = v6130;

    // 0x1807f1e1e: sub rdx, rdi
    rdx = v6681;

    // 0x1807f1e21: add rcx, rdi
    rcx = v6697;

    // 0x1807f1e2e: add rdi, rcx
    rdi = v6717;

    // 0x1807f1e35: add rdi, rdx
    rdi = v6719;

    // 0x1807f1e3f: mov r10, r9
    r10 = v5992;

    // 0x1807f1e42: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3359;

    // 0x1807f1e49: mov r9, qword ptr [rbp - 0x20]
    r9 = v6151;

    // 0x1807f1e4d: lea rcx, [rdi + r9]
    rcx = v6752;

    // 0x1807f1e61: mov rax, qword ptr [rbp - 0x30]
    rax = v5241;

    // 0x1807f1e65: sub rax, rcx
    rax = t81;

    // 0x1807f1e6c: sub rax, rdx
    rax = v6778;

    // 0x1807f1e6f: mov rcx, rax
    rcx = v6790;

    // 0x1807f1e7c: add rax, rcx
    rax = t82;

    // 0x1807f1e82: add rdi, r9
    rdi = v6810;

    // 0x1807f1e85: add rdi, rdx
    rdi = v6818;

    // 0x1807f1e99: add rcx, rax
    rcx = v6836;

    // 0x1807f1ea3: mov r11, qword ptr [rbp - 0x120]
    r11 = v3508;

    // 0x1807f1ecc: mov r12, r10
    r12 = v6750;

    // 0x1807f1ecf: mov r10, qword ptr [rbp - 0x48]
    r10 = v6217;

    // 0x1807f1ed3: sub r8, r10
    r8 = v6199;

    // 0x1807f1ee0: add rax, r8
    rax = v6921;

    // 0x1807f1ee7: sub r8, rax
    r8 = v6913;

    // 0x1807f1ef4: add rcx, r8
    rcx = v6943;

    // 0x1807f1efc: sub r8, rcx
    r8 = v6935;

    // 0x1807f1f09: add rdx, r8
    rdx = v6965;

    // 0x1807f1f1a: mov r9, qword ptr [rbp - 0x78]
    r9 = v3605;

    // 0x1807f1f22: sub r8, rdx
    r8 = v6957;

    // 0x1807f1f25: add r8, rdi
    r8 = v6979;

    // 0x1807f1f2c: add r9, r11
    r9 = v6867;

    // 0x1807f1f2f: add r9, qword ptr [rbp - 0x28]
    r9 = v7007;

    // 0x1807f1f33: add r9, r10
    r9 = v7015;

    // 0x1807f1f36: add r9, rax
    r9 = v7023;

    // 0x1807f1f39: add r9, rcx
    r9 = v7031;

    // 0x1807f1f3c: add r9, rdx
    r9 = v7039;

    // 0x1807f1f3f: add r9, r8
    r9 = v7047;

    // 0x1807f1f5a: pop rbp
    rbp = v2057;

    // 0x1807411ba: mov rbp, rsp
    rbp = v7094;

    // 0x1807411c4: mov rdx, qword ptr [r12 + 0x198]
    rdx = v6618;

    // 0x1807411f7: mov r11, rsi
    r11 = v7160;

    // 0x1807411fa: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18074120c: mov r8, rcx
    r8 = v7164;

    // 0x18074120f: and r8, rsi
    r8 = t83;

    // 0x180741216: lea rax, [rcx + 0x28]
    rax = t84;

    // 0x18074121a: and rax, rsi
    rax = t85;

    // 0x18074121d: mov rdi, rcx
    rdi = v7164;

    // 0x180741220: mov r13, rcx
    r13 = v7164;

    // 0x180741223: shr rdi, 0x29
    rdi = t86;

    // 0x18074122a: mov ecx, edi
    rcx = t87;

    // 0x18074122c: mov rbx, rdi
    rbx = v7201;

    // 0x18074122f: adc ecx, 0
    rcx = t88;

    // 0x180741232: shl rcx, 0x29
    rcx = t89;

    // 0x18074123d: sub rax, r14
    rax = t90;

    // 0x180741240: add rax, rcx
    rax = t91;

    // 0x180741250: mov r8, r13
    r8 = v7199;

    // 0x180741253: neg r8
    r8 = t92;

    // 0x180741256: mov rdx, r8
    rdx = v7266;

    // 0x180741259: sub rdx, r15
    rdx = t93;

    // 0x180741266: add rcx, rdx
    rcx = t94;

    // 0x180741274: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x18074127c: add rdx, rcx
    rdx = t95;

    // 0x180741286: mov rdx, qword ptr [r12]
    rdx = v5684;

    // 0x180741291: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18074129d: mov rdx, qword ptr [r12 + 0x38]
    rdx = v5501;

    // 0x1807412a9: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1807412b5: mov rdx, qword ptr [r12 + 0x78]
    rdx = v5667;

    // 0x1807412c1: mov rdx, qword ptr [r12 + 0x80]
    rdx = v5648;

    // 0x1807412d0: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v5813;

    // 0x1807412df: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1807412eb: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v5984;

    // 0x1807412fa: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v6022;

    // 0x180741318: mov rdx, qword ptr [r12 + 0x138]
    rdx = v6057;

    // 0x180741327: mov rdx, qword ptr [r12 + 0x170]
    rdx = v6303;

    // 0x180741336: mov rdx, qword ptr [rax + r14]
    rdx = v4792;

    // 0x180741341: mov rax, rdx
    rax = v7499;

    // 0x18074134b: mov r10, rdx
    r10 = v7499;

    // 0x180741374: mov rax, r11
    rax = v7162;

    // 0x180741380: lea r10, [rdx + r13]
    r10 = t96;

    // 0x180741384: and r10, rsi
    r10 = t97;

    // 0x180741387: mov r12, rsi
    r12 = v7166;

    // 0x18074138d: mov edx, ebx
    rdx = t98;

    // 0x18074138f: adc edx, 0
    rdx = t99;

    // 0x180741392: shl rdx, 0x29
    rdx = t100;

    // 0x180741396: sub r10, r14
    r10 = t101;

    // 0x180741399: add r10, rdx
    r10 = t102;

    // 0x1807413a0: lea rdx, [r13 + 0x58]
    rdx = t103;

    // 0x1807413a4: mov rsi, r13
    rsi = v7199;

    // 0x1807413a7: and rdx, r12
    rdx = t104;

    // 0x1807413ae: mov r11d, ebx
    r11 = t105;

    // 0x1807413b1: mov r13, rdi
    r13 = v7201;

    // 0x1807413b4: adc r11d, 0
    r11 = t106;

    // 0x1807413b8: shl r11, 0x29
    r11 = t107;

    // 0x1807413bc: sub rdx, r14
    rdx = t108;

    // 0x1807413bf: add rdx, r11
    rdx = t109;

    // 0x1807413cb: lea r11, [rsi + rbx]
    r11 = t110;

    // 0x1807413cf: and r11, r12
    r11 = t111;

    // 0x1807413d2: mov rdi, r12
    rdi = v7619;

    // 0x1807413d8: mov ebx, r13d
    rbx = t112;

    // 0x1807413df: adc ebx, 0
    rbx = t113;

    // 0x1807413e2: shl rbx, 0x29
    rbx = t114;

    // 0x1807413e6: sub r11, r14
    r11 = t115;

    // 0x1807413e9: add r11, rbx
    r11 = t116;

    // 0x1807413f4: lea rbx, [rsi + 0x100]
    rbx = t117;

    // 0x1807413fb: mov r12, rsi
    r12 = v7670;

    // 0x180741405: and rbx, rdi
    rbx = t118;

    // 0x18074140c: mov esi, r13d
    rsi = t119;

    // 0x18074140f: adc esi, 0
    rsi = t120;

    // 0x180741412: shl rsi, 0x29
    rsi = t121;

    // 0x180741416: or rsi, rbx
    rsi = t122;

    // 0x180741419: mov r13, rsi
    r13 = v7859;

    // 0x18074142d: add rsi, r12
    rsi = t123;

    // 0x180741430: add rsi, r15
    rsi = t124;

    // 0x18074144f: sub r8, rdi
    r8 = t125;

    // 0x18074145c: add rdi, r8
    rdi = t126;

    // 0x18074145f: mov r12, rdi
    r12 = v7938;

    // 0x180741466: mov rbx, qword ptr [r9 + r14]
    rbx = v4792;

    // 0x18074146a: mov rdi, qword ptr [r10 + r14]
    rdi = v4792;

    // 0x180741475: mov r15, qword ptr [rdx + r14]
    r15 = v4792;

    // 0x180741479: mov r10, qword ptr [r11 + r14]
    r10 = v4792;

    // 0x18074147d: add rcx, r13
    rcx = t127;

    // 0x180741492: mov rdi, r14
    rdi = v7990;

    // 0x180741495: xor rdi, rsi
    rdi = v7992;

    // 0x18074149c: mov rcx, rdi
    rcx = v8003;

    // 0x1807414a3: mov rdx, rdi
    rdx = v8003;

    // 0x1807414b7: mov r9, r14
    r9 = v7990;

    // 0x1807414ba: xor r9, r8
    r9 = v8032;

    // 0x1807414c1: mov rcx, r9
    rcx = v8043;

    // 0x1807414c8: mov r11, r9
    r11 = v8043;

    // 0x1807414fa: mov rdi, r14
    rdi = v7990;

    // 0x1807414fd: xor rdi, rdx
    rdi = v8110;

    // 0x180741504: mov rcx, rdi
    rcx = v8121;

    // 0x18074150b: mov r8, rdi
    r8 = v8121;

    // 0x180741532: or rcx, rsi
    rcx = v8103;

    // 0x180741542: mov rdi, r14
    rdi = v7990;

    // 0x180741545: xor rdi, rsi
    rdi = v8204;

    // 0x18074154c: mov rcx, rdi
    rcx = v8215;

    // 0x180741553: mov r8, rdi
    r8 = v8215;

    // 0x180741582: lea rax, [r12 + rbp]
    rax = t128;

    // 0x180741586: add rax, -0xa0
    rax = t129;

    // 0x18074158c: imul rax, rcx
    rax = v8296;

    // 0x180741594: mov rax, qword ptr [rbp - 0xb8]
    rax = v7499;

    // 0x1807415b0: mov rax, qword ptr [rbp - 0x98]
    rax = v7534;

    // 0x1807415c1: mov r11, rax
    r11 = v8357;

    // 0x1807415c8: mov rdx, r15
    rdx = v7974;

    // 0x1807415e2: mov rdx, r15
    rdx = v7974;

    // 0x180741649: mov rcx, r10
    rcx = v7976;

    // 0x18074165b: mov rdi, rbx
    rdi = v7959;

    // 0x180741666: mov r11, r14
    r11 = v7990;

    // 0x180741669: mov rdi, r14
    rdi = v7990;

    // 0x180741674: mov r8, r10
    r8 = v7976;

    // 0x180741681: mov r8, rbx
    r8 = v7959;

    // 0x180741692: mov rbx, r9
    rbx = v8676;

    // 0x1807416a2: mov r10, r12
    r10 = v8323;

    // 0x1807416b1: add rsi, rcx
    rsi = v8475;

    // 0x1807416b4: mov r8, qword ptr [rbp - 0x88]
    r8 = v7961;

    // 0x1807416bb: mov rdi, r8
    rdi = v8742;

    // 0x1807416c7: mov rdx, r8
    rdx = v8742;

    // 0x1807416df: mov rdx, r8
    rdx = v8742;

    // 0x18074170e: mov r12, r9
    r12 = v8676;

    // 0x180741711: sub r12, r11
    r12 = v8866;

    // 0x180741717: mov rdx, r15
    rdx = v8859;

    // 0x180741721: mov r9, rax
    r9 = v8896;

    // 0x18074172e: mov rax, r12
    rax = v8876;

    // 0x180741737: mov r13, r10
    r13 = v8713;

    // 0x18074174d: mov r11, rdi
    r11 = v8965;

    // 0x180741757: mov rdi, r10
    rdi = v8972;

    // 0x18074176e: mov rax, qword ptr [rbp - 0x58]
    rax = v8596;

    // 0x1807417c5: mov r11, rcx
    r11 = v9091;

    // 0x1807417f0: mov rsi, r9
    rsi = v9183;

    // 0x1807417fa: mov rcx, rsi
    rcx = v9224;

    // 0x180741801: mov r14, rsi
    r14 = v9224;

    // 0x180741821: mov rsi, r9
    rsi = v9183;

    // 0x18074182b: mov rcx, rsi
    rcx = v9289;

    // 0x180741832: mov rdx, rsi
    rdx = v9289;

    // 0x180741850: mov rdi, r9
    rdi = v9183;

    // 0x18074185a: mov rcx, rdi
    rcx = v9347;

    // 0x180741861: mov rax, rdi
    rax = v9347;

    // 0x180741868: shr rax, cl
    rax = v9362;

    // 0x180741893: mov rcx, r9
    rcx = v9412;

    // 0x18074189a: mov rsi, r9
    rsi = v9412;

    // 0x1807418dd: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8357;

    // 0x1807418e1: add rsi, qword ptr [rbp - 0x28]
    rsi = t130;

    // 0x1807418ea: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8533;

    // 0x1807418ee: imul rcx, rax
    rcx = v9537;

    // 0x1807418f2: mov rdi, rax
    rdi = v9535;

    // 0x1807418f9: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8304;

    // 0x1807418fd: sub rsi, rdx
    rsi = t131;

    // 0x180741900: add rsi, rcx
    rsi = t132;

    // 0x180741903: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7670;

    // 0x18074190a: mov rax, qword ptr [rbp - 0x18]
    rax = v7910;

    // 0x18074190e: add rax, rcx
    rax = t133;

    // 0x180741911: add rax, rdx
    rax = t134;

    // 0x180741914: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7602;

    // 0x18074191c: add rax, rsi
    rax = v9586;

    // 0x18074191f: mov rsi, rax
    rsi = v9600;

    // 0x18074192c: mov r15, qword ptr [rax + rsi]
    r15 = v3894;

    // 0x180741935: add rcx, rax
    rcx = t135;

    // 0x180741938: and rcx, r11
    rcx = t136;

    // 0x18074193e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7690;

    // 0x180741942: adc esi, 0
    rsi = t137;

    // 0x180741945: shl rsi, 0x29
    rsi = t138;

    // 0x180741949: or rsi, rcx
    rsi = t139;

    // 0x180741953: mov rcx, r8
    rcx = v9664;

    // 0x180741956: sub rcx, rsi
    rcx = t140;

    // 0x180741960: sub rsi, rax
    rsi = t141;

    // 0x180741963: imul rcx, rdi
    rcx = v9668;

    // 0x180741967: add rcx, rsi
    rcx = t142;

    // 0x180741977: mov rax, qword ptr [rbp - 0x40]
    rax = v7990;

    // 0x180741994: mov r12, rax
    r12 = v9715;

    // 0x180741997: mov r11, rax
    r11 = v9715;

    // 0x1807419bc: mov rcx, rdi
    rcx = v9794;

    // 0x1807419c6: mov r14, r11
    r14 = v9748;

    // 0x1807419c9: mov rsi, r11
    rsi = v9748;

    // 0x180741a0f: mov rax, r15
    rax = v9612;

    // 0x180741a1c: mov r10, rax
    r10 = v9927;

    // 0x180741a25: mov rcx, rax
    rcx = v9927;

    // 0x180741aaf: mov r13, qword ptr [rbp - 0x40]
    r13 = v7990;

    // 0x180741ac8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9927;

    // 0x180741af9: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9750;

    // 0x180741b42: or rsi, r9
    rsi = v10438;

    // 0x180741b5c: or rsi, rcx
    rsi = v10462;

    // 0x180741b69: mov rdi, rsi
    rdi = v10478;

    // 0x180741b6c: xor rdi, rdx
    rdi = v10485;

    // 0x180741b73: mov rcx, rdi
    rcx = v10496;

    // 0x180741b7a: mov r9, rdi
    r9 = v10496;

    // 0x180741b9f: mov r8, rsi
    r8 = v10478;

    // 0x180741ba2: xor r8, rdx
    r8 = v10551;

    // 0x180741ba9: mov rcx, r8
    rcx = v10562;

    // 0x180741bb0: mov rdi, r8
    rdi = v10562;

    // 0x180741bdb: mov r9, rsi
    r9 = v10478;

    // 0x180741bde: xor r9, rdx
    r9 = v10618;

    // 0x180741be5: mov rcx, r9
    rcx = v10629;

    // 0x180741bec: mov r10, r9
    r10 = v10629;

    // 0x180741c17: xor rsi, rdx
    rsi = v10685;

    // 0x180741c1e: mov rcx, rsi
    rcx = v10694;

    // 0x180741c25: mov r10, rsi
    r10 = v10694;

    // 0x180741c61: mov r11, qword ptr [rbp - 0x90]
    r11 = v7116;

    // 0x180741c83: mov rcx, rax
    rcx = v10845;

    // 0x180741c8a: imul rcx, qword ptr [rbp - 0x10]
    rcx = v9908;

    // 0x180741c8f: mov r10, rcx
    r10 = v10867;

    // 0x180741c96: mov rax, qword ptr [rbp - 0xb8]
    rax = v7499;

    // 0x180741cb2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7534;

    // 0x180741cc0: mov rbx, rcx
    rbx = v10921;

    // 0x180741ccd: mov r15, qword ptr [rbp - 0x18]
    r15 = v9927;

    // 0x180741cd1: mov rdi, r15
    rdi = v10932;

    // 0x180741cd4: xor rdi, rdx
    rdi = v10930;

    // 0x180741cdb: mov rcx, rdi
    rcx = v10943;

    // 0x180741ce2: mov rsi, rdi
    rsi = v10943;

    // 0x180741d00: mov rdi, r15
    rdi = v10932;

    // 0x180741d03: xor rdi, rdx
    rdi = v10990;

    // 0x180741d0a: mov rcx, rdi
    rcx = v11001;

    // 0x180741d11: mov rax, rdi
    rax = v11001;

    // 0x180741d3c: mov r8, r15
    r8 = v10932;

    // 0x180741d3f: xor r8, rdi
    r8 = v11057;

    // 0x180741d46: mov rcx, r8
    rcx = v11068;

    // 0x180741d4d: mov rsi, r8
    rsi = v11068;

    // 0x180741d6b: mov r8, r15
    r8 = v10932;

    // 0x180741d6e: xor r8, rdi
    r8 = v11115;

    // 0x180741d75: mov rcx, r8
    rcx = v11126;

    // 0x180741d7c: mov r9, r8
    r9 = v11126;

    // 0x180741db4: mov rax, rbx
    rax = v10972;

    // 0x180741dce: mov rdx, r15
    rdx = v10932;

    // 0x180741dd5: mov rsi, r15
    rsi = v10932;

    // 0x180741de3: sub rdi, r15
    rdi = v11272;

    // 0x180741de9: mov r12, r14
    r12 = v10894;

    // 0x180741dfa: mov r9, qword ptr [rbp - 0x80]
    r9 = v7974;

    // 0x180741dfe: mov rbx, qword ptr [rbp - 0x48]
    rbx = v9698;

    // 0x180741e30: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9535;

    // 0x180741e3c: imul rcx, r10
    rcx = v11229;

    // 0x180741e43: mov r9, rcx
    r9 = v11439;

    // 0x180741e53: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7421;

    // 0x180741e75: mov rcx, rsi
    rcx = v11458;

    // 0x180741e8b: imul rdx, rdi
    rdx = v11488;

    // 0x180741e92: mov r13, qword ptr [rbp - 0x30]
    r13 = v7602;

    // 0x180741eac: mov rax, qword ptr [rbp - 0xb0]
    rax = v7959;

    // 0x180741ebd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8596;

    // 0x180741ec8: mov r9, rcx
    r9 = v11602;

    // 0x180741ed5: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7486;

    // 0x180741edc: mov rdi, r8
    rdi = v11613;

    // 0x180741edf: xor rdi, rsi
    rdi = v11611;

    // 0x180741ee6: mov rcx, rdi
    rcx = v11624;

    // 0x180741eed: mov rdx, rdi
    rdx = v11624;

    // 0x180741f0f: mov rdi, r8
    rdi = v11613;

    // 0x180741f12: mov rsi, r8
    rsi = v11613;

    // 0x180741f15: xor rdi, rax
    rdi = v11682;

    // 0x180741f1c: mov rcx, rdi
    rcx = v11695;

    // 0x180741f23: mov r10, rdi
    r10 = v11695;

    // 0x180741f3a: mov r9, rsi
    r9 = v11686;

    // 0x180741f3d: xor r9, r8
    r9 = v11731;

    // 0x180741f44: mov rcx, r9
    rcx = v11742;

    // 0x180741f4b: mov rdi, r9
    rdi = v11742;

    // 0x180741f6d: mov r8, rsi
    r8 = v11686;

    // 0x180741f70: xor r8, rax
    r8 = v11793;

    // 0x180741f77: mov rcx, r8
    rcx = v11804;

    // 0x180741f7e: mov r9, r8
    r9 = v11804;

    // 0x180741faf: mov r9, rax
    r9 = v11869;

    // 0x180741fc3: mov rdi, rsi
    rdi = v11686;

    // 0x180741fc6: xor rdi, rax
    rdi = v11889;

    // 0x180741fcd: mov rcx, rdi
    rcx = v11900;

    // 0x180741fd4: mov r8, rdi
    r8 = v11900;

    // 0x18074201e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7990;

    // 0x180742022: xor rdi, rdx
    rdi = v12002;

    // 0x180742029: mov rcx, rdi
    rcx = v12013;

    // 0x180742030: mov r8, rdi
    r8 = v12013;

    // 0x180742052: imul rsi, rax
    rsi = v11956;

    // 0x180742071: imul r12, qword ptr [rbp - 0x60]
    r12 = v12107;

    // 0x18074208a: or rax, r11
    rax = v12119;

    // 0x18074208d: mov r9, rax
    r9 = v12159;

    // 0x1807420a1: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7356;

    // 0x1807420a8: mov rdi, rsi
    rdi = v12189;

    // 0x1807420ab: xor rdi, rdx
    rdi = t143;

    // 0x1807420ae: imul rdi, rdx
    rdi = t144;

    // 0x1807420b2: mov rcx, rdi
    rcx = v12200;

    // 0x1807420b5: shr rcx, 0x3c
    rcx = t145;

    // 0x1807420b9: mov rax, rdi
    rax = v12200;

    // 0x1807420bc: shr rax, 0x20
    rax = t146;

    // 0x1807420c0: shr rax, cl
    rax = t147;

    // 0x1807420e1: sub rbx, r11
    rbx = v12245;

    // 0x1807420e4: xor rax, rdi
    rax = t148;

    // 0x1807420e7: imul rax, rdx
    rax = t149;

    // 0x1807420f5: mov r13, rsi
    r13 = v12189;

    // 0x1807420f8: mov r9, rsi
    r9 = v12189;

    // 0x1807420fb: xor r13, rdi
    r13 = t150;

    // 0x1807420fe: imul r13, rdi
    r13 = t151;

    // 0x180742102: mov rcx, r13
    rcx = v12285;

    // 0x180742105: shr rcx, 0x3c
    rcx = t152;

    // 0x180742109: mov rsi, r13
    rsi = v12285;

    // 0x18074210c: shr rsi, 0x20
    rsi = t153;

    // 0x180742110: shr rsi, cl
    rsi = t154;

    // 0x180742113: xor rsi, r13
    rsi = t155;

    // 0x180742116: imul rsi, rdi
    rsi = t156;

    // 0x18074211a: xor rax, rsi
    rax = t157;

    // 0x180742127: xor rdi, rax
    rdi = t158;

    // 0x180742134: mov rdx, r9
    rdx = v12276;

    // 0x180742137: xor rdx, r13
    rdx = t159;

    // 0x18074213a: imul rdx, r13
    rdx = t160;

    // 0x18074213e: mov rcx, rdx
    rcx = v12352;

    // 0x180742141: shr rcx, 0x3c
    rcx = t161;

    // 0x180742145: mov rax, rdx
    rax = v12352;

    // 0x180742148: shr rax, 0x20
    rax = t162;

    // 0x18074214c: shr rax, cl
    rax = t163;

    // 0x18074214f: xor rax, rdx
    rax = t164;

    // 0x180742152: imul rax, r13
    rax = t165;

    // 0x180742156: xor rax, rsi
    rax = t166;

    // 0x180742163: mov rdx, r9
    rdx = v12276;

    // 0x180742166: xor rdx, r8
    rdx = t167;

    // 0x180742169: imul rdx, r8
    rdx = t168;

    // 0x18074216d: mov rcx, rdx
    rcx = v12410;

    // 0x180742170: shr rcx, 0x3c
    rcx = t169;

    // 0x180742174: mov r13, rdx
    r13 = v12410;

    // 0x180742177: shr r13, 0x20
    r13 = t170;

    // 0x18074217b: shr r13, cl
    r13 = t171;

    // 0x180742188: xor rcx, rax
    rcx = t172;

    // 0x18074218b: or rcx, rdi
    rcx = t173;

    // 0x18074218e: xor r13, rdx
    r13 = t174;

    // 0x180742191: imul r13, r8
    r13 = t175;

    // 0x180742195: xor r13, rsi
    r13 = t176;

    // 0x1807421a2: xor rax, r13
    rax = t177;

    // 0x1807421a5: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9535;

    // 0x1807421a9: mov r8, qword ptr [rbp - 0x30]
    r8 = v7602;

    // 0x1807421bd: or rax, rcx
    rax = t178;

    // 0x1807421c0: mov rax, qword ptr [rbp - 0x20]
    rax = v9890;

    // 0x1807421c4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10867;

    // 0x1807421cc: mov rcx, qword ptr [rbp - 0x108]
    rcx = v11538;

    // 0x1807421d3: mov rax, qword ptr [rcx + rax]
    rax = v3894;

    // 0x1807421db: sete dl
    rdx = t179;

    // 0x1807421de: mov r13, rdx
    r13 = v12545;

    // 0x1807421eb: xor r9, rax
    r9 = t180;

    // 0x1807421ee: imul r9, rax
    r9 = t181;

    // 0x1807421f2: mov rcx, r9
    rcx = v12558;

    // 0x1807421f5: shr rcx, 0x3c
    rcx = t182;

    // 0x1807421f9: mov rdi, r9
    rdi = v12558;

    // 0x1807421fc: shr rdi, 0x20
    rdi = t183;

    // 0x180742200: shr rdi, cl
    rdi = t184;

    // 0x180742206: xor rdi, r9
    rdi = t185;

    // 0x180742209: imul rdi, rax
    rdi = t186;

    // 0x18074220d: xor rdi, rsi
    rdi = t187;

    // 0x180742210: sub rdi, r15
    rdi = t188;

    // 0x180742213: sub rdi, r11
    rdi = v12612;

    // 0x180742216: sub rdi, rbx
    rdi = v12620;

    // 0x180742223: add rax, rdi
    rax = t189;

    // 0x180742237: add r10, r11
    r10 = v12662;

    // 0x18074223a: add r10, rbx
    r10 = v12670;

    // 0x18074224e: add rcx, rax
    rcx = v12688;

    // 0x180742266: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9535;

    // 0x18074226f: mov rax, rcx
    rax = v12755;

    // 0x180742272: mov rcx, qword ptr [rbp - 0x158]
    rcx = v7343;

    // 0x180742279: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7961;

    // 0x180742280: sub rcx, rdx
    rcx = t190;

    // 0x18074229b: mov r11, r13
    r11 = v12587;

    // 0x1807422a2: imul r12, rcx
    r12 = v12768;

    // 0x1807422a6: add r12, rdx
    r12 = t191;

    // 0x1807422b8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12532;

    // 0x1807422d4: mov r10, rsi
    r10 = v12859;

    // 0x1807422f5: mov r9, r8
    r9 = v12952;

    // 0x1807422fc: or rcx, r9
    rcx = v12962;

    // 0x18074233c: or rcx, rsi
    rcx = v13048;

    // 0x18074234d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11980;

    // 0x180742357: mov rax, qword ptr [rbp - 0xe0]
    rax = v7356;

    // 0x18074235e: sub rax, rcx
    rax = v13108;

    // 0x180742361: mov rsi, rax
    rsi = v13110;

    // 0x180742368: add rcx, rsi
    rcx = v13120;

    // 0x18074236b: mov r8, qword ptr [rbp - 0x40]
    r8 = v7990;

    // 0x180742385: mov r15, r8
    r15 = v13132;

    // 0x1807423a4: mov r9, rdx
    r9 = v13227;

    // 0x1807423ab: or rdi, r9
    rdi = v13237;

    // 0x1807423ae: mov r14, qword ptr [rbp - 0x78]
    r14 = v9750;

    // 0x1807423e0: sub rdi, rcx
    rdi = v13337;

    // 0x1807423e3: add rdi, rdx
    rdi = v13330;

    // 0x1807423eb: add rsi, rdi
    rsi = v13360;

    // 0x1807423ee: sub rax, rsi
    rax = v13110;

    // 0x1807423f1: mov rdx, qword ptr [rbp - 0x138]
    rdx = v8965;

    // 0x18074240c: mov r8, rdx
    r8 = v13392;

    // 0x18074240f: mov rsi, rax
    rsi = v13372;

    // 0x180742412: imul rsi, qword ptr [rbp - 0x60]
    rsi = v13401;

    // 0x180742417: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7859;

    // 0x18074241e: sub rdx, rcx
    rdx = v13407;

    // 0x180742421: sub rdx, rsi
    rdx = t192;

    // 0x180742424: sub rdx, rdi
    rdx = v13417;

    // 0x180742433: mov r9, qword ptr [rbp - 0x140]
    r9 = v8896;

    // 0x18074243e: mov r10, qword ptr [rbp - 0x80]
    r10 = v11653;

    // 0x180742449: mov r14, qword ptr [rbp - 0x120]
    r14 = v11553;

    // 0x180742469: sub rax, rsi
    rax = t193;

    // 0x18074246c: sub rax, rdx
    rax = v13492;

    // 0x18074246f: sub r8, rcx
    r8 = v13488;

    // 0x180742472: sub r8, rsi
    r8 = t194;

    // 0x180742475: sub r8, rdi
    r8 = v13516;

    // 0x180742478: add rdi, rcx
    rdi = v13124;

    // 0x18074247b: add rdi, rsi
    rdi = v13403;

    // 0x18074247e: sub r8, rdx
    r8 = v13524;

    // 0x180742481: add rdi, rdx
    rdi = v13540;

    // 0x180742484: mov r13, qword ptr [rbp - 0x68]
    r13 = v12493;

    // 0x18074248c: sub rax, r8
    rax = v13500;

    // 0x18074248f: add rdi, r8
    rdi = v13556;

    // 0x180742496: add rdi, rax
    rdi = v13578;

    // 0x1807424aa: sub rcx, qword ptr [rbp - 0xe8]
    rcx = t195;

    // 0x1807424bb: add rsi, rcx
    rsi = t196;

    // 0x1807424c8: mov r10, r15
    r10 = v13182;

    // 0x1807424cb: mov r9, r15
    r9 = v13182;

    // 0x1807424ce: xor r9, rdx
    r9 = v13625;

    // 0x1807424d5: mov rcx, r9
    rcx = v13638;

    // 0x1807424dc: mov r8, r9
    r8 = v13638;

    // 0x1807424e6: imul rsi, qword ptr [rbp - 0x118]
    rsi = v13617;

    // 0x1807424ff: xor r10, r9
    r10 = v13682;

    // 0x180742506: mov rcx, r10
    rcx = v13691;

    // 0x18074250d: mov rdx, r10
    rdx = v13691;

    // 0x180742546: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v7670;

    // 0x18074254d: lea ecx, [rbx + r8]
    rcx = t197;

    // 0x180742551: and ecx, eax
    rcx = t198;

    // 0x180742559: mov r9, rbx
    r9 = v13768;

    // 0x18074255c: mov rax, rbx
    rax = v13768;

    // 0x18074255f: shr r9, 0x1f
    r9 = t199;

    // 0x180742563: mov r14, r8
    r14 = v13749;

    // 0x18074257b: seta bl
    rbx = t200;

    // 0x18074257e: add r9d, ebx
    r9 = t201;

    // 0x180742581: add r14d, r9d
    r14 = t202;

    // 0x180742584: mov r10d, r14d
    r10 = t202;

    // 0x180742587: shl r14, 0x1f
    r14 = t203;

    // 0x18074258b: or rcx, r14
    rcx = t204;

    // 0x18074258e: shr rax, 0x3e
    rax = t205;

    // 0x180742596: add r8b, al
    r8 = t206;

    // 0x180742599: and r10d, r11d
    r10 = t207;

    // 0x18074259f: mov r14, qword ptr [rbp - 0x150]
    r14 = v6909;

    // 0x1807425a6: mov rax, qword ptr [rbp - 0x20]
    rax = v12700;

    // 0x1807425b5: seta dil
    rdi = t208;

    // 0x1807425c0: sete r9b
    r9 = t209;

    // 0x1807425c4: and bl, r9b
    rbx = t210;

    // 0x1807425c7: or bl, dil
    rbx = t211;

    // 0x1807425ca: add bl, r8b
    rbx = t212;

    // 0x1807425cd: movzx edi, bl
    rdi = t213;

    // 0x1807425d0: shl rdi, 0x3e
    rdi = t214;

    // 0x1807425de: and rcx, r10
    rcx = t215;

    // 0x1807425e1: mov r8, qword ptr [rbp - 0xe8]
    r8 = v7382;

    // 0x1807425e8: add r8, rsi
    r8 = t216;

    // 0x1807425eb: sub rcx, r8
    rcx = t217;

    // 0x1807425ee: add rcx, rdi
    rcx = t218;

    // 0x1807425f1: imul rcx, qword ptr [rbp - 0x60]
    rcx = v14011;

    // 0x1807425f6: mov rax, qword ptr [rbp - 0x160]
    rax = v7976;

    // 0x1807425fd: sub rax, r8
    rax = t219;

    // 0x180742600: sub rax, rcx
    rax = t220;

    // 0x180742603: add rsi, rcx
    rsi = t221;

    // 0x180742606: add rcx, r8
    rcx = t222;

    // 0x18074260e: add rsi, rax
    rsi = v14041;

    // 0x180742611: add rcx, rax
    rcx = v14049;

    // 0x180742614: mov rdi, r13
    rdi = v13564;

    // 0x180742617: or rdi, qword ptr [rbp - 0x30]
    rdi = v12587;

    // 0x18074261b: neg rsi
    rsi = t223;

    // 0x180742622: add rcx, rsi
    rcx = v14069;

    // 0x180742629: mov r15, qword ptr [rbp - 0x130]
    r15 = v10242;

    // 0x180742640: mov r9, qword ptr [rbp - 0x128]
    r9 = v10315;

    // 0x18074264b: mov r8, rsi
    r8 = v14153;

    // 0x180742652: or r15, r8
    r15 = v14127;

    // 0x180742672: or r15, rcx
    r15 = v14206;

    // 0x180742675: mov rsi, r9
    rsi = v14151;

    // 0x18074267c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10261;

    // 0x180742683: or rcx, rsi
    rcx = v14222;

    // 0x180742689: mov rax, rcx
    rax = v14238;

    // 0x180742696: mov rcx, qword ptr [rbp - 0x168]
    rcx = v7395;

    // 0x18074269d: imul rsi, rcx
    rsi = t224;

    // 0x1807426a1: sub rcx, r15
    rcx = t225;

    // 0x1807426a4: mov r9, rcx
    r9 = v14255;

    // 0x1807426a7: mov r13, qword ptr [rbp - 0x50]
    r13 = v13090;

    // 0x1807426af: add r15, r9
    r15 = v14213;

    // 0x1807426bd: add rax, r8
    rax = v14288;

    // 0x1807426cd: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10845;

    // 0x1807426d1: imul rax, rbx
    rax = v14296;

    // 0x1807426e8: mov r11, qword ptr [rbp - 0x10]
    r11 = v12532;

    // 0x1807426ec: mov r8, r11
    r8 = v14345;

    // 0x1807426f2: mov r12, qword ptr [rbp - 0x98]
    r12 = v10972;

    // 0x1807426fc: sub rsi, r15
    rsi = t226;

    // 0x180742709: mov r15, r12
    r15 = v14385;

    // 0x18074270c: sub rsi, rax
    rsi = t227;

    // 0x18074270f: add rax, r9
    rax = v14315;

    // 0x180742712: sub rcx, rax
    rcx = t228;

    // 0x180742715: mov r12, qword ptr [rbp - 0x60]
    r12 = v8276;

    // 0x180742719: imul r10, r12
    r10 = v14337;

    // 0x18074271d: add rdx, r10
    rdx = v14421;

    // 0x180742726: sub rsi, r10
    rsi = t229;

    // 0x180742729: sub rcx, r10
    rcx = t230;

    // 0x180742731: add rdx, r8
    rdx = v14425;

    // 0x180742734: mov r9, r15
    r9 = v14441;

    // 0x180742737: sub r9, r8
    r9 = v14477;

    // 0x18074273a: sub rsi, r8
    rsi = v14449;

    // 0x18074273d: sub rcx, r8
    rcx = v14457;

    // 0x180742745: add rdx, r9
    rdx = v14469;

    // 0x180742748: sub rsi, r9
    rsi = v14487;

    // 0x18074274b: sub rcx, r9
    rcx = v14495;

    // 0x18074274e: mov r15, qword ptr [rbp - 0x68]
    r15 = v12493;

    // 0x180742756: add rdx, rsi
    rdx = v14507;

    // 0x180742759: sub rcx, rsi
    rcx = v14523;

    // 0x18074275c: mov rax, qword ptr [rbp - 0x30]
    rax = v12587;

    // 0x180742764: add rcx, rdx
    rcx = v14537;

    // 0x18074276e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12839;

    // 0x180742775: or rdx, rax
    rdx = v14578;

    // 0x180742782: imul rcx, rdx
    rcx = v14587;

    // 0x180742793: imul rdx, qword ptr [rbp - 0x170]
    rdx = v7408;

    // 0x1807427a5: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7116;

    // 0x1807427b5: mov r10, r11
    r10 = v14345;

    // 0x1807427c2: mov rdx, qword ptr [rbp - 0x180]
    rdx = v7434;

    // 0x1807427c9: sub rdx, r10
    rdx = v14653;

    // 0x1807427cc: mov r11, qword ptr [rbp - 0x40]
    r11 = v7990;

    // 0x1807427d0: mov r8, r11
    r8 = v14663;

    // 0x1807427d6: mov rcx, rdx
    rcx = v14655;

    // 0x1807427d9: mov r9, rdx
    r9 = v14655;

    // 0x1807427e0: add r10, rcx
    r10 = v14678;

    // 0x1807427e3: sub r8, r10
    r8 = v14667;

    // 0x1807427ea: sub r11, r10
    r11 = v14663;

    // 0x1807427ed: mov rsi, rax
    rsi = v14611;

    // 0x1807427f0: sub rsi, r10
    rsi = v14710;

    // 0x1807427f7: sub r11, r8
    r11 = v14702;

    // 0x1807427fa: sub rsi, r8
    rsi = v14712;

    // 0x1807427fd: add r8, rcx
    r8 = v14678;

    // 0x180742800: sub r9, r8
    r9 = v14676;

    // 0x180742803: mov rcx, r11
    rcx = v14722;

    // 0x18074280a: add rdx, rcx
    rdx = v14756;

    // 0x18074280d: sub rsi, rcx
    rsi = v14730;

    // 0x180742810: mov r8, r9
    r8 = v14746;

    // 0x180742813: sub r8, rcx
    r8 = v14776;

    // 0x180742823: mov r9, qword ptr [rbp - 0x18]
    r9 = v12159;

    // 0x18074282b: add rdx, rsi
    rdx = v14798;

    // 0x18074282e: sub r8, rsi
    r8 = v14778;

    // 0x180742835: add r8, rdx
    r8 = v14802;

    // 0x18074283f: mov rdx, qword ptr [rbp - 0x188]
    rdx = v7447;

    // 0x180742846: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7859;

    // 0x18074284d: sub r8, rdx
    r8 = t231;

    // 0x180742854: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7499;

    // 0x18074285b: sub rsi, rdx
    rsi = t232;

    // 0x18074285e: sub rsi, r8
    rsi = v14859;

    // 0x180742861: mov r11, r15
    r11 = v14531;

    // 0x180742868: add rsi, r8
    rsi = v14853;

    // 0x18074286b: add rdx, rsi
    rdx = v14841;

    // 0x180742871: mov r15, qword ptr [rbp - 0x30]
    r15 = v12587;

    // 0x180742879: add rsi, rdx
    rsi = v14889;

    // 0x180742883: mov r8, qword ptr [rbp - 0x70]
    r8 = v12119;

    // 0x180742887: or r8, rdi
    r8 = v14079;

    // 0x18074288a: or r8, qword ptr [rbp - 0x48]
    r8 = v12146;

    // 0x180742898: mov rsi, qword ptr [rbp - 0x190]
    rsi = v7460;

    // 0x1807428a7: add rdx, rsi
    rdx = v14948;

    // 0x1807428b1: mov rdx, rbx
    rdx = v14313;

    // 0x1807428bc: or r8, r12
    r8 = v14419;

    // 0x1807428bf: or r8, rdx
    r8 = v14990;

    // 0x1807428c2: imul r8, qword ptr [rbp - 0x1a0]
    r8 = v7311;

    // 0x1807428ca: add r8, qword ptr [rbp - 0x178]
    r8 = t233;

    // 0x1807428d8: mov r8, qword ptr [rbp - 0x198]
    r8 = v7473;

    // 0x1807428df: sub r8, rax
    r8 = t234;

    // 0x1807428ec: add rsi, r8
    rsi = t235;

    // 0x1807428ef: or rdi, qword ptr [rbp - 0x28]
    rdi = v12778;

    // 0x1807428f3: imul rdi, rsi
    rdi = v15039;

    // 0x1807428fa: add rax, rdi
    rax = t236;

    // 0x180742904: mov rax, qword ptr [rbp - 0xd0]
    rax = v7486;

    // 0x18074290b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11653;

    // 0x18074290f: sub rsi, rax
    rsi = v15087;

    // 0x180742916: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7959;

    // 0x18074291d: sub rcx, rax
    rcx = v15101;

    // 0x180742920: sub rcx, rsi
    rcx = v15103;

    // 0x180742927: add rcx, rsi
    rcx = v15097;

    // 0x18074292a: add rax, rcx
    rax = v15123;

    // 0x180742934: add rcx, rax
    rcx = v15131;

    // 0x180742956: or rdx, r12
    rdx = v14419;

    // 0x180742963: imul rax, rdx
    rax = v15198;

    // 0x180742978: imul rcx, rdx
    rcx = v15212;

    // 0x18074298d: sub rcx, rdx
    rcx = v15214;

    // 0x1807429a1: sub rcx, rsi
    rcx = v15232;

    // 0x1807429b5: add rdx, rax
    rdx = v15204;

    // 0x1807429b8: add rdx, rsi
    rdx = v15276;

    // 0x1807429bb: add rdx, rdi
    rdx = v15284;

    // 0x1807429cf: mov r12, r14
    r12 = v13903;

    // 0x1807429d9: pop rbp
    rbp = v7089;

    // 0x180402cb2: mov rsp, r12
    rsp = v15318;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12831;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13590;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14098;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14559;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5779;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14603;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14822;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14911;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14958;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15008;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15066;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15151;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6409;

    // 0x18001bfd3: mov rsi, rcx
    rsi = v15360;

    // 0x18001bfea: mov r8, rdx
    r8 = v15362;

    // 0x18001bff1: mov r15, r8
    r15 = v15524;

    // 0x18001bff8: mov rcx, r8
    rcx = v15524;

    // 0x18001c0ac: mov rcx, rdi
    rcx = v15603;

    // 0x18001c0af: mov rdx, rbx
    rdx = v15618;

    // 0x18001c0b6: pop rbx
    rbx = v15380;

    // 0x18001c0b7: pop rdi
    rdi = v15346;

    // 0x18001c0b8: pop rsi
    rsi = v15388;

    // 0x18001c0b9: pop r12
    r12 = v15382;

    // 0x18001c0bb: pop r13
    r13 = v15392;

    // 0x18001c0bd: pop r14
    r14 = v15372;

    // 0x18001c0bf: pop r15
    r15 = v15368;

    // 0x180185f47: mov rsi, r9
    rsi = v15644;

    // 0x180185f4a: mov rdi, rcx
    rdi = v15665;

    // 0x180185f57: mov r15, rcx
    r15 = v15665;

    // 0x180185f5e: mov r13, r15
    r13 = v15799;

    // 0x180185f65: mov rbx, r15
    rbx = v15799;

    // 0x180185f6c: mov r12, r13
    r12 = v15805;

    // 0x180185f7b: xor r12, rdi
    r12 = 0xfcf5b5687199eb9c;

    // 0x180185f82: or rsi, r8
    rsi = v15637;

    // 0x180185f99: shr r13, cl
    r13 = 0x18f2e14;

    // 0x180185fa3: xor r15, rdi
    r15 = 0xfcf5b5687199eb9c;

    // 0x180185fbe: mov rbx, qword ptr [rcx + rax]
    rbx = 0x0;

    // 0x180185ff6: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef80;

    // 0x18000fb79: mov r11, rdx
    r11 = v15962;

    // 0x18000fb7c: mov r9, rcx
    r9 = v15926;

    // 0x18000fb89: mov rdx, r8
    rdx = v15979;

    // 0x18000fb90: mov r10, rdx
    r10 = v16058;

    // 0x18000fb97: mov rcx, rdx
    rcx = v16058;

    // 0x18000fbc3: xor rcx, rax
    rcx = 0x1;

    // 0x18000fbde: xor r8, rax
    r8 = 0x3;

    // 0x18000fbf9: xor rsi, rax
    rsi = 0x2;

    // 0x18000fbfc: mov r10, rcx
    r10 = v16113;

    // 0x18000fc04: mov rax, r10
    rax = v16150;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee7f = t244;
    *(uint8_t*)0x7fff001fee7e = t245;
    *(uint8_t*)0x7fff001fee7d = t246;
    *(uint8_t*)0x7fff001fee7c = t247;
    *(uint8_t*)0x7fff001fee7b = t248;
    *(uint8_t*)0x7fff001fee7a = t249;
    *(uint8_t*)0x7fff001fee79 = t250;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001feebf = t258;
    *(uint8_t*)0x7fff001feebe = t259;
    *(uint8_t*)0x7fff001feebd = t260;
    *(uint8_t*)0x7fff001feebc = t261;
    *(uint8_t*)0x7fff001feebb = t262;
    *(uint8_t*)0x7fff001feeba = t263;
    *(uint8_t*)0x7fff001feeb9 = t264;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t265;
    *(uint8_t*)0x7fff001feec6 = t266;
    *(uint8_t*)0x7fff001feec5 = t267;
    *(uint8_t*)0x7fff001feec4 = t268;
    *(uint8_t*)0x7fff001feec3 = t269;
    *(uint8_t*)0x7fff001feec2 = t270;
    *(uint8_t*)0x7fff001feec1 = t271;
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
    *(uint8_t*)0x7fff001feee7 = t272;
    *(uint8_t*)0x7fff001feee6 = t273;
    *(uint8_t*)0x7fff001feee5 = t274;
    *(uint8_t*)0x7fff001feee4 = t275;
    *(uint8_t*)0x7fff001feee3 = t276;
    *(uint8_t*)0x7fff001feee2 = t277;
    *(uint8_t*)0x7fff001feee1 = t278;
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
    *(uint8_t*)0x7fff001feeff = t279;
    *(uint8_t*)0x7fff001feefe = t280;
    *(uint8_t*)0x7fff001feefd = t281;
    *(uint8_t*)0x7fff001feefc = t282;
    *(uint8_t*)0x7fff001feefb = t283;
    *(uint8_t*)0x7fff001feefa = t284;
    *(uint8_t*)0x7fff001feef9 = t285;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t286;
    *(uint8_t*)0x7fff001fef0e = t287;
    *(uint8_t*)0x7fff001fef0d = t288;
    *(uint8_t*)0x7fff001fef0c = t289;
    *(uint8_t*)0x7fff001fef0b = t290;
    *(uint8_t*)0x7fff001fef0a = t291;
    *(uint8_t*)0x7fff001fef09 = t292;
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
    *(uint8_t*)0x7fff001fef37 = t293;
    *(uint8_t*)0x7fff001fef36 = t294;
    *(uint8_t*)0x7fff001fef35 = t295;
    *(uint8_t*)0x7fff001fef34 = t296;
    *(uint8_t*)0x7fff001fef33 = t297;
    *(uint8_t*)0x7fff001fef32 = t298;
    *(uint8_t*)0x7fff001fef31 = t299;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef7f = t307;
    *(uint8_t*)0x7fff001fef7e = t308;
    *(uint8_t*)0x7fff001fef7d = t309;
    *(uint8_t*)0x7fff001fef7c = t310;
    *(uint8_t*)0x7fff001fef7b = t311;
    *(uint8_t*)0x7fff001fef7a = t312;
    *(uint8_t*)0x7fff001fef79 = t313;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t314;
    *(uint8_t*)0x7fff001fefbe = t315;
    *(uint8_t*)0x7fff001fefbd = t316;
    *(uint8_t*)0x7fff001fefbc = t317;
    *(uint8_t*)0x7fff001fefbb = t318;
    *(uint8_t*)0x7fff001fefba = t319;
    *(uint8_t*)0x7fff001fefb9 = t320;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039bc29: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811a1767: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811a1772: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x1daf26ad5958a576d6f85aff8e768e9d;

    // 0x1811a1788: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1807f10fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t314;
    *(uint8_t*)0x7fff001fee36 = t315;
    *(uint8_t*)0x7fff001fee35 = t316;
    *(uint8_t*)0x7fff001fee34 = t317;
    *(uint8_t*)0x7fff001fee33 = t318;
    *(uint8_t*)0x7fff001fee32 = t319;
    *(uint8_t*)0x7fff001fee31 = t320;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807f110d: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t321;
    *(uint8_t*)0x7fff001fed4e = t322;
    *(uint8_t*)0x7fff001fed4d = t323;
    *(uint8_t*)0x7fff001fed4c = t324;
    *(uint8_t*)0x7fff001fed4b = t325;
    *(uint8_t*)0x7fff001fed4a = t326;
    *(uint8_t*)0x7fff001fed49 = t327;
    *(uint64_t*)0x7fff001fed48 = v2813;

    // 0x1807f111c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t328;
    *(uint8_t*)0x7fff001fedee = t329;
    *(uint8_t*)0x7fff001feded = t330;
    *(uint8_t*)0x7fff001fedec = t331;
    *(uint8_t*)0x7fff001fedeb = t332;
    *(uint8_t*)0x7fff001fedea = t333;
    *(uint8_t*)0x7fff001fede9 = t334;
    *(uint64_t*)0x7fff001fede8 = v2826;

    // 0x1807f113e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t335;
    *(uint8_t*)0x7fff001fede6 = t336;
    *(uint8_t*)0x7fff001fede5 = t337;
    *(uint8_t*)0x7fff001fede4 = t338;
    *(uint8_t*)0x7fff001fede3 = t339;
    *(uint8_t*)0x7fff001fede2 = t340;
    *(uint8_t*)0x7fff001fede1 = t341;
    *(uint64_t*)0x7fff001fede0 = v2845;

    // 0x1807f1156: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xec94a24777b407b9;

    // 0x1807f116a: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xec94a24777b407ba;

    // 0x1807f1181: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xe4bf4a31d4654502;

    // 0x1807f1187: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2924;

    // 0x1807f11a4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb2d3b79b66f5937a;

    // 0x1807f11a7: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2841;

    // 0x1807f11b1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2993;

    // 0x1807f12a2: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t342;
    *(uint8_t*)0x7fff001fee16 = t343;
    *(uint8_t*)0x7fff001fee15 = t344;
    *(uint8_t*)0x7fff001fee14 = t345;
    *(uint8_t*)0x7fff001fee13 = t346;
    *(uint8_t*)0x7fff001fee12 = t347;
    *(uint8_t*)0x7fff001fee11 = t348;
    *(uint64_t*)0x7fff001fee10 = v3268;

    // 0x1807f12b4: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t349;
    *(uint8_t*)0x7fff001fedf6 = t350;
    *(uint8_t*)0x7fff001fedf5 = t351;
    *(uint8_t*)0x7fff001fedf4 = t352;
    *(uint8_t*)0x7fff001fedf3 = t353;
    *(uint8_t*)0x7fff001fedf2 = t354;
    *(uint8_t*)0x7fff001fedf1 = t355;
    *(uint64_t*)0x7fff001fedf0 = v3283;

    // 0x1807f12c0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t356;
    *(uint8_t*)0x7fff001fed5e = t357;
    *(uint8_t*)0x7fff001fed5d = t358;
    *(uint8_t*)0x7fff001fed5c = t359;
    *(uint8_t*)0x7fff001fed5b = t360;
    *(uint8_t*)0x7fff001fed5a = t361;
    *(uint8_t*)0x7fff001fed59 = t362;
    *(uint64_t*)0x7fff001fed58 = v3298;

    // 0x1807f12da: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t363;
    *(uint8_t*)0x7fff001fed6e = t364;
    *(uint8_t*)0x7fff001fed6d = t365;
    *(uint8_t*)0x7fff001fed6c = t366;
    *(uint8_t*)0x7fff001fed6b = t367;
    *(uint8_t*)0x7fff001fed6a = t368;
    *(uint8_t*)0x7fff001fed69 = t369;
    *(uint64_t*)0x7fff001fed68 = v3317;

    // 0x1807f12e9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t370;
    *(uint8_t*)0x7fff001fedfe = t371;
    *(uint8_t*)0x7fff001fedfd = t372;
    *(uint8_t*)0x7fff001fedfc = t373;
    *(uint8_t*)0x7fff001fedfb = t374;
    *(uint8_t*)0x7fff001fedfa = t375;
    *(uint8_t*)0x7fff001fedf9 = t376;
    *(uint64_t*)0x7fff001fedf8 = v3338;

    // 0x1807f12f3: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3359;

    // 0x1807f131f: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v3052;

    // 0x1807f1352: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x24e2feebcb0a1543;

    // 0x1807f1355: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1807f1360: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3495;

    // 0x1807f1369: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3508;

    // 0x1807f1378: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t377;
    *(uint8_t*)0x7fff001fed56 = t378;
    *(uint8_t*)0x7fff001fed55 = t379;
    *(uint8_t*)0x7fff001fed54 = t380;
    *(uint8_t*)0x7fff001fed53 = t381;
    *(uint8_t*)0x7fff001fed52 = t382;
    *(uint8_t*)0x7fff001fed51 = t383;
    *(uint64_t*)0x7fff001fed50 = v3521;

    // 0x1807f1387: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t384;
    *(uint8_t*)0x7fff001fee06 = t385;
    *(uint8_t*)0x7fff001fee05 = t386;
    *(uint8_t*)0x7fff001fee04 = t387;
    *(uint8_t*)0x7fff001fee03 = t388;
    *(uint8_t*)0x7fff001fee02 = t389;
    *(uint8_t*)0x7fff001fee01 = t390;
    *(uint64_t*)0x7fff001fee00 = v3534;

    // 0x1807f1393: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t391;
    *(uint8_t*)0x7fff001fed46 = t392;
    *(uint8_t*)0x7fff001fed45 = t393;
    *(uint8_t*)0x7fff001fed44 = t394;
    *(uint8_t*)0x7fff001fed43 = t395;
    *(uint8_t*)0x7fff001fed42 = t396;
    *(uint8_t*)0x7fff001fed41 = t397;
    *(uint64_t*)0x7fff001fed40 = v3547;

    // 0x1807f13a2: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3560;

    // 0x1807f13b1: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3573;

    // 0x1807f13c0: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3586;

    // 0x1807f13d5: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3605;

    // 0x1807f1444: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3734;

    // 0x1807f148a: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3814;

    // 0x1807f14d0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3894;

    // 0x1807f14f1: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3937;

    // 0x1807f1635: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4304;

    // 0x1807f1643: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v4335;

    // 0x1807f172c: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4603;

    // 0x1807f1744: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v4437;

    // 0x1807f177d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3d2b6f489e35de4f;

    // 0x1807f1791: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4721;

    // 0x1807f17c4: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v4792;

    // 0x1807f18b7: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5071;

    // 0x1807f1903: cmp r10, rax
    *(bytes<0>*)<sym> = t398;

    // 0x1807f193e: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t399;
    *(uint8_t*)0x7fff001fee06 = t400;
    *(uint8_t*)0x7fff001fee05 = t401;
    *(uint8_t*)0x7fff001fee04 = t402;
    *(uint8_t*)0x7fff001fee03 = t403;
    *(uint8_t*)0x7fff001fee02 = t404;
    *(uint8_t*)0x7fff001fee01 = t405;
    *(uint64_t*)0x7fff001fee00 = v5241;

    // 0x1807f1979: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v5223;

    // 0x1807f1983: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5346;

    // 0x1807f19e6: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v5450;

    // 0x1807f1a01: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v5490;

    // 0x1807f1a9b: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v5684;

    // 0x1807f1a9f: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t406;
    *(uint8_t*)0x7fff001fee7e = t407;
    *(uint8_t*)0x7fff001fee7d = t408;
    *(uint8_t*)0x7fff001fee7c = t409;
    *(uint8_t*)0x7fff001fee7b = t410;
    *(uint8_t*)0x7fff001fee7a = t411;
    *(uint8_t*)0x7fff001fee79 = t412;
    *(uint64_t*)0x7fff001fee78 = v5501;

    // 0x1807f1aa4: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t413;
    *(uint8_t*)0x7fff001feebe = t414;
    *(uint8_t*)0x7fff001feebd = t415;
    *(uint8_t*)0x7fff001feebc = t416;
    *(uint8_t*)0x7fff001feebb = t417;
    *(uint8_t*)0x7fff001feeba = t418;
    *(uint8_t*)0x7fff001feeb9 = t419;
    *(uint64_t*)0x7fff001feeb8 = v5667;

    // 0x1807f1aa9: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t420;
    *(uint8_t*)0x7fff001feec6 = t421;
    *(uint8_t*)0x7fff001feec5 = t422;
    *(uint8_t*)0x7fff001feec4 = t423;
    *(uint8_t*)0x7fff001feec3 = t424;
    *(uint8_t*)0x7fff001feec2 = t425;
    *(uint8_t*)0x7fff001feec1 = t426;
    *(uint64_t*)0x7fff001feec0 = v5648;

    // 0x1807f1add: mov qword ptr [r12 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t427;
    *(uint8_t*)0x7fff001feee6 = t428;
    *(uint8_t*)0x7fff001feee5 = t429;
    *(uint8_t*)0x7fff001feee4 = t430;
    *(uint8_t*)0x7fff001feee3 = t431;
    *(uint8_t*)0x7fff001feee2 = t432;
    *(uint8_t*)0x7fff001feee1 = t433;
    *(uint64_t*)0x7fff001feee0 = v5779;

    // 0x1807f1af3: mov qword ptr [r12 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t434;
    *(uint8_t*)0x7fff001feefe = t435;
    *(uint8_t*)0x7fff001feefd = t436;
    *(uint8_t*)0x7fff001feefc = t437;
    *(uint8_t*)0x7fff001feefb = t438;
    *(uint8_t*)0x7fff001feefa = t439;
    *(uint8_t*)0x7fff001feef9 = t440;
    *(uint64_t*)0x7fff001feef8 = v5813;

    // 0x1807f1b8b: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t441;
    *(uint8_t*)0x7fff001fef0e = t442;
    *(uint8_t*)0x7fff001fef0d = t443;
    *(uint8_t*)0x7fff001fef0c = t444;
    *(uint8_t*)0x7fff001fef0b = t445;
    *(uint8_t*)0x7fff001fef0a = t446;
    *(uint8_t*)0x7fff001fef09 = t447;
    *(uint64_t*)0x7fff001fef08 = v5984;

    // 0x1807f1bab: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t448;
    *(uint8_t*)0x7fff001fef36 = t449;
    *(uint8_t*)0x7fff001fef35 = t450;
    *(uint8_t*)0x7fff001fef34 = t451;
    *(uint8_t*)0x7fff001fef33 = t452;
    *(uint8_t*)0x7fff001fef32 = t453;
    *(uint8_t*)0x7fff001fef31 = t454;
    *(uint64_t*)0x7fff001fef30 = v6022;

    // 0x1807f1bd6: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t455;
    *(uint8_t*)0x7fff001fef7e = t456;
    *(uint8_t*)0x7fff001fef7d = t457;
    *(uint8_t*)0x7fff001fef7c = t458;
    *(uint8_t*)0x7fff001fef7b = t459;
    *(uint8_t*)0x7fff001fef7a = t460;
    *(uint8_t*)0x7fff001fef79 = t461;
    *(uint64_t*)0x7fff001fef78 = v6057;

    // 0x1807f1c39: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6130;

    // 0x1807f1c4f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6151;

    // 0x1807f1c79: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6184;

    // 0x1807f1c91: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6217;

    // 0x1807f1ce5: mov qword ptr [r9 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v6303;

    // 0x1807f1d41: mov qword ptr [r9 + 0x190], r14
    *(uint64_t*)0x7fff001fefd0 = v6409;

    // 0x1807f1dde: mov qword ptr [r9 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6618;

    // 0x1807f1e38: mov qword ptr [r9 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v6731;

    // 0x1807f1e9c: mov qword ptr [r10 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6848;

    // 0x1807f1ec5: mov qword ptr [r10 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v6879;

    // 0x1807411b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t462;
    *(uint8_t*)0x7fff001fee36 = t463;
    *(uint8_t*)0x7fff001fee35 = t464;
    *(uint8_t*)0x7fff001fee34 = t465;
    *(uint8_t*)0x7fff001fee33 = t466;
    *(uint8_t*)0x7fff001fee32 = t467;
    *(uint8_t*)0x7fff001fee31 = t468;
    *(uint64_t*)0x7fff001fee30 = v7089;

    // 0x1807411d6: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8ec7e27b04a30123;

    // 0x1807411d9: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1807411e9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8ec7e27b04a30124;

    // 0x1807411ec: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x50;
    *(uint8_t*)0x7fff001feda6 = 0x7b;
    *(uint8_t*)0x7fff001feda5 = 0x9;
    *(uint8_t*)0x7fff001feda4 = 0xab;
    *(uint8_t*)0x7fff001feda3 = 0x61;
    *(uint8_t*)0x7fff001feda2 = 0xb1;
    *(uint8_t*)0x7fff001feda1 = 0x2a;
    *(uint64_t*)0x7fff001feda0 = v7116;

    // 0x180741212: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t469;
    *(uint8_t*)0x7fff001fedf6 = t470;
    *(uint8_t*)0x7fff001fedf5 = t471;
    *(uint8_t*)0x7fff001fedf4 = t472;
    *(uint8_t*)0x7fff001fedf3 = t473;
    *(uint8_t*)0x7fff001fedf2 = t474;
    *(uint8_t*)0x7fff001fedf1 = t475;
    *(uint64_t*)0x7fff001fedf0 = v7170;

    // 0x180741227: cmp rax, r8
    *(bytes<0>*)<sym> = t476;

    // 0x18074122a: mov ecx, edi
    *(bytes<0>*)<sym> = t477;

    // 0x18074122f: adc ecx, 0
    *(bytes<0>*)<sym> = t478;

    // 0x18074126d: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v6909;

    // 0x18074127f: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t479;
    *(uint8_t*)0x7fff001fec96 = t480;
    *(uint8_t*)0x7fff001fec95 = t481;
    *(uint8_t*)0x7fff001fec94 = t482;
    *(uint8_t*)0x7fff001fec93 = t483;
    *(uint8_t*)0x7fff001fec92 = t484;
    *(uint8_t*)0x7fff001fec91 = t485;
    *(uint64_t*)0x7fff001fec90 = v7311;

    // 0x18074128a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xac;
    *(uint8_t*)0x7fff001fed3e = 0x45;
    *(uint8_t*)0x7fff001fed3d = 0x1d;
    *(uint8_t*)0x7fff001fed3c = 0xac;
    *(uint8_t*)0x7fff001fed3b = 0x53;
    *(uint8_t*)0x7fff001fed3a = 0x7b;
    *(uint8_t*)0x7fff001fed39 = 0xc5;
    *(uint64_t*)0x7fff001fed38 = v7330;

    // 0x180741296: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t486;
    *(uint8_t*)0x7fff001fecde = t487;
    *(uint8_t*)0x7fff001fecdd = t488;
    *(uint8_t*)0x7fff001fecdc = t489;
    *(uint8_t*)0x7fff001fecdb = t490;
    *(uint8_t*)0x7fff001fecda = t491;
    *(uint8_t*)0x7fff001fecd9 = t492;
    *(uint64_t*)0x7fff001fecd8 = v7343;

    // 0x1807412a2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t493;
    *(uint8_t*)0x7fff001fed56 = t494;
    *(uint8_t*)0x7fff001fed55 = t495;
    *(uint8_t*)0x7fff001fed54 = t496;
    *(uint8_t*)0x7fff001fed53 = t497;
    *(uint8_t*)0x7fff001fed52 = t498;
    *(uint8_t*)0x7fff001fed51 = t499;
    *(uint64_t*)0x7fff001fed50 = v7356;

    // 0x1807412ae: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x7f;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xb6;
    *(uint64_t*)0x7fff001fec88 = v7369;

    // 0x1807412ba: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t500;
    *(uint8_t*)0x7fff001fed4e = t501;
    *(uint8_t*)0x7fff001fed4d = t502;
    *(uint8_t*)0x7fff001fed4c = t503;
    *(uint8_t*)0x7fff001fed4b = t504;
    *(uint8_t*)0x7fff001fed4a = t505;
    *(uint8_t*)0x7fff001fed49 = t506;
    *(uint64_t*)0x7fff001fed48 = v7382;

    // 0x1807412c9: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t507;
    *(uint8_t*)0x7fff001fecce = t508;
    *(uint8_t*)0x7fff001feccd = t509;
    *(uint8_t*)0x7fff001feccc = t510;
    *(uint8_t*)0x7fff001feccb = t511;
    *(uint8_t*)0x7fff001fecca = t512;
    *(uint8_t*)0x7fff001fecc9 = t513;
    *(uint64_t*)0x7fff001fecc8 = v7395;

    // 0x1807412d8: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t514;
    *(uint8_t*)0x7fff001fecc6 = t515;
    *(uint8_t*)0x7fff001fecc5 = t516;
    *(uint8_t*)0x7fff001fecc4 = t517;
    *(uint8_t*)0x7fff001fecc3 = t518;
    *(uint8_t*)0x7fff001fecc2 = t519;
    *(uint8_t*)0x7fff001fecc1 = t520;
    *(uint64_t*)0x7fff001fecc0 = v7408;

    // 0x1807412e7: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7421;

    // 0x1807412f3: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t521;
    *(uint8_t*)0x7fff001fecb6 = t522;
    *(uint8_t*)0x7fff001fecb5 = t523;
    *(uint8_t*)0x7fff001fecb4 = t524;
    *(uint8_t*)0x7fff001fecb3 = t525;
    *(uint8_t*)0x7fff001fecb2 = t526;
    *(uint8_t*)0x7fff001fecb1 = t527;
    *(uint64_t*)0x7fff001fecb0 = v7434;

    // 0x180741302: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t528;
    *(uint8_t*)0x7fff001fecae = t529;
    *(uint8_t*)0x7fff001fecad = t530;
    *(uint8_t*)0x7fff001fecac = t531;
    *(uint8_t*)0x7fff001fecab = t532;
    *(uint8_t*)0x7fff001fecaa = t533;
    *(uint8_t*)0x7fff001feca9 = t534;
    *(uint64_t*)0x7fff001feca8 = v7447;

    // 0x180741311: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v7460;

    // 0x180741320: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t535;
    *(uint8_t*)0x7fff001fec9e = t536;
    *(uint8_t*)0x7fff001fec9d = t537;
    *(uint8_t*)0x7fff001fec9c = t538;
    *(uint8_t*)0x7fff001fec9b = t539;
    *(uint8_t*)0x7fff001fec9a = t540;
    *(uint8_t*)0x7fff001fec99 = t541;
    *(uint64_t*)0x7fff001fec98 = v7473;

    // 0x18074132f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7486;

    // 0x18074133a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x66;
    *(uint8_t*)0x7fff001fed7e = 0xbc;
    *(uint8_t*)0x7fff001fed7d = 0x3;
    *(uint8_t*)0x7fff001fed7c = 0xb5;
    *(uint8_t*)0x7fff001fed7b = 0xe4;
    *(uint8_t*)0x7fff001fed7a = 0x30;
    *(uint8_t*)0x7fff001fed79 = 0x3f;
    *(uint64_t*)0x7fff001fed78 = v7499;

    // 0x180741347: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7514;

    // 0x180741352: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v7534;

    // 0x180741360: cmp r9, 0x20
    *(bytes<0>*)<sym> = 0x1b5e4303f81;

    // 0x18074138a: cmp r10, rdx
    *(bytes<0>*)<sym> = t542;

    // 0x18074138d: mov edx, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x18074138f: adc edx, 0
    *(bytes<0>*)<sym> = t544;

    // 0x1807413aa: cmp rdx, 0x58
    *(bytes<0>*)<sym> = t545;

    // 0x1807413ae: mov r11d, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x1807413b4: adc r11d, 0
    *(bytes<0>*)<sym> = t546;

    // 0x1807413d5: cmp r11, rbx
    *(bytes<0>*)<sym> = t547;

    // 0x1807413d8: mov ebx, r13d
    *(bytes<0>*)<sym> = t548;

    // 0x1807413db: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t549;
    *(uint8_t*)0x7fff001fedfe = t550;
    *(uint8_t*)0x7fff001fedfd = t551;
    *(uint8_t*)0x7fff001fedfc = t552;
    *(uint8_t*)0x7fff001fedfb = t553;
    *(uint8_t*)0x7fff001fedfa = t554;
    *(uint8_t*)0x7fff001fedf9 = t555;
    *(uint64_t*)0x7fff001fedf8 = v7690;

    // 0x1807413df: adc ebx, 0
    *(bytes<0>*)<sym> = t556;

    // 0x1807413f0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7602;

    // 0x1807413fe: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t557;
    *(uint8_t*)0x7fff001fed5e = t558;
    *(uint8_t*)0x7fff001fed5d = t559;
    *(uint8_t*)0x7fff001fed5c = t560;
    *(uint8_t*)0x7fff001fed5b = t561;
    *(uint8_t*)0x7fff001fed5a = t562;
    *(uint8_t*)0x7fff001fed59 = t563;
    *(uint64_t*)0x7fff001fed58 = v7670;

    // 0x180741408: cmp rbx, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t564;

    // 0x18074140c: mov esi, r13d
    *(bytes<0>*)<sym> = t548;

    // 0x18074140f: adc esi, 0
    *(bytes<0>*)<sym> = t565;

    // 0x18074141c: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t566;
    *(uint8_t*)0x7fff001fed46 = t567;
    *(uint8_t*)0x7fff001fed45 = t568;
    *(uint8_t*)0x7fff001fed44 = t569;
    *(uint8_t*)0x7fff001fed43 = t570;
    *(uint8_t*)0x7fff001fed42 = t571;
    *(uint8_t*)0x7fff001fed41 = t572;
    *(uint64_t*)0x7fff001fed40 = v7859;

    // 0x180741433: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t573;
    *(uint8_t*)0x7fff001fecbe = t574;
    *(uint8_t*)0x7fff001fecbd = t575;
    *(uint8_t*)0x7fff001fecbc = t576;
    *(uint8_t*)0x7fff001fecbb = t577;
    *(uint8_t*)0x7fff001fecba = t578;
    *(uint8_t*)0x7fff001fecb9 = t579;
    *(uint64_t*)0x7fff001fecb8 = v7889;

    // 0x18074144b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7910;

    // 0x180741462: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t580;
    *(uint8_t*)0x7fff001fee0e = t581;
    *(uint8_t*)0x7fff001fee0d = t582;
    *(uint8_t*)0x7fff001fee0c = t583;
    *(uint8_t*)0x7fff001fee0b = t584;
    *(uint8_t*)0x7fff001fee0a = t585;
    *(uint8_t*)0x7fff001fee09 = t586;
    *(uint64_t*)0x7fff001fee08 = v7938;

    // 0x18074146e: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v7961;

    // 0x18074151f: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v8090;

    // 0x180741571: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074157e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8276;

    // 0x180741590: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t587;
    *(uint8_t*)0x7fff001fedbe = t588;
    *(uint8_t*)0x7fff001fedbd = t589;
    *(uint8_t*)0x7fff001fedbc = t590;
    *(uint8_t*)0x7fff001fedbb = t591;
    *(uint8_t*)0x7fff001fedba = t592;
    *(uint8_t*)0x7fff001fedb9 = t593;
    *(uint64_t*)0x7fff001fedb8 = v8304;

    // 0x1807415ac: cmp rcx, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x28;

    // 0x1807415c4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8357;

    // 0x1807415e5: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v7974;

    // 0x18074163e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8533;

    // 0x180741642: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x66;
    *(uint8_t*)0x7fff001fecd6 = 0xbc;
    *(uint8_t*)0x7fff001fecd5 = 0x3;
    *(uint8_t*)0x7fff001fecd4 = 0xb5;
    *(uint8_t*)0x7fff001fecd3 = 0xe4;
    *(uint8_t*)0x7fff001fecd2 = 0x30;
    *(uint8_t*)0x7fff001fecd1 = 0x3f;
    *(uint64_t*)0x7fff001fecd0 = v7976;

    // 0x180741650: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8565;

    // 0x180741654: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x66;
    *(uint8_t*)0x7fff001fed86 = 0xbc;
    *(uint8_t*)0x7fff001fed85 = 0x3;
    *(uint8_t*)0x7fff001fed84 = 0xb5;
    *(uint8_t*)0x7fff001fed83 = 0xe4;
    *(uint8_t*)0x7fff001fed82 = 0x30;
    *(uint8_t*)0x7fff001fed81 = 0x3f;
    *(uint64_t*)0x7fff001fed80 = v7959;

    // 0x180741662: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x33;
    *(uint8_t*)0x7fff001fedd9 = 0x5e;
    *(uint64_t*)0x7fff001fedd8 = v8596;

    // 0x180741670: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8618;

    // 0x18074167a: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v8638;

    // 0x180741687: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x1;
    *(uint8_t*)0x7fff001fecec = 0xb5;
    *(uint8_t*)0x7fff001feceb = 0xe4;
    *(uint8_t*)0x7fff001fecea = 0x30;
    *(uint8_t*)0x7fff001fece9 = 0x3f;
    *(uint64_t*)0x7fff001fece8 = v8658;

    // 0x180741698: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7990;

    // 0x1807416a7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xffffffa87fb00000;

    // 0x180741701: cmp r8, r13
    *(bytes<0>*)<sym> = 0xaf21800000;

    // 0x180741724: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x1;
    *(uint8_t*)0x7fff001fecf2 = 0x9a;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v8896;

    // 0x18074173c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180741750: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x35;
    *(uint8_t*)0x7fff001fecfe = 0xe0;
    *(uint8_t*)0x7fff001fecfd = 0x1d;
    *(uint8_t*)0x7fff001fecfc = 0xaf;
    *(uint8_t*)0x7fff001fecfb = 0x21;
    *(uint8_t*)0x7fff001fecfa = 0x81;
    *(uint8_t*)0x7fff001fecf9 = 0xfc;
    *(uint64_t*)0x7fff001fecf8 = v8965;

    // 0x180741760: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x50de7e03f8;

    // 0x180741767: cmp rbx, qword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0xffffffb5e4303f81;

    // 0x18074177a: cmp r14, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180741789: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xffffff6bc8607f02;

    // 0x1807417a9: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xffffffffffff8009;

    // 0x1807417c8: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x9;

    // 0x1807418f5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9535;

    // 0x18074193b: cmp rcx, rax
    *(bytes<0>*)<sym> = t594;

    // 0x180741942: adc esi, 0
    *(bytes<0>*)<sym> = t595;

    // 0x18074196e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9698;

    // 0x180741982: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1807419a3: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1807419ae: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807419d2: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807419db: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180741a04: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v9890;

    // 0x180741a0b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9908;

    // 0x180741a28: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9927;

    // 0x180741a31: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180741a47: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180741a59: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9750;

    // 0x180741a6f: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1000;

    // 0x180741a79: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180741a8c: cmp dword ptr [rbp - 0x38], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180741a92: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180741aa4: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180741acf: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10242;

    // 0x180741adf: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10261;

    // 0x180741ae6: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180741b02: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10315;

    // 0x180741b14: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180741b19: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180741b2a: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180741b87: mov dword ptr [rbp - 0xc8], r12d
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180741c72: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x52;

    // 0x180741c7f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10845;

    // 0x180741c92: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10867;

    // 0x180741cae: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x1b5e4303f81;

    // 0x180741dad: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x66;
    *(uint8_t*)0x7fff001fed9e = 0xbc;
    *(uint8_t*)0x7fff001fed9d = 0x3;
    *(uint8_t*)0x7fff001fed9c = 0xb5;
    *(uint8_t*)0x7fff001fed9b = 0xe4;
    *(uint8_t*)0x7fff001fed9a = 0x30;
    *(uint8_t*)0x7fff001fed99 = 0x3f;
    *(uint64_t*)0x7fff001fed98 = v10972;

    // 0x180741dec: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180741e02: mov qword ptr [rbx + r8], r9
    *(uint64_t*)0x7fff001fed70 = v11309;

    // 0x180741e06: cmp rdi, rsi
    *(bytes<0>*)<sym> = v11282;

    // 0x180741e9a: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11538;

    // 0x180741ea5: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11553;

    // 0x180741eb9: cmp rax, 1
    *(bytes<0>*)<sym> = 0x1b5e4303f81;

    // 0x180741efa: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x66;
    *(uint8_t*)0x7fff001fedb6 = 0xbc;
    *(uint8_t*)0x7fff001fedb5 = 0x3;
    *(uint8_t*)0x7fff001fedb4 = 0xb5;
    *(uint8_t*)0x7fff001fedb3 = 0xe4;
    *(uint8_t*)0x7fff001fedb2 = 0x30;
    *(uint8_t*)0x7fff001fedb1 = 0x3f;
    *(uint64_t*)0x7fff001fedb0 = v11653;

    // 0x180741fb2: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x73;
    *(uint8_t*)0x7fff001fed26 = 0xfd;
    *(uint8_t*)0x7fff001fed25 = 0xef;
    *(uint8_t*)0x7fff001fed24 = 0x7a;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0xf3;
    *(uint8_t*)0x7fff001fed21 = 0xf7;
    *(uint64_t*)0x7fff001fed20 = v11869;

    // 0x18074200a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v11980;

    // 0x18074204b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12067;

    // 0x180742056: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x29;
    *(uint8_t*)0x7fff001fed36 = 0x12;
    *(uint8_t*)0x7fff001fed35 = 0x1c;
    *(uint8_t*)0x7fff001fed34 = 0xa0;
    *(uint8_t*)0x7fff001fed33 = 0x89;
    *(uint8_t*)0x7fff001fed32 = 0xe3;
    *(uint8_t*)0x7fff001fed31 = 0x8c;
    *(uint64_t*)0x7fff001fed30 = v12080;

    // 0x180742079: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12119;

    // 0x180742086: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12146;

    // 0x180742090: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12159;

    // 0x1807421b3: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12493;

    // 0x1807421d7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12532;

    // 0x180742251: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xef;
    *(uint8_t*)0x7fff001fee16 = 0xb1;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0x53;
    *(uint8_t*)0x7fff001fee13 = 0x74;
    *(uint8_t*)0x7fff001fee12 = 0xe6;
    *(uint8_t*)0x7fff001fee11 = 0xb9;
    *(uint64_t*)0x7fff001fee10 = v12700;

    // 0x18074228b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12778;

    // 0x18074229e: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12587;

    // 0x1807422ac: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12839;

    // 0x1807422e1: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807422e9: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180742312: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180742341: cmp qword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = v11869;

    // 0x180742353: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13090;

    // 0x18074238e: cmp dword ptr [rbp - 0xc4], edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18074239a: cmp edi, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1807423b9: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807423ce: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074242c: cmp r8, qword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = 0xffffffaf2181fc08;

    // 0x180742450: mov qword ptr [r14 + rbx], r10
    *(uint8_t*)0x7fff001fed77 = 0x66;
    *(uint8_t*)0x7fff001fed76 = 0xbc;
    *(uint8_t*)0x7fff001fed75 = 0x3;
    *(uint8_t*)0x7fff001fed74 = 0xb5;
    *(uint8_t*)0x7fff001fed73 = 0xe4;
    *(uint8_t*)0x7fff001fed72 = 0x30;
    *(uint8_t*)0x7fff001fed71 = 0x3f;
    *(uint64_t*)0x7fff001fed70 = v13455;

    // 0x18074254d: lea ecx, [rbx + r8]
    *(bytes<0>*)<sym> = t596;

    // 0x180742551: and ecx, eax
    *(bytes<0>*)<sym> = t597;

    // 0x180742578: cmp r10d, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x18074257e: add r9d, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x180742581: add r14d, r9d
    *(bytes<0>*)<sym> = t600;

    // 0x180742599: and r10d, r11d
    *(bytes<0>*)<sym> = t601;

    // 0x18074259c: cmp r15d, r10d
    *(bytes<0>*)<sym> = t602;

    // 0x1807425aa: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = 0xef;
    *(uint8_t*)0x7fff001fee46 = 0xb1;
    *(uint8_t*)0x7fff001fee45 = 0xff;
    *(uint8_t*)0x7fff001fee44 = 0x53;
    *(uint8_t*)0x7fff001fee43 = 0x74;
    *(uint8_t*)0x7fff001fee42 = 0xe6;
    *(uint8_t*)0x7fff001fee41 = 0xb9;
    *(uint64_t*)0x7fff001fee40 = v13905;

    // 0x1807425ad: mov qword ptr [r14 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t603;
    *(uint8_t*)0x7fff001fee4e = t604;
    *(uint8_t*)0x7fff001fee4d = t605;
    *(uint8_t*)0x7fff001fee4c = t606;
    *(uint8_t*)0x7fff001fee4b = t607;
    *(uint8_t*)0x7fff001fee4a = t608;
    *(uint8_t*)0x7fff001fee49 = t609;
    *(uint64_t*)0x7fff001fee48 = v12831;

    // 0x1807425b1: mov qword ptr [r14 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t610;
    *(uint8_t*)0x7fff001fee7e = t611;
    *(uint8_t*)0x7fff001fee7d = t612;
    *(uint8_t*)0x7fff001fee7c = t613;
    *(uint8_t*)0x7fff001fee7b = t614;
    *(uint8_t*)0x7fff001fee7a = t615;
    *(uint8_t*)0x7fff001fee79 = t616;
    *(uint64_t*)0x7fff001fee78 = v13590;

    // 0x1807425b9: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t617;

    // 0x1807425cd: movzx edi, bl
    *(bytes<0>*)<sym> = t618;
    *(bytes<0>*)<sym> = t619;

    // 0x180742625: mov qword ptr [r14 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t620;
    *(uint8_t*)0x7fff001feebe = t621;
    *(uint8_t*)0x7fff001feebd = t622;
    *(uint8_t*)0x7fff001feebc = t623;
    *(uint8_t*)0x7fff001feebb = t624;
    *(uint8_t*)0x7fff001feeba = t625;
    *(uint8_t*)0x7fff001feeb9 = t626;
    *(uint64_t*)0x7fff001feeb8 = v14098;

    // 0x180742639: cmp r15d, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x180742655: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180742767: mov qword ptr [r14 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x93;
    *(uint8_t*)0x7fff001feec6 = 0x23;
    *(uint8_t*)0x7fff001feec5 = 0x8c;
    *(uint8_t*)0x7fff001feec4 = 0xe1;
    *(uint8_t*)0x7fff001feec3 = 0x35;
    *(uint8_t*)0x7fff001feec2 = 0x90;
    *(uint8_t*)0x7fff001feec1 = 0x77;
    *(uint64_t*)0x7fff001feec0 = v14559;

    // 0x1807427bb: mov qword ptr [r14 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t627;
    *(uint8_t*)0x7fff001feefe = t628;
    *(uint8_t*)0x7fff001feefd = t629;
    *(uint8_t*)0x7fff001feefc = t630;
    *(uint8_t*)0x7fff001feefb = t631;
    *(uint8_t*)0x7fff001feefa = t632;
    *(uint8_t*)0x7fff001feef9 = t633;
    *(uint64_t*)0x7fff001feef8 = v14603;

    // 0x180742838: mov qword ptr [r14 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v14822;

    // 0x18074287c: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t634;
    *(uint8_t*)0x7fff001fef36 = t635;
    *(uint8_t*)0x7fff001fef35 = t636;
    *(uint8_t*)0x7fff001fef34 = t637;
    *(uint8_t*)0x7fff001fef33 = t638;
    *(uint8_t*)0x7fff001fef32 = t639;
    *(uint8_t*)0x7fff001fef31 = t640;
    *(uint64_t*)0x7fff001fef30 = v14911;

    // 0x1807428aa: mov qword ptr [r14 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v14958;

    // 0x1807428d1: mov qword ptr [r14 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t641;
    *(uint8_t*)0x7fff001fef66 = t642;
    *(uint8_t*)0x7fff001fef65 = t643;
    *(uint8_t*)0x7fff001fef64 = t644;
    *(uint8_t*)0x7fff001fef63 = t645;
    *(uint8_t*)0x7fff001fef62 = t646;
    *(uint8_t*)0x7fff001fef61 = t647;
    *(uint64_t*)0x7fff001fef60 = v15008;

    // 0x1807428fd: mov qword ptr [r14 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t648;
    *(uint8_t*)0x7fff001fef7e = t649;
    *(uint8_t*)0x7fff001fef7d = t650;
    *(uint8_t*)0x7fff001fef7c = t651;
    *(uint8_t*)0x7fff001fef7b = t652;
    *(uint8_t*)0x7fff001fef7a = t653;
    *(uint8_t*)0x7fff001fef79 = t654;
    *(uint64_t*)0x7fff001fef78 = v15066;

    // 0x180742937: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15151;

    // 0x18074294f: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v15172;

    // 0x180402cb5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x2c;
    *(uint64_t*)0x7fff001fee38 = 0x180402cba;

    // 0x180402cc2: call 0x18001bfc4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x2c;
    *(uint64_t*)0x7fff001feff8 = 0x180402cc7;

    // 0x18001bfc4: push r15
    *(uint8_t*)0x7fff001feff7 = t655;
    *(uint8_t*)0x7fff001feff6 = t656;
    *(uint8_t*)0x7fff001feff5 = t657;
    *(uint8_t*)0x7fff001feff4 = t658;
    *(uint8_t*)0x7fff001feff3 = t659;
    *(uint8_t*)0x7fff001feff2 = t660;
    *(uint8_t*)0x7fff001feff1 = t661;
    *(uint64_t*)0x7fff001feff0 = v15368;

    // 0x18001bfc6: push r14
    *(uint8_t*)0x7fff001fefef = t662;
    *(uint8_t*)0x7fff001fefee = t663;
    *(uint8_t*)0x7fff001fefed = t664;
    *(uint8_t*)0x7fff001fefec = t665;
    *(uint8_t*)0x7fff001fefeb = t666;
    *(uint8_t*)0x7fff001fefea = t667;
    *(uint8_t*)0x7fff001fefe9 = t668;
    *(uint64_t*)0x7fff001fefe8 = v15372;

    // 0x18001bfc8: push r13
    *(uint8_t*)0x7fff001fefe7 = t669;
    *(uint8_t*)0x7fff001fefe6 = t670;
    *(uint8_t*)0x7fff001fefe5 = t671;
    *(uint8_t*)0x7fff001fefe4 = t672;
    *(uint8_t*)0x7fff001fefe3 = t673;
    *(uint8_t*)0x7fff001fefe2 = t674;
    *(uint8_t*)0x7fff001fefe1 = t675;
    *(uint64_t*)0x7fff001fefe0 = v15392;

    // 0x18001bfca: push r12
    *(uint64_t*)0x7fff001fefd8 = v15382;

    // 0x18001bfcc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t676;
    *(uint8_t*)0x7fff001fefd6 = t677;
    *(uint8_t*)0x7fff001fefd5 = t678;
    *(uint8_t*)0x7fff001fefd4 = t679;
    *(uint8_t*)0x7fff001fefd3 = t680;
    *(uint8_t*)0x7fff001fefd2 = t681;
    *(uint8_t*)0x7fff001fefd1 = t682;
    *(uint64_t*)0x7fff001fefd0 = v15388;

    // 0x18001bfcd: push rdi
    *(uint8_t*)0x7fff001fefcf = t683;
    *(uint8_t*)0x7fff001fefce = t684;
    *(uint8_t*)0x7fff001fefcd = t685;
    *(uint8_t*)0x7fff001fefcc = t686;
    *(uint8_t*)0x7fff001fefcb = t687;
    *(uint8_t*)0x7fff001fefca = t688;
    *(uint8_t*)0x7fff001fefc9 = t689;
    *(uint64_t*)0x7fff001fefc8 = v15346;

    // 0x18001bfce: push rbx
    *(uint8_t*)0x7fff001fefc7 = t690;
    *(uint8_t*)0x7fff001fefc6 = t691;
    *(uint8_t*)0x7fff001fefc5 = t692;
    *(uint8_t*)0x7fff001fefc4 = t693;
    *(uint8_t*)0x7fff001fefc3 = t694;
    *(uint8_t*)0x7fff001fefc2 = t695;
    *(uint8_t*)0x7fff001fefc1 = t696;
    *(uint64_t*)0x7fff001fefc0 = v15380;

    // 0x18001c013: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18001c056: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180185f38: push r15
    *(uint8_t*)0x7fff001feff7 = t697;
    *(uint8_t*)0x7fff001feff6 = t698;
    *(uint8_t*)0x7fff001feff5 = t699;
    *(uint8_t*)0x7fff001feff4 = t700;
    *(uint8_t*)0x7fff001feff3 = t701;
    *(uint8_t*)0x7fff001feff2 = t702;
    *(uint8_t*)0x7fff001feff1 = t703;
    *(uint64_t*)0x7fff001feff0 = v15695;

    // 0x180185f3a: push r14
    *(uint8_t*)0x7fff001fefef = t704;
    *(uint8_t*)0x7fff001fefee = t705;
    *(uint8_t*)0x7fff001fefed = t706;
    *(uint8_t*)0x7fff001fefec = t707;
    *(uint8_t*)0x7fff001fefeb = t708;
    *(uint8_t*)0x7fff001fefea = t709;
    *(uint8_t*)0x7fff001fefe9 = t710;
    *(uint64_t*)0x7fff001fefe8 = v15692;

    // 0x180185f3c: push r13
    *(uint8_t*)0x7fff001fefe7 = t711;
    *(uint8_t*)0x7fff001fefe6 = t712;
    *(uint8_t*)0x7fff001fefe5 = t713;
    *(uint8_t*)0x7fff001fefe4 = t714;
    *(uint8_t*)0x7fff001fefe3 = t715;
    *(uint8_t*)0x7fff001fefe2 = t716;
    *(uint8_t*)0x7fff001fefe1 = t717;
    *(uint64_t*)0x7fff001fefe0 = v15689;

    // 0x180185f3e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v15686;

    // 0x180185f40: push rsi
    *(uint8_t*)0x7fff001fefd7 = t718;
    *(uint8_t*)0x7fff001fefd6 = t719;
    *(uint8_t*)0x7fff001fefd5 = t720;
    *(uint8_t*)0x7fff001fefd4 = t721;
    *(uint8_t*)0x7fff001fefd3 = t722;
    *(uint8_t*)0x7fff001fefd2 = t723;
    *(uint8_t*)0x7fff001fefd1 = t724;
    *(uint64_t*)0x7fff001fefd0 = v15683;

    // 0x180185f41: push rdi
    *(uint8_t*)0x7fff001fefcf = t725;
    *(uint8_t*)0x7fff001fefce = t726;
    *(uint8_t*)0x7fff001fefcd = t727;
    *(uint8_t*)0x7fff001fefcc = t728;
    *(uint8_t*)0x7fff001fefcb = t729;
    *(uint8_t*)0x7fff001fefca = t730;
    *(uint8_t*)0x7fff001fefc9 = t731;
    *(uint64_t*)0x7fff001fefc8 = v15680;

    // 0x180185f42: push rbx
    *(uint8_t*)0x7fff001fefc7 = t732;
    *(uint8_t*)0x7fff001fefc6 = t733;
    *(uint8_t*)0x7fff001fefc5 = t734;
    *(uint8_t*)0x7fff001fefc4 = t735;
    *(uint8_t*)0x7fff001fefc3 = t736;
    *(uint8_t*)0x7fff001fefc2 = t737;
    *(uint8_t*)0x7fff001fefc1 = t738;
    *(uint64_t*)0x7fff001fefc0 = v15677;

    // 0x18018604c: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x60;
    *(uint64_t*)0x7fff001fef98 = 0x18018604f;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v15857;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef8f = 0x81;
    *(uint8_t*)0x7fff001fef8e = 0xaf;
    *(uint8_t*)0x7fff001fef8d = 0x6d;
    *(uint8_t*)0x7fff001fef8c = 0xbf;
    *(uint8_t*)0x7fff001fef8b = 0x49;
    *(uint8_t*)0x7fff001fef8a = 0x21;
    *(uint8_t*)0x7fff001fef89 = 0x46;
    *(uint64_t*)0x7fff001fef88 = v15793;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v15908;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0x1;
```

# Devirtualized pseudocode — chain driver_1404376fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404376fe` |
| seed | `0xbdebd8ffb486fd8d` |
| insns_emulated | `3408` |
| expected_insns | `727` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a3e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 729 |
| raw mem_writes | 6212 |
| stmts after lifting | 1861 |
| constant-only writes before fold | 980 |
| constant-only writes after fold  | 980 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 442 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a40
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2818)
    t2 = zext<?>(v2821)
    t3 = (v2862 * v2822)
    t4 = concat(extract<63:8>(v2403), 0x0)
    t5 = (v2958 - v2877)
    t6 = (v2877 + v2998)
    t7 = (v3171 * v2822)
    t8 = (v3198 + v3206)
    t9 = (v3232 - v3218)
   t10 = (v3248 + v3240)
   t11 = (v3258 + v3218)
   t12 = (v3322 * v2822)
   t13 = (v3349 + v3357)
   t14 = (v3373 - v3369)
   t15 = (v3389 + v3381)
   t16 = (v3399 + v3369)
   t17 = (v3472 * v2822)
   t18 = (v3499 + v3507)
   t19 = (v3523 - v3519)
   t20 = (v3539 + v3531)
   t21 = (v3549 + v3519)
   t22 = concat(extract<63:8>(v2822), (extract<7:0>(v2821) & 0x1))
   t23 = zext<?>(v4523)
   t24 = (v4539 * v4524)
   t25 = (v4555 ^ v4551)
   t26 = (v4557 * v4551)
   t27 = (v4568 >> 0x3c)
   t28 = (v4577 >> 0x20)
   t29 = (v4579 >> (zext<64>(extract<7:0>(v4570)) & 0x3f))
   t30 = (v4595 - v4547)
   t31 = (v4586 ^ v4564)
   t32 = (v4611 * v4551)
   t33 = (v4624 ^ v4622)
   t34 = (v4626 * v4622)
   t35 = (v4637 >> 0x3c)
   t36 = (v4646 >> 0x20)
   t37 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
   t38 = (v4655 ^ v4633)
   t39 = (v4662 * v4622)
   t40 = (v4669 ^ v4618)
   t41 = (v4682 ^ v4680)
   t42 = (v4684 * v4680)
   t43 = (v4695 >> 0x3c)
   t44 = (v4704 >> 0x20)
   t45 = (v4706 >> (zext<64>(extract<7:0>(v4697)) & 0x3f))
   t46 = (v4720 ^ v4673)
   t47 = (v4713 ^ v4691)
   t48 = (v4729 * v4680)
   t49 = (v4736 ^ v4618)
   t50 = (v4747 ^ v4740)
   t51 = (v4749 | v4722)
   t52 = concat(extract<63:8>(v4788), ((v4793 == 1) ? 0x1 : 0x0))
   t53 = (v4799 ^ v4797)
   t54 = (v4803 * v4797)
   t55 = (v4814 >> 0x3c)
   t56 = (v4823 >> 0x20)
   t57 = (v4825 >> (zext<64>(extract<7:0>(v4816)) & 0x3f))
   t58 = concat(extract<63:8>(v4788), 0x0)
   t59 = (v4832 ^ v4810)
   t60 = (v4846 * v4797)
   t61 = (v4853 ^ v4618)
   t62 = concat(0x0, ((v4879 == 1) ? 0x1 : 0x0))
   t63 = (v4801 ^ v4883)
   t64 = (v4885 * v4883)
   t65 = (v4896 >> 0x3c)
   t66 = (v4905 >> 0x20)
   t67 = (v4907 >> (zext<64>(extract<7:0>(v4898)) & 0x3f))
   t68 = (v4914 ^ v4892)
   t69 = (v4932 * v4883)
   t70 = (v4939 ^ v4618)
   t71 = (v4961 - v4514)
   t72 = (v4963 - v4547)
   t73 = (v4987 + v4979)
   t74 = (v4997 + v4547)
   t75 = (v5021 + v5013)
   t76 = (v5202 * v5231)
   t77 = concat(extract<63:8>(v5206), 0x64)
   t78 = (v5283 - v5285)
   t79 = (v5287 * v5308)
   t80 = (v5326 + v5285)
   t81 = (v5362 & v5381)
   t82 = (v5408 >> 0x21)
   t83 = zext<?>(v5419)
   t84 = zext<?>(v5435)
   t85 = zext<?>(v5459)
   t86 = (v5460 << 0x21)
   t87 = zext<?>(v5499)
   t88 = zext<?>(v5509)
   t89 = (v5522 - v5492)
   t90 = zext<?>(v5560)
   t91 = zext<?>(v5563)
   t92 = zext<?>(v5571)
   t93 = (v5586 >> 0x17)
   t94 = zext<?>(v5595)
   t95 = zext<?>(v5598)
   t96 = zext<?>(v5615)
   t97 = zext<?>(v5618)
   t98 = concat(0x0, (((~(v5652) & ~(v5656)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v5670)
  t100 = zext<?>(v5686)
  t101 = zext<?>(v5695)
  t102 = (v5687 << 0x17)
  t103 = (v5351 >> 0x2e)
  t104 = zext<?>(v5733)
  t105 = concat(0x0, (((~(v5805) & ~(v5809)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v5854)
  t107 = zext<?>(v5863)
  t108 = concat(0x0, ((v5884 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v5888)
  t110 = zext<?>(v5896)
  t111 = zext<?>(v5904)
  t112 = zext<?>(v5913)
  t113 = zext<?>(v5930)
  t114 = (v5939 & v5710)
  t115 = (v5931 << 0x2e)
  t116 = (v5941 - v5492)
  t117 = (v5965 + v5948)
  t118 = (v5981 + v5995)
  t119 = (v5985 - v5995)
  t120 = (v6007 * v5231)
  t121 = (v6015 + v5999)
  t122 = (v6040 + v2794)
  t123 = (v6074 * v6048)
  t124 = (v6081 + v2990)
  t125 = (v6108 * v5308)
  t126 = (v6152 * v6160)
  t127 = (v6166 - v6162)
  t128 = (v6176 - v6174)
  t129 = (v6192 + v6184)
  t130 = (v6202 + v6162)
  t131 = (v6218 + v6210)
  t132 = (v6260 + v4943)
  t133 = (v6373 * v6160)
  t134 = (v6363 - v6381)
  t135 = (v6393 + v6385)
  t136 = (v6423 + v6381)
  t137 = (v6447 + v6439)
  t138 = (v6449 + v5087)
  t139 = (v6631 * v6629)
  t140 = (v6637 >> 0x20)
  t141 = (v6646 >> 0x3c)
  t142 = (v6639 >> (zext<64>(extract<7:0>(v6648)) & 0x3f))
  t143 = (v6655 ^ v6633)
  t144 = (v6664 * v6629)
  t145 = (v6671 ^ v6625)
  t146 = (v6627 << 0x30)
  t147 = (v6682 | v6521)
  t148 = (v6696 * v6675)
  t149 = -(v6698)
  t150 = (v6714 * v6675)
  t151 = (v6720 ^ v6625)
  t152 = (v6722 ^ v6716)
  t153 = (v6736 * v6675)
  t154 = (v6742 - v6738)
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2403)
  t219 = extract<55:48>(v2403)
  t220 = extract<47:40>(v2403)
  t221 = extract<39:32>(v2403)
  t222 = extract<31:24>(v2403)
  t223 = extract<23:16>(v2403)
  t224 = extract<15:8>(v2403)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = extract<63:56>(v2794)
  t240 = extract<55:48>(v2794)
  t241 = extract<47:40>(v2794)
  t242 = extract<39:32>(v2794)
  t243 = extract<31:24>(v2794)
  t244 = extract<23:16>(v2794)
  t245 = extract<15:8>(v2794)
  t246 = extract<31:0>(v2794)
  t247 = (v2818 >> 0x1f)
  t248 = extract<63:56>(v3051)
  t249 = extract<55:48>(v3051)
  t250 = extract<47:40>(v3051)
  t251 = extract<39:32>(v3051)
  t252 = extract<31:24>(v3051)
  t253 = extract<23:16>(v3051)
  t254 = extract<15:8>(v3051)
  t255 = extract<63:56>(v3064)
  t256 = extract<55:48>(v3064)
  t257 = extract<47:40>(v3064)
  t258 = extract<39:32>(v3064)
  t259 = extract<31:24>(v3064)
  t260 = extract<23:16>(v3064)
  t261 = extract<15:8>(v3064)
  t262 = extract<63:56>(v3077)
  t263 = extract<55:48>(v3077)
  t264 = extract<47:40>(v3077)
  t265 = extract<39:32>(v3077)
  t266 = extract<31:24>(v3077)
  t267 = extract<23:16>(v3077)
  t268 = extract<15:8>(v3077)
  t269 = extract<63:56>(v3090)
  t270 = extract<55:48>(v3090)
  t271 = extract<47:40>(v3090)
  t272 = extract<39:32>(v3090)
  t273 = extract<31:24>(v3090)
  t274 = extract<23:16>(v3090)
  t275 = extract<15:8>(v3090)
  t276 = extract<63:56>(v3105)
  t277 = extract<55:48>(v3105)
  t278 = extract<47:40>(v3105)
  t279 = extract<39:32>(v3105)
  t280 = extract<31:24>(v3105)
  t281 = extract<23:16>(v3105)
  t282 = extract<15:8>(v3105)
  t283 = extract<63:56>(v3118)
  t284 = extract<55:48>(v3118)
  t285 = extract<47:40>(v3118)
  t286 = extract<39:32>(v3118)
  t287 = extract<31:24>(v3118)
  t288 = extract<23:16>(v3118)
  t289 = extract<15:8>(v3118)
  t290 = extract<63:56>(v3569)
  t291 = extract<55:48>(v3569)
  t292 = extract<47:40>(v3569)
  t293 = extract<39:32>(v3569)
  t294 = extract<31:24>(v3569)
  t295 = extract<23:16>(v3569)
  t296 = extract<15:8>(v3569)
  t297 = (extract<7:0>(v2821) & 0x1)
  t298 = zext<?>(v4522)
  t299 = extract<63:56>(v4524)
  t300 = extract<55:48>(v4524)
  t301 = extract<47:40>(v4524)
  t302 = extract<39:32>(v4524)
  t303 = extract<31:24>(v4523)
  t304 = extract<23:16>(v4523)
  t305 = extract<15:8>(v4523)
  t306 = (v4857 - v4864)
  t307 = extract<63:56>(v4943)
  t308 = extract<55:48>(v4943)
  t309 = extract<47:40>(v4943)
  t310 = extract<39:32>(v4943)
  t311 = extract<31:24>(v4943)
  t312 = extract<23:16>(v4943)
  t313 = extract<15:8>(v4943)
  t314 = extract<63:56>(v5087)
  t315 = extract<55:48>(v5087)
  t316 = extract<47:40>(v5087)
  t317 = extract<39:32>(v5087)
  t318 = extract<31:24>(v5087)
  t319 = extract<23:16>(v5087)
  t320 = extract<15:8>(v5087)
  t321 = extract<63:56>(v5206)
  t322 = extract<55:48>(v5206)
  t323 = extract<47:40>(v5206)
  t324 = extract<39:32>(v5206)
  t325 = extract<63:56>(v5231)
  t326 = extract<55:48>(v5231)
  t327 = extract<47:40>(v5231)
  t328 = extract<39:32>(v5231)
  t329 = extract<63:56>(v5255)
  t330 = extract<55:48>(v5255)
  t331 = extract<47:40>(v5255)
  t332 = extract<39:32>(v5255)
  t333 = extract<31:24>(v5255)
  t334 = extract<23:16>(v5255)
  t335 = extract<15:8>(v5255)
  t336 = extract<63:56>(v5308)
  t337 = extract<55:48>(v5308)
  t338 = extract<47:40>(v5308)
  t339 = extract<39:32>(v5308)
  t340 = extract<63:56>(v5330)
  t341 = extract<55:48>(v5330)
  t342 = extract<47:40>(v5330)
  t343 = extract<39:32>(v5330)
  t344 = extract<31:24>(v5330)
  t345 = extract<23:16>(v5330)
  t346 = extract<15:8>(v5330)
  t347 = extract<31:0>(v5410)
  t348 = (extract<31:0>(v5410) + zext<?>(v5429))
  t349 = (v5435 - (v5419 + zext<?>(v5453)))
  t350 = extract<31:0>(v5351)
  t351 = extract<63:56>(v5524)
  t352 = extract<55:48>(v5524)
  t353 = extract<47:40>(v5524)
  t354 = extract<39:32>(v5524)
  t355 = extract<31:24>(v5524)
  t356 = extract<23:16>(v5524)
  t357 = extract<15:8>(v5524)
  t358 = (v5560 & 0x7fffff)
  t359 = (v5509 & 0x7fffff)
  t360 = extract<31:0>(v5588)
  t361 = (v5595 & 0x7fffff)
  t362 = -(v5571)
  t363 = (v5615 & 0x7fffff)
  t364 = -(extract<31:0>(v5658))
  t365 = (0x7fffff & v5686)
  t366 = extract<31:0>(v5724)
  t367 = (v5695 - v5670)
  t368 = extract<63:56>(v5813)
  t369 = extract<55:48>(v5813)
  t370 = extract<47:40>(v5813)
  t371 = extract<39:32>(v5813)
  t372 = extract<31:24>(v5813)
  t373 = extract<23:16>(v5813)
  t374 = extract<15:8>(v5813)
  t375 = extract<63:56>(v5826)
  t376 = extract<55:48>(v5826)
  t377 = extract<47:40>(v5826)
  t378 = extract<39:32>(v5826)
  t379 = extract<31:24>(v5826)
  t380 = extract<23:16>(v5826)
  t381 = extract<15:8>(v5826)
  t382 = extract<63:56>(v5841)
  t383 = extract<55:48>(v5841)
  t384 = extract<47:40>(v5841)
  t385 = extract<39:32>(v5841)
  t386 = extract<31:24>(v5841)
  t387 = extract<23:16>(v5841)
  t388 = extract<15:8>(v5841)
  t389 = (v5618 + extract<31:0>(v5658))
  t390 = -(v5854)
  t391 = (v5863 & 0x7fffff)
  t392 = (extract<31:0>(v5886) & extract<31:0>(v5658))
  t393 = (v5888 | extract<31:0>(v5839))
  t394 = (v5896 + v5733)
  t395 = (v5913 - v5904)
  t396 = extract<63:56>(v6019)
  t397 = extract<55:48>(v6019)
  t398 = extract<47:40>(v6019)
  t399 = extract<39:32>(v6019)
  t400 = extract<31:24>(v6019)
  t401 = extract<23:16>(v6019)
  t402 = extract<15:8>(v6019)
  t403 = extract<63:56>(v6085)
  t404 = extract<55:48>(v6085)
  t405 = extract<47:40>(v6085)
  t406 = extract<39:32>(v6085)
  t407 = extract<31:24>(v6085)
  t408 = extract<23:16>(v6085)
  t409 = extract<15:8>(v6085)
  t410 = extract<63:56>(v6120)
  t411 = extract<55:48>(v6120)
  t412 = extract<47:40>(v6120)
  t413 = extract<39:32>(v6120)
  t414 = extract<31:24>(v6120)
  t415 = extract<23:16>(v6120)
  t416 = extract<15:8>(v6120)
  t417 = extract<63:56>(v6241)
  t418 = extract<55:48>(v6241)
  t419 = extract<47:40>(v6241)
  t420 = extract<39:32>(v6241)
  t421 = extract<31:24>(v6241)
  t422 = extract<23:16>(v6241)
  t423 = extract<15:8>(v6241)
  t424 = extract<63:56>(v6503)
  t425 = extract<55:48>(v6503)
  t426 = extract<47:40>(v6503)
  t427 = extract<39:32>(v6503)
  t428 = extract<31:24>(v6503)
  t429 = extract<23:16>(v6503)
  t430 = extract<15:8>(v6503)
  t431 = extract<63:56>(v6511)
  t432 = extract<55:48>(v6511)
  t433 = extract<47:40>(v6511)
  t434 = extract<39:32>(v6511)
  t435 = extract<31:24>(v6511)
  t436 = extract<23:16>(v6511)
  t437 = extract<15:8>(v6511)
  t438 = extract<63:56>(v6543)
  t439 = extract<55:48>(v6543)
  t440 = extract<47:40>(v6543)
  t441 = extract<39:32>(v6543)
  t442 = extract<31:24>(v6543)
  t443 = extract<23:16>(v6543)
  t444 = extract<15:8>(v6543)
  t445 = extract<63:56>(v6541)
  t446 = extract<55:48>(v6541)
  t447 = extract<47:40>(v6541)
  t448 = extract<39:32>(v6541)
  t449 = extract<31:24>(v6541)
  t450 = extract<23:16>(v6541)
  t451 = extract<15:8>(v6541)
  t452 = extract<7:0>(v6689)
  t453 = (0x2 * extract<7:0>(v6689))
  t454 = (0x3 * extract<7:0>(v6689))
  t455 = (0x4 * extract<7:0>(v6689))
  t456 = (0x5 * extract<7:0>(v6689))
  t457 = (0x6 * extract<7:0>(v6689))
  t458 = (0x7 * extract<7:0>(v6689))
  t459 = (0x8 * extract<7:0>(v6689))
  t460 = (0x9 * extract<7:0>(v6689))
  t461 = (0xa * extract<7:0>(v6689))
  t462 = (0xb * extract<7:0>(v6689))
  t463 = (0xc * extract<7:0>(v6689))
  t464 = (0xd * extract<7:0>(v6689))
  t465 = (0xe * extract<7:0>(v6689))
  t466 = (0xf * extract<7:0>(v6689))
  t467 = (0x10 * extract<7:0>(v6689))
  t468 = (0x11 * extract<7:0>(v6689))
  t469 = (0x12 * extract<7:0>(v6689))
  t470 = (0x13 * extract<7:0>(v6689))
  t471 = (0x14 * extract<7:0>(v6689))
  t472 = (0x15 * extract<7:0>(v6689))
  t473 = (0x16 * extract<7:0>(v6689))
  t474 = (0x17 * extract<7:0>(v6689))
  t475 = (0x18 * extract<7:0>(v6689))
  t476 = (0x19 * extract<7:0>(v6689))
  t477 = (0x1a * extract<7:0>(v6689))
  t478 = (0x1b * extract<7:0>(v6689))
  t479 = (0x1c * extract<7:0>(v6689))
  t480 = (0x1d * extract<7:0>(v6689))
  t481 = (0x1e * extract<7:0>(v6689))
  t482 = (0x1f * extract<7:0>(v6689))
  t483 = (0x20 * extract<7:0>(v6689))
  t484 = (0x21 * extract<7:0>(v6689))
  t485 = (0x22 * extract<7:0>(v6689))
  t486 = (0x23 * extract<7:0>(v6689))
  t487 = (0x24 * extract<7:0>(v6689))
  t488 = (0x25 * extract<7:0>(v6689))
  t489 = (0x26 * extract<7:0>(v6689))
  t490 = (0x27 * extract<7:0>(v6689))
  t491 = (0x28 * extract<7:0>(v6689))
  t492 = (0x29 * extract<7:0>(v6689))
  t493 = (0x2a * extract<7:0>(v6689))
  t494 = (0x2b * extract<7:0>(v6689))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14001ece2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b59d73: mov rbp, rsp
    rbp = v2770;

    // 0x141b59d7d: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141b59d85: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141b59d94: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141b59da9: mov r13d, esi
    r13 = t1;

    // 0x141b59dac: shr r13d, 0x1f
    r13 = t2;

    // 0x141b59db7: mov rcx, r9
    rcx = v2829;

    // 0x141b59dd2: mov r14, rax
    r14 = v2854;

    // 0x141b59ddc: imul r8, r13
    r8 = t3;

    // 0x141b59df3: mov r10, rdi
    r10 = v2898;

    // 0x141b59e16: setb bl
    rbx = t4;

    // 0x141b59e1c: or bl, r10b
    rbx = t4;

    // 0x141b59e1f: mov rax, r10
    rax = v2900;

    // 0x141b59e29: mov rdi, r10
    rdi = v2946;

    // 0x141b59e32: sub r14, r8
    r14 = t5;

    // 0x141b59e4c: mov r15, rbx
    r15 = v2990;

    // 0x141b59e70: add r8, r15
    r8 = t6;

    // 0x141b59e73: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x141b59e7b: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x141b59e84: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x141b59e8d: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141b59e96: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x141b59ea5: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x141b59ead: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x141b59eb9: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x141b59ed9: mov r8, r9
    r8 = v3151;

    // 0x141b59f09: imul rbx, r13
    rbx = t7;

    // 0x141b59f0d: add r14, rbx
    r14 = t8;

    // 0x141b59f10: imul r14, rsi
    r14 = v3210;

    // 0x141b59f17: mov r11, r10
    r11 = v3222;

    // 0x141b59f1d: sub r11, r14
    r11 = t9;

    // 0x141b59f2a: add rbx, r11
    rbx = t10;

    // 0x141b59f30: add r8, r14
    r8 = t11;

    // 0x141b59f33: mov r14, rax
    r14 = v2944;

    // 0x141b59f3a: add r8, rbx
    r8 = v3266;

    // 0x141b59f8c: imul rbx, r13
    rbx = t12;

    // 0x141b59f90: add r9, rbx
    r9 = t13;

    // 0x141b59f93: imul r9, rsi
    r9 = v3361;

    // 0x141b59f9a: sub r10, r9
    r10 = t14;

    // 0x141b59fa7: add r11, r10
    r11 = t15;

    // 0x141b59fb4: add r8, r9
    r8 = t16;

    // 0x141b59fbf: add r8, r11
    r8 = v3418;

    // 0x141b5a00a: imul r9, r13
    r9 = t17;

    // 0x141b5a00e: add rcx, r9
    rcx = t18;

    // 0x141b5a011: imul rcx, rsi
    rcx = v3511;

    // 0x141b5a018: sub rdi, rcx
    rdi = t19;

    // 0x141b5a025: add r8, rdi
    r8 = t20;

    // 0x141b5a02c: add rax, rcx
    rax = t21;

    // 0x141b5a033: add rax, r8
    rax = v3557;

    // 0x141b5a077: imul r8, rsi
    r8 = v3616;

    // 0x141b5a08f: mov r9, r10
    r9 = v3451;

    // 0x141b5a092: mov r8, r10
    r8 = v3451;

    // 0x141b5a095: xor r8, rdi
    r8 = v3665;

    // 0x141b5a09c: mov rcx, r8
    rcx = v3678;

    // 0x141b5a0a3: mov r11, r8
    r11 = v3678;

    // 0x141b5a0b7: mov rbx, r9
    rbx = v3667;

    // 0x141b5a0ba: mov r15, r9
    r15 = v3667;

    // 0x141b5a0bd: xor rbx, r10
    rbx = v3707;

    // 0x141b5a0c4: mov rcx, rbx
    rcx = v3720;

    // 0x141b5a0cb: mov r9, rbx
    r9 = v3720;

    // 0x141b5a0ed: mov r10, r15
    r10 = v3711;

    // 0x141b5a0f0: xor r10, r8
    r10 = v3771;

    // 0x141b5a0f7: mov rcx, r10
    rcx = v3782;

    // 0x141b5a0fe: mov rdi, r10
    rdi = v3782;

    // 0x141b5a11c: mov r10, r15
    r10 = v3711;

    // 0x141b5a11f: xor r10, r8
    r10 = v3829;

    // 0x141b5a126: mov rcx, r10
    rcx = v3840;

    // 0x141b5a12d: mov rbx, r10
    rbx = v3840;

    // 0x141b5a184: mov r10, r15
    r10 = v3711;

    // 0x141b5a187: xor r10, r8
    r10 = v3949;

    // 0x141b5a18e: mov rcx, r10
    rcx = v3960;

    // 0x141b5a195: mov r14, r10
    r14 = v3960;

    // 0x141b5a1bd: mov rax, r8
    rax = v4024;

    // 0x141b5a1ca: mov r9, r15
    r9 = v3711;

    // 0x141b5a1cd: xor r9, r8
    r9 = v4028;

    // 0x141b5a1d4: mov rcx, r9
    rcx = v4039;

    // 0x141b5a1db: mov r14, r9
    r14 = v4039;

    // 0x141b5a1fc: mov r9, r15
    r9 = v3711;

    // 0x141b5a1ff: xor r9, r8
    r9 = v4097;

    // 0x141b5a206: mov rcx, r9
    rcx = v4108;

    // 0x141b5a20d: mov r10, r9
    r10 = v4108;

    // 0x141b5a238: mov r10, r15
    r10 = v3711;

    // 0x141b5a23b: xor r10, r9
    r10 = v4164;

    // 0x141b5a242: mov rcx, r10
    rcx = v4175;

    // 0x141b5a249: mov rbx, r10
    rbx = v4175;

    // 0x141b5a277: mov r11, rdx
    r11 = v2807;

    // 0x141b5a28a: sub r9, rdi
    r9 = v4270;

    // 0x141b5a28d: imul r9, rax
    r9 = v4272;

    // 0x141b5a2a2: mov rdx, r15
    rdx = v3711;

    // 0x141b5a2ac: xor r15, r10
    r15 = v4293;

    // 0x141b5a2b3: mov rcx, r15
    rcx = v4315;

    // 0x141b5a2c1: mov r12, r15
    r12 = v4315;

    // 0x141b5a2c8: shr r12, cl
    r12 = v4341;

    // 0x141b5a2f4: mov r15, rdx
    r15 = v4295;

    // 0x141b5a2f7: xor r15, r10
    r15 = v4399;

    // 0x141b5a2fe: mov rcx, r15
    rcx = v4410;

    // 0x141b5a305: mov r12, r15
    r12 = v4410;

    // 0x141b5a323: add r9, rdi
    r9 = v4280;

    // 0x141b5a336: and r13b, sil
    r13 = t22;

    // 0x141b5a33d: add r15, r9
    r15 = v4477;

    // 0x141b5a340: movzx eax, r13b
    rax = t23;

    // 0x141b5a355: imul rbx, rax
    rbx = t24;

    // 0x141b5a363: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3118;

    // 0x141b5a367: mov r8, rdx
    r8 = v4553;

    // 0x141b5a36a: xor r8, rdi
    r8 = t25;

    // 0x141b5a36d: imul r8, rdi
    r8 = t26;

    // 0x141b5a371: mov rcx, r8
    rcx = v4564;

    // 0x141b5a374: shr rcx, 0x3c
    rcx = t27;

    // 0x141b5a378: mov rax, r8
    rax = v4564;

    // 0x141b5a37b: shr rax, 0x20
    rax = t28;

    // 0x141b5a37f: shr rax, cl
    rax = t29;

    // 0x141b5a38f: sub r14, rbx
    r14 = t30;

    // 0x141b5a392: xor rax, r8
    rax = t31;

    // 0x141b5a395: imul rax, rdi
    rax = t32;

    // 0x141b5a3a3: mov r9, rdx
    r9 = v4553;

    // 0x141b5a3a6: xor r9, r8
    r9 = t33;

    // 0x141b5a3a9: imul r9, r8
    r9 = t34;

    // 0x141b5a3ad: mov rcx, r9
    rcx = v4633;

    // 0x141b5a3b0: shr rcx, 0x3c
    rcx = t35;

    // 0x141b5a3b4: mov rdi, r9
    rdi = v4633;

    // 0x141b5a3b7: shr rdi, 0x20
    rdi = t36;

    // 0x141b5a3bb: shr rdi, cl
    rdi = t37;

    // 0x141b5a3be: xor rdi, r9
    rdi = t38;

    // 0x141b5a3c1: imul rdi, r8
    rdi = t39;

    // 0x141b5a3c5: xor rdi, rax
    rdi = t40;

    // 0x141b5a3d2: mov r9, rdx
    r9 = v4553;

    // 0x141b5a3d5: xor r9, r8
    r9 = t41;

    // 0x141b5a3d8: imul r9, r8
    r9 = t42;

    // 0x141b5a3dc: mov rcx, r9
    rcx = v4691;

    // 0x141b5a3df: shr rcx, 0x3c
    rcx = t43;

    // 0x141b5a3e3: mov r10, r9
    r10 = v4691;

    // 0x141b5a3e6: shr r10, 0x20
    r10 = t44;

    // 0x141b5a3ea: shr r10, cl
    r10 = t45;

    // 0x141b5a3f7: xor rcx, rdi
    rcx = t46;

    // 0x141b5a3fa: xor r10, r9
    r10 = t47;

    // 0x141b5a3fd: imul r10, r8
    r10 = t48;

    // 0x141b5a401: xor r10, rax
    r10 = t49;

    // 0x141b5a40e: xor rdi, r10
    rdi = t50;

    // 0x141b5a411: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3274;

    // 0x141b5a41b: mov r12, r11
    r12 = v4250;

    // 0x141b5a426: mov r13, r8
    r13 = v4769;

    // 0x141b5a430: or rdi, rcx
    rdi = t51;

    // 0x141b5a433: sete dil
    rdi = t52;

    // 0x141b5a441: mov r9, rdx
    r9 = v4553;

    // 0x141b5a444: mov r11, rdx
    r11 = v4553;

    // 0x141b5a447: xor r9, r8
    r9 = t53;

    // 0x141b5a44a: imul r9, r8
    r9 = t54;

    // 0x141b5a44e: mov rcx, r9
    rcx = v4810;

    // 0x141b5a451: shr rcx, 0x3c
    rcx = t55;

    // 0x141b5a455: mov r10, r9
    r10 = v4810;

    // 0x141b5a458: shr r10, 0x20
    r10 = t56;

    // 0x141b5a45c: shr r10, cl
    r10 = t57;

    // 0x141b5a45f: and dil, sil
    rdi = t58;

    // 0x141b5a462: xor r10, r9
    r10 = t59;

    // 0x141b5a465: imul r10, r8
    r10 = t60;

    // 0x141b5a469: xor r10, rax
    r10 = t61;

    // 0x141b5a47b: sete dl
    rdx = t62;

    // 0x141b5a488: xor r11, rsi
    r11 = t63;

    // 0x141b5a48b: imul r11, rsi
    r11 = t64;

    // 0x141b5a48f: mov rcx, r11
    rcx = v4892;

    // 0x141b5a492: shr rcx, 0x3c
    rcx = t65;

    // 0x141b5a496: mov r9, r11
    r9 = v4892;

    // 0x141b5a499: shr r9, 0x20
    r9 = t66;

    // 0x141b5a49d: shr r9, cl
    r9 = t67;

    // 0x141b5a4a6: mov r10, rdx
    r10 = v4923;

    // 0x141b5a4a9: xor r9, r11
    r9 = t68;

    // 0x141b5a4ac: imul r9, rsi
    r9 = t69;

    // 0x141b5a4b0: xor r9, rax
    r9 = t70;

    // 0x141b5a4ba: mov rax, r9
    rax = v4943;

    // 0x141b5a4bd: sub rax, r15
    rax = t71;

    // 0x141b5a4c0: sub rax, rbx
    rax = t72;

    // 0x141b5a4c3: sub rax, r14
    rax = v4971;

    // 0x141b5a4d0: add rsi, rax
    rsi = t73;

    // 0x141b5a4d7: add r15, rbx
    r15 = t74;

    // 0x141b5a4da: add r15, r14
    r15 = v5005;

    // 0x141b5a4e7: add rax, r15
    rax = t75;

    // 0x141b5a4ea: mov rdi, rax
    rdi = v5023;

    // 0x141b5a4fd: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3290;

    // 0x141b5a504: mov rax, r15
    rax = v5061;

    // 0x141b5a515: add rdi, rsi
    rdi = v5031;

    // 0x141b5a51c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3051;

    // 0x141b5a520: sub rsi, rax
    rsi = v5106;

    // 0x141b5a52c: mov rdx, r15
    rdx = v5061;

    // 0x141b5a532: mov r11, qword ptr [rbp - 0x48]
    r11 = v4068;

    // 0x141b5a536: mov rcx, r11
    rcx = v5142;

    // 0x141b5a53d: sub rdx, rax
    rdx = v5135;

    // 0x141b5a540: add rax, rcx
    rax = v5146;

    // 0x141b5a543: sub rdx, rcx
    rdx = v5150;

    // 0x141b5a546: sub rsi, rcx
    rsi = v5108;

    // 0x141b5a54e: add rax, rdx
    rax = v5182;

    // 0x141b5a551: sub rsi, rdx
    rsi = v5174;

    // 0x141b5a554: mov rcx, rsi
    rcx = v5194;

    // 0x141b5a557: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4524;

    // 0x141b5a55b: or rdx, r13
    rdx = v5204;

    // 0x141b5a562: or r10, rdx
    r10 = v5206;

    // 0x141b5a565: or r10, qword ptr [rbp - 0x50]
    r10 = v5224;

    // 0x141b5a569: imul rcx, r10
    rcx = t76;

    // 0x141b5a56d: mov rsi, r10
    rsi = v5231;

    // 0x141b5a574: add rcx, rax
    rcx = v5238;

    // 0x141b5a57b: mov dl, byte ptr [rbp - 1]
    rdx = t77;

    // 0x141b5a57e: or dl, byte ptr [rbp - 0x20]
    rdx = t77;

    // 0x141b5a581: mov rax, qword ptr [rbp - 0x30]
    rax = v3064;

    // 0x141b5a585: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3077;

    // 0x141b5a589: sub rax, rcx
    rax = t78;

    // 0x141b5a593: mov r10, r11
    r10 = v5142;

    // 0x141b5a599: or rdx, rsi
    rdx = v5242;

    // 0x141b5a5a0: imul rax, rdx
    rax = t79;

    // 0x141b5a5a4: add rax, rcx
    rax = t80;

    // 0x141b5a5ab: mov rcx, r15
    rcx = v5061;

    // 0x141b5a5ae: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3090;

    // 0x141b5a5b5: or rcx, r14
    rcx = v5351;

    // 0x141b5a5b8: lea rax, [r15 + r14]
    rax = v5351;

    // 0x141b5a5bc: mov rdx, rax
    rdx = v5360;

    // 0x141b5a5d3: mov rdi, r15
    rdi = v5061;

    // 0x141b5a5d9: and rdx, rcx
    rdx = t81;

    // 0x141b5a5dc: mov r8, r15
    r8 = v5061;

    // 0x141b5a5e3: mov r9, r14
    r9 = v5351;

    // 0x141b5a5e6: shr r9, 0x21
    r9 = t82;

    // 0x141b5a5ed: or ebx, r9d
    rbx = t83;

    // 0x141b5a5f3: adc r8d, r9d
    r8 = t84;

    // 0x141b5a5fc: sbb r8d, ebx
    r8 = t85;

    // 0x141b5a609: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3569;

    // 0x141b5a610: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3646;

    // 0x141b5a61b: shl r8, 0x21
    r8 = t86;

    // 0x141b5a61f: or r8, rax
    r8 = v5485;

    // 0x141b5a622: mov eax, r14d
    rax = t87;

    // 0x141b5a625: or eax, r15d
    rax = t87;

    // 0x141b5a628: lea edi, [r15 + r14]
    rdi = t88;

    // 0x141b5a62c: mov edx, edi
    rdx = t88;

    // 0x141b5a630: mov rax, qword ptr [rbp - 0x38]
    rax = v3105;

    // 0x141b5a634: sub rax, r8
    rax = t89;

    // 0x141b5a648: mov ebx, r14d
    rbx = t90;

    // 0x141b5a64b: and ebx, ecx
    rbx = t91;

    // 0x141b5a64d: and edx, ecx
    rdx = t92;

    // 0x141b5a651: mov r13, r14
    r13 = v5351;

    // 0x141b5a654: shr r13, 0x17
    r13 = t93;

    // 0x141b5a658: mov r10d, r13d
    r10 = t94;

    // 0x141b5a65b: and r10d, ecx
    r10 = t95;

    // 0x141b5a65e: mov r12, r15
    r12 = v5061;

    // 0x141b5a665: lea r9d, [r12 + r13]
    r9 = t96;

    // 0x141b5a669: or r13d, r12d
    r13 = t97;

    // 0x141b5a678: seta bl
    rbx = t98;

    // 0x141b5a67b: add r9d, esi
    r9 = t96;

    // 0x141b5a67e: mov edx, r9d
    rdx = t96;

    // 0x141b5a681: and edx, ecx
    rdx = t99;

    // 0x141b5a686: sub r9d, ebx
    r9 = t100;

    // 0x141b5a689: and ecx, r9d
    rcx = t101;

    // 0x141b5a68c: shl r9, 0x17
    r9 = t102;

    // 0x141b5a690: or rdi, r9
    rdi = v5703;

    // 0x141b5a697: shr r14, 0x2e
    r14 = t103;

    // 0x141b5a69e: or r9d, r14d
    r9 = t104;

    // 0x141b5a6c4: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x141b5a6cb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5087;

    // 0x141b5a6d3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5255;

    // 0x141b5a6dc: seta al
    rax = t105;

    // 0x141b5a6df: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5330;

    // 0x141b5a6e8: add r13d, ebx
    r13 = t106;

    // 0x141b5a6eb: neg r13d
    r13 = t107;

    // 0x141b5a6f7: sete cl
    rcx = t108;

    // 0x141b5a6fa: and ecx, ebx
    rcx = t109;

    // 0x141b5a6fc: or ecx, eax
    rcx = t110;

    // 0x141b5a6fe: add ecx, r9d
    rcx = t111;

    // 0x141b5a701: add r15d, r14d
    r15 = t112;

    // 0x141b5a704: add r15d, r10d
    r15 = t112;

    // 0x141b5a707: sub r15d, ecx
    r15 = t113;

    // 0x141b5a714: and rax, rdi
    rax = t114;

    // 0x141b5a717: shl r15, 0x2e
    r15 = t115;

    // 0x141b5a71b: sub rax, r8
    rax = t116;

    // 0x141b5a71e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5543;

    // 0x141b5a722: sub rax, rsi
    rax = v5955;

    // 0x141b5a725: add rax, r15
    rax = t117;

    // 0x141b5a728: lea rcx, [rsi + r8]
    rcx = v5492;

    // 0x141b5a72c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5524;

    // 0x141b5a730: sub rdx, rsi
    rdx = v5983;

    // 0x141b5a733: mov r8, qword ptr [rbp - 0x60]
    r8 = v4252;

    // 0x141b5a737: imul rax, r8
    rax = v5973;

    // 0x141b5a73b: add rcx, rax
    rcx = t118;

    // 0x141b5a73e: sub rdx, rax
    rdx = t119;

    // 0x141b5a741: imul rdx, qword ptr [rbp - 0x78]
    rdx = t120;

    // 0x141b5a746: add rdx, rcx
    rdx = t121;

    // 0x141b5a751: mov rax, qword ptr [rbp - 0xf0]
    rax = v2854;

    // 0x141b5a75c: add rax, qword ptr [rbp - 0xf8]
    rax = t122;

    // 0x141b5a763: or r11, qword ptr [rbp - 0x80]
    r11 = v5206;

    // 0x141b5a767: mov r9, qword ptr [rbp - 0x88]
    r9 = v4923;

    // 0x141b5a76e: or r11, r9
    r11 = v6056;

    // 0x141b5a771: mov r10, qword ptr [rbp - 0x50]
    r10 = v4441;

    // 0x141b5a775: or r11, r10
    r11 = v6065;

    // 0x141b5a778: imul r11, rax
    r11 = t123;

    // 0x141b5a77c: add r11, qword ptr [rbp - 0xe8]
    r11 = t124;

    // 0x141b5a78b: mov rax, qword ptr [rbp - 0x58]
    rax = v3118;

    // 0x141b5a78f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3711;

    // 0x141b5a796: sub rax, rcx
    rax = v6104;

    // 0x141b5a799: imul rax, qword ptr [rbp - 0x20]
    rax = t125;

    // 0x141b5a79e: add rax, rcx
    rax = v6116;

    // 0x141b5a7c4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3905;

    // 0x141b5a7ce: mov r11, qword ptr [rbp - 0x40]
    r11 = v4524;

    // 0x141b5a7d2: imul rcx, r11
    rcx = t126;

    // 0x141b5a7d9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3038;

    // 0x141b5a7dd: sub rax, rcx
    rax = t127;

    // 0x141b5a7e0: sub rax, rsi
    rax = t128;

    // 0x141b5a7ed: add rdx, rax
    rdx = t129;

    // 0x141b5a7f3: add rdi, rcx
    rdi = t130;

    // 0x141b5a800: add rax, rdi
    rax = t131;

    // 0x141b5a803: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4769;

    // 0x141b5a80a: or rbx, r9
    rbx = v6063;

    // 0x141b5a811: add rax, rdx
    rax = v6220;

    // 0x141b5a826: add rax, qword ptr [rbp - 0xa0]
    rax = t132;

    // 0x141b5a831: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3103;

    // 0x141b5a848: add rcx, rax
    rcx = v6286;

    // 0x141b5a85d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4068;

    // 0x141b5a87d: add rcx, rdx
    rcx = v6327;

    // 0x141b5a880: imul rcx, r8
    rcx = v6329;

    // 0x141b5a898: sub rdx, rsi
    rdx = v6341;

    // 0x141b5a8a8: imul rdi, r11
    rdi = t133;

    // 0x141b5a8ac: sub rdx, rdi
    rdx = t134;

    // 0x141b5a8b9: add r8, rdx
    r8 = t135;

    // 0x141b5a8c0: add rax, r9
    rax = v6274;

    // 0x141b5a8c6: add rax, rsi
    rax = v6415;

    // 0x141b5a8c9: add rax, rdi
    rax = t136;

    // 0x141b5a8cc: add rax, r8
    rax = v6431;

    // 0x141b5a8d9: add rcx, rax
    rcx = t137;

    // 0x141b5a8dc: add rcx, qword ptr [rbp - 0x10]
    rcx = t138;

    // 0x141b5a8e7: pop rbp
    rbp = v2057;

    // 0x14049aad9: mov rsp, r12
    rsp = v5811;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5826;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5841;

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
    r9 = v6019;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6085;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6120;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6497;

    // 0x14014ff7b: mov rax, rcx
    rax = v6491;

    // 0x14014ff88: mov r10, rsi
    r10 = v6625;

    // 0x14014ff8b: imul r10, r8
    r10 = t139;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6633;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t140;

    // 0x14014ff96: mov rcx, r10
    rcx = v6633;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t141;

    // 0x14014ff9d: shr rbx, cl
    rbx = t142;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6547;

    // 0x14014ffa3: xor rbx, r10
    rbx = t143;

    // 0x14014ffa6: imul rbx, r8
    rbx = t144;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t145;

    // 0x14014ffad: shl rax, 0x30
    rax = t146;

    // 0x14014ffb1: or rax, r9
    rax = t147;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t148;

    // 0x14014ffc9: neg rcx
    rcx = t149;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t150;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t151;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t152;

    // 0x14014fff8: imul rdx, rbx
    rdx = t153;

    // 0x140150003: sub r9, rdx
    r9 = t154;

    // 0x140150006: mov rdx, rax
    rdx = v6689;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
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
    *(uint8_t*)0x7fff001fee97 = t169;
    *(uint8_t*)0x7fff001fee96 = t170;
    *(uint8_t*)0x7fff001fee95 = t171;
    *(uint8_t*)0x7fff001fee94 = t172;
    *(uint8_t*)0x7fff001fee93 = t173;
    *(uint8_t*)0x7fff001fee92 = t174;
    *(uint8_t*)0x7fff001fee91 = t175;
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
    *(uint8_t*)0x7fff001feecf = t176;
    *(uint8_t*)0x7fff001feece = t177;
    *(uint8_t*)0x7fff001feecd = t178;
    *(uint8_t*)0x7fff001feecc = t179;
    *(uint8_t*)0x7fff001feecb = t180;
    *(uint8_t*)0x7fff001feeca = t181;
    *(uint8_t*)0x7fff001feec9 = t182;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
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
    *(uint8_t*)0x7fff001fef2f = t190;
    *(uint8_t*)0x7fff001fef2e = t191;
    *(uint8_t*)0x7fff001fef2d = t192;
    *(uint8_t*)0x7fff001fef2c = t193;
    *(uint8_t*)0x7fff001fef2b = t194;
    *(uint8_t*)0x7fff001fef2a = t195;
    *(uint8_t*)0x7fff001fef29 = t196;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t197;
    *(uint8_t*)0x7fff001fef3e = t198;
    *(uint8_t*)0x7fff001fef3d = t199;
    *(uint8_t*)0x7fff001fef3c = t200;
    *(uint8_t*)0x7fff001fef3b = t201;
    *(uint8_t*)0x7fff001fef3a = t202;
    *(uint8_t*)0x7fff001fef39 = t203;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t204;
    *(uint8_t*)0x7fff001fef46 = t205;
    *(uint8_t*)0x7fff001fef45 = t206;
    *(uint8_t*)0x7fff001fef44 = t207;
    *(uint8_t*)0x7fff001fef43 = t208;
    *(uint8_t*)0x7fff001fef42 = t209;
    *(uint8_t*)0x7fff001fef41 = t210;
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
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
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
    *(uint8_t*)0x7fff001fef97 = t218;
    *(uint8_t*)0x7fff001fef96 = t219;
    *(uint8_t*)0x7fff001fef95 = t220;
    *(uint8_t*)0x7fff001fef94 = t221;
    *(uint8_t*)0x7fff001fef93 = t222;
    *(uint8_t*)0x7fff001fef92 = t223;
    *(uint8_t*)0x7fff001fef91 = t224;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t232;
    *(uint8_t*)0x7fff001fefb6 = t233;
    *(uint8_t*)0x7fff001fefb5 = t234;
    *(uint8_t*)0x7fff001fefb4 = t235;
    *(uint8_t*)0x7fff001fefb3 = t236;
    *(uint8_t*)0x7fff001fefb2 = t237;
    *(uint8_t*)0x7fff001fefb1 = t238;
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

    // 0x140437715: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14001ecf3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14001ed04: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b59d72: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b59d8d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t239;
    *(uint8_t*)0x7fff001fed3e = t240;
    *(uint8_t*)0x7fff001fed3d = t241;
    *(uint8_t*)0x7fff001fed3c = t242;
    *(uint8_t*)0x7fff001fed3b = t243;
    *(uint8_t*)0x7fff001fed3a = t244;
    *(uint8_t*)0x7fff001fed39 = t245;
    *(uint64_t*)0x7fff001fed38 = v2794;

    // 0x141b59da9: mov r13d, esi
    *(bytes<0>*)<sym> = t246;

    // 0x141b59dac: shr r13d, 0x1f
    *(bytes<0>*)<sym> = t247;

    // 0x141b59dbd: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x141b59dd5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xff;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0xff;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v2854;

    // 0x141b59dec: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xef1eec6e077b7cb8;

    // 0x141b59e02: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x3e89b577000743e0;

    // 0x141b59e13: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x3e89b577000743df;

    // 0x141b59e4f: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2990;

    // 0x141b59e77: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x9a;
    *(uint8_t*)0x7fff001fedc6 = 0x90;
    *(uint8_t*)0x7fff001fedc5 = 0x7e;
    *(uint8_t*)0x7fff001fedc4 = 0x12;
    *(uint8_t*)0x7fff001fedc3 = 0x27;
    *(uint8_t*)0x7fff001fedc2 = 0xfa;
    *(uint8_t*)0x7fff001fedc1 = 0x30;
    *(uint64_t*)0x7fff001fedc0 = v3038;

    // 0x141b59e80: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t248;
    *(uint8_t*)0x7fff001fee0e = t249;
    *(uint8_t*)0x7fff001fee0d = t250;
    *(uint8_t*)0x7fff001fee0c = t251;
    *(uint8_t*)0x7fff001fee0b = t252;
    *(uint8_t*)0x7fff001fee0a = t253;
    *(uint8_t*)0x7fff001fee09 = t254;
    *(uint64_t*)0x7fff001fee08 = v3051;

    // 0x141b59e89: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t255;
    *(uint8_t*)0x7fff001fee06 = t256;
    *(uint8_t*)0x7fff001fee05 = t257;
    *(uint8_t*)0x7fff001fee04 = t258;
    *(uint8_t*)0x7fff001fee03 = t259;
    *(uint8_t*)0x7fff001fee02 = t260;
    *(uint8_t*)0x7fff001fee01 = t261;
    *(uint64_t*)0x7fff001fee00 = v3064;

    // 0x141b59e92: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t262;
    *(uint8_t*)0x7fff001fee1e = t263;
    *(uint8_t*)0x7fff001fee1d = t264;
    *(uint8_t*)0x7fff001fee1c = t265;
    *(uint8_t*)0x7fff001fee1b = t266;
    *(uint8_t*)0x7fff001fee1a = t267;
    *(uint8_t*)0x7fff001fee19 = t268;
    *(uint64_t*)0x7fff001fee18 = v3077;

    // 0x141b59e9e: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t269;
    *(uint8_t*)0x7fff001fed5e = t270;
    *(uint8_t*)0x7fff001fed5d = t271;
    *(uint8_t*)0x7fff001fed5c = t272;
    *(uint8_t*)0x7fff001fed5b = t273;
    *(uint8_t*)0x7fff001fed5a = t274;
    *(uint8_t*)0x7fff001fed59 = t275;
    *(uint64_t*)0x7fff001fed58 = v3090;

    // 0x141b59eb5: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t276;
    *(uint8_t*)0x7fff001fedfe = t277;
    *(uint8_t*)0x7fff001fedfd = t278;
    *(uint8_t*)0x7fff001fedfc = t279;
    *(uint8_t*)0x7fff001fedfb = t280;
    *(uint8_t*)0x7fff001fedfa = t281;
    *(uint8_t*)0x7fff001fedf9 = t282;
    *(uint64_t*)0x7fff001fedf8 = v3105;

    // 0x141b59ec1: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t283;
    *(uint8_t*)0x7fff001fedde = t284;
    *(uint8_t*)0x7fff001feddd = t285;
    *(uint8_t*)0x7fff001feddc = t286;
    *(uint8_t*)0x7fff001feddb = t287;
    *(uint8_t*)0x7fff001fedda = t288;
    *(uint8_t*)0x7fff001fedd9 = t289;
    *(uint64_t*)0x7fff001fedd8 = v3118;

    // 0x141b59ec5: mov qword ptr [r14 + r8], rbx
    *(uint8_t*)0x7fff001ff047 = 0xff;
    *(uint8_t*)0x7fff001ff046 = 0xff;
    *(uint8_t*)0x7fff001ff045 = 0xff;
    *(uint8_t*)0x7fff001ff044 = 0xff;
    *(uint8_t*)0x7fff001ff043 = 0xff;
    *(uint8_t*)0x7fff001ff042 = 0xf8;
    *(uint8_t*)0x7fff001ff041 = 0x5e;
    *(uint64_t*)0x7fff001ff040 = v3022;

    // 0x141b59f4b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3290;

    // 0x141b59fad: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3103;

    // 0x141b59fbb: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3274;

    // 0x141b5a036: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t290;
    *(uint8_t*)0x7fff001fed6e = t291;
    *(uint8_t*)0x7fff001fed6d = t292;
    *(uint8_t*)0x7fff001fed6c = t293;
    *(uint8_t*)0x7fff001fed6b = t294;
    *(uint8_t*)0x7fff001fed6a = t295;
    *(uint8_t*)0x7fff001fed69 = t296;
    *(uint64_t*)0x7fff001fed68 = v3569;

    // 0x141b5a07e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x14;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v3646;

    // 0x141b5a15e: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xb6;
    *(uint8_t*)0x7fff001fed66 = 0x6b;
    *(uint8_t*)0x7fff001fed65 = 0x44;
    *(uint8_t*)0x7fff001fed64 = 0x90;
    *(uint8_t*)0x7fff001fed63 = 0x4d;
    *(uint8_t*)0x7fff001fed62 = 0x36;
    *(uint8_t*)0x7fff001fed61 = 0x52;
    *(uint64_t*)0x7fff001fed60 = v3905;

    // 0x141b5a1b6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6f25b2bd4aff4b7d;

    // 0x141b5a1e7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4068;

    // 0x141b5a272: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x64;

    // 0x141b5a27c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4252;

    // 0x141b5a2a5: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3711;

    // 0x141b5a2ba: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141b5a2e4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x28497b8c763d7895;

    // 0x141b5a315: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4441;

    // 0x141b5a340: movzx eax, r13b
    *(bytes<0>*)<sym> = t297;
    *(bytes<0>*)<sym> = t298;

    // 0x141b5a344: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t299;
    *(uint8_t*)0x7fff001fedf6 = t300;
    *(uint8_t*)0x7fff001fedf5 = t301;
    *(uint8_t*)0x7fff001fedf4 = t302;
    *(uint8_t*)0x7fff001fedf3 = t303;
    *(uint8_t*)0x7fff001fedf2 = t304;
    *(uint8_t*)0x7fff001fedf1 = t305;
    *(uint64_t*)0x7fff001fedf0 = v4524;

    // 0x141b5a429: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4769;

    // 0x141b5a478: cmp r10, rcx
    *(bytes<0>*)<sym> = t306;

    // 0x141b5a4b3: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t307;
    *(uint8_t*)0x7fff001fed96 = t308;
    *(uint8_t*)0x7fff001fed95 = t309;
    *(uint8_t*)0x7fff001fed94 = t310;
    *(uint8_t*)0x7fff001fed93 = t311;
    *(uint8_t*)0x7fff001fed92 = t312;
    *(uint8_t*)0x7fff001fed91 = t313;
    *(uint64_t*)0x7fff001fed90 = v4943;

    // 0x141b5a4ed: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0xa0;
    *(uint8_t*)0x7fff001fed9e = 0x5;
    *(uint8_t*)0x7fff001fed9d = 0x28;
    *(uint8_t*)0x7fff001fed9c = 0x4a;
    *(uint8_t*)0x7fff001fed9b = 0x18;
    *(uint8_t*)0x7fff001fed9a = 0x24;
    *(uint8_t*)0x7fff001fed99 = 0x95;
    *(uint64_t*)0x7fff001fed98 = v4767;

    // 0x141b5a50a: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4923;

    // 0x141b5a518: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
    *(uint64_t*)0x7fff001fee20 = v5087;

    // 0x141b5a55e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t321;
    *(uint8_t*)0x7fff001fedb6 = t322;
    *(uint8_t*)0x7fff001fedb5 = t323;
    *(uint8_t*)0x7fff001fedb4 = t324;
    *(uint8_t*)0x7fff001fedb3 = t303;
    *(uint8_t*)0x7fff001fedb2 = t304;
    *(uint8_t*)0x7fff001fedb1 = t305;
    *(uint64_t*)0x7fff001fedb0 = v5206;

    // 0x141b5a570: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t325;
    *(uint8_t*)0x7fff001fedbe = t326;
    *(uint8_t*)0x7fff001fedbd = t327;
    *(uint8_t*)0x7fff001fedbc = t328;
    *(uint8_t*)0x7fff001fedbb = t303;
    *(uint8_t*)0x7fff001fedba = t304;
    *(uint8_t*)0x7fff001fedb9 = t305;
    *(uint64_t*)0x7fff001fedb8 = v5231;

    // 0x141b5a577: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t329;
    *(uint8_t*)0x7fff001fee0e = t330;
    *(uint8_t*)0x7fff001fee0d = t331;
    *(uint8_t*)0x7fff001fee0c = t332;
    *(uint8_t*)0x7fff001fee0b = t333;
    *(uint8_t*)0x7fff001fee0a = t334;
    *(uint8_t*)0x7fff001fee09 = t335;
    *(uint64_t*)0x7fff001fee08 = v5255;

    // 0x141b5a59c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t336;
    *(uint8_t*)0x7fff001fee16 = t337;
    *(uint8_t*)0x7fff001fee15 = t338;
    *(uint8_t*)0x7fff001fee14 = t339;
    *(uint8_t*)0x7fff001fee13 = t303;
    *(uint8_t*)0x7fff001fee12 = t304;
    *(uint8_t*)0x7fff001fee11 = t305;
    *(uint64_t*)0x7fff001fee10 = v5308;

    // 0x141b5a5a7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t340;
    *(uint8_t*)0x7fff001fee06 = t341;
    *(uint8_t*)0x7fff001fee05 = t342;
    *(uint8_t*)0x7fff001fee04 = t343;
    *(uint8_t*)0x7fff001fee03 = t344;
    *(uint8_t*)0x7fff001fee02 = t345;
    *(uint8_t*)0x7fff001fee01 = t346;
    *(uint64_t*)0x7fff001fee00 = v5330;

    // 0x141b5a5ed: or ebx, r9d
    *(bytes<0>*)<sym> = t347;

    // 0x141b5a5f0: cmp rdx, rdi
    *(bytes<0>*)<sym> = v5392;

    // 0x141b5a5f3: adc r8d, r9d
    *(bytes<0>*)<sym> = t348;

    // 0x141b5a5f9: cmp rdx, rax
    *(bytes<0>*)<sym> = v5392;

    // 0x141b5a5fc: sbb r8d, ebx
    *(bytes<0>*)<sym> = t349;

    // 0x141b5a617: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5472;

    // 0x141b5a622: mov eax, r14d
    *(bytes<0>*)<sym> = t350;

    // 0x141b5a628: lea edi, [r15 + r14]
    *(bytes<0>*)<sym> = t350;

    // 0x141b5a637: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t351;
    *(uint8_t*)0x7fff001fedfe = t352;
    *(uint8_t*)0x7fff001fedfd = t353;
    *(uint8_t*)0x7fff001fedfc = t354;
    *(uint8_t*)0x7fff001fedfb = t355;
    *(uint8_t*)0x7fff001fedfa = t356;
    *(uint8_t*)0x7fff001fedf9 = t357;
    *(uint64_t*)0x7fff001fedf8 = v5524;

    // 0x141b5a63f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5543;

    // 0x141b5a648: mov ebx, r14d
    *(bytes<0>*)<sym> = t350;

    // 0x141b5a64b: and ebx, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x141b5a64d: and edx, ecx
    *(bytes<0>*)<sym> = t359;

    // 0x141b5a658: mov r10d, r13d
    *(bytes<0>*)<sym> = t360;

    // 0x141b5a65b: and r10d, ecx
    *(bytes<0>*)<sym> = t361;

    // 0x141b5a665: lea r9d, [r12 + r13]
    *(bytes<0>*)<sym> = t360;

    // 0x141b5a669: or r13d, r12d
    *(bytes<0>*)<sym> = t360;

    // 0x141b5a66e: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5a676: cmp edi, edx
    *(bytes<0>*)<sym> = t362;

    // 0x141b5a681: and edx, ecx
    *(bytes<0>*)<sym> = t363;

    // 0x141b5a686: sub r9d, ebx
    *(bytes<0>*)<sym> = t364;

    // 0x141b5a689: and ecx, r9d
    *(bytes<0>*)<sym> = t365;

    // 0x141b5a69e: or r9d, r14d
    *(bytes<0>*)<sym> = t366;

    // 0x141b5a6a3: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5a6af: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b5a6c2: cmp ecx, edx
    *(bytes<0>*)<sym> = t367;

    // 0x141b5a6cf: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t368;
    *(uint8_t*)0x7fff001fee46 = t369;
    *(uint8_t*)0x7fff001fee45 = t370;
    *(uint8_t*)0x7fff001fee44 = t371;
    *(uint8_t*)0x7fff001fee43 = t372;
    *(uint8_t*)0x7fff001fee42 = t373;
    *(uint8_t*)0x7fff001fee41 = t374;
    *(uint64_t*)0x7fff001fee40 = v5813;

    // 0x141b5a6d7: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t375;
    *(uint8_t*)0x7fff001fee4e = t376;
    *(uint8_t*)0x7fff001fee4d = t377;
    *(uint8_t*)0x7fff001fee4c = t378;
    *(uint8_t*)0x7fff001fee4b = t379;
    *(uint8_t*)0x7fff001fee4a = t380;
    *(uint8_t*)0x7fff001fee49 = t381;
    *(uint64_t*)0x7fff001fee48 = v5826;

    // 0x141b5a6e3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t382;
    *(uint8_t*)0x7fff001fee76 = t383;
    *(uint8_t*)0x7fff001fee75 = t384;
    *(uint8_t*)0x7fff001fee74 = t385;
    *(uint8_t*)0x7fff001fee73 = t386;
    *(uint8_t*)0x7fff001fee72 = t387;
    *(uint8_t*)0x7fff001fee71 = t388;
    *(uint64_t*)0x7fff001fee70 = v5841;

    // 0x141b5a6e8: add r13d, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x141b5a6eb: neg r13d
    *(bytes<0>*)<sym> = t390;

    // 0x141b5a6f0: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = t391;

    // 0x141b5a6fa: and ecx, ebx
    *(bytes<0>*)<sym> = t392;

    // 0x141b5a6fc: or ecx, eax
    *(bytes<0>*)<sym> = t393;

    // 0x141b5a6fe: add ecx, r9d
    *(bytes<0>*)<sym> = t394;

    // 0x141b5a701: add r15d, r14d
    *(bytes<0>*)<sym> = t366;

    // 0x141b5a707: sub r15d, ecx
    *(bytes<0>*)<sym> = t395;

    // 0x141b5a749: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t396;
    *(uint8_t*)0x7fff001fef2e = t397;
    *(uint8_t*)0x7fff001fef2d = t398;
    *(uint8_t*)0x7fff001fef2c = t399;
    *(uint8_t*)0x7fff001fef2b = t400;
    *(uint8_t*)0x7fff001fef2a = t401;
    *(uint8_t*)0x7fff001fef29 = t402;
    *(uint64_t*)0x7fff001fef28 = v6019;

    // 0x141b5a783: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t403;
    *(uint8_t*)0x7fff001fef96 = t404;
    *(uint8_t*)0x7fff001fef95 = t405;
    *(uint8_t*)0x7fff001fef94 = t406;
    *(uint8_t*)0x7fff001fef93 = t407;
    *(uint8_t*)0x7fff001fef92 = t408;
    *(uint8_t*)0x7fff001fef91 = t409;
    *(uint64_t*)0x7fff001fef90 = v6085;

    // 0x141b5a7a1: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
    *(uint64_t*)0x7fff001fefb0 = v6120;

    // 0x141b5a814: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t417;
    *(uint8_t*)0x7fff001fefde = t418;
    *(uint8_t*)0x7fff001fefdd = t419;
    *(uint8_t*)0x7fff001fefdc = t420;
    *(uint8_t*)0x7fff001fefdb = t421;
    *(uint8_t*)0x7fff001fefda = t422;
    *(uint8_t*)0x7fff001fefd9 = t423;
    *(uint64_t*)0x7fff001fefd8 = v6241;

    // 0x141b5a84b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6294;

    // 0x14049aadc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x14049aae1;

    // 0x14049aae9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x14049aaed;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t424;
    *(uint8_t*)0x7fff001feff6 = t425;
    *(uint8_t*)0x7fff001feff5 = t426;
    *(uint8_t*)0x7fff001feff4 = t427;
    *(uint8_t*)0x7fff001feff3 = t428;
    *(uint8_t*)0x7fff001feff2 = t429;
    *(uint8_t*)0x7fff001feff1 = t430;
    *(uint64_t*)0x7fff001feff0 = v6503;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t431;
    *(uint8_t*)0x7fff001fefee = t432;
    *(uint8_t*)0x7fff001fefed = t433;
    *(uint8_t*)0x7fff001fefec = t434;
    *(uint8_t*)0x7fff001fefeb = t435;
    *(uint8_t*)0x7fff001fefea = t436;
    *(uint8_t*)0x7fff001fefe9 = t437;
    *(uint64_t*)0x7fff001fefe8 = v6511;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t438;
    *(uint8_t*)0x7fff001fefe6 = t439;
    *(uint8_t*)0x7fff001fefe5 = t440;
    *(uint8_t*)0x7fff001fefe4 = t441;
    *(uint8_t*)0x7fff001fefe3 = t442;
    *(uint8_t*)0x7fff001fefe2 = t443;
    *(uint8_t*)0x7fff001fefe1 = t444;
    *(uint64_t*)0x7fff001fefe0 = v6543;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t445;
    *(uint8_t*)0x7fff001fefde = t446;
    *(uint8_t*)0x7fff001fefdd = t447;
    *(uint8_t*)0x7fff001fefdc = t448;
    *(uint8_t*)0x7fff001fefdb = t449;
    *(uint8_t*)0x7fff001fefda = t450;
    *(uint8_t*)0x7fff001fefd9 = t451;
    *(uint64_t*)0x7fff001fefd8 = v6541;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;
```

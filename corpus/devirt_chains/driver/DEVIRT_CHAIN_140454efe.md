# Devirtualized pseudocode — chain driver_140454efe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140454efe` |
| seed | `0xfce9b230635eb623` |
| insns_emulated | `3768` |
| expected_insns | `1065` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a6a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1040 |
| raw mem_writes | 6385 |
| stmts after lifting | 2301 |
| constant-only writes before fold | 1374 |
| constant-only writes after fold  | 1374 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 738 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a6c
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2792)
    t2 = (v2828 - v2798)
    t3 = (v2838 + v2830)
    t4 = concat(extract<63:8>(v2050), 0x1)
    t5 = (v2798 + v2792)
    t6 = (v2809 - v3469)
    t7 = (v3484 + v3476)
    t8 = (v3469 + v2792)
    t9 = (v3498 + v3494)
   t10 = concat(extract<63:8>(v3494), 0x0)
   t11 = zext<?>(v3593)
   t12 = concat(extract<63:8>(v3594), 0x0)
   t13 = zext<?>(v3643)
   t14 = concat(extract<63:8>(v3644), 0x0)
   t15 = (v5640 ^ v5636)
   t16 = (v5642 * v5636)
   t17 = (v5653 >> 0x3c)
   t18 = (v5662 >> 0x20)
   t19 = (v5664 >> (zext<64>(extract<7:0>(v5655)) & 0x3f))
   t20 = (v5671 ^ v5649)
   t21 = (v5686 * v5636)
   t22 = (v5699 ^ v5697)
   t23 = (v5701 * v5697)
   t24 = (v5712 >> 0x3c)
   t25 = (v5721 >> 0x20)
   t26 = (v5723 >> (zext<64>(extract<7:0>(v5714)) & 0x3f))
   t27 = (v5730 ^ v5708)
   t28 = (v5737 * v5697)
   t29 = (v5693 ^ v5744)
   t30 = (v5755 ^ v5748)
   t31 = (v5766 ^ v5764)
   t32 = (v5768 * v5764)
   t33 = (v5779 >> 0x3c)
   t34 = (v5788 >> 0x20)
   t35 = (v5790 >> (zext<64>(extract<7:0>(v5781)) & 0x3f))
   t36 = (v5797 ^ v5775)
   t37 = (v5804 * v5764)
   t38 = (v5811 ^ v5744)
   t39 = (v5824 ^ v5822)
   t40 = (v5826 * v5822)
   t41 = (v5837 >> 0x3c)
   t42 = (v5846 >> 0x20)
   t43 = (v5848 >> (zext<64>(extract<7:0>(v5839)) & 0x3f))
   t44 = (v5862 ^ v5815)
   t45 = (v5864 | v5757)
   t46 = (v5855 ^ v5833)
   t47 = (v5878 * v5822)
   t48 = (v5885 ^ v5744)
   t49 = (v5896 ^ v5889)
   t50 = (v5898 | v5871)
   t51 = concat(0x0, ((v5953 == 1) ? 0x1 : 0x0))
   t52 = (v5959 ^ v5957)
   t53 = (v5961 * v5957)
   t54 = (v5972 >> 0x3c)
   t55 = (v5981 >> 0x20)
   t56 = (v5983 >> (zext<64>(extract<7:0>(v5974)) & 0x3f))
   t57 = (v5990 ^ v5968)
   t58 = (v6004 * v5957)
   t59 = (v6011 ^ v5744)
   t60 = (v6033 - v5678)
   t61 = (v6053 ^ v6051)
   t62 = (v6055 * v6051)
   t63 = (v6066 >> 0x3c)
   t64 = (v6075 >> 0x20)
   t65 = (v6077 >> (zext<64>(extract<7:0>(v6068)) & 0x3f))
   t66 = (v6091 + v6043)
   t67 = (v6084 ^ v6062)
   t68 = (v6101 * v6051)
   t69 = (v6114 ^ v6112)
   t70 = (v6116 * v6112)
   t71 = (v6127 >> 0x3c)
   t72 = (v6136 >> 0x20)
   t73 = (v6138 >> (zext<64>(extract<7:0>(v6129)) & 0x3f))
   t74 = (v6145 ^ v6123)
   t75 = (v6152 * v6112)
   t76 = (v6159 ^ v6108)
   t77 = (v6172 ^ v6170)
   t78 = (v6174 * v6170)
   t79 = (v6185 >> 0x3c)
   t80 = (v6194 >> 0x20)
   t81 = (v6196 >> (zext<64>(extract<7:0>(v6187)) & 0x3f))
   t82 = (v6210 ^ v6163)
   t83 = (v6203 ^ v6181)
   t84 = (v6219 * v6170)
   t85 = (v6226 ^ v6108)
   t86 = (v6237 ^ v6230)
   t87 = (v6239 | v6212)
   t88 = (v6255 ^ v6253)
   t89 = (v6257 * v6253)
   t90 = (v6268 >> 0x3c)
   t91 = (v6277 >> 0x20)
   t92 = (v6279 >> (zext<64>(extract<7:0>(v6270)) & 0x3f))
   t93 = (v6286 ^ v6264)
   t94 = (v6293 * v6253)
   t95 = (v6300 ^ v6108)
   t96 = (v6311 ^ v6304)
   t97 = (v6313 | v6246)
   t98 = concat(0x0, ((v6377 == 1) ? 0x1 : 0x0))
   t99 = (v6392 ^ v6390)
  t100 = (v6394 * v6390)
  t101 = (v6405 >> 0x3c)
  t102 = (v6401 >> 0x20)
  t103 = (v6416 >> (zext<64>(extract<7:0>(v6409)) & 0x3f))
  t104 = (v6423 ^ v6407)
  t105 = (v6430 * v6390)
  t106 = (v6437 ^ v6108)
  t107 = (v6459 - v5678)
  t108 = (v6493 + v6485)
  t109 = (v6632 * v6634)
  t110 = (v6848 - v6850)
  t111 = (v6917 & v6927)
  t112 = (v6906 >> 0x23)
  t113 = zext<?>(v6961)
  t114 = zext<?>(v6977)
  t115 = zext<?>(v7001)
  t116 = (v7002 << 0x23)
  t117 = (v7026 * v7017)
  t118 = (v7024 - v7032)
  t119 = (v7028 - v7032)
  t120 = (v7048 - v7044)
  t121 = (v7032 + v7070)
  t122 = -(v7070)
  t123 = -(v7477)
  t124 = (v7506 - v7477)
  t125 = (v7513 - v7489)
  t126 = (v7529 + v7521)
  t127 = (v7645 * v7647)
  t128 = (v7659 * v7653)
  t129 = (v7661 + v7649)
  t130 = (v7657 * v7647)
  t131 = (v7675 + v7682)
  t132 = (v7653 * v7643)
  t133 = (v7698 + v7686)
  t134 = (v7708 * v7647)
  t135 = (v7700 + v7694)
  t136 = (v7710 + v7694)
  t137 = (v7863 * v7865)
  t138 = (v7865 + v7855)
  t139 = (v7867 - v7855)
  t140 = -(v7855)
  t141 = (v7940 - v7938)
  t142 = (v7950 + v7942)
  t143 = (v7986 - v7964)
  t144 = (v8006 + v8004)
  t145 = (v8379 * v8377)
  t146 = (v8385 >> 0x20)
  t147 = (v8394 >> 0x3c)
  t148 = (v8387 >> (zext<64>(extract<7:0>(v8396)) & 0x3f))
  t149 = (v8403 ^ v8381)
  t150 = (v8412 * v8377)
  t151 = (v8419 ^ v8373)
  t152 = (v8444 * v8423)
  t153 = -(v8446)
  t154 = (v8462 * v8423)
  t155 = (v8468 ^ v8373)
  t156 = (v8470 ^ v8464)
  t157 = (v8484 * v8423)
  t158 = (v8490 - v8486)
  t159 = extract<63:56>(v2048)
  t160 = extract<55:48>(v2048)
  t161 = extract<47:40>(v2048)
  t162 = extract<39:32>(v2048)
  t163 = extract<31:24>(v2048)
  t164 = extract<23:16>(v2048)
  t165 = extract<15:8>(v2048)
  t166 = extract<63:56>(v2050)
  t167 = extract<55:48>(v2050)
  t168 = extract<47:40>(v2050)
  t169 = extract<39:32>(v2050)
  t170 = extract<31:24>(v2050)
  t171 = extract<23:16>(v2050)
  t172 = extract<15:8>(v2050)
  t173 = extract<63:56>(v2054)
  t174 = extract<55:48>(v2054)
  t175 = extract<47:40>(v2054)
  t176 = extract<39:32>(v2054)
  t177 = extract<31:24>(v2054)
  t178 = extract<23:16>(v2054)
  t179 = extract<15:8>(v2054)
  t180 = extract<63:56>(v2058)
  t181 = extract<55:48>(v2058)
  t182 = extract<47:40>(v2058)
  t183 = extract<39:32>(v2058)
  t184 = extract<31:24>(v2058)
  t185 = extract<23:16>(v2058)
  t186 = extract<15:8>(v2058)
  t187 = extract<63:56>(v2056)
  t188 = extract<55:48>(v2056)
  t189 = extract<47:40>(v2056)
  t190 = extract<39:32>(v2056)
  t191 = extract<31:24>(v2056)
  t192 = extract<23:16>(v2056)
  t193 = extract<15:8>(v2056)
  t194 = extract<63:56>(v2051)
  t195 = extract<55:48>(v2051)
  t196 = extract<47:40>(v2051)
  t197 = extract<39:32>(v2051)
  t198 = extract<31:24>(v2051)
  t199 = extract<23:16>(v2051)
  t200 = extract<15:8>(v2051)
  t201 = extract<63:56>(v2053)
  t202 = extract<55:48>(v2053)
  t203 = extract<47:40>(v2053)
  t204 = extract<39:32>(v2053)
  t205 = extract<31:24>(v2053)
  t206 = extract<23:16>(v2053)
  t207 = extract<15:8>(v2053)
  t208 = extract<63:56>(v2055)
  t209 = extract<55:48>(v2055)
  t210 = extract<47:40>(v2055)
  t211 = extract<39:32>(v2055)
  t212 = extract<31:24>(v2055)
  t213 = extract<23:16>(v2055)
  t214 = extract<15:8>(v2055)
  t215 = extract<63:56>(v2057)
  t216 = extract<55:48>(v2057)
  t217 = extract<47:40>(v2057)
  t218 = extract<39:32>(v2057)
  t219 = extract<31:24>(v2057)
  t220 = extract<23:16>(v2057)
  t221 = extract<15:8>(v2057)
  t222 = extract<63:56>(v2403)
  t223 = extract<55:48>(v2403)
  t224 = extract<47:40>(v2403)
  t225 = extract<39:32>(v2403)
  t226 = extract<31:24>(v2403)
  t227 = extract<23:16>(v2403)
  t228 = extract<15:8>(v2403)
  t229 = extract<63:56>(v2059)
  t230 = extract<55:48>(v2059)
  t231 = extract<47:40>(v2059)
  t232 = extract<39:32>(v2059)
  t233 = extract<31:24>(v2059)
  t234 = extract<23:16>(v2059)
  t235 = extract<15:8>(v2059)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v2792)
  t244 = extract<55:48>(v2792)
  t245 = extract<47:40>(v2792)
  t246 = extract<39:32>(v2792)
  t247 = extract<31:24>(v2792)
  t248 = extract<23:16>(v2792)
  t249 = extract<15:8>(v2792)
  t250 = extract<63:56>(v2980)
  t251 = extract<55:48>(v2980)
  t252 = extract<47:40>(v2980)
  t253 = extract<39:32>(v2980)
  t254 = extract<31:24>(v2980)
  t255 = extract<23:16>(v2980)
  t256 = extract<15:8>(v2980)
  t257 = extract<63:56>(v3009)
  t258 = extract<55:48>(v3009)
  t259 = extract<47:40>(v3009)
  t260 = extract<39:32>(v3009)
  t261 = extract<31:24>(v3009)
  t262 = extract<23:16>(v3009)
  t263 = extract<15:8>(v3009)
  t264 = extract<63:56>(v3035)
  t265 = extract<55:48>(v3035)
  t266 = extract<47:40>(v3035)
  t267 = extract<39:32>(v3035)
  t268 = extract<31:24>(v3035)
  t269 = extract<23:16>(v3035)
  t270 = extract<15:8>(v3035)
  t271 = extract<63:56>(v3074)
  t272 = extract<55:48>(v3074)
  t273 = extract<47:40>(v3074)
  t274 = extract<39:32>(v3074)
  t275 = extract<31:24>(v3074)
  t276 = extract<23:16>(v3074)
  t277 = extract<15:8>(v3074)
  t278 = extract<63:56>(v3100)
  t279 = extract<55:48>(v3100)
  t280 = extract<47:40>(v3100)
  t281 = extract<39:32>(v3100)
  t282 = extract<31:24>(v3100)
  t283 = extract<23:16>(v3100)
  t284 = extract<15:8>(v3100)
  t285 = extract<63:56>(v3113)
  t286 = extract<55:48>(v3113)
  t287 = extract<47:40>(v3113)
  t288 = extract<39:32>(v3113)
  t289 = extract<31:24>(v3113)
  t290 = extract<23:16>(v3113)
  t291 = extract<15:8>(v3113)
  t292 = extract<63:56>(v3126)
  t293 = extract<55:48>(v3126)
  t294 = extract<47:40>(v3126)
  t295 = extract<39:32>(v3126)
  t296 = extract<31:24>(v3126)
  t297 = extract<23:16>(v3126)
  t298 = extract<15:8>(v3126)
  t299 = extract<63:56>(v3139)
  t300 = extract<55:48>(v3139)
  t301 = extract<47:40>(v3139)
  t302 = extract<39:32>(v3139)
  t303 = extract<31:24>(v3139)
  t304 = extract<23:16>(v3139)
  t305 = extract<15:8>(v3139)
  t306 = extract<63:56>(v3506)
  t307 = extract<55:48>(v3506)
  t308 = extract<47:40>(v3506)
  t309 = extract<39:32>(v3506)
  t310 = extract<31:24>(v3506)
  t311 = extract<23:16>(v3506)
  t312 = extract<15:8>(v3506)
  t313 = extract<31:0>(v3581)
  t314 = extract<63:56>(v6015)
  t315 = extract<55:48>(v6015)
  t316 = extract<47:40>(v6015)
  t317 = extract<39:32>(v6015)
  t318 = extract<31:24>(v6015)
  t319 = extract<23:16>(v6015)
  t320 = extract<15:8>(v6015)
  t321 = extract<63:56>(v6441)
  t322 = extract<55:48>(v6441)
  t323 = extract<47:40>(v6441)
  t324 = extract<39:32>(v6441)
  t325 = extract<31:24>(v6441)
  t326 = extract<23:16>(v6441)
  t327 = extract<15:8>(v6441)
  t328 = extract<31:0>(v6945)
  t329 = (extract<31:0>(v6945) + zext<?>(v6971))
  t330 = (v6977 - (v6961 + zext<?>(v6995)))
  t331 = extract<63:56>(v6894)
  t332 = extract<55:48>(v6894)
  t333 = extract<47:40>(v6894)
  t334 = extract<39:32>(v6894)
  t335 = extract<31:24>(v6894)
  t336 = extract<23:16>(v6894)
  t337 = extract<15:8>(v6894)
  t338 = extract<63:56>(v7098)
  t339 = extract<55:48>(v7098)
  t340 = extract<47:40>(v7098)
  t341 = extract<39:32>(v7098)
  t342 = extract<31:24>(v7098)
  t343 = extract<23:16>(v7098)
  t344 = extract<15:8>(v7098)
  t345 = extract<63:56>(v7489)
  t346 = extract<55:48>(v7489)
  t347 = extract<47:40>(v7489)
  t348 = extract<39:32>(v7489)
  t349 = extract<31:24>(v7489)
  t350 = extract<23:16>(v7489)
  t351 = extract<15:8>(v7489)
  t352 = extract<63:56>(v7758)
  t353 = extract<55:48>(v7758)
  t354 = extract<47:40>(v7758)
  t355 = extract<39:32>(v7758)
  t356 = extract<31:24>(v7758)
  t357 = extract<23:16>(v7758)
  t358 = extract<15:8>(v7758)
  t359 = extract<63:56>(v7838)
  t360 = extract<55:48>(v7838)
  t361 = extract<47:40>(v7838)
  t362 = extract<39:32>(v7838)
  t363 = extract<31:24>(v7838)
  t364 = extract<23:16>(v7838)
  t365 = extract<15:8>(v7838)
  t366 = extract<63:56>(v7919)
  t367 = extract<55:48>(v7919)
  t368 = extract<47:40>(v7919)
  t369 = extract<39:32>(v7919)
  t370 = extract<31:24>(v7919)
  t371 = extract<23:16>(v7919)
  t372 = extract<15:8>(v7919)
  t373 = extract<63:56>(v8251)
  t374 = extract<55:48>(v8251)
  t375 = extract<47:40>(v8251)
  t376 = extract<39:32>(v8251)
  t377 = extract<31:24>(v8251)
  t378 = extract<23:16>(v8251)
  t379 = extract<15:8>(v8251)
  t380 = extract<63:56>(v8259)
  t381 = extract<55:48>(v8259)
  t382 = extract<47:40>(v8259)
  t383 = extract<39:32>(v8259)
  t384 = extract<31:24>(v8259)
  t385 = extract<23:16>(v8259)
  t386 = extract<15:8>(v8259)
  t387 = extract<63:56>(v8291)
  t388 = extract<55:48>(v8291)
  t389 = extract<47:40>(v8291)
  t390 = extract<39:32>(v8291)
  t391 = extract<31:24>(v8291)
  t392 = extract<23:16>(v8291)
  t393 = extract<15:8>(v8291)
  t394 = extract<63:56>(v8289)
  t395 = extract<55:48>(v8289)
  t396 = extract<47:40>(v8289)
  t397 = extract<39:32>(v8289)
  t398 = extract<31:24>(v8289)
  t399 = extract<23:16>(v8289)
  t400 = extract<15:8>(v8289)
  t401 = extract<7:0>(v8437)
  t402 = (0x2 * extract<7:0>(v8437))
  t403 = (0x3 * extract<7:0>(v8437))
  t404 = (0x4 * extract<7:0>(v8437))
  t405 = (0x5 * extract<7:0>(v8437))
  t406 = (0x6 * extract<7:0>(v8437))
  t407 = (0x7 * extract<7:0>(v8437))
  t408 = (0x8 * extract<7:0>(v8437))
  t409 = (0x9 * extract<7:0>(v8437))
  t410 = (0xa * extract<7:0>(v8437))
  t411 = (0xb * extract<7:0>(v8437))
  t412 = (0xc * extract<7:0>(v8437))
  t413 = (0xd * extract<7:0>(v8437))
  t414 = (0xe * extract<7:0>(v8437))
  t415 = (0xf * extract<7:0>(v8437))
  t416 = (0x10 * extract<7:0>(v8437))
  t417 = (0x11 * extract<7:0>(v8437))
  t418 = (0x12 * extract<7:0>(v8437))
  t419 = (0x13 * extract<7:0>(v8437))
  t420 = (0x14 * extract<7:0>(v8437))
  t421 = (0x15 * extract<7:0>(v8437))
  t422 = (0x16 * extract<7:0>(v8437))
  t423 = (0x17 * extract<7:0>(v8437))
  t424 = (0x18 * extract<7:0>(v8437))
  t425 = (0x19 * extract<7:0>(v8437))
  t426 = (0x1a * extract<7:0>(v8437))
  t427 = (0x1b * extract<7:0>(v8437))
  t428 = (0x1c * extract<7:0>(v8437))
  t429 = (0x1d * extract<7:0>(v8437))
  t430 = (0x1e * extract<7:0>(v8437))
  t431 = (0x1f * extract<7:0>(v8437))
  t432 = (0x20 * extract<7:0>(v8437))
  t433 = (0x21 * extract<7:0>(v8437))
  t434 = (0x22 * extract<7:0>(v8437))
  t435 = (0x23 * extract<7:0>(v8437))
  t436 = (0x24 * extract<7:0>(v8437))
  t437 = (0x25 * extract<7:0>(v8437))
  t438 = (0x26 * extract<7:0>(v8437))
  t439 = (0x27 * extract<7:0>(v8437))
  t440 = (0x28 * extract<7:0>(v8437))
  t441 = (0x29 * extract<7:0>(v8437))
  t442 = (0x2a * extract<7:0>(v8437))
  t443 = (0x2b * extract<7:0>(v8437))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d8a529: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14125f49c: mov rbp, rsp
    rbp = v2770;

    // 0x14125f4a6: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x14125f4ae: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14125f4ca: mov r14, r13
    r14 = v2805;

    // 0x14125f4cd: sub r14, r10
    r14 = t1;

    // 0x14125f4d4: mov rcx, r14
    rcx = v2809;

    // 0x14125f4d7: sub rcx, rax
    rcx = t2;

    // 0x14125f4e4: add rsi, rcx
    rsi = t3;

    // 0x14125f4f4: setb r8b
    r8 = t4;

    // 0x14125f50a: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x14125f529: mov rdx, r9
    rdx = v2909;

    // 0x14125f54b: mov rdi, r9
    rdi = v2941;

    // 0x14125f54e: or rdi, rcx
    rdi = v2877;

    // 0x14125f551: mov rbx, rcx
    rbx = v2877;

    // 0x14125f55c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14125f565: add rax, r10
    rax = t5;

    // 0x14125f568: add rax, rdi
    rax = v2993;

    // 0x14125f56b: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14125f580: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14125f58c: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14125f598: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x14125f5a7: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14125f5b3: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14125f5bf: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x14125f5ce: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14125f5dd: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14125f5ec: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x14125f616: mov rdi, r9
    rdi = v3061;

    // 0x14125f62c: imul r9, rdx
    r9 = v3194;

    // 0x14125f63d: mov rsi, r11
    rsi = v3048;

    // 0x14125f65a: add r11, r9
    r11 = v3202;

    // 0x14125f695: mov r10, rax
    r10 = v3304;

    // 0x14125f6b7: or r9, r10
    r9 = v3319;

    // 0x14125f6dc: or r9, r10
    r9 = v3428;

    // 0x14125f6df: or r8b, dl
    r8 = t4;

    // 0x14125f6e2: mov r10, r13
    r10 = v2805;

    // 0x14125f6ec: imul r10, rcx
    r10 = v3451;

    // 0x14125f702: sub r14, r8
    r14 = t6;

    // 0x14125f70f: add r9, r14
    r9 = t7;

    // 0x14125f712: imul r9, rcx
    r9 = v3486;

    // 0x14125f716: add r8, qword ptr [rbp - 0x10]
    r8 = t8;

    // 0x14125f71a: add r8, r9
    r8 = t9;

    // 0x14125f744: setb r9b
    r9 = t10;

    // 0x14125f74e: mov ebx, r9d
    rbx = t11;

    // 0x14125f751: sub bl, cl
    rbx = t12;

    // 0x14125f762: and bl, 0x7f
    rbx = t12;

    // 0x14125f76c: lea r10d, [r9 + r8]
    r10 = t13;

    // 0x14125f770: and r10b, 0x7f
    r10 = t14;

    // 0x14125f77e: seta bl
    rbx = t12;

    // 0x14125f7da: mov r9, qword ptr [rbp - 0x20]
    r9 = v2909;

    // 0x14125f7de: imul rdi, r9
    rdi = v3768;

    // 0x14125f7f2: mov r8, qword ptr [rbp - 0x18]
    r8 = v2877;

    // 0x14125f7fa: add r10, rdi
    r10 = v3795;

    // 0x14125f82b: imul rsi, r9
    rsi = v3870;

    // 0x14125f856: mov rdi, qword ptr [rbp - 8]
    rdi = v3048;

    // 0x14125f85a: sub r13, rcx
    r13 = v3921;

    // 0x14125f870: add rsi, rcx
    rsi = v3957;

    // 0x14125f873: mov rcx, rdx
    rcx = v3280;

    // 0x14125f87e: add rsi, rax
    rsi = v3965;

    // 0x14125f88d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3087;

    // 0x14125f891: mov r14, rdx
    r14 = v4011;

    // 0x14125f8c5: mov r12, r15
    r12 = v4080;

    // 0x14125f8d7: add r12, rax
    r12 = v4104;

    // 0x14125f8e1: mov rsi, r8
    rsi = v4127;

    // 0x14125f8e8: add rsi, r12
    rsi = v4119;

    // 0x14125f8fc: mov r12, rsi
    r12 = v4140;

    // 0x14125f927: mov r11, r12
    r11 = v4170;

    // 0x14125f997: mov rax, qword ptr [rbp - 0x78]
    rax = v3087;

    // 0x14125f9b3: mov rax, qword ptr [rbp - 0x40]
    rax = v4150;

    // 0x14125f9dc: mov r8, qword ptr [rbp - 0x58]
    r8 = v3506;

    // 0x14125fa2a: mov r15, qword ptr [rbp - 0x70]
    r15 = v2794;

    // 0x14125fa3e: mov rax, qword ptr [rbp - 0xa8]
    rax = v3061;

    // 0x14125fa62: mov r11, qword ptr [rbp - 0x20]
    r11 = v2909;

    // 0x14125fa66: imul rcx, r11
    rcx = v4669;

    // 0x14125fa7a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2877;

    // 0x14125fa82: add rsi, r10
    rsi = v4620;

    // 0x14125fa99: mov r14, qword ptr [rbp - 0x30]
    r14 = v3022;

    // 0x14125fa9d: mov rdi, r14
    rdi = v4753;

    // 0x14125faa7: mov rcx, rdi
    rcx = v4764;

    // 0x14125faae: mov rsi, rdi
    rsi = v4764;

    // 0x14125fac2: mov r9, r14
    r9 = v4753;

    // 0x14125facc: mov rcx, r9
    rcx = v4804;

    // 0x14125fad3: mov rax, r9
    rax = v4804;

    // 0x14125fb05: mov rdi, r14
    rdi = v4753;

    // 0x14125fb0f: mov rcx, rdi
    rcx = v4883;

    // 0x14125fb16: mov r8, rdi
    r8 = v4883;

    // 0x14125fb41: mov r8, r14
    r8 = v4753;

    // 0x14125fb4b: mov rcx, r8
    rcx = v4950;

    // 0x14125fb52: mov r9, r8
    r9 = v4950;

    // 0x14125fb86: mov r8, r14
    r8 = v4753;

    // 0x14125fb90: mov rcx, r8
    rcx = v5033;

    // 0x14125fb97: mov r9, r8
    r9 = v5033;

    // 0x14125fbba: mov rax, qword ptr [rbp - 8]
    rax = v4038;

    // 0x14125fbbe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4065;

    // 0x14125fbc9: mov r9, rcx
    r9 = v5103;

    // 0x14125fbd6: mov rdi, r10
    rdi = v5101;

    // 0x14125fbd9: xor rdi, rax
    rdi = v5107;

    // 0x14125fbe0: mov rcx, rdi
    rcx = v5118;

    // 0x14125fbe7: mov r8, rdi
    r8 = v5118;

    // 0x14125fc09: mov rsi, r10
    rsi = v5101;

    // 0x14125fc0c: xor rsi, rax
    rsi = v5176;

    // 0x14125fc13: mov rcx, rsi
    rcx = v5187;

    // 0x14125fc1a: mov rdi, rsi
    rdi = v5187;

    // 0x14125fc32: mov r14, r11
    r14 = v4694;

    // 0x14125fc46: sub rsi, rdx
    rsi = v5253;

    // 0x14125fc49: imul rsi, rax
    rsi = v5255;

    // 0x14125fc70: mov r9, r10
    r9 = v5101;

    // 0x14125fc73: mov r11, r10
    r11 = v5101;

    // 0x14125fc76: xor r9, rdi
    r9 = v5303;

    // 0x14125fc7d: mov rcx, r9
    rcx = v5316;

    // 0x14125fc84: mov r10, r9
    r10 = v5316;

    // 0x14125fcbf: mov r9, r11
    r9 = v5307;

    // 0x14125fcc6: xor r9, rdi
    r9 = v5401;

    // 0x14125fccd: mov rcx, r9
    rcx = v5423;

    // 0x14125fcd4: mov r10, r9
    r10 = v5423;

    // 0x14125fce5: mov rdi, r14
    rdi = v5233;

    // 0x14125fd12: mov r10, rcx
    r10 = v5515;

    // 0x14125fd23: mov rdi, r11
    rdi = v5307;

    // 0x14125fd26: xor rdi, rax
    rdi = v5535;

    // 0x14125fd2d: mov rcx, rdi
    rcx = v5546;

    // 0x14125fd34: mov r9, rdi
    r9 = v5546;

    // 0x14125fd4f: add rsi, rdx
    rsi = v5263;

    // 0x14125fd52: mov rax, r9
    rax = v5586;

    // 0x14125fd73: mov r12, qword ptr [rbp - 0x38]
    r12 = v3035;

    // 0x14125fd77: mov rdx, r12
    rdx = v5638;

    // 0x14125fd7a: xor rdx, rax
    rdx = t15;

    // 0x14125fd7d: imul rdx, rax
    rdx = t16;

    // 0x14125fd81: mov rcx, rdx
    rcx = v5649;

    // 0x14125fd84: shr rcx, 0x3c
    rcx = t17;

    // 0x14125fd88: mov r8, rdx
    r8 = v5649;

    // 0x14125fd8b: shr r8, 0x20
    r8 = t18;

    // 0x14125fd8f: shr r8, cl
    r8 = t19;

    // 0x14125fd92: add rdi, rsi
    rdi = v5604;

    // 0x14125fd95: xor r8, rdx
    r8 = t20;

    // 0x14125fd98: imul r8, rax
    r8 = t21;

    // 0x14125fda6: mov rsi, r12
    rsi = v5638;

    // 0x14125fda9: xor rsi, rdx
    rsi = t22;

    // 0x14125fdac: imul rsi, rdx
    rsi = t23;

    // 0x14125fdb0: mov rcx, rsi
    rcx = v5708;

    // 0x14125fdb3: shr rcx, 0x3c
    rcx = t24;

    // 0x14125fdb7: mov rax, rsi
    rax = v5708;

    // 0x14125fdba: shr rax, 0x20
    rax = t25;

    // 0x14125fdbe: shr rax, cl
    rax = t26;

    // 0x14125fdc1: xor rax, rsi
    rax = t27;

    // 0x14125fdc4: imul rax, rdx
    rax = t28;

    // 0x14125fdc8: xor r8, rax
    r8 = t29;

    // 0x14125fdd5: xor rdx, r8
    rdx = t30;

    // 0x14125fde2: mov r9, r12
    r9 = v5638;

    // 0x14125fde5: xor r9, r8
    r9 = t31;

    // 0x14125fde8: imul r9, r8
    r9 = t32;

    // 0x14125fdec: mov rcx, r9
    rcx = v5775;

    // 0x14125fdef: shr rcx, 0x3c
    rcx = t33;

    // 0x14125fdf3: mov rsi, r9
    rsi = v5775;

    // 0x14125fdf6: shr rsi, 0x20
    rsi = t34;

    // 0x14125fdfa: shr rsi, cl
    rsi = t35;

    // 0x14125fdfd: xor rsi, r9
    rsi = t36;

    // 0x14125fe00: imul rsi, r8
    rsi = t37;

    // 0x14125fe04: xor rsi, rax
    rsi = t38;

    // 0x14125fe11: mov r9, r12
    r9 = v5638;

    // 0x14125fe14: xor r9, r8
    r9 = t39;

    // 0x14125fe17: imul r9, r8
    r9 = t40;

    // 0x14125fe1b: mov rcx, r9
    rcx = v5833;

    // 0x14125fe1e: shr rcx, 0x3c
    rcx = t41;

    // 0x14125fe22: mov r10, r9
    r10 = v5833;

    // 0x14125fe25: shr r10, 0x20
    r10 = t42;

    // 0x14125fe29: shr r10, cl
    r10 = t43;

    // 0x14125fe36: xor rcx, rsi
    rcx = t44;

    // 0x14125fe39: or rcx, rdx
    rcx = t45;

    // 0x14125fe3c: xor r10, r9
    r10 = t46;

    // 0x14125fe3f: imul r10, r8
    r10 = t47;

    // 0x14125fe43: xor r10, rax
    r10 = t48;

    // 0x14125fe50: xor rdx, r10
    rdx = t49;

    // 0x14125fe53: mov r11, rbx
    r11 = v4718;

    // 0x14125fe75: or rdx, rcx
    rdx = t50;

    // 0x14125fe78: sete r14b
    r14 = t51;

    // 0x14125fe86: mov r8, r12
    r8 = v5638;

    // 0x14125fe89: xor r8, rdx
    r8 = t52;

    // 0x14125fe8c: imul r8, rdx
    r8 = t53;

    // 0x14125fe90: mov rcx, r8
    rcx = v5968;

    // 0x14125fe93: shr rcx, 0x3c
    rcx = t54;

    // 0x14125fe97: mov r10, r8
    r10 = v5968;

    // 0x14125fe9a: shr r10, 0x20
    r10 = t55;

    // 0x14125fe9e: shr r10, cl
    r10 = t56;

    // 0x14125fea4: xor r10, r8
    r10 = t57;

    // 0x14125fea7: imul r10, rdx
    r10 = t58;

    // 0x14125feab: xor r10, rax
    r10 = t59;

    // 0x14125feb5: mov r8, r10
    r8 = v6015;

    // 0x14125feb8: sub r8, rdi
    r8 = t60;

    // 0x14125febb: sub r8, rsi
    r8 = v6035;

    // 0x14125fec8: mov r10, r12
    r10 = v5638;

    // 0x14125fecb: xor r10, r9
    r10 = t61;

    // 0x14125fece: imul r10, r9
    r10 = t62;

    // 0x14125fed2: mov rcx, r10
    rcx = v6062;

    // 0x14125fed5: shr rcx, 0x3c
    rcx = t63;

    // 0x14125fed9: mov rax, r10
    rax = v6062;

    // 0x14125fedc: shr rax, 0x20
    rax = t64;

    // 0x14125fee0: shr rax, cl
    rax = t65;

    // 0x14125feed: add rdx, r8
    rdx = t66;

    // 0x14125fef0: xor rax, r10
    rax = t67;

    // 0x14125fef3: imul rax, r9
    rax = t68;

    // 0x14125ff01: mov r10, r12
    r10 = v5638;

    // 0x14125ff04: xor r10, r9
    r10 = t69;

    // 0x14125ff07: imul r10, r9
    r10 = t70;

    // 0x14125ff0b: mov rcx, r10
    rcx = v6123;

    // 0x14125ff0e: shr rcx, 0x3c
    rcx = t71;

    // 0x14125ff12: mov r8, r10
    r8 = v6123;

    // 0x14125ff15: shr r8, 0x20
    r8 = t72;

    // 0x14125ff19: shr r8, cl
    r8 = t73;

    // 0x14125ff1c: xor r8, r10
    r8 = t74;

    // 0x14125ff1f: imul r8, r9
    r8 = t75;

    // 0x14125ff23: xor r8, rax
    r8 = t76;

    // 0x14125ff30: mov r10, r12
    r10 = v5638;

    // 0x14125ff33: xor r10, r9
    r10 = t77;

    // 0x14125ff36: imul r10, r9
    r10 = t78;

    // 0x14125ff3a: mov rcx, r10
    rcx = v6181;

    // 0x14125ff3d: shr rcx, 0x3c
    rcx = t79;

    // 0x14125ff41: mov r11, r10
    r11 = v6181;

    // 0x14125ff44: shr r11, 0x20
    r11 = t80;

    // 0x14125ff48: shr r11, cl
    r11 = t81;

    // 0x14125ff55: xor rcx, r8
    rcx = t82;

    // 0x14125ff58: xor r11, r10
    r11 = t83;

    // 0x14125ff5b: imul r11, r9
    r11 = t84;

    // 0x14125ff5f: xor r11, rax
    r11 = t85;

    // 0x14125ff6c: xor r8, r11
    r8 = t86;

    // 0x14125ff6f: or r8, rcx
    r8 = t87;

    // 0x14125ff7c: mov r10, r12
    r10 = v5638;

    // 0x14125ff7f: xor r10, r9
    r10 = t88;

    // 0x14125ff82: imul r10, r9
    r10 = t89;

    // 0x14125ff86: mov rcx, r10
    rcx = v6264;

    // 0x14125ff89: shr rcx, 0x3c
    rcx = t90;

    // 0x14125ff8d: mov r11, r10
    r11 = v6264;

    // 0x14125ff90: shr r11, 0x20
    r11 = t91;

    // 0x14125ff94: shr r11, cl
    r11 = t92;

    // 0x14125ff97: xor r11, r10
    r11 = t93;

    // 0x14125ff9a: imul r11, r9
    r11 = t94;

    // 0x14125ff9e: xor r11, rax
    r11 = t95;

    // 0x14125ffab: xor rcx, r11
    rcx = t96;

    // 0x14125ffb5: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3280;

    // 0x14125ffc0: add r9, rdi
    r9 = v5678;

    // 0x14125ffdc: or rcx, r8
    rcx = t97;

    // 0x14125ffe5: sete r13b
    r13 = t98;

    // 0x14125fff6: mov r8, r12
    r8 = v5638;

    // 0x14125fff9: xor r8, r11
    r8 = t99;

    // 0x14125fffc: imul r8, r11
    r8 = t100;

    // 0x141260000: mov rcx, r8
    rcx = v6401;

    // 0x141260003: mov rbx, r8
    rbx = v6401;

    // 0x141260006: shr rcx, 0x3c
    rcx = t101;

    // 0x14126000a: shr r8, 0x20
    r8 = t102;

    // 0x14126000e: shr r8, cl
    r8 = t103;

    // 0x141260011: xor r8, rbx
    r8 = t104;

    // 0x141260014: imul r8, r11
    r8 = t105;

    // 0x141260018: xor r8, rax
    r8 = t106;

    // 0x141260022: mov rax, r8
    rax = v6441;

    // 0x141260025: sub rax, rdi
    rax = t107;

    // 0x141260028: sub rax, rsi
    rax = v6461;

    // 0x14126002b: sub rax, rdx
    rax = v6469;

    // 0x14126002e: sub rax, r10
    rax = v6477;

    // 0x14126003b: add rcx, rax
    rcx = t108;

    // 0x141260045: add r9, r10
    r9 = v6503;

    // 0x141260059: add rax, rcx
    rax = v6521;

    // 0x141260069: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3304;

    // 0x141260070: mov rdx, r10
    rdx = v6569;

    // 0x141260084: mov rcx, rdx
    rcx = v6573;

    // 0x141260087: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3022;

    // 0x14126008e: imul rcx, qword ptr [rbp - 0x10]
    rcx = v6590;

    // 0x141260096: sub rax, rcx
    rax = v6582;

    // 0x14126009e: mov rsi, qword ptr [rbp - 8]
    rsi = v5307;

    // 0x1412600a2: sub rsi, rcx
    rsi = v6622;

    // 0x1412600af: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2980;

    // 0x1412600b3: imul rdx, rdi
    rdx = t109;

    // 0x1412600b7: sub rdi, rcx
    rdi = v6634;

    // 0x1412600ba: sub rdx, rcx
    rdx = v6636;

    // 0x1412600c1: sub rsi, rax
    rsi = v6624;

    // 0x1412600c4: sub rdi, rax
    rdi = v6640;

    // 0x1412600c7: sub rdx, rax
    rdx = v6648;

    // 0x1412600ca: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5924;

    // 0x1412600d2: add r9, rsi
    r9 = v6684;

    // 0x1412600d5: sub rdi, rsi
    rdi = v6666;

    // 0x1412600d8: sub rdx, rsi
    rdx = v6674;

    // 0x1412600e2: mov rax, r14
    rax = v5997;

    // 0x1412600e5: or rax, qword ptr [rbp - 0x18]
    rax = v6355;

    // 0x1412600ed: mov r12, rax
    r12 = v6725;

    // 0x1412600f4: add r9, rdi
    r9 = v6732;

    // 0x1412600f7: sub rdx, rdi
    rdx = v6704;

    // 0x141260102: add rdx, r9
    rdx = v6749;

    // 0x14126010a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2941;

    // 0x141260116: mov rax, qword ptr [rbp - 0x58]
    rax = v5290;

    // 0x141260130: mov rax, qword ptr [rbp - 0x110]
    rax = v3009;

    // 0x141260137: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3113;

    // 0x14126013e: sub rax, rcx
    rax = t110;

    // 0x141260141: mov rsi, rbx
    rsi = v6682;

    // 0x141260144: or rsi, r13
    rsi = v6383;

    // 0x141260147: or rsi, r12
    rsi = v6736;

    // 0x14126014e: or r11, rsi
    r11 = v6869;

    // 0x141260155: add r11, rcx
    r11 = v6850;

    // 0x141260158: mov rcx, r10
    rcx = v6569;

    // 0x14126015b: mov rdi, r10
    rdi = v6569;

    // 0x14126015e: mov r12, qword ptr [rbp - 0x98]
    r12 = v3126;

    // 0x141260165: or rdi, r12
    rdi = v6906;

    // 0x141260168: lea r9, [r10 + r12]
    r9 = v6906;

    // 0x14126016c: mov r10, r9
    r10 = v6915;

    // 0x14126017c: mov r15, rcx
    r15 = v6902;

    // 0x141260182: and r10, rdi
    r10 = t111;

    // 0x141260185: shr r12, 0x23
    r12 = t112;

    // 0x14126018f: or eax, r12d
    rax = t113;

    // 0x141260195: adc ecx, r12d
    rcx = t114;

    // 0x14126019e: sbb ecx, eax
    rcx = t115;

    // 0x1412601a0: shl rcx, 0x23
    rcx = t116;

    // 0x1412601a4: or rcx, r9
    rcx = v7010;

    // 0x1412601a7: mov rax, rcx
    rax = v7017;

    // 0x1412601b4: imul rdi, rcx
    rdi = t117;

    // 0x1412601b8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3074;

    // 0x1412601bc: sub rax, rcx
    rax = t118;

    // 0x1412601bf: mov r8, qword ptr [rbp - 0x10]
    r8 = v5235;

    // 0x1412601c3: imul rax, r8
    rax = v7034;

    // 0x1412601c7: sub rdi, rcx
    rdi = t119;

    // 0x1412601ca: sub rdi, rax
    rdi = t120;

    // 0x1412601cd: mov r9, qword ptr [rbp - 0x20]
    r9 = v5515;

    // 0x1412601d5: add rdi, rax
    rdi = v7044;

    // 0x1412601d8: add rcx, rdi
    rcx = t121;

    // 0x1412601db: neg rdi
    rdi = t122;

    // 0x1412601e2: add rdi, rcx
    rdi = v7078;

    // 0x1412601e5: mov rax, r9
    rax = v7064;

    // 0x1412601e8: or rax, r8
    rax = v7042;

    // 0x1412601ef: mov r10, qword ptr [rbp - 0x78]
    r10 = v3087;

    // 0x1412601f3: mov rsi, r10
    rsi = v7126;

    // 0x1412601f6: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4620;

    // 0x141260200: mov r9, rsi
    r9 = v7132;

    // 0x141260203: imul r9, rax
    r9 = v7140;

    // 0x14126020a: mov r12, r14
    r12 = v5997;

    // 0x14126020d: or r12, rbx
    r12 = v6682;

    // 0x141260210: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3465;

    // 0x141260245: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3990;

    // 0x14126024c: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4732;

    // 0x14126025f: mov r14, rax
    r14 = v7229;

    // 0x141260266: or r15, r14
    r15 = v7265;

    // 0x14126026e: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x141260275: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6533;

    // 0x141260284: sbb r14, r14
    r14 = v7279;

    // 0x14126028e: mov rdx, rax
    rdx = v7294;

    // 0x1412602a2: sub r15, r8
    r15 = v7354;

    // 0x1412602a5: add r15, r14
    r15 = v7361;

    // 0x1412602ba: sub rax, r8
    rax = v7390;

    // 0x1412602bd: add r8, r15
    r8 = v7384;

    // 0x1412602c0: sub rax, r15
    rax = v7394;

    // 0x1412602c3: add r15, r9
    r15 = v7142;

    // 0x1412602ce: add r8, rax
    r8 = v7434;

    // 0x1412602d1: sub rsi, rax
    rsi = v7426;

    // 0x1412602d9: add rsi, r8
    rsi = v7438;

    // 0x1412602e3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3139;

    // 0x1412602ea: mov rdx, qword ptr [rbp - 8]
    rdx = v5307;

    // 0x1412602ee: sub rdx, rcx
    rdx = t123;

    // 0x1412602f1: imul rdx, qword ptr [rbp - 0x68]
    rdx = v7481;

    // 0x141260308: sub rax, rcx
    rax = t124;

    // 0x14126030b: sub rax, rdx
    rax = t125;

    // 0x141260318: add rdi, rax
    rdi = t126;

    // 0x141260334: add rbx, rsi
    rbx = v7545;

    // 0x141260337: imul rbx, qword ptr [rbp - 0x10]
    rbx = v7547;

    // 0x141260351: mov r11, qword ptr [rbp - 0x80]
    r11 = v5924;

    // 0x141260359: sub rsi, r9
    rsi = v7559;

    // 0x14126036d: or r11, qword ptr [rbp - 0x90]
    r11 = v2941;

    // 0x141260374: mov rax, r11
    rax = v7609;

    // 0x141260377: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5997;

    // 0x14126037e: or rax, r13
    rax = v7618;

    // 0x141260381: mov r8, qword ptr [rbp - 0x40]
    r8 = v5496;

    // 0x141260385: or rax, r8
    rax = v7627;

    // 0x14126039a: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3100;

    // 0x1412603a1: imul r14, rdx
    r14 = t127;

    // 0x1412603a5: imul rax, rdx
    rax = v7647;

    // 0x1412603b7: imul r12, rax
    r12 = t128;

    // 0x1412603bb: add r12, r14
    r12 = t129;

    // 0x1412603cc: imul r15, rdx
    r15 = t130;

    // 0x1412603d0: add r14, r15
    r14 = t131;

    // 0x1412603d3: imul rax, rcx
    rax = t132;

    // 0x1412603e1: add rcx, r14
    rcx = t133;

    // 0x1412603ee: imul r14, rdx
    r14 = t134;

    // 0x1412603f2: add rcx, rax
    rcx = t135;

    // 0x1412603f5: add r14, rax
    r14 = t136;

    // 0x1412603f8: mov r15, qword ptr [rbp - 0x18]
    r15 = v6355;

    // 0x141260400: add r12, rcx
    r12 = v7665;

    // 0x141260403: sub r14, rcx
    r14 = v7722;

    // 0x141260406: mov rax, qword ptr [rbp - 0x28]
    rax = v6383;

    // 0x14126040e: add r14, r12
    r14 = v7736;

    // 0x141260411: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x14126041f: or r11, rax
    r11 = v7752;

    // 0x141260422: mov r14, rax
    r14 = v7752;

    // 0x141260425: mov r12, qword ptr [rbp - 0x30]
    r12 = v6725;

    // 0x141260429: or r11, r12
    r11 = v7788;

    // 0x14126042c: or r11, qword ptr [rbp - 0x50]
    r11 = v5379;

    // 0x141260430: mov rax, qword ptr [rbp - 0x58]
    rax = v5290;

    // 0x141260434: or rax, r8
    rax = v7804;

    // 0x14126043a: mov rcx, rax
    rcx = v7813;

    // 0x141260447: imul rax, rcx
    rax = v7822;

    // 0x141260458: imul rcx, qword ptr [rbp - 0x98]
    rcx = v3126;

    // 0x141260467: mov r11, rdx
    r11 = v7766;

    // 0x14126046a: add rdi, qword ptr [rbp - 8]
    rdi = v7489;

    // 0x141260478: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3139;

    // 0x14126047f: imul rax, rcx
    rax = t137;

    // 0x141260483: add rcx, rdi
    rcx = t138;

    // 0x141260486: sub rax, rdi
    rax = t139;

    // 0x141260489: neg rdi
    rdi = t140;

    // 0x141260490: add rcx, rdi
    rcx = v7871;

    // 0x141260493: sub rax, rdi
    rax = v7879;

    // 0x14126049a: add rax, rcx
    rax = v7899;

    // 0x1412604a4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5586;

    // 0x1412604ab: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6015;

    // 0x1412604b2: sub rdx, rcx
    rdx = t141;

    // 0x1412604bf: add rax, rdx
    rax = t142;

    // 0x1412604c6: add rax, rcx
    rax = v7938;

    // 0x1412604da: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6441;

    // 0x1412604e1: sub rdx, rax
    rdx = t143;

    // 0x1412604e4: sub rdx, rcx
    rdx = v7988;

    // 0x1412604e7: mov r8, rdx
    r8 = v7996;

    // 0x1412604f4: add rdx, r8
    rdx = t144;

    // 0x1412604fe: add rax, rcx
    rax = v8016;

    // 0x141260512: add rcx, rdx
    rcx = v8034;

    // 0x14126052b: sub rsi, r10
    rsi = v7587;

    // 0x14126053f: sub rsi, rcx
    rsi = v8071;

    // 0x141260553: sub rsi, rdx
    rsi = v8093;

    // 0x141260567: add rax, qword ptr [rbp - 0xa8]
    rax = v3061;

    // 0x141260571: add rax, r9
    rax = v8145;

    // 0x141260574: add rax, r10
    rax = v8153;

    // 0x141260577: add rax, rcx
    rax = v8161;

    // 0x14126057a: add rax, rdx
    rax = v8169;

    // 0x14126057d: add rax, r8
    rax = v8177;

    // 0x141260591: mov r12, r11
    r12 = v7853;

    // 0x14126059b: pop rbp
    rbp = v2057;

    // 0x1404176a9: mov rsp, r12
    rsp = v8211;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6780;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6894;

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
    r9 = v7098;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7458;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7758;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7838;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7919;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8245;

    // 0x14014ff7b: mov rax, rcx
    rax = v8239;

    // 0x14014ff88: mov r10, rsi
    r10 = v8373;

    // 0x14014ff8b: imul r10, r8
    r10 = t145;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8381;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t146;

    // 0x14014ff96: mov rcx, r10
    rcx = v8381;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t147;

    // 0x14014ff9d: shr rbx, cl
    rbx = t148;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8295;

    // 0x14014ffa3: xor rbx, r10
    rbx = t149;

    // 0x14014ffa6: imul rbx, r8
    rbx = t150;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t151;

    // 0x14014ffb1: or rax, r9
    rax = v8269;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t152;

    // 0x14014ffc9: neg rcx
    rcx = t153;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t154;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t155;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t156;

    // 0x14014fff8: imul rdx, rbx
    rdx = t157;

    // 0x140150003: sub r9, rdx
    r9 = t158;

    // 0x140150006: mov rdx, rax
    rdx = v8437;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t159;
    *(uint8_t*)0x7fff001fee4e = t160;
    *(uint8_t*)0x7fff001fee4d = t161;
    *(uint8_t*)0x7fff001fee4c = t162;
    *(uint8_t*)0x7fff001fee4b = t163;
    *(uint8_t*)0x7fff001fee4a = t164;
    *(uint8_t*)0x7fff001fee49 = t165;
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
    *(uint8_t*)0x7fff001fee77 = t166;
    *(uint8_t*)0x7fff001fee76 = t167;
    *(uint8_t*)0x7fff001fee75 = t168;
    *(uint8_t*)0x7fff001fee74 = t169;
    *(uint8_t*)0x7fff001fee73 = t170;
    *(uint8_t*)0x7fff001fee72 = t171;
    *(uint8_t*)0x7fff001fee71 = t172;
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
    *(uint8_t*)0x7fff001fee97 = t173;
    *(uint8_t*)0x7fff001fee96 = t174;
    *(uint8_t*)0x7fff001fee95 = t175;
    *(uint8_t*)0x7fff001fee94 = t176;
    *(uint8_t*)0x7fff001fee93 = t177;
    *(uint8_t*)0x7fff001fee92 = t178;
    *(uint8_t*)0x7fff001fee91 = t179;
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
    *(uint8_t*)0x7fff001feecf = t180;
    *(uint8_t*)0x7fff001feece = t181;
    *(uint8_t*)0x7fff001feecd = t182;
    *(uint8_t*)0x7fff001feecc = t183;
    *(uint8_t*)0x7fff001feecb = t184;
    *(uint8_t*)0x7fff001feeca = t185;
    *(uint8_t*)0x7fff001feec9 = t186;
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
    *(uint8_t*)0x7fff001fee27 = t187;
    *(uint8_t*)0x7fff001fee26 = t188;
    *(uint8_t*)0x7fff001fee25 = t189;
    *(uint8_t*)0x7fff001fee24 = t190;
    *(uint8_t*)0x7fff001fee23 = t191;
    *(uint8_t*)0x7fff001fee22 = t192;
    *(uint8_t*)0x7fff001fee21 = t193;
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
    *(uint8_t*)0x7fff001fef2f = t194;
    *(uint8_t*)0x7fff001fef2e = t195;
    *(uint8_t*)0x7fff001fef2d = t196;
    *(uint8_t*)0x7fff001fef2c = t197;
    *(uint8_t*)0x7fff001fef2b = t198;
    *(uint8_t*)0x7fff001fef2a = t199;
    *(uint8_t*)0x7fff001fef29 = t200;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t201;
    *(uint8_t*)0x7fff001fef3e = t202;
    *(uint8_t*)0x7fff001fef3d = t203;
    *(uint8_t*)0x7fff001fef3c = t204;
    *(uint8_t*)0x7fff001fef3b = t205;
    *(uint8_t*)0x7fff001fef3a = t206;
    *(uint8_t*)0x7fff001fef39 = t207;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t208;
    *(uint8_t*)0x7fff001fef46 = t209;
    *(uint8_t*)0x7fff001fef45 = t210;
    *(uint8_t*)0x7fff001fef44 = t211;
    *(uint8_t*)0x7fff001fef43 = t212;
    *(uint8_t*)0x7fff001fef42 = t213;
    *(uint8_t*)0x7fff001fef41 = t214;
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
    *(uint8_t*)0x7fff001fef67 = t215;
    *(uint8_t*)0x7fff001fef66 = t216;
    *(uint8_t*)0x7fff001fef65 = t217;
    *(uint8_t*)0x7fff001fef64 = t218;
    *(uint8_t*)0x7fff001fef63 = t219;
    *(uint8_t*)0x7fff001fef62 = t220;
    *(uint8_t*)0x7fff001fef61 = t221;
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
    *(uint8_t*)0x7fff001fef97 = t222;
    *(uint8_t*)0x7fff001fef96 = t223;
    *(uint8_t*)0x7fff001fef95 = t224;
    *(uint8_t*)0x7fff001fef94 = t225;
    *(uint8_t*)0x7fff001fef93 = t226;
    *(uint8_t*)0x7fff001fef92 = t227;
    *(uint8_t*)0x7fff001fef91 = t228;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t229;
    *(uint8_t*)0x7fff001fef9e = t230;
    *(uint8_t*)0x7fff001fef9d = t231;
    *(uint8_t*)0x7fff001fef9c = t232;
    *(uint8_t*)0x7fff001fef9b = t233;
    *(uint8_t*)0x7fff001fef9a = t234;
    *(uint8_t*)0x7fff001fef99 = t235;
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
    *(uint8_t*)0x7fff001fefb7 = t236;
    *(uint8_t*)0x7fff001fefb6 = t237;
    *(uint8_t*)0x7fff001fefb5 = t238;
    *(uint8_t*)0x7fff001fefb4 = t239;
    *(uint8_t*)0x7fff001fefb3 = t240;
    *(uint8_t*)0x7fff001fefb2 = t241;
    *(uint8_t*)0x7fff001fefb1 = t242;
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

    // 0x140454f15: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d8a53a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d8a54b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14125f49b: push rbp
    *(uint8_t*)0x7fff001fee37 = t215;
    *(uint8_t*)0x7fff001fee36 = t216;
    *(uint8_t*)0x7fff001fee35 = t217;
    *(uint8_t*)0x7fff001fee34 = t218;
    *(uint8_t*)0x7fff001fee33 = t219;
    *(uint8_t*)0x7fff001fee32 = t220;
    *(uint8_t*)0x7fff001fee31 = t221;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14125f4d0: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x14125f4f1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xff5e2dbdf73a4dff;

    // 0x14125f504: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xff5e2dbdf73a4e00;

    // 0x14125f50e: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x2d;
    *(uint8_t*)0x7fff001fed86 = 0x75;
    *(uint8_t*)0x7fff001fed85 = 0x1;
    *(uint8_t*)0x7fff001fed84 = 0x38;
    *(uint8_t*)0x7fff001fed83 = 0x90;
    *(uint8_t*)0x7fff001fed82 = 0xa4;
    *(uint8_t*)0x7fff001fed81 = 0x50;
    *(uint64_t*)0x7fff001fed80 = v2879;

    // 0x14125f522: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x2701b1d86e200b06;

    // 0x14125f52c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2909;

    // 0x14125f53d: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x2701b1d86e200b05;

    // 0x14125f544: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2941;

    // 0x14125f554: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x14125f561: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t250;
    *(uint8_t*)0x7fff001fedd6 = t251;
    *(uint8_t*)0x7fff001fedd5 = t252;
    *(uint8_t*)0x7fff001fedd4 = t253;
    *(uint8_t*)0x7fff001fedd3 = t254;
    *(uint8_t*)0x7fff001fedd2 = t255;
    *(uint8_t*)0x7fff001fedd1 = t256;
    *(uint64_t*)0x7fff001fedd0 = v2980;

    // 0x14125f570: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t257;
    *(uint8_t*)0x7fff001fed26 = t258;
    *(uint8_t*)0x7fff001fed25 = t259;
    *(uint8_t*)0x7fff001fed24 = t260;
    *(uint8_t*)0x7fff001fed23 = t261;
    *(uint8_t*)0x7fff001fed22 = t262;
    *(uint8_t*)0x7fff001fed21 = t263;
    *(uint64_t*)0x7fff001fed20 = v3009;

    // 0x14125f57c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3022;

    // 0x14125f588: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t264;
    *(uint8_t*)0x7fff001fedfe = t265;
    *(uint8_t*)0x7fff001fedfd = t266;
    *(uint8_t*)0x7fff001fedfc = t267;
    *(uint8_t*)0x7fff001fedfb = t268;
    *(uint8_t*)0x7fff001fedfa = t269;
    *(uint8_t*)0x7fff001fedf9 = t270;
    *(uint64_t*)0x7fff001fedf8 = v3035;

    // 0x14125f594: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3048;

    // 0x14125f5a0: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3061;

    // 0x14125f5af: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t271;
    *(uint8_t*)0x7fff001fedce = t272;
    *(uint8_t*)0x7fff001fedcd = t273;
    *(uint8_t*)0x7fff001fedcc = t274;
    *(uint8_t*)0x7fff001fedcb = t275;
    *(uint8_t*)0x7fff001fedca = t276;
    *(uint8_t*)0x7fff001fedc9 = t277;
    *(uint64_t*)0x7fff001fedc8 = v3074;

    // 0x14125f5bb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3087;

    // 0x14125f5c7: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t278;
    *(uint8_t*)0x7fff001fed1e = t279;
    *(uint8_t*)0x7fff001fed1d = t280;
    *(uint8_t*)0x7fff001fed1c = t281;
    *(uint8_t*)0x7fff001fed1b = t282;
    *(uint8_t*)0x7fff001fed1a = t283;
    *(uint8_t*)0x7fff001fed19 = t284;
    *(uint64_t*)0x7fff001fed18 = v3100;

    // 0x14125f5d6: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t285;
    *(uint8_t*)0x7fff001fed2e = t286;
    *(uint8_t*)0x7fff001fed2d = t287;
    *(uint8_t*)0x7fff001fed2c = t288;
    *(uint8_t*)0x7fff001fed2b = t289;
    *(uint8_t*)0x7fff001fed2a = t290;
    *(uint8_t*)0x7fff001fed29 = t291;
    *(uint64_t*)0x7fff001fed28 = v3113;

    // 0x14125f5e5: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t292;
    *(uint8_t*)0x7fff001fed9e = t293;
    *(uint8_t*)0x7fff001fed9d = t294;
    *(uint8_t*)0x7fff001fed9c = t295;
    *(uint8_t*)0x7fff001fed9b = t296;
    *(uint8_t*)0x7fff001fed9a = t297;
    *(uint8_t*)0x7fff001fed99 = t298;
    *(uint64_t*)0x7fff001fed98 = v3126;

    // 0x14125f5f4: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t299;
    *(uint8_t*)0x7fff001fed96 = t300;
    *(uint8_t*)0x7fff001fed95 = t301;
    *(uint8_t*)0x7fff001fed94 = t302;
    *(uint8_t*)0x7fff001fed93 = t303;
    *(uint8_t*)0x7fff001fed92 = t304;
    *(uint8_t*)0x7fff001fed91 = t305;
    *(uint64_t*)0x7fff001fed90 = v3139;

    // 0x14125f605: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v3087;

    // 0x14125f669: cmp r15, r9
    *(bytes<0>*)<sym> = 0x7eb5360eefea417a;

    // 0x14125f698: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3304;

    // 0x14125f6a9: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x24;

    // 0x14125f6c0: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f71d: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t306;
    *(uint8_t*)0x7fff001fedde = t307;
    *(uint8_t*)0x7fff001feddd = t308;
    *(uint8_t*)0x7fff001feddc = t309;
    *(uint8_t*)0x7fff001feddb = t310;
    *(uint8_t*)0x7fff001fedda = t311;
    *(uint8_t*)0x7fff001fedd9 = t312;
    *(uint64_t*)0x7fff001fedd8 = v3506;

    // 0x14125f729: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3465;

    // 0x14125f740: cmp r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f748: cmp bl, r8b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x14125f74e: mov ebx, r9d
    *(bytes<0>*)<sym> = t313;

    // 0x14125f76c: lea r10d, [r9 + r8]
    *(bytes<0>*)<sym> = t313;

    // 0x14125f77b: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f787: test r8b, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f7a9: mov dword ptr [rbp - 0x50], r14d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14125f817: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x45;
    *(uint8_t*)0x7fff001fedc6 = 0xfe;
    *(uint8_t*)0x7fff001fedc5 = 0x1d;
    *(uint8_t*)0x7fff001fedc4 = 0xf5;
    *(uint8_t*)0x7fff001fedc3 = 0xb8;
    *(uint8_t*)0x7fff001fedc2 = 0x9e;
    *(uint8_t*)0x7fff001fedc1 = 0x9e;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x14125f876: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3280;

    // 0x14125f881: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x7;
    *(uint8_t*)0x7fff001fed3e = 0x74;
    *(uint8_t*)0x7fff001fed3d = 0x32;
    *(uint8_t*)0x7fff001fed3c = 0x7d;
    *(uint8_t*)0x7fff001fed3b = 0xb2;
    *(uint8_t*)0x7fff001fed3a = 0xc1;
    *(uint8_t*)0x7fff001fed39 = 0x31;
    *(uint64_t*)0x7fff001fed38 = v3990;

    // 0x14125f8a8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4038;

    // 0x14125f8b3: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4065;

    // 0x14125f8be: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x14125f8d3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4104;

    // 0x14125f8f8: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4150;

    // 0x14125f93a: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f942: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f96a: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f973: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f9b7: cmp qword ptr [rbp - 0x48], rax
    *(bytes<0>*)<sym> = v4104;

    // 0x14125f9be: cmp r12, rax
    *(bytes<0>*)<sym> = v4170;

    // 0x14125f9cd: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125f9e3: mov word ptr [rdi + r8], bx
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint16_t*)0x7fff001fed78 = 0x0;

    // 0x14125f9ef: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125fa48: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x6f;
    *(uint8_t*)0x7fff001fed5e = 0x9b;
    *(uint8_t*)0x7fff001fed5d = 0x96;
    *(uint8_t*)0x7fff001fed5c = 0x7c;
    *(uint8_t*)0x7fff001fed5b = 0xcf;
    *(uint8_t*)0x7fff001fed5a = 0x4f;
    *(uint8_t*)0x7fff001fed59 = 0x29;
    *(uint64_t*)0x7fff001fed58 = v4620;

    // 0x14125fa88: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v4732;

    // 0x14125fbb7: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd221fb4b5d30402f;

    // 0x14125fbf4: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5147;

    // 0x14125fc38: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5235;

    // 0x14125fc62: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5290;

    // 0x14125fcab: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5379;

    // 0x14125fcc2: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v5307;

    // 0x14125fcfa: cmp r10, rax
    *(bytes<0>*)<sym> = 0xff0229e9cde5581e;

    // 0x14125fd00: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5496;

    // 0x14125fd15: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5515;

    // 0x14125fd48: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x5d;
    *(uint8_t*)0x7fff001fed4e = 0x5d;
    *(uint8_t*)0x7fff001fed4d = 0x22;
    *(uint8_t*)0x7fff001fed4c = 0xa;
    *(uint8_t*)0x7fff001fed4b = 0xcf;
    *(uint8_t*)0x7fff001fed4a = 0x2;
    *(uint8_t*)0x7fff001fed49 = 0x5d;
    *(uint64_t*)0x7fff001fed48 = v5586;

    // 0x14125fe6a: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5924;

    // 0x14125feae: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t314;
    *(uint8_t*)0x7fff001fed66 = t315;
    *(uint8_t*)0x7fff001fed65 = t316;
    *(uint8_t*)0x7fff001fed64 = t317;
    *(uint8_t*)0x7fff001fed63 = t318;
    *(uint8_t*)0x7fff001fed62 = t319;
    *(uint8_t*)0x7fff001fed61 = t320;
    *(uint64_t*)0x7fff001fed60 = v6015;

    // 0x14125ffd4: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6355;

    // 0x14126001b: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t321;
    *(uint8_t*)0x7fff001fed6e = t322;
    *(uint8_t*)0x7fff001fed6d = t323;
    *(uint8_t*)0x7fff001fed6c = t324;
    *(uint8_t*)0x7fff001fed6b = t325;
    *(uint8_t*)0x7fff001fed6a = t326;
    *(uint8_t*)0x7fff001fed69 = t327;
    *(uint64_t*)0x7fff001fed68 = v6441;

    // 0x14126005c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x2c;
    *(uint8_t*)0x7fff001fedfe = 0xd6;
    *(uint8_t*)0x7fff001fedfd = 0x7d;
    *(uint8_t*)0x7fff001fedfc = 0x3d;
    *(uint8_t*)0x7fff001fedfb = 0xbf;
    *(uint8_t*)0x7fff001fedfa = 0x87;
    *(uint8_t*)0x7fff001fedf9 = 0xe;
    *(uint64_t*)0x7fff001fedf8 = v6533;

    // 0x1412600db: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5997;

    // 0x1412600f0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6725;

    // 0x1412600fa: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6383;

    // 0x14126011e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6805;

    // 0x14126018f: or eax, r12d
    *(bytes<0>*)<sym> = t328;

    // 0x141260192: cmp r10, r15
    *(bytes<0>*)<sym> = v6938;

    // 0x141260195: adc ecx, r12d
    *(bytes<0>*)<sym> = t329;

    // 0x14126019b: cmp r10, r9
    *(bytes<0>*)<sym> = v6938;

    // 0x14126019e: sbb ecx, eax
    *(bytes<0>*)<sym> = t330;

    // 0x1412601eb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7108;

    // 0x14126022d: cmp eax, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141260233: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x7;

    // 0x141260253: mov qword ptr [r14 + rbx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7241;

    // 0x14126026c: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141260279: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0x2c;
    *(uint8_t*)0x7fff001fee46 = 0xd6;
    *(uint8_t*)0x7fff001fee45 = 0x7d;
    *(uint8_t*)0x7fff001fee44 = 0x3d;
    *(uint8_t*)0x7fff001fee43 = 0xbf;
    *(uint8_t*)0x7fff001fee42 = 0x87;
    *(uint8_t*)0x7fff001fee41 = 0xe;
    *(uint64_t*)0x7fff001fee40 = v7296;

    // 0x14126027c: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6780;

    // 0x141260280: mov qword ptr [rax + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t331;
    *(uint8_t*)0x7fff001fee76 = t332;
    *(uint8_t*)0x7fff001fee75 = t333;
    *(uint8_t*)0x7fff001fee74 = t334;
    *(uint8_t*)0x7fff001fee73 = t335;
    *(uint8_t*)0x7fff001fee72 = t336;
    *(uint8_t*)0x7fff001fee71 = t337;
    *(uint64_t*)0x7fff001fee70 = v6894;

    // 0x141260287: mov qword ptr [rax + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t338;
    *(uint8_t*)0x7fff001fef2e = t339;
    *(uint8_t*)0x7fff001fef2d = t340;
    *(uint8_t*)0x7fff001fef2c = t341;
    *(uint8_t*)0x7fff001fef2b = t342;
    *(uint8_t*)0x7fff001fef2a = t343;
    *(uint8_t*)0x7fff001fef29 = t344;
    *(uint64_t*)0x7fff001fef28 = v7098;

    // 0x1412602dc: mov qword ptr [rdx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7458;

    // 0x1412602f6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t345;
    *(uint8_t*)0x7fff001fee2e = t346;
    *(uint8_t*)0x7fff001fee2d = t347;
    *(uint8_t*)0x7fff001fee2c = t348;
    *(uint8_t*)0x7fff001fee2b = t349;
    *(uint8_t*)0x7fff001fee2a = t350;
    *(uint8_t*)0x7fff001fee29 = t351;
    *(uint64_t*)0x7fff001fee28 = v7489;

    // 0x141260418: mov qword ptr [rdx + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t352;
    *(uint8_t*)0x7fff001fef3e = t353;
    *(uint8_t*)0x7fff001fef3d = t354;
    *(uint8_t*)0x7fff001fef3c = t355;
    *(uint8_t*)0x7fff001fef3b = t356;
    *(uint8_t*)0x7fff001fef3a = t357;
    *(uint8_t*)0x7fff001fef39 = t358;
    *(uint64_t*)0x7fff001fef38 = v7758;

    // 0x141260460: mov qword ptr [rdx + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t359;
    *(uint8_t*)0x7fff001fef9e = t360;
    *(uint8_t*)0x7fff001fef9d = t361;
    *(uint8_t*)0x7fff001fef9c = t362;
    *(uint8_t*)0x7fff001fef9b = t363;
    *(uint8_t*)0x7fff001fef9a = t364;
    *(uint8_t*)0x7fff001fef99 = t365;
    *(uint64_t*)0x7fff001fef98 = v7838;

    // 0x14126049d: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t366;
    *(uint8_t*)0x7fff001fefb6 = t367;
    *(uint8_t*)0x7fff001fefb5 = t368;
    *(uint8_t*)0x7fff001fefb4 = t369;
    *(uint8_t*)0x7fff001fefb3 = t370;
    *(uint8_t*)0x7fff001fefb2 = t371;
    *(uint8_t*)0x7fff001fefb1 = t372;
    *(uint64_t*)0x7fff001fefb0 = v7919;

    // 0x141260515: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8046;

    // 0x1404176ac: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x76;
    *(uint64_t*)0x7fff001fee38 = 0x1404176b1;

    // 0x1404176b9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x76;
    *(uint64_t*)0x7fff001feff8 = 0x1404176bd;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t373;
    *(uint8_t*)0x7fff001feff6 = t374;
    *(uint8_t*)0x7fff001feff5 = t375;
    *(uint8_t*)0x7fff001feff4 = t376;
    *(uint8_t*)0x7fff001feff3 = t377;
    *(uint8_t*)0x7fff001feff2 = t378;
    *(uint8_t*)0x7fff001feff1 = t379;
    *(uint64_t*)0x7fff001feff0 = v8251;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t380;
    *(uint8_t*)0x7fff001fefee = t381;
    *(uint8_t*)0x7fff001fefed = t382;
    *(uint8_t*)0x7fff001fefec = t383;
    *(uint8_t*)0x7fff001fefeb = t384;
    *(uint8_t*)0x7fff001fefea = t385;
    *(uint8_t*)0x7fff001fefe9 = t386;
    *(uint64_t*)0x7fff001fefe8 = v8259;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t387;
    *(uint8_t*)0x7fff001fefe6 = t388;
    *(uint8_t*)0x7fff001fefe5 = t389;
    *(uint8_t*)0x7fff001fefe4 = t390;
    *(uint8_t*)0x7fff001fefe3 = t391;
    *(uint8_t*)0x7fff001fefe2 = t392;
    *(uint8_t*)0x7fff001fefe1 = t393;
    *(uint64_t*)0x7fff001fefe0 = v8291;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t394;
    *(uint8_t*)0x7fff001fefde = t395;
    *(uint8_t*)0x7fff001fefdd = t396;
    *(uint8_t*)0x7fff001fefdc = t397;
    *(uint8_t*)0x7fff001fefdb = t398;
    *(uint8_t*)0x7fff001fefda = t399;
    *(uint8_t*)0x7fff001fefd9 = t400;
    *(uint64_t*)0x7fff001fefd8 = v8289;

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
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;
```

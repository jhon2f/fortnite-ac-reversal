# Devirtualized pseudocode — chain driver_1403d2dec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d2dec` |
| seed | `0x8008e87df1ab100a` |
| insns_emulated | `3708` |
| expected_insns | `1061` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bc1c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1038 |
| raw mem_writes | 6283 |
| stmts after lifting | 2309 |
| constant-only writes before fold | 1381 |
| constant-only writes after fold  | 1381 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 743 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bc1ca
```

## CSE common sub-expressions

```
    t1 = (v5018 ^ v5016)
    t2 = (v5020 * v5016)
    t3 = (v5031 >> 0x3c)
    t4 = (v5040 >> 0x20)
    t5 = (v5042 >> (zext<64>(extract<7:0>(v5033)) & 0x3f))
    t6 = (v5049 ^ v5027)
    t7 = (v5064 * v5016)
    t8 = (v5077 ^ v5075)
    t9 = (v5079 * v5075)
   t10 = (v5090 >> 0x3c)
   t11 = (v5099 >> 0x20)
   t12 = (v5101 >> (zext<64>(extract<7:0>(v5092)) & 0x3f))
   t13 = (v5108 ^ v5086)
   t14 = (v5115 * v5075)
   t15 = (v5071 ^ v5122)
   t16 = (v5133 ^ v5126)
   t17 = (v5144 ^ v5142)
   t18 = (v5146 * v5142)
   t19 = (v5157 >> 0x3c)
   t20 = (v5166 >> 0x20)
   t21 = (v5168 >> (zext<64>(extract<7:0>(v5159)) & 0x3f))
   t22 = (v5175 ^ v5153)
   t23 = (v5182 * v5142)
   t24 = (v5189 ^ v5122)
   t25 = (v5202 ^ v5200)
   t26 = (v5204 * v5200)
   t27 = (v5215 >> 0x3c)
   t28 = (v5224 >> 0x20)
   t29 = (v5226 >> (zext<64>(extract<7:0>(v5217)) & 0x3f))
   t30 = (v5240 ^ v5193)
   t31 = (v5242 | v5135)
   t32 = (v5233 ^ v5211)
   t33 = (v5256 * v5200)
   t34 = (v5263 ^ v5122)
   t35 = (v5274 ^ v5267)
   t36 = (v5276 | v5249)
   t37 = concat(0x0, ((v5335 == 1) ? 0x1 : 0x0))
   t38 = (v4363 ^ v5339)
   t39 = (v5341 * v5339)
   t40 = (v5352 >> 0x3c)
   t41 = (v5361 >> 0x20)
   t42 = (v5363 >> (zext<64>(extract<7:0>(v5354)) & 0x3f))
   t43 = (v5370 ^ v5348)
   t44 = (v5377 * v5339)
   t45 = (v5384 ^ v5122)
   t46 = (v5388 - v5056)
   t47 = (v5395 - v5319)
   t48 = (v5453 + v5403)
   t49 = zext<?>(v5527)
   t50 = (v5455 * v5528)
   t51 = (v5319 + v5546)
   t52 = (v5561 + v5056)
   t53 = (v5571 - v5563)
   t54 = concat(extract<63:8>(v5528), 0x0)
   t55 = (v5833 - v5546)
   t56 = (v5857 + v5849)
   t57 = (v5563 + v4311)
   t58 = (v5883 + v5875)
   t59 = (v5939 * v5941)
   t60 = (v5975 * v5941)
   t61 = (v5981 * v5941)
   t62 = -(v6033)
   t63 = (v6037 + v5983)
   t64 = (v5961 + v6033)
   t65 = (v6087 - v6033)
   t66 = (v6105 - v6033)
   t67 = (v6151 | v5306)
   t68 = (v6135 * v6153)
   t69 = (v6127 + v6160)
   t70 = (v6143 - v6160)
   t71 = -(v6216)
   t72 = (v6256 * v6216)
   t73 = -(v6252)
   t74 = (v6262 + v6270)
   t75 = (v6272 - v6216)
   t76 = (v6282 + v6252)
   t77 = (v6258 + v6262)
   t78 = (v6310 * v6164)
   t79 = (v6318 - v6345)
   t80 = (v6326 + v6345)
   t81 = (v6409 | v6402)
   t82 = (v6480 * v6454)
   t83 = (v6498 * v6491)
   t84 = (v6504 + v6500)
   t85 = (v6506 * v2794)
   t86 = -(v6826)
   t87 = (v6848 * v6826)
   t88 = (v6850 - v6844)
   t89 = (v6901 & v6903)
   t90 = (v6891 & v6903)
   t91 = (v6919 >> 0x26)
   t92 = zext<?>(v6939)
   t93 = zext<?>(v6955)
   t94 = zext<?>(v6979)
   t95 = (v6980 << 0x26)
   t96 = (v6868 + v6826)
   t97 = -(v6868)
   t98 = (v7012 - v6826)
   t99 = (v7014 + v6995)
  t100 = (v7022 * v7030)
  t101 = (v7002 + v7032)
  t102 = (v7004 - v7032)
  t103 = (v6880 - v7241)
  t104 = (v7248 + v7256)
  t105 = (v6995 - v7279)
  t106 = (v7287 + v7256)
  t107 = (v7295 * v7030)
  t108 = (v7303 - v7311)
  t109 = (v7311 + v7279)
  t110 = (v7331 + v7323)
  t111 = -(v7368)
  t112 = (v7386 * v7368)
  t113 = (v7388 - v7380)
  t114 = (v7368 + v7404)
  t115 = -(v7404)
  t116 = (v7420 * v6423)
  t117 = (v7428 + v7412)
  t118 = zext<?>(v7586)
  t119 = (v7608 * v7601)
  t120 = (v7601 * v7614)
  t121 = extract<127:64>((zext<?>(v7601) * 0xd24c963a0a1a558c))
  t122 = (v7617 + v7610)
  t123 = (v7621 + v7631)
  t124 = ((v7641 + v7623) + zext<?>(v7635))
  t125 = (v7718 * v7720)
  t126 = (v7768 * v7720)
  t127 = (v7774 * v7720)
  t128 = -(v7798)
  t129 = (v7802 + v7776)
  t130 = (v7824 - v7798)
  t131 = (v7840 * v7030)
  t132 = (v7856 + v7780)
  t133 = (v7863 - v7798)
  t134 = (v7879 - v7852)
  t135 = (v7895 + v7887)
  t136 = (v7798 + v7754)
  t137 = (v7913 + v7852)
  t138 = (v8056 * v8039)
  t139 = (v8092 + v8064)
  t140 = (v8108 + v8100)
  t141 = (v8110 + v5920)
  t142 = (v8292 * v8290)
  t143 = (v8298 >> 0x20)
  t144 = (v8307 >> 0x3c)
  t145 = (v8300 >> (zext<64>(extract<7:0>(v8309)) & 0x3f))
  t146 = (v8316 ^ v8294)
  t147 = (v8325 * v8290)
  t148 = (v8332 ^ v8286)
  t149 = (v8288 << 0x30)
  t150 = (v8343 | v8182)
  t151 = (v8357 * v8336)
  t152 = -(v8359)
  t153 = (v8375 * v8336)
  t154 = (v8381 ^ v8286)
  t155 = (v8383 ^ v8377)
  t156 = (v8397 * v8336)
  t157 = (v8403 - v8399)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2050)
  t166 = extract<55:48>(v2050)
  t167 = extract<47:40>(v2050)
  t168 = extract<39:32>(v2050)
  t169 = extract<31:24>(v2050)
  t170 = extract<23:16>(v2050)
  t171 = extract<15:8>(v2050)
  t172 = extract<63:56>(v2054)
  t173 = extract<55:48>(v2054)
  t174 = extract<47:40>(v2054)
  t175 = extract<39:32>(v2054)
  t176 = extract<31:24>(v2054)
  t177 = extract<23:16>(v2054)
  t178 = extract<15:8>(v2054)
  t179 = extract<63:56>(v2058)
  t180 = extract<55:48>(v2058)
  t181 = extract<47:40>(v2058)
  t182 = extract<39:32>(v2058)
  t183 = extract<31:24>(v2058)
  t184 = extract<23:16>(v2058)
  t185 = extract<15:8>(v2058)
  t186 = extract<63:56>(v2056)
  t187 = extract<55:48>(v2056)
  t188 = extract<47:40>(v2056)
  t189 = extract<39:32>(v2056)
  t190 = extract<31:24>(v2056)
  t191 = extract<23:16>(v2056)
  t192 = extract<15:8>(v2056)
  t193 = extract<63:56>(v2051)
  t194 = extract<55:48>(v2051)
  t195 = extract<47:40>(v2051)
  t196 = extract<39:32>(v2051)
  t197 = extract<31:24>(v2051)
  t198 = extract<23:16>(v2051)
  t199 = extract<15:8>(v2051)
  t200 = extract<63:56>(v2053)
  t201 = extract<55:48>(v2053)
  t202 = extract<47:40>(v2053)
  t203 = extract<39:32>(v2053)
  t204 = extract<31:24>(v2053)
  t205 = extract<23:16>(v2053)
  t206 = extract<15:8>(v2053)
  t207 = extract<63:56>(v2055)
  t208 = extract<55:48>(v2055)
  t209 = extract<47:40>(v2055)
  t210 = extract<39:32>(v2055)
  t211 = extract<31:24>(v2055)
  t212 = extract<23:16>(v2055)
  t213 = extract<15:8>(v2055)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v2403)
  t222 = extract<55:48>(v2403)
  t223 = extract<47:40>(v2403)
  t224 = extract<39:32>(v2403)
  t225 = extract<31:24>(v2403)
  t226 = extract<23:16>(v2403)
  t227 = extract<15:8>(v2403)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2049)
  t236 = extract<55:48>(v2049)
  t237 = extract<47:40>(v2049)
  t238 = extract<39:32>(v2049)
  t239 = extract<31:24>(v2049)
  t240 = extract<23:16>(v2049)
  t241 = extract<15:8>(v2049)
  t242 = extract<63:56>(v4324)
  t243 = extract<55:48>(v4324)
  t244 = extract<47:40>(v4324)
  t245 = extract<39:32>(v4324)
  t246 = extract<31:24>(v4324)
  t247 = extract<23:16>(v4324)
  t248 = extract<15:8>(v4324)
  t249 = extract<63:56>(v4337)
  t250 = extract<55:48>(v4337)
  t251 = extract<47:40>(v4337)
  t252 = extract<39:32>(v4337)
  t253 = extract<31:24>(v4337)
  t254 = extract<23:16>(v4337)
  t255 = extract<15:8>(v4337)
  t256 = extract<63:56>(v4365)
  t257 = extract<55:48>(v4365)
  t258 = extract<47:40>(v4365)
  t259 = extract<39:32>(v4365)
  t260 = extract<31:24>(v4365)
  t261 = extract<23:16>(v4365)
  t262 = extract<15:8>(v4365)
  t263 = extract<63:56>(v4378)
  t264 = extract<55:48>(v4378)
  t265 = extract<47:40>(v4378)
  t266 = extract<39:32>(v4378)
  t267 = extract<31:24>(v4378)
  t268 = extract<23:16>(v4378)
  t269 = extract<15:8>(v4378)
  t270 = extract<63:56>(v4391)
  t271 = extract<55:48>(v4391)
  t272 = extract<47:40>(v4391)
  t273 = extract<39:32>(v4391)
  t274 = extract<31:24>(v4391)
  t275 = extract<23:16>(v4391)
  t276 = extract<15:8>(v4391)
  t277 = extract<63:56>(v4430)
  t278 = extract<55:48>(v4430)
  t279 = extract<47:40>(v4430)
  t280 = extract<39:32>(v4430)
  t281 = extract<31:24>(v4430)
  t282 = extract<23:16>(v4430)
  t283 = extract<15:8>(v4430)
  t284 = (extract<31:0>(v5337) & 0x1)
  t285 = extract<63:56>(v5528)
  t286 = extract<55:48>(v5528)
  t287 = extract<47:40>(v5528)
  t288 = extract<39:32>(v5528)
  t289 = extract<31:24>(v5527)
  t290 = extract<23:16>(v5527)
  t291 = extract<15:8>(v5527)
  t292 = extract<63:56>(v5920)
  t293 = extract<55:48>(v5920)
  t294 = extract<47:40>(v5920)
  t295 = extract<39:32>(v5920)
  t296 = extract<31:24>(v5920)
  t297 = extract<23:16>(v5920)
  t298 = extract<15:8>(v5920)
  t299 = extract<63:56>(v6164)
  t300 = extract<55:48>(v6164)
  t301 = extract<47:40>(v6164)
  t302 = extract<39:32>(v6164)
  t303 = extract<31:24>(v6164)
  t304 = extract<23:16>(v6164)
  t305 = extract<15:8>(v6164)
  t306 = extract<63:56>(v6423)
  t307 = extract<55:48>(v6423)
  t308 = extract<47:40>(v6423)
  t309 = extract<39:32>(v6423)
  t310 = extract<31:24>(v6423)
  t311 = extract<23:16>(v6423)
  t312 = extract<15:8>(v6423)
  t313 = extract<63:56>(v6733)
  t314 = extract<55:48>(v6733)
  t315 = extract<47:40>(v6733)
  t316 = extract<39:32>(v6733)
  t317 = extract<31:24>(v6733)
  t318 = extract<23:16>(v6733)
  t319 = extract<15:8>(v6733)
  t320 = extract<63:56>(v6206)
  t321 = extract<55:48>(v6206)
  t322 = extract<47:40>(v6206)
  t323 = extract<39:32>(v6206)
  t324 = extract<31:24>(v6206)
  t325 = extract<23:16>(v6206)
  t326 = extract<15:8>(v6206)
  t327 = extract<63:56>(v6369)
  t328 = extract<55:48>(v6369)
  t329 = extract<47:40>(v6369)
  t330 = extract<39:32>(v6369)
  t331 = extract<31:24>(v6369)
  t332 = extract<23:16>(v6369)
  t333 = extract<15:8>(v6369)
  t334 = extract<63:56>(v6587)
  t335 = extract<55:48>(v6587)
  t336 = extract<47:40>(v6587)
  t337 = extract<39:32>(v6587)
  t338 = extract<31:24>(v6587)
  t339 = extract<23:16>(v6587)
  t340 = extract<15:8>(v6587)
  t341 = extract<63:56>(v6514)
  t342 = extract<55:48>(v6514)
  t343 = extract<47:40>(v6514)
  t344 = extract<39:32>(v6514)
  t345 = extract<31:24>(v6514)
  t346 = extract<23:16>(v6514)
  t347 = extract<15:8>(v6514)
  t348 = extract<31:0>(v6921)
  t349 = (v6912 - v6905)
  t350 = (extract<31:0>(v6921) + zext<?>(v6949))
  t351 = (v6955 - (v6939 + zext<?>(v6973)))
  t352 = extract<63:56>(v7058)
  t353 = extract<55:48>(v7058)
  t354 = extract<47:40>(v7058)
  t355 = extract<39:32>(v7058)
  t356 = extract<31:24>(v7058)
  t357 = extract<23:16>(v7058)
  t358 = extract<15:8>(v7058)
  t359 = extract<63:56>(v7347)
  t360 = extract<55:48>(v7347)
  t361 = extract<47:40>(v7347)
  t362 = extract<39:32>(v7347)
  t363 = extract<31:24>(v7347)
  t364 = extract<23:16>(v7347)
  t365 = extract<15:8>(v7347)
  t366 = extract<63:56>(v7432)
  t367 = extract<55:48>(v7432)
  t368 = extract<47:40>(v7432)
  t369 = extract<39:32>(v7432)
  t370 = extract<31:24>(v7432)
  t371 = extract<23:16>(v7432)
  t372 = extract<15:8>(v7432)
  t373 = (0x1 | v5527)
  t374 = extract<63:56>(v7933)
  t375 = extract<55:48>(v7933)
  t376 = extract<47:40>(v7933)
  t377 = extract<39:32>(v7933)
  t378 = extract<31:24>(v7933)
  t379 = extract<23:16>(v7933)
  t380 = extract<15:8>(v7933)
  t381 = extract<63:56>(v8164)
  t382 = extract<55:48>(v8164)
  t383 = extract<47:40>(v8164)
  t384 = extract<39:32>(v8164)
  t385 = extract<31:24>(v8164)
  t386 = extract<23:16>(v8164)
  t387 = extract<15:8>(v8164)
  t388 = extract<63:56>(v8172)
  t389 = extract<55:48>(v8172)
  t390 = extract<47:40>(v8172)
  t391 = extract<39:32>(v8172)
  t392 = extract<31:24>(v8172)
  t393 = extract<23:16>(v8172)
  t394 = extract<15:8>(v8172)
  t395 = extract<63:56>(v8204)
  t396 = extract<55:48>(v8204)
  t397 = extract<47:40>(v8204)
  t398 = extract<39:32>(v8204)
  t399 = extract<31:24>(v8204)
  t400 = extract<23:16>(v8204)
  t401 = extract<15:8>(v8204)
  t402 = extract<63:56>(v8202)
  t403 = extract<55:48>(v8202)
  t404 = extract<47:40>(v8202)
  t405 = extract<39:32>(v8202)
  t406 = extract<31:24>(v8202)
  t407 = extract<23:16>(v8202)
  t408 = extract<15:8>(v8202)
  t409 = extract<7:0>(v8350)
  t410 = (0x2 * extract<7:0>(v8350))
  t411 = (0x3 * extract<7:0>(v8350))
  t412 = (0x4 * extract<7:0>(v8350))
  t413 = (0x5 * extract<7:0>(v8350))
  t414 = (0x6 * extract<7:0>(v8350))
  t415 = (0x7 * extract<7:0>(v8350))
  t416 = (0x8 * extract<7:0>(v8350))
  t417 = (0x9 * extract<7:0>(v8350))
  t418 = (0xa * extract<7:0>(v8350))
  t419 = (0xb * extract<7:0>(v8350))
  t420 = (0xc * extract<7:0>(v8350))
  t421 = (0xd * extract<7:0>(v8350))
  t422 = (0xe * extract<7:0>(v8350))
  t423 = (0xf * extract<7:0>(v8350))
  t424 = (0x10 * extract<7:0>(v8350))
  t425 = (0x11 * extract<7:0>(v8350))
  t426 = (0x12 * extract<7:0>(v8350))
  t427 = (0x13 * extract<7:0>(v8350))
  t428 = (0x14 * extract<7:0>(v8350))
  t429 = (0x15 * extract<7:0>(v8350))
  t430 = (0x16 * extract<7:0>(v8350))
  t431 = (0x17 * extract<7:0>(v8350))
  t432 = (0x18 * extract<7:0>(v8350))
  t433 = (0x19 * extract<7:0>(v8350))
  t434 = (0x1a * extract<7:0>(v8350))
  t435 = (0x1b * extract<7:0>(v8350))
  t436 = (0x1c * extract<7:0>(v8350))
  t437 = (0x1d * extract<7:0>(v8350))
  t438 = (0x1e * extract<7:0>(v8350))
  t439 = (0x1f * extract<7:0>(v8350))
  t440 = (0x20 * extract<7:0>(v8350))
  t441 = (0x21 * extract<7:0>(v8350))
  t442 = (0x22 * extract<7:0>(v8350))
  t443 = (0x23 * extract<7:0>(v8350))
  t444 = (0x24 * extract<7:0>(v8350))
  t445 = (0x25 * extract<7:0>(v8350))
  t446 = (0x26 * extract<7:0>(v8350))
  t447 = (0x27 * extract<7:0>(v8350))
  t448 = (0x28 * extract<7:0>(v8350))
  t449 = (0x29 * extract<7:0>(v8350))
  t450 = (0x2a * extract<7:0>(v8350))
  t451 = (0x2b * extract<7:0>(v8350))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416d0eb7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14270c511: mov rbp, rsp
    rbp = v2770;

    // 0x14270c51b: mov r13, r12
    r13 = v2673;

    // 0x14270c51e: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14270c526: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14270c54c: mov rcx, r11
    rcx = v2826;

    // 0x14270c586: mov rdi, rsi
    rdi = v2884;

    // 0x14270c589: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14270c5aa: imul rbx, rcx
    rbx = v2840;

    // 0x14270c5c2: mov rax, r11
    rax = v2826;

    // 0x14270c5d8: imul rdx, rcx
    rdx = v2967;

    // 0x14270c5dc: mov rcx, rsi
    rcx = v2888;

    // 0x14270c610: imul rdx, rdi
    rdx = v3046;

    // 0x14270c614: mov rbx, rdi
    rbx = v2886;

    // 0x14270c637: imul r14, r8
    r14 = v3087;

    // 0x14270c65e: mov rax, r9
    rax = v2794;

    // 0x14270c684: imul rsi, rbx
    rsi = v3155;

    // 0x14270c6b5: imul rcx, r8
    rcx = v3205;

    // 0x14270c6d0: mov r15, rcx
    r15 = v3279;

    // 0x14270c6f0: imul rdx, rbx
    rdx = v3308;

    // 0x14270c72a: imul rsi, r8
    rsi = v3347;

    // 0x14270c74f: mov rcx, rax
    rcx = v3432;

    // 0x14270c773: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x14270c77b: mov rsi, r12
    rsi = v3479;

    // 0x14270c78c: mov rax, rsi
    rax = v3483;

    // 0x14270c792: mov rbx, rax
    rbx = v3494;

    // 0x14270c7d2: mov r15, rdi
    r15 = v3124;

    // 0x14270c7d9: imul r10, r8
    r10 = v3503;

    // 0x14270c7e7: mov rax, r12
    rax = v3479;

    // 0x14270c7fa: add rax, rbx
    rax = v3499;

    // 0x14270c809: add rcx, rax
    rcx = v3637;

    // 0x14270c819: add rdi, rdi
    rdi = v3649;

    // 0x14270c81c: mov rsi, rcx
    rsi = v3639;

    // 0x14270c81f: sub rcx, rdi
    rcx = v3639;

    // 0x14270c822: mov rdi, rax
    rdi = v3621;

    // 0x14270c838: mov r11, rax
    r11 = v3621;

    // 0x14270c876: mov rax, rdx
    rax = v3783;

    // 0x14270c89a: add rax, rcx
    rax = v3839;

    // 0x14270c8ae: mov rsi, r12
    rsi = v3479;

    // 0x14270c8b1: xor rsi, rax
    rsi = v3870;

    // 0x14270c8b8: mov rcx, rsi
    rcx = v3881;

    // 0x14270c8bf: mov rdi, rsi
    rdi = v3881;

    // 0x14270c8d3: mov r10, r12
    r10 = v3479;

    // 0x14270c8d6: xor r10, r9
    r10 = v3910;

    // 0x14270c8dd: mov rcx, r10
    rcx = v3921;

    // 0x14270c8e4: mov rdx, r10
    rdx = v3921;

    // 0x14270c8eb: shr rdx, cl
    rdx = v3936;

    // 0x14270c906: mov rsi, r12
    rsi = v3479;

    // 0x14270c909: xor rsi, rax
    rsi = v3972;

    // 0x14270c910: mov rcx, rsi
    rcx = v3983;

    // 0x14270c917: mov r9, rsi
    r9 = v3983;

    // 0x14270c96e: mov r9, r12
    r9 = v3479;

    // 0x14270c978: xor r9, rsi
    r9 = v4094;

    // 0x14270c97f: mov rcx, r9
    rcx = v4116;

    // 0x14270c986: mov r10, r9
    r10 = v4116;

    // 0x14270c9cb: xor r12, rsi
    r12 = v4211;

    // 0x14270c9d2: mov rcx, r12
    rcx = v4220;

    // 0x14270c9d9: mov r10, r12
    r10 = v4220;

    // 0x14270c9e0: shr r10, cl
    r10 = v4235;

    // 0x14270ca0b: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x14270ca16: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x14270ca1e: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x14270ca31: mov r9, qword ptr [r13 + 0x88]
    r9 = v2058;

    // 0x14270ca38: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x14270ca46: mov rcx, qword ptr [r13 + 0x100]
    rcx = v2055;

    // 0x14270ca54: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x14270ca7e: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x14270ca96: mov r8, qword ptr [rbp - 0x20]
    r8 = v2919;

    // 0x14270caaf: mov r8, qword ptr [rbp - 0x18]
    r8 = v3000;

    // 0x14270cabb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3525;

    // 0x14270cac7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3250;

    // 0x14270cacb: mov r8, qword ptr [rbp - 0x38]
    r8 = v3556;

    // 0x14270caf2: mov rdi, r11
    rdi = v4496;

    // 0x14270caf5: xor rdi, rsi
    rdi = v4522;

    // 0x14270cafc: mov rcx, rdi
    rcx = v4533;

    // 0x14270cb03: mov r8, rdi
    r8 = v4533;

    // 0x14270cb17: mov rbx, r11
    rbx = v4496;

    // 0x14270cb1a: xor rbx, r10
    rbx = v4562;

    // 0x14270cb21: mov rcx, rbx
    rcx = v4573;

    // 0x14270cb28: mov r14, rbx
    r14 = v4573;

    // 0x14270cb4e: mov r12, qword ptr [rbp - 0x28]
    r12 = v2796;

    // 0x14270cb55: mov r15, qword ptr [rbp - 0x98]
    r15 = v3058;

    // 0x14270cb6d: sub rsi, rax
    rsi = v4672;

    // 0x14270cb70: imul rsi, rcx
    rsi = v4674;

    // 0x14270cb94: mov rdi, r11
    rdi = v4496;

    // 0x14270cb97: xor rdi, rdx
    rdi = v4709;

    // 0x14270cb9e: mov rcx, rdi
    rcx = v4720;

    // 0x14270cba5: mov r10, rdi
    r10 = v4720;

    // 0x14270cbdb: mov rdi, r11
    rdi = v4496;

    // 0x14270cbe2: xor rdi, rdx
    rdi = v4795;

    // 0x14270cbe9: mov rcx, rdi
    rcx = v4817;

    // 0x14270cbf0: mov r10, rdi
    r10 = v4817;

    // 0x14270cbf7: shr r10, cl
    r10 = v4832;

    // 0x14270cc2f: mov r10, r11
    r10 = v4496;

    // 0x14270cc32: xor r10, rdi
    r10 = v4908;

    // 0x14270cc39: mov rcx, r10
    rcx = v4919;

    // 0x14270cc40: mov rbx, r10
    rbx = v4919;

    // 0x14270cc54: add rsi, rax
    rsi = v4682;

    // 0x14270cc7f: mov rdx, r9
    rdx = v4363;

    // 0x14270cc82: xor rdx, rax
    rdx = t1;

    // 0x14270cc85: imul rdx, rax
    rdx = t2;

    // 0x14270cc89: mov rcx, rdx
    rcx = v5027;

    // 0x14270cc8c: shr rcx, 0x3c
    rcx = t3;

    // 0x14270cc90: mov r8, rdx
    r8 = v5027;

    // 0x14270cc93: shr r8, 0x20
    r8 = t4;

    // 0x14270cc97: shr r8, cl
    r8 = t5;

    // 0x14270cc9a: add r15, rsi
    r15 = v4966;

    // 0x14270cc9d: xor r8, rdx
    r8 = t6;

    // 0x14270cca0: imul r8, rax
    r8 = t7;

    // 0x14270ccae: mov rsi, r9
    rsi = v4363;

    // 0x14270ccb1: xor rsi, rdx
    rsi = t8;

    // 0x14270ccb4: imul rsi, rdx
    rsi = t9;

    // 0x14270ccb8: mov rcx, rsi
    rcx = v5086;

    // 0x14270ccbb: shr rcx, 0x3c
    rcx = t10;

    // 0x14270ccbf: mov rax, rsi
    rax = v5086;

    // 0x14270ccc2: shr rax, 0x20
    rax = t11;

    // 0x14270ccc6: shr rax, cl
    rax = t12;

    // 0x14270ccc9: xor rax, rsi
    rax = t13;

    // 0x14270cccc: imul rax, rdx
    rax = t14;

    // 0x14270ccd0: xor r8, rax
    r8 = t15;

    // 0x14270ccdd: xor rdx, r8
    rdx = t16;

    // 0x14270ccea: mov r10, r9
    r10 = v4363;

    // 0x14270cced: xor r10, r8
    r10 = t17;

    // 0x14270ccf0: imul r10, r8
    r10 = t18;

    // 0x14270ccf4: mov rcx, r10
    rcx = v5153;

    // 0x14270ccf7: shr rcx, 0x3c
    rcx = t19;

    // 0x14270ccfb: mov rsi, r10
    rsi = v5153;

    // 0x14270ccfe: shr rsi, 0x20
    rsi = t20;

    // 0x14270cd02: shr rsi, cl
    rsi = t21;

    // 0x14270cd05: xor rsi, r10
    rsi = t22;

    // 0x14270cd08: imul rsi, r8
    rsi = t23;

    // 0x14270cd0c: xor rsi, rax
    rsi = t24;

    // 0x14270cd19: mov r10, r9
    r10 = v4363;

    // 0x14270cd1c: xor r10, r8
    r10 = t25;

    // 0x14270cd1f: imul r10, r8
    r10 = t26;

    // 0x14270cd23: mov rcx, r10
    rcx = v5211;

    // 0x14270cd26: shr rcx, 0x3c
    rcx = t27;

    // 0x14270cd2a: mov rbx, r10
    rbx = v5211;

    // 0x14270cd2d: shr rbx, 0x20
    rbx = t28;

    // 0x14270cd31: shr rbx, cl
    rbx = t29;

    // 0x14270cd3e: xor rcx, rsi
    rcx = t30;

    // 0x14270cd41: or rcx, rdx
    rcx = t31;

    // 0x14270cd44: xor rbx, r10
    rbx = t32;

    // 0x14270cd47: imul rbx, r8
    rbx = t33;

    // 0x14270cd4b: xor rbx, rax
    rbx = t34;

    // 0x14270cd58: xor rdx, rbx
    rdx = t35;

    // 0x14270cd5b: mov rdi, r12
    rdi = v4648;

    // 0x14270cd60: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2865;

    // 0x14270cd7f: imul r11, r8
    r11 = v5298;

    // 0x14270cd86: or rdx, rcx
    rdx = t36;

    // 0x14270cd89: sete r10b
    r10 = t37;

    // 0x14270cd97: xor r9, r8
    r9 = t38;

    // 0x14270cd9a: imul r9, r8
    r9 = t39;

    // 0x14270cd9e: mov rcx, r9
    rcx = v5348;

    // 0x14270cda1: shr rcx, 0x3c
    rcx = t40;

    // 0x14270cda5: mov rdx, r9
    rdx = v5348;

    // 0x14270cda8: shr rdx, 0x20
    rdx = t41;

    // 0x14270cdac: shr rdx, cl
    rdx = t42;

    // 0x14270cdaf: xor rdx, r9
    rdx = t43;

    // 0x14270cdb2: imul rdx, r8
    rdx = t44;

    // 0x14270cdb6: xor rdx, rax
    rdx = t45;

    // 0x14270cdb9: sub rdx, r15
    rdx = t46;

    // 0x14270cdbc: sub rdx, r11
    rdx = t47;

    // 0x14270cdc9: mov r13, qword ptr [rbp - 0x60]
    r13 = v4350;

    // 0x14270cdcd: mov r8, r13
    r8 = v5413;

    // 0x14270cdd7: mov rcx, r8
    rcx = v5424;

    // 0x14270cdde: mov rbx, r8
    rbx = v5424;

    // 0x14270cdf2: add r9, rdx
    r9 = t48;

    // 0x14270ce06: mov rdx, r13
    rdx = v5413;

    // 0x14270ce09: mov r14, r13
    r14 = v5413;

    // 0x14270ce13: mov rcx, rdx
    rcx = v5487;

    // 0x14270ce1a: mov r8, rdx
    r8 = v5487;

    // 0x14270ce2b: and r10d, esi
    r10 = t49;

    // 0x14270ce32: imul r9, r10
    r9 = t50;

    // 0x14270ce36: mov r13, qword ptr [rbp - 0x80]
    r13 = v3124;

    // 0x14270ce40: lea rdx, [r11 + r9]
    rdx = t51;

    // 0x14270ce44: add rdx, r15
    rdx = t52;

    // 0x14270ce51: sub rsi, rdx
    rsi = t53;

    // 0x14270ce7d: mov rax, r14
    rax = v5478;

    // 0x14270ce80: mov rdi, r14
    rdi = v5478;

    // 0x14270ce8a: mov rcx, rax
    rcx = v5632;

    // 0x14270ce91: mov r14, rax
    r14 = v5632;

    // 0x14270ce98: shr r14, cl
    r14 = v5647;

    // 0x14270cec4: mov r8, rdi
    r8 = v5623;

    // 0x14270cece: mov rcx, r8
    rcx = v5706;

    // 0x14270ced5: mov r14, r8
    r14 = v5706;

    // 0x14270cedc: shr r14, cl
    r14 = v5721;

    // 0x14270cef6: sete r10b
    r10 = t54;

    // 0x14270cf0f: mov rcx, rdi
    rcx = v5778;

    // 0x14270cf16: mov r14, rdi
    r14 = v5778;

    // 0x14270cf30: sub r14, r9
    r14 = t55;

    // 0x14270cf33: sub r14, rsi
    r14 = v5841;

    // 0x14270cf40: add rcx, r14
    rcx = t56;

    // 0x14270cf43: add rdx, qword ptr [rbp - 0xa0]
    rdx = t57;

    // 0x14270cf4a: add rdx, rsi
    rdx = v5867;

    // 0x14270cf57: add rsi, rdx
    rsi = t58;

    // 0x14270cf6c: add rsi, rcx
    rsi = v5885;

    // 0x14270cf80: mov r8, qword ptr [rbp - 0x48]
    r8 = v4324;

    // 0x14270cf84: imul rcx, r8
    rcx = t59;

    // 0x14270cf88: mov r14, qword ptr [rbp - 0x18]
    r14 = v4626;

    // 0x14270cf8c: mov rsi, r14
    rsi = v5947;

    // 0x14270cfa1: add rdx, rcx
    rdx = v5943;

    // 0x14270cfbc: imul r11, r8
    r11 = t60;

    // 0x14270cfca: imul rbx, r8
    rbx = t61;

    // 0x14270cfce: mov rax, qword ptr [rbp - 0x28]
    rax = v2796;

    // 0x14270cfda: mov r9, qword ptr [rbp - 0x78]
    r9 = v4464;

    // 0x14270cfe1: add r11, rdi
    r11 = v5977;

    // 0x14270cfe4: add r9, r11
    r9 = v6015;

    // 0x14270cfe7: mov r8, qword ptr [rbp - 0x10]
    r8 = v4654;

    // 0x14270cfeb: imul r9, r8
    r9 = v6023;

    // 0x14270cfef: sub rdi, r9
    rdi = t62;

    // 0x14270cffa: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4479;

    // 0x14270d001: add rdi, rbx
    rdi = t63;

    // 0x14270d004: add rdx, r9
    rdx = t64;

    // 0x14270d007: add rsi, r11
    rsi = v6015;

    // 0x14270d00a: sub rsi, r9
    rsi = t65;

    // 0x14270d00d: mov r15, qword ptr [rbp - 0x70]
    r15 = v4496;

    // 0x14270d011: add r11, r15
    r11 = v6015;

    // 0x14270d014: sub r11, r9
    r11 = t66;

    // 0x14270d017: mov r13, qword ptr [rbp - 0x68]
    r13 = v4994;

    // 0x14270d01f: add rdx, rdi
    rdx = v6079;

    // 0x14270d022: sub rsi, rdi
    rsi = v6095;

    // 0x14270d025: sub r11, rdi
    r11 = v6113;

    // 0x14270d028: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5528;

    // 0x14270d02c: or rcx, qword ptr [rbp - 0x40]
    rcx = t67;

    // 0x14270d030: imul rsi, rcx
    rsi = t68;

    // 0x14270d034: mov r12, rcx
    r12 = v6153;

    // 0x14270d037: add rdx, rsi
    rdx = t69;

    // 0x14270d03a: sub r11, rsi
    r11 = t70;

    // 0x14270d03d: mov rax, r10
    rax = v5909;

    // 0x14270d040: or rax, qword ptr [rbp - 0x30]
    rax = v5581;

    // 0x14270d04c: add r11, rdx
    r11 = v6166;

    // 0x14270d04f: mov rcx, r14
    rcx = v5947;

    // 0x14270d052: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4337;

    // 0x14270d079: mov rcx, rdx
    rcx = v6230;

    // 0x14270d07c: sub rcx, r14
    rcx = t71;

    // 0x14270d07f: add rcx, r15
    rcx = v6236;

    // 0x14270d082: imul rcx, r8
    rcx = v6244;

    // 0x14270d090: imul rsi, r14
    rsi = t72;

    // 0x14270d094: sub rdx, rcx
    rdx = t73;

    // 0x14270d097: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4350;

    // 0x14270d09b: lea rdi, [rdx + rbx]
    rdi = t74;

    // 0x14270d09f: sub rdi, r14
    rdi = t75;

    // 0x14270d0a2: add r9, r14
    r9 = v6216;

    // 0x14270d0a5: add r9, rcx
    r9 = t76;

    // 0x14270d0a8: add rsi, rdx
    rsi = t77;

    // 0x14270d0af: sub rdi, rsi
    rdi = v6274;

    // 0x14270d0b2: sub rdx, rsi
    rdx = v6262;

    // 0x14270d0b5: add r9, rsi
    r9 = v6290;

    // 0x14270d0bf: imul rdi, r12
    rdi = t78;

    // 0x14270d0c3: sub rdx, rdi
    rdx = t79;

    // 0x14270d0c6: add r9, rdi
    r9 = t80;

    // 0x14270d0cd: add r9, rdx
    r9 = v6357;

    // 0x14270d0d0: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4075;

    // 0x14270d0d7: or rcx, r8
    rcx = v6377;

    // 0x14270d0e1: or rcx, qword ptr [rbp - 0xc0]
    rcx = v6386;

    // 0x14270d0e8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5581;

    // 0x14270d0ec: or rsi, r12
    rsi = v6164;

    // 0x14270d0ef: or rcx, r10
    rcx = v6393;

    // 0x14270d0f2: or rcx, rsi
    rcx = t81;

    // 0x14270d0f5: or rsi, r10
    rsi = v6402;

    // 0x14270d0fc: mov rax, qword ptr [rbp - 0x28]
    rax = v2796;

    // 0x14270d105: mov rdx, rbx
    rdx = v6270;

    // 0x14270d108: sub rdx, r15
    rdx = v6452;

    // 0x14270d10b: mov rbx, r15
    rbx = v6103;

    // 0x14270d116: or rsi, r12
    rsi = v6423;

    // 0x14270d119: or rsi, r13
    rsi = v6473;

    // 0x14270d11c: imul rsi, rdx
    rsi = t82;

    // 0x14270d120: or rcx, r13
    rcx = v6416;

    // 0x14270d12d: imul rax, rcx
    rax = t83;

    // 0x14270d13b: add r14, rax
    r14 = t84;

    // 0x14270d13e: imul r14, qword ptr [rbp - 0x128]
    r14 = t85;

    // 0x14270d146: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4464;

    // 0x14270d14a: mov rcx, rdi
    rcx = v6518;

    // 0x14270d16f: or r10, rax
    r10 = v6558;

    // 0x14270d172: mov rax, rdi
    rax = v6518;

    // 0x14270d17c: add rsi, rbx
    rsi = v6487;

    // 0x14270d1a9: mov r8, qword ptr [rbp - 0x118]
    r8 = v3403;

    // 0x14270d1b0: mov r15, qword ptr [rbp - 0x110]
    r15 = v3571;

    // 0x14270d1b7: mov r13, qword ptr [rbp - 0xf0]
    r13 = v3851;

    // 0x14270d1d3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5920;

    // 0x14270d1da: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2792;

    // 0x14270d20f: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4365;

    // 0x14270d216: sub rdx, r11
    rdx = t86;

    // 0x14270d219: add rdx, rax
    rdx = v6828;

    // 0x14270d21c: imul rdx, qword ptr [rbp - 0x10]
    rdx = v6836;

    // 0x14270d22b: imul rcx, r11
    rcx = t87;

    // 0x14270d22f: sub rcx, rdx
    rcx = t88;

    // 0x14270d232: mov r13, qword ptr [rbp - 0x68]
    r13 = v4994;

    // 0x14270d23a: add rcx, rdx
    rcx = v6844;

    // 0x14270d23d: mov r14, qword ptr [rbp - 0x20]
    r14 = v4479;

    // 0x14270d241: mov rax, r14
    rax = v6876;

    // 0x14270d244: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4378;

    // 0x14270d24b: or rax, r10
    rax = v6880;

    // 0x14270d24e: lea rdx, [r14 + r10]
    rdx = v6880;

    // 0x14270d252: mov rsi, rdx
    rsi = v6889;

    // 0x14270d258: mov rdi, r10
    rdi = v6880;

    // 0x14270d265: and rdi, r9
    rdi = t89;

    // 0x14270d268: and rsi, r9
    rsi = t90;

    // 0x14270d26b: mov r8, r10
    r8 = v6880;

    // 0x14270d26e: shr r8, 0x26
    r8 = t91;

    // 0x14270d272: mov rax, r14
    rax = v6876;

    // 0x14270d27b: or ebx, r8d
    rbx = t92;

    // 0x14270d281: adc eax, r8d
    rax = t93;

    // 0x14270d28a: sbb eax, ebx
    rax = t94;

    // 0x14270d28c: shl rax, 0x26
    rax = t95;

    // 0x14270d290: or rax, rdx
    rax = v6988;

    // 0x14270d293: lea rdx, [rcx + r11]
    rdx = t96;

    // 0x14270d297: neg rcx
    rcx = t97;

    // 0x14270d29a: mov rsi, rcx
    rsi = v7004;

    // 0x14270d29d: sub rsi, r11
    rsi = t98;

    // 0x14270d2a0: add rsi, rax
    rsi = t99;

    // 0x14270d2a3: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v6164;

    // 0x14270d2aa: imul rsi, rbx
    rsi = t100;

    // 0x14270d2ae: add rdx, rsi
    rdx = t101;

    // 0x14270d2b1: sub rcx, rsi
    rcx = t102;

    // 0x14270d2b4: mov r14, qword ptr [rbp - 0x48]
    r14 = v6184;

    // 0x14270d2bc: add rcx, rdx
    rcx = v7036;

    // 0x14270d2d0: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3479;

    // 0x14270d2db: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4626;

    // 0x14270d2f1: add rcx, rdx
    rcx = v7081;

    // 0x14270d302: mov rsi, r13
    rsi = v6862;

    // 0x14270d305: mov r11, qword ptr [rbp - 0x10]
    r11 = v4654;

    // 0x14270d309: or rsi, r11
    rsi = v7113;

    // 0x14270d31a: add rdx, rdi
    rdx = v7107;

    // 0x14270d337: add r9, qword ptr [rbp - 0x120]
    r9 = v3783;

    // 0x14270d33e: sub rdi, rdx
    rdi = v7107;

    // 0x14270d341: add r8, rdi
    r8 = v7160;

    // 0x14270d344: add r9, rdi
    r9 = v7152;

    // 0x14270d347: add rdx, rcx
    rdx = v7097;

    // 0x14270d34e: sub r9, r8
    r9 = v7176;

    // 0x14270d351: add rdx, r8
    rdx = v7192;

    // 0x14270d358: add rdx, r9
    rdx = v7212;

    // 0x14270d35b: mov r9, r15
    r9 = v6735;

    // 0x14270d36f: mov r8, qword ptr [rbp - 0x28]
    r8 = v2796;

    // 0x14270d376: sub r10, rcx
    r10 = t103;

    // 0x14270d383: add r10, rdx
    r10 = t104;

    // 0x14270d386: mov r15, r13
    r15 = v6862;

    // 0x14270d389: or r12, r13
    r12 = v6862;

    // 0x14270d390: add rcx, r12
    rcx = v7241;

    // 0x14270d393: sub rax, rcx
    rax = t105;

    // 0x14270d396: add rax, rdx
    rax = t106;

    // 0x14270d399: sub r10, r12
    r10 = v7258;

    // 0x14270d39c: imul rax, rbx
    rax = t107;

    // 0x14270d3a0: sub r10, rax
    r10 = t108;

    // 0x14270d3a3: add rax, rcx
    rax = t109;

    // 0x14270d3b0: add rcx, rax
    rcx = t110;

    // 0x14270d3b7: mov r13, r14
    r13 = v7052;

    // 0x14270d3ba: add rcx, r10
    rcx = v7333;

    // 0x14270d3bd: mov r12, r9
    r12 = v7224;

    // 0x14270d3c7: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4391;

    // 0x14270d3ce: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4447;

    // 0x14270d3d5: sub rdx, rcx
    rdx = t111;

    // 0x14270d3d8: imul rdx, r11
    rdx = v7372;

    // 0x14270d3dc: mov r14, r11
    r14 = v7113;

    // 0x14270d3e9: imul rax, rcx
    rax = t112;

    // 0x14270d3ed: sub rax, rdx
    rax = t113;

    // 0x14270d3f4: add rax, rdx
    rax = v7380;

    // 0x14270d3f7: add rcx, rax
    rcx = t114;

    // 0x14270d3fa: neg rax
    rax = t115;

    // 0x14270d3fd: imul rax, qword ptr [rbp - 0x30]
    rax = t116;

    // 0x14270d402: add rax, rcx
    rax = t117;

    // 0x14270d413: mov rdx, r8
    rdx = v7239;

    // 0x14270d41b: mov rax, qword ptr [rbp - 0x98]
    rax = v3058;

    // 0x14270d433: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3124;

    // 0x14270d462: mov r10, qword ptr [rbp - 0x38]
    r10 = v5528;

    // 0x14270d466: or eax, r10d
    rax = t118;

    // 0x14270d469: or eax, ecx
    rax = t118;

    // 0x14270d46b: or eax, edi
    rax = t118;

    // 0x14270d477: imul rsi, rax
    rsi = t119;

    // 0x14270d485: mul rcx
    rax = t120;
    rdx = t121;

    // 0x14270d488: mov rcx, rax
    rcx = v7616;

    // 0x14270d48b: add rdx, rsi
    rdx = t122;

    // 0x14270d498: add rcx, rax
    rcx = t123;

    // 0x14270d4a5: adc rsi, rdx
    rsi = t124;

    // 0x14270d4a8: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4417;

    // 0x14270d4b3: mov rax, rcx
    rax = v7633;

    // 0x14270d4b9: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4404;

    // 0x14270d4c4: add rdx, rdi
    rdx = v7666;

    // 0x14270d4c7: add rdx, rsi
    rdx = v7653;

    // 0x14270d4f3: mov r11, qword ptr [rbp - 0x140]
    r11 = v4430;

    // 0x14270d4fa: imul rsi, r11
    rsi = t125;

    // 0x14270d4fe: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4626;

    // 0x14270d534: add r8, rsi
    r8 = v7722;

    // 0x14270d54f: imul rdi, r11
    rdi = t126;

    // 0x14270d55d: imul r9, r11
    r9 = t127;

    // 0x14270d561: add rdi, rsi
    rdi = v7770;

    // 0x14270d564: mov r11, qword ptr [rbp - 0x20]
    r11 = v4479;

    // 0x14270d568: add r11, rdi
    r11 = v7780;

    // 0x14270d56b: imul r11, r14
    r11 = v7790;

    // 0x14270d56f: sub rsi, r11
    rsi = t128;

    // 0x14270d572: add rsi, r9
    rsi = t129;

    // 0x14270d579: mov r9, qword ptr [rbp - 0x70]
    r9 = v4496;

    // 0x14270d57d: add r9, rdi
    r9 = v7780;

    // 0x14270d580: sub r9, r11
    r9 = t130;

    // 0x14270d583: sub r9, rsi
    r9 = v7832;

    // 0x14270d586: imul r9, rbx
    r9 = t131;

    // 0x14270d58a: mov rbx, r9
    rbx = v7848;

    // 0x14270d59b: add r9, rdi
    r9 = t132;

    // 0x14270d59e: sub r9, r11
    r9 = t133;

    // 0x14270d5a1: sub r9, rsi
    r9 = v7871;

    // 0x14270d5a4: sub r9, rbx
    r9 = t134;

    // 0x14270d5b1: add rdi, r9
    rdi = t135;

    // 0x14270d5b4: add r11, r8
    r11 = t136;

    // 0x14270d5b7: add r11, rsi
    r11 = v7905;

    // 0x14270d5ba: add r11, rbx
    r11 = t137;

    // 0x14270d5c1: add r11, rdi
    r11 = v7921;

    // 0x14270d5dd: add rsi, rdx
    rsi = v7954;

    // 0x14270d5f2: add rdx, rcx
    rdx = v7981;

    // 0x14270d5f5: imul rdx, r14
    rdx = v7983;

    // 0x14270d60d: sub rcx, rsi
    rcx = v7995;

    // 0x14270d61d: imul rdi, qword ptr [rbp - 0x40]
    rdi = v8027;

    // 0x14270d622: or r13, r10
    r13 = v7584;

    // 0x14270d635: imul r8, r13
    r8 = t138;

    // 0x14270d639: add rax, qword ptr [rbp - 0xa8]
    rax = v2888;

    // 0x14270d643: add rax, rsi
    rax = v8076;

    // 0x14270d649: add rax, r8
    rax = t139;

    // 0x14270d656: add rcx, rax
    rcx = t140;

    // 0x14270d659: add rcx, qword ptr [rbp - 0x88]
    rcx = t141;

    // 0x14270d667: pop rbp
    rbp = v2057;

    // 0x1403adbad: mov rsp, r12
    rsp = v7355;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6206;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6369;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6587;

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
    r9 = v7058;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7216;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7347;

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
    rbx = v7432;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7933;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8158;

    // 0x14014ff7b: mov rax, rcx
    rax = v8152;

    // 0x14014ff88: mov r10, rsi
    r10 = v8286;

    // 0x14014ff8b: imul r10, r8
    r10 = t142;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8294;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t143;

    // 0x14014ff96: mov rcx, r10
    rcx = v8294;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t144;

    // 0x14014ff9d: shr rbx, cl
    rbx = t145;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8208;

    // 0x14014ffa3: xor rbx, r10
    rbx = t146;

    // 0x14014ffa6: imul rbx, r8
    rbx = t147;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t148;

    // 0x14014ffad: shl rax, 0x30
    rax = t149;

    // 0x14014ffb1: or rax, r9
    rax = t150;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t151;

    // 0x14014ffc9: neg rcx
    rcx = t152;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t153;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t154;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t155;

    // 0x14014fff8: imul rdx, rbx
    rdx = t156;

    // 0x140150003: sub r9, rdx
    r9 = t157;

    // 0x140150006: mov rdx, rax
    rdx = v8350;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t158;
    *(uint8_t*)0x7fff001fee4e = t159;
    *(uint8_t*)0x7fff001fee4d = t160;
    *(uint8_t*)0x7fff001fee4c = t161;
    *(uint8_t*)0x7fff001fee4b = t162;
    *(uint8_t*)0x7fff001fee4a = t163;
    *(uint8_t*)0x7fff001fee49 = t164;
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
    *(uint8_t*)0x7fff001fee77 = t165;
    *(uint8_t*)0x7fff001fee76 = t166;
    *(uint8_t*)0x7fff001fee75 = t167;
    *(uint8_t*)0x7fff001fee74 = t168;
    *(uint8_t*)0x7fff001fee73 = t169;
    *(uint8_t*)0x7fff001fee72 = t170;
    *(uint8_t*)0x7fff001fee71 = t171;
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
    *(uint8_t*)0x7fff001fee97 = t172;
    *(uint8_t*)0x7fff001fee96 = t173;
    *(uint8_t*)0x7fff001fee95 = t174;
    *(uint8_t*)0x7fff001fee94 = t175;
    *(uint8_t*)0x7fff001fee93 = t176;
    *(uint8_t*)0x7fff001fee92 = t177;
    *(uint8_t*)0x7fff001fee91 = t178;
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
    *(uint8_t*)0x7fff001feecf = t179;
    *(uint8_t*)0x7fff001feece = t180;
    *(uint8_t*)0x7fff001feecd = t181;
    *(uint8_t*)0x7fff001feecc = t182;
    *(uint8_t*)0x7fff001feecb = t183;
    *(uint8_t*)0x7fff001feeca = t184;
    *(uint8_t*)0x7fff001feec9 = t185;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t186;
    *(uint8_t*)0x7fff001fee26 = t187;
    *(uint8_t*)0x7fff001fee25 = t188;
    *(uint8_t*)0x7fff001fee24 = t189;
    *(uint8_t*)0x7fff001fee23 = t190;
    *(uint8_t*)0x7fff001fee22 = t191;
    *(uint8_t*)0x7fff001fee21 = t192;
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
    *(uint8_t*)0x7fff001fef2f = t193;
    *(uint8_t*)0x7fff001fef2e = t194;
    *(uint8_t*)0x7fff001fef2d = t195;
    *(uint8_t*)0x7fff001fef2c = t196;
    *(uint8_t*)0x7fff001fef2b = t197;
    *(uint8_t*)0x7fff001fef2a = t198;
    *(uint8_t*)0x7fff001fef29 = t199;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t200;
    *(uint8_t*)0x7fff001fef3e = t201;
    *(uint8_t*)0x7fff001fef3d = t202;
    *(uint8_t*)0x7fff001fef3c = t203;
    *(uint8_t*)0x7fff001fef3b = t204;
    *(uint8_t*)0x7fff001fef3a = t205;
    *(uint8_t*)0x7fff001fef39 = t206;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t207;
    *(uint8_t*)0x7fff001fef46 = t208;
    *(uint8_t*)0x7fff001fef45 = t209;
    *(uint8_t*)0x7fff001fef44 = t210;
    *(uint8_t*)0x7fff001fef43 = t211;
    *(uint8_t*)0x7fff001fef42 = t212;
    *(uint8_t*)0x7fff001fef41 = t213;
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
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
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
    *(uint8_t*)0x7fff001fef97 = t221;
    *(uint8_t*)0x7fff001fef96 = t222;
    *(uint8_t*)0x7fff001fef95 = t223;
    *(uint8_t*)0x7fff001fef94 = t224;
    *(uint8_t*)0x7fff001fef93 = t225;
    *(uint8_t*)0x7fff001fef92 = t226;
    *(uint8_t*)0x7fff001fef91 = t227;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t228;
    *(uint8_t*)0x7fff001fef9e = t229;
    *(uint8_t*)0x7fff001fef9d = t230;
    *(uint8_t*)0x7fff001fef9c = t231;
    *(uint8_t*)0x7fff001fef9b = t232;
    *(uint8_t*)0x7fff001fef9a = t233;
    *(uint8_t*)0x7fff001fef99 = t234;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t235;
    *(uint8_t*)0x7fff001fefb6 = t236;
    *(uint8_t*)0x7fff001fefb5 = t237;
    *(uint8_t*)0x7fff001fefb4 = t238;
    *(uint8_t*)0x7fff001fefb3 = t239;
    *(uint8_t*)0x7fff001fefb2 = t240;
    *(uint8_t*)0x7fff001fefb1 = t241;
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

    // 0x1403d2e03: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416d0ec8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416d0ed9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14270c510: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14270c53e: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v2794;

    // 0x14270c56c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x34713b83ee5b4c92;

    // 0x14270c57f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x978af39276090ab0;

    // 0x14270c59b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x978af39276090aaf;

    // 0x14270c5a1: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x14270c5b1: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2919;

    // 0x14270c5df: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2888;

    // 0x14270c5ec: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3000;

    // 0x14270c64a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf3d8982a01793e5a;

    // 0x14270c688: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3058;

    // 0x14270c6bc: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3250;

    // 0x14270c72e: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2865;

    // 0x14270c738: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v3403;

    // 0x14270c75c: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xac;
    *(uint8_t*)0x7fff001fee0e = 0x32;
    *(uint8_t*)0x7fff001fee0d = 0xf0;
    *(uint8_t*)0x7fff001fee0c = 0x9c;
    *(uint8_t*)0x7fff001fee0b = 0xd1;
    *(uint8_t*)0x7fff001fee0a = 0x8f;
    *(uint8_t*)0x7fff001fee09 = 0xa9;
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x14270c7b4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3525;

    // 0x14270c7c3: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3556;

    // 0x14270c7cb: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3571;

    // 0x14270c7d5: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3124;

    // 0x14270c84a: cmp rsi, r11
    *(bytes<0>*)<sym> = v3708;

    // 0x14270c853: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14270c865: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xd2;
    *(uint8_t*)0x7fff001fed16 = 0x39;
    *(uint8_t*)0x7fff001fed15 = 0x8a;
    *(uint8_t*)0x7fff001fed14 = 0x20;
    *(uint8_t*)0x7fff001fed13 = 0xef;
    *(uint8_t*)0x7fff001fed12 = 0x73;
    *(uint8_t*)0x7fff001fed11 = 0xa1;
    *(uint64_t*)0x7fff001fed10 = v3783;

    // 0x14270c89d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x14;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v3851;

    // 0x14270c92b: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0xb;
    *(uint8_t*)0x7fff001fecee = 0xd9;
    *(uint8_t*)0x7fff001feced = 0x4a;
    *(uint8_t*)0x7fff001fecec = 0x45;
    *(uint8_t*)0x7fff001feceb = 0xe9;
    *(uint8_t*)0x7fff001fecea = 0x57;
    *(uint8_t*)0x7fff001fece9 = 0x21;
    *(uint64_t*)0x7fff001fece8 = v4023;

    // 0x14270c94e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7489346af632b0da;

    // 0x14270c955: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4075;

    // 0x14270c960: mov byte ptr [rbp - 5], dil
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14270c971: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3479;

    // 0x14270c9a9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x950999f37f68df22;

    // 0x14270c9b0: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4187;

    // 0x14270c9be: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14270ca01: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x89a77ead25254044;

    // 0x14270ca04: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x14270ca0f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xa0;
    *(uint8_t*)0x7fff001fed96 = 0xec;
    *(uint8_t*)0x7fff001fed95 = 0x55;
    *(uint8_t*)0x7fff001fed94 = 0x26;
    *(uint8_t*)0x7fff001fed93 = 0x24;
    *(uint8_t*)0x7fff001fed92 = 0x26;
    *(uint8_t*)0x7fff001fed91 = 0x94;
    *(uint64_t*)0x7fff001fed90 = v4311;

    // 0x14270ca1a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t242;
    *(uint8_t*)0x7fff001fedee = t243;
    *(uint8_t*)0x7fff001feded = t244;
    *(uint8_t*)0x7fff001fedec = t245;
    *(uint8_t*)0x7fff001fedeb = t246;
    *(uint8_t*)0x7fff001fedea = t247;
    *(uint8_t*)0x7fff001fede9 = t248;
    *(uint64_t*)0x7fff001fede8 = v4324;

    // 0x14270ca22: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t249;
    *(uint8_t*)0x7fff001fed7e = t250;
    *(uint8_t*)0x7fff001fed7d = t251;
    *(uint8_t*)0x7fff001fed7c = t252;
    *(uint8_t*)0x7fff001fed7b = t253;
    *(uint8_t*)0x7fff001fed7a = t254;
    *(uint8_t*)0x7fff001fed79 = t255;
    *(uint64_t*)0x7fff001fed78 = v4337;

    // 0x14270ca2d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v4350;

    // 0x14270ca3f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t256;
    *(uint8_t*)0x7fff001fed56 = t257;
    *(uint8_t*)0x7fff001fed55 = t258;
    *(uint8_t*)0x7fff001fed54 = t259;
    *(uint8_t*)0x7fff001fed53 = t260;
    *(uint8_t*)0x7fff001fed52 = t261;
    *(uint8_t*)0x7fff001fed51 = t262;
    *(uint64_t*)0x7fff001fed50 = v4365;

    // 0x14270ca4d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t263;
    *(uint8_t*)0x7fff001fed4e = t264;
    *(uint8_t*)0x7fff001fed4d = t265;
    *(uint8_t*)0x7fff001fed4c = t266;
    *(uint8_t*)0x7fff001fed4b = t267;
    *(uint8_t*)0x7fff001fed4a = t268;
    *(uint8_t*)0x7fff001fed49 = t269;
    *(uint64_t*)0x7fff001fed48 = v4378;

    // 0x14270ca5b: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t270;
    *(uint8_t*)0x7fff001fed2e = t271;
    *(uint8_t*)0x7fff001fed2d = t272;
    *(uint8_t*)0x7fff001fed2c = t273;
    *(uint8_t*)0x7fff001fed2b = t274;
    *(uint8_t*)0x7fff001fed2a = t275;
    *(uint8_t*)0x7fff001fed29 = t276;
    *(uint64_t*)0x7fff001fed28 = v4391;

    // 0x14270ca69: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4404;

    // 0x14270ca77: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4417;

    // 0x14270ca85: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t277;
    *(uint8_t*)0x7fff001fecf6 = t278;
    *(uint8_t*)0x7fff001fecf5 = t279;
    *(uint8_t*)0x7fff001fecf4 = t280;
    *(uint8_t*)0x7fff001fecf3 = t281;
    *(uint8_t*)0x7fff001fecf2 = t282;
    *(uint8_t*)0x7fff001fecf1 = t283;
    *(uint64_t*)0x7fff001fecf0 = v4430;

    // 0x14270ca9e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4447;

    // 0x14270cab7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4464;

    // 0x14270cac3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4479;

    // 0x14270cad7: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4498;

    // 0x14270cae5: mov dword ptr [rbp - 0x54], esi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x14270cb46: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4626;

    // 0x14270cb5f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4654;

    // 0x14270cb81: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa437bb8ef1b844a;

    // 0x14270cb87: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x14270cbc5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x93676d46f1ab3922;

    // 0x14270cbce: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14270cbde: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4496;

    // 0x14270cc18: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4502e1627df76a69;

    // 0x14270cc22: mov dword ptr [rbp - 0x4c], edi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x14270cc6d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4994;

    // 0x14270cd7b: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5306;

    // 0x14270ce2b: and r10d, esi
    *(bytes<0>*)<sym> = t284;

    // 0x14270ce2e: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t285;
    *(uint8_t*)0x7fff001fedfe = t286;
    *(uint8_t*)0x7fff001fedfd = t287;
    *(uint8_t*)0x7fff001fedfc = t288;
    *(uint8_t*)0x7fff001fedfb = t289;
    *(uint8_t*)0x7fff001fedfa = t290;
    *(uint8_t*)0x7fff001fedf9 = t291;
    *(uint64_t*)0x7fff001fedf8 = v5528;

    // 0x14270ce57: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5581;

    // 0x14270ce6c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9b23042afe08780d;

    // 0x14270ce6f: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14270ceaf: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3df2f6c749e574d6;

    // 0x14270ceb6: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14270cef3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7698d4e059a24288;

    // 0x14270cefa: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14270cf6f: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t292;
    *(uint8_t*)0x7fff001fedae = t293;
    *(uint8_t*)0x7fff001fedad = t294;
    *(uint8_t*)0x7fff001fedac = t295;
    *(uint8_t*)0x7fff001fedab = t296;
    *(uint8_t*)0x7fff001fedaa = t297;
    *(uint8_t*)0x7fff001feda9 = t298;
    *(uint64_t*)0x7fff001feda8 = v5920;

    // 0x14270d048: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6184;

    // 0x14270d0b8: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t299;
    *(uint8_t*)0x7fff001fed86 = t300;
    *(uint8_t*)0x7fff001fed85 = t301;
    *(uint8_t*)0x7fff001fed84 = t302;
    *(uint8_t*)0x7fff001fed83 = t303;
    *(uint8_t*)0x7fff001fed82 = t304;
    *(uint8_t*)0x7fff001fed81 = t305;
    *(uint64_t*)0x7fff001fed80 = v6164;

    // 0x14270d0f8: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t306;
    *(uint8_t*)0x7fff001fee06 = t307;
    *(uint8_t*)0x7fff001fee05 = t308;
    *(uint8_t*)0x7fff001fee04 = t309;
    *(uint8_t*)0x7fff001fee03 = t310;
    *(uint8_t*)0x7fff001fee02 = t311;
    *(uint8_t*)0x7fff001fee01 = t312;
    *(uint64_t*)0x7fff001fee00 = v6423;

    // 0x14270d193: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x14270d1a3: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x14270d1be: mov qword ptr [r15 + r8], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6681;

    // 0x14270d1c4: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x14270d1d1: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x14270d1e1: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fee47 = t313;
    *(uint8_t*)0x7fff001fee46 = t314;
    *(uint8_t*)0x7fff001fee45 = t315;
    *(uint8_t*)0x7fff001fee44 = t316;
    *(uint8_t*)0x7fff001fee43 = t317;
    *(uint8_t*)0x7fff001fee42 = t318;
    *(uint8_t*)0x7fff001fee41 = t319;
    *(uint64_t*)0x7fff001fee40 = v6733;

    // 0x14270d1e4: mov qword ptr [r15 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
    *(uint64_t*)0x7fff001fee48 = v6206;

    // 0x14270d1e8: mov qword ptr [r15 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t327;
    *(uint8_t*)0x7fff001fee76 = t328;
    *(uint8_t*)0x7fff001fee75 = t329;
    *(uint8_t*)0x7fff001fee74 = t330;
    *(uint8_t*)0x7fff001fee73 = t331;
    *(uint8_t*)0x7fff001fee72 = t332;
    *(uint8_t*)0x7fff001fee71 = t333;
    *(uint64_t*)0x7fff001fee70 = v6369;

    // 0x14270d1ec: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t334;
    *(uint8_t*)0x7fff001fee8e = t335;
    *(uint8_t*)0x7fff001fee8d = t336;
    *(uint8_t*)0x7fff001fee8c = t337;
    *(uint8_t*)0x7fff001fee8b = t338;
    *(uint8_t*)0x7fff001fee8a = t339;
    *(uint8_t*)0x7fff001fee89 = t340;
    *(uint64_t*)0x7fff001fee88 = v6587;

    // 0x14270d1f0: mov qword ptr [r15 + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = t341;
    *(uint8_t*)0x7fff001feeee = t342;
    *(uint8_t*)0x7fff001feeed = t343;
    *(uint8_t*)0x7fff001feeec = t344;
    *(uint8_t*)0x7fff001feeeb = t345;
    *(uint8_t*)0x7fff001feeea = t346;
    *(uint8_t*)0x7fff001feee9 = t347;
    *(uint64_t*)0x7fff001feee8 = v6514;

    // 0x14270d27b: or ebx, r8d
    *(bytes<0>*)<sym> = t348;

    // 0x14270d27e: cmp rsi, rdi
    *(bytes<0>*)<sym> = t349;

    // 0x14270d281: adc eax, r8d
    *(bytes<0>*)<sym> = t350;

    // 0x14270d287: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6912;

    // 0x14270d28a: sbb eax, ebx
    *(bytes<0>*)<sym> = t351;

    // 0x14270d2bf: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t352;
    *(uint8_t*)0x7fff001fef2e = t353;
    *(uint8_t*)0x7fff001fef2d = t354;
    *(uint8_t*)0x7fff001fef2c = t355;
    *(uint8_t*)0x7fff001fef2b = t356;
    *(uint8_t*)0x7fff001fef2a = t357;
    *(uint8_t*)0x7fff001fef29 = t358;
    *(uint64_t*)0x7fff001fef28 = v7058;

    // 0x14270d35e: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7216;

    // 0x14270d3c0: mov qword ptr [r9 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t359;
    *(uint8_t*)0x7fff001fef46 = t360;
    *(uint8_t*)0x7fff001fef45 = t361;
    *(uint8_t*)0x7fff001fef44 = t362;
    *(uint8_t*)0x7fff001fef43 = t363;
    *(uint8_t*)0x7fff001fef42 = t364;
    *(uint8_t*)0x7fff001fef41 = t365;
    *(uint64_t*)0x7fff001fef40 = v7347;

    // 0x14270d405: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t366;
    *(uint8_t*)0x7fff001fef96 = t367;
    *(uint8_t*)0x7fff001fef95 = t368;
    *(uint8_t*)0x7fff001fef94 = t369;
    *(uint8_t*)0x7fff001fef93 = t370;
    *(uint8_t*)0x7fff001fef92 = t371;
    *(uint8_t*)0x7fff001fef91 = t372;
    *(uint64_t*)0x7fff001fef90 = v7432;

    // 0x14270d466: or eax, r10d
    *(bytes<0>*)<sym> = t373;

    // 0x14270d4ca: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7659;

    // 0x14270d4d1: mov qword ptr [r9 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7678;

    // 0x14270d5c4: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
    *(uint64_t*)0x7fff001fefb0 = v7933;

    // 0x14270d5e0: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7962;

    // 0x1403adbb0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x1403adbb5;

    // 0x1403adbbd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x1403adbc1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t381;
    *(uint8_t*)0x7fff001feff6 = t382;
    *(uint8_t*)0x7fff001feff5 = t383;
    *(uint8_t*)0x7fff001feff4 = t384;
    *(uint8_t*)0x7fff001feff3 = t385;
    *(uint8_t*)0x7fff001feff2 = t386;
    *(uint8_t*)0x7fff001feff1 = t387;
    *(uint64_t*)0x7fff001feff0 = v8164;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t388;
    *(uint8_t*)0x7fff001fefee = t389;
    *(uint8_t*)0x7fff001fefed = t390;
    *(uint8_t*)0x7fff001fefec = t391;
    *(uint8_t*)0x7fff001fefeb = t392;
    *(uint8_t*)0x7fff001fefea = t393;
    *(uint8_t*)0x7fff001fefe9 = t394;
    *(uint64_t*)0x7fff001fefe8 = v8172;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t395;
    *(uint8_t*)0x7fff001fefe6 = t396;
    *(uint8_t*)0x7fff001fefe5 = t397;
    *(uint8_t*)0x7fff001fefe4 = t398;
    *(uint8_t*)0x7fff001fefe3 = t399;
    *(uint8_t*)0x7fff001fefe2 = t400;
    *(uint8_t*)0x7fff001fefe1 = t401;
    *(uint64_t*)0x7fff001fefe0 = v8204;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t402;
    *(uint8_t*)0x7fff001fefde = t403;
    *(uint8_t*)0x7fff001fefdd = t404;
    *(uint8_t*)0x7fff001fefdc = t405;
    *(uint8_t*)0x7fff001fefdb = t406;
    *(uint8_t*)0x7fff001fefda = t407;
    *(uint8_t*)0x7fff001fefd9 = t408;
    *(uint64_t*)0x7fff001fefd8 = v8202;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x108bda169a4bae32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x108bda169a4bae34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;
```

# Devirtualized pseudocode — chain driver_140476793

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140476793` |
| seed | `0x523d2a2687a3081` |
| insns_emulated | `3757` |
| expected_insns | `1083` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd13f80f4413b4016` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 990 |
| raw mem_writes | 6587 |
| stmts after lifting | 2437 |
| constant-only writes before fold | 1509 |
| constant-only writes after fold  | 1509 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 760 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0xd13f80f4413b2bae
   rcx = 0x0
   rdx = 0x52414d44
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd13f80f4413b4018
```

## CSE common sub-expressions

```
    t1 = (v4948 * v4935)
    t2 = (v4956 ^ v4954)
    t3 = (v4960 * v4954)
    t4 = (v4971 >> 0x3c)
    t5 = (v4980 >> 0x20)
    t6 = (v4982 >> (zext<64>(extract<7:0>(v4973)) & 0x3f))
    t7 = (v4989 ^ v4967)
    t8 = (v5023 * v4954)
    t9 = (v5036 ^ v5034)
   t10 = (v5040 * v5034)
   t11 = (v5051 >> 0x3c)
   t12 = (v5060 >> 0x20)
   t13 = (v5062 >> (zext<64>(extract<7:0>(v5053)) & 0x3f))
   t14 = (v5069 ^ v5047)
   t15 = (v5076 * v5034)
   t16 = (v5083 ^ v5030)
   t17 = (v4958 ^ v5094)
   t18 = (v5096 * v5094)
   t19 = (v5107 >> 0x3c)
   t20 = (v5116 >> 0x20)
   t21 = (v5118 >> (zext<64>(extract<7:0>(v5109)) & 0x3f))
   t22 = (v5132 + v5087)
   t23 = (v5125 ^ v5103)
   t24 = (v5142 * v5094)
   t25 = (v5149 ^ v5030)
   t26 = (v5162 ^ v5160)
   t27 = (v5175 * v5160)
   t28 = (v5186 >> 0x3c)
   t29 = (v5195 >> 0x20)
   t30 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
   t31 = (v5211 ^ v5153)
   t32 = (v5204 ^ v5182)
   t33 = (v5220 * v5160)
   t34 = (v5227 ^ v5030)
   t35 = (v5238 ^ v5231)
   t36 = (v5240 | v5213)
   t37 = concat(0x0, ((v5284 == 1) ? 0x1 : 0x0))
   t38 = (v5290 ^ v5288)
   t39 = (v5292 * v5288)
   t40 = (v5303 >> 0x3c)
   t41 = (v5312 >> 0x20)
   t42 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
   t43 = (v5321 ^ v5299)
   t44 = (v5328 * v5288)
   t45 = (v5335 ^ v5030)
   t46 = concat(0x0, ((v5354 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5360)
   t48 = (v5361 * v5134)
   t49 = (v5587 - v5372)
   t50 = (v5589 + 0xb7e86)
   t51 = (v5618 + v5597)
   t52 = (v5811 - v5818)
   t53 = (v5834 + v5826)
   t54 = (v6054 - v5848)
   t55 = (v6263 - v5848)
   t56 = (v6281 + v6273)
   t57 = (v6320 ^ v6318)
   t58 = (v6322 * v6318)
   t59 = (v6333 >> 0x3c)
   t60 = (v6342 >> 0x20)
   t61 = (v6344 >> (zext<64>(extract<7:0>(v6335)) & 0x3f))
   t62 = (v6351 ^ v6329)
   t63 = (v6517 * v6318)
   t64 = (v6530 ^ v6528)
   t65 = (v6532 * v6528)
   t66 = (v6543 >> 0x3c)
   t67 = (v6552 >> 0x20)
   t68 = (v6554 >> (zext<64>(extract<7:0>(v6545)) & 0x3f))
   t69 = (v6561 ^ v6539)
   t70 = (v6568 * v6528)
   t71 = (v6524 ^ v6575)
   t72 = (v6586 ^ v6579)
   t73 = (v6597 ^ v6595)
   t74 = (v6599 * v6595)
   t75 = (v6610 >> 0x3c)
   t76 = (v6619 >> 0x20)
   t77 = (v6621 >> (zext<64>(extract<7:0>(v6612)) & 0x3f))
   t78 = (v6628 ^ v6606)
   t79 = (v6635 * v6595)
   t80 = (v6642 ^ v6575)
   t81 = (v6655 ^ v6653)
   t82 = (v6657 * v6653)
   t83 = (v6668 >> 0x3c)
   t84 = (v6677 >> 0x20)
   t85 = (v6679 >> (zext<64>(extract<7:0>(v6670)) & 0x3f))
   t86 = (v6693 ^ v6646)
   t87 = (v6695 | v6588)
   t88 = (v6686 ^ v6664)
   t89 = (v6709 * v6653)
   t90 = (v6716 ^ v6575)
   t91 = (v6727 ^ v6720)
   t92 = (v6770 - v6762)
   t93 = (v6729 | v6702)
   t94 = concat(0x0, ((v6789 == 1) ? 0x1 : 0x0))
   t95 = (v6316 ^ v6814)
   t96 = (v6816 * v6814)
   t97 = (v6827 >> 0x3c)
   t98 = (v6836 >> 0x20)
   t99 = (v6838 >> (zext<64>(extract<7:0>(v6829)) & 0x3f))
  t100 = (v6845 ^ v6823)
  t101 = (v6852 * v6814)
  t102 = (v6859 ^ v6575)
  t103 = (v6881 - v5848)
  t104 = (v6915 + v6907)
  t105 = (v6762 + v6370)
  t106 = (v6933 + v6958)
  t107 = (v7021 * v7017)
  t108 = (v7027 * v7019)
  t109 = (v7033 * v7019)
  t110 = (v7056 + v7052)
  t111 = (v7029 - v7052)
  t112 = (v7040 - v7052)
  t113 = concat(extract<63:8>(v7148), 0x1)
  t114 = concat(extract<63:8>(v7148), 0x0)
  t115 = zext<?>(v7633)
  t116 = (v7638 - v7634)
  t117 = -(v7634)
  t118 = (v7634 + v7648)
  t119 = (v7654 - v7648)
  t120 = (v7736 * v7631)
  t121 = (v7760 - v7756)
  t122 = (v7746 - v7756)
  t123 = (v7910 - v7903)
  t124 = (v7920 + v7912)
  t125 = (v8134 + v6863)
  t126 = (v8172 + v8164)
  t127 = (v8126 + v5372)
  t128 = (v8328 + v6968)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2050)
  t137 = extract<55:48>(v2050)
  t138 = extract<47:40>(v2050)
  t139 = extract<39:32>(v2050)
  t140 = extract<31:24>(v2050)
  t141 = extract<23:16>(v2050)
  t142 = extract<15:8>(v2050)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2051)
  t165 = extract<55:48>(v2051)
  t166 = extract<47:40>(v2051)
  t167 = extract<39:32>(v2051)
  t168 = extract<31:24>(v2051)
  t169 = extract<23:16>(v2051)
  t170 = extract<15:8>(v2051)
  t171 = extract<63:56>(v2053)
  t172 = extract<55:48>(v2053)
  t173 = extract<47:40>(v2053)
  t174 = extract<39:32>(v2053)
  t175 = extract<31:24>(v2053)
  t176 = extract<23:16>(v2053)
  t177 = extract<15:8>(v2053)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2403)
  t193 = extract<55:48>(v2403)
  t194 = extract<47:40>(v2403)
  t195 = extract<39:32>(v2403)
  t196 = extract<31:24>(v2403)
  t197 = extract<23:16>(v2403)
  t198 = extract<15:8>(v2403)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2049)
  t207 = extract<55:48>(v2049)
  t208 = extract<47:40>(v2049)
  t209 = extract<39:32>(v2049)
  t210 = extract<31:24>(v2049)
  t211 = extract<23:16>(v2049)
  t212 = extract<15:8>(v2049)
  t213 = extract<63:56>(v3896)
  t214 = extract<55:48>(v3896)
  t215 = extract<47:40>(v3896)
  t216 = extract<39:32>(v3896)
  t217 = extract<31:24>(v3896)
  t218 = extract<23:16>(v3896)
  t219 = extract<15:8>(v3896)
  t220 = extract<63:56>(v4935)
  t221 = extract<55:48>(v4935)
  t222 = extract<47:40>(v4935)
  t223 = extract<39:32>(v4935)
  t224 = extract<31:24>(v4935)
  t225 = extract<23:16>(v4935)
  t226 = extract<15:8>(v4935)
  t227 = extract<63:56>(v5038)
  t228 = extract<55:48>(v5038)
  t229 = extract<47:40>(v5038)
  t230 = extract<39:32>(v5038)
  t231 = extract<31:24>(v5038)
  t232 = extract<23:16>(v5038)
  t233 = extract<15:8>(v5038)
  t234 = (v5339 - v5346)
  t235 = (extract<31:0>(v5358) & extract<31:0>(v5286))
  t236 = extract<63:56>(v5372)
  t237 = extract<55:48>(v5372)
  t238 = extract<47:40>(v5372)
  t239 = extract<39:32>(v5372)
  t240 = extract<31:24>(v5372)
  t241 = extract<23:16>(v5372)
  t242 = extract<15:8>(v5372)
  t243 = extract<63:56>(v6396)
  t244 = extract<55:48>(v6396)
  t245 = extract<47:40>(v6396)
  t246 = extract<39:32>(v6396)
  t247 = extract<31:24>(v6396)
  t248 = extract<23:16>(v6396)
  t249 = extract<15:8>(v6396)
  t250 = extract<63:56>(v6409)
  t251 = extract<55:48>(v6409)
  t252 = extract<47:40>(v6409)
  t253 = extract<39:32>(v6409)
  t254 = extract<31:24>(v6409)
  t255 = extract<23:16>(v6409)
  t256 = extract<15:8>(v6409)
  t257 = extract<63:56>(v6435)
  t258 = extract<55:48>(v6435)
  t259 = extract<47:40>(v6435)
  t260 = extract<39:32>(v6435)
  t261 = extract<31:24>(v6435)
  t262 = extract<23:16>(v6435)
  t263 = extract<15:8>(v6435)
  t264 = extract<63:56>(v6448)
  t265 = extract<55:48>(v6448)
  t266 = extract<47:40>(v6448)
  t267 = extract<39:32>(v6448)
  t268 = extract<31:24>(v6448)
  t269 = extract<23:16>(v6448)
  t270 = extract<15:8>(v6448)
  t271 = extract<63:56>(v6461)
  t272 = extract<55:48>(v6461)
  t273 = extract<47:40>(v6461)
  t274 = extract<39:32>(v6461)
  t275 = extract<31:24>(v6461)
  t276 = extract<23:16>(v6461)
  t277 = extract<15:8>(v6461)
  t278 = extract<63:56>(v6474)
  t279 = extract<55:48>(v6474)
  t280 = extract<47:40>(v6474)
  t281 = extract<39:32>(v6474)
  t282 = extract<31:24>(v6474)
  t283 = extract<23:16>(v6474)
  t284 = extract<15:8>(v6474)
  t285 = extract<63:56>(v6487)
  t286 = extract<55:48>(v6487)
  t287 = extract<47:40>(v6487)
  t288 = extract<39:32>(v6487)
  t289 = extract<31:24>(v6487)
  t290 = extract<23:16>(v6487)
  t291 = extract<15:8>(v6487)
  t292 = extract<63:56>(v6863)
  t293 = extract<55:48>(v6863)
  t294 = extract<47:40>(v6863)
  t295 = extract<39:32>(v6863)
  t296 = extract<31:24>(v6863)
  t297 = extract<23:16>(v6863)
  t298 = extract<15:8>(v6863)
  t299 = extract<63:56>(v6968)
  t300 = extract<55:48>(v6968)
  t301 = extract<47:40>(v6968)
  t302 = extract<39:32>(v6968)
  t303 = extract<31:24>(v6968)
  t304 = extract<23:16>(v6968)
  t305 = extract<15:8>(v6968)
  t306 = extract<63:56>(v7312)
  t307 = extract<55:48>(v7312)
  t308 = extract<47:40>(v7312)
  t309 = extract<39:32>(v7312)
  t310 = extract<31:24>(v7312)
  t311 = extract<23:16>(v7312)
  t312 = extract<15:8>(v7312)
  t313 = extract<63:56>(v7148)
  t314 = extract<55:48>(v7148)
  t315 = extract<47:40>(v7148)
  t316 = extract<39:32>(v7148)
  t317 = extract<31:24>(v7148)
  t318 = extract<23:16>(v7148)
  t319 = extract<15:8>(v7148)
  t320 = extract<63:56>(v7449)
  t321 = extract<55:48>(v7449)
  t322 = extract<47:40>(v7449)
  t323 = extract<39:32>(v7449)
  t324 = extract<31:24>(v7449)
  t325 = extract<23:16>(v7449)
  t326 = extract<15:8>(v7449)
  t327 = extract<63:56>(v7482)
  t328 = extract<55:48>(v7482)
  t329 = extract<47:40>(v7482)
  t330 = extract<39:32>(v7482)
  t331 = extract<31:24>(v7482)
  t332 = extract<23:16>(v7482)
  t333 = extract<15:8>(v7482)
  t334 = (extract<31:0>(v7631) * 0x8f125b3f)
  t335 = extract<63:56>(v7682)
  t336 = extract<55:48>(v7682)
  t337 = extract<47:40>(v7682)
  t338 = extract<39:32>(v7682)
  t339 = extract<31:24>(v7682)
  t340 = extract<23:16>(v7682)
  t341 = extract<15:8>(v7682)
  t342 = extract<63:56>(v7717)
  t343 = extract<55:48>(v7717)
  t344 = extract<47:40>(v7717)
  t345 = extract<39:32>(v7717)
  t346 = extract<31:24>(v7717)
  t347 = extract<23:16>(v7717)
  t348 = extract<15:8>(v7717)
  t349 = extract<63:56>(v7810)
  t350 = extract<55:48>(v7810)
  t351 = extract<47:40>(v7810)
  t352 = extract<39:32>(v7810)
  t353 = extract<31:24>(v7810)
  t354 = extract<23:16>(v7810)
  t355 = extract<15:8>(v7810)
  t356 = extract<63:56>(v7845)
  t357 = extract<55:48>(v7845)
  t358 = extract<47:40>(v7845)
  t359 = extract<39:32>(v7845)
  t360 = extract<31:24>(v7845)
  t361 = extract<23:16>(v7845)
  t362 = extract<15:8>(v7845)
  t363 = extract<63:56>(v7880)
  t364 = extract<55:48>(v7880)
  t365 = extract<47:40>(v7880)
  t366 = extract<39:32>(v7880)
  t367 = extract<31:24>(v7880)
  t368 = extract<23:16>(v7880)
  t369 = extract<15:8>(v7880)
  t370 = extract<63:56>(v8223)
  t371 = extract<55:48>(v8223)
  t372 = extract<47:40>(v8223)
  t373 = extract<39:32>(v8223)
  t374 = extract<31:24>(v8223)
  t375 = extract<23:16>(v8223)
  t376 = extract<15:8>(v8223)
  t377 = extract<7:0>(v8402)
  t378 = (0x2 * extract<7:0>(v8402))
  t379 = (0x3 * extract<7:0>(v8402))
  t380 = (0x4 * extract<7:0>(v8402))
  t381 = (0x5 * extract<7:0>(v8402))
  t382 = (0x6 * extract<7:0>(v8402))
  t383 = (0x7 * extract<7:0>(v8402))
  t384 = (0x8 * extract<7:0>(v8402))
  t385 = (0x9 * extract<7:0>(v8402))
  t386 = (0xa * extract<7:0>(v8402))
  t387 = (0xb * extract<7:0>(v8402))
  t388 = (0xc * extract<7:0>(v8402))
  t389 = (0xd * extract<7:0>(v8402))
  t390 = (0xe * extract<7:0>(v8402))
  t391 = (0xf * extract<7:0>(v8402))
  t392 = (0x10 * extract<7:0>(v8402))
  t393 = (0x11 * extract<7:0>(v8402))
  t394 = (0x12 * extract<7:0>(v8402))
  t395 = (0x13 * extract<7:0>(v8402))
  t396 = (0x14 * extract<7:0>(v8402))
  t397 = (0x15 * extract<7:0>(v8402))
  t398 = (0x16 * extract<7:0>(v8402))
  t399 = (0x17 * extract<7:0>(v8402))
  t400 = (0x18 * extract<7:0>(v8402))
  t401 = (0x19 * extract<7:0>(v8402))
  t402 = (0x1a * extract<7:0>(v8402))
  t403 = (0x1b * extract<7:0>(v8402))
  t404 = (0x1c * extract<7:0>(v8402))
  t405 = (0x1d * extract<7:0>(v8402))
  t406 = (0x1e * extract<7:0>(v8402))
  t407 = (0x1f * extract<7:0>(v8402))
  t408 = (0x20 * extract<7:0>(v8402))
  t409 = (0x21 * extract<7:0>(v8402))
  t410 = (0x22 * extract<7:0>(v8402))
  t411 = (0x23 * extract<7:0>(v8402))
  t412 = (0x24 * extract<7:0>(v8402))
  t413 = (0x25 * extract<7:0>(v8402))
  t414 = (0x26 * extract<7:0>(v8402))
  t415 = (0x27 * extract<7:0>(v8402))
  t416 = (0x28 * extract<7:0>(v8402))
  t417 = (0x29 * extract<7:0>(v8402))
  t418 = (0x2a * extract<7:0>(v8402))
  t419 = (0x2b * extract<7:0>(v8402))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f7dbd3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419bdede: mov rbp, rsp
    rbp = v2770;

    // 0x1419bdee8: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1419bdf19: mov rcx, rax
    rcx = v2803;

    // 0x1419bdf1c: mov r8, rax
    r8 = v2803;

    // 0x1419bdf3f: mov rdx, rcx
    rdx = v2911;

    // 0x1419bdf49: mov rdx, r8
    rdx = v2847;

    // 0x1419bdf50: mov r8, rdx
    r8 = v2937;

    // 0x1419bdf5f: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1419bdfa6: mov r8, rdx
    r8 = v3044;

    // 0x1419bdfc0: mov r11, rdi
    r11 = v3006;

    // 0x1419bdfd4: imul rdx, r8
    rdx = v3099;

    // 0x1419bdfd8: mov r14, rdx
    r14 = v3107;

    // 0x1419bdff5: mov r15, rdx
    r15 = v3152;

    // 0x1419bdffc: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1419be009: mov rcx, r10
    rcx = v3167;

    // 0x1419be00f: mov rax, r10
    rax = v3167;

    // 0x1419be027: mov r9, r13
    r9 = v3207;

    // 0x1419be035: mov rdi, rsi
    rdi = v3220;

    // 0x1419be047: add rdi, rdx
    rdi = v3233;

    // 0x1419be04a: mov r8, rdi
    r8 = v3248;

    // 0x1419be04d: add rdi, r9
    rdi = v3213;

    // 0x1419be0ea: mov rdx, rbx
    rdx = v3317;

    // 0x1419be187: mov rax, rcx
    rax = v3778;

    // 0x1419be1a7: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3044;

    // 0x1419be1ab: imul rcx, rbx
    rcx = v3808;

    // 0x1419be1dc: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2673;

    // 0x1419be1e3: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x1419be1ea: add rax, rcx
    rax = v3894;

    // 0x1419be1f4: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2803;

    // 0x1419be20c: mov r8, qword ptr [rbp - 0x60]
    r8 = v2860;

    // 0x1419be22e: mov r10, qword ptr [rbp - 0x18]
    r10 = v2937;

    // 0x1419be25e: mov rax, r15
    rax = v4033;

    // 0x1419be264: imul rax, rbx
    rax = v4037;

    // 0x1419be272: mov rsi, rdx
    rsi = v3915;

    // 0x1419be2a8: mov rax, r15
    rax = v4033;

    // 0x1419be2ae: imul rax, rbx
    rax = v4166;

    // 0x1419be2c8: mov rdx, rcx
    rdx = v4215;

    // 0x1419be2f3: mov rax, r15
    rax = v4033;

    // 0x1419be2f9: imul rax, rbx
    rax = v4298;

    // 0x1419be33d: mov rax, r15
    rax = v4033;

    // 0x1419be343: imul rax, rbx
    rax = v4425;

    // 0x1419be360: mov rdx, rcx
    rdx = v4474;

    // 0x1419be38b: mov rax, r15
    rax = v4033;

    // 0x1419be391: imul rax, rbx
    rax = v4557;

    // 0x1419be3d5: mov rax, r15
    rax = v4033;

    // 0x1419be3db: imul rax, rbx
    rax = v4684;

    // 0x1419be3f8: mov rdx, rcx
    rdx = v4733;

    // 0x1419be42e: mov rcx, r15
    rcx = v4033;

    // 0x1419be434: imul rcx, rbx
    rcx = v4827;

    // 0x1419be446: mov rsi, r8
    rsi = v3938;

    // 0x1419be44b: mov rax, rsi
    rax = v4869;

    // 0x1419be455: mov rax, rdx
    rax = v4886;

    // 0x1419be46b: mov r8, rax
    r8 = v4926;

    // 0x1419be46e: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x1419be480: imul rax, rcx
    rax = t1;

    // 0x1419be48e: mov rdi, rax
    rdi = v4950;

    // 0x1419be491: mov r9, rax
    r9 = v4950;

    // 0x1419be494: xor rdi, rsi
    rdi = t2;

    // 0x1419be497: imul rdi, rsi
    rdi = t3;

    // 0x1419be49b: mov rcx, rdi
    rcx = v4967;

    // 0x1419be49e: shr rcx, 0x3c
    rcx = t4;

    // 0x1419be4a2: mov rax, rdi
    rax = v4967;

    // 0x1419be4a5: shr rax, 0x20
    rax = t5;

    // 0x1419be4a9: shr rax, cl
    rax = t6;

    // 0x1419be4b3: mov r10, r8
    r10 = v5003;

    // 0x1419be4bd: xor rax, rdi
    rax = t7;

    // 0x1419be4c0: imul rax, rsi
    rax = t8;

    // 0x1419be4ce: mov rsi, r9
    rsi = v4958;

    // 0x1419be4d1: mov r14, r9
    r14 = v4958;

    // 0x1419be4d4: xor rsi, rdx
    rsi = t9;

    // 0x1419be4d7: imul rsi, rdx
    rsi = t10;

    // 0x1419be4db: mov rcx, rsi
    rcx = v5047;

    // 0x1419be4de: shr rcx, 0x3c
    rcx = t11;

    // 0x1419be4e2: mov rdi, rsi
    rdi = v5047;

    // 0x1419be4e5: shr rdi, 0x20
    rdi = t12;

    // 0x1419be4e9: shr rdi, cl
    rdi = t13;

    // 0x1419be4ec: xor rdi, rsi
    rdi = t14;

    // 0x1419be4ef: imul rdi, rdx
    rdi = t15;

    // 0x1419be4f3: xor rdi, rax
    rdi = t16;

    // 0x1419be500: xor r9, r8
    r9 = t17;

    // 0x1419be503: imul r9, r8
    r9 = t18;

    // 0x1419be507: mov rcx, r9
    rcx = v5103;

    // 0x1419be50a: shr rcx, 0x3c
    rcx = t19;

    // 0x1419be50e: mov rsi, r9
    rsi = v5103;

    // 0x1419be511: shr rsi, 0x20
    rsi = t20;

    // 0x1419be515: shr rsi, cl
    rsi = t21;

    // 0x1419be522: add rdx, rdi
    rdx = t22;

    // 0x1419be525: xor rsi, r9
    rsi = t23;

    // 0x1419be528: imul rsi, r8
    rsi = t24;

    // 0x1419be52c: xor rsi, rax
    rsi = t25;

    // 0x1419be539: mov r8, r14
    r8 = v5038;

    // 0x1419be540: xor r8, rdi
    r8 = t26;

    // 0x1419be543: imul r8, rdi
    r8 = t27;

    // 0x1419be547: mov rcx, r8
    rcx = v5182;

    // 0x1419be54a: shr rcx, 0x3c
    rcx = t28;

    // 0x1419be54e: mov r9, r8
    r9 = v5182;

    // 0x1419be551: shr r9, 0x20
    r9 = t29;

    // 0x1419be555: shr r9, cl
    r9 = t30;

    // 0x1419be562: xor rcx, rsi
    rcx = t31;

    // 0x1419be565: xor r9, r8
    r9 = t32;

    // 0x1419be568: imul r9, rdi
    r9 = t33;

    // 0x1419be56c: xor r9, rax
    r9 = t34;

    // 0x1419be579: xor rdi, r9
    rdi = t35;

    // 0x1419be57c: mov rsi, r15
    rsi = v4033;

    // 0x1419be582: imul rsi, rbx
    rsi = v5249;

    // 0x1419be58f: or rdi, rcx
    rdi = t36;

    // 0x1419be592: sete sil
    rsi = t37;

    // 0x1419be5a0: mov r8, r14
    r8 = v5038;

    // 0x1419be5a3: xor r8, rdi
    r8 = t38;

    // 0x1419be5a6: imul r8, rdi
    r8 = t39;

    // 0x1419be5aa: mov rcx, r8
    rcx = v5299;

    // 0x1419be5ad: shr rcx, 0x3c
    rcx = t40;

    // 0x1419be5b1: mov r9, r8
    r9 = v5299;

    // 0x1419be5b4: shr r9, 0x20
    r9 = t41;

    // 0x1419be5b8: shr r9, cl
    r9 = t42;

    // 0x1419be5bb: xor r9, r8
    r9 = t43;

    // 0x1419be5be: imul r9, rdi
    r9 = t44;

    // 0x1419be5c2: xor r9, rax
    r9 = t45;

    // 0x1419be5d7: sete al
    rax = t46;

    // 0x1419be5da: and eax, esi
    rax = t47;

    // 0x1419be5dc: imul rax, rdx
    rax = t48;

    // 0x1419be5e0: mov r10, rax
    r10 = v5368;

    // 0x1419be5ed: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3167;

    // 0x1419be5f4: mov rax, r14
    rax = v5376;

    // 0x1419be5f7: xor rax, rsi
    rax = v5374;

    // 0x1419be5fe: mov rcx, rax
    rcx = v5387;

    // 0x1419be605: mov rdx, rax
    rdx = v5387;

    // 0x1419be61c: mov r8, r14
    r8 = v5376;

    // 0x1419be61f: xor r8, rdi
    r8 = v5423;

    // 0x1419be626: mov rcx, r8
    rcx = v5434;

    // 0x1419be62d: mov rax, r8
    rax = v5434;

    // 0x1419be64f: mov rdi, r14
    rdi = v5376;

    // 0x1419be652: xor rdi, rsi
    rdi = v5485;

    // 0x1419be659: mov rcx, rdi
    rcx = v5496;

    // 0x1419be660: mov r8, rdi
    r8 = v5496;

    // 0x1419be68e: mov rsi, rdx
    rsi = v5554;

    // 0x1419be691: mov r11, qword ptr [rbp - 0x40]
    r11 = v2971;

    // 0x1419be698: mov r9, rbx
    r9 = v3826;

    // 0x1419be6af: sub rdx, r10
    rdx = t49;

    // 0x1419be6b2: mov r15, r10
    r15 = v5372;

    // 0x1419be6b9: add rdx, 0xb7e86
    rdx = t50;

    // 0x1419be6c0: imul rdx, rdi
    rdx = v5610;

    // 0x1419be6db: mov rdi, r14
    rdi = v5376;

    // 0x1419be6de: xor rdi, rsi
    rdi = v5642;

    // 0x1419be6e5: mov rcx, rdi
    rcx = v5653;

    // 0x1419be6ec: mov r8, rdi
    r8 = v5653;

    // 0x1419be700: mov r10, r9
    r10 = v5693;

    // 0x1419be71d: mov r8, rsi
    r8 = v5736;

    // 0x1419be72a: mov rdi, r14
    rdi = v5376;

    // 0x1419be72d: xor rdi, rsi
    rdi = v5740;

    // 0x1419be734: mov rcx, rdi
    rcx = v5751;

    // 0x1419be73b: mov r9, rdi
    r9 = v5751;

    // 0x1419be75a: add rdx, r15
    rdx = t51;

    // 0x1419be75d: sub r9, rdx
    r9 = t52;

    // 0x1419be76a: add r10, r9
    r10 = t53;

    // 0x1419be771: add r10, rdx
    r10 = v5818;

    // 0x1419be77e: mov rax, r14
    rax = v5376;

    // 0x1419be781: xor rax, rsi
    rax = v5856;

    // 0x1419be788: mov rcx, rax
    rcx = v5867;

    // 0x1419be78f: mov rdx, rax
    rdx = v5867;

    // 0x1419be7a6: mov r9, r14
    r9 = v5376;

    // 0x1419be7a9: xor r9, rdi
    r9 = v5903;

    // 0x1419be7b0: mov rcx, r9
    rcx = v5914;

    // 0x1419be7b7: mov rax, r9
    rax = v5914;

    // 0x1419be7d9: mov rdi, r14
    rdi = v5376;

    // 0x1419be7dc: xor rdi, rsi
    rdi = v5965;

    // 0x1419be7e3: mov rcx, rdi
    rcx = v5976;

    // 0x1419be7ea: mov r9, rdi
    r9 = v5976;

    // 0x1419be818: mov r8, r11
    r8 = v5563;

    // 0x1419be81e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3152;

    // 0x1419be82f: sub r9, r10
    r9 = t54;

    // 0x1419be83e: mov r11, r9
    r11 = v6077;

    // 0x1419be85b: mov rdi, r14
    rdi = v5376;

    // 0x1419be85e: xor rdi, rsi
    rdi = v6110;

    // 0x1419be865: mov rcx, rdi
    rcx = v6121;

    // 0x1419be86c: mov r9, rdi
    r9 = v6121;

    // 0x1419be873: shr r9, cl
    r9 = v6136;

    // 0x1419be89c: xor r14, rsi
    r14 = v6187;

    // 0x1419be8a3: mov rcx, r14
    rcx = v6196;

    // 0x1419be8aa: mov r9, r14
    r9 = v6196;

    // 0x1419be8c7: mov rax, r9
    rax = v6245;

    // 0x1419be8ca: sub rax, r10
    rax = t55;

    // 0x1419be8cd: sub rax, r11
    rax = v6265;

    // 0x1419be8da: add r15, rax
    r15 = t56;

    // 0x1419be8f0: mov r14, r8
    r14 = v6041;

    // 0x1419be8f6: mov r8, qword ptr [r13 + 0x30]
    r8 = v2050;

    // 0x1419be904: mov r9, r8
    r9 = v6316;

    // 0x1419be907: xor r9, rax
    r9 = t57;

    // 0x1419be90a: imul r9, rax
    r9 = t58;

    // 0x1419be90e: mov rcx, r9
    rcx = v6329;

    // 0x1419be911: shr rcx, 0x3c
    rcx = t59;

    // 0x1419be915: mov rdi, r9
    rdi = v6329;

    // 0x1419be918: shr rdi, 0x20
    rdi = t60;

    // 0x1419be91c: shr rdi, cl
    rdi = t61;

    // 0x1419be91f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3006;

    // 0x1419be923: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3107;

    // 0x1419be92a: mov rsi, qword ptr [r13]
    rsi = v2710;

    // 0x1419be93d: mov rsi, qword ptr [r13 + 0x50]
    rsi = v2054;

    // 0x1419be948: mov rsi, qword ptr [r13 + 0x88]
    rsi = v2058;

    // 0x1419be956: mov rsi, qword ptr [r13 + 0xc0]
    rsi = v2390;

    // 0x1419be961: mov rsi, qword ptr [r13 + 0xf8]
    rsi = v2053;

    // 0x1419be96f: mov rsi, qword ptr [r13 + 0x120]
    rsi = v2057;

    // 0x1419be97d: mov rsi, qword ptr [r13 + 0x150]
    rsi = v2403;

    // 0x1419be98b: mov rsi, qword ptr [r13 + 0x158]
    rsi = v2059;

    // 0x1419be999: mov rsi, qword ptr [r13 + 0x170]
    rsi = v2049;

    // 0x1419be9a7: mov r12, r13
    r12 = v3892;

    // 0x1419be9aa: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3284;

    // 0x1419be9ae: mov r11, qword ptr [rbp - 0x50]
    r11 = v3832;

    // 0x1419be9b6: xor rdi, r9
    rdi = t62;

    // 0x1419be9b9: imul rdi, rax
    rdi = t63;

    // 0x1419be9c7: mov r11, r8
    r11 = v6316;

    // 0x1419be9ca: xor r11, r9
    r11 = t64;

    // 0x1419be9cd: imul r11, r9
    r11 = t65;

    // 0x1419be9d1: mov rcx, r11
    rcx = v6539;

    // 0x1419be9d4: shr rcx, 0x3c
    rcx = t66;

    // 0x1419be9d8: mov rax, r11
    rax = v6539;

    // 0x1419be9db: shr rax, 0x20
    rax = t67;

    // 0x1419be9df: shr rax, cl
    rax = t68;

    // 0x1419be9e2: xor rax, r11
    rax = t69;

    // 0x1419be9e5: imul rax, r9
    rax = t70;

    // 0x1419be9e9: xor rdi, rax
    rdi = t71;

    // 0x1419be9f6: xor r13, rdi
    r13 = t72;

    // 0x1419bea03: mov r11, r8
    r11 = v6316;

    // 0x1419bea06: xor r11, r9
    r11 = t73;

    // 0x1419bea09: imul r11, r9
    r11 = t74;

    // 0x1419bea0d: mov rcx, r11
    rcx = v6606;

    // 0x1419bea10: shr rcx, 0x3c
    rcx = t75;

    // 0x1419bea14: mov rdi, r11
    rdi = v6606;

    // 0x1419bea17: shr rdi, 0x20
    rdi = t76;

    // 0x1419bea1b: shr rdi, cl
    rdi = t77;

    // 0x1419bea1e: xor rdi, r11
    rdi = t78;

    // 0x1419bea21: imul rdi, r9
    rdi = t79;

    // 0x1419bea25: xor rdi, rax
    rdi = t80;

    // 0x1419bea32: mov rsi, r8
    rsi = v6316;

    // 0x1419bea35: xor rsi, r9
    rsi = t81;

    // 0x1419bea38: imul rsi, r9
    rsi = t82;

    // 0x1419bea3c: mov rcx, rsi
    rcx = v6664;

    // 0x1419bea3f: shr rcx, 0x3c
    rcx = t83;

    // 0x1419bea43: mov r11, rsi
    r11 = v6664;

    // 0x1419bea46: shr r11, 0x20
    r11 = t84;

    // 0x1419bea4a: shr r11, cl
    r11 = t85;

    // 0x1419bea57: xor rcx, rdi
    rcx = t86;

    // 0x1419bea5a: or rcx, r13
    rcx = t87;

    // 0x1419bea5d: xor r11, rsi
    r11 = t88;

    // 0x1419bea60: imul r11, r9
    r11 = t89;

    // 0x1419bea64: xor r11, rax
    r11 = t90;

    // 0x1419bea71: xor rsi, r11
    rsi = t91;

    // 0x1419bea81: mov r14, qword ptr [rbp - 0xc0]
    r14 = v6077;

    // 0x1419bea8c: add rdi, r10
    rdi = v5848;

    // 0x1419bea99: sub r13, rdi
    r13 = t92;

    // 0x1419beaa0: or rsi, rcx
    rsi = t93;

    // 0x1419beaa8: sete cl
    rcx = t94;

    // 0x1419beaad: mov rsi, rcx
    rsi = v6795;

    // 0x1419beab0: mov r11, qword ptr [rbp - 0x10]
    r11 = v3873;

    // 0x1419beab4: add r11, r8
    r11 = v6316;

    // 0x1419beac1: xor r8, rdx
    r8 = t95;

    // 0x1419beac4: imul r8, rdx
    r8 = t96;

    // 0x1419beac8: mov rcx, r8
    rcx = v6823;

    // 0x1419beacb: shr rcx, 0x3c
    rcx = t97;

    // 0x1419beacf: mov r9, r8
    r9 = v6823;

    // 0x1419bead2: shr r9, 0x20
    r9 = t98;

    // 0x1419bead6: shr r9, cl
    r9 = t99;

    // 0x1419bead9: xor r9, r8
    r9 = t100;

    // 0x1419beadc: imul r9, rdx
    r9 = t101;

    // 0x1419beae0: xor r9, rax
    r9 = t102;

    // 0x1419beaea: mov rax, r9
    rax = v6863;

    // 0x1419beaed: sub rax, r10
    rax = t103;

    // 0x1419beaf0: sub rax, r14
    rax = v6883;

    // 0x1419beaf3: sub rax, r15
    rax = v6891;

    // 0x1419beaf6: sub rax, r13
    rax = v6899;

    // 0x1419beb03: add rcx, rax
    rcx = t104;

    // 0x1419beb06: add rdi, qword ptr [rbp - 0x38]
    rdi = t105;

    // 0x1419beb0a: add rdi, r13
    rdi = v6925;

    // 0x1419beb0d: mov r8, rsi
    r8 = v6802;

    // 0x1419beb22: add rdi, rax
    rdi = t106;

    // 0x1419beb25: add rdi, rcx
    rdi = v6960;

    // 0x1419beb3d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5782;

    // 0x1419beb41: or rdi, qword ptr [rbp - 0x110]
    rdi = v5569;

    // 0x1419beb56: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4935;

    // 0x1419beb5a: mov rax, rdx
    rax = v7019;

    // 0x1419beb5d: imul rax, rsi
    rax = t107;

    // 0x1419beb6b: imul rcx, rdx
    rcx = t108;

    // 0x1419beb72: imul rsi, rdx
    rsi = t109;

    // 0x1419beb76: add rax, r13
    rax = v7023;

    // 0x1419beb79: imul rax, rdi
    rax = v7044;

    // 0x1419beb7d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5038;

    // 0x1419beb81: add rdx, rax
    rdx = t110;

    // 0x1419beb84: sub rcx, rax
    rcx = t111;

    // 0x1419beb87: sub rsi, rax
    rsi = t112;

    // 0x1419beb8a: mov rdi, rbx
    rdi = v6227;

    // 0x1419beb8d: mov rax, qword ptr [rbp - 0x28]
    rax = v6064;

    // 0x1419beb91: or rdi, rax
    rdi = v7084;

    // 0x1419beb9c: add rdx, rcx
    rdx = v7058;

    // 0x1419beb9f: sub rsi, rcx
    rsi = v7074;

    // 0x1419beba2: mov r10, r8
    r10 = v6941;

    // 0x1419beba5: or r10, qword ptr [rbp - 0x30]
    r10 = v6745;

    // 0x1419bebb1: add rsi, rdx
    rsi = v7108;

    // 0x1419bebb4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2971;

    // 0x1419bebbe: or r10, rax
    r10 = v7084;

    // 0x1419bebc1: mov rdi, r10
    rdi = v7162;

    // 0x1419bebc4: or rdi, rbx
    rdi = v6227;

    // 0x1419bebc7: mov r8, rbx
    r8 = v6227;

    // 0x1419bebd7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5718;

    // 0x1419bebe2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4015;

    // 0x1419bebe9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4045;

    // 0x1419bebfb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4146;

    // 0x1419bebff: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4174;

    // 0x1419bec0b: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4278;

    // 0x1419bec12: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4306;

    // 0x1419bec24: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4405;

    // 0x1419bec2b: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4433;

    // 0x1419bec36: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4537;

    // 0x1419bec3d: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4565;

    // 0x1419bec48: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4664;

    // 0x1419bec4f: mov r14, qword ptr [rbp - 0x140]
    r14 = v4692;

    // 0x1419bec5e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4796;

    // 0x1419bec65: mov r14, qword ptr [rbp - 0x130]
    r14 = v4835;

    // 0x1419bec70: mov r14, qword ptr [rbp - 0x128]
    r14 = v5003;

    // 0x1419bec77: mov rbx, qword ptr [rbp - 0x120]
    rbx = v5257;

    // 0x1419bec89: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6968;

    // 0x1419bec96: setne sil
    rsi = t113;

    // 0x1419bec9a: or sil, al
    rsi = t113;

    // 0x1419bec9d: and sil, r15b
    rsi = t114;

    // 0x1419beca4: or rsi, rdi
    rsi = v7171;

    // 0x1419beca7: mov rbx, rdi
    rbx = v7171;

    // 0x1419becae: add r11, r13
    r11 = v6989;

    // 0x1419becb6: mov rax, qword ptr [rbp - 0xd0]
    rax = v6383;

    // 0x1419becbd: sub rax, rcx
    rax = v7386;

    // 0x1419becc0: mov r11, qword ptr [rbp - 0x20]
    r11 = v6999;

    // 0x1419becc4: or r10, r11
    r10 = v7396;

    // 0x1419becc7: or r10, r8
    r10 = v7398;

    // 0x1419becca: imul rax, r10
    rax = v7388;

    // 0x1419becce: add rax, rcx
    rax = v7412;

    // 0x1419becd6: mov rax, qword ptr [rbp - 0xd8]
    rax = v6396;

    // 0x1419becdd: sub rax, rdx
    rax = v7435;

    // 0x1419bece0: imul rax, r10
    rax = v7437;

    // 0x1419bece4: add rax, rdx
    rax = v7445;

    // 0x1419becec: mov rax, qword ptr [rbp - 0xe0]
    rax = v6409;

    // 0x1419becf3: sub rax, r9
    rax = v7468;

    // 0x1419becf6: imul rax, r10
    rax = v7470;

    // 0x1419becfa: add rax, r9
    rax = v7478;

    // 0x1419bed05: mov rcx, r11
    rcx = v7396;

    // 0x1419bed08: mov r15, qword ptr [rbp - 0x190]
    r15 = v2792;

    // 0x1419bed0f: imul rcx, r15
    rcx = v7503;

    // 0x1419bed1d: mov rax, rcx
    rax = v7505;

    // 0x1419bed51: mov rcx, r15
    rcx = v7549;

    // 0x1419bed54: mov r15, qword ptr [rbp - 0x18]
    r15 = v7086;

    // 0x1419bed5c: add rax, r14
    rax = v7517;

    // 0x1419bed5f: sub rcx, r14
    rcx = v7557;

    // 0x1419bed62: mov r14, qword ptr [rbp - 0x58]
    r14 = v7126;

    // 0x1419bed6a: add rcx, rax
    rcx = v7565;

    // 0x1419bed75: mov rax, qword ptr [rbp - 0x180]
    rax = v3896;

    // 0x1419bed80: add rax, r13
    rax = v6989;

    // 0x1419bed8b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6448;

    // 0x1419bed92: imul eax, edi, 0x8f125b3f
    rax = t115;

    // 0x1419bed98: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3778;

    // 0x1419bed9f: sub rdx, rax
    rdx = t116;

    // 0x1419beda2: imul rdx, r11
    rdx = v7640;

    // 0x1419beda6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3167;

    // 0x1419bedad: sub rcx, rax
    rcx = t117;

    // 0x1419bedb0: add rax, rdx
    rax = t118;

    // 0x1419bedb3: sub rcx, rdx
    rcx = t119;

    // 0x1419bedba: add rcx, rax
    rcx = v7662;

    // 0x1419bedc5: mov rax, qword ptr [rbp - 0xf0]
    rax = v6435;

    // 0x1419bedcc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7276;

    // 0x1419bedd0: sub rax, rcx
    rax = v7701;

    // 0x1419bedd3: imul rax, r10
    rax = v7705;

    // 0x1419bedd7: add rax, rcx
    rax = v7713;

    // 0x1419bedec: mov rcx, rdi
    rcx = v7631;

    // 0x1419bedef: imul rax, rdi
    rax = t120;

    // 0x1419bedf3: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7230;

    // 0x1419bedf7: sub rcx, rdi
    rcx = v7738;

    // 0x1419bedfa: mov rdx, r11
    rdx = v7396;

    // 0x1419bedfd: imul rdx, rcx
    rdx = v7746;

    // 0x1419bee01: sub rax, rdi
    rax = v7740;

    // 0x1419bee04: lea r8, [rdx + rdi]
    r8 = v7756;

    // 0x1419bee08: sub rax, rdx
    rax = t121;

    // 0x1419bee0b: sub rcx, rdx
    rcx = t122;

    // 0x1419bee12: add r8, rax
    r8 = v7768;

    // 0x1419bee15: sub rcx, rax
    rcx = v7778;

    // 0x1419bee1c: add rcx, r8
    rcx = v7790;

    // 0x1419bee27: mov rax, qword ptr [rbp - 0xf8]
    rax = v6461;

    // 0x1419bee2e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7213;

    // 0x1419bee35: sub rax, rcx
    rax = v7829;

    // 0x1419bee38: imul rax, r10
    rax = v7833;

    // 0x1419bee3c: add rax, rcx
    rax = v7841;

    // 0x1419bee47: mov rax, qword ptr [rbp - 0x100]
    rax = v6474;

    // 0x1419bee4e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7247;

    // 0x1419bee55: sub rax, rcx
    rax = v7864;

    // 0x1419bee58: imul rax, r10
    rax = v7868;

    // 0x1419bee5c: add rax, rcx
    rax = v7876;

    // 0x1419bee71: mov r8, qword ptr [rbp - 0x40]
    r8 = v2971;

    // 0x1419bee78: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6487;

    // 0x1419bee7f: sub rdx, rax
    rdx = t123;

    // 0x1419bee8c: add rcx, rdx
    rcx = t124;

    // 0x1419beea0: add rdx, rcx
    rdx = v7936;

    // 0x1419beeab: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6370;

    // 0x1419beeaf: mov rax, rdi
    rax = v7963;

    // 0x1419beeb2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7299;

    // 0x1419beeb9: sub rax, rsi
    rax = v7965;

    // 0x1419beed2: sub rax, rcx
    rax = v7991;

    // 0x1419beef7: sub rax, rsi
    rax = v8023;

    // 0x1419beefa: add rsi, rcx
    rsi = v7987;

    // 0x1419beefd: sub rax, rcx
    rax = v8030;

    // 0x1419bef00: add rsi, rdx
    rsi = v8017;

    // 0x1419bef03: sub rax, rdx
    rax = v8046;

    // 0x1419bef17: add rcx, rsi
    rcx = v8054;

    // 0x1419bef2f: mov r8, qword ptr [rbp - 0x70]
    r8 = v6422;

    // 0x1419bef33: mov rdx, rdi
    rdx = v7963;

    // 0x1419bef5b: add rdx, qword ptr [rbp - 0xb8]
    rdx = t125;

    // 0x1419bef62: sub rdx, rsi
    rdx = v8156;

    // 0x1419bef6f: add rdi, rdx
    rdi = t126;

    // 0x1419bef77: add rsi, rax
    rsi = v8105;

    // 0x1419bef87: add rax, rdi
    rax = v8196;

    // 0x1419bef92: add rcx, qword ptr [rbp - 0x60]
    rcx = t127;

    // 0x1419befa8: mov rdx, r11
    rdx = v7396;

    // 0x1419befab: imul rax, r11
    rax = v8242;

    // 0x1419befb9: imul rdx, rcx
    rdx = v8250;

    // 0x1419befd5: sub rdx, rcx
    rdx = v8252;

    // 0x1419befd8: mov rsi, rdx
    rsi = v8278;

    // 0x1419befef: add rax, rcx
    rax = v8302;

    // 0x1419beff2: add rax, rdx
    rax = v8310;

    // 0x1419bf002: add rcx, qword ptr [rbp - 0x10]
    rcx = t128;

    // 0x1419bf00d: pop rbp
    rbp = v2057;

    // 0x1404454c9: mov rsp, r12
    rsp = v6500;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7148;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7367;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7416;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7449;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7482;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7612;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7682;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7717;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7810;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7845;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7880;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7944;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404454d9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t129;
    *(uint8_t*)0x7fff001fee4e = t130;
    *(uint8_t*)0x7fff001fee4d = t131;
    *(uint8_t*)0x7fff001fee4c = t132;
    *(uint8_t*)0x7fff001fee4b = t133;
    *(uint8_t*)0x7fff001fee4a = t134;
    *(uint8_t*)0x7fff001fee49 = t135;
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
    *(uint8_t*)0x7fff001fee77 = t136;
    *(uint8_t*)0x7fff001fee76 = t137;
    *(uint8_t*)0x7fff001fee75 = t138;
    *(uint8_t*)0x7fff001fee74 = t139;
    *(uint8_t*)0x7fff001fee73 = t140;
    *(uint8_t*)0x7fff001fee72 = t141;
    *(uint8_t*)0x7fff001fee71 = t142;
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
    *(uint8_t*)0x7fff001fee97 = t143;
    *(uint8_t*)0x7fff001fee96 = t144;
    *(uint8_t*)0x7fff001fee95 = t145;
    *(uint8_t*)0x7fff001fee94 = t146;
    *(uint8_t*)0x7fff001fee93 = t147;
    *(uint8_t*)0x7fff001fee92 = t148;
    *(uint8_t*)0x7fff001fee91 = t149;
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
    *(uint8_t*)0x7fff001feecf = t150;
    *(uint8_t*)0x7fff001feece = t151;
    *(uint8_t*)0x7fff001feecd = t152;
    *(uint8_t*)0x7fff001feecc = t153;
    *(uint8_t*)0x7fff001feecb = t154;
    *(uint8_t*)0x7fff001feeca = t155;
    *(uint8_t*)0x7fff001feec9 = t156;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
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
    *(uint8_t*)0x7fff001fef2f = t164;
    *(uint8_t*)0x7fff001fef2e = t165;
    *(uint8_t*)0x7fff001fef2d = t166;
    *(uint8_t*)0x7fff001fef2c = t167;
    *(uint8_t*)0x7fff001fef2b = t168;
    *(uint8_t*)0x7fff001fef2a = t169;
    *(uint8_t*)0x7fff001fef29 = t170;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t171;
    *(uint8_t*)0x7fff001fef3e = t172;
    *(uint8_t*)0x7fff001fef3d = t173;
    *(uint8_t*)0x7fff001fef3c = t174;
    *(uint8_t*)0x7fff001fef3b = t175;
    *(uint8_t*)0x7fff001fef3a = t176;
    *(uint8_t*)0x7fff001fef39 = t177;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t178;
    *(uint8_t*)0x7fff001fef46 = t179;
    *(uint8_t*)0x7fff001fef45 = t180;
    *(uint8_t*)0x7fff001fef44 = t181;
    *(uint8_t*)0x7fff001fef43 = t182;
    *(uint8_t*)0x7fff001fef42 = t183;
    *(uint8_t*)0x7fff001fef41 = t184;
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
    *(uint8_t*)0x7fff001fef67 = t185;
    *(uint8_t*)0x7fff001fef66 = t186;
    *(uint8_t*)0x7fff001fef65 = t187;
    *(uint8_t*)0x7fff001fef64 = t188;
    *(uint8_t*)0x7fff001fef63 = t189;
    *(uint8_t*)0x7fff001fef62 = t190;
    *(uint8_t*)0x7fff001fef61 = t191;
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
    *(uint8_t*)0x7fff001fef97 = t192;
    *(uint8_t*)0x7fff001fef96 = t193;
    *(uint8_t*)0x7fff001fef95 = t194;
    *(uint8_t*)0x7fff001fef94 = t195;
    *(uint8_t*)0x7fff001fef93 = t196;
    *(uint8_t*)0x7fff001fef92 = t197;
    *(uint8_t*)0x7fff001fef91 = t198;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t199;
    *(uint8_t*)0x7fff001fef9e = t200;
    *(uint8_t*)0x7fff001fef9d = t201;
    *(uint8_t*)0x7fff001fef9c = t202;
    *(uint8_t*)0x7fff001fef9b = t203;
    *(uint8_t*)0x7fff001fef9a = t204;
    *(uint8_t*)0x7fff001fef99 = t205;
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
    *(uint8_t*)0x7fff001fefb7 = t206;
    *(uint8_t*)0x7fff001fefb6 = t207;
    *(uint8_t*)0x7fff001fefb5 = t208;
    *(uint8_t*)0x7fff001fefb4 = t209;
    *(uint8_t*)0x7fff001fefb3 = t210;
    *(uint8_t*)0x7fff001fefb2 = t211;
    *(uint8_t*)0x7fff001fefb1 = t212;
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

    // 0x1404767aa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f7dbe4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f7dbf5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419bdedd: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419bdf01: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xf0;
    *(uint64_t*)0x7fff001feca0 = v2792;

    // 0x1419bdf11: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x1ca3000;

    // 0x1419bdf1f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x4c;
    *(uint8_t*)0x7fff001fed8e = 0x32;
    *(uint8_t*)0x7fff001fed8d = 0x8b;
    *(uint8_t*)0x7fff001fed8c = 0xc5;
    *(uint8_t*)0x7fff001fed8b = 0x59;
    *(uint8_t*)0x7fff001fed8a = 0xca;
    *(uint8_t*)0x7fff001fed89 = 0x30;
    *(uint64_t*)0x7fff001fed88 = v2803;

    // 0x1419bdf2c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2860;

    // 0x1419bdf32: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x65178ab;

    // 0x1419bdf37: cmp edi, 0x40
    *(bytes<0>*)<sym> = 0x1ca3000;

    // 0x1419bdf53: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2937;

    // 0x1419bdf59: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x65178ab;

    // 0x1419bdf8d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1b5c904842471a91;

    // 0x1419bdf90: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1419bdfa0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1b5c904842471a92;

    // 0x1419bdfa9: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3044;

    // 0x1419bdfc3: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3006;

    // 0x1419bdfdb: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3107;

    // 0x1419bdfeb: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd9209499a71e1d7e;

    // 0x1419bdfee: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0xa1;
    *(uint8_t*)0x7fff001fedf6 = 0x4;
    *(uint8_t*)0x7fff001fedf5 = 0x54;
    *(uint8_t*)0x7fff001fedf4 = 0x50;
    *(uint8_t*)0x7fff001fedf3 = 0x7b;
    *(uint8_t*)0x7fff001fedf2 = 0x20;
    *(uint8_t*)0x7fff001fedf1 = 0x52;
    *(uint64_t*)0x7fff001fedf0 = v2971;

    // 0x1419bdff8: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3152;

    // 0x1419be012: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3167;

    // 0x1419be043: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3233;

    // 0x1419be061: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3284;

    // 0x1419be082: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1419be0ba: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419be0f3: cmp qword ptr [rbp - 0x10], r8
    *(bytes<0>*)<sym> = v3233;

    // 0x1419be0fa: cmp rbx, r8
    *(bytes<0>*)<sym> = v3317;

    // 0x1419be11c: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x13b2bae;

    // 0x1419be148: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419be154: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419be15f: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x9fc07a2;

    // 0x1419be180: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xd1;
    *(uint8_t*)0x7fff001fecae = 0x3f;
    *(uint8_t*)0x7fff001fecad = 0x80;
    *(uint8_t*)0x7fff001fecac = 0xf4;
    *(uint8_t*)0x7fff001fecab = 0x41;
    *(uint8_t*)0x7fff001fecaa = 0x3b;
    *(uint8_t*)0x7fff001feca9 = 0x2b;
    *(uint64_t*)0x7fff001feca8 = v3778;

    // 0x1419be1b2: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3832;

    // 0x1419be1c4: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3853;

    // 0x1419be1d8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3873;

    // 0x1419be1ed: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t213;
    *(uint8_t*)0x7fff001fecb6 = t214;
    *(uint8_t*)0x7fff001fecb5 = t215;
    *(uint8_t*)0x7fff001fecb4 = t216;
    *(uint8_t*)0x7fff001fecb3 = t217;
    *(uint8_t*)0x7fff001fecb2 = t218;
    *(uint8_t*)0x7fff001fecb1 = t219;
    *(uint64_t*)0x7fff001fecb0 = v3896;

    // 0x1419be209: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x48;

    // 0x1419be22b: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419be250: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4015;

    // 0x1419be268: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4045;

    // 0x1419be278: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x50;

    // 0x1419be28d: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419be2a4: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4146;

    // 0x1419be2b2: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4174;

    // 0x1419be2be: cmp edi, 0x58
    *(bytes<0>*)<sym> = 0x1ca3000;

    // 0x1419be2d4: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x65178ab;

    // 0x1419be2ec: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x4c;
    *(uint8_t*)0x7fff001fecbe = 0x32;
    *(uint8_t*)0x7fff001fecbd = 0x8b;
    *(uint8_t*)0x7fff001fecbc = 0xc5;
    *(uint8_t*)0x7fff001fecbb = 0x59;
    *(uint8_t*)0x7fff001fecba = 0xca;
    *(uint8_t*)0x7fff001fecb9 = 0x30;
    *(uint64_t*)0x7fff001fecb8 = v4278;

    // 0x1419be2fd: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xb3;
    *(uint8_t*)0x7fff001fecc6 = 0xcd;
    *(uint8_t*)0x7fff001fecc5 = 0xf4;
    *(uint8_t*)0x7fff001fecc4 = 0x39;
    *(uint8_t*)0x7fff001fecc3 = 0xa6;
    *(uint8_t*)0x7fff001fecc2 = 0x55;
    *(uint8_t*)0x7fff001fecc1 = 0xbc;
    *(uint64_t*)0x7fff001fecc0 = v4306;

    // 0x1419be30a: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x60;

    // 0x1419be31f: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419be336: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x4c;
    *(uint8_t*)0x7fff001fecce = 0x32;
    *(uint8_t*)0x7fff001feccd = 0x8b;
    *(uint8_t*)0x7fff001feccc = 0xc5;
    *(uint8_t*)0x7fff001feccb = 0x59;
    *(uint8_t*)0x7fff001fecca = 0xca;
    *(uint8_t*)0x7fff001fecc9 = 0x30;
    *(uint64_t*)0x7fff001fecc8 = v4405;

    // 0x1419be347: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xb3;
    *(uint8_t*)0x7fff001fecd6 = 0xcd;
    *(uint8_t*)0x7fff001fecd5 = 0xf4;
    *(uint8_t*)0x7fff001fecd4 = 0x39;
    *(uint8_t*)0x7fff001fecd3 = 0xa6;
    *(uint8_t*)0x7fff001fecd2 = 0x55;
    *(uint8_t*)0x7fff001fecd1 = 0xbc;
    *(uint64_t*)0x7fff001fecd0 = v4433;

    // 0x1419be356: cmp edi, 0x68
    *(bytes<0>*)<sym> = 0x1ca3000;

    // 0x1419be36c: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x65178ab;

    // 0x1419be384: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x4c;
    *(uint8_t*)0x7fff001fecde = 0x32;
    *(uint8_t*)0x7fff001fecdd = 0x8b;
    *(uint8_t*)0x7fff001fecdc = 0xc5;
    *(uint8_t*)0x7fff001fecdb = 0x59;
    *(uint8_t*)0x7fff001fecda = 0xca;
    *(uint8_t*)0x7fff001fecd9 = 0x30;
    *(uint64_t*)0x7fff001fecd8 = v4537;

    // 0x1419be395: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xb3;
    *(uint8_t*)0x7fff001fece6 = 0xcd;
    *(uint8_t*)0x7fff001fece5 = 0xf4;
    *(uint8_t*)0x7fff001fece4 = 0x39;
    *(uint8_t*)0x7fff001fece3 = 0xa6;
    *(uint8_t*)0x7fff001fece2 = 0x55;
    *(uint8_t*)0x7fff001fece1 = 0xbc;
    *(uint64_t*)0x7fff001fece0 = v4565;

    // 0x1419be3a2: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x70;

    // 0x1419be3b7: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419be3ce: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x4c;
    *(uint8_t*)0x7fff001fecee = 0x32;
    *(uint8_t*)0x7fff001feced = 0x8b;
    *(uint8_t*)0x7fff001fecec = 0xc5;
    *(uint8_t*)0x7fff001feceb = 0x59;
    *(uint8_t*)0x7fff001fecea = 0xca;
    *(uint8_t*)0x7fff001fece9 = 0x30;
    *(uint64_t*)0x7fff001fece8 = v4664;

    // 0x1419be3df: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xb3;
    *(uint8_t*)0x7fff001fecf6 = 0xcd;
    *(uint8_t*)0x7fff001fecf5 = 0xf4;
    *(uint8_t*)0x7fff001fecf4 = 0x39;
    *(uint8_t*)0x7fff001fecf3 = 0xa6;
    *(uint8_t*)0x7fff001fecf2 = 0x55;
    *(uint8_t*)0x7fff001fecf1 = 0xbc;
    *(uint64_t*)0x7fff001fecf0 = v4692;

    // 0x1419be3ee: cmp edi, 0x78
    *(bytes<0>*)<sym> = 0x1ca3000;

    // 0x1419be404: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x65178ab;

    // 0x1419be41c: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x4c;
    *(uint8_t*)0x7fff001fecfe = 0x32;
    *(uint8_t*)0x7fff001fecfd = 0x8b;
    *(uint8_t*)0x7fff001fecfc = 0xc5;
    *(uint8_t*)0x7fff001fecfb = 0x59;
    *(uint8_t*)0x7fff001fecfa = 0xca;
    *(uint8_t*)0x7fff001fecf9 = 0x30;
    *(uint64_t*)0x7fff001fecf8 = v4796;

    // 0x1419be438: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xb3;
    *(uint8_t*)0x7fff001fed06 = 0xcd;
    *(uint8_t*)0x7fff001fed05 = 0xf4;
    *(uint8_t*)0x7fff001fed04 = 0x39;
    *(uint8_t*)0x7fff001fed03 = 0xa6;
    *(uint8_t*)0x7fff001fed02 = 0x55;
    *(uint8_t*)0x7fff001fed01 = 0xbc;
    *(uint64_t*)0x7fff001fed00 = v4835;

    // 0x1419be441: cmp edx, eax
    *(bytes<0>*)<sym> = 0x1ca3000;

    // 0x1419be45a: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x65178ab;

    // 0x1419be472: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t220;
    *(uint8_t*)0x7fff001fee1e = t221;
    *(uint8_t*)0x7fff001fee1d = t222;
    *(uint8_t*)0x7fff001fee1c = t223;
    *(uint8_t*)0x7fff001fee1b = t224;
    *(uint8_t*)0x7fff001fee1a = t225;
    *(uint8_t*)0x7fff001fee19 = t226;
    *(uint64_t*)0x7fff001fee18 = v4935;

    // 0x1419be4b6: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x4c;
    *(uint8_t*)0x7fff001fed0e = 0x32;
    *(uint8_t*)0x7fff001fed0d = 0x8b;
    *(uint8_t*)0x7fff001fed0c = 0xc5;
    *(uint8_t*)0x7fff001fed0b = 0x59;
    *(uint8_t*)0x7fff001fed0a = 0xca;
    *(uint8_t*)0x7fff001fed09 = 0x30;
    *(uint64_t*)0x7fff001fed08 = v5003;

    // 0x1419be53c: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t227;
    *(uint8_t*)0x7fff001fedde = t228;
    *(uint8_t*)0x7fff001feddd = t229;
    *(uint8_t*)0x7fff001feddc = t230;
    *(uint8_t*)0x7fff001feddb = t231;
    *(uint8_t*)0x7fff001fedda = t232;
    *(uint8_t*)0x7fff001fedd9 = t233;
    *(uint64_t*)0x7fff001fedd8 = v5038;

    // 0x1419be586: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xb3;
    *(uint8_t*)0x7fff001fed16 = 0xcd;
    *(uint8_t*)0x7fff001fed15 = 0xf4;
    *(uint8_t*)0x7fff001fed14 = 0x39;
    *(uint8_t*)0x7fff001fed13 = 0xa6;
    *(uint8_t*)0x7fff001fed12 = 0x55;
    *(uint8_t*)0x7fff001fed11 = 0xbc;
    *(uint64_t*)0x7fff001fed10 = v5257;

    // 0x1419be5cf: cmp r9, rax
    *(bytes<0>*)<sym> = t234;

    // 0x1419be5da: and eax, esi
    *(bytes<0>*)<sym> = t235;

    // 0x1419be69e: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5569;

    // 0x1419be6b5: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t236;
    *(uint8_t*)0x7fff001fedd6 = t237;
    *(uint8_t*)0x7fff001fedd5 = t238;
    *(uint8_t*)0x7fff001fedd4 = t239;
    *(uint8_t*)0x7fff001fedd3 = t240;
    *(uint8_t*)0x7fff001fedd2 = t241;
    *(uint8_t*)0x7fff001fedd1 = t242;
    *(uint64_t*)0x7fff001fedd0 = v5372;

    // 0x1419be6c7: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x72;
    *(uint8_t*)0x7fff001fed1e = 0xef;
    *(uint8_t*)0x7fff001fed1d = 0xfb;
    *(uint8_t*)0x7fff001fed1c = 0xe3;
    *(uint8_t*)0x7fff001fed1b = 0xda;
    *(uint8_t*)0x7fff001fed1a = 0xe7;
    *(uint8_t*)0x7fff001fed19 = 0xfd;
    *(uint64_t*)0x7fff001fed18 = v5622;

    // 0x1419be715: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xd5;
    *(uint8_t*)0x7fff001fedee = 0xe1;
    *(uint8_t*)0x7fff001feded = 0x2d;
    *(uint8_t*)0x7fff001fedec = 0x26;
    *(uint8_t*)0x7fff001fedeb = 0x67;
    *(uint8_t*)0x7fff001fedea = 0xa;
    *(uint8_t*)0x7fff001fede9 = 0x53;
    *(uint64_t*)0x7fff001fede8 = v5718;

    // 0x1419be74c: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5782;

    // 0x1419be836: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6064;

    // 0x1419be841: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6077;

    // 0x1419be88c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x86262730dcde1d5c;

    // 0x1419be8c3: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x22;
    *(uint8_t*)0x7fff001fedce = 0x6;
    *(uint8_t*)0x7fff001fedcd = 0x73;
    *(uint8_t*)0x7fff001fedcc = 0x94;
    *(uint8_t*)0x7fff001fedcb = 0x4c;
    *(uint8_t*)0x7fff001fedca = 0xe6;
    *(uint8_t*)0x7fff001fedc9 = 0xd6;
    *(uint64_t*)0x7fff001fedc8 = v6245;

    // 0x1419be8ed: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd37601980c041978;

    // 0x1419be92e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xbc;
    *(uint8_t*)0x7fff001fedfe = 0x94;
    *(uint8_t*)0x7fff001fedfd = 0x78;
    *(uint8_t*)0x7fff001fedfc = 0x84;
    *(uint8_t*)0x7fff001fedfb = 0x2;
    *(uint8_t*)0x7fff001fedfa = 0x78;
    *(uint8_t*)0x7fff001fedf9 = 0xa4;
    *(uint64_t*)0x7fff001fedf8 = v6370;

    // 0x1419be936: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v6383;

    // 0x1419be941: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t243;
    *(uint8_t*)0x7fff001fed5e = t244;
    *(uint8_t*)0x7fff001fed5d = t245;
    *(uint8_t*)0x7fff001fed5c = t246;
    *(uint8_t*)0x7fff001fed5b = t247;
    *(uint8_t*)0x7fff001fed5a = t248;
    *(uint8_t*)0x7fff001fed59 = t249;
    *(uint64_t*)0x7fff001fed58 = v6396;

    // 0x1419be94f: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t250;
    *(uint8_t*)0x7fff001fed56 = t251;
    *(uint8_t*)0x7fff001fed55 = t252;
    *(uint8_t*)0x7fff001fed54 = t253;
    *(uint8_t*)0x7fff001fed53 = t254;
    *(uint8_t*)0x7fff001fed52 = t255;
    *(uint8_t*)0x7fff001fed51 = t256;
    *(uint64_t*)0x7fff001fed50 = v6409;

    // 0x1419be95d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v6422;

    // 0x1419be968: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t257;
    *(uint8_t*)0x7fff001fed46 = t258;
    *(uint8_t*)0x7fff001fed45 = t259;
    *(uint8_t*)0x7fff001fed44 = t260;
    *(uint8_t*)0x7fff001fed43 = t261;
    *(uint8_t*)0x7fff001fed42 = t262;
    *(uint8_t*)0x7fff001fed41 = t263;
    *(uint64_t*)0x7fff001fed40 = v6435;

    // 0x1419be976: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t264;
    *(uint8_t*)0x7fff001fed4e = t265;
    *(uint8_t*)0x7fff001fed4d = t266;
    *(uint8_t*)0x7fff001fed4c = t267;
    *(uint8_t*)0x7fff001fed4b = t268;
    *(uint8_t*)0x7fff001fed4a = t269;
    *(uint8_t*)0x7fff001fed49 = t270;
    *(uint64_t*)0x7fff001fed48 = v6448;

    // 0x1419be984: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t271;
    *(uint8_t*)0x7fff001fed3e = t272;
    *(uint8_t*)0x7fff001fed3d = t273;
    *(uint8_t*)0x7fff001fed3c = t274;
    *(uint8_t*)0x7fff001fed3b = t275;
    *(uint8_t*)0x7fff001fed3a = t276;
    *(uint8_t*)0x7fff001fed39 = t277;
    *(uint64_t*)0x7fff001fed38 = v6461;

    // 0x1419be992: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t278;
    *(uint8_t*)0x7fff001fed36 = t279;
    *(uint8_t*)0x7fff001fed35 = t280;
    *(uint8_t*)0x7fff001fed34 = t281;
    *(uint8_t*)0x7fff001fed33 = t282;
    *(uint8_t*)0x7fff001fed32 = t283;
    *(uint8_t*)0x7fff001fed31 = t284;
    *(uint64_t*)0x7fff001fed30 = v6474;

    // 0x1419be9a0: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t285;
    *(uint8_t*)0x7fff001fed2e = t286;
    *(uint8_t*)0x7fff001fed2d = t287;
    *(uint8_t*)0x7fff001fed2c = t288;
    *(uint8_t*)0x7fff001fed2b = t289;
    *(uint8_t*)0x7fff001fed2a = t290;
    *(uint8_t*)0x7fff001fed29 = t291;
    *(uint64_t*)0x7fff001fed28 = v6487;

    // 0x1419be9b2: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0xd1;
    *(uint8_t*)0x7fff001ff00e = 0x3f;
    *(uint8_t*)0x7fff001ff00d = 0x80;
    *(uint8_t*)0x7fff001ff00c = 0xf4;
    *(uint8_t*)0x7fff001ff00b = 0x41;
    *(uint8_t*)0x7fff001ff00a = 0x3b;
    *(uint8_t*)0x7fff001ff009 = 0x2b;
    *(uint64_t*)0x7fff001ff008 = v6504;

    // 0x1419bea7d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6745;

    // 0x1419beae3: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t292;
    *(uint8_t*)0x7fff001fed7e = t293;
    *(uint8_t*)0x7fff001fed7d = t294;
    *(uint8_t*)0x7fff001fed7c = t295;
    *(uint8_t*)0x7fff001fed7b = t296;
    *(uint8_t*)0x7fff001fed7a = t297;
    *(uint8_t*)0x7fff001fed79 = t298;
    *(uint64_t*)0x7fff001fed78 = v6863;

    // 0x1419beb10: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6802;

    // 0x1419beb28: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t299;
    *(uint8_t*)0x7fff001fee26 = t300;
    *(uint8_t*)0x7fff001fee25 = t301;
    *(uint8_t*)0x7fff001fee24 = t302;
    *(uint8_t*)0x7fff001fee23 = t303;
    *(uint8_t*)0x7fff001fee22 = t304;
    *(uint8_t*)0x7fff001fee21 = t305;
    *(uint64_t*)0x7fff001fee20 = v6968;

    // 0x1419beb48: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6999;

    // 0x1419beb94: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7086;

    // 0x1419beba9: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7126;

    // 0x1419bebca: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6227;

    // 0x1419bebf4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7213;

    // 0x1419bec07: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7230;

    // 0x1419bec1d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7247;

    // 0x1419bec5a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7276;

    // 0x1419bec82: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7299;

    // 0x1419bec8d: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t306;
    *(uint8_t*)0x7fff001fee46 = t307;
    *(uint8_t*)0x7fff001fee45 = t308;
    *(uint8_t*)0x7fff001fee44 = t309;
    *(uint8_t*)0x7fff001fee43 = t310;
    *(uint8_t*)0x7fff001fee42 = t311;
    *(uint8_t*)0x7fff001fee41 = t312;
    *(uint64_t*)0x7fff001fee40 = v7312;

    // 0x1419bec91: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t313;
    *(uint8_t*)0x7fff001fee4e = t314;
    *(uint8_t*)0x7fff001fee4d = t315;
    *(uint8_t*)0x7fff001fee4c = t316;
    *(uint8_t*)0x7fff001fee4b = t317;
    *(uint8_t*)0x7fff001fee4a = t318;
    *(uint8_t*)0x7fff001fee49 = t319;
    *(uint64_t*)0x7fff001fee48 = v7148;

    // 0x1419becb1: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7367;

    // 0x1419becd1: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7416;

    // 0x1419bece7: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t320;
    *(uint8_t*)0x7fff001fee96 = t321;
    *(uint8_t*)0x7fff001fee95 = t322;
    *(uint8_t*)0x7fff001fee94 = t323;
    *(uint8_t*)0x7fff001fee93 = t324;
    *(uint8_t*)0x7fff001fee92 = t325;
    *(uint8_t*)0x7fff001fee91 = t326;
    *(uint64_t*)0x7fff001fee90 = v7449;

    // 0x1419becfd: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t327;
    *(uint8_t*)0x7fff001feece = t328;
    *(uint8_t*)0x7fff001feecd = t329;
    *(uint8_t*)0x7fff001feecc = t330;
    *(uint8_t*)0x7fff001feecb = t331;
    *(uint8_t*)0x7fff001feeca = t332;
    *(uint8_t*)0x7fff001feec9 = t333;
    *(uint64_t*)0x7fff001feec8 = v7482;

    // 0x1419bed6d: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7587;

    // 0x1419bed83: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7612;

    // 0x1419bed92: imul eax, edi, 0x8f125b3f
    *(bytes<0>*)<sym> = t334;

    // 0x1419bedbd: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t335;
    *(uint8_t*)0x7fff001fef36 = t336;
    *(uint8_t*)0x7fff001fef35 = t337;
    *(uint8_t*)0x7fff001fef34 = t338;
    *(uint8_t*)0x7fff001fef33 = t339;
    *(uint8_t*)0x7fff001fef32 = t340;
    *(uint8_t*)0x7fff001fef31 = t341;
    *(uint64_t*)0x7fff001fef30 = v7682;

    // 0x1419bedda: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t342;
    *(uint8_t*)0x7fff001fef3e = t343;
    *(uint8_t*)0x7fff001fef3d = t344;
    *(uint8_t*)0x7fff001fef3c = t345;
    *(uint8_t*)0x7fff001fef3b = t346;
    *(uint8_t*)0x7fff001fef3a = t347;
    *(uint8_t*)0x7fff001fef39 = t348;
    *(uint64_t*)0x7fff001fef38 = v7717;

    // 0x1419bee1f: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t349;
    *(uint8_t*)0x7fff001fef66 = t350;
    *(uint8_t*)0x7fff001fef65 = t351;
    *(uint8_t*)0x7fff001fef64 = t352;
    *(uint8_t*)0x7fff001fef63 = t353;
    *(uint8_t*)0x7fff001fef62 = t354;
    *(uint8_t*)0x7fff001fef61 = t355;
    *(uint64_t*)0x7fff001fef60 = v7810;

    // 0x1419bee3f: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t356;
    *(uint8_t*)0x7fff001fef96 = t357;
    *(uint8_t*)0x7fff001fef95 = t358;
    *(uint8_t*)0x7fff001fef94 = t359;
    *(uint8_t*)0x7fff001fef93 = t360;
    *(uint8_t*)0x7fff001fef92 = t361;
    *(uint8_t*)0x7fff001fef91 = t362;
    *(uint64_t*)0x7fff001fef90 = v7845;

    // 0x1419bee5f: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t363;
    *(uint8_t*)0x7fff001fef9e = t364;
    *(uint8_t*)0x7fff001fef9d = t365;
    *(uint8_t*)0x7fff001fef9c = t366;
    *(uint8_t*)0x7fff001fef9b = t367;
    *(uint8_t*)0x7fff001fef9a = t368;
    *(uint8_t*)0x7fff001fef99 = t369;
    *(uint64_t*)0x7fff001fef98 = v7880;

    // 0x1419beea3: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x52;
    *(uint8_t*)0x7fff001fefb2 = 0x41;
    *(uint8_t*)0x7fff001fefb1 = 0x4d;
    *(uint64_t*)0x7fff001fefb0 = v7944;

    // 0x1419bef1a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8084;

    // 0x1419bef8a: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x90;
    *(uint8_t*)0x7fff001fefe6 = 0x86;
    *(uint8_t*)0x7fff001fefe5 = 0x1d;
    *(uint8_t*)0x7fff001fefe4 = 0x81;
    *(uint8_t*)0x7fff001fefe3 = 0x9f;
    *(uint8_t*)0x7fff001fefe2 = 0xef;
    *(uint8_t*)0x7fff001fefe1 = 0x41;
    *(uint64_t*)0x7fff001fefe0 = v8204;

    // 0x1419bef96: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t370;
    *(uint8_t*)0x7fff001fefee = t371;
    *(uint8_t*)0x7fff001fefed = t372;
    *(uint8_t*)0x7fff001fefec = t373;
    *(uint8_t*)0x7fff001fefeb = t374;
    *(uint8_t*)0x7fff001fefea = t375;
    *(uint8_t*)0x7fff001fefe9 = t376;
    *(uint64_t*)0x7fff001fefe8 = v8223;

    // 0x1404454cc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x54;
    *(uint64_t*)0x7fff001fee38 = 0x1404454d1;

    // 0x1404454d9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x54;
    *(uint64_t*)0x7fff001feff8 = 0x1404454dd;

    // 0xd13f80f4413b2bae: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t377;
    *(uint8_t*)0xd13f80f4413b2bae = t377;

    // 0xd13f80f4413b2bb0: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t378;
    *(uint8_t*)0xd13f80f4413b2bae = t378;

    // 0xd13f80f4413b2bb2: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t379;
    *(uint8_t*)0xd13f80f4413b2bae = t379;

    // 0xd13f80f4413b2bb4: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t380;
    *(uint8_t*)0xd13f80f4413b2bae = t380;

    // 0xd13f80f4413b2bb6: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t381;
    *(uint8_t*)0xd13f80f4413b2bae = t381;

    // 0xd13f80f4413b2bb8: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t382;
    *(uint8_t*)0xd13f80f4413b2bae = t382;

    // 0xd13f80f4413b2bba: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t383;
    *(uint8_t*)0xd13f80f4413b2bae = t383;

    // 0xd13f80f4413b2bbc: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t384;
    *(uint8_t*)0xd13f80f4413b2bae = t384;

    // 0xd13f80f4413b2bbe: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t385;
    *(uint8_t*)0xd13f80f4413b2bae = t385;

    // 0xd13f80f4413b2bc0: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t386;
    *(uint8_t*)0xd13f80f4413b2bae = t386;

    // 0xd13f80f4413b2bc2: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t387;
    *(uint8_t*)0xd13f80f4413b2bae = t387;

    // 0xd13f80f4413b2bc4: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t388;
    *(uint8_t*)0xd13f80f4413b2bae = t388;

    // 0xd13f80f4413b2bc6: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t389;
    *(uint8_t*)0xd13f80f4413b2bae = t389;

    // 0xd13f80f4413b2bc8: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t390;
    *(uint8_t*)0xd13f80f4413b2bae = t390;

    // 0xd13f80f4413b2bca: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t391;
    *(uint8_t*)0xd13f80f4413b2bae = t391;

    // 0xd13f80f4413b2bcc: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t392;
    *(uint8_t*)0xd13f80f4413b2bae = t392;

    // 0xd13f80f4413b2bce: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t393;
    *(uint8_t*)0xd13f80f4413b2bae = t393;

    // 0xd13f80f4413b2bd0: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t394;
    *(uint8_t*)0xd13f80f4413b2bae = t394;

    // 0xd13f80f4413b2bd2: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t395;
    *(uint8_t*)0xd13f80f4413b2bae = t395;

    // 0xd13f80f4413b2bd4: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t396;
    *(uint8_t*)0xd13f80f4413b2bae = t396;

    // 0xd13f80f4413b2bd6: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t397;
    *(uint8_t*)0xd13f80f4413b2bae = t397;

    // 0xd13f80f4413b2bd8: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t398;
    *(uint8_t*)0xd13f80f4413b2bae = t398;

    // 0xd13f80f4413b2bda: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t399;
    *(uint8_t*)0xd13f80f4413b2bae = t399;

    // 0xd13f80f4413b2bdc: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t400;
    *(uint8_t*)0xd13f80f4413b2bae = t400;

    // 0xd13f80f4413b2bde: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t401;
    *(uint8_t*)0xd13f80f4413b2bae = t401;

    // 0xd13f80f4413b2be0: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t402;
    *(uint8_t*)0xd13f80f4413b2bae = t402;

    // 0xd13f80f4413b2be2: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t403;
    *(uint8_t*)0xd13f80f4413b2bae = t403;

    // 0xd13f80f4413b2be4: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t404;
    *(uint8_t*)0xd13f80f4413b2bae = t404;

    // 0xd13f80f4413b2be6: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t405;
    *(uint8_t*)0xd13f80f4413b2bae = t405;

    // 0xd13f80f4413b2be8: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t406;
    *(uint8_t*)0xd13f80f4413b2bae = t406;

    // 0xd13f80f4413b2bea: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t407;
    *(uint8_t*)0xd13f80f4413b2bae = t407;

    // 0xd13f80f4413b2bec: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t408;
    *(uint8_t*)0xd13f80f4413b2bae = t408;

    // 0xd13f80f4413b2bee: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t409;
    *(uint8_t*)0xd13f80f4413b2bae = t409;

    // 0xd13f80f4413b2bf0: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t410;
    *(uint8_t*)0xd13f80f4413b2bae = t410;

    // 0xd13f80f4413b2bf2: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t411;
    *(uint8_t*)0xd13f80f4413b2bae = t411;

    // 0xd13f80f4413b2bf4: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t412;
    *(uint8_t*)0xd13f80f4413b2bae = t412;

    // 0xd13f80f4413b2bf6: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t413;
    *(uint8_t*)0xd13f80f4413b2bae = t413;

    // 0xd13f80f4413b2bf8: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t414;
    *(uint8_t*)0xd13f80f4413b2bae = t414;

    // 0xd13f80f4413b2bfa: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t415;
    *(uint8_t*)0xd13f80f4413b2bae = t415;

    // 0xd13f80f4413b2bfc: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t416;
    *(uint8_t*)0xd13f80f4413b2bae = t416;

    // 0xd13f80f4413b2bfe: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t417;
    *(uint8_t*)0xd13f80f4413b2bae = t417;

    // 0xd13f80f4413b2c00: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t418;
    *(uint8_t*)0xd13f80f4413b2bae = t418;

    // 0xd13f80f4413b2c02: add byte ptr [rax], al
    *(uint8_t*)0xd13f80f4413b2bae = t419;
    *(uint8_t*)0xd13f80f4413b2bae = t419;
```

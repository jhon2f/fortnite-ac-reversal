# Devirtualized pseudocode — chain driver_14039ec15

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039ec15` |
| seed | `0xc60435a71d2d0d4c` |
| insns_emulated | `1553` |
| expected_insns | `1142` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1425 |
| raw mem_writes | 1666 |
| stmts after lifting | 3091 |
| constant-only writes before fold | 2006 |
| constant-only writes after fold  | 2006 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 1252 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef30
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2975 + v2956)
    t2 = zext<?>(v3286)
    t3 = (v3252 * v3287)
    t4 = (v3278 + v3305)
    t5 = concat(0x0, v3302)
    t6 = zext<?>(v3871)
    t7 = (v3346 * v3872)
    t8 = (v3808 + v3874)
    t9 = (v3932 * v3872)
   t10 = (v3989 + v3997)
   t11 = (v4462 * v3872)
   t12 = (v4474 + v4470)
   t13 = (v4476 + v4498)
   t14 = (v5256 ^ v5252)
   t15 = (v5258 * v5252)
   t16 = (v5269 >> 0x3c)
   t17 = (v5278 >> 0x20)
   t18 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t19 = (v5287 ^ v5265)
   t20 = (v5303 ^ v5301)
   t21 = (v5305 * v5301)
   t22 = (v5316 >> 0x3c)
   t23 = (v5325 >> 0x20)
   t24 = (v5327 >> (zext<64>(extract<7:0>(v5318)) & 0x3f))
   t25 = (v5294 * v5252)
   t26 = (v5334 ^ v5312)
   t27 = (v5345 * v5301)
   t28 = (v5341 ^ v5352)
   t29 = (v5365 ^ v5363)
   t30 = (v5367 * v5363)
   t31 = (v5378 >> 0x3c)
   t32 = (v5387 >> 0x20)
   t33 = (v5389 >> (zext<64>(extract<7:0>(v5380)) & 0x3f))
   t34 = (v5403 ^ v5356)
   t35 = (v5396 ^ v5374)
   t36 = (v5412 * v5363)
   t37 = (v5419 ^ v5352)
   t38 = (v5430 ^ v5423)
   t39 = (v5432 | v5405)
   t40 = (v5448 ^ v5446)
   t41 = (v5450 * v5446)
   t42 = (v5461 >> 0x3c)
   t43 = (v5470 >> 0x20)
   t44 = (v5472 >> (zext<64>(extract<7:0>(v5463)) & 0x3f))
   t45 = (v5479 ^ v5457)
   t46 = (v5486 * v5446)
   t47 = (v5493 ^ v5352)
   t48 = (v5504 ^ v5497)
   t49 = (v5506 | v5439)
   t50 = concat(0x0, ((v5542 == 1) ? 0x1 : 0x0))
   t51 = (v5570 ^ v5568)
   t52 = (v5572 * v5568)
   t53 = (v5583 >> 0x3c)
   t54 = (v5592 >> 0x20)
   t55 = (v5594 >> (zext<64>(extract<7:0>(v5585)) & 0x3f))
   t56 = (v5601 ^ v5579)
   t57 = (v5608 * v5568)
   t58 = (v5615 ^ v5352)
   t59 = (v5655 + v5647)
   t60 = (v6132 * v6134)
   t61 = (v6134 - v6140)
   t62 = (v6142 + v6150)
   t63 = (v6136 + v6174)
   t64 = (v6218 + v6150)
   t65 = (v6433 * v6435)
   t66 = (v6447 * v6445)
   t67 = (v6449 + v6437)
   t68 = (v6441 * v6431)
   t69 = (v6465 * v6435)
   t70 = (v6471 * v6445)
   t71 = (v6477 * v6435)
   t72 = (v6484 + v3158)
   t73 = (v6467 + v6461)
   t74 = (v6473 + v6508)
   t75 = (v6488 + v6508)
   t76 = (v6636 * v6643)
   t77 = (v6666 * v6664)
   t78 = (v6668 + v6645)
   t79 = zext<?>(v6695)
   t80 = zext<?>(v6703)
   t81 = (v6718 * v6643)
   t82 = zext<?>(v6724)
   t83 = zext<?>(v6729)
   t84 = zext<?>(v6737)
   t85 = (v6761 >> 0x19)
   t86 = zext<?>(v6772)
   t87 = zext<?>(v6775)
   t88 = zext<?>(v6783)
   t89 = zext<?>(v6786)
   t90 = concat(0x0, (((~(v6820) & ~(v6824)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v6838)
   t92 = zext<?>(v6854)
   t93 = zext<?>(v6863)
   t94 = (v6855 << 0x19)
   t95 = (v6905 >> 0x32)
   t96 = zext<?>(v6914)
   t97 = concat(0x0, (((~(v7010) & ~(v7014)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v7059)
   t99 = zext<?>(v7068)
  t100 = concat(0x0, ((v7089 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7093)
  t102 = zext<?>(v7101)
  t103 = zext<?>(v7109)
  t104 = zext<?>(v7120)
  t105 = zext<?>(v7137)
  t106 = (v7146 & v6878)
  t107 = (v7138 << 0x32)
  t108 = (v7148 | v7155)
  t109 = (v7169 * v7171)
  t110 = (v7177 * v7179)
  t111 = (v6720 + v7162)
  t112 = (v7185 + v7173)
  t113 = (v7181 + v7173)
  t114 = (v7262 * v7264)
  t115 = (v7294 * v7292)
  t116 = (v7296 + v7266)
  t117 = (v7288 * v7260)
  t118 = (v7312 * v7264)
  t119 = (v7314 + v7162)
  t120 = (v7264 * v7292)
  t121 = (v7318 + v7308)
  t122 = (v7326 + v7308)
  t123 = (v7564 - v7539)
  t124 = (v7704 * v7706)
  t125 = (v7696 + v7706)
  t126 = (v7708 + v7696)
  t127 = (v7936 - v7934)
  t128 = (v7946 + v7938)
  t129 = (v8276 - v8274)
  t130 = (v8286 + v8278)
  t131 = (v8437 & 0xffffffffffffff00)
  t132 = (v8446 | v8439)
  t133 = (v8455 * v8448)
  t134 = (v8457 - v8274)
  t135 = extract<63:56>(v2048)
  t136 = extract<55:48>(v2048)
  t137 = extract<47:40>(v2048)
  t138 = extract<39:32>(v2048)
  t139 = extract<31:24>(v2048)
  t140 = extract<23:16>(v2048)
  t141 = extract<15:8>(v2048)
  t142 = extract<63:56>(v2050)
  t143 = extract<55:48>(v2050)
  t144 = extract<47:40>(v2050)
  t145 = extract<39:32>(v2050)
  t146 = extract<31:24>(v2050)
  t147 = extract<23:16>(v2050)
  t148 = extract<15:8>(v2050)
  t149 = extract<63:56>(v2054)
  t150 = extract<55:48>(v2054)
  t151 = extract<47:40>(v2054)
  t152 = extract<39:32>(v2054)
  t153 = extract<31:24>(v2054)
  t154 = extract<23:16>(v2054)
  t155 = extract<15:8>(v2054)
  t156 = extract<63:56>(v2058)
  t157 = extract<55:48>(v2058)
  t158 = extract<47:40>(v2058)
  t159 = extract<39:32>(v2058)
  t160 = extract<31:24>(v2058)
  t161 = extract<23:16>(v2058)
  t162 = extract<15:8>(v2058)
  t163 = extract<63:56>(v2056)
  t164 = extract<55:48>(v2056)
  t165 = extract<47:40>(v2056)
  t166 = extract<39:32>(v2056)
  t167 = extract<31:24>(v2056)
  t168 = extract<23:16>(v2056)
  t169 = extract<15:8>(v2056)
  t170 = extract<63:56>(v2051)
  t171 = extract<55:48>(v2051)
  t172 = extract<47:40>(v2051)
  t173 = extract<39:32>(v2051)
  t174 = extract<31:24>(v2051)
  t175 = extract<23:16>(v2051)
  t176 = extract<15:8>(v2051)
  t177 = extract<63:56>(v2053)
  t178 = extract<55:48>(v2053)
  t179 = extract<47:40>(v2053)
  t180 = extract<39:32>(v2053)
  t181 = extract<31:24>(v2053)
  t182 = extract<23:16>(v2053)
  t183 = extract<15:8>(v2053)
  t184 = extract<63:56>(v2055)
  t185 = extract<55:48>(v2055)
  t186 = extract<47:40>(v2055)
  t187 = extract<39:32>(v2055)
  t188 = extract<31:24>(v2055)
  t189 = extract<23:16>(v2055)
  t190 = extract<15:8>(v2055)
  t191 = extract<63:56>(v2057)
  t192 = extract<55:48>(v2057)
  t193 = extract<47:40>(v2057)
  t194 = extract<39:32>(v2057)
  t195 = extract<31:24>(v2057)
  t196 = extract<23:16>(v2057)
  t197 = extract<15:8>(v2057)
  t198 = extract<63:56>(v2403)
  t199 = extract<55:48>(v2403)
  t200 = extract<47:40>(v2403)
  t201 = extract<39:32>(v2403)
  t202 = extract<31:24>(v2403)
  t203 = extract<23:16>(v2403)
  t204 = extract<15:8>(v2403)
  t205 = extract<63:56>(v2059)
  t206 = extract<55:48>(v2059)
  t207 = extract<47:40>(v2059)
  t208 = extract<39:32>(v2059)
  t209 = extract<31:24>(v2059)
  t210 = extract<23:16>(v2059)
  t211 = extract<15:8>(v2059)
  t212 = extract<63:56>(v2049)
  t213 = extract<55:48>(v2049)
  t214 = extract<47:40>(v2049)
  t215 = extract<39:32>(v2049)
  t216 = extract<31:24>(v2049)
  t217 = extract<23:16>(v2049)
  t218 = extract<15:8>(v2049)
  t219 = extract<63:56>(v2977)
  t220 = extract<55:48>(v2977)
  t221 = extract<47:40>(v2977)
  t222 = extract<39:32>(v2977)
  t223 = extract<31:24>(v2977)
  t224 = extract<23:16>(v2977)
  t225 = extract<15:8>(v2977)
  t226 = extract<63:56>(v3041)
  t227 = extract<55:48>(v3041)
  t228 = extract<47:40>(v3041)
  t229 = extract<39:32>(v3041)
  t230 = extract<31:24>(v3041)
  t231 = extract<23:16>(v3041)
  t232 = extract<15:8>(v3041)
  t233 = extract<63:56>(v3054)
  t234 = extract<55:48>(v3054)
  t235 = extract<47:40>(v3054)
  t236 = extract<39:32>(v3054)
  t237 = extract<31:24>(v3054)
  t238 = extract<23:16>(v3054)
  t239 = extract<15:8>(v3054)
  t240 = extract<63:56>(v3067)
  t241 = extract<55:48>(v3067)
  t242 = extract<47:40>(v3067)
  t243 = extract<39:32>(v3067)
  t244 = extract<31:24>(v3067)
  t245 = extract<23:16>(v3067)
  t246 = extract<15:8>(v3067)
  t247 = extract<63:56>(v3093)
  t248 = extract<55:48>(v3093)
  t249 = extract<47:40>(v3093)
  t250 = extract<39:32>(v3093)
  t251 = extract<31:24>(v3093)
  t252 = extract<23:16>(v3093)
  t253 = extract<15:8>(v3093)
  t254 = extract<63:56>(v3119)
  t255 = extract<55:48>(v3119)
  t256 = extract<47:40>(v3119)
  t257 = extract<39:32>(v3119)
  t258 = extract<31:24>(v3119)
  t259 = extract<23:16>(v3119)
  t260 = extract<15:8>(v3119)
  t261 = extract<63:56>(v3132)
  t262 = extract<55:48>(v3132)
  t263 = extract<47:40>(v3132)
  t264 = extract<39:32>(v3132)
  t265 = extract<31:24>(v3132)
  t266 = extract<23:16>(v3132)
  t267 = extract<15:8>(v3132)
  t268 = extract<63:56>(v3158)
  t269 = extract<55:48>(v3158)
  t270 = extract<47:40>(v3158)
  t271 = extract<39:32>(v3158)
  t272 = extract<31:24>(v3158)
  t273 = extract<23:16>(v3158)
  t274 = extract<15:8>(v3158)
  t275 = extract<63:56>(v3171)
  t276 = extract<55:48>(v3171)
  t277 = extract<47:40>(v3171)
  t278 = extract<39:32>(v3171)
  t279 = extract<31:24>(v3171)
  t280 = extract<23:16>(v3171)
  t281 = extract<15:8>(v3171)
  t282 = (extract<31:0>(v3132) >> 0x1f)
  t283 = extract<63:56>(v3287)
  t284 = extract<55:48>(v3287)
  t285 = extract<47:40>(v3287)
  t286 = extract<39:32>(v3287)
  t287 = extract<31:24>(v3286)
  t288 = extract<23:16>(v3286)
  t289 = extract<15:8>(v3286)
  t290 = zext<?>(v3302)
  t291 = extract<63:56>(v5619)
  t292 = extract<55:48>(v5619)
  t293 = extract<47:40>(v5619)
  t294 = extract<39:32>(v5619)
  t295 = extract<31:24>(v5619)
  t296 = extract<23:16>(v5619)
  t297 = extract<15:8>(v5619)
  t298 = extract<63:56>(v6649)
  t299 = extract<55:48>(v6649)
  t300 = extract<47:40>(v6649)
  t301 = extract<39:32>(v6649)
  t302 = extract<31:24>(v6649)
  t303 = extract<23:16>(v6649)
  t304 = extract<15:8>(v6649)
  t305 = extract<63:56>(v6672)
  t306 = extract<55:48>(v6672)
  t307 = extract<47:40>(v6672)
  t308 = extract<39:32>(v6672)
  t309 = extract<31:24>(v6672)
  t310 = extract<23:16>(v6672)
  t311 = extract<15:8>(v6672)
  t312 = extract<31:0>(v6643)
  t313 = (v6724 & 0x1ffffff)
  t314 = (v6703 & 0x1ffffff)
  t315 = extract<31:0>(v6765)
  t316 = (v6772 & 0x1ffffff)
  t317 = -(v6737)
  t318 = (v6783 & 0x1ffffff)
  t319 = -(extract<31:0>(v6826))
  t320 = (0x1ffffff & v6854)
  t321 = extract<31:0>(v6907)
  t322 = extract<31:24>(v6907)
  t323 = extract<23:16>(v6907)
  t324 = extract<15:8>(v6907)
  t325 = (v6863 - v6838)
  t326 = extract<63:56>(v6594)
  t327 = extract<55:48>(v6594)
  t328 = extract<47:40>(v6594)
  t329 = extract<39:32>(v6594)
  t330 = extract<31:24>(v6594)
  t331 = extract<23:16>(v6594)
  t332 = extract<15:8>(v6594)
  t333 = (v6786 + extract<31:0>(v6826))
  t334 = -(v7059)
  t335 = (v7068 & 0x1ffffff)
  t336 = (extract<31:0>(v7091) & extract<31:0>(v6826))
  t337 = (v7093 | extract<31:0>(v7057))
  t338 = (v7101 + v6914)
  t339 = (v7120 - v7109)
  t340 = extract<63:56>(v7239)
  t341 = extract<55:48>(v7239)
  t342 = extract<47:40>(v7239)
  t343 = extract<39:32>(v7239)
  t344 = extract<31:24>(v7239)
  t345 = extract<23:16>(v7239)
  t346 = extract<15:8>(v7239)
  t347 = extract<63:56>(v7370)
  t348 = extract<55:48>(v7370)
  t349 = extract<47:40>(v7370)
  t350 = extract<39:32>(v7370)
  t351 = extract<31:24>(v7370)
  t352 = extract<23:16>(v7370)
  t353 = extract<15:8>(v7370)
  t354 = extract<63:56>(v7566)
  t355 = extract<55:48>(v7566)
  t356 = extract<47:40>(v7566)
  t357 = extract<39:32>(v7566)
  t358 = extract<31:24>(v7566)
  t359 = extract<23:16>(v7566)
  t360 = extract<15:8>(v7566)
  t361 = extract<63:56>(v7878)
  t362 = extract<55:48>(v7878)
  t363 = extract<47:40>(v7878)
  t364 = extract<39:32>(v7878)
  t365 = extract<31:24>(v7878)
  t366 = extract<23:16>(v7878)
  t367 = extract<15:8>(v7878)
  t368 = extract<63:56>(v8489)
  t369 = extract<55:48>(v8489)
  t370 = extract<47:40>(v8489)
  t371 = extract<39:32>(v8489)
  t372 = extract<31:24>(v8489)
  t373 = extract<23:16>(v8489)
  t374 = extract<15:8>(v8489)
  t375 = extract<63:56>(v8749)
  t376 = extract<55:48>(v8749)
  t377 = extract<47:40>(v8749)
  t378 = extract<39:32>(v8749)
  t379 = extract<31:24>(v8749)
  t380 = extract<23:16>(v8749)
  t381 = extract<15:8>(v8749)
  t382 = extract<63:56>(v8781)
  t383 = extract<55:48>(v8781)
  t384 = extract<47:40>(v8781)
  t385 = extract<39:32>(v8781)
  t386 = extract<31:24>(v8781)
  t387 = extract<23:16>(v8781)
  t388 = extract<15:8>(v8781)
  t389 = extract<63:56>(v8779)
  t390 = extract<55:48>(v8779)
  t391 = extract<47:40>(v8779)
  t392 = extract<39:32>(v8779)
  t393 = extract<31:24>(v8779)
  t394 = extract<23:16>(v8779)
  t395 = extract<15:8>(v8779)
  t396 = extract<63:56>(v8741)
  t397 = extract<55:48>(v8741)
  t398 = extract<47:40>(v8741)
  t399 = extract<39:32>(v8741)
  t400 = extract<31:24>(v8741)
  t401 = extract<23:16>(v8741)
  t402 = extract<15:8>(v8741)
  t403 = extract<63:56>(v9788)
  t404 = extract<55:48>(v9788)
  t405 = extract<47:40>(v9788)
  t406 = extract<39:32>(v9788)
  t407 = extract<31:24>(v9788)
  t408 = extract<23:16>(v9788)
  t409 = extract<15:8>(v9788)
  t410 = extract<63:56>(v9881)
  t411 = extract<55:48>(v9881)
  t412 = extract<47:40>(v9881)
  t413 = extract<39:32>(v9881)
  t414 = extract<31:24>(v9881)
  t415 = extract<23:16>(v9881)
  t416 = extract<15:8>(v9881)
  t417 = extract<63:56>(v9878)
  t418 = extract<55:48>(v9878)
  t419 = extract<47:40>(v9878)
  t420 = extract<39:32>(v9878)
  t421 = extract<31:24>(v9878)
  t422 = extract<23:16>(v9878)
  t423 = extract<15:8>(v9878)
  t424 = extract<63:56>(v8771)
  t425 = extract<55:48>(v8771)
  t426 = extract<47:40>(v8771)
  t427 = extract<39:32>(v8771)
  t428 = extract<31:24>(v8771)
  t429 = extract<23:16>(v8771)
  t430 = extract<15:8>(v8771)
  t431 = extract<63:56>(v9875)
  t432 = extract<55:48>(v9875)
  t433 = extract<47:40>(v9875)
  t434 = extract<39:32>(v9875)
  t435 = extract<31:24>(v9875)
  t436 = extract<23:16>(v9875)
  t437 = extract<15:8>(v9875)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14249a464: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14010b310: mov rbp, rsp
    rbp = v2770;

    // 0x14010b31a: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14010b322: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14010b36c: mov rcx, r10
    rcx = v2865;

    // 0x14010b389: add rax, rdx
    rax = v2899;

    // 0x14010b3ce: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14010b3d6: add rdx, rsi
    rdx = t1;

    // 0x14010b3f3: mov r14, rsi
    r14 = v3013;

    // 0x14010b3fa: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14010b405: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14010b411: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14010b41d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14010b426: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x14010b435: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14010b444: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14010b450: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14010b45f: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x14010b47d: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14010b489: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14010b4b7: mov rax, rsi
    rax = v3206;

    // 0x14010b4c5: mov rdi, rax
    rdi = v3221;

    // 0x14010b4eb: shr r11d, 0x1f
    r11 = t2;

    // 0x14010b4f3: imul r9, r11
    r9 = t3;

    // 0x14010b4f7: add rdi, r9
    rdi = t4;

    // 0x14010b50a: mov rcx, rsi
    rcx = v3326;

    // 0x14010b536: mov r12, rdx
    r12 = v3358;

    // 0x14010b539: xor r12, r9
    r12 = v3360;

    // 0x14010b540: mov rcx, r12
    rcx = v3382;

    // 0x14010b547: mov r14, r12
    r14 = v3382;

    // 0x14010b54e: shr r14, cl
    r14 = v3397;

    // 0x14010b55b: mov rdi, rdx
    rdi = v3358;

    // 0x14010b55e: xor rdi, r13
    rdi = v3411;

    // 0x14010b565: mov rcx, rdi
    rcx = v3422;

    // 0x14010b56c: mov rax, rdi
    rax = v3422;

    // 0x14010b59e: mov r14, rdx
    r14 = v3358;

    // 0x14010b5a1: xor r14, rdi
    r14 = v3489;

    // 0x14010b5a8: mov rcx, r14
    rcx = v3500;

    // 0x14010b5af: mov r12, r14
    r12 = v3500;

    // 0x14010b5da: mov r12, rdx
    r12 = v3358;

    // 0x14010b5dd: xor r12, rdi
    r12 = v3556;

    // 0x14010b5e4: mov rcx, r12
    rcx = v3567;

    // 0x14010b5eb: mov r13, r12
    r13 = v3567;

    // 0x14010b615: mov rax, rdx
    rax = v3358;

    // 0x14010b61c: mov rdi, rdx
    rdi = v3358;

    // 0x14010b676: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3080;

    // 0x14010b6a6: or al, byte ptr [rbp - 0x18]
    rax = t5;

    // 0x14010b6a9: movzx r13d, al
    r13 = t6;

    // 0x14010b6ad: imul rbx, r13
    rbx = t7;

    // 0x14010b6b1: add r12, rbx
    r12 = t8;

    // 0x14010b6f1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3013;

    // 0x14010b706: add r10, rcx
    r10 = v2865;

    // 0x14010b709: sub rax, rcx
    rax = v3940;

    // 0x14010b719: imul r8, r13
    r8 = t9;

    // 0x14010b71d: add rcx, r8
    rcx = t10;

    // 0x14010b735: mov r11, qword ptr [rbp - 0x20]
    r11 = v3221;

    // 0x14010b739: mov rax, r11
    rax = v4024;

    // 0x14010b749: mov r10, rcx
    r10 = v4013;

    // 0x14010b74c: mov rsi, rcx
    rsi = v4013;

    // 0x14010b74f: xor r10, r9
    r10 = v4036;

    // 0x14010b756: mov rcx, r10
    rcx = v4049;

    // 0x14010b75d: mov r8, r10
    r8 = v4049;

    // 0x14010b785: mov r9, rsi
    r9 = v4040;

    // 0x14010b788: xor r9, rax
    r9 = v4099;

    // 0x14010b78f: mov rcx, r9
    rcx = v4110;

    // 0x14010b796: mov r10, r9
    r10 = v4110;

    // 0x14010b7da: mov r8, rsi
    r8 = v4040;

    // 0x14010b7e1: xor r8, rax
    r8 = v4195;

    // 0x14010b7e8: mov rcx, r8
    rcx = v4217;

    // 0x14010b7ef: mov r14, r8
    r14 = v4217;

    // 0x14010b81f: or rax, r9
    rax = v4175;

    // 0x14010b830: mov r9, rsi
    r9 = v4040;

    // 0x14010b833: xor r9, rax
    r9 = v4309;

    // 0x14010b83a: mov rcx, r9
    rcx = v4320;

    // 0x14010b841: mov r14, r9
    r14 = v4320;

    // 0x14010b888: imul rbx, r12
    rbx = v4080;

    // 0x14010b8ac: imul rdx, r13
    rdx = t11;

    // 0x14010b8ba: add rsi, rdx
    rsi = t12;

    // 0x14010b8bd: mov r8, qword ptr [rbp - 8]
    r8 = v2852;

    // 0x14010b8c8: sub rax, rcx
    rax = v4490;

    // 0x14010b8cb: add rsi, rax
    rsi = t13;

    // 0x14010b8d2: add rdi, rcx
    rdi = v4514;

    // 0x14010b8d5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3013;

    // 0x14010b8dd: add rdi, rsi
    rdi = v4522;

    // 0x14010b915: mov rdi, r8
    rdi = v4484;

    // 0x14010b928: sub rcx, rdx
    rcx = v4606;

    // 0x14010b93f: add rax, rdx
    rax = v4632;

    // 0x14010b94f: mov r11, rcx
    r11 = v4650;

    // 0x14010b95c: mov r9, qword ptr [rbp - 0x58]
    r9 = v3106;

    // 0x14010b960: mov rsi, r9
    rsi = v4662;

    // 0x14010b963: xor rsi, rax
    rsi = v4660;

    // 0x14010b96a: mov rcx, rsi
    rcx = v4673;

    // 0x14010b971: mov rdx, rsi
    rdx = v4673;

    // 0x14010b978: shr rdx, cl
    rdx = v4688;

    // 0x14010b97f: add r11, r8
    r11 = v4658;

    // 0x14010b99a: mov r8, r9
    r8 = v4662;

    // 0x14010b99d: xor r8, rax
    r8 = v4736;

    // 0x14010b9a4: mov rcx, r8
    rcx = v4747;

    // 0x14010b9ab: mov rbx, r8
    rbx = v4747;

    // 0x14010b9bf: mov r14, r9
    r14 = v4662;

    // 0x14010b9c2: xor r9, rsi
    r9 = v4776;

    // 0x14010b9c9: mov rcx, r9
    rcx = v4787;

    // 0x14010b9d0: mov r11, r9
    r11 = v4787;

    // 0x14010ba22: mov r9, r14
    r9 = v4778;

    // 0x14010ba25: xor r9, rsi
    r9 = v4902;

    // 0x14010ba2c: mov rcx, r9
    rcx = v4913;

    // 0x14010ba33: mov r11, r9
    r11 = v4913;

    // 0x14010ba70: mov r8, r14
    r8 = v4778;

    // 0x14010ba73: xor r8, rsi
    r8 = v5005;

    // 0x14010ba7a: mov rcx, r8
    rcx = v5016;

    // 0x14010ba81: mov r9, r8
    r9 = v5016;

    // 0x14010bac2: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4040;

    // 0x14010bac6: xor rsi, rdx
    rsi = v5104;

    // 0x14010bacd: mov rcx, rsi
    rcx = v5115;

    // 0x14010bad4: mov r8, rsi
    r8 = v5115;

    // 0x14010bb09: sub rdx, rax
    rdx = v5197;

    // 0x14010bb17: add rdx, rax
    rdx = v5173;

    // 0x14010bb1a: mov rax, r8
    rax = v5155;

    // 0x14010bb1d: sub rax, rdx
    rax = v5232;

    // 0x14010bb37: mov r14, qword ptr [rbp - 0x48]
    r14 = v3067;

    // 0x14010bb3b: mov rax, r14
    rax = v5254;

    // 0x14010bb3e: xor rax, r8
    rax = t14;

    // 0x14010bb41: imul rax, r8
    rax = t15;

    // 0x14010bb45: mov rcx, rax
    rcx = v5265;

    // 0x14010bb48: shr rcx, 0x3c
    rcx = t16;

    // 0x14010bb4c: mov r11, rax
    r11 = v5265;

    // 0x14010bb4f: shr r11, 0x20
    r11 = t17;

    // 0x14010bb53: shr r11, cl
    r11 = t18;

    // 0x14010bb56: xor r11, rax
    r11 = t19;

    // 0x14010bb63: mov r9, r14
    r9 = v5254;

    // 0x14010bb66: xor r9, rsi
    r9 = t20;

    // 0x14010bb69: imul r9, rsi
    r9 = t21;

    // 0x14010bb6d: mov rcx, r9
    rcx = v5312;

    // 0x14010bb70: shr rcx, 0x3c
    rcx = t22;

    // 0x14010bb74: mov rax, r9
    rax = v5312;

    // 0x14010bb77: shr rax, 0x20
    rax = t23;

    // 0x14010bb7b: shr rax, cl
    rax = t24;

    // 0x14010bb7e: imul r11, r8
    r11 = t25;

    // 0x14010bb82: xor rax, r9
    rax = t26;

    // 0x14010bb85: imul rax, rsi
    rax = t27;

    // 0x14010bb89: xor r11, rax
    r11 = t28;

    // 0x14010bb96: mov r8, r14
    r8 = v5254;

    // 0x14010bb99: xor r8, rsi
    r8 = t29;

    // 0x14010bb9c: imul r8, rsi
    r8 = t30;

    // 0x14010bba0: mov rcx, r8
    rcx = v5374;

    // 0x14010bba3: shr rcx, 0x3c
    rcx = t31;

    // 0x14010bba7: mov r9, r8
    r9 = v5374;

    // 0x14010bbaa: shr r9, 0x20
    r9 = t32;

    // 0x14010bbae: shr r9, cl
    r9 = t33;

    // 0x14010bbbb: xor rcx, r11
    rcx = t34;

    // 0x14010bbbe: xor r9, r8
    r9 = t35;

    // 0x14010bbc1: imul r9, rsi
    r9 = t36;

    // 0x14010bbc5: xor r9, rax
    r9 = t37;

    // 0x14010bbd2: xor r8, r9
    r8 = t38;

    // 0x14010bbd5: or r8, rcx
    r8 = t39;

    // 0x14010bbe2: mov r9, r14
    r9 = v5254;

    // 0x14010bbe5: xor r9, rsi
    r9 = t40;

    // 0x14010bbe8: imul r9, rsi
    r9 = t41;

    // 0x14010bbec: mov rcx, r9
    rcx = v5457;

    // 0x14010bbef: shr rcx, 0x3c
    rcx = t42;

    // 0x14010bbf3: mov r11, r9
    r11 = v5457;

    // 0x14010bbf6: shr r11, 0x20
    r11 = t43;

    // 0x14010bbfa: shr r11, cl
    r11 = t44;

    // 0x14010bbfd: xor r11, r9
    r11 = t45;

    // 0x14010bc00: imul r11, rsi
    r11 = t46;

    // 0x14010bc04: xor r11, rax
    r11 = t47;

    // 0x14010bc11: xor rcx, r11
    rcx = t48;

    // 0x14010bc14: mov rsi, rdi
    rsi = v4595;

    // 0x14010bc25: or rcx, r8
    rcx = t49;

    // 0x14010bc2d: sete cl
    rcx = t50;

    // 0x14010bc32: mov r9, rcx
    r9 = v5548;

    // 0x14010bc43: mov r8, r14
    r8 = v5254;

    // 0x14010bc46: xor r8, rsi
    r8 = t51;

    // 0x14010bc49: imul r8, rsi
    r8 = t52;

    // 0x14010bc4d: mov rcx, r8
    rcx = v5579;

    // 0x14010bc50: shr rcx, 0x3c
    rcx = t53;

    // 0x14010bc54: mov rdi, r8
    rdi = v5579;

    // 0x14010bc57: shr rdi, 0x20
    rdi = t54;

    // 0x14010bc5b: shr rdi, cl
    rdi = t55;

    // 0x14010bc5e: xor rdi, r8
    rdi = t56;

    // 0x14010bc61: imul rdi, rsi
    rdi = t57;

    // 0x14010bc65: xor rdi, rax
    rdi = t58;

    // 0x14010bc6f: add r10, rdx
    r10 = v5224;

    // 0x14010bc72: mov rax, rdi
    rax = v5619;

    // 0x14010bc75: sub rax, r10
    rax = v5645;

    // 0x14010bc82: add rdx, rax
    rdx = t59;

    // 0x14010bc89: add rdx, r10
    rdx = v5637;

    // 0x14010bc8c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3013;

    // 0x14010bc9f: mov r14, qword ptr [rbp - 0x10]
    r14 = v3954;

    // 0x14010bca3: mov rsi, r14
    rsi = v5690;

    // 0x14010bca6: xor rsi, r8
    rsi = v5688;

    // 0x14010bcad: mov rcx, rsi
    rcx = v5701;

    // 0x14010bcb4: mov r10, rsi
    r10 = v5701;

    // 0x14010bccb: mov r11, r14
    r11 = v5690;

    // 0x14010bcce: xor r11, r9
    r11 = v5737;

    // 0x14010bcd5: mov rcx, r11
    rcx = v5748;

    // 0x14010bcdc: mov rsi, r11
    rsi = v5748;

    // 0x14010bcfe: mov r9, r14
    r9 = v5690;

    // 0x14010bd01: xor r9, r8
    r9 = v5799;

    // 0x14010bd08: mov rcx, r9
    rcx = v5810;

    // 0x14010bd0f: mov r11, r9
    r11 = v5810;

    // 0x14010bd4a: mov r10, r14
    r10 = v5690;

    // 0x14010bd4d: xor r10, r9
    r10 = v5882;

    // 0x14010bd54: mov rcx, r10
    rcx = v5893;

    // 0x14010bd5b: mov r11, r10
    r11 = v5893;

    // 0x14010bd7c: mov r9, rdi
    r9 = v5677;

    // 0x14010bd96: sub rcx, rdx
    rcx = v5971;

    // 0x14010bdb1: mov rdi, rax
    rdi = v6016;

    // 0x14010bdbb: mov r8, qword ptr [rbp - 0x50]
    r8 = v3844;

    // 0x14010bdcc: sub rsi, rdx
    rsi = v6045;

    // 0x14010bdcf: sub rsi, rcx
    rsi = v6047;

    // 0x14010bdd2: add rdx, qword ptr [rbp - 0xd0]
    rdx = v3028;

    // 0x14010bdd9: add rdx, rcx
    rdx = v6063;

    // 0x14010bdf4: or r12, rdi
    r12 = v6023;

    // 0x14010bdfb: add rax, rsi
    rax = v6081;

    // 0x14010be0c: mov rax, qword ptr [rbp - 0x120]
    rax = v3041;

    // 0x14010be13: imul rdx, rax
    rdx = t60;

    // 0x14010be17: mov r9, qword ptr [rbp - 0x128]
    r9 = v2936;

    // 0x14010be1e: sub rax, r9
    rax = t61;

    // 0x14010be2b: lea r8, [rax + rdi]
    r8 = t62;

    // 0x14010be33: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2977;

    // 0x14010be3a: sub rcx, r8
    rcx = v6158;

    // 0x14010be3d: mov r13, qword ptr [rbp - 0x20]
    r13 = v5207;

    // 0x14010be45: mov r11, qword ptr [rbp - 0x90]
    r11 = v2956;

    // 0x14010be4c: add rdx, r11
    rdx = t63;

    // 0x14010be4f: sub rdx, r8
    rdx = v6176;

    // 0x14010be52: sub rdx, rcx
    rdx = v6184;

    // 0x14010be55: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5515;

    // 0x14010be64: mov r10, rcx
    r10 = v6170;

    // 0x14010be67: sub rax, rsi
    rax = v6142;

    // 0x14010be6a: sub rax, rdx
    rax = v6210;

    // 0x14010be6d: add rax, rdi
    rax = t64;

    // 0x14010be74: mov r15, r14
    r15 = v5690;

    // 0x14010be77: mov rdi, r14
    rdi = v5690;

    // 0x14010be7d: add rdi, r11
    rdi = v6174;

    // 0x14010be80: sub rdi, r8
    rdi = v6247;

    // 0x14010be83: sub rdi, r10
    rdi = v6255;

    // 0x14010be86: mov r8, r9
    r8 = v6140;

    // 0x14010be89: add r8, rsi
    r8 = v6271;

    // 0x14010be8c: sub rdi, rdx
    rdi = v6263;

    // 0x14010be8f: add r8, rdx
    r8 = v6273;

    // 0x14010be92: mov rcx, rax
    rcx = v6226;

    // 0x14010be95: mov r11, qword ptr [rbp - 8]
    r11 = v5548;

    // 0x14010be9d: sub rdi, rcx
    rdi = v6281;

    // 0x14010bea0: sub rax, rcx
    rax = v6226;

    // 0x14010bea3: add r8, rcx
    r8 = v6289;

    // 0x14010bea6: mov r14, qword ptr [rbp - 0x18]
    r14 = v5981;

    // 0x14010beae: sub rax, rdi
    rax = v6313;

    // 0x14010beb1: add r8, rdi
    r8 = v6321;

    // 0x14010bec9: add rcx, rax
    rcx = v6353;

    // 0x14010bed3: mov rax, qword ptr [rbp - 0x70]
    rax = v4889;

    // 0x14010bed7: or rax, r13
    rax = v6395;

    // 0x14010beda: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5080;

    // 0x14010befa: mov r8, qword ptr [rbp - 0x98]
    r8 = v3054;

    // 0x14010bf01: imul rdi, r8
    rdi = t65;

    // 0x14010bf05: imul rcx, r8
    rcx = v6435;

    // 0x14010bf13: mov rsi, rcx
    rsi = v6441;

    // 0x14010bf16: imul rsi, rax
    rsi = t66;

    // 0x14010bf1a: add rsi, rdi
    rsi = t67;

    // 0x14010bf1d: imul rcx, rdx
    rcx = t68;

    // 0x14010bf2b: imul rdi, r8
    rdi = t69;

    // 0x14010bf2f: mov r10, r8
    r10 = v6435;

    // 0x14010bf32: imul r10, rax
    r10 = t70;

    // 0x14010bf39: imul rax, r8
    rax = t71;

    // 0x14010bf3d: add rax, qword ptr [rbp - 0x40]
    rax = t72;

    // 0x14010bf41: add rdi, rcx
    rdi = t73;

    // 0x14010bf48: sub rcx, rdi
    rcx = v6461;

    // 0x14010bf4b: add r10, rcx
    r10 = t74;

    // 0x14010bf4e: add rax, rcx
    rax = t75;

    // 0x14010bf51: add rdi, rsi
    rdi = v6453;

    // 0x14010bf54: mov rcx, r10
    rcx = v6516;

    // 0x14010bf5b: sub rax, rcx
    rax = v6524;

    // 0x14010bf5e: sub r10, rcx
    r10 = v6516;

    // 0x14010bf61: add rdi, rcx
    rdi = v6532;

    // 0x14010bf68: sub r10, rax
    r10 = v6554;

    // 0x14010bf6b: add rdi, rax
    rdi = v6562;

    // 0x14010bf72: add rdi, r10
    rdi = v6582;

    // 0x14010bf75: mov rax, qword ptr [rbp - 0xf0]
    rax = v4280;

    // 0x14010bf7c: or rax, qword ptr [rbp - 0xe8]
    rax = v4391;

    // 0x14010bf83: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2822;

    // 0x14010bf87: or rcx, r11
    rcx = v6611;

    // 0x14010bf8a: or rcx, qword ptr [rbp - 0x100]
    rcx = v6613;

    // 0x14010bf91: or rcx, rax
    rcx = v6620;

    // 0x14010bfa1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3067;

    // 0x14010bfa5: imul rax, rbx
    rax = t76;

    // 0x14010bfa9: imul rcx, rbx
    rcx = v6643;

    // 0x14010bfbb: mov rdx, rcx
    rdx = v6649;

    // 0x14010bfbe: imul rdx, rsi
    rdx = t77;

    // 0x14010bfc2: add rdx, rax
    rdx = t78;

    // 0x14010bfc9: mov rax, r15
    rax = v6236;

    // 0x14010bfce: or ecx, ebx
    rcx = t79;

    // 0x14010bfd0: lea r10d, [r15 + rbx]
    r10 = t80;

    // 0x14010bfd4: mov r11, r15
    r11 = v6236;

    // 0x14010bfd7: mov eax, r10d
    rax = t80;

    // 0x14010bfe1: imul r8, rbx
    r8 = t81;

    // 0x14010bfe5: mov edx, ebx
    rdx = t82;

    // 0x14010bfec: and edx, ecx
    rdx = t83;

    // 0x14010bfee: and eax, ecx
    rax = t84;

    // 0x14010bffd: mov rsi, rbx
    rsi = v6643;

    // 0x14010c000: mov r15, rbx
    r15 = v6643;

    // 0x14010c003: shr rsi, 0x19
    rsi = t85;

    // 0x14010c007: mov r13d, esi
    r13 = t86;

    // 0x14010c00a: and r13d, r9d
    r13 = t87;

    // 0x14010c00d: lea r12d, [r11 + rsi]
    r12 = t88;

    // 0x14010c011: or esi, r11d
    rsi = t89;

    // 0x14010c022: seta bl
    rbx = t90;

    // 0x14010c025: add r12d, r14d
    r12 = t88;

    // 0x14010c028: mov ecx, r12d
    rcx = t88;

    // 0x14010c02b: and ecx, r9d
    rcx = t91;

    // 0x14010c031: sub r12d, ebx
    r12 = t92;

    // 0x14010c034: and r9d, r12d
    r9 = t93;

    // 0x14010c037: shl r12, 0x19
    r12 = t94;

    // 0x14010c03b: or r10, r12
    r10 = v6871;

    // 0x14010c03e: mov rax, qword ptr [rbp - 0x10]
    rax = v3954;

    // 0x14010c04a: mov r12, r15
    r12 = v6763;

    // 0x14010c04d: shr r12, 0x32
    r12 = t95;

    // 0x14010c051: or eax, r12d
    rax = t96;

    // 0x14010c06c: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4536;

    // 0x14010c073: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4706;

    // 0x14010c09b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x14010c0a2: mov r9, qword ptr [rbp - 0x30]
    r9 = v6113;

    // 0x14010c0a9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6376;

    // 0x14010c0b8: mov rdi, rcx
    rdi = v7016;

    // 0x14010c0bb: seta al
    rax = t97;

    // 0x14010c0be: add esi, ebx
    rsi = t98;

    // 0x14010c0c0: neg esi
    rsi = t99;

    // 0x14010c0ca: sete cl
    rcx = t100;

    // 0x14010c0cd: and ecx, ebx
    rcx = t101;

    // 0x14010c0cf: or ecx, eax
    rcx = t102;

    // 0x14010c0d1: add ecx, dword ptr [rbp - 0x98]
    rcx = t103;

    // 0x14010c0d7: mov rax, qword ptr [rbp - 0x10]
    rax = v6887;

    // 0x14010c0db: add eax, r12d
    rax = t104;

    // 0x14010c0de: add eax, r13d
    rax = t104;

    // 0x14010c0e1: sub eax, ecx
    rax = t105;

    // 0x14010c0ed: and rdx, r10
    rdx = t106;

    // 0x14010c0f0: shl rax, 0x32
    rax = t107;

    // 0x14010c0f4: or rdx, rax
    rdx = t108;

    // 0x14010c0f7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6649;

    // 0x14010c105: imul rcx, rax
    rcx = t109;

    // 0x14010c109: mov rax, qword ptr [rbp - 0x48]
    rax = v3067;

    // 0x14010c117: imul rax, rsi
    rax = t110;

    // 0x14010c11b: add r8, rdx
    r8 = t111;

    // 0x14010c11e: add r8, rcx
    r8 = t112;

    // 0x14010c121: add rax, rcx
    rax = t113;

    // 0x14010c124: mov r9, qword ptr [rbp - 0x18]
    r9 = v5981;

    // 0x14010c12c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6672;

    // 0x14010c130: add rcx, r8
    rcx = v7215;

    // 0x14010c133: sub rax, r8
    rax = v7201;

    // 0x14010c136: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6102;

    // 0x14010c13e: add rax, rcx
    rax = v7217;

    // 0x14010c141: mov r10, rdi
    r10 = v7055;

    // 0x14010c156: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3093;

    // 0x14010c15d: imul rsi, r8
    rsi = t114;

    // 0x14010c161: mov r11, qword ptr [rbp - 0x90]
    r11 = v6413;

    // 0x14010c168: or r11, qword ptr [rbp - 8]
    r11 = v7270;

    // 0x14010c16c: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5515;

    // 0x14010c173: or r11, r13
    r11 = v7272;

    // 0x14010c176: imul r11, r8
    r11 = v7264;

    // 0x14010c184: mov rax, r11
    rax = v7288;

    // 0x14010c187: imul rax, rdi
    rax = t115;

    // 0x14010c18b: add rax, rsi
    rax = t116;

    // 0x14010c18e: imul r11, rcx
    r11 = t117;

    // 0x14010c196: imul rcx, r8
    rcx = t118;

    // 0x14010c19a: add rcx, rdx
    rcx = t119;

    // 0x14010c19d: imul r8, rdi
    r8 = t120;

    // 0x14010c1a1: add rcx, r11
    rcx = t121;

    // 0x14010c1a4: add r8, r11
    r8 = t122;

    // 0x14010c1ab: add rax, rcx
    rax = v7300;

    // 0x14010c1ae: sub r8, rcx
    r8 = v7338;

    // 0x14010c1b5: add r8, rax
    r8 = v7350;

    // 0x14010c1c9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2794;

    // 0x14010c256: mov rax, qword ptr [rbp - 0x58]
    rax = v3106;

    // 0x14010c261: mov r9, rax
    r9 = v7554;

    // 0x14010c264: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3171;

    // 0x14010c268: sub rsi, r10
    rsi = t123;

    // 0x14010c26f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5097;

    // 0x14010c27a: mov rbx, rsi
    rbx = v7587;

    // 0x14010c299: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5207;

    // 0x14010c29d: or r8, rsi
    r8 = v7605;

    // 0x14010c2a0: mov r11, r9
    r11 = v7562;

    // 0x14010c2aa: add rdx, r9
    rdx = v7465;

    // 0x14010c2ad: sub rcx, r9
    rcx = v7620;

    // 0x14010c2b0: sub r11, r9
    r11 = v7614;

    // 0x14010c2b7: add rdx, rcx
    rdx = v7628;

    // 0x14010c2be: sub r11, rcx
    r11 = v7644;

    // 0x14010c2dc: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3119;

    // 0x14010c2e3: imul rdx, rdi
    rdx = t124;

    // 0x14010c2e7: lea r14, [rcx + rdi]
    r14 = t125;

    // 0x14010c2ef: add rdx, rcx
    rdx = t126;

    // 0x14010c2f2: sub rdx, r8
    rdx = v7718;

    // 0x14010c2f9: sub r14, r8
    r14 = v7712;

    // 0x14010c2fc: sub r14, rdx
    r14 = v7738;

    // 0x14010c2ff: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5981;

    // 0x14010c303: or rdi, rsi
    rdi = v7605;

    // 0x14010c306: or rdi, qword ptr [rbp - 0x70]
    rdi = v4889;

    // 0x14010c30e: or rdi, qword ptr [rbp - 0x78]
    rdi = v7770;

    // 0x14010c312: mov r9, rbx
    r9 = v7591;

    // 0x14010c315: add r10, rbx
    r10 = v7539;

    // 0x14010c329: mov r12, qword ptr [rbp - 0x60]
    r12 = v4040;

    // 0x14010c334: mov rbx, r12
    rbx = v7813;

    // 0x14010c33e: sub r11, rbx
    r11 = v7827;

    // 0x14010c34d: add rbx, r9
    rbx = v7784;

    // 0x14010c350: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7566;

    // 0x14010c354: sub rsi, rbx
    rsi = v7868;

    // 0x14010c357: sub rsi, r11
    rsi = v7870;

    // 0x14010c35e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4838;

    // 0x14010c365: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5155;

    // 0x14010c384: lea rsi, [r11 + r10]
    rsi = v7897;

    // 0x14010c388: mov r11, qword ptr [rbp - 0x118]
    r11 = v5619;

    // 0x14010c38f: sub r11, rsi
    r11 = t127;

    // 0x14010c39c: add r10, r11
    r10 = t128;

    // 0x14010c39f: mov r11, qword ptr [rbp - 8]
    r11 = v5548;

    // 0x14010c3ab: add rsi, r10
    rsi = v7934;

    // 0x14010c3c9: add rsi, rax
    rsi = v8002;

    // 0x14010c3d5: or rdi, r11
    rdi = v7777;

    // 0x14010c3d8: or rdi, r13
    rdi = v8027;

    // 0x14010c3db: sub rax, rsi
    rax = v7601;

    // 0x14010c3e8: add rsi, rax
    rsi = v8049;

    // 0x14010c3f3: sub rax, rsi
    rax = v8041;

    // 0x14010c400: add rsi, rax
    rsi = v8082;

    // 0x14010c40b: sub rax, rsi
    rax = v8074;

    // 0x14010c418: add r10, rax
    r10 = v8115;

    // 0x14010c41b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5981;

    // 0x14010c423: sub rax, r10
    rax = v8107;

    // 0x14010c430: add rsi, rax
    rsi = v8139;

    // 0x14010c433: mov r9, r14
    r9 = v7746;

    // 0x14010c43a: mov rax, r11
    rax = v7956;

    // 0x14010c43d: or rax, rbx
    rax = v8125;

    // 0x14010c440: mov r13, qword ptr [rbp - 0x50]
    r13 = v6102;

    // 0x14010c444: or rdi, r13
    rdi = v8034;

    // 0x14010c447: sub r12, qword ptr [rbp - 0x38]
    r12 = v7813;

    // 0x14010c44f: mov r11, qword ptr [rbp - 0x28]
    r11 = v7878;

    // 0x14010c453: sub r11, r12
    r11 = v8185;

    // 0x14010c45e: mov r11, qword ptr [rbp - 0x10]
    r11 = v7983;

    // 0x14010c472: or r13, rax
    r13 = v8157;

    // 0x14010c47a: add r13, qword ptr [rbp - 0x58]
    r13 = v7656;

    // 0x14010c47e: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2673;

    // 0x14010c48c: mov rbx, qword ptr [rbp - 0x148]
    rbx = v3132;

    // 0x14010c493: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7474;

    // 0x14010c49a: sub r13, rbx
    r13 = t129;

    // 0x14010c4a7: add rax, r13
    rax = t130;

    // 0x14010c4aa: mov r13, qword ptr [rbp - 0x108]
    r13 = v6089;

    // 0x14010c4b5: or r13, qword ptr [rbp - 0x18]
    r13 = v5981;

    // 0x14010c4b9: add rcx, qword ptr [rbp - 0x138]
    rcx = v7696;

    // 0x14010c4c0: sub rcx, r8
    rcx = v8309;

    // 0x14010c4c3: sub rcx, r9
    rcx = v8317;

    // 0x14010c4c6: sub rcx, rdx
    rcx = v8325;

    // 0x14010c4cd: add r8, qword ptr [rbp - 0x48]
    r8 = v7446;

    // 0x14010c4d1: add r8, rdx
    r8 = v8345;

    // 0x14010c4d4: sub r14, r9
    r14 = v7746;

    // 0x14010c4d7: add r8, r9
    r8 = v8353;

    // 0x14010c4da: sub r14, rcx
    r14 = v8361;

    // 0x14010c4dd: add r8, rcx
    r8 = v8369;

    // 0x14010c4e0: mov r13, qword ptr [rbp - 0x110]
    r13 = v6016;

    // 0x14010c4eb: add r8, r14
    r8 = v8385;

    // 0x14010c500: mov rcx, rbx
    rcx = v8274;

    // 0x14010c503: and rcx, 0xffffffffffffff00
    rcx = t131;

    // 0x14010c50d: or rdx, rcx
    rdx = t132;

    // 0x14010c51a: imul rcx, rdx
    rcx = t133;

    // 0x14010c51e: sub rcx, rbx
    rcx = t134;

    // 0x14010c521: sub rcx, rax
    rcx = v8461;

    // 0x14010c528: add rcx, rax
    rcx = v8298;

    // 0x14010c52b: add rcx, rbx
    rcx = v8274;

    // 0x14010c53f: imul rax, rdi
    rax = v8508;

    // 0x14010c55f: mov rax, qword ptr [rbp - 0xa8]
    rax = v7786;

    // 0x14010c566: add rax, qword ptr [rbp - 0x38]
    rax = v8539;

    // 0x14010c56a: add rax, r12
    rax = v8541;

    // 0x14010c56d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8195;

    // 0x14010c571: add rcx, rax
    rcx = v8549;

    // 0x14010c57b: mov rax, qword ptr [rbp - 0xc0]
    rax = v4838;

    // 0x14010c589: add rax, qword ptr [rbp - 0x78]
    rax = v8580;

    // 0x14010c58d: add rax, qword ptr [rbp - 0x70]
    rax = v8588;

    // 0x14010c591: mov rcx, rax
    rcx = v8596;

    // 0x14010c5a1: add rax, qword ptr [rbp - 0x10]
    rax = v8608;

    // 0x14010c5ac: add r15, qword ptr [rbp - 0xb0]
    r15 = v3080;

    // 0x14010c5b3: add r15, qword ptr [rbp - 0x20]
    r15 = v8635;

    // 0x14010c5b7: add r15, qword ptr [rbp - 0x68]
    r15 = v8643;

    // 0x14010c5bb: add r15, qword ptr [rbp - 0x60]
    r15 = v8651;

    // 0x14010c5bf: add r15, r10
    r15 = v8659;

    // 0x14010c5c2: add r15, qword ptr [rbp - 8]
    r15 = v8667;

    // 0x14010c5d7: mov r12, r11
    r12 = v8261;

    // 0x14010c5e1: pop rbp
    rbp = v2057;

    // 0x1403bf517: mov rsp, r12
    rsp = v8701;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7031;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6594;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7239;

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
    r9 = v7370;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8253;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8399;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8489;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8524;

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
    rdx = v8559;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8785;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8729;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8729;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8859;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8859;

    // 0x1400ccdbd: mov rdi, r8
    rdi = v8936;

    // 0x1400ccdc0: mov rsi, rdx
    rsi = v8959;

    // 0x1400ccdc3: mov rax, rcx
    rax = v8921;

    // 0x1400ccdd0: mov r9, rcx
    r9 = v8921;

    // 0x1400ccdd7: mov rdx, r9
    rdx = v9056;

    // 0x1400ccdde: mov rcx, r9
    rcx = v9056;

    // 0x1400ccde5: mov r10, rdx
    r10 = v9062;

    // 0x1400ccdeb: sub rdi, rsi
    rdi = v9046;

    // 0x1400cce41: mov rcx, rbx
    rcx = v9160;

    // 0x1400ccc09: mov rax, rcx
    rax = v9177;

    // 0x1400ccc5c: mov rbx, rcx
    rbx = v9177;

    // 0x1400ccc63: mov rsi, rbx
    rsi = v9295;

    // 0x1400ccc6a: mov rcx, rbx
    rcx = v9295;

    // 0x1400cccb5: or rdx, rax
    rdx = v9367;

    // 0x1400cccb8: mov rbx, rsp
    rbx = v9263;

    // 0x1400ccccb: xor r15, rdx
    r15 = v9398;

    // 0x1400cccd5: mov rdx, r15
    rdx = v9400;

    // 0x1400ccce3: mov r14, rdx
    r14 = v9420;

    // 0x1400cccf3: mov rax, rdx
    rax = v9420;

    // 0x1400ccd01: xor r14, rdx
    r14 = v9470;

    // 0x1400ccd08: xor r15, rbx
    r15 = v9383;

    // 0x1400ccd0b: xor r15, r14
    r15 = v9488;

    // 0x1400ccd0e: mov rdx, r15
    rdx = v9495;

    // 0x1400ccd15: mov rdi, rdx
    rdi = v9504;

    // 0x1400ccd1e: mov rax, rdx
    rax = v9504;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    rax = v9570;

    // 0x1400ccd6a: mov rdx, rax
    rdx = v9608;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    rdx = v9550;

    // 0x1400ccd76: mov r11, rsp
    r11 = v9263;

    // 0x1400ccd7c: mov rsi, r11
    rsi = v9647;

    // 0x1400ccd83: mov rax, rsi
    rax = v9656;

    // 0x1400ccd8c: mov rdx, rsi
    rdx = v9656;

    // 0x1400ccda8: pop rbx
    rbx = v9160;

    // 0x1400ccda9: pop rdi
    rdi = v9087;

    // 0x1400ccdaa: pop rsi
    rsi = v9048;

    // 0x1400ccdab: pop r12
    r12 = v8739;

    // 0x1400ccdad: pop r14
    r14 = v8741;

    // 0x1400ccdaf: pop r15
    r15 = v9123;

    // 0x1400cce46: mov rcx, rax
    rcx = v9702;

    // 0x1400cce49: mov r8, rax
    r8 = v9702;

    // 0x1400cce83: mov rax, rcx
    rax = v9737;

    // 0x1400cce89: add rsi, rdx
    rsi = v9757;

    // 0x1400cce8c: mov rax, rsi
    rax = v9761;

    // 0x1400cce93: pop rbx
    rbx = v8899;

    // 0x1400cce94: pop rdi
    rdi = v8853;

    // 0x1400cce95: pop rsi
    rsi = v8851;

    // 0x1400cce96: pop r14
    r14 = v8741;

    // 0x1400cce98: pop r15
    r15 = v8765;

    // 0x1401b096e: mov rdx, rsi
    rdx = v9785;

    // 0x1401b0975: pop rbx
    rbx = v8779;

    // 0x1401b0976: pop rdi
    rdi = v8781;

    // 0x1401b0977: pop rsi
    rsi = v8749;

    // 0x1401b0987: mov rsi, rdx
    rsi = v9865;

    // 0x1401b0996: mov r15, r9
    r15 = v9831;

    // 0x1401b099d: mov rdx, r15
    rdx = v9973;

    // 0x1401b09a4: mov rcx, r15
    rcx = v9973;

    // 0x1401b09be: xor r15, r9
    r15 = 0xaf996ac7ff9717d3;

    // 0x1401b09ef: mov ebp, r8d
    rbp = 0x200;

    // 0x1401b0a0d: lea r14, [rsi + rdi]
    r14 = 0x98f8;

    // 0x1401b0a90: mov r8, r9
    r8 = v10140;

    // 0x1401b0a93: mov r9, rax
    r9 = v10149;

    // 0x14014ff78: mov rsi, r8
    rsi = v10179;

    // 0x14014ff7b: mov rax, rcx
    rax = v10156;

    // 0x14014ff88: mov r10, rsi
    r10 = v10251;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10259;

    // 0x14014ff96: mov rcx, r10
    rcx = v10259;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10123;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v10181;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v10315;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef30;

    // 0x140097d91: mov r9, rdx
    r9 = v10378;

    // 0x140097d94: mov rax, rcx
    rax = v10355;

    // 0x140097da1: mov r10, rcx
    r10 = v10355;

    // 0x140097da8: mov rsi, r10
    rsi = v10436;

    // 0x140097daf: mov rcx, r10
    rcx = v10436;

    // 0x140097db6: shr rsi, cl
    rsi = v10442;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v10491;

    // 0x140097e1c: mov rax, r10
    rax = v10528;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t135;
    *(uint8_t*)0x7fff001fee4e = t136;
    *(uint8_t*)0x7fff001fee4d = t137;
    *(uint8_t*)0x7fff001fee4c = t138;
    *(uint8_t*)0x7fff001fee4b = t139;
    *(uint8_t*)0x7fff001fee4a = t140;
    *(uint8_t*)0x7fff001fee49 = t141;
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
    *(uint8_t*)0x7fff001fee77 = t142;
    *(uint8_t*)0x7fff001fee76 = t143;
    *(uint8_t*)0x7fff001fee75 = t144;
    *(uint8_t*)0x7fff001fee74 = t145;
    *(uint8_t*)0x7fff001fee73 = t146;
    *(uint8_t*)0x7fff001fee72 = t147;
    *(uint8_t*)0x7fff001fee71 = t148;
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
    *(uint8_t*)0x7fff001fee97 = t149;
    *(uint8_t*)0x7fff001fee96 = t150;
    *(uint8_t*)0x7fff001fee95 = t151;
    *(uint8_t*)0x7fff001fee94 = t152;
    *(uint8_t*)0x7fff001fee93 = t153;
    *(uint8_t*)0x7fff001fee92 = t154;
    *(uint8_t*)0x7fff001fee91 = t155;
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
    *(uint8_t*)0x7fff001feecf = t156;
    *(uint8_t*)0x7fff001feece = t157;
    *(uint8_t*)0x7fff001feecd = t158;
    *(uint8_t*)0x7fff001feecc = t159;
    *(uint8_t*)0x7fff001feecb = t160;
    *(uint8_t*)0x7fff001feeca = t161;
    *(uint8_t*)0x7fff001feec9 = t162;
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
    *(uint8_t*)0x7fff001fee27 = t163;
    *(uint8_t*)0x7fff001fee26 = t164;
    *(uint8_t*)0x7fff001fee25 = t165;
    *(uint8_t*)0x7fff001fee24 = t166;
    *(uint8_t*)0x7fff001fee23 = t167;
    *(uint8_t*)0x7fff001fee22 = t168;
    *(uint8_t*)0x7fff001fee21 = t169;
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
    *(uint8_t*)0x7fff001fef2f = t170;
    *(uint8_t*)0x7fff001fef2e = t171;
    *(uint8_t*)0x7fff001fef2d = t172;
    *(uint8_t*)0x7fff001fef2c = t173;
    *(uint8_t*)0x7fff001fef2b = t174;
    *(uint8_t*)0x7fff001fef2a = t175;
    *(uint8_t*)0x7fff001fef29 = t176;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t177;
    *(uint8_t*)0x7fff001fef3e = t178;
    *(uint8_t*)0x7fff001fef3d = t179;
    *(uint8_t*)0x7fff001fef3c = t180;
    *(uint8_t*)0x7fff001fef3b = t181;
    *(uint8_t*)0x7fff001fef3a = t182;
    *(uint8_t*)0x7fff001fef39 = t183;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t184;
    *(uint8_t*)0x7fff001fef46 = t185;
    *(uint8_t*)0x7fff001fef45 = t186;
    *(uint8_t*)0x7fff001fef44 = t187;
    *(uint8_t*)0x7fff001fef43 = t188;
    *(uint8_t*)0x7fff001fef42 = t189;
    *(uint8_t*)0x7fff001fef41 = t190;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t191;
    *(uint8_t*)0x7fff001fef66 = t192;
    *(uint8_t*)0x7fff001fef65 = t193;
    *(uint8_t*)0x7fff001fef64 = t194;
    *(uint8_t*)0x7fff001fef63 = t195;
    *(uint8_t*)0x7fff001fef62 = t196;
    *(uint8_t*)0x7fff001fef61 = t197;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t198;
    *(uint8_t*)0x7fff001fef96 = t199;
    *(uint8_t*)0x7fff001fef95 = t200;
    *(uint8_t*)0x7fff001fef94 = t201;
    *(uint8_t*)0x7fff001fef93 = t202;
    *(uint8_t*)0x7fff001fef92 = t203;
    *(uint8_t*)0x7fff001fef91 = t204;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t205;
    *(uint8_t*)0x7fff001fef9e = t206;
    *(uint8_t*)0x7fff001fef9d = t207;
    *(uint8_t*)0x7fff001fef9c = t208;
    *(uint8_t*)0x7fff001fef9b = t209;
    *(uint8_t*)0x7fff001fef9a = t210;
    *(uint8_t*)0x7fff001fef99 = t211;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t212;
    *(uint8_t*)0x7fff001fefb6 = t213;
    *(uint8_t*)0x7fff001fefb5 = t214;
    *(uint8_t*)0x7fff001fefb4 = t215;
    *(uint8_t*)0x7fff001fefb3 = t216;
    *(uint8_t*)0x7fff001fefb2 = t217;
    *(uint8_t*)0x7fff001fefb1 = t218;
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
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14039ec2c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14249a475: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14249a486: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14010b30f: push rbp
    *(uint8_t*)0x7fff001fee37 = t191;
    *(uint8_t*)0x7fff001fee36 = t192;
    *(uint8_t*)0x7fff001fee35 = t193;
    *(uint8_t*)0x7fff001fee34 = t194;
    *(uint8_t*)0x7fff001fee33 = t195;
    *(uint8_t*)0x7fff001fee32 = t196;
    *(uint8_t*)0x7fff001fee31 = t197;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14010b343: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb97a55cbeaa3c2c5;

    // 0x14010b34a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2822;

    // 0x14010b35a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb97a55cbeaa3c2c6;

    // 0x14010b361: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2852;

    // 0x14010b3b3: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x21;
    *(uint8_t*)0x7fff001fed0e = 0xef;
    *(uint8_t*)0x7fff001fed0d = 0xee;
    *(uint8_t*)0x7fff001fed0c = 0xd;
    *(uint8_t*)0x7fff001fed0b = 0x1;
    *(uint8_t*)0x7fff001fed0a = 0xd;
    *(uint8_t*)0x7fff001fed09 = 0x78;
    *(uint64_t*)0x7fff001fed08 = v2936;

    // 0x14010b3c7: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2956;

    // 0x14010b3d9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t219;
    *(uint8_t*)0x7fff001fedae = t220;
    *(uint8_t*)0x7fff001fedad = t221;
    *(uint8_t*)0x7fff001fedac = t222;
    *(uint8_t*)0x7fff001fedab = t223;
    *(uint8_t*)0x7fff001fedaa = t224;
    *(uint8_t*)0x7fff001feda9 = t225;
    *(uint64_t*)0x7fff001feda8 = v2977;

    // 0x14010b3ec: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x7d2c891167a7bfaa;

    // 0x14010b3f6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3013;

    // 0x14010b3fe: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x54;
    *(uint8_t*)0x7fff001fed66 = 0x4a;
    *(uint8_t*)0x7fff001fed65 = 0x9d;
    *(uint8_t*)0x7fff001fed64 = 0xf3;
    *(uint8_t*)0x7fff001fed63 = 0x9c;
    *(uint8_t*)0x7fff001fed62 = 0xf1;
    *(uint8_t*)0x7fff001fed61 = 0x5;
    *(uint64_t*)0x7fff001fed60 = v3028;

    // 0x14010b40a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t226;
    *(uint8_t*)0x7fff001fed16 = t227;
    *(uint8_t*)0x7fff001fed15 = t228;
    *(uint8_t*)0x7fff001fed14 = t229;
    *(uint8_t*)0x7fff001fed13 = t230;
    *(uint8_t*)0x7fff001fed12 = t231;
    *(uint8_t*)0x7fff001fed11 = t232;
    *(uint64_t*)0x7fff001fed10 = v3041;

    // 0x14010b416: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t233;
    *(uint8_t*)0x7fff001fed9e = t234;
    *(uint8_t*)0x7fff001fed9d = t235;
    *(uint8_t*)0x7fff001fed9c = t236;
    *(uint8_t*)0x7fff001fed9b = t237;
    *(uint8_t*)0x7fff001fed9a = t238;
    *(uint8_t*)0x7fff001fed99 = t239;
    *(uint64_t*)0x7fff001fed98 = v3054;

    // 0x14010b422: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t240;
    *(uint8_t*)0x7fff001fedee = t241;
    *(uint8_t*)0x7fff001feded = t242;
    *(uint8_t*)0x7fff001fedec = t243;
    *(uint8_t*)0x7fff001fedeb = t244;
    *(uint8_t*)0x7fff001fedea = t245;
    *(uint8_t*)0x7fff001fede9 = t246;
    *(uint64_t*)0x7fff001fede8 = v3067;

    // 0x14010b42e: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3080;

    // 0x14010b43d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t247;
    *(uint8_t*)0x7fff001fed96 = t248;
    *(uint8_t*)0x7fff001fed95 = t249;
    *(uint8_t*)0x7fff001fed94 = t250;
    *(uint8_t*)0x7fff001fed93 = t251;
    *(uint8_t*)0x7fff001fed92 = t252;
    *(uint8_t*)0x7fff001fed91 = t253;
    *(uint64_t*)0x7fff001fed90 = v3093;

    // 0x14010b44c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3106;

    // 0x14010b458: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t254;
    *(uint8_t*)0x7fff001fecf6 = t255;
    *(uint8_t*)0x7fff001fecf5 = t256;
    *(uint8_t*)0x7fff001fecf4 = t257;
    *(uint8_t*)0x7fff001fecf3 = t258;
    *(uint8_t*)0x7fff001fecf2 = t259;
    *(uint8_t*)0x7fff001fecf1 = t260;
    *(uint64_t*)0x7fff001fecf0 = v3119;

    // 0x14010b467: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t261;
    *(uint8_t*)0x7fff001fecee = t262;
    *(uint8_t*)0x7fff001feced = t263;
    *(uint8_t*)0x7fff001fecec = t264;
    *(uint8_t*)0x7fff001feceb = t265;
    *(uint8_t*)0x7fff001fecea = t266;
    *(uint8_t*)0x7fff001fece9 = t267;
    *(uint64_t*)0x7fff001fece8 = v3132;

    // 0x14010b476: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3145;

    // 0x14010b485: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t268;
    *(uint8_t*)0x7fff001fedf6 = t269;
    *(uint8_t*)0x7fff001fedf5 = t270;
    *(uint8_t*)0x7fff001fedf4 = t271;
    *(uint8_t*)0x7fff001fedf3 = t272;
    *(uint8_t*)0x7fff001fedf2 = t273;
    *(uint8_t*)0x7fff001fedf1 = t274;
    *(uint64_t*)0x7fff001fedf0 = v3158;

    // 0x14010b491: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t275;
    *(uint8_t*)0x7fff001fee0e = t276;
    *(uint8_t*)0x7fff001fee0d = t277;
    *(uint8_t*)0x7fff001fee0c = t278;
    *(uint8_t*)0x7fff001fee0b = t279;
    *(uint8_t*)0x7fff001fee0a = t280;
    *(uint8_t*)0x7fff001fee09 = t281;
    *(uint64_t*)0x7fff001fee08 = v3171;

    // 0x14010b49f: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v2926;

    // 0x14010b4ba: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14010b4c1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3221;

    // 0x14010b4eb: shr r11d, 0x1f
    *(bytes<0>*)<sym> = t282;

    // 0x14010b4ef: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t283;
    *(uint8_t*)0x7fff001fee1e = t284;
    *(uint8_t*)0x7fff001fee1d = t285;
    *(uint8_t*)0x7fff001fee1c = t286;
    *(uint8_t*)0x7fff001fee1b = t287;
    *(uint8_t*)0x7fff001fee1a = t288;
    *(uint8_t*)0x7fff001fee19 = t289;
    *(uint64_t*)0x7fff001fee18 = v3287;

    // 0x14010b52f: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x14010b627: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3358;

    // 0x14010b63a: cmp r9d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x14010b648: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14010b6a0: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3844;

    // 0x14010b6a9: movzx r13d, al
    *(bytes<0>*)<sym> = t290;

    // 0x14010b6fd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3954;

    // 0x14010b7c9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4182;

    // 0x14010b7dd: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4040;

    // 0x14010b815: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4280;

    // 0x14010b864: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14010b86a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4391;

    // 0x14010b8e0: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x9e;
    *(uint8_t*)0x7fff001fed3e = 0x7f;
    *(uint8_t*)0x7fff001fed3d = 0x6c;
    *(uint8_t*)0x7fff001fed3c = 0xec;
    *(uint8_t*)0x7fff001fed3b = 0x6b;
    *(uint8_t*)0x7fff001fed3a = 0x28;
    *(uint8_t*)0x7fff001fed39 = 0xe9;
    *(uint64_t*)0x7fff001fed38 = v4536;

    // 0x14010b982: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0x8;
    *(uint64_t*)0x7fff001fed50 = v4706;

    // 0x14010b9eb: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0xec;
    *(uint8_t*)0x7fff001fed76 = 0xd9;
    *(uint8_t*)0x7fff001fed75 = 0xa1;
    *(uint8_t*)0x7fff001fed74 = 0x95;
    *(uint8_t*)0x7fff001fed73 = 0x27;
    *(uint8_t*)0x7fff001fed72 = 0x67;
    *(uint8_t*)0x7fff001fed71 = 0x43;
    *(uint64_t*)0x7fff001fed70 = v4838;

    // 0x14010ba14: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4889;

    // 0x14010ba5a: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4976;

    // 0x14010baa1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x581338d2ddfa285b;

    // 0x14010baa7: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5080;

    // 0x14010bae8: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xb;
    *(uint8_t*)0x7fff001fed06 = 0x20;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0x5;
    *(uint8_t*)0x7fff001fed03 = 0x14;
    *(uint8_t*)0x7fff001fed02 = 0xfc;
    *(uint8_t*)0x7fff001fed01 = 0x2b;
    *(uint64_t*)0x7fff001fed00 = v5155;

    // 0x14010baf3: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5097;

    // 0x14010bb0f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5207;

    // 0x14010bc1a: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5515;

    // 0x14010bc35: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5548;

    // 0x14010bc68: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t291;
    *(uint8_t*)0x7fff001fed1e = t292;
    *(uint8_t*)0x7fff001fed1d = t293;
    *(uint8_t*)0x7fff001fed1c = t294;
    *(uint8_t*)0x7fff001fed1b = t295;
    *(uint8_t*)0x7fff001fed1a = t296;
    *(uint8_t*)0x7fff001fed19 = t297;
    *(uint64_t*)0x7fff001fed18 = v5619;

    // 0x14010bd82: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x14010bd9c: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5981;

    // 0x14010bdb4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6016;

    // 0x14010bded: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6089;

    // 0x14010bdfe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x88;
    *(uint8_t*)0x7fff001fee06 = 0x37;
    *(uint8_t*)0x7fff001fee05 = 0xe;
    *(uint8_t*)0x7fff001fee04 = 0x1b;
    *(uint8_t*)0x7fff001fee03 = 0x1e;
    *(uint8_t*)0x7fff001fee02 = 0xdb;
    *(uint8_t*)0x7fff001fee01 = 0xe;
    *(uint64_t*)0x7fff001fee00 = v6113;

    // 0x14010bec1: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6102;

    // 0x14010becc: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x6b;
    *(uint8_t*)0x7fff001fedae = 0xa8;
    *(uint8_t*)0x7fff001fedad = 0xf2;
    *(uint8_t*)0x7fff001fedac = 0xe7;
    *(uint8_t*)0x7fff001fedab = 0xec;
    *(uint8_t*)0x7fff001fedaa = 0x78;
    *(uint8_t*)0x7fff001feda9 = 0x5c;
    *(uint64_t*)0x7fff001feda8 = v6376;

    // 0x14010bee5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6413;

    // 0x14010bfad: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t298;
    *(uint8_t*)0x7fff001fedfe = t299;
    *(uint8_t*)0x7fff001fedfd = t300;
    *(uint8_t*)0x7fff001fedfc = t301;
    *(uint8_t*)0x7fff001fedfb = t302;
    *(uint8_t*)0x7fff001fedfa = t303;
    *(uint8_t*)0x7fff001fedf9 = t304;
    *(uint64_t*)0x7fff001fedf8 = v6649;

    // 0x14010bfc5: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t305;
    *(uint8_t*)0x7fff001fedf6 = t306;
    *(uint8_t*)0x7fff001fedf5 = t307;
    *(uint8_t*)0x7fff001fedf4 = t308;
    *(uint8_t*)0x7fff001fedf3 = t309;
    *(uint8_t*)0x7fff001fedf2 = t310;
    *(uint8_t*)0x7fff001fedf1 = t311;
    *(uint64_t*)0x7fff001fedf0 = v6672;

    // 0x14010bfce: or ecx, ebx
    *(bytes<0>*)<sym> = t312;

    // 0x14010bfd0: lea r10d, [r15 + rbx]
    *(bytes<0>*)<sym> = t312;

    // 0x14010bfe5: mov edx, ebx
    *(bytes<0>*)<sym> = t312;

    // 0x14010bfec: and edx, ecx
    *(bytes<0>*)<sym> = t313;

    // 0x14010bfee: and eax, ecx
    *(bytes<0>*)<sym> = t314;

    // 0x14010c007: mov r13d, esi
    *(bytes<0>*)<sym> = t315;

    // 0x14010c00a: and r13d, r9d
    *(bytes<0>*)<sym> = t316;

    // 0x14010c00d: lea r12d, [r11 + rsi]
    *(bytes<0>*)<sym> = t315;

    // 0x14010c011: or esi, r11d
    *(bytes<0>*)<sym> = t315;

    // 0x14010c017: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14010c01f: cmp r10d, eax
    *(bytes<0>*)<sym> = t317;

    // 0x14010c02b: and ecx, r9d
    *(bytes<0>*)<sym> = t318;

    // 0x14010c031: sub r12d, ebx
    *(bytes<0>*)<sym> = t319;

    // 0x14010c034: and r9d, r12d
    *(bytes<0>*)<sym> = t320;

    // 0x14010c046: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6887;

    // 0x14010c051: or eax, r12d
    *(bytes<0>*)<sym> = t321;

    // 0x14010c054: mov dword ptr [rbp - 0x98], eax
    *(uint8_t*)0x7fff001fed9b = t322;
    *(uint8_t*)0x7fff001fed9a = t323;
    *(uint8_t*)0x7fff001fed99 = t324;
    *(uint32_t*)0x7fff001fed98 = v6914;

    // 0x14010c05c: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14010c07a: mov qword ptr [r13 + r15], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v6950;

    // 0x14010c085: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14010c098: cmp r9d, ecx
    *(bytes<0>*)<sym> = t325;

    // 0x14010c0a6: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = 0x88;
    *(uint8_t*)0x7fff001fee46 = 0x37;
    *(uint8_t*)0x7fff001fee45 = 0xe;
    *(uint8_t*)0x7fff001fee44 = 0x1b;
    *(uint8_t*)0x7fff001fee43 = 0x1e;
    *(uint8_t*)0x7fff001fee42 = 0xdb;
    *(uint8_t*)0x7fff001fee41 = 0xe;
    *(uint64_t*)0x7fff001fee40 = v7018;

    // 0x14010c0b0: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x6b;
    *(uint8_t*)0x7fff001fee4e = 0xa8;
    *(uint8_t*)0x7fff001fee4d = 0xf2;
    *(uint8_t*)0x7fff001fee4c = 0xe7;
    *(uint8_t*)0x7fff001fee4b = 0xec;
    *(uint8_t*)0x7fff001fee4a = 0x78;
    *(uint8_t*)0x7fff001fee49 = 0x5c;
    *(uint64_t*)0x7fff001fee48 = v7031;

    // 0x14010c0b4: mov qword ptr [rcx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t326;
    *(uint8_t*)0x7fff001fee76 = t327;
    *(uint8_t*)0x7fff001fee75 = t328;
    *(uint8_t*)0x7fff001fee74 = t329;
    *(uint8_t*)0x7fff001fee73 = t330;
    *(uint8_t*)0x7fff001fee72 = t331;
    *(uint8_t*)0x7fff001fee71 = t332;
    *(uint64_t*)0x7fff001fee70 = v6594;

    // 0x14010c0be: add esi, ebx
    *(bytes<0>*)<sym> = t333;

    // 0x14010c0c0: neg esi
    *(bytes<0>*)<sym> = t334;

    // 0x14010c0c4: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t335;

    // 0x14010c0cd: and ecx, ebx
    *(bytes<0>*)<sym> = t336;

    // 0x14010c0cf: or ecx, eax
    *(bytes<0>*)<sym> = t337;

    // 0x14010c0d1: add ecx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t338;

    // 0x14010c0db: add eax, r12d
    *(bytes<0>*)<sym> = t321;

    // 0x14010c0e1: sub eax, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x14010c144: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t340;
    *(uint8_t*)0x7fff001fee96 = t341;
    *(uint8_t*)0x7fff001fee95 = t342;
    *(uint8_t*)0x7fff001fee94 = t343;
    *(uint8_t*)0x7fff001fee93 = t344;
    *(uint8_t*)0x7fff001fee92 = t345;
    *(uint8_t*)0x7fff001fee91 = t346;
    *(uint64_t*)0x7fff001fee90 = v7239;

    // 0x14010c1b8: mov qword ptr [r10 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t347;
    *(uint8_t*)0x7fff001fef2e = t348;
    *(uint8_t*)0x7fff001fef2d = t349;
    *(uint8_t*)0x7fff001fef2c = t350;
    *(uint8_t*)0x7fff001fef2b = t351;
    *(uint8_t*)0x7fff001fef2a = t352;
    *(uint8_t*)0x7fff001fef29 = t353;
    *(uint64_t*)0x7fff001fef28 = v7370;

    // 0x14010c207: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v7446;

    // 0x14010c21a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x65;
    *(uint8_t*)0x7fff001fed96 = 0xcd;
    *(uint8_t*)0x7fff001fed95 = 0x6e;
    *(uint8_t*)0x7fff001fed94 = 0xf7;
    *(uint8_t*)0x7fff001fed93 = 0x3e;
    *(uint8_t*)0x7fff001fed92 = 0x6c;
    *(uint8_t*)0x7fff001fed91 = 0x9d;
    *(uint64_t*)0x7fff001fed90 = v7474;

    // 0x14010c26b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t354;
    *(uint8_t*)0x7fff001fee0e = t355;
    *(uint8_t*)0x7fff001fee0d = t356;
    *(uint8_t*)0x7fff001fee0c = t357;
    *(uint8_t*)0x7fff001fee0b = t358;
    *(uint8_t*)0x7fff001fee0a = t359;
    *(uint8_t*)0x7fff001fee09 = t360;
    *(uint64_t*)0x7fff001fee08 = v7566;

    // 0x14010c2ba: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v7656;

    // 0x14010c2c1: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xff;
    *(uint8_t*)0x7fff001fedf6 = 0xff;
    *(uint8_t*)0x7fff001fedf5 = 0xff;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0xff;
    *(uint8_t*)0x7fff001fedf2 = 0xfe;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7675;

    // 0x14010c318: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x98;
    *(uint64_t*)0x7fff001fed88 = v7786;

    // 0x14010c349: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7847;

    // 0x14010c35a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t361;
    *(uint8_t*)0x7fff001fee0e = t362;
    *(uint8_t*)0x7fff001fee0d = t363;
    *(uint8_t*)0x7fff001fee0c = t364;
    *(uint8_t*)0x7fff001fee0b = t365;
    *(uint8_t*)0x7fff001fee0a = t366;
    *(uint8_t*)0x7fff001fee09 = t367;
    *(uint64_t*)0x7fff001fee08 = v7878;

    // 0x14010c380: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7919;

    // 0x14010c3a7: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7958;

    // 0x14010c3bb: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v7983;

    // 0x14010c3d1: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8012;

    // 0x14010c3ef: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8059;

    // 0x14010c407: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8092;

    // 0x14010c45a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8195;

    // 0x14010c466: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8212;

    // 0x14010c46e: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8227;

    // 0x14010c485: mov qword ptr [r11 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v8253;

    // 0x14010c4ee: mov qword ptr [r11 + 0x100], r8
    *(uint64_t*)0x7fff001fef40 = v8399;

    // 0x14010c52e: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
    *(uint64_t*)0x7fff001fef60 = v8489;

    // 0x14010c558: mov qword ptr [r11 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v8524;

    // 0x14010c574: mov qword ptr [r11 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8559;

    // 0x14010c5a5: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8616;

    // 0x1403bf51a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x1403bf51f;

    // 0x1403bf527: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x1403bf52b;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t375;
    *(uint8_t*)0x7fff001feff6 = t376;
    *(uint8_t*)0x7fff001feff5 = t377;
    *(uint8_t*)0x7fff001feff4 = t378;
    *(uint8_t*)0x7fff001feff3 = t379;
    *(uint8_t*)0x7fff001feff2 = t380;
    *(uint8_t*)0x7fff001feff1 = t381;
    *(uint64_t*)0x7fff001feff0 = v8749;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t382;
    *(uint8_t*)0x7fff001fefee = t383;
    *(uint8_t*)0x7fff001fefed = t384;
    *(uint8_t*)0x7fff001fefec = t385;
    *(uint8_t*)0x7fff001fefeb = t386;
    *(uint8_t*)0x7fff001fefea = t387;
    *(uint8_t*)0x7fff001fefe9 = t388;
    *(uint64_t*)0x7fff001fefe8 = v8781;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t389;
    *(uint8_t*)0x7fff001fefe6 = t390;
    *(uint8_t*)0x7fff001fefe5 = t391;
    *(uint8_t*)0x7fff001fefe4 = t392;
    *(uint8_t*)0x7fff001fefe3 = t393;
    *(uint8_t*)0x7fff001fefe2 = t394;
    *(uint8_t*)0x7fff001fefe1 = t395;
    *(uint64_t*)0x7fff001fefe0 = v8779;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x1400ccdb2: push r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8765;

    // 0x1400ccdb4: push r14
    *(uint8_t*)0x7fff001fefaf = t396;
    *(uint8_t*)0x7fff001fefae = t397;
    *(uint8_t*)0x7fff001fefad = t398;
    *(uint8_t*)0x7fff001fefac = t399;
    *(uint8_t*)0x7fff001fefab = t400;
    *(uint8_t*)0x7fff001fefaa = t401;
    *(uint8_t*)0x7fff001fefa9 = t402;
    *(uint64_t*)0x7fff001fefa8 = v8741;

    // 0x1400ccdb6: push rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x98;
    *(uint64_t*)0x7fff001fefa0 = v8851;

    // 0x1400ccdb7: push rdi
    *(uint64_t*)0x7fff001fef98 = v8853;

    // 0x1400ccdb8: push rbx
    *(uint64_t*)0x7fff001fef90 = v8899;

    // 0x1400cce44: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0xc;
    *(uint8_t*)0x7fff001fef69 = 0xce;
    *(uint64_t*)0x7fff001fef68 = 0x1400cce46;

    // 0x1400ccbff: push r15
    *(uint8_t*)0x7fff001fef67 = 0x7d;
    *(uint8_t*)0x7fff001fef66 = 0xb7;
    *(uint8_t*)0x7fff001fef65 = 0x38;
    *(uint8_t*)0x7fff001fef64 = 0xf4;
    *(uint8_t*)0x7fff001fef63 = 0xca;
    *(uint8_t*)0x7fff001fef62 = 0x46;
    *(uint8_t*)0x7fff001fef61 = 0x99;
    *(uint64_t*)0x7fff001fef60 = v9123;

    // 0x1400ccc01: push r14
    *(uint8_t*)0x7fff001fef5f = t396;
    *(uint8_t*)0x7fff001fef5e = t397;
    *(uint8_t*)0x7fff001fef5d = t398;
    *(uint8_t*)0x7fff001fef5c = t399;
    *(uint8_t*)0x7fff001fef5b = t400;
    *(uint8_t*)0x7fff001fef5a = t401;
    *(uint8_t*)0x7fff001fef59 = t402;
    *(uint64_t*)0x7fff001fef58 = v8741;

    // 0x1400ccc03: push r12
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x60;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x4;
    *(uint64_t*)0x7fff001fef50 = v8739;

    // 0x1400ccc05: push rsi
    *(uint64_t*)0x7fff001fef48 = v9048;

    // 0x1400ccc06: push rdi
    *(uint64_t*)0x7fff001fef40 = v9087;

    // 0x1400ccc07: push rbx
    *(uint64_t*)0x7fff001fef38 = v9160;

    // 0x1400ccc08: push rax
    *(uint64_t*)0x7fff001fef30 = v9169;

    // 0x1400ccc90: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cccbb: mov qword ptr [rbx], rdx
    *(uint64_t*)0x7fff001fef30 = v9376;

    // 0x1400ccd36: mov qword ptr [rbx], rdi
    *(uint64_t*)0x7fff001fef30 = v9550;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    *(bytes<0>*)<sym> = v9570;
    *(bytes<0>*)<sym> = v9550;
    *(bytes<0>*)<sym> = v9570;
    *(bytes<0>*)<sym> = v9570;
    *(bytes<0>*)<sym> = v9570;
    *(uint64_t*)0x14032bd98 = v9550;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    *(uint8_t*)0x14032bd9f = 0xa9;
    *(uint8_t*)0x14032bd9e = 0x95;
    *(uint8_t*)0x14032bd9d = 0xb6;
    *(uint8_t*)0x14032bd9c = 0xef;
    *(uint8_t*)0x14032bd9b = 0xa2;
    *(uint8_t*)0x14032bd9a = 0x31;
    *(uint8_t*)0x14032bd99 = 0x3e;
    *(uint64_t*)0x14032bd98 = 0xa995b6efa2313e41;

    // 0x1400cce50: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x42140cfca0bb38de;

    // 0x1401b097b: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v9791;

    // 0x1401b097d: push r14
    *(uint8_t*)0x7fff001fefef = t403;
    *(uint8_t*)0x7fff001fefee = t404;
    *(uint8_t*)0x7fff001fefed = t405;
    *(uint8_t*)0x7fff001fefec = t406;
    *(uint8_t*)0x7fff001fefeb = t407;
    *(uint8_t*)0x7fff001fefea = t408;
    *(uint8_t*)0x7fff001fefe9 = t409;
    *(uint64_t*)0x7fff001fefe8 = v9788;

    // 0x1401b097f: push rsi
    *(uint8_t*)0x7fff001fefe7 = t410;
    *(uint8_t*)0x7fff001fefe6 = t411;
    *(uint8_t*)0x7fff001fefe5 = t412;
    *(uint8_t*)0x7fff001fefe4 = t413;
    *(uint8_t*)0x7fff001fefe3 = t414;
    *(uint8_t*)0x7fff001fefe2 = t415;
    *(uint8_t*)0x7fff001fefe1 = t416;
    *(uint64_t*)0x7fff001fefe0 = v9881;

    // 0x1401b0980: push rdi
    *(uint8_t*)0x7fff001fefdf = t417;
    *(uint8_t*)0x7fff001fefde = t418;
    *(uint8_t*)0x7fff001fefdd = t419;
    *(uint8_t*)0x7fff001fefdc = t420;
    *(uint8_t*)0x7fff001fefdb = t421;
    *(uint8_t*)0x7fff001fefda = t422;
    *(uint8_t*)0x7fff001fefd9 = t423;
    *(uint64_t*)0x7fff001fefd8 = v9878;

    // 0x1401b0981: push rbp
    *(uint8_t*)0x7fff001fefd7 = t424;
    *(uint8_t*)0x7fff001fefd6 = t425;
    *(uint8_t*)0x7fff001fefd5 = t426;
    *(uint8_t*)0x7fff001fefd4 = t427;
    *(uint8_t*)0x7fff001fefd3 = t428;
    *(uint8_t*)0x7fff001fefd2 = t429;
    *(uint8_t*)0x7fff001fefd1 = t430;
    *(uint64_t*)0x7fff001fefd0 = v8771;

    // 0x1401b0982: push rbx
    *(uint8_t*)0x7fff001fefcf = t431;
    *(uint8_t*)0x7fff001fefce = t432;
    *(uint8_t*)0x7fff001fefcd = t433;
    *(uint8_t*)0x7fff001fefcc = t434;
    *(uint8_t*)0x7fff001fefcb = t435;
    *(uint8_t*)0x7fff001fefca = t436;
    *(uint8_t*)0x7fff001fefc9 = t437;
    *(uint64_t*)0x7fff001fefc8 = v9875;

    // 0x1401b09ae: test rsi, rsi
    *(bytes<0>*)<sym> = v9965;

    // 0x1401b09dc: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x98f8;

    // 0x1401b09e2: test ebx, ebx
    *(bytes<0>*)<sym> = 0x53706657;

    // 0x1401b0a96: call r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x1b;
    *(uint8_t*)0x7fff001fef99 = 0xa;
    *(uint64_t*)0x7fff001fef98 = 0x1401b0a99;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x98;
    *(uint64_t*)0x7fff001fef90 = v10087;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x98;
    *(uint64_t*)0x7fff001fef88 = v9965;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10080;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x53;
    *(uint8_t*)0x7fff001fef7a = 0x70;
    *(uint8_t*)0x7fff001fef79 = 0x66;
    *(uint64_t*)0x7fff001fef78 = v9967;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x15;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fef47 = 0x6e;
    *(uint8_t*)0x7fff001fef46 = 0xe;
    *(uint8_t*)0x7fff001fef45 = 0xf6;
    *(uint8_t*)0x7fff001fef44 = 0x51;
    *(uint8_t*)0x7fff001fef43 = 0x5c;
    *(uint8_t*)0x7fff001fef42 = 0x70;
    *(uint8_t*)0x7fff001fef41 = 0x10;
    *(uint64_t*)0x7fff001fef40 = v10251;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v10288;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x16;
    *(uint8_t*)0x7fff001fef36 = 0xe1;
    *(uint8_t*)0x7fff001fef35 = 0x72;
    *(uint8_t*)0x7fff001fef34 = 0x3a;
    *(uint8_t*)0x7fff001fef33 = 0xc;
    *(uint8_t*)0x7fff001fef32 = 0x47;
    *(uint8_t*)0x7fff001fef31 = 0x6b;
    *(uint64_t*)0x7fff001fef30 = v10301;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```

# Devirtualized pseudocode — chain driver_14043d788

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043d788` |
| seed | `0xb358b629571e8634` |
| insns_emulated | `3635` |
| expected_insns | `966` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a26` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 949 |
| raw mem_writes | 6334 |
| stmts after lifting | 2227 |
| constant-only writes before fold | 1348 |
| constant-only writes after fold  | 1348 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 668 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a28
```

## CSE common sub-expressions

```
    t1 = (v2963 - v2848)
    t2 = (v2944 + v2848)
    t3 = (v3345 - v3285)
    t4 = (v3347 - v3341)
    t5 = (v5546 - v5544)
    t6 = (v5570 - v5562)
    t7 = (v5548 - v5584)
    t8 = -(v5562)
    t9 = (v5636 - v5580)
   t10 = (v5668 - v5562)
   t11 = (v5677 - v5580)
   t12 = (v5693 - v5662)
   t13 = (v5717 - v5701)
   t14 = (v5743 + v5733)
   t15 = (v5580 + v5562)
   t16 = (v5753 + v5701)
   t17 = (v5809 - v5807)
   t18 = (v5843 - v5807)
   t19 = (v5807 + v5837)
   t20 = (v5850 - v5837)
   t21 = (v5874 + v5866)
   t22 = zext<?>(v5911)
   t23 = zext<?>(v5919)
   t24 = zext<?>(v5934)
   t25 = zext<?>(v5937)
   t26 = zext<?>(v5945)
   t27 = (v5960 >> 0x19)
   t28 = zext<?>(v5969)
   t29 = zext<?>(v5972)
   t30 = zext<?>(v5989)
   t31 = zext<?>(v5992)
   t32 = concat(0x0, (((~(v6026) & ~(v6030)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v6044)
   t34 = zext<?>(v6060)
   t35 = zext<?>(v6069)
   t36 = (v6061 << 0x19)
   t37 = (v6091 >> 0x32)
   t38 = zext<?>(v6109)
   t39 = concat(0x0, (((~(v6181) & ~(v6185)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v6189)
   t41 = zext<?>(v6198)
   t42 = concat(0x0, ((v6219 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v6223)
   t44 = zext<?>(v6231)
   t45 = zext<?>(v6239)
   t46 = zext<?>(v6250)
   t47 = zext<?>(v6267)
   t48 = (v6278 & v6084)
   t49 = (v6276 << 0x32)
   t50 = (v6280 | v6287)
   t51 = (v6350 - v6294)
   t52 = (v6294 - v6383)
   t53 = (v6401 - v6383)
   t54 = (v6383 + v6393)
   t55 = (v6408 - v6393)
   t56 = (v6432 + v6424)
   t57 = zext<?>(v6676)
   t58 = concat(0xa382c3820d2333, extract<7:0>(v6676))
   t59 = concat(extract<63:8>(v6917), 0x0)
   t60 = concat(extract<63:8>(v6917), extract<7:0>(v6676))
   t61 = zext<?>(v6969)
   t62 = zext<?>(v6972)
   t63 = zext<?>(v6977)
   t64 = zext<?>(v6986)
   t65 = (v6987 - v7022)
   t66 = (v7036 - v7022)
   t67 = (v7022 + v7032)
   t68 = (v7038 - v7032)
   t69 = concat(extract<63:8>(v7032), 0x0)
   t70 = concat(extract<63:8>(v7032), v6315)
   t71 = (v7245 + v7247)
   t72 = (v7291 ^ v7247)
   t73 = (v7306 - v7299)
   t74 = -(v7326)
   t75 = (v7344 - v7340)
   t76 = (v7326 + v7364)
   t77 = (v7330 - v7364)
   t78 = (v7014 - v7299)
   t79 = (v7394 - v7340)
   t80 = (v7366 + v7382)
   t81 = (v7410 - v7382)
   t82 = (v7850 * v7848)
   t83 = (v7856 >> 0x20)
   t84 = (v7865 >> 0x3c)
   t85 = (v7858 >> (zext<64>(extract<7:0>(v7867)) & 0x3f))
   t86 = (v7874 ^ v7852)
   t87 = (v7883 * v7848)
   t88 = (v7890 ^ v7844)
   t89 = (v7846 << 0x30)
   t90 = (v7901 | v7740)
   t91 = (v7915 * v7894)
   t92 = -(v7917)
   t93 = (v7933 * v7894)
   t94 = (v7939 ^ v7844)
   t95 = (v7941 ^ v7935)
   t96 = (v7955 * v7894)
   t97 = (v7961 - v7957)
   t98 = extract<63:56>(v2048)
   t99 = extract<55:48>(v2048)
  t100 = extract<47:40>(v2048)
  t101 = extract<39:32>(v2048)
  t102 = extract<31:24>(v2048)
  t103 = extract<23:16>(v2048)
  t104 = extract<15:8>(v2048)
  t105 = extract<63:56>(v2050)
  t106 = extract<55:48>(v2050)
  t107 = extract<47:40>(v2050)
  t108 = extract<39:32>(v2050)
  t109 = extract<31:24>(v2050)
  t110 = extract<23:16>(v2050)
  t111 = extract<15:8>(v2050)
  t112 = extract<63:56>(v2054)
  t113 = extract<55:48>(v2054)
  t114 = extract<47:40>(v2054)
  t115 = extract<39:32>(v2054)
  t116 = extract<31:24>(v2054)
  t117 = extract<23:16>(v2054)
  t118 = extract<15:8>(v2054)
  t119 = extract<63:56>(v2058)
  t120 = extract<55:48>(v2058)
  t121 = extract<47:40>(v2058)
  t122 = extract<39:32>(v2058)
  t123 = extract<31:24>(v2058)
  t124 = extract<23:16>(v2058)
  t125 = extract<15:8>(v2058)
  t126 = extract<63:56>(v2056)
  t127 = extract<55:48>(v2056)
  t128 = extract<47:40>(v2056)
  t129 = extract<39:32>(v2056)
  t130 = extract<31:24>(v2056)
  t131 = extract<23:16>(v2056)
  t132 = extract<15:8>(v2056)
  t133 = extract<63:56>(v2051)
  t134 = extract<55:48>(v2051)
  t135 = extract<47:40>(v2051)
  t136 = extract<39:32>(v2051)
  t137 = extract<31:24>(v2051)
  t138 = extract<23:16>(v2051)
  t139 = extract<15:8>(v2051)
  t140 = extract<63:56>(v2053)
  t141 = extract<55:48>(v2053)
  t142 = extract<47:40>(v2053)
  t143 = extract<39:32>(v2053)
  t144 = extract<31:24>(v2053)
  t145 = extract<23:16>(v2053)
  t146 = extract<15:8>(v2053)
  t147 = extract<63:56>(v2055)
  t148 = extract<55:48>(v2055)
  t149 = extract<47:40>(v2055)
  t150 = extract<39:32>(v2055)
  t151 = extract<31:24>(v2055)
  t152 = extract<23:16>(v2055)
  t153 = extract<15:8>(v2055)
  t154 = extract<63:56>(v2057)
  t155 = extract<55:48>(v2057)
  t156 = extract<47:40>(v2057)
  t157 = extract<39:32>(v2057)
  t158 = extract<31:24>(v2057)
  t159 = extract<23:16>(v2057)
  t160 = extract<15:8>(v2057)
  t161 = extract<63:56>(v2403)
  t162 = extract<55:48>(v2403)
  t163 = extract<47:40>(v2403)
  t164 = extract<39:32>(v2403)
  t165 = extract<31:24>(v2403)
  t166 = extract<23:16>(v2403)
  t167 = extract<15:8>(v2403)
  t168 = extract<63:56>(v2059)
  t169 = extract<55:48>(v2059)
  t170 = extract<47:40>(v2059)
  t171 = extract<39:32>(v2059)
  t172 = extract<31:24>(v2059)
  t173 = extract<23:16>(v2059)
  t174 = extract<15:8>(v2059)
  t175 = extract<63:56>(v2049)
  t176 = extract<55:48>(v2049)
  t177 = extract<47:40>(v2049)
  t178 = extract<39:32>(v2049)
  t179 = extract<31:24>(v2049)
  t180 = extract<23:16>(v2049)
  t181 = extract<15:8>(v2049)
  t182 = extract<63:56>(v2805)
  t183 = extract<55:48>(v2805)
  t184 = extract<47:40>(v2805)
  t185 = extract<39:32>(v2805)
  t186 = extract<31:24>(v2805)
  t187 = extract<23:16>(v2805)
  t188 = extract<15:8>(v2805)
  t189 = extract<63:56>(v2848)
  t190 = extract<55:48>(v2848)
  t191 = extract<47:40>(v2848)
  t192 = extract<39:32>(v2848)
  t193 = extract<31:24>(v2848)
  t194 = extract<23:16>(v2848)
  t195 = extract<15:8>(v2848)
  t196 = extract<63:56>(v2977)
  t197 = extract<55:48>(v2977)
  t198 = extract<47:40>(v2977)
  t199 = extract<39:32>(v2977)
  t200 = extract<31:24>(v2977)
  t201 = extract<23:16>(v2977)
  t202 = extract<15:8>(v2977)
  t203 = extract<63:56>(v3003)
  t204 = extract<55:48>(v3003)
  t205 = extract<47:40>(v3003)
  t206 = extract<39:32>(v3003)
  t207 = extract<31:24>(v3003)
  t208 = extract<23:16>(v3003)
  t209 = extract<15:8>(v3003)
  t210 = extract<63:56>(v3016)
  t211 = extract<55:48>(v3016)
  t212 = extract<47:40>(v3016)
  t213 = extract<39:32>(v3016)
  t214 = extract<31:24>(v3016)
  t215 = extract<23:16>(v3016)
  t216 = extract<15:8>(v3016)
  t217 = extract<63:56>(v3033)
  t218 = extract<55:48>(v3033)
  t219 = extract<47:40>(v3033)
  t220 = extract<39:32>(v3033)
  t221 = extract<31:24>(v3033)
  t222 = extract<23:16>(v3033)
  t223 = extract<15:8>(v3033)
  t224 = extract<63:56>(v3059)
  t225 = extract<55:48>(v3059)
  t226 = extract<47:40>(v3059)
  t227 = extract<39:32>(v3059)
  t228 = extract<31:24>(v3059)
  t229 = extract<23:16>(v3059)
  t230 = extract<15:8>(v3059)
  t231 = extract<63:56>(v3072)
  t232 = extract<55:48>(v3072)
  t233 = extract<47:40>(v3072)
  t234 = extract<39:32>(v3072)
  t235 = extract<31:24>(v3072)
  t236 = extract<23:16>(v3072)
  t237 = extract<15:8>(v3072)
  t238 = extract<63:56>(v3085)
  t239 = extract<55:48>(v3085)
  t240 = extract<47:40>(v3085)
  t241 = extract<39:32>(v3085)
  t242 = extract<31:24>(v3085)
  t243 = extract<23:16>(v3085)
  t244 = extract<15:8>(v3085)
  t245 = extract<63:56>(v3098)
  t246 = extract<55:48>(v3098)
  t247 = extract<47:40>(v3098)
  t248 = extract<39:32>(v3098)
  t249 = extract<31:24>(v3098)
  t250 = extract<23:16>(v3098)
  t251 = extract<15:8>(v3098)
  t252 = extract<63:56>(v5888)
  t253 = extract<55:48>(v5888)
  t254 = extract<47:40>(v5888)
  t255 = extract<39:32>(v5888)
  t256 = extract<31:24>(v5888)
  t257 = extract<23:16>(v5888)
  t258 = extract<15:8>(v5888)
  t259 = extract<31:0>(v5909)
  t260 = (v5934 & 0x1ffffff)
  t261 = (v5919 & 0x1ffffff)
  t262 = extract<31:0>(v5962)
  t263 = (v5969 & 0x1ffffff)
  t264 = -(v5945)
  t265 = (v5989 & 0x1ffffff)
  t266 = -(extract<31:0>(v6032))
  t267 = (0x1ffffff & v6060)
  t268 = extract<31:0>(v6093)
  t269 = (v6069 - v6044)
  t270 = (v5992 + extract<31:0>(v6032))
  t271 = -(v6189)
  t272 = (v6198 & 0x1ffffff)
  t273 = (extract<31:0>(v6221) & extract<31:0>(v6032))
  t274 = (v6223 | extract<31:0>(v6187))
  t275 = (v6231 + v6109)
  t276 = (v6250 - v6239)
  t277 = extract<63:56>(v6364)
  t278 = extract<55:48>(v6364)
  t279 = extract<47:40>(v6364)
  t280 = extract<39:32>(v6364)
  t281 = extract<31:24>(v6364)
  t282 = extract<23:16>(v6364)
  t283 = extract<15:8>(v6364)
  t284 = (extract<31:0>(v6674) >> 0x1f)
  t285 = extract<63:56>(v5799)
  t286 = extract<55:48>(v5799)
  t287 = extract<47:40>(v5799)
  t288 = extract<39:32>(v5799)
  t289 = extract<31:24>(v5799)
  t290 = extract<23:16>(v5799)
  t291 = extract<15:8>(v5799)
  t292 = extract<63:56>(v6904)
  t293 = extract<55:48>(v6904)
  t294 = extract<47:40>(v6904)
  t295 = extract<39:32>(v6904)
  t296 = extract<31:24>(v6904)
  t297 = extract<23:16>(v6904)
  t298 = extract<15:8>(v6904)
  t299 = extract<63:56>(v6917)
  t300 = extract<55:48>(v6917)
  t301 = extract<47:40>(v6917)
  t302 = extract<39:32>(v6917)
  t303 = extract<31:24>(v6917)
  t304 = extract<23:16>(v6917)
  t305 = extract<15:8>(v6917)
  t306 = extract<63:56>(v6446)
  t307 = extract<55:48>(v6446)
  t308 = extract<47:40>(v6446)
  t309 = extract<39:32>(v6446)
  t310 = extract<31:24>(v6446)
  t311 = extract<23:16>(v6446)
  t312 = extract<15:8>(v6446)
  t313 = extract<7:0>(v6676)
  t314 = zext<?>(v6968)
  t315 = (v6969 * 0xffffffff)
  t316 = (v6972 + 0x76a9c7a4)
  t317 = (v6977 + 0x8956385d)
  t318 = extract<63:56>(v7068)
  t319 = extract<55:48>(v7068)
  t320 = extract<47:40>(v7068)
  t321 = extract<39:32>(v7068)
  t322 = extract<31:24>(v7068)
  t323 = extract<23:16>(v7068)
  t324 = extract<15:8>(v7068)
  t325 = extract<63:56>(v7226)
  t326 = extract<55:48>(v7226)
  t327 = extract<47:40>(v7226)
  t328 = extract<39:32>(v7226)
  t329 = extract<31:24>(v7226)
  t330 = extract<23:16>(v7226)
  t331 = extract<15:8>(v7226)
  t332 = extract<63:56>(v7438)
  t333 = extract<55:48>(v7438)
  t334 = extract<47:40>(v7438)
  t335 = extract<39:32>(v7438)
  t336 = extract<31:24>(v7438)
  t337 = extract<23:16>(v7438)
  t338 = extract<15:8>(v7438)
  t339 = extract<63:56>(v7722)
  t340 = extract<55:48>(v7722)
  t341 = extract<47:40>(v7722)
  t342 = extract<39:32>(v7722)
  t343 = extract<31:24>(v7722)
  t344 = extract<23:16>(v7722)
  t345 = extract<15:8>(v7722)
  t346 = extract<63:56>(v7730)
  t347 = extract<55:48>(v7730)
  t348 = extract<47:40>(v7730)
  t349 = extract<39:32>(v7730)
  t350 = extract<31:24>(v7730)
  t351 = extract<23:16>(v7730)
  t352 = extract<15:8>(v7730)
  t353 = extract<63:56>(v7762)
  t354 = extract<55:48>(v7762)
  t355 = extract<47:40>(v7762)
  t356 = extract<39:32>(v7762)
  t357 = extract<31:24>(v7762)
  t358 = extract<23:16>(v7762)
  t359 = extract<15:8>(v7762)
  t360 = extract<7:0>(v7908)
  t361 = (0x2 * extract<7:0>(v7908))
  t362 = (0x3 * extract<7:0>(v7908))
  t363 = (0x4 * extract<7:0>(v7908))
  t364 = (0x5 * extract<7:0>(v7908))
  t365 = (0x6 * extract<7:0>(v7908))
  t366 = (0x7 * extract<7:0>(v7908))
  t367 = (0x8 * extract<7:0>(v7908))
  t368 = (0x9 * extract<7:0>(v7908))
  t369 = (0xa * extract<7:0>(v7908))
  t370 = (0xb * extract<7:0>(v7908))
  t371 = (0xc * extract<7:0>(v7908))
  t372 = (0xd * extract<7:0>(v7908))
  t373 = (0xe * extract<7:0>(v7908))
  t374 = (0xf * extract<7:0>(v7908))
  t375 = (0x10 * extract<7:0>(v7908))
  t376 = (0x11 * extract<7:0>(v7908))
  t377 = (0x12 * extract<7:0>(v7908))
  t378 = (0x13 * extract<7:0>(v7908))
  t379 = (0x14 * extract<7:0>(v7908))
  t380 = (0x15 * extract<7:0>(v7908))
  t381 = (0x16 * extract<7:0>(v7908))
  t382 = (0x17 * extract<7:0>(v7908))
  t383 = (0x18 * extract<7:0>(v7908))
  t384 = (0x19 * extract<7:0>(v7908))
  t385 = (0x1a * extract<7:0>(v7908))
  t386 = (0x1b * extract<7:0>(v7908))
  t387 = (0x1c * extract<7:0>(v7908))
  t388 = (0x1d * extract<7:0>(v7908))
  t389 = (0x1e * extract<7:0>(v7908))
  t390 = (0x1f * extract<7:0>(v7908))
  t391 = (0x20 * extract<7:0>(v7908))
  t392 = (0x21 * extract<7:0>(v7908))
  t393 = (0x22 * extract<7:0>(v7908))
  t394 = (0x23 * extract<7:0>(v7908))
  t395 = (0x24 * extract<7:0>(v7908))
  t396 = (0x25 * extract<7:0>(v7908))
  t397 = (0x26 * extract<7:0>(v7908))
  t398 = (0x27 * extract<7:0>(v7908))
  t399 = (0x28 * extract<7:0>(v7908))
  t400 = (0x29 * extract<7:0>(v7908))
  t401 = (0x2a * extract<7:0>(v7908))
  t402 = (0x2b * extract<7:0>(v7908))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b5a92b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d01e01: mov rbp, rsp
    rbp = v2770;

    // 0x140d01e0b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140d01e16: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140d01e22: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140d01e4b: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x140d01e85: mov rcx, rsi
    rcx = v2897;

    // 0x140d01e88: or rcx, r10
    rcx = v2846;

    // 0x140d01ebe: sub rdx, r11
    rdx = t1;

    // 0x140d01ec5: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140d01ed7: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x140d01ee0: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140d01eec: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140d01ef4: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x140d01efc: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140d01f0b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140d01f17: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x140d01f26: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140d01f35: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140d01f41: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140d01f50: lea rdi, [r8 + r11]
    rdi = t2;

    // 0x140d01f6c: mov rdi, rax
    rdi = v2940;

    // 0x140d01f89: add rdx, r8
    rdx = v3167;

    // 0x140d01fcf: mov rdi, r13
    rdi = v3029;

    // 0x140d01fd2: mov rdx, r13
    rdx = v3029;

    // 0x140d01fef: imul rcx, rsi
    rcx = v3273;

    // 0x140d02010: mov rax, r9
    rax = v3031;

    // 0x140d02020: imul rdi, r15
    rdi = v3333;

    // 0x140d02024: mov rax, r14
    rax = v3003;

    // 0x140d02027: sub rax, rcx
    rax = t3;

    // 0x140d0202d: sub rax, rdi
    rax = t4;

    // 0x140d02062: imul r8, rsi
    r8 = v3405;

    // 0x140d02086: imul rcx, r15
    rcx = v3444;

    // 0x140d020bc: add r8, rdi
    r8 = v3510;

    // 0x140d020f0: imul rax, rsi
    rax = v3580;

    // 0x140d02114: imul rdi, r15
    rdi = v3619;

    // 0x140d0211b: mov rcx, r13
    rcx = v3375;

    // 0x140d02145: add rcx, r8
    rcx = v3677;

    // 0x140d02159: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3046;

    // 0x140d0215d: mov rdi, rdx
    rdi = v3710;

    // 0x140d02160: xor rdi, rax
    rdi = v3708;

    // 0x140d02167: mov rcx, rdi
    rcx = v3721;

    // 0x140d0216e: mov r11, rdi
    r11 = v3721;

    // 0x140d02178: mov r9, rdx
    r9 = v3710;

    // 0x140d02185: xor r9, r10
    r9 = v3752;

    // 0x140d0218c: mov rcx, r9
    rcx = v3761;

    // 0x140d02193: mov r8, r9
    r8 = v3761;

    // 0x140d021ab: mov rdi, rdx
    rdi = v3710;

    // 0x140d021b8: xor rdi, r9
    rdi = v3814;

    // 0x140d021bf: mov rcx, rdi
    rcx = v3823;

    // 0x140d021c6: mov rax, rdi
    rax = v3823;

    // 0x140d021da: mov rdi, rdx
    rdi = v3710;

    // 0x140d021e7: xor rdi, r9
    rdi = v3872;

    // 0x140d021ee: mov rcx, rdi
    rcx = v3881;

    // 0x140d021f5: mov r10, rdi
    r10 = v3881;

    // 0x140d02243: mov r9, rdx
    r9 = v3710;

    // 0x140d02250: xor r9, r10
    r9 = v3992;

    // 0x140d02257: mov rcx, r9
    rcx = v4001;

    // 0x140d0225e: mov r11, r9
    r11 = v4001;

    // 0x140d02265: shr r11, cl
    r11 = v4016;

    // 0x140d02286: mov r11, r8
    r11 = v4065;

    // 0x140d02289: mov r9, rdx
    r9 = v3710;

    // 0x140d02296: xor r9, r10
    r9 = v4071;

    // 0x140d0229d: mov rcx, r9
    rcx = v4080;

    // 0x140d022a4: mov r8, r9
    r8 = v4080;

    // 0x140d022b1: mov rax, r11
    rax = v4109;

    // 0x140d022bf: mov r9, rdx
    r9 = v3710;

    // 0x140d022cc: xor r9, r10
    r9 = v4142;

    // 0x140d022d3: mov rcx, r9
    rcx = v4151;

    // 0x140d022da: mov rdi, r9
    rdi = v4151;

    // 0x140d022ee: mov r9, rdx
    r9 = v3710;

    // 0x140d022fb: xor r9, r10
    r9 = v4200;

    // 0x140d02302: mov rcx, r9
    rcx = v4209;

    // 0x140d02309: mov r11, r9
    r11 = v4209;

    // 0x140d0233b: mov r15, rbx
    r15 = v2818;

    // 0x140d02361: sub r10, r14
    r10 = v4324;

    // 0x140d02364: imul r10, r9
    r10 = v4326;

    // 0x140d0236e: mov rdi, rdx
    rdi = v3710;

    // 0x140d02371: mov rax, rdx
    rax = v3710;

    // 0x140d0237e: xor rdi, r9
    rdi = v4351;

    // 0x140d02385: mov rcx, rdi
    rcx = v4360;

    // 0x140d0238c: mov r11, rdi
    r11 = v4360;

    // 0x140d023be: mov rsi, rdx
    rsi = v4430;

    // 0x140d023c5: mov rdx, rax
    rdx = v4349;

    // 0x140d023d2: xor rdx, rdi
    rdx = v4452;

    // 0x140d023d9: mov rcx, rdx
    rcx = v4461;

    // 0x140d023e0: mov rax, rdx
    rax = v4461;

    // 0x140d023fb: add r10, r14
    r10 = v4334;

    // 0x140d0241c: mov rdi, r13
    rdi = v3375;

    // 0x140d0241f: xor rdi, rax
    rdi = v4549;

    // 0x140d02426: mov rcx, rdi
    rcx = v4560;

    // 0x140d0242d: mov r8, rdi
    r8 = v4560;

    // 0x140d02437: add rdx, r10
    rdx = v4519;

    // 0x140d0244b: mov rdi, r13
    rdi = v3375;

    // 0x140d0244e: xor rdi, rax
    rdi = v4608;

    // 0x140d02455: mov rcx, rdi
    rcx = v4619;

    // 0x140d0245c: mov r9, rdi
    r9 = v4619;

    // 0x140d0247d: mov r10, rax
    r10 = v4668;

    // 0x140d02491: mov rdi, r13
    rdi = v3375;

    // 0x140d02494: xor rdi, rax
    rdi = v4688;

    // 0x140d0249b: mov rcx, rdi
    rcx = v4699;

    // 0x140d024a2: mov r9, rdi
    r9 = v4699;

    // 0x140d024cd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2878;

    // 0x140d024e8: imul rax, rcx
    rax = v4779;

    // 0x140d024ec: mov rcx, r10
    rcx = v4675;

    // 0x140d02502: mov rdi, r13
    rdi = v3375;

    // 0x140d02505: xor rdi, rsi
    rdi = v4822;

    // 0x140d0250c: mov rcx, rdi
    rcx = v4833;

    // 0x140d02513: mov r9, rdi
    r9 = v4833;

    // 0x140d02559: mov rdi, r13
    rdi = v3375;

    // 0x140d0255c: xor rdi, rsi
    rdi = v4924;

    // 0x140d02563: mov rcx, rdi
    rcx = v4935;

    // 0x140d0256a: mov r9, rdi
    r9 = v4935;

    // 0x140d02585: mov rcx, r9
    rcx = v4975;

    // 0x140d025a5: mov r9, r13
    r9 = v3375;

    // 0x140d025a8: xor r9, rdi
    r9 = v5021;

    // 0x140d025af: mov rcx, r9
    rcx = v5032;

    // 0x140d025b6: mov r8, r9
    r8 = v5032;

    // 0x140d025ca: mov rbx, r13
    rbx = v3375;

    // 0x140d025cd: xor rbx, r11
    rbx = v5061;

    // 0x140d025d4: mov rcx, rbx
    rcx = v5072;

    // 0x140d025db: mov r10, rbx
    r10 = v5072;

    // 0x140d0260d: mov r9, r13
    r9 = v3375;

    // 0x140d02610: mov r14, r13
    r14 = v3375;

    // 0x140d02613: xor r9, r8
    r9 = v5139;

    // 0x140d0261a: mov rcx, r9
    rcx = v5152;

    // 0x140d02621: mov r11, r9
    r11 = v5152;

    // 0x140d02628: shr r11, cl
    r11 = v5167;

    // 0x140d02646: mov r8, qword ptr [rbp - 0x30]
    r8 = v2818;

    // 0x140d0264d: mov r8, qword ptr [rbp - 0x40]
    r8 = v2846;

    // 0x140d02658: lea r15, [rax + rsi]
    r15 = v4800;

    // 0x140d02674: mov r13, r11
    r13 = v5256;

    // 0x140d02692: mov r11, r14
    r11 = v5143;

    // 0x140d02695: mov r12, r14
    r12 = v5143;

    // 0x140d0269f: xor r11, r8
    r11 = v5291;

    // 0x140d026a6: mov rcx, r11
    rcx = v5315;

    // 0x140d026ad: mov rbx, r11
    rbx = v5315;

    // 0x140d026d5: mov r14, r8
    r14 = v5379;

    // 0x140d026e2: mov r11, r12
    r11 = v5295;

    // 0x140d026e5: xor r11, r8
    r11 = v5383;

    // 0x140d026ec: mov rcx, r11
    rcx = v5394;

    // 0x140d026f3: mov rbx, r11
    rbx = v5394;

    // 0x140d02714: sub rbx, rsi
    rbx = v5458;

    // 0x140d02717: sub rbx, r9
    rbx = v5466;

    // 0x140d0272e: add r15, r9
    r15 = v5492;

    // 0x140d02735: mov r9, r14
    r9 = v5425;

    // 0x140d0273c: add r15, rax
    r15 = v5500;

    // 0x140d02746: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3003;

    // 0x140d0274a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2805;

    // 0x140d02751: sub r10, rdi
    r10 = t5;

    // 0x140d02754: mov rax, qword ptr [rbp - 0x78]
    rax = v4109;

    // 0x140d0275c: add rdi, rax
    rdi = v5544;

    // 0x140d0275f: mov r14, qword ptr [rbp - 0x38]
    r14 = v2990;

    // 0x140d02763: sub r14, rdi
    r14 = t6;

    // 0x140d02766: imul r14, qword ptr [rbp - 0x88]
    r14 = v5572;

    // 0x140d0276e: add rax, r14
    rax = v5580;

    // 0x140d02771: sub r10, rax
    r10 = t7;

    // 0x140d02774: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2818;

    // 0x140d02780: mov r12, qword ptr [rbp - 0x48]
    r12 = v3185;

    // 0x140d02784: mov rax, r12
    rax = v5619;

    // 0x140d0278a: mov rcx, r10
    rcx = v5592;

    // 0x140d02792: sub rax, rdi
    rax = t8;

    // 0x140d02795: sub rax, r14
    rax = t9;

    // 0x140d02798: sub rax, rcx
    rax = v5644;

    // 0x140d0279b: mov r8, qword ptr [rbp - 0x70]
    r8 = v4787;

    // 0x140d0279f: imul rax, r8
    rax = v5652;

    // 0x140d027b0: mov r11, rsi
    r11 = v5600;

    // 0x140d027b3: sub rdx, rdi
    rdx = t10;

    // 0x140d027b6: sub rdx, r14
    rdx = t11;

    // 0x140d027b9: sub rdx, rcx
    rdx = v5685;

    // 0x140d027bc: add rcx, rax
    rcx = v5662;

    // 0x140d027bf: sub rdx, rax
    rdx = t12;

    // 0x140d027c2: mov rax, r10
    rax = v5592;

    // 0x140d027c5: sub rax, rcx
    rax = t13;

    // 0x140d027c8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4906;

    // 0x140d027d0: sub rdx, rax
    rdx = v5709;

    // 0x140d027d3: mov r10, rax
    r10 = v5729;

    // 0x140d027e0: add rax, rdx
    rax = t14;

    // 0x140d027e3: add r14, rdi
    r14 = t15;

    // 0x140d027e6: add r14, rcx
    r14 = t16;

    // 0x140d027e9: add r14, r10
    r14 = v5761;

    // 0x140d027ec: or r9, r13
    r9 = v5262;

    // 0x140d027f7: add r14, rax
    r14 = v5769;

    // 0x140d027fa: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2977;

    // 0x140d027fe: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3085;

    // 0x140d02802: sub rdx, rcx
    rdx = t17;

    // 0x140d02805: or rsi, r8
    rsi = v5660;

    // 0x140d0280c: imul rdx, rsi
    rdx = v5811;

    // 0x140d0281d: sub rax, rcx
    rax = t18;

    // 0x140d02820: add rcx, rdx
    rcx = t19;

    // 0x140d02823: sub rax, rdx
    rax = t20;

    // 0x140d02830: add rdx, rax
    rdx = t21;

    // 0x140d02837: add rdx, rcx
    rdx = v5858;

    // 0x140d02841: mov r11, qword ptr [rbp - 0x28]
    r11 = v3016;

    // 0x140d02845: or eax, r11d
    rax = t22;

    // 0x140d02848: lea r10d, [r12 + r11]
    r10 = t23;

    // 0x140d0284c: mov r8d, r10d
    r8 = t23;

    // 0x140d02857: mov eax, r11d
    rax = t24;

    // 0x140d0285a: and eax, edx
    rax = t25;

    // 0x140d0285c: and r8d, edx
    r8 = t26;

    // 0x140d02862: mov rcx, r11
    rcx = v5909;

    // 0x140d02865: shr rcx, 0x19
    rcx = t27;

    // 0x140d02869: mov r15d, ecx
    r15 = t28;

    // 0x140d0286c: and r15d, edx
    r15 = t29;

    // 0x140d0286f: mov rdi, r12
    rdi = v5619;

    // 0x140d02876: lea r13d, [rdi + rcx]
    r13 = t30;

    // 0x140d0287a: or ecx, edi
    rcx = t31;

    // 0x140d0288b: seta bl
    rbx = t32;

    // 0x140d0288e: add r13d, r9d
    r13 = t30;

    // 0x140d02891: mov esi, r13d
    rsi = t30;

    // 0x140d02894: and esi, edx
    rsi = t33;

    // 0x140d02899: sub r13d, ebx
    r13 = t34;

    // 0x140d0289c: and edx, r13d
    rdx = t35;

    // 0x140d0289f: shl r13, 0x19
    r13 = t36;

    // 0x140d028a3: or r10, r13
    r10 = v6077;

    // 0x140d028a6: mov r13, r11
    r13 = v5909;

    // 0x140d028a9: shr r13, 0x32
    r13 = t37;

    // 0x140d028b4: or r8d, r13d
    r8 = t38;

    // 0x140d028d9: seta al
    rax = t39;

    // 0x140d028dc: add ecx, ebx
    rcx = t40;

    // 0x140d028de: neg ecx
    rcx = t41;

    // 0x140d028e8: sete dl
    rdx = t42;

    // 0x140d028eb: and edx, ebx
    rdx = t43;

    // 0x140d028ed: or edx, eax
    rdx = t44;

    // 0x140d028ef: add edx, r8d
    rdx = t45;

    // 0x140d028f2: mov rax, r12
    rax = v6100;

    // 0x140d028f5: add eax, r13d
    rax = t46;

    // 0x140d028f8: add eax, r15d
    rax = t46;

    // 0x140d028fb: sub eax, edx
    rax = t47;

    // 0x140d028fd: mov rcx, rax
    rcx = v6268;

    // 0x140d0290a: and rax, r10
    rax = t48;

    // 0x140d0290d: shl rcx, 0x32
    rcx = t49;

    // 0x140d02911: or rax, rcx
    rax = t50;

    // 0x140d0291a: mov rbx, rdx
    rbx = v6301;

    // 0x140d02924: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2897;

    // 0x140d02928: or rcx, rsi
    rcx = v6325;

    // 0x140d0292b: or rcx, qword ptr [rbp - 0x10]
    rcx = v4906;

    // 0x140d0292f: mov r10, qword ptr [rbp - 0x18]
    r10 = v5777;

    // 0x140d02933: or rcx, r10
    rcx = v6341;

    // 0x140d02936: mov rdx, r11
    rdx = v5909;

    // 0x140d02939: sub rdx, rax
    rdx = t51;

    // 0x140d02940: add rdx, rax
    rdx = v6294;

    // 0x140d02947: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3033;

    // 0x140d0294e: sub rax, rdx
    rax = t52;

    // 0x140d02951: imul rax, qword ptr [rbp - 0x20]
    rax = v6385;

    // 0x140d02960: mov r15, qword ptr [rbp - 0x30]
    r15 = v2818;

    // 0x140d02967: sub rcx, rdx
    rcx = t53;

    // 0x140d0296a: add rdx, rax
    rdx = t54;

    // 0x140d0296d: sub rcx, rax
    rcx = t55;

    // 0x140d0297a: add r11, rcx
    r11 = t56;

    // 0x140d02981: add r11, rdx
    r11 = v6416;

    // 0x140d02984: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4882;

    // 0x140d02992: mov r9, qword ptr [rbp - 0x38]
    r9 = v2990;

    // 0x140d0299a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3046;

    // 0x140d0299e: sub rdi, rax
    rdi = v6467;

    // 0x140d029a3: mov rdx, rsi
    rdx = v6325;

    // 0x140d029b9: or rcx, r10
    rcx = v6341;

    // 0x140d029c4: add rdi, rax
    rdi = v6465;

    // 0x140d029d1: mov rax, qword ptr [rbp - 0x100]
    rax = v3113;

    // 0x140d029d8: mov rsi, rax
    rsi = v6545;

    // 0x140d029db: xor rsi, rdx
    rsi = v6543;

    // 0x140d029e2: mov rcx, rsi
    rcx = v6556;

    // 0x140d029e9: mov rbx, rsi
    rbx = v6556;

    // 0x140d02a00: mov r8, rax
    r8 = v6545;

    // 0x140d02a03: xor r8, rsi
    r8 = v6592;

    // 0x140d02a0a: mov rcx, r8
    rcx = v6603;

    // 0x140d02a11: mov r10, r8
    r10 = v6603;

    // 0x140d02a3d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3059;

    // 0x140d02a44: shr ecx, 0x1f
    rcx = t57;

    // 0x140d02a5b: or sil, cl
    rsi = t58;

    // 0x140d02a68: mov r10, rax
    r10 = v6545;

    // 0x140d02a6b: xor r10, r8
    r10 = v6710;

    // 0x140d02a72: mov rcx, r10
    rcx = v6721;

    // 0x140d02a79: mov r13, r10
    r13 = v6721;

    // 0x140d02aa8: xor rax, r10
    rax = v6780;

    // 0x140d02aaf: mov rcx, rax
    rcx = v6789;

    // 0x140d02ab6: mov r13, rax
    r13 = v6789;

    // 0x140d02aca: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3533;

    // 0x140d02ad1: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3689;

    // 0x140d02afd: mov rax, qword ptr [rbp - 0xa0]
    rax = v5525;

    // 0x140d02b10: mov r13, qword ptr [rbp - 0x68]
    r13 = v2673;

    // 0x140d02b1c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5888;

    // 0x140d02b24: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6364;

    // 0x140d02b3d: setne cl
    rcx = t59;

    // 0x140d02b40: or cl, r8b
    rcx = t59;

    // 0x140d02b43: or cl, sil
    rcx = t60;

    // 0x140d02b46: movzx ecx, cl
    rcx = t61;

    // 0x140d02b49: imul ecx, edx
    rcx = t62;

    // 0x140d02b4c: add ecx, r9d
    rcx = t63;

    // 0x140d02b4f: add ecx, 0x8956385d
    rcx = t64;

    // 0x140d02b77: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2848;

    // 0x140d02b7e: sub rcx, rsi
    rcx = t65;

    // 0x140d02b81: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7024;

    // 0x140d02b86: mov rdx, rax
    rdx = v7014;

    // 0x140d02b89: sub rdx, rsi
    rdx = t66;

    // 0x140d02b8c: add rsi, rcx
    rsi = t67;

    // 0x140d02b8f: sub rdx, rcx
    rdx = t68;

    // 0x140d02b92: mov r12, qword ptr [rbp - 0x18]
    r12 = v5777;

    // 0x140d02b9a: add rdx, rsi
    rdx = v7046;

    // 0x140d02ba4: mov cl, byte ptr [rbp - 2]
    rcx = t69;

    // 0x140d02ba7: or cl, byte ptr [rbp - 0x48]
    rcx = t70;

    // 0x140d02bad: mov r11, qword ptr [rbp - 0x78]
    r11 = v4109;

    // 0x140d02bcc: add rdi, rsi
    rdi = v7113;

    // 0x140d02bcf: mov r14, qword ptr [rbp - 0x88]
    r14 = v4306;

    // 0x140d02bd6: imul rdi, r14
    rdi = v7115;

    // 0x140d02beb: mov r15, qword ptr [rbp - 0x80]
    r15 = v4430;

    // 0x140d02bf7: sub rsi, rcx
    rsi = v7129;

    // 0x140d02c07: mov r9, qword ptr [rbp - 0x70]
    r9 = v4787;

    // 0x140d02c0b: imul rcx, r9
    rcx = v7168;

    // 0x140d02c0f: or r9, r15
    r9 = v7176;

    // 0x140d02c12: or r9, rdx
    r9 = v7182;

    // 0x140d02c18: mov r10, qword ptr [rbp - 0x98]
    r10 = v3059;

    // 0x140d02c1f: sub r10, rdx
    r10 = v7198;

    // 0x140d02c22: or r9, qword ptr [rbp - 0x10]
    r9 = v7189;

    // 0x140d02c26: or r9, r12
    r9 = v7208;

    // 0x140d02c29: imul r9, r10
    r9 = v7200;

    // 0x140d02c2d: add r9, rdx
    r9 = v7222;

    // 0x140d02c37: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2921;

    // 0x140d02c3e: mov r10, qword ptr [rbp - 0x130]
    r10 = v3072;

    // 0x140d02c45: add rdx, r10
    rdx = t71;

    // 0x140d02c4d: add rdx, qword ptr [rbp - 0x128]
    rdx = v2944;

    // 0x140d02c76: xor r9, r10
    r9 = t72;

    // 0x140d02c79: mov r12, qword ptr [rbp - 0x138]
    r12 = v3098;

    // 0x140d02c80: sub r12, r9
    r12 = t73;

    // 0x140d02c83: mov rdx, r11
    rdx = v7098;

    // 0x140d02c8e: lea r10, [rdx + r9]
    r10 = v7299;

    // 0x140d02c92: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5143;

    // 0x140d02c99: sub r13, r10
    r13 = t74;

    // 0x140d02c9c: mov r11, r13
    r11 = v7330;

    // 0x140d02c9f: imul r11, r14
    r11 = v7338;

    // 0x140d02ca3: sub r12, rdx
    r12 = v7308;

    // 0x140d02ca6: sub r12, r11
    r12 = t75;

    // 0x140d02cad: lea r14, [r11 + r12]
    r14 = v7340;

    // 0x140d02cb1: add r10, r14
    r10 = t76;

    // 0x140d02cb4: sub r13, r14
    r13 = t77;

    // 0x140d02cb7: imul r13, qword ptr [rbp - 0x20]
    r13 = v7374;

    // 0x140d02cbc: sub rax, r9
    rax = t78;

    // 0x140d02cbf: sub rax, rdx
    rax = v7386;

    // 0x140d02cc2: sub rax, r11
    rax = t79;

    // 0x140d02cc5: sub rax, r12
    rax = v7402;

    // 0x140d02cc8: add r10, r13
    r10 = t80;

    // 0x140d02ccb: sub rax, r13
    rax = t81;

    // 0x140d02cd3: add rax, r10
    rax = v7418;

    // 0x140d02cd6: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x140d02ce2: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3946;

    // 0x140d02ce9: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4501;

    // 0x140d02d04: add rax, rdx
    rax = v7459;

    // 0x140d02d07: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4975;

    // 0x140d02d32: mov rax, qword ptr [rbp - 0x10]
    rax = v4906;

    // 0x140d02d3a: add r9, rdx
    r9 = v7523;

    // 0x140d02d4f: sub rsi, r8
    rsi = v7556;

    // 0x140d02d67: sub rsi, rax
    rsi = v7576;

    // 0x140d02d6f: add rbx, qword ptr [rbp - 0x120]
    rbx = v3031;

    // 0x140d02d79: add rbx, qword ptr [rbp - 0x28]
    rbx = v7618;

    // 0x140d02d80: add rbx, r8
    rbx = v7634;

    // 0x140d02d83: add rbx, rax
    rbx = v7642;

    // 0x140d02d86: add rbx, rsi
    rbx = v7650;

    // 0x140d02da1: pop rbp
    rbp = v2057;

    // 0x1403f3043: mov rsp, r12
    rsp = v7446;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5799;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6904;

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
    rsi = v6917;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6446;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6535;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7068;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7226;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7261;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7438;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7716;

    // 0x14014ff7b: mov rax, rcx
    rax = v7710;

    // 0x14014ff88: mov r10, rsi
    r10 = v7844;

    // 0x14014ff8b: imul r10, r8
    r10 = t82;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7852;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t83;

    // 0x14014ff96: mov rcx, r10
    rcx = v7852;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t84;

    // 0x14014ff9d: shr rbx, cl
    rbx = t85;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7766;

    // 0x14014ffa3: xor rbx, r10
    rbx = t86;

    // 0x14014ffa6: imul rbx, r8
    rbx = t87;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t88;

    // 0x14014ffad: shl rax, 0x30
    rax = t89;

    // 0x14014ffb1: or rax, r9
    rax = t90;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t91;

    // 0x14014ffc9: neg rcx
    rcx = t92;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t93;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t94;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t95;

    // 0x14014fff8: imul rdx, rbx
    rdx = t96;

    // 0x140150003: sub r9, rdx
    r9 = t97;

    // 0x140150006: mov rdx, rax
    rdx = v7908;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t98;
    *(uint8_t*)0x7fff001fee4e = t99;
    *(uint8_t*)0x7fff001fee4d = t100;
    *(uint8_t*)0x7fff001fee4c = t101;
    *(uint8_t*)0x7fff001fee4b = t102;
    *(uint8_t*)0x7fff001fee4a = t103;
    *(uint8_t*)0x7fff001fee49 = t104;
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
    *(uint8_t*)0x7fff001fee77 = t105;
    *(uint8_t*)0x7fff001fee76 = t106;
    *(uint8_t*)0x7fff001fee75 = t107;
    *(uint8_t*)0x7fff001fee74 = t108;
    *(uint8_t*)0x7fff001fee73 = t109;
    *(uint8_t*)0x7fff001fee72 = t110;
    *(uint8_t*)0x7fff001fee71 = t111;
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
    *(uint8_t*)0x7fff001fee97 = t112;
    *(uint8_t*)0x7fff001fee96 = t113;
    *(uint8_t*)0x7fff001fee95 = t114;
    *(uint8_t*)0x7fff001fee94 = t115;
    *(uint8_t*)0x7fff001fee93 = t116;
    *(uint8_t*)0x7fff001fee92 = t117;
    *(uint8_t*)0x7fff001fee91 = t118;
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
    *(uint8_t*)0x7fff001feecf = t119;
    *(uint8_t*)0x7fff001feece = t120;
    *(uint8_t*)0x7fff001feecd = t121;
    *(uint8_t*)0x7fff001feecc = t122;
    *(uint8_t*)0x7fff001feecb = t123;
    *(uint8_t*)0x7fff001feeca = t124;
    *(uint8_t*)0x7fff001feec9 = t125;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t126;
    *(uint8_t*)0x7fff001fee26 = t127;
    *(uint8_t*)0x7fff001fee25 = t128;
    *(uint8_t*)0x7fff001fee24 = t129;
    *(uint8_t*)0x7fff001fee23 = t130;
    *(uint8_t*)0x7fff001fee22 = t131;
    *(uint8_t*)0x7fff001fee21 = t132;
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
    *(uint8_t*)0x7fff001fef2f = t133;
    *(uint8_t*)0x7fff001fef2e = t134;
    *(uint8_t*)0x7fff001fef2d = t135;
    *(uint8_t*)0x7fff001fef2c = t136;
    *(uint8_t*)0x7fff001fef2b = t137;
    *(uint8_t*)0x7fff001fef2a = t138;
    *(uint8_t*)0x7fff001fef29 = t139;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t140;
    *(uint8_t*)0x7fff001fef3e = t141;
    *(uint8_t*)0x7fff001fef3d = t142;
    *(uint8_t*)0x7fff001fef3c = t143;
    *(uint8_t*)0x7fff001fef3b = t144;
    *(uint8_t*)0x7fff001fef3a = t145;
    *(uint8_t*)0x7fff001fef39 = t146;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t147;
    *(uint8_t*)0x7fff001fef46 = t148;
    *(uint8_t*)0x7fff001fef45 = t149;
    *(uint8_t*)0x7fff001fef44 = t150;
    *(uint8_t*)0x7fff001fef43 = t151;
    *(uint8_t*)0x7fff001fef42 = t152;
    *(uint8_t*)0x7fff001fef41 = t153;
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
    *(uint8_t*)0x7fff001fef67 = t154;
    *(uint8_t*)0x7fff001fef66 = t155;
    *(uint8_t*)0x7fff001fef65 = t156;
    *(uint8_t*)0x7fff001fef64 = t157;
    *(uint8_t*)0x7fff001fef63 = t158;
    *(uint8_t*)0x7fff001fef62 = t159;
    *(uint8_t*)0x7fff001fef61 = t160;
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
    *(uint8_t*)0x7fff001fef97 = t161;
    *(uint8_t*)0x7fff001fef96 = t162;
    *(uint8_t*)0x7fff001fef95 = t163;
    *(uint8_t*)0x7fff001fef94 = t164;
    *(uint8_t*)0x7fff001fef93 = t165;
    *(uint8_t*)0x7fff001fef92 = t166;
    *(uint8_t*)0x7fff001fef91 = t167;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t168;
    *(uint8_t*)0x7fff001fef9e = t169;
    *(uint8_t*)0x7fff001fef9d = t170;
    *(uint8_t*)0x7fff001fef9c = t171;
    *(uint8_t*)0x7fff001fef9b = t172;
    *(uint8_t*)0x7fff001fef9a = t173;
    *(uint8_t*)0x7fff001fef99 = t174;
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
    *(uint8_t*)0x7fff001fefb7 = t175;
    *(uint8_t*)0x7fff001fefb6 = t176;
    *(uint8_t*)0x7fff001fefb5 = t177;
    *(uint8_t*)0x7fff001fefb4 = t178;
    *(uint8_t*)0x7fff001fefb3 = t179;
    *(uint8_t*)0x7fff001fefb2 = t180;
    *(uint8_t*)0x7fff001fefb1 = t181;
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

    // 0x14043d79f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b5a93c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b5a94d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d01e00: push rbp
    *(uint8_t*)0x7fff001fee37 = t154;
    *(uint8_t*)0x7fff001fee36 = t155;
    *(uint8_t*)0x7fff001fee35 = t156;
    *(uint8_t*)0x7fff001fee34 = t157;
    *(uint8_t*)0x7fff001fee33 = t158;
    *(uint8_t*)0x7fff001fee32 = t159;
    *(uint8_t*)0x7fff001fee31 = t160;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d01e0f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xad;
    *(uint8_t*)0x7fff001feda6 = 0x68;
    *(uint8_t*)0x7fff001feda5 = 0x19;
    *(uint8_t*)0x7fff001feda4 = 0x7a;
    *(uint8_t*)0x7fff001feda3 = 0x5e;
    *(uint8_t*)0x7fff001feda2 = 0x47;
    *(uint8_t*)0x7fff001feda1 = 0x33;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140d01e1b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t182;
    *(uint8_t*)0x7fff001fed76 = t183;
    *(uint8_t*)0x7fff001fed75 = t184;
    *(uint8_t*)0x7fff001fed74 = t185;
    *(uint8_t*)0x7fff001fed73 = t186;
    *(uint8_t*)0x7fff001fed72 = t187;
    *(uint8_t*)0x7fff001fed71 = t188;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x140d01e44: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf7f2415fff7dd28a;

    // 0x140d01e53: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t189;
    *(uint8_t*)0x7fff001fed1e = t190;
    *(uint8_t*)0x7fff001fed1d = t191;
    *(uint8_t*)0x7fff001fed1c = t192;
    *(uint8_t*)0x7fff001fed1b = t193;
    *(uint8_t*)0x7fff001fed1a = t194;
    *(uint8_t*)0x7fff001fed19 = t195;
    *(uint64_t*)0x7fff001fed18 = v2848;

    // 0x140d01e67: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4eaba6fb4a266ee2;

    // 0x140d01e7a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4eaba6fb4a266ee1;

    // 0x140d01e81: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2897;

    // 0x140d01e98: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xff;
    *(uint8_t*)0x7fff001fecf6 = 0xff;
    *(uint8_t*)0x7fff001fecf5 = 0xff;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0xff;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v2921;

    // 0x140d01eb3: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2944;

    // 0x140d01eca: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t196;
    *(uint8_t*)0x7fff001fede6 = t197;
    *(uint8_t*)0x7fff001fede5 = t198;
    *(uint8_t*)0x7fff001fede4 = t199;
    *(uint8_t*)0x7fff001fede3 = t200;
    *(uint8_t*)0x7fff001fede2 = t201;
    *(uint8_t*)0x7fff001fede1 = t202;
    *(uint64_t*)0x7fff001fede0 = v2977;

    // 0x140d01ed3: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2990;

    // 0x140d01edc: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t203;
    *(uint8_t*)0x7fff001fee1e = t204;
    *(uint8_t*)0x7fff001fee1d = t205;
    *(uint8_t*)0x7fff001fee1c = t206;
    *(uint8_t*)0x7fff001fee1b = t207;
    *(uint8_t*)0x7fff001fee1a = t208;
    *(uint8_t*)0x7fff001fee19 = t209;
    *(uint64_t*)0x7fff001fee18 = v3003;

    // 0x140d01ee8: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t210;
    *(uint8_t*)0x7fff001fee0e = t211;
    *(uint8_t*)0x7fff001fee0d = t212;
    *(uint8_t*)0x7fff001fee0c = t213;
    *(uint8_t*)0x7fff001fee0b = t214;
    *(uint8_t*)0x7fff001fee0a = t215;
    *(uint8_t*)0x7fff001fee09 = t216;
    *(uint64_t*)0x7fff001fee08 = v3016;

    // 0x140d01f04: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t217;
    *(uint8_t*)0x7fff001fed46 = t218;
    *(uint8_t*)0x7fff001fed45 = t219;
    *(uint8_t*)0x7fff001fed44 = t220;
    *(uint8_t*)0x7fff001fed43 = t221;
    *(uint8_t*)0x7fff001fed42 = t222;
    *(uint8_t*)0x7fff001fed41 = t223;
    *(uint64_t*)0x7fff001fed40 = v3033;

    // 0x140d01f13: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3046;

    // 0x140d01f1f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t224;
    *(uint8_t*)0x7fff001fed9e = t225;
    *(uint8_t*)0x7fff001fed9d = t226;
    *(uint8_t*)0x7fff001fed9c = t227;
    *(uint8_t*)0x7fff001fed9b = t228;
    *(uint8_t*)0x7fff001fed9a = t229;
    *(uint8_t*)0x7fff001fed99 = t230;
    *(uint64_t*)0x7fff001fed98 = v3059;

    // 0x140d01f2e: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t231;
    *(uint8_t*)0x7fff001fed06 = t232;
    *(uint8_t*)0x7fff001fed05 = t233;
    *(uint8_t*)0x7fff001fed04 = t234;
    *(uint8_t*)0x7fff001fed03 = t235;
    *(uint8_t*)0x7fff001fed02 = t236;
    *(uint8_t*)0x7fff001fed01 = t237;
    *(uint64_t*)0x7fff001fed00 = v3072;

    // 0x140d01f3d: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t238;
    *(uint8_t*)0x7fff001fee16 = t239;
    *(uint8_t*)0x7fff001fee15 = t240;
    *(uint8_t*)0x7fff001fee14 = t241;
    *(uint8_t*)0x7fff001fee13 = t242;
    *(uint8_t*)0x7fff001fee12 = t243;
    *(uint8_t*)0x7fff001fee11 = t244;
    *(uint64_t*)0x7fff001fee10 = v3085;

    // 0x140d01f49: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t245;
    *(uint8_t*)0x7fff001fecfe = t246;
    *(uint8_t*)0x7fff001fecfd = t247;
    *(uint8_t*)0x7fff001fecfc = t248;
    *(uint8_t*)0x7fff001fecfb = t249;
    *(uint8_t*)0x7fff001fecfa = t250;
    *(uint8_t*)0x7fff001fecf9 = t251;
    *(uint64_t*)0x7fff001fecf8 = v3098;

    // 0x140d01f58: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3113;

    // 0x140d01f9a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3185;

    // 0x140d01fa8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7ca0cd27bfa35993;

    // 0x140d01fab: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140d01fbb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7ca0cd27bfa35994;

    // 0x140d01fd5: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v3029;

    // 0x140d02013: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3031;

    // 0x140d0208a: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x140d020b8: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x140d020bf: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x58;
    *(uint8_t*)0x7fff001fed3e = 0x2;
    *(uint8_t*)0x7fff001fed3d = 0xf0;
    *(uint8_t*)0x7fff001fed3c = 0x11;
    *(uint8_t*)0x7fff001fed3b = 0xf3;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0xb8;
    *(uint64_t*)0x7fff001fed38 = v3533;

    // 0x140d02148: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v3689;

    // 0x140d02226: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xe8;
    *(uint8_t*)0x7fff001fed26 = 0x51;
    *(uint8_t*)0x7fff001fed25 = 0x25;
    *(uint8_t*)0x7fff001fed24 = 0xd2;
    *(uint8_t*)0x7fff001fed23 = 0xf0;
    *(uint8_t*)0x7fff001fed22 = 0x80;
    *(uint8_t*)0x7fff001fed21 = 0x57;
    *(uint64_t*)0x7fff001fed20 = v3946;

    // 0x140d0227f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb7e8d04bc5dd1fa;

    // 0x140d022b4: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4109;

    // 0x140d02343: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xf8;

    // 0x140d02349: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0xab;
    *(uint8_t*)0x7fff001fee06 = 0xae;
    *(uint8_t*)0x7fff001fee05 = 0x68;
    *(uint8_t*)0x7fff001fee04 = 0xdd;
    *(uint8_t*)0x7fff001fee03 = 0x62;
    *(uint8_t*)0x7fff001fee02 = 0xe9;
    *(uint8_t*)0x7fff001fee01 = 0x48;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x140d02350: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4306;

    // 0x140d023ad: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2e42484b6fcf626a;

    // 0x140d023c1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4430;

    // 0x140d023f4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x64;
    *(uint8_t*)0x7fff001fed56 = 0xb3;
    *(uint8_t*)0x7fff001fed55 = 0x55;
    *(uint8_t*)0x7fff001fed54 = 0x3e;
    *(uint8_t*)0x7fff001fed53 = 0x9f;
    *(uint8_t*)0x7fff001fed52 = 0xd2;
    *(uint8_t*)0x7fff001fed51 = 0x45;
    *(uint64_t*)0x7fff001fed50 = v4501;

    // 0x140d02480: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x7e;
    *(uint8_t*)0x7fff001fed7e = 0x6c;
    *(uint8_t*)0x7fff001fed7d = 0x11;
    *(uint8_t*)0x7fff001fed7c = 0xec;
    *(uint8_t*)0x7fff001fed7b = 0x26;
    *(uint8_t*)0x7fff001fed7a = 0xe7;
    *(uint8_t*)0x7fff001fed79 = 0x2a;
    *(uint64_t*)0x7fff001fed78 = v4668;

    // 0x140d024c3: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x3f;
    *(uint8_t*)0x7fff001fed86 = 0x34;
    *(uint8_t*)0x7fff001fed85 = 0x44;
    *(uint8_t*)0x7fff001fed84 = 0x1c;
    *(uint8_t*)0x7fff001fed83 = 0x70;
    *(uint8_t*)0x7fff001fed82 = 0x98;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint64_t*)0x7fff001fed80 = v4748;

    // 0x140d024e4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4787;

    // 0x140d02534: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xf4;
    *(uint8_t*)0x7fff001fed8e = 0xa;
    *(uint8_t*)0x7fff001fed8d = 0xaf;
    *(uint8_t*)0x7fff001fed8c = 0x86;
    *(uint8_t*)0x7fff001fed8b = 0xfa;
    *(uint8_t*)0x7fff001fed8a = 0x6c;
    *(uint8_t*)0x7fff001fed89 = 0xbb;
    *(uint64_t*)0x7fff001fed88 = v4882;

    // 0x140d0254b: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4906;

    // 0x140d0257e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xeb;
    *(uint8_t*)0x7fff001fed5e = 0x67;
    *(uint8_t*)0x7fff001fed5d = 0x86;
    *(uint8_t*)0x7fff001fed5c = 0xec;
    *(uint8_t*)0x7fff001fed5b = 0x5a;
    *(uint8_t*)0x7fff001fed5a = 0x57;
    *(uint8_t*)0x7fff001fed59 = 0xe7;
    *(uint64_t*)0x7fff001fed58 = v4975;

    // 0x140d02654: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x140d02677: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5256;

    // 0x140d02698: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5143;

    // 0x140d026ce: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2997936c8e1a30a2;

    // 0x140d02738: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5425;

    // 0x140d0273f: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0xdf;
    *(uint8_t*)0x7fff001fed96 = 0x6f;
    *(uint8_t*)0x7fff001fed95 = 0x7c;
    *(uint8_t*)0x7fff001fed94 = 0x18;
    *(uint8_t*)0x7fff001fed93 = 0x3;
    *(uint8_t*)0x7fff001fed92 = 0x7b;
    *(uint8_t*)0x7fff001fed91 = 0x4d;
    *(uint64_t*)0x7fff001fed90 = v5525;

    // 0x140d027f3: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5777;

    // 0x140d02808: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5819;

    // 0x140d0283a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t252;
    *(uint8_t*)0x7fff001fede6 = t253;
    *(uint8_t*)0x7fff001fede5 = t254;
    *(uint8_t*)0x7fff001fede4 = t255;
    *(uint8_t*)0x7fff001fede3 = t256;
    *(uint8_t*)0x7fff001fede2 = t257;
    *(uint8_t*)0x7fff001fede1 = t258;
    *(uint64_t*)0x7fff001fede0 = v5888;

    // 0x140d02845: or eax, r11d
    *(bytes<0>*)<sym> = t259;

    // 0x140d02848: lea r10d, [r12 + r11]
    *(bytes<0>*)<sym> = t259;

    // 0x140d02857: mov eax, r11d
    *(bytes<0>*)<sym> = t259;

    // 0x140d0285a: and eax, edx
    *(bytes<0>*)<sym> = t260;

    // 0x140d0285c: and r8d, edx
    *(bytes<0>*)<sym> = t261;

    // 0x140d02869: mov r15d, ecx
    *(bytes<0>*)<sym> = t262;

    // 0x140d0286c: and r15d, edx
    *(bytes<0>*)<sym> = t263;

    // 0x140d02876: lea r13d, [rdi + rcx]
    *(bytes<0>*)<sym> = t262;

    // 0x140d0287a: or ecx, edi
    *(bytes<0>*)<sym> = t262;

    // 0x140d0287f: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d02888: cmp r10d, r8d
    *(bytes<0>*)<sym> = t264;

    // 0x140d02894: and esi, edx
    *(bytes<0>*)<sym> = t265;

    // 0x140d02899: sub r13d, ebx
    *(bytes<0>*)<sym> = t266;

    // 0x140d0289c: and edx, r13d
    *(bytes<0>*)<sym> = t267;

    // 0x140d028b4: or r8d, r13d
    *(bytes<0>*)<sym> = t268;

    // 0x140d028b9: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d028c5: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d028d7: cmp edx, esi
    *(bytes<0>*)<sym> = t269;

    // 0x140d028dc: add ecx, ebx
    *(bytes<0>*)<sym> = t270;

    // 0x140d028de: neg ecx
    *(bytes<0>*)<sym> = t271;

    // 0x140d028e2: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t272;

    // 0x140d028eb: and edx, ebx
    *(bytes<0>*)<sym> = t273;

    // 0x140d028ed: or edx, eax
    *(bytes<0>*)<sym> = t274;

    // 0x140d028ef: add edx, r8d
    *(bytes<0>*)<sym> = t275;

    // 0x140d028f5: add eax, r13d
    *(bytes<0>*)<sym> = t268;

    // 0x140d028fb: sub eax, edx
    *(bytes<0>*)<sym> = t276;

    // 0x140d0291d: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6301;

    // 0x140d02943: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t277;
    *(uint8_t*)0x7fff001fee0e = t278;
    *(uint8_t*)0x7fff001fee0d = t279;
    *(uint8_t*)0x7fff001fee0c = t280;
    *(uint8_t*)0x7fff001fee0b = t281;
    *(uint8_t*)0x7fff001fee0a = t282;
    *(uint8_t*)0x7fff001fee09 = t283;
    *(uint64_t*)0x7fff001fee08 = v6364;

    // 0x140d029bc: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6513;

    // 0x140d02a44: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t284;

    // 0x140d02a54: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d02a97: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d02ad8: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6822;

    // 0x140d02af0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d02b0c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xe5;
    *(uint8_t*)0x7fff001fedfe = 0x60;
    *(uint8_t*)0x7fff001fedfd = 0x18;
    *(uint8_t*)0x7fff001fedfc = 0xc6;
    *(uint8_t*)0x7fff001fedfb = 0xfc;
    *(uint8_t*)0x7fff001fedfa = 0x52;
    *(uint8_t*)0x7fff001fedf9 = 0xa0;
    *(uint64_t*)0x7fff001fedf8 = v6867;

    // 0x140d02b14: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe5;
    *(uint8_t*)0x7fff001fee46 = 0x60;
    *(uint8_t*)0x7fff001fee45 = 0x18;
    *(uint8_t*)0x7fff001fee44 = 0xc6;
    *(uint8_t*)0x7fff001fee43 = 0xfc;
    *(uint8_t*)0x7fff001fee42 = 0x52;
    *(uint8_t*)0x7fff001fee41 = 0xa0;
    *(uint64_t*)0x7fff001fee40 = v6867;

    // 0x140d02b18: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
    *(uint64_t*)0x7fff001fee48 = v5799;

    // 0x140d02b20: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t292;
    *(uint8_t*)0x7fff001fee76 = t293;
    *(uint8_t*)0x7fff001fee75 = t294;
    *(uint8_t*)0x7fff001fee74 = t295;
    *(uint8_t*)0x7fff001fee73 = t296;
    *(uint8_t*)0x7fff001fee72 = t297;
    *(uint8_t*)0x7fff001fee71 = t298;
    *(uint64_t*)0x7fff001fee70 = v6904;

    // 0x140d02b28: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t299;
    *(uint8_t*)0x7fff001feece = t300;
    *(uint8_t*)0x7fff001feecd = t301;
    *(uint8_t*)0x7fff001feecc = t302;
    *(uint8_t*)0x7fff001feecb = t303;
    *(uint8_t*)0x7fff001feeca = t304;
    *(uint8_t*)0x7fff001feec9 = t305;
    *(uint64_t*)0x7fff001feec8 = v6917;

    // 0x140d02b2f: mov qword ptr [r13 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t306;
    *(uint8_t*)0x7fff001fef2e = t307;
    *(uint8_t*)0x7fff001fef2d = t308;
    *(uint8_t*)0x7fff001fef2c = t309;
    *(uint8_t*)0x7fff001fef2b = t310;
    *(uint8_t*)0x7fff001fef2a = t311;
    *(uint8_t*)0x7fff001fef29 = t312;
    *(uint64_t*)0x7fff001fef28 = v6446;

    // 0x140d02b36: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6535;

    // 0x140d02b46: movzx ecx, cl
    *(bytes<0>*)<sym> = t313;
    *(bytes<0>*)<sym> = t314;

    // 0x140d02b49: imul ecx, edx
    *(bytes<0>*)<sym> = t315;

    // 0x140d02b4c: add ecx, r9d
    *(bytes<0>*)<sym> = t316;

    // 0x140d02b4f: add ecx, 0x8956385d
    *(bytes<0>*)<sym> = t317;

    // 0x140d02b9d: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
    *(uint64_t*)0x7fff001fef40 = v7068;

    // 0x140d02bf3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7143;

    // 0x140d02c30: mov qword ptr [r13 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
    *(uint64_t*)0x7fff001fef60 = v7226;

    // 0x140d02c54: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7261;

    // 0x140d02cda: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t332;
    *(uint8_t*)0x7fff001fefb6 = t333;
    *(uint8_t*)0x7fff001fefb5 = t334;
    *(uint8_t*)0x7fff001fefb4 = t335;
    *(uint8_t*)0x7fff001fefb3 = t336;
    *(uint8_t*)0x7fff001fefb2 = t337;
    *(uint8_t*)0x7fff001fefb1 = t338;
    *(uint64_t*)0x7fff001fefb0 = v7438;

    // 0x140d02d3d: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v7537;

    // 0x1403f3046: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x30;
    *(uint64_t*)0x7fff001fee38 = 0x1403f304b;

    // 0x1403f3053: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x1403f3057;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t339;
    *(uint8_t*)0x7fff001feff6 = t340;
    *(uint8_t*)0x7fff001feff5 = t341;
    *(uint8_t*)0x7fff001feff4 = t342;
    *(uint8_t*)0x7fff001feff3 = t343;
    *(uint8_t*)0x7fff001feff2 = t344;
    *(uint8_t*)0x7fff001feff1 = t345;
    *(uint64_t*)0x7fff001feff0 = v7722;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t346;
    *(uint8_t*)0x7fff001fefee = t347;
    *(uint8_t*)0x7fff001fefed = t348;
    *(uint8_t*)0x7fff001fefec = t349;
    *(uint8_t*)0x7fff001fefeb = t350;
    *(uint8_t*)0x7fff001fefea = t351;
    *(uint8_t*)0x7fff001fefe9 = t352;
    *(uint64_t*)0x7fff001fefe8 = v7730;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t353;
    *(uint8_t*)0x7fff001fefe6 = t354;
    *(uint8_t*)0x7fff001fefe5 = t355;
    *(uint8_t*)0x7fff001fefe4 = t356;
    *(uint8_t*)0x7fff001fefe3 = t357;
    *(uint8_t*)0x7fff001fefe2 = t358;
    *(uint8_t*)0x7fff001fefe1 = t359;
    *(uint64_t*)0x7fff001fefe0 = v7762;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7760;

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
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;
```

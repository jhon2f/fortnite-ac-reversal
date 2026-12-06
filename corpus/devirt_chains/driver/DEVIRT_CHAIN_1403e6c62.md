# Devirtualized pseudocode — chain driver_1403e6c62

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e6c62` |
| seed | `0x213012c5100a395` |
| insns_emulated | `3488` |
| expected_insns | `851` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 839 |
| raw mem_writes | 6253 |
| stmts after lifting | 2100 |
| constant-only writes before fold | 1245 |
| constant-only writes after fold  | 1245 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 637 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.72 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259e8
```

## CSE common sub-expressions

```
    t1 = (v3204 - v2864)
    t2 = (v3217 - v2901)
    t3 = (v5481 - v5483)
    t4 = -(v5654)
    t5 = (v5702 & v5712)
    t6 = (v5691 >> 0x22)
    t7 = zext<?>(v5746)
    t8 = zext<?>(v5762)
    t9 = zext<?>(v5786)
   t10 = (v5787 << 0x22)
   t11 = (v5898 * v5900)
   t12 = (v5902 + v5908)
   t13 = (v5937 * v5900)
   t14 = (v5943 * v5900)
   t15 = (v5908 + v5900)
   t16 = (v5949 - v5924)
   t17 = (v5939 + v5908)
   t18 = (v5959 - v5924)
   t19 = (v5908 + v5945)
   t20 = (v5975 - v5924)
   t21 = (v5924 + v5891)
   t22 = (v5967 - v5999)
   t23 = (v5983 - v5999)
   t24 = (v5930 - v5991)
   t25 = (v6035 - v5999)
   t26 = (v6067 + v6059)
   t27 = (v5991 + v5999)
   t28 = (v6101 + v6093)
   t29 = -(v3204)
   t30 = zext<?>(v6154)
   t31 = (v6159 ^ v6157)
   t32 = (v6161 * v6157)
   t33 = (v6172 >> 0x3c)
   t34 = (v6181 >> 0x20)
   t35 = (v6183 >> (zext<64>(extract<7:0>(v6174)) & 0x3f))
   t36 = (v6190 ^ v6168)
   t37 = (v6201 * v6157)
   t38 = (v6214 ^ v6212)
   t39 = (v6216 * v6212)
   t40 = (v6227 >> 0x3c)
   t41 = (v6236 >> 0x20)
   t42 = (v6238 >> (zext<64>(extract<7:0>(v6229)) & 0x3f))
   t43 = (v6245 ^ v6223)
   t44 = (v6252 * v6212)
   t45 = (v6208 ^ v6259)
   t46 = (v6270 ^ v6263)
   t47 = (v6281 ^ v6279)
   t48 = (v6283 * v6279)
   t49 = (v6294 >> 0x3c)
   t50 = (v6303 >> 0x20)
   t51 = (v6305 >> (zext<64>(extract<7:0>(v6296)) & 0x3f))
   t52 = (v6312 ^ v6290)
   t53 = (v6319 * v6279)
   t54 = (v6326 ^ v6259)
   t55 = (v6337 ^ v6330)
   t56 = (v6155 ^ v6346)
   t57 = (v6348 * v6346)
   t58 = (v6359 >> 0x3c)
   t59 = (v6368 >> 0x20)
   t60 = (v6370 >> (zext<64>(extract<7:0>(v6361)) & 0x3f))
   t61 = (v6339 | v6272)
   t62 = (v6377 ^ v6355)
   t63 = (v6391 * v6346)
   t64 = (v6398 ^ v6259)
   t65 = (v6409 ^ v6402)
   t66 = (v6418 - v5802)
   t67 = (v6411 | v6384)
   t68 = concat(0x0, ((v6456 == 1) ? 0x1 : 0x0))
   t69 = (v6600 * v6593)
   t70 = (v6602 - v6606)
   t71 = (v6657 - v5802)
   t72 = (v6690 * v6692)
   t73 = (v6706 * v6692)
   t74 = (v6712 * v6692)
   t75 = (v6708 + v6720)
   t76 = (v6714 - v6720)
   t77 = (v7138 * v7136)
   t78 = (v7144 >> 0x20)
   t79 = (v7153 >> 0x3c)
   t80 = (v7146 >> (zext<64>(extract<7:0>(v7155)) & 0x3f))
   t81 = (v7162 ^ v7140)
   t82 = (v7171 * v7136)
   t83 = (v7178 ^ v7132)
   t84 = (v7203 * v7182)
   t85 = -(v7205)
   t86 = (v7221 * v7182)
   t87 = (v7227 ^ v7132)
   t88 = (v7229 ^ v7223)
   t89 = (v7243 * v7182)
   t90 = (v7249 - v7245)
   t91 = extract<63:56>(v2048)
   t92 = extract<55:48>(v2048)
   t93 = extract<47:40>(v2048)
   t94 = extract<39:32>(v2048)
   t95 = extract<31:24>(v2048)
   t96 = extract<23:16>(v2048)
   t97 = extract<15:8>(v2048)
   t98 = extract<63:56>(v2050)
   t99 = extract<55:48>(v2050)
  t100 = extract<47:40>(v2050)
  t101 = extract<39:32>(v2050)
  t102 = extract<31:24>(v2050)
  t103 = extract<23:16>(v2050)
  t104 = extract<15:8>(v2050)
  t105 = extract<63:56>(v2054)
  t106 = extract<55:48>(v2054)
  t107 = extract<47:40>(v2054)
  t108 = extract<39:32>(v2054)
  t109 = extract<31:24>(v2054)
  t110 = extract<23:16>(v2054)
  t111 = extract<15:8>(v2054)
  t112 = extract<63:56>(v2058)
  t113 = extract<55:48>(v2058)
  t114 = extract<47:40>(v2058)
  t115 = extract<39:32>(v2058)
  t116 = extract<31:24>(v2058)
  t117 = extract<23:16>(v2058)
  t118 = extract<15:8>(v2058)
  t119 = extract<63:56>(v2056)
  t120 = extract<55:48>(v2056)
  t121 = extract<47:40>(v2056)
  t122 = extract<39:32>(v2056)
  t123 = extract<31:24>(v2056)
  t124 = extract<23:16>(v2056)
  t125 = extract<15:8>(v2056)
  t126 = extract<63:56>(v2051)
  t127 = extract<55:48>(v2051)
  t128 = extract<47:40>(v2051)
  t129 = extract<39:32>(v2051)
  t130 = extract<31:24>(v2051)
  t131 = extract<23:16>(v2051)
  t132 = extract<15:8>(v2051)
  t133 = extract<63:56>(v2053)
  t134 = extract<55:48>(v2053)
  t135 = extract<47:40>(v2053)
  t136 = extract<39:32>(v2053)
  t137 = extract<31:24>(v2053)
  t138 = extract<23:16>(v2053)
  t139 = extract<15:8>(v2053)
  t140 = extract<63:56>(v2055)
  t141 = extract<55:48>(v2055)
  t142 = extract<47:40>(v2055)
  t143 = extract<39:32>(v2055)
  t144 = extract<31:24>(v2055)
  t145 = extract<23:16>(v2055)
  t146 = extract<15:8>(v2055)
  t147 = extract<63:56>(v2057)
  t148 = extract<55:48>(v2057)
  t149 = extract<47:40>(v2057)
  t150 = extract<39:32>(v2057)
  t151 = extract<31:24>(v2057)
  t152 = extract<23:16>(v2057)
  t153 = extract<15:8>(v2057)
  t154 = extract<63:56>(v2403)
  t155 = extract<55:48>(v2403)
  t156 = extract<47:40>(v2403)
  t157 = extract<39:32>(v2403)
  t158 = extract<31:24>(v2403)
  t159 = extract<23:16>(v2403)
  t160 = extract<15:8>(v2403)
  t161 = extract<63:56>(v2059)
  t162 = extract<55:48>(v2059)
  t163 = extract<47:40>(v2059)
  t164 = extract<39:32>(v2059)
  t165 = extract<31:24>(v2059)
  t166 = extract<23:16>(v2059)
  t167 = extract<15:8>(v2059)
  t168 = extract<63:56>(v2049)
  t169 = extract<55:48>(v2049)
  t170 = extract<47:40>(v2049)
  t171 = extract<39:32>(v2049)
  t172 = extract<31:24>(v2049)
  t173 = extract<23:16>(v2049)
  t174 = extract<15:8>(v2049)
  t175 = extract<63:56>(v3204)
  t176 = extract<55:48>(v3204)
  t177 = extract<47:40>(v3204)
  t178 = extract<39:32>(v3204)
  t179 = extract<31:24>(v3204)
  t180 = extract<23:16>(v3204)
  t181 = extract<15:8>(v3204)
  t182 = extract<63:56>(v3343)
  t183 = extract<55:48>(v3343)
  t184 = extract<47:40>(v3343)
  t185 = extract<39:32>(v3343)
  t186 = extract<31:24>(v3343)
  t187 = extract<23:16>(v3343)
  t188 = extract<15:8>(v3343)
  t189 = extract<63:56>(v3356)
  t190 = extract<55:48>(v3356)
  t191 = extract<47:40>(v3356)
  t192 = extract<39:32>(v3356)
  t193 = extract<31:24>(v3356)
  t194 = extract<23:16>(v3356)
  t195 = extract<15:8>(v3356)
  t196 = extract<63:56>(v3382)
  t197 = extract<55:48>(v3382)
  t198 = extract<47:40>(v3382)
  t199 = extract<39:32>(v3382)
  t200 = extract<31:24>(v3382)
  t201 = extract<23:16>(v3382)
  t202 = extract<15:8>(v3382)
  t203 = extract<63:56>(v3395)
  t204 = extract<55:48>(v3395)
  t205 = extract<47:40>(v3395)
  t206 = extract<39:32>(v3395)
  t207 = extract<31:24>(v3395)
  t208 = extract<23:16>(v3395)
  t209 = extract<15:8>(v3395)
  t210 = extract<63:56>(v3421)
  t211 = extract<55:48>(v3421)
  t212 = extract<47:40>(v3421)
  t213 = extract<39:32>(v3421)
  t214 = extract<31:24>(v3421)
  t215 = extract<23:16>(v3421)
  t216 = extract<15:8>(v3421)
  t217 = extract<63:56>(v3434)
  t218 = extract<55:48>(v3434)
  t219 = extract<47:40>(v3434)
  t220 = extract<39:32>(v3434)
  t221 = extract<31:24>(v3434)
  t222 = extract<23:16>(v3434)
  t223 = extract<15:8>(v3434)
  t224 = extract<63:56>(v3447)
  t225 = extract<55:48>(v3447)
  t226 = extract<47:40>(v3447)
  t227 = extract<39:32>(v3447)
  t228 = extract<31:24>(v3447)
  t229 = extract<23:16>(v3447)
  t230 = extract<15:8>(v3447)
  t231 = extract<63:56>(v3460)
  t232 = extract<55:48>(v3460)
  t233 = extract<47:40>(v3460)
  t234 = extract<39:32>(v3460)
  t235 = extract<31:24>(v3460)
  t236 = extract<23:16>(v3460)
  t237 = extract<15:8>(v3460)
  t238 = extract<63:56>(v3473)
  t239 = extract<55:48>(v3473)
  t240 = extract<47:40>(v3473)
  t241 = extract<39:32>(v3473)
  t242 = extract<31:24>(v3473)
  t243 = extract<23:16>(v3473)
  t244 = extract<15:8>(v3473)
  t245 = extract<63:56>(v3486)
  t246 = extract<55:48>(v3486)
  t247 = extract<47:40>(v3486)
  t248 = extract<39:32>(v3486)
  t249 = extract<31:24>(v3486)
  t250 = extract<23:16>(v3486)
  t251 = extract<15:8>(v3486)
  t252 = extract<63:56>(v5497)
  t253 = extract<55:48>(v5497)
  t254 = extract<47:40>(v5497)
  t255 = extract<39:32>(v5497)
  t256 = extract<31:24>(v5497)
  t257 = extract<23:16>(v5497)
  t258 = extract<15:8>(v5497)
  t259 = extract<63:56>(v5637)
  t260 = extract<55:48>(v5637)
  t261 = extract<47:40>(v5637)
  t262 = extract<39:32>(v5637)
  t263 = extract<31:24>(v5637)
  t264 = extract<23:16>(v5637)
  t265 = extract<15:8>(v5637)
  t266 = extract<63:56>(v5668)
  t267 = extract<55:48>(v5668)
  t268 = extract<47:40>(v5668)
  t269 = extract<39:32>(v5668)
  t270 = extract<31:24>(v5668)
  t271 = extract<23:16>(v5668)
  t272 = extract<15:8>(v5668)
  t273 = extract<31:0>(v5730)
  t274 = (extract<31:0>(v5730) + zext<?>(v5756))
  t275 = (v5762 - (v5746 + zext<?>(v5780)))
  t276 = extract<7:0>(v5945)
  t277 = zext<?>(v6153)
  t278 = extract<63:56>(v6486)
  t279 = extract<55:48>(v6486)
  t280 = extract<47:40>(v6486)
  t281 = extract<39:32>(v6486)
  t282 = extract<31:24>(v6486)
  t283 = extract<23:16>(v6486)
  t284 = extract<15:8>(v6486)
  t285 = extract<63:56>(v6510)
  t286 = extract<55:48>(v6510)
  t287 = extract<47:40>(v6510)
  t288 = extract<39:32>(v6510)
  t289 = extract<31:24>(v6510)
  t290 = extract<23:16>(v6510)
  t291 = extract<15:8>(v6510)
  t292 = extract<63:56>(v6523)
  t293 = extract<55:48>(v6523)
  t294 = extract<47:40>(v6523)
  t295 = extract<39:32>(v6523)
  t296 = extract<31:24>(v6523)
  t297 = extract<23:16>(v6523)
  t298 = extract<15:8>(v6523)
  t299 = extract<63:56>(v6442)
  t300 = extract<55:48>(v6442)
  t301 = extract<47:40>(v6442)
  t302 = extract<39:32>(v6442)
  t303 = extract<31:24>(v6442)
  t304 = extract<23:16>(v6442)
  t305 = extract<15:8>(v6442)
  t306 = extract<63:56>(v6115)
  t307 = extract<55:48>(v6115)
  t308 = extract<47:40>(v6115)
  t309 = extract<39:32>(v6115)
  t310 = extract<31:24>(v6115)
  t311 = extract<23:16>(v6115)
  t312 = extract<15:8>(v6115)
  t313 = extract<63:56>(v6139)
  t314 = extract<55:48>(v6139)
  t315 = extract<47:40>(v6139)
  t316 = extract<39:32>(v6139)
  t317 = extract<31:24>(v6139)
  t318 = extract<23:16>(v6139)
  t319 = extract<15:8>(v6139)
  t320 = extract<63:56>(v6638)
  t321 = extract<55:48>(v6638)
  t322 = extract<47:40>(v6638)
  t323 = extract<39:32>(v6638)
  t324 = extract<31:24>(v6638)
  t325 = extract<23:16>(v6638)
  t326 = extract<15:8>(v6638)
  t327 = extract<63:56>(v6671)
  t328 = extract<55:48>(v6671)
  t329 = extract<47:40>(v6671)
  t330 = extract<39:32>(v6671)
  t331 = extract<31:24>(v6671)
  t332 = extract<23:16>(v6671)
  t333 = extract<15:8>(v6671)
  t334 = extract<63:56>(v6744)
  t335 = extract<55:48>(v6744)
  t336 = extract<47:40>(v6744)
  t337 = extract<39:32>(v6744)
  t338 = extract<31:24>(v6744)
  t339 = extract<23:16>(v6744)
  t340 = extract<15:8>(v6744)
  t341 = extract<63:56>(v7010)
  t342 = extract<55:48>(v7010)
  t343 = extract<47:40>(v7010)
  t344 = extract<39:32>(v7010)
  t345 = extract<31:24>(v7010)
  t346 = extract<23:16>(v7010)
  t347 = extract<15:8>(v7010)
  t348 = extract<63:56>(v7018)
  t349 = extract<55:48>(v7018)
  t350 = extract<47:40>(v7018)
  t351 = extract<39:32>(v7018)
  t352 = extract<31:24>(v7018)
  t353 = extract<23:16>(v7018)
  t354 = extract<15:8>(v7018)
  t355 = extract<63:56>(v7050)
  t356 = extract<55:48>(v7050)
  t357 = extract<47:40>(v7050)
  t358 = extract<39:32>(v7050)
  t359 = extract<31:24>(v7050)
  t360 = extract<23:16>(v7050)
  t361 = extract<15:8>(v7050)
  t362 = extract<63:56>(v7048)
  t363 = extract<55:48>(v7048)
  t364 = extract<47:40>(v7048)
  t365 = extract<39:32>(v7048)
  t366 = extract<31:24>(v7048)
  t367 = extract<23:16>(v7048)
  t368 = extract<15:8>(v7048)
  t369 = extract<7:0>(v7196)
  t370 = (0x2 * extract<7:0>(v7196))
  t371 = (0x3 * extract<7:0>(v7196))
  t372 = (0x4 * extract<7:0>(v7196))
  t373 = (0x5 * extract<7:0>(v7196))
  t374 = (0x6 * extract<7:0>(v7196))
  t375 = (0x7 * extract<7:0>(v7196))
  t376 = (0x8 * extract<7:0>(v7196))
  t377 = (0x9 * extract<7:0>(v7196))
  t378 = (0xa * extract<7:0>(v7196))
  t379 = (0xb * extract<7:0>(v7196))
  t380 = (0xc * extract<7:0>(v7196))
  t381 = (0xd * extract<7:0>(v7196))
  t382 = (0xe * extract<7:0>(v7196))
  t383 = (0xf * extract<7:0>(v7196))
  t384 = (0x10 * extract<7:0>(v7196))
  t385 = (0x11 * extract<7:0>(v7196))
  t386 = (0x12 * extract<7:0>(v7196))
  t387 = (0x13 * extract<7:0>(v7196))
  t388 = (0x14 * extract<7:0>(v7196))
  t389 = (0x15 * extract<7:0>(v7196))
  t390 = (0x16 * extract<7:0>(v7196))
  t391 = (0x17 * extract<7:0>(v7196))
  t392 = (0x18 * extract<7:0>(v7196))
  t393 = (0x19 * extract<7:0>(v7196))
  t394 = (0x1a * extract<7:0>(v7196))
  t395 = (0x1b * extract<7:0>(v7196))
  t396 = (0x1c * extract<7:0>(v7196))
  t397 = (0x1d * extract<7:0>(v7196))
  t398 = (0x1e * extract<7:0>(v7196))
  t399 = (0x1f * extract<7:0>(v7196))
  t400 = (0x20 * extract<7:0>(v7196))
  t401 = (0x21 * extract<7:0>(v7196))
  t402 = (0x22 * extract<7:0>(v7196))
  t403 = (0x23 * extract<7:0>(v7196))
  t404 = (0x24 * extract<7:0>(v7196))
  t405 = (0x25 * extract<7:0>(v7196))
  t406 = (0x26 * extract<7:0>(v7196))
  t407 = (0x27 * extract<7:0>(v7196))
  t408 = (0x28 * extract<7:0>(v7196))
  t409 = (0x29 * extract<7:0>(v7196))
  t410 = (0x2a * extract<7:0>(v7196))
  t411 = (0x2b * extract<7:0>(v7196))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416af15a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bb92be: mov rbp, rsp
    rbp = v2770;

    // 0x141bb92c8: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141bb92d7: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141bb92e6: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141bb933c: imul rdi, rdx
    rdi = v2893;

    // 0x141bb9377: mov rbx, r8
    rbx = v2949;

    // 0x141bb937a: xor rbx, r11
    rbx = v2951;

    // 0x141bb9381: mov rcx, rbx
    rcx = v2962;

    // 0x141bb9388: mov r10, rbx
    r10 = v2962;

    // 0x141bb939c: mov r15, r8
    r15 = v2949;

    // 0x141bb939f: xor r15, r14
    r15 = v2991;

    // 0x141bb93a6: mov rcx, r15
    rcx = v3002;

    // 0x141bb93ad: mov r9, r15
    r9 = v3002;

    // 0x141bb93df: mov r11, r8
    r11 = v2949;

    // 0x141bb93e2: xor r11, r10
    r11 = v3070;

    // 0x141bb93e9: mov rcx, r11
    rcx = v3081;

    // 0x141bb93f0: mov rbx, r11
    rbx = v3081;

    // 0x141bb941b: mov rbx, r8
    rbx = v2949;

    // 0x141bb941e: xor rbx, r10
    rbx = v3137;

    // 0x141bb9425: mov rcx, rbx
    rcx = v3148;

    // 0x141bb942c: mov r14, rbx
    r14 = v3148;

    // 0x141bb944d: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x141bb945c: sub r10, rax
    r10 = t1;

    // 0x141bb945f: sub r10, rdi
    r10 = t2;

    // 0x141bb9468: or rcx, r11
    rcx = v3130;

    // 0x141bb9478: xor r8, r11
    r8 = v3253;

    // 0x141bb947f: mov rcx, r8
    rcx = v3262;

    // 0x141bb9486: mov r14, r8
    r14 = v3262;

    // 0x141bb94bc: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141bb94c5: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141bb94da: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141bb94e6: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141bb94f2: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141bb94fe: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141bb950d: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141bb951c: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141bb952b: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141bb953a: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141bb9549: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141bb9558: mov r14, qword ptr [r12]
    r14 = v2710;

    // 0x141bb9584: mov rcx, rdi
    rcx = v3408;

    // 0x141bb95cf: mov r8, r9
    r8 = v3588;

    // 0x141bb95d5: mov rax, rbx
    rax = v3501;

    // 0x141bb95dc: add rbx, r9
    rbx = v3588;

    // 0x141bb95ea: add r14, r15
    r14 = v3499;

    // 0x141bb95f4: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3522;

    // 0x141bb9628: mov r14, r9
    r14 = v3732;

    // 0x141bb9632: mov rcx, r14
    rcx = v3750;

    // 0x141bb9639: mov rax, r14
    rax = v3750;

    // 0x141bb9654: mov r14, r9
    r14 = v3732;

    // 0x141bb965e: mov rcx, r14
    rcx = v3801;

    // 0x141bb9665: mov r15, r14
    r15 = v3801;

    // 0x141bb9690: mov r15, r9
    r15 = v3732;

    // 0x141bb969a: mov rcx, r15
    rcx = v3868;

    // 0x141bb96a8: mov r12, r15
    r12 = v3868;

    // 0x141bb96e1: mov r15, r9
    r15 = v3732;

    // 0x141bb96eb: mov rcx, r15
    rcx = v3973;

    // 0x141bb96f2: mov r12, r15
    r12 = v3973;

    // 0x141bb9726: add r11, r10
    r11 = v3679;

    // 0x141bb9729: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2936;

    // 0x141bb9760: mov r15, rdx
    r15 = v4064;

    // 0x141bb976b: add rdx, rax
    rdx = v4081;

    // 0x141bb9790: mov rdx, rax
    rdx = v4154;

    // 0x141bb979d: mov r8, r12
    r8 = v4070;

    // 0x141bb97a0: xor r8, rdi
    r8 = v4164;

    // 0x141bb97a7: mov rcx, r8
    rcx = v4175;

    // 0x141bb97ae: mov rax, r8
    rax = v4175;

    // 0x141bb97d3: mov rdi, r12
    rdi = v4070;

    // 0x141bb97d6: xor rdi, rsi
    rdi = v4234;

    // 0x141bb97dd: mov rcx, rdi
    rcx = v4245;

    // 0x141bb97e4: mov r8, rdi
    r8 = v4245;

    // 0x141bb9805: mov r10, rcx
    r10 = v4294;

    // 0x141bb9816: mov rdi, r12
    rdi = v4070;

    // 0x141bb9819: xor rdi, rsi
    rdi = v4314;

    // 0x141bb9820: mov rcx, rdi
    rcx = v4325;

    // 0x141bb9827: mov r8, rdi
    r8 = v4325;

    // 0x141bb9858: mov r14, r13
    r14 = v2818;

    // 0x141bb9862: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2851;

    // 0x141bb9879: mov r8, qword ptr [rbp - 0x78]
    r8 = v3631;

    // 0x141bb987d: sub rbx, r8
    rbx = v4440;

    // 0x141bb9880: imul rbx, rcx
    rbx = v4444;

    // 0x141bb9884: mov rcx, r10
    rcx = v4301;

    // 0x141bb9898: mov r10, r12
    r10 = v4070;

    // 0x141bb989b: xor r10, rdi
    r10 = v4467;

    // 0x141bb98a2: mov rcx, r10
    rcx = v4478;

    // 0x141bb98a9: mov r11, r10
    r11 = v4478;

    // 0x141bb98ba: mov rcx, rdx
    rcx = v4420;

    // 0x141bb98e4: mov r10, rdx
    r10 = v4560;

    // 0x141bb98f5: mov rsi, r12
    rsi = v4070;

    // 0x141bb98f8: xor rsi, rdx
    rsi = v4580;

    // 0x141bb98ff: mov rcx, rsi
    rcx = v4591;

    // 0x141bb9906: mov rdi, rsi
    rdi = v4591;

    // 0x141bb991a: lea rax, [r8 + rbx]
    rax = v4452;

    // 0x141bb9939: add rax, r8
    rax = v4638;

    // 0x141bb9953: mov rdi, r12
    rdi = v4070;

    // 0x141bb9956: xor r12, r10
    r12 = v4691;

    // 0x141bb995d: mov rcx, r12
    rcx = v4702;

    // 0x141bb9964: mov rdx, r12
    rdx = v4702;

    // 0x141bb997b: mov rax, rdi
    rax = v4693;

    // 0x141bb997e: xor rax, r13
    rax = v4738;

    // 0x141bb9985: mov rcx, rax
    rcx = v4749;

    // 0x141bb998c: mov r12, rax
    r12 = v4749;

    // 0x141bb99ae: mov r10, rdi
    r10 = v4693;

    // 0x141bb99b1: xor r10, rax
    r10 = v4800;

    // 0x141bb99b8: mov rcx, r10
    rcx = v4811;

    // 0x141bb99bf: mov r13, r10
    r13 = v4811;

    // 0x141bb99ed: add rbx, r8
    rbx = v4452;

    // 0x141bb99fa: mov r14, r15
    r14 = v4116;

    // 0x141bb9a0c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3646;

    // 0x141bb9a17: add r13, r11
    r13 = v4925;

    // 0x141bb9a2b: mov rax, rdi
    rax = v4693;

    // 0x141bb9a32: xor rax, rsi
    rax = v4944;

    // 0x141bb9a39: mov rcx, rax
    rcx = v4966;

    // 0x141bb9a40: mov r10, rax
    r10 = v4966;

    // 0x141bb9a54: mov r15, qword ptr [rbp - 0x20]
    r15 = v4124;

    // 0x141bb9a58: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4204;

    // 0x141bb9a95: xor rdi, rax
    rdi = v5060;

    // 0x141bb9a9c: mov rcx, rdi
    rcx = v5069;

    // 0x141bb9aa3: mov r10, rdi
    r10 = v5069;

    // 0x141bb9abe: sub r10, r8
    r10 = v5116;

    // 0x141bb9ac1: sub r10, r11
    r10 = v5124;

    // 0x141bb9ad1: mov r8, qword ptr [rbp - 0x30]
    r8 = v4034;

    // 0x141bb9ae9: mov rcx, r9
    rcx = v5168;

    // 0x141bb9af0: mov r12, r9
    r12 = v5168;

    // 0x141bb9b05: sub r12, qword ptr [rbp - 0x78]
    r12 = v5208;

    // 0x141bb9b09: mov rcx, r12
    rcx = v5215;

    // 0x141bb9b13: sub rcx, r11
    rcx = v5225;

    // 0x141bb9b1a: add r13, rax
    r13 = v4927;

    // 0x141bb9b1d: sub rcx, rax
    rcx = v5233;

    // 0x141bb9b31: add rax, r13
    rax = v5245;

    // 0x141bb9b38: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4536;

    // 0x141bb9b43: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2818;

    // 0x141bb9b53: mov r9, qword ptr [rbp - 0x60]
    r9 = v3501;

    // 0x141bb9b57: mov rax, r9
    rax = v5322;

    // 0x141bb9b5d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3343;

    // 0x141bb9b61: sub rsi, rax
    rsi = v5333;

    // 0x141bb9b64: mov rcx, rbx
    rcx = v5053;

    // 0x141bb9b67: mov rdi, rbx
    rdi = v5053;

    // 0x141bb9b6e: or rcx, qword ptr [rbp - 0x10]
    rcx = v4906;

    // 0x141bb9b72: mov r11, rcx
    r11 = v5358;

    // 0x141bb9b90: mov rcx, r8
    rcx = v5152;

    // 0x141bb9b93: or rcx, r11
    rcx = v5365;

    // 0x141bb9b99: or rdx, rcx
    rdx = v5416;

    // 0x141bb9ba0: mov r15, rcx
    r15 = v5416;

    // 0x141bb9ba7: mov rcx, rsi
    rcx = v5335;

    // 0x141bb9bae: add rcx, rax
    rcx = v5326;

    // 0x141bb9bb5: mov rax, qword ptr [rbp - 0x70]
    rax = v3356;

    // 0x141bb9bb9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3460;

    // 0x141bb9bc0: sub rax, rcx
    rax = t3;

    // 0x141bb9bc7: add rax, rcx
    rax = v5483;

    // 0x141bb9be2: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3369;

    // 0x141bb9bf3: or rbx, rdi
    rbx = v5537;

    // 0x141bb9bf6: mov rcx, r8
    rcx = v5152;

    // 0x141bb9bf9: or rcx, rbx
    rcx = v5544;

    // 0x141bb9bfc: imul rbx, rsi
    rbx = v5529;

    // 0x141bb9c00: mov rdi, rsi
    rdi = v5529;

    // 0x141bb9c31: add rbx, rsi
    rbx = v5572;

    // 0x141bb9c3e: imul rax, rcx
    rax = v5621;

    // 0x141bb9c4f: imul rsi, qword ptr [rbp - 0xf0]
    rsi = v3382;

    // 0x141bb9c5b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4693;

    // 0x141bb9c5f: mov rax, qword ptr [rbp - 0x50]
    rax = v3395;

    // 0x141bb9c63: sub rsi, rax
    rsi = t4;

    // 0x141bb9c6a: add rsi, rax
    rsi = v5654;

    // 0x141bb9c71: mov r8, r9
    r8 = v5322;

    // 0x141bb9c74: mov rax, r9
    rax = v5322;

    // 0x141bb9c77: mov r11, qword ptr [rbp - 0x88]
    r11 = v3473;

    // 0x141bb9c7e: or rax, r11
    rax = v5691;

    // 0x141bb9c81: lea rsi, [r9 + r11]
    rsi = v5691;

    // 0x141bb9c85: mov rdi, rsi
    rdi = v5700;

    // 0x141bb9c95: mov r10, r9
    r10 = v5322;

    // 0x141bb9c9b: and rdi, rax
    rdi = t5;

    // 0x141bb9c9e: shr r11, 0x22
    r11 = t6;

    // 0x141bb9ca9: or r14d, r11d
    r14 = t7;

    // 0x141bb9caf: adc r8d, r11d
    r8 = t8;

    // 0x141bb9cb8: sbb r8d, r14d
    r8 = t9;

    // 0x141bb9cbb: shl r8, 0x22
    r8 = t10;

    // 0x141bb9cbf: or r8, rsi
    r8 = v5795;

    // 0x141bb9cc2: mov r9, qword ptr [rbp - 0x18]
    r9 = v4560;

    // 0x141bb9cc6: or r9, qword ptr [rbp - 0xd8]
    r9 = v4422;

    // 0x141bb9cdb: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2805;

    // 0x141bb9ce6: mov rdi, r9
    rdi = v5811;

    // 0x141bb9cff: add r10, rsi
    r10 = v5824;

    // 0x141bb9d14: add rdi, rsi
    rdi = v5861;

    // 0x141bb9d1b: add rdi, r10
    rdi = v5851;

    // 0x141bb9d35: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3434;

    // 0x141bb9d3c: imul rsi, rdx
    rsi = t11;

    // 0x141bb9d4d: add rsi, r10
    rsi = t12;

    // 0x141bb9d50: imul rsi, qword ptr [rbp - 0xf8]
    rsi = v5916;

    // 0x141bb9d6f: imul rax, rdx
    rax = t13;

    // 0x141bb9d7d: imul r15, rdx
    r15 = t14;

    // 0x141bb9d81: lea r13, [r10 + rdx]
    r13 = t15;

    // 0x141bb9d85: sub r13, rsi
    r13 = t16;

    // 0x141bb9d88: add rax, r10
    rax = t17;

    // 0x141bb9d8b: sub rax, rsi
    rax = t18;

    // 0x141bb9d8e: add r10, r15
    r10 = t19;

    // 0x141bb9d91: sub r10, rsi
    r10 = t20;

    // 0x141bb9d94: add rsi, r11
    rsi = t21;

    // 0x141bb9d97: imul r13, r9
    r13 = v5951;

    // 0x141bb9d9b: sub rax, r13
    rax = t22;

    // 0x141bb9da3: sub r10, r13
    r10 = t23;

    // 0x141bb9da6: sub r10, rax
    r10 = v6015;

    // 0x141bb9dae: sub r14, rsi
    r14 = t24;

    // 0x141bb9db1: sub r14, r13
    r14 = t25;

    // 0x141bb9db4: sub r14, rax
    r14 = v6043;

    // 0x141bb9db7: sub r14, r10
    r14 = v6051;

    // 0x141bb9dc4: add r11, r14
    r11 = t26;

    // 0x141bb9dc7: add rsi, r13
    rsi = t27;

    // 0x141bb9dca: add rsi, rax
    rsi = v6077;

    // 0x141bb9dcd: add rsi, r10
    rsi = v6085;

    // 0x141bb9dda: add r14, rsi
    r14 = t28;

    // 0x141bb9de2: add r14, r11
    r14 = v6103;

    // 0x141bb9def: imul rax, rcx
    rax = v6123;

    // 0x141bb9e00: imul r11, qword ptr [rbp - 0x110]
    r11 = v3447;

    // 0x141bb9e08: mov r10, qword ptr [rbp - 0x60]
    r10 = v3501;

    // 0x141bb9e0c: sub r10, qword ptr [rbp - 0xa0]
    r10 = t29;

    // 0x141bb9e13: movzx edx, r15b
    rdx = t30;

    // 0x141bb9e21: mov r15, rdx
    r15 = v6155;

    // 0x141bb9e24: xor r15, rax
    r15 = t31;

    // 0x141bb9e27: imul r15, rax
    r15 = t32;

    // 0x141bb9e2b: mov rcx, r15
    rcx = v6168;

    // 0x141bb9e2e: shr rcx, 0x3c
    rcx = t33;

    // 0x141bb9e32: mov r13, r15
    r13 = v6168;

    // 0x141bb9e35: shr r13, 0x20
    r13 = t34;

    // 0x141bb9e39: shr r13, cl
    r13 = t35;

    // 0x141bb9e41: xor r13, r15
    r13 = t36;

    // 0x141bb9e44: imul r13, rax
    r13 = t37;

    // 0x141bb9e52: mov r15, rdx
    r15 = v6155;

    // 0x141bb9e55: xor r15, rsi
    r15 = t38;

    // 0x141bb9e58: imul r15, rsi
    r15 = t39;

    // 0x141bb9e5c: mov rcx, r15
    rcx = v6223;

    // 0x141bb9e5f: shr rcx, 0x3c
    rcx = t40;

    // 0x141bb9e63: mov rax, r15
    rax = v6223;

    // 0x141bb9e66: shr rax, 0x20
    rax = t41;

    // 0x141bb9e6a: shr rax, cl
    rax = t42;

    // 0x141bb9e6d: xor rax, r15
    rax = t43;

    // 0x141bb9e70: imul rax, rsi
    rax = t44;

    // 0x141bb9e74: xor r13, rax
    r13 = t45;

    // 0x141bb9e81: xor r15, r13
    r15 = t46;

    // 0x141bb9e8e: mov rsi, rdx
    rsi = v6155;

    // 0x141bb9e91: xor rsi, r9
    rsi = t47;

    // 0x141bb9e94: imul rsi, r9
    rsi = t48;

    // 0x141bb9e98: mov rcx, rsi
    rcx = v6290;

    // 0x141bb9e9b: shr rcx, 0x3c
    rcx = t49;

    // 0x141bb9e9f: mov r13, rsi
    r13 = v6290;

    // 0x141bb9ea2: shr r13, 0x20
    r13 = t50;

    // 0x141bb9ea6: shr r13, cl
    r13 = t51;

    // 0x141bb9ea9: xor r13, rsi
    r13 = t52;

    // 0x141bb9eac: imul r13, r9
    r13 = t53;

    // 0x141bb9eb0: xor r13, rax
    r13 = t54;

    // 0x141bb9ebd: xor rsi, r13
    rsi = t55;

    // 0x141bb9eca: xor rdx, r9
    rdx = t56;

    // 0x141bb9ecd: imul rdx, r9
    rdx = t57;

    // 0x141bb9ed1: mov rcx, rdx
    rcx = v6355;

    // 0x141bb9ed4: shr rcx, 0x3c
    rcx = t58;

    // 0x141bb9ed8: mov r13, rdx
    r13 = v6355;

    // 0x141bb9edb: shr r13, 0x20
    r13 = t59;

    // 0x141bb9edf: shr r13, cl
    r13 = t60;

    // 0x141bb9ee2: or rsi, r15
    rsi = t61;

    // 0x141bb9ee5: xor r13, rdx
    r13 = t62;

    // 0x141bb9ee8: imul r13, r9
    r13 = t63;

    // 0x141bb9eec: xor r13, rax
    r13 = t64;

    // 0x141bb9ef9: xor rax, r13
    rax = t65;

    // 0x141bb9efc: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3421;

    // 0x141bb9f03: sub rcx, r8
    rcx = t66;

    // 0x141bb9f06: mov r15, qword ptr [rbp - 0x28]
    r15 = v5425;

    // 0x141bb9f0e: add rcx, r8
    rcx = v5802;

    // 0x141bb9f11: mov rdx, rcx
    rdx = v6434;

    // 0x141bb9f16: or rax, rsi
    rax = t67;

    // 0x141bb9f19: mov rax, qword ptr [rbp - 0x108]
    rax = v2673;

    // 0x141bb9f20: mov r9, qword ptr [rbp - 0x48]
    r9 = v5275;

    // 0x141bb9f27: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5462;

    // 0x141bb9f2f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5497;

    // 0x141bb9f3b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5637;

    // 0x141bb9f43: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5668;

    // 0x141bb9f6a: mov rdi, rax
    rdi = v6458;

    // 0x141bb9f6d: sete cl
    rcx = t68;

    // 0x141bb9f70: mov rax, qword ptr [rbp - 0x60]
    rax = v3501;

    // 0x141bb9f7a: or rcx, rax
    rcx = v6582;

    // 0x141bb9f87: imul rax, rcx
    rax = t69;

    // 0x141bb9f8b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3204;

    // 0x141bb9f92: sub rax, rcx
    rax = t70;

    // 0x141bb9f95: add rcx, r10
    rcx = v6606;

    // 0x141bb9f98: sub rax, r10
    rax = v6608;

    // 0x141bb9f9b: mov r10, qword ptr [rbp - 0x30]
    r10 = v5152;

    // 0x141bb9fa3: add rax, rcx
    rax = v6616;

    // 0x141bb9fad: mov rax, qword ptr [rbp - 0x88]
    rax = v3473;

    // 0x141bb9fb4: sub rax, r8
    rax = t71;

    // 0x141bb9fbb: add rax, r8
    rax = v5802;

    // 0x141bb9fcf: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3486;

    // 0x141bb9fd6: imul rax, rsi
    rax = t72;

    // 0x141bb9fda: add rax, qword ptr [rbp - 0x80]
    rax = v6694;

    // 0x141bb9fe8: imul rcx, rsi
    rcx = t73;

    // 0x141bb9ff6: imul rdx, rsi
    rdx = t74;

    // 0x141bb9ffa: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5811;

    // 0x141bb9ffe: imul rax, rsi
    rax = v6698;

    // 0x141bba002: add rcx, rax
    rcx = t75;

    // 0x141bba005: sub rdx, rax
    rdx = t76;

    // 0x141bba00d: add rdx, rcx
    rdx = v6724;

    // 0x141bba021: sub rax, qword ptr [rbp - 0x78]
    rax = v6763;

    // 0x141bba025: mov r8, qword ptr [rbp - 0x10]
    r8 = v4906;

    // 0x141bba02d: sub r12, rax
    r12 = v5215;

    // 0x141bba03d: add rax, qword ptr [rbp - 0x98]
    rax = v3646;

    // 0x141bba055: add rdx, rcx
    rdx = v6807;

    // 0x141bba069: mov rcx, rsi
    rcx = v6718;

    // 0x141bba06c: imul rax, rsi
    rax = v6838;

    // 0x141bba081: imul rsi, rcx
    rsi = v6848;

    // 0x141bba096: sub rsi, rcx
    rsi = v6856;

    // 0x141bba0ab: sub rsi, rdx
    rsi = v6874;

    // 0x141bba0ae: mov r8, rsi
    r8 = v6896;

    // 0x141bba0c9: add rax, rcx
    rax = v6920;

    // 0x141bba0cc: add rax, rdx
    rax = v6928;

    // 0x141bba0cf: add rax, rsi
    rax = v6936;

    // 0x141bba0e2: mov r12, rdi
    r12 = v6580;

    // 0x141bba0ec: pop rbp
    rbp = v2057;

    // 0x1403b120d: mov rsp, r12
    rsp = v6970;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6473;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6486;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5613;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6510;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6523;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6442;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5881;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6115;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6139;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6638;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6671;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6744;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7004;

    // 0x14014ff7b: mov rax, rcx
    rax = v6998;

    // 0x14014ff88: mov r10, rsi
    r10 = v7132;

    // 0x14014ff8b: imul r10, r8
    r10 = t77;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7140;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t78;

    // 0x14014ff96: mov rcx, r10
    rcx = v7140;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t79;

    // 0x14014ff9d: shr rbx, cl
    rbx = t80;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7054;

    // 0x14014ffa3: xor rbx, r10
    rbx = t81;

    // 0x14014ffa6: imul rbx, r8
    rbx = t82;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t83;

    // 0x14014ffb1: or rax, r9
    rax = v7028;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t84;

    // 0x14014ffc9: neg rcx
    rcx = t85;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t86;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t87;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t88;

    // 0x14014fff8: imul rdx, rbx
    rdx = t89;

    // 0x140150003: sub r9, rdx
    r9 = t90;

    // 0x140150006: mov rdx, rax
    rdx = v7196;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t91;
    *(uint8_t*)0x7fff001fee4e = t92;
    *(uint8_t*)0x7fff001fee4d = t93;
    *(uint8_t*)0x7fff001fee4c = t94;
    *(uint8_t*)0x7fff001fee4b = t95;
    *(uint8_t*)0x7fff001fee4a = t96;
    *(uint8_t*)0x7fff001fee49 = t97;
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
    *(uint8_t*)0x7fff001fee77 = t98;
    *(uint8_t*)0x7fff001fee76 = t99;
    *(uint8_t*)0x7fff001fee75 = t100;
    *(uint8_t*)0x7fff001fee74 = t101;
    *(uint8_t*)0x7fff001fee73 = t102;
    *(uint8_t*)0x7fff001fee72 = t103;
    *(uint8_t*)0x7fff001fee71 = t104;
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
    *(uint8_t*)0x7fff001fee97 = t105;
    *(uint8_t*)0x7fff001fee96 = t106;
    *(uint8_t*)0x7fff001fee95 = t107;
    *(uint8_t*)0x7fff001fee94 = t108;
    *(uint8_t*)0x7fff001fee93 = t109;
    *(uint8_t*)0x7fff001fee92 = t110;
    *(uint8_t*)0x7fff001fee91 = t111;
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
    *(uint8_t*)0x7fff001feecf = t112;
    *(uint8_t*)0x7fff001feece = t113;
    *(uint8_t*)0x7fff001feecd = t114;
    *(uint8_t*)0x7fff001feecc = t115;
    *(uint8_t*)0x7fff001feecb = t116;
    *(uint8_t*)0x7fff001feeca = t117;
    *(uint8_t*)0x7fff001feec9 = t118;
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
    *(uint8_t*)0x7fff001fee27 = t119;
    *(uint8_t*)0x7fff001fee26 = t120;
    *(uint8_t*)0x7fff001fee25 = t121;
    *(uint8_t*)0x7fff001fee24 = t122;
    *(uint8_t*)0x7fff001fee23 = t123;
    *(uint8_t*)0x7fff001fee22 = t124;
    *(uint8_t*)0x7fff001fee21 = t125;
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
    *(uint8_t*)0x7fff001fef2f = t126;
    *(uint8_t*)0x7fff001fef2e = t127;
    *(uint8_t*)0x7fff001fef2d = t128;
    *(uint8_t*)0x7fff001fef2c = t129;
    *(uint8_t*)0x7fff001fef2b = t130;
    *(uint8_t*)0x7fff001fef2a = t131;
    *(uint8_t*)0x7fff001fef29 = t132;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t133;
    *(uint8_t*)0x7fff001fef3e = t134;
    *(uint8_t*)0x7fff001fef3d = t135;
    *(uint8_t*)0x7fff001fef3c = t136;
    *(uint8_t*)0x7fff001fef3b = t137;
    *(uint8_t*)0x7fff001fef3a = t138;
    *(uint8_t*)0x7fff001fef39 = t139;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t140;
    *(uint8_t*)0x7fff001fef46 = t141;
    *(uint8_t*)0x7fff001fef45 = t142;
    *(uint8_t*)0x7fff001fef44 = t143;
    *(uint8_t*)0x7fff001fef43 = t144;
    *(uint8_t*)0x7fff001fef42 = t145;
    *(uint8_t*)0x7fff001fef41 = t146;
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
    *(uint8_t*)0x7fff001fef67 = t147;
    *(uint8_t*)0x7fff001fef66 = t148;
    *(uint8_t*)0x7fff001fef65 = t149;
    *(uint8_t*)0x7fff001fef64 = t150;
    *(uint8_t*)0x7fff001fef63 = t151;
    *(uint8_t*)0x7fff001fef62 = t152;
    *(uint8_t*)0x7fff001fef61 = t153;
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
    *(uint8_t*)0x7fff001fef97 = t154;
    *(uint8_t*)0x7fff001fef96 = t155;
    *(uint8_t*)0x7fff001fef95 = t156;
    *(uint8_t*)0x7fff001fef94 = t157;
    *(uint8_t*)0x7fff001fef93 = t158;
    *(uint8_t*)0x7fff001fef92 = t159;
    *(uint8_t*)0x7fff001fef91 = t160;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t161;
    *(uint8_t*)0x7fff001fef9e = t162;
    *(uint8_t*)0x7fff001fef9d = t163;
    *(uint8_t*)0x7fff001fef9c = t164;
    *(uint8_t*)0x7fff001fef9b = t165;
    *(uint8_t*)0x7fff001fef9a = t166;
    *(uint8_t*)0x7fff001fef99 = t167;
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
    *(uint8_t*)0x7fff001fefb7 = t168;
    *(uint8_t*)0x7fff001fefb6 = t169;
    *(uint8_t*)0x7fff001fefb5 = t170;
    *(uint8_t*)0x7fff001fefb4 = t171;
    *(uint8_t*)0x7fff001fefb3 = t172;
    *(uint8_t*)0x7fff001fefb2 = t173;
    *(uint8_t*)0x7fff001fefb1 = t174;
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

    // 0x1403e6c79: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416af16b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416af17c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bb92bd: push rbp
    *(uint8_t*)0x7fff001fee37 = t147;
    *(uint8_t*)0x7fff001fee36 = t148;
    *(uint8_t*)0x7fff001fee35 = t149;
    *(uint8_t*)0x7fff001fee34 = t150;
    *(uint8_t*)0x7fff001fee33 = t151;
    *(uint8_t*)0x7fff001fee32 = t152;
    *(uint8_t*)0x7fff001fee31 = t153;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bb92d0: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x141bb92df: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x141bb92f8: cmp r13, rax
    *(bytes<0>*)<sym> = 0x407a77e667a8e01d;

    // 0x141bb930b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x407a77e667a8e01e;

    // 0x141bb9311: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2851;

    // 0x141bb934a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xec645444aa33e6db;

    // 0x141bb935d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xec645444aa33e6dc;

    // 0x141bb9363: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2936;

    // 0x141bb9455: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t175;
    *(uint8_t*)0x7fff001fed96 = t176;
    *(uint8_t*)0x7fff001fed95 = t177;
    *(uint8_t*)0x7fff001fed94 = t178;
    *(uint8_t*)0x7fff001fed93 = t179;
    *(uint8_t*)0x7fff001fed92 = t180;
    *(uint8_t*)0x7fff001fed91 = t181;
    *(uint64_t*)0x7fff001fed90 = v3204;

    // 0x141bb94a4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bb94b1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3323;

    // 0x141bb94c1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t182;
    *(uint8_t*)0x7fff001fedce = t183;
    *(uint8_t*)0x7fff001fedcd = t184;
    *(uint8_t*)0x7fff001fedcc = t185;
    *(uint8_t*)0x7fff001fedcb = t186;
    *(uint8_t*)0x7fff001fedca = t187;
    *(uint8_t*)0x7fff001fedc9 = t188;
    *(uint64_t*)0x7fff001fedc8 = v3343;

    // 0x141bb94ca: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t189;
    *(uint8_t*)0x7fff001fedc6 = t190;
    *(uint8_t*)0x7fff001fedc5 = t191;
    *(uint8_t*)0x7fff001fedc4 = t192;
    *(uint8_t*)0x7fff001fedc3 = t193;
    *(uint8_t*)0x7fff001fedc2 = t194;
    *(uint8_t*)0x7fff001fedc1 = t195;
    *(uint64_t*)0x7fff001fedc0 = v3356;

    // 0x141bb94d3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3369;

    // 0x141bb94df: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t196;
    *(uint8_t*)0x7fff001fed46 = t197;
    *(uint8_t*)0x7fff001fed45 = t198;
    *(uint8_t*)0x7fff001fed44 = t199;
    *(uint8_t*)0x7fff001fed43 = t200;
    *(uint8_t*)0x7fff001fed42 = t201;
    *(uint8_t*)0x7fff001fed41 = t202;
    *(uint64_t*)0x7fff001fed40 = v3382;

    // 0x141bb94ee: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t203;
    *(uint8_t*)0x7fff001fede6 = t204;
    *(uint8_t*)0x7fff001fede5 = t205;
    *(uint8_t*)0x7fff001fede4 = t206;
    *(uint8_t*)0x7fff001fede3 = t207;
    *(uint8_t*)0x7fff001fede2 = t208;
    *(uint8_t*)0x7fff001fede1 = t209;
    *(uint64_t*)0x7fff001fede0 = v3395;

    // 0x141bb94fa: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3408;

    // 0x141bb9506: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t210;
    *(uint8_t*)0x7fff001fed16 = t211;
    *(uint8_t*)0x7fff001fed15 = t212;
    *(uint8_t*)0x7fff001fed14 = t213;
    *(uint8_t*)0x7fff001fed13 = t214;
    *(uint8_t*)0x7fff001fed12 = t215;
    *(uint8_t*)0x7fff001fed11 = t216;
    *(uint64_t*)0x7fff001fed10 = v3421;

    // 0x141bb9515: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t217;
    *(uint8_t*)0x7fff001fed36 = t218;
    *(uint8_t*)0x7fff001fed35 = t219;
    *(uint8_t*)0x7fff001fed34 = t220;
    *(uint8_t*)0x7fff001fed33 = t221;
    *(uint8_t*)0x7fff001fed32 = t222;
    *(uint8_t*)0x7fff001fed31 = t223;
    *(uint64_t*)0x7fff001fed30 = v3434;

    // 0x141bb9524: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t224;
    *(uint8_t*)0x7fff001fed26 = t225;
    *(uint8_t*)0x7fff001fed25 = t226;
    *(uint8_t*)0x7fff001fed24 = t227;
    *(uint8_t*)0x7fff001fed23 = t228;
    *(uint8_t*)0x7fff001fed22 = t229;
    *(uint8_t*)0x7fff001fed21 = t230;
    *(uint64_t*)0x7fff001fed20 = v3447;

    // 0x141bb9533: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t231;
    *(uint8_t*)0x7fff001fed4e = t232;
    *(uint8_t*)0x7fff001fed4d = t233;
    *(uint8_t*)0x7fff001fed4c = t234;
    *(uint8_t*)0x7fff001fed4b = t235;
    *(uint8_t*)0x7fff001fed4a = t236;
    *(uint8_t*)0x7fff001fed49 = t237;
    *(uint64_t*)0x7fff001fed48 = v3460;

    // 0x141bb9542: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t238;
    *(uint8_t*)0x7fff001fedae = t239;
    *(uint8_t*)0x7fff001fedad = t240;
    *(uint8_t*)0x7fff001fedac = t241;
    *(uint8_t*)0x7fff001fedab = t242;
    *(uint8_t*)0x7fff001fedaa = t243;
    *(uint8_t*)0x7fff001feda9 = t244;
    *(uint64_t*)0x7fff001feda8 = v3473;

    // 0x141bb9551: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t245;
    *(uint8_t*)0x7fff001fed0e = t246;
    *(uint8_t*)0x7fff001fed0d = t247;
    *(uint8_t*)0x7fff001fed0c = t248;
    *(uint8_t*)0x7fff001fed0b = t249;
    *(uint8_t*)0x7fff001fed0a = t250;
    *(uint8_t*)0x7fff001fed09 = t251;
    *(uint64_t*)0x7fff001fed08 = v3486;

    // 0x141bb95d8: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3501;

    // 0x141bb95e6: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3631;

    // 0x141bb95ed: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x9e;
    *(uint8_t*)0x7fff001fed9e = 0x4;
    *(uint8_t*)0x7fff001fed9d = 0xee;
    *(uint8_t*)0x7fff001fed9c = 0x4e;
    *(uint8_t*)0x7fff001fed9b = 0x83;
    *(uint8_t*)0x7fff001fed9a = 0xeb;
    *(uint8_t*)0x7fff001fed99 = 0x25;
    *(uint64_t*)0x7fff001fed98 = v3646;

    // 0x141bb9611: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bb96a1: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x141bb96bc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3786;

    // 0x141bb9710: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7f425ca5491a57a1;

    // 0x141bb971e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4034;

    // 0x141bb976e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4124;

    // 0x141bb97bb: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v4204;

    // 0x141bb9808: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4294;

    // 0x141bb9848: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4374;

    // 0x141bb9852: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x48;

    // 0x141bb985b: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0xc5;
    *(uint8_t*)0x7fff001fed86 = 0x6;
    *(uint8_t*)0x7fff001fed85 = 0x91;
    *(uint8_t*)0x7fff001fed84 = 0x48;
    *(uint8_t*)0x7fff001fed83 = 0xd8;
    *(uint8_t*)0x7fff001fed82 = 0xee;
    *(uint8_t*)0x7fff001fed81 = 0x3c;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x141bb9868: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4422;

    // 0x141bb98d0: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x1c;
    *(uint8_t*)0x7fff001fed66 = 0x78;
    *(uint8_t*)0x7fff001fed65 = 0xd1;
    *(uint8_t*)0x7fff001fed64 = 0x23;
    *(uint8_t*)0x7fff001fed63 = 0xdd;
    *(uint8_t*)0x7fff001fed62 = 0x6b;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v4536;

    // 0x141bb98e7: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4560;

    // 0x141bb9921: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x97;
    *(uint8_t*)0x7fff001fed7e = 0xcc;
    *(uint8_t*)0x7fff001fed7d = 0xcb;
    *(uint8_t*)0x7fff001fed7c = 0x2c;
    *(uint8_t*)0x7fff001fed7b = 0xfc;
    *(uint8_t*)0x7fff001fed7a = 0x24;
    *(uint8_t*)0x7fff001fed79 = 0x3e;
    *(uint64_t*)0x7fff001fed78 = v4638;

    // 0x141bb99f0: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x97;
    *(uint8_t*)0x7fff001fed8e = 0xcc;
    *(uint8_t*)0x7fff001fed8d = 0xcb;
    *(uint8_t*)0x7fff001fed8c = 0x2c;
    *(uint8_t*)0x7fff001fed8b = 0xfc;
    *(uint8_t*)0x7fff001fed8a = 0x24;
    *(uint8_t*)0x7fff001fed89 = 0x3e;
    *(uint64_t*)0x7fff001fed88 = v4876;

    // 0x141bb9a04: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4906;

    // 0x141bb9a2e: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4693;

    // 0x141bb9a5f: mov qword ptr [rcx + r15], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4999;

    // 0x141bb9a7a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x660da9b3f61cd9ac;

    // 0x141bb9b34: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x35;
    *(uint8_t*)0x7fff001fedee = 0xd1;
    *(uint8_t*)0x7fff001feded = 0xb9;
    *(uint8_t*)0x7fff001fedec = 0x7b;
    *(uint8_t*)0x7fff001fedeb = 0x80;
    *(uint8_t*)0x7fff001fedea = 0xf;
    *(uint8_t*)0x7fff001fede9 = 0x63;
    *(uint64_t*)0x7fff001fede8 = v5275;

    // 0x141bb9b6a: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5053;

    // 0x141bb9b75: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5358;

    // 0x141bb9b9c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5425;

    // 0x141bb9ba3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5416;

    // 0x141bb9bb1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5462;

    // 0x141bb9bca: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t252;
    *(uint8_t*)0x7fff001fedc6 = t253;
    *(uint8_t*)0x7fff001fedc5 = t254;
    *(uint8_t*)0x7fff001fedc4 = t255;
    *(uint8_t*)0x7fff001fedc3 = t256;
    *(uint8_t*)0x7fff001fedc2 = t257;
    *(uint8_t*)0x7fff001fedc1 = t258;
    *(uint64_t*)0x7fff001fedc0 = v5497;

    // 0x141bb9c29: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5152;

    // 0x141bb9c57: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t259;
    *(uint8_t*)0x7fff001fedde = t260;
    *(uint8_t*)0x7fff001feddd = t261;
    *(uint8_t*)0x7fff001feddc = t262;
    *(uint8_t*)0x7fff001feddb = t263;
    *(uint8_t*)0x7fff001fedda = t264;
    *(uint8_t*)0x7fff001fedd9 = t265;
    *(uint64_t*)0x7fff001fedd8 = v5637;

    // 0x141bb9c6d: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t266;
    *(uint8_t*)0x7fff001fede6 = t267;
    *(uint8_t*)0x7fff001fede5 = t268;
    *(uint8_t*)0x7fff001fede4 = t269;
    *(uint8_t*)0x7fff001fede3 = t270;
    *(uint8_t*)0x7fff001fede2 = t271;
    *(uint8_t*)0x7fff001fede1 = t272;
    *(uint64_t*)0x7fff001fede0 = v5668;

    // 0x141bb9ca9: or r14d, r11d
    *(bytes<0>*)<sym> = t273;

    // 0x141bb9cac: cmp rdi, r10
    *(bytes<0>*)<sym> = v5723;

    // 0x141bb9caf: adc r8d, r11d
    *(bytes<0>*)<sym> = t274;

    // 0x141bb9cb5: cmp rdi, rsi
    *(bytes<0>*)<sym> = v5723;

    // 0x141bb9cb8: sbb r8d, r14d
    *(bytes<0>*)<sym> = t275;

    // 0x141bb9ce9: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5811;

    // 0x141bb9e13: movzx edx, r15b
    *(bytes<0>*)<sym> = t276;
    *(bytes<0>*)<sym> = t277;

    // 0x141bb9f24: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = 0x35;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0xb9;
    *(uint8_t*)0x7fff001fee44 = 0x7b;
    *(uint8_t*)0x7fff001fee43 = 0x80;
    *(uint8_t*)0x7fff001fee42 = 0xf;
    *(uint8_t*)0x7fff001fee41 = 0x63;
    *(uint64_t*)0x7fff001fee40 = v6460;

    // 0x141bb9f2b: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6473;

    // 0x141bb9f33: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t278;
    *(uint8_t*)0x7fff001fee76 = t279;
    *(uint8_t*)0x7fff001fee75 = t280;
    *(uint8_t*)0x7fff001fee74 = t281;
    *(uint8_t*)0x7fff001fee73 = t282;
    *(uint8_t*)0x7fff001fee72 = t283;
    *(uint8_t*)0x7fff001fee71 = t284;
    *(uint64_t*)0x7fff001fee70 = v6486;

    // 0x141bb9f37: mov qword ptr [rax + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5613;

    // 0x141bb9f3f: mov qword ptr [rax + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t285;
    *(uint8_t*)0x7fff001fee96 = t286;
    *(uint8_t*)0x7fff001fee95 = t287;
    *(uint8_t*)0x7fff001fee94 = t288;
    *(uint8_t*)0x7fff001fee93 = t289;
    *(uint8_t*)0x7fff001fee92 = t290;
    *(uint8_t*)0x7fff001fee91 = t291;
    *(uint64_t*)0x7fff001fee90 = v6510;

    // 0x141bb9f47: mov qword ptr [rax + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t292;
    *(uint8_t*)0x7fff001feece = t293;
    *(uint8_t*)0x7fff001feecd = t294;
    *(uint8_t*)0x7fff001feecc = t295;
    *(uint8_t*)0x7fff001feecb = t296;
    *(uint8_t*)0x7fff001feeca = t297;
    *(uint8_t*)0x7fff001feec9 = t298;
    *(uint64_t*)0x7fff001feec8 = v6523;

    // 0x141bb9f4e: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v6442;

    // 0x141bb9f55: mov qword ptr [rax + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5881;

    // 0x141bb9f5c: mov qword ptr [rax + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t306;
    *(uint8_t*)0x7fff001fef3e = t307;
    *(uint8_t*)0x7fff001fef3d = t308;
    *(uint8_t*)0x7fff001fef3c = t309;
    *(uint8_t*)0x7fff001fef3b = t310;
    *(uint8_t*)0x7fff001fef3a = t311;
    *(uint8_t*)0x7fff001fef39 = t312;
    *(uint64_t*)0x7fff001fef38 = v6115;

    // 0x141bb9f63: mov qword ptr [rax + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t313;
    *(uint8_t*)0x7fff001fef46 = t314;
    *(uint8_t*)0x7fff001fef45 = t315;
    *(uint8_t*)0x7fff001fef44 = t316;
    *(uint8_t*)0x7fff001fef43 = t317;
    *(uint8_t*)0x7fff001fef42 = t318;
    *(uint8_t*)0x7fff001fef41 = t319;
    *(uint64_t*)0x7fff001fef40 = v6139;

    // 0x141bb9fa6: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
    *(uint64_t*)0x7fff001fef60 = v6638;

    // 0x141bb9fbe: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
    *(uint64_t*)0x7fff001fef98 = v6671;

    // 0x141bba010: mov qword ptr [rdi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
    *(uint64_t*)0x7fff001fefb0 = v6744;

    // 0x141bba058: mov qword ptr [rdi + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6819;

    // 0x1403b1210: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x1403b1215;

    // 0x1403b121d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x1403b1221;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t341;
    *(uint8_t*)0x7fff001feff6 = t342;
    *(uint8_t*)0x7fff001feff5 = t343;
    *(uint8_t*)0x7fff001feff4 = t344;
    *(uint8_t*)0x7fff001feff3 = t345;
    *(uint8_t*)0x7fff001feff2 = t346;
    *(uint8_t*)0x7fff001feff1 = t347;
    *(uint64_t*)0x7fff001feff0 = v7010;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t348;
    *(uint8_t*)0x7fff001fefee = t349;
    *(uint8_t*)0x7fff001fefed = t350;
    *(uint8_t*)0x7fff001fefec = t351;
    *(uint8_t*)0x7fff001fefeb = t352;
    *(uint8_t*)0x7fff001fefea = t353;
    *(uint8_t*)0x7fff001fefe9 = t354;
    *(uint64_t*)0x7fff001fefe8 = v7018;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t355;
    *(uint8_t*)0x7fff001fefe6 = t356;
    *(uint8_t*)0x7fff001fefe5 = t357;
    *(uint8_t*)0x7fff001fefe4 = t358;
    *(uint8_t*)0x7fff001fefe3 = t359;
    *(uint8_t*)0x7fff001fefe2 = t360;
    *(uint8_t*)0x7fff001fefe1 = t361;
    *(uint64_t*)0x7fff001fefe0 = v7050;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t362;
    *(uint8_t*)0x7fff001fefde = t363;
    *(uint8_t*)0x7fff001fefdd = t364;
    *(uint8_t*)0x7fff001fefdc = t365;
    *(uint8_t*)0x7fff001fefdb = t366;
    *(uint8_t*)0x7fff001fefda = t367;
    *(uint8_t*)0x7fff001fefd9 = t368;
    *(uint64_t*)0x7fff001fefd8 = v7048;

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
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;
```

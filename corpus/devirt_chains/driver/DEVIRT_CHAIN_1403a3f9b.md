# Devirtualized pseudocode — chain driver_1403a3f9b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a3f9b` |
| seed | `0xfc46db08f866fdcb` |
| insns_emulated | `3203` |
| expected_insns | `1030` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x248f6ad01523e773` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 995 |
| raw mem_writes | 5476 |
| stmts after lifting | 2427 |
| constant-only writes before fold | 1591 |
| constant-only writes after fold  | 1591 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 824 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.98 |

## Final register state (meta.final_regs)

```
   rax = 0xcb528edfcbf6e35c
   rcx = 0xcdd45f1dc38fde46
   rdx = 0x423c9819
   r12 = 0x0
   r13 = 0x6cdc9cf158ab6866
   rsp = 0x7fff001fe998
   rip = 0x248f6ad01523e775
```

## CSE common sub-expressions

```
    t1 = (v2975 ^ v2403)
    t2 = (v5171 ^ v5169)
    t3 = (v5173 * v5169)
    t4 = (v5184 >> 0x3c)
    t5 = (v5193 >> 0x20)
    t6 = (v5195 >> (zext<64>(extract<7:0>(v5186)) & 0x3f))
    t7 = (v5211 ^ v5209)
    t8 = (v5215 * v5209)
    t9 = (v5226 >> 0x3c)
   t10 = (v5235 >> 0x20)
   t11 = (v5237 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
   t12 = (v5202 ^ v5180)
   t13 = (v5251 * v5169)
   t14 = (v5244 ^ v5222)
   t15 = (v5262 * v5209)
   t16 = (v5258 ^ v5269)
   t17 = concat(0x0, ((v5337 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v5341)
   t19 = (v5355 ^ v5351)
   t20 = (v5357 * v5351)
   t21 = (v5368 >> 0x3c)
   t22 = (v5377 >> 0x20)
   t23 = (v5379 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
   t24 = (v5386 ^ v5364)
   t25 = (v5393 * v5351)
   t26 = (v5400 ^ v5269)
   t27 = concat(0x0, ((v5435 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v5439)
   t29 = (v5451 ^ v5449)
   t30 = (v5464 * v5449)
   t31 = (v5475 >> 0x3c)
   t32 = (v5484 >> 0x20)
   t33 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
   t34 = (v5493 ^ v5471)
   t35 = (v5500 * v5449)
   t36 = (v5507 ^ v5269)
   t37 = concat(0x0, ((v5533 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5537)
   t39 = (v5549 ^ v5547)
   t40 = (v5551 * v5547)
   t41 = (v5562 >> 0x3c)
   t42 = (v5571 >> 0x20)
   t43 = (v5573 >> (zext<64>(extract<7:0>(v5564)) & 0x3f))
   t44 = zext<?>(v5589)
   t45 = (v5580 ^ v5558)
   t46 = (v5617 * v5547)
   t47 = (v5624 ^ v5269)
   t48 = (v5646 - v5161)
   t49 = (v5717 + v5667)
   t50 = -(v6280)
   t51 = (v6338 + v6292)
   t52 = (v6282 + v6378)
   t53 = -(v6378)
   t54 = (v6346 - v6378)
   t55 = (v6444 + v6436)
   t56 = concat(extract<63:8>(v6509), 0x1)
   t57 = concat(extract<63:8>(v6509), 0x0)
   t58 = -(v6892)
   t59 = (v6928 + v6958)
   t60 = -(v6958)
   t61 = (v7003 * v4592)
   t62 = (v7005 + v7011)
   t63 = (v7011 + v4592)
   t64 = (v7271 + v7257)
   t65 = (v7300 - v7298)
   t66 = zext<?>(v7358)
   t67 = zext<?>(v7368)
   t68 = zext<?>(v7371)
   t69 = (v7404 + v5628)
   t70 = zext<?>(v7430)
   t71 = zext<?>(v7441)
   t72 = (v7412 >> 0x20)
   t73 = zext<?>(v7478)
   t74 = zext<?>(v7487)
   t75 = (v8093 * v8231)
   t76 = (v8237 >> 0x20)
   t77 = (v8246 >> 0x3c)
   t78 = (v8239 >> (zext<64>(extract<7:0>(v8248)) & 0x3f))
   t79 = (v8255 ^ v8233)
   t80 = (v8262 * v8231)
   t81 = (v8269 ^ v8223)
   t82 = (v8352 * v8273)
   t83 = (v8358 ^ v8223)
   t84 = (v8360 ^ v8354)
   t85 = zext<?>(v8374)
   t86 = concat(extract<63:8>(v8375), (extract<7:0>(v8374) ^ 0x89))
   t87 = (v8386 * v8273)
   t88 = (v8392 - v8388)
   t89 = extract<63:56>(v2048)
   t90 = extract<55:48>(v2048)
   t91 = extract<47:40>(v2048)
   t92 = extract<39:32>(v2048)
   t93 = extract<31:24>(v2048)
   t94 = extract<23:16>(v2048)
   t95 = extract<15:8>(v2048)
   t96 = extract<63:56>(v2050)
   t97 = extract<55:48>(v2050)
   t98 = extract<47:40>(v2050)
   t99 = extract<39:32>(v2050)
  t100 = extract<31:24>(v2050)
  t101 = extract<23:16>(v2050)
  t102 = extract<15:8>(v2050)
  t103 = extract<63:56>(v2054)
  t104 = extract<55:48>(v2054)
  t105 = extract<47:40>(v2054)
  t106 = extract<39:32>(v2054)
  t107 = extract<31:24>(v2054)
  t108 = extract<23:16>(v2054)
  t109 = extract<15:8>(v2054)
  t110 = extract<63:56>(v2058)
  t111 = extract<55:48>(v2058)
  t112 = extract<47:40>(v2058)
  t113 = extract<39:32>(v2058)
  t114 = extract<31:24>(v2058)
  t115 = extract<23:16>(v2058)
  t116 = extract<15:8>(v2058)
  t117 = extract<63:56>(v2056)
  t118 = extract<55:48>(v2056)
  t119 = extract<47:40>(v2056)
  t120 = extract<39:32>(v2056)
  t121 = extract<31:24>(v2056)
  t122 = extract<23:16>(v2056)
  t123 = extract<15:8>(v2056)
  t124 = extract<63:56>(v2051)
  t125 = extract<55:48>(v2051)
  t126 = extract<47:40>(v2051)
  t127 = extract<39:32>(v2051)
  t128 = extract<31:24>(v2051)
  t129 = extract<23:16>(v2051)
  t130 = extract<15:8>(v2051)
  t131 = extract<63:56>(v2053)
  t132 = extract<55:48>(v2053)
  t133 = extract<47:40>(v2053)
  t134 = extract<39:32>(v2053)
  t135 = extract<31:24>(v2053)
  t136 = extract<23:16>(v2053)
  t137 = extract<15:8>(v2053)
  t138 = extract<63:56>(v2055)
  t139 = extract<55:48>(v2055)
  t140 = extract<47:40>(v2055)
  t141 = extract<39:32>(v2055)
  t142 = extract<31:24>(v2055)
  t143 = extract<23:16>(v2055)
  t144 = extract<15:8>(v2055)
  t145 = extract<63:56>(v2057)
  t146 = extract<55:48>(v2057)
  t147 = extract<47:40>(v2057)
  t148 = extract<39:32>(v2057)
  t149 = extract<31:24>(v2057)
  t150 = extract<23:16>(v2057)
  t151 = extract<15:8>(v2057)
  t152 = extract<63:56>(v2403)
  t153 = extract<55:48>(v2403)
  t154 = extract<47:40>(v2403)
  t155 = extract<39:32>(v2403)
  t156 = extract<31:24>(v2403)
  t157 = extract<23:16>(v2403)
  t158 = extract<15:8>(v2403)
  t159 = extract<63:56>(v2059)
  t160 = extract<55:48>(v2059)
  t161 = extract<47:40>(v2059)
  t162 = extract<39:32>(v2059)
  t163 = extract<31:24>(v2059)
  t164 = extract<23:16>(v2059)
  t165 = extract<15:8>(v2059)
  t166 = extract<63:56>(v2049)
  t167 = extract<55:48>(v2049)
  t168 = extract<47:40>(v2049)
  t169 = extract<39:32>(v2049)
  t170 = extract<31:24>(v2049)
  t171 = extract<23:16>(v2049)
  t172 = extract<15:8>(v2049)
  t173 = extract<63:56>(v3279)
  t174 = extract<55:48>(v3279)
  t175 = extract<47:40>(v3279)
  t176 = extract<39:32>(v3279)
  t177 = extract<31:24>(v3279)
  t178 = extract<23:16>(v3279)
  t179 = extract<15:8>(v3279)
  t180 = extract<63:56>(v4562)
  t181 = extract<55:48>(v4562)
  t182 = extract<47:40>(v4562)
  t183 = extract<39:32>(v4562)
  t184 = extract<31:24>(v4562)
  t185 = extract<23:16>(v4562)
  t186 = extract<15:8>(v4562)
  t187 = extract<63:56>(v4575)
  t188 = extract<55:48>(v4575)
  t189 = extract<47:40>(v4575)
  t190 = extract<39:32>(v4575)
  t191 = extract<31:24>(v4575)
  t192 = extract<23:16>(v4575)
  t193 = extract<15:8>(v4575)
  t194 = extract<63:56>(v4592)
  t195 = extract<55:48>(v4592)
  t196 = extract<47:40>(v4592)
  t197 = extract<39:32>(v4592)
  t198 = extract<31:24>(v4592)
  t199 = extract<23:16>(v4592)
  t200 = extract<15:8>(v4592)
  t201 = extract<63:56>(v4605)
  t202 = extract<55:48>(v4605)
  t203 = extract<47:40>(v4605)
  t204 = extract<39:32>(v4605)
  t205 = extract<31:24>(v4605)
  t206 = extract<23:16>(v4605)
  t207 = extract<15:8>(v4605)
  t208 = extract<63:56>(v4588)
  t209 = extract<55:48>(v4588)
  t210 = extract<47:40>(v4588)
  t211 = extract<39:32>(v4588)
  t212 = extract<31:24>(v4588)
  t213 = extract<23:16>(v4588)
  t214 = extract<15:8>(v4588)
  t215 = (v5315 - v5322)
  t216 = extract<31:0>(v5339)
  t217 = ((v5337 == 1) ? 0x1 : 0x0)
  t218 = (v5413 - v5420)
  t219 = extract<31:0>(v5437)
  t220 = ((v5435 == 1) ? 0x1 : 0x0)
  t221 = extract<63:56>(v5353)
  t222 = extract<55:48>(v5353)
  t223 = extract<47:40>(v5353)
  t224 = extract<39:32>(v5353)
  t225 = extract<31:24>(v5353)
  t226 = extract<23:16>(v5353)
  t227 = extract<15:8>(v5353)
  t228 = (v5511 - v5518)
  t229 = extract<31:0>(v5535)
  t230 = ((v5533 == 1) ? 0x1 : 0x0)
  t231 = (v5439 & v5537)
  t232 = extract<63:56>(v5628)
  t233 = extract<55:48>(v5628)
  t234 = extract<47:40>(v5628)
  t235 = extract<39:32>(v5628)
  t236 = extract<31:24>(v5628)
  t237 = extract<23:16>(v5628)
  t238 = extract<15:8>(v5628)
  t239 = extract<63:56>(v6509)
  t240 = extract<55:48>(v6509)
  t241 = extract<47:40>(v6509)
  t242 = extract<39:32>(v6509)
  t243 = extract<31:24>(v6509)
  t244 = extract<23:16>(v6509)
  t245 = extract<15:8>(v6509)
  t246 = extract<63:56>(v6982)
  t247 = extract<55:48>(v6982)
  t248 = extract<47:40>(v6982)
  t249 = extract<39:32>(v6982)
  t250 = extract<31:24>(v6982)
  t251 = extract<23:16>(v6982)
  t252 = extract<15:8>(v6982)
  t253 = extract<63:56>(v7279)
  t254 = extract<55:48>(v7279)
  t255 = extract<47:40>(v7279)
  t256 = extract<39:32>(v7279)
  t257 = extract<31:24>(v7279)
  t258 = extract<23:16>(v7279)
  t259 = extract<15:8>(v7279)
  t260 = extract<63:56>(v7314)
  t261 = extract<55:48>(v7314)
  t262 = extract<47:40>(v7314)
  t263 = extract<39:32>(v7314)
  t264 = extract<31:24>(v7314)
  t265 = extract<23:16>(v7314)
  t266 = extract<15:8>(v7314)
  t267 = (v7368 & extract<31:0>(v5437))
  t268 = extract<31:0>(v7412)
  t269 = (v7430 + 0x4c069f82)
  t270 = extract<31:0>(v7471)
  t271 = (v7478 + 0xec42ed0f)
  t272 = extract<63:56>(v8073)
  t273 = extract<55:48>(v8073)
  t274 = extract<47:40>(v8073)
  t275 = extract<39:32>(v8073)
  t276 = extract<31:24>(v8073)
  t277 = extract<23:16>(v8073)
  t278 = extract<15:8>(v8073)
  t279 = extract<63:56>(v8049)
  t280 = extract<55:48>(v8049)
  t281 = extract<47:40>(v8049)
  t282 = extract<39:32>(v8049)
  t283 = extract<31:24>(v8049)
  t284 = extract<23:16>(v8049)
  t285 = extract<15:8>(v8049)
  t286 = extract<63:56>(v8071)
  t287 = extract<55:48>(v8071)
  t288 = extract<47:40>(v8071)
  t289 = extract<39:32>(v8071)
  t290 = extract<31:24>(v8071)
  t291 = extract<23:16>(v8071)
  t292 = extract<15:8>(v8071)
  t293 = extract<63:56>(v8057)
  t294 = extract<55:48>(v8057)
  t295 = extract<47:40>(v8057)
  t296 = extract<39:32>(v8057)
  t297 = extract<31:24>(v8057)
  t298 = extract<23:16>(v8057)
  t299 = extract<15:8>(v8057)
  t300 = extract<63:56>(v8089)
  t301 = extract<55:48>(v8089)
  t302 = extract<47:40>(v8089)
  t303 = extract<39:32>(v8089)
  t304 = extract<31:24>(v8089)
  t305 = extract<23:16>(v8089)
  t306 = extract<15:8>(v8089)
  t307 = extract<63:56>(v8079)
  t308 = extract<55:48>(v8079)
  t309 = extract<47:40>(v8079)
  t310 = extract<39:32>(v8079)
  t311 = extract<31:24>(v8079)
  t312 = extract<23:16>(v8079)
  t313 = extract<15:8>(v8079)
  t314 = extract<63:56>(v8087)
  t315 = extract<55:48>(v8087)
  t316 = extract<47:40>(v8087)
  t317 = extract<39:32>(v8087)
  t318 = extract<31:24>(v8087)
  t319 = extract<23:16>(v8087)
  t320 = extract<15:8>(v8087)
  t321 = extract<7:0>(v8037)
  t322 = (extract<31:0>(v8273) * 0xffffffbc)
  t323 = extract<31:24>(v8374)
  t324 = extract<23:16>(v8374)
  t325 = extract<15:8>(v8374)
  t326 = (extract<7:0>(v8374) ^ 0x89)
  t327 = extract<31:0>(v8379)
  t328 = extract<7:0>(v8388)
  t329 = (0x2 * extract<7:0>(v8388))
  t330 = (0x3 * extract<7:0>(v8388))
  t331 = (0x4 * extract<7:0>(v8388))
  t332 = (0x5 * extract<7:0>(v8388))
  t333 = (0x6 * extract<7:0>(v8388))
  t334 = (0x7 * extract<7:0>(v8388))
  t335 = (0x8 * extract<7:0>(v8388))
  t336 = (0x9 * extract<7:0>(v8388))
  t337 = (0xa * extract<7:0>(v8388))
  t338 = (0xb * extract<7:0>(v8388))
  t339 = (0xc * extract<7:0>(v8388))
  t340 = (0xd * extract<7:0>(v8388))
  t341 = (0xe * extract<7:0>(v8388))
  t342 = (0xf * extract<7:0>(v8388))
  t343 = (0x10 * extract<7:0>(v8388))
  t344 = (0x11 * extract<7:0>(v8388))
  t345 = (0x12 * extract<7:0>(v8388))
  t346 = (0x13 * extract<7:0>(v8388))
  t347 = (0x14 * extract<7:0>(v8388))
  t348 = (0x15 * extract<7:0>(v8388))
  t349 = (0x16 * extract<7:0>(v8388))
  t350 = (0x17 * extract<7:0>(v8388))
  t351 = (0x18 * extract<7:0>(v8388))
  t352 = (0x19 * extract<7:0>(v8388))
  t353 = (0x1a * extract<7:0>(v8388))
  t354 = (0x1b * extract<7:0>(v8388))
  t355 = (0x1c * extract<7:0>(v8388))
  t356 = (0x1d * extract<7:0>(v8388))
  t357 = (0x1e * extract<7:0>(v8388))
  t358 = (0x1f * extract<7:0>(v8388))
  t359 = (0x20 * extract<7:0>(v8388))
  t360 = (0x21 * extract<7:0>(v8388))
  t361 = (0x22 * extract<7:0>(v8388))
  t362 = (0x23 * extract<7:0>(v8388))
  t363 = (0x24 * extract<7:0>(v8388))
  t364 = (0x25 * extract<7:0>(v8388))
  t365 = (0x26 * extract<7:0>(v8388))
  t366 = (0x27 * extract<7:0>(v8388))
  t367 = (0x28 * extract<7:0>(v8388))
  t368 = (0x29 * extract<7:0>(v8388))
  t369 = (0x2a * extract<7:0>(v8388))
  t370 = (0x2b * extract<7:0>(v8388))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142aa39ba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14110e5d2: mov rbp, rsp
    rbp = v2770;

    // 0x14110e5dc: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14110e5e4: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14110e5ec: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14110e64b: mov rax, rdi
    rax = v2884;

    // 0x14110e66c: add r8, rdx
    r8 = v2918;

    // 0x14110e68d: mov r8, rdx
    r8 = v2967;

    // 0x14110e6a0: mov rax, rdi
    rax = v2986;

    // 0x14110e6ba: add r11, rdx
    r11 = v3018;

    // 0x14110e6ce: mov rax, rdi
    rax = v2986;

    // 0x14110e6e8: add r11, rdx
    r11 = v3078;

    // 0x14110e71d: mov rax, rdi
    rax = v2986;

    // 0x14110e73b: add r11, rdx
    r11 = v3176;

    // 0x14110e783: xor r8, qword ptr [r12 + 0x150]
    r8 = t1;

    // 0x14110e7a8: mov rsi, rdx
    rsi = v3318;

    // 0x14110e7bc: mov rdi, r9
    rdi = v2796;

    // 0x14110e7c9: sub rcx, rax
    rcx = v3355;

    // 0x14110e7dc: add r11, rax
    r11 = v3381;

    // 0x14110e7e3: add r11, rdx
    r11 = v3389;

    // 0x14110e7ed: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14110e7fe: mov rcx, r14
    rcx = v3420;

    // 0x14110e81d: mov rcx, r9
    rcx = v3473;

    // 0x14110e82b: mov r11, rdx
    r11 = v3486;

    // 0x14110e832: add r11, rax
    r11 = v3458;

    // 0x14110e835: mov r13, r11
    r13 = v3499;

    // 0x14110e838: add r11, rcx
    r11 = v3479;

    // 0x14110e885: mov rcx, r11
    rcx = v3509;

    // 0x14110e8cc: mov r14, qword ptr [rbp - 0x70]
    r14 = v3420;

    // 0x14110e8ec: mov rax, r8
    rax = v3546;

    // 0x14110e985: mov rax, rcx
    rax = v4029;

    // 0x14110e9aa: add rax, rcx
    rax = v4077;

    // 0x14110e9be: mov r8, qword ptr [rbp - 0x70]
    r8 = v3420;

    // 0x14110e9c2: mov rax, r8
    rax = v4110;

    // 0x14110e9c5: xor rax, rdx
    rax = v4108;

    // 0x14110e9cc: mov rcx, rax
    rcx = v4121;

    // 0x14110e9d3: mov rsi, rax
    rsi = v4121;

    // 0x14110e9e0: mov r9, rsi
    r9 = v4150;

    // 0x14110e9ed: mov rdi, r8
    rdi = v4110;

    // 0x14110e9f0: mov r10, r8
    r10 = v4110;

    // 0x14110e9f3: xor rdi, rsi
    rdi = v4159;

    // 0x14110e9fa: mov rcx, rdi
    rcx = v4172;

    // 0x14110ea01: mov rax, rdi
    rax = v4172;

    // 0x14110ea08: shr rax, cl
    rax = v4187;

    // 0x14110ea20: mov rsi, r8
    rsi = v4110;

    // 0x14110ea23: xor rsi, rdx
    rsi = v4216;

    // 0x14110ea2a: mov rcx, rsi
    rcx = v4227;

    // 0x14110ea31: mov rdi, rsi
    rdi = v4227;

    // 0x14110ea8d: mov rsi, r10
    rsi = v4163;

    // 0x14110ea90: xor rsi, rdx
    rsi = v4350;

    // 0x14110ea97: mov rcx, rsi
    rcx = v4361;

    // 0x14110ea9e: mov rdi, rsi
    rdi = v4361;

    // 0x14110eae4: mov rsi, r10
    rsi = v4163;

    // 0x14110eae7: xor rsi, rdx
    rsi = v4456;

    // 0x14110eaee: mov rcx, rsi
    rcx = v4467;

    // 0x14110eaf5: mov rdi, rsi
    rdi = v4467;

    // 0x14110eb20: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x14110eb24: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14110eb2b: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14110eb33: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14110eb3e: mov rdi, qword ptr [rax + 0x50]
    rdi = v2054;

    // 0x14110eb42: mov r15, qword ptr [rax + 0xe8]
    r15 = v2051;

    // 0x14110eb49: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14110eb57: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14110eb6f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2937;

    // 0x14110eb9b: mov rsi, r10
    rsi = v4163;

    // 0x14110eb9e: mov r9, r10
    r9 = v4163;

    // 0x14110eba1: xor r9, rdx
    r9 = v4659;

    // 0x14110eba8: mov rcx, r9
    rcx = v4672;

    // 0x14110ebaf: mov rax, r9
    rax = v4672;

    // 0x14110ebb6: shr rax, cl
    rax = v4687;

    // 0x14110ebc3: mov r11, rsi
    r11 = v4661;

    // 0x14110ebc6: mov r12, rsi
    r12 = v4661;

    // 0x14110ebc9: xor r11, r10
    r11 = v4701;

    // 0x14110ebd0: mov rcx, r11
    rcx = v4714;

    // 0x14110ebd7: mov rsi, r11
    rsi = v4714;

    // 0x14110ebff: mov r10, rcx
    r10 = v4774;

    // 0x14110ec13: mov rdx, r12
    rdx = v4705;

    // 0x14110ec16: xor rdx, rax
    rdx = v4794;

    // 0x14110ec1d: mov rcx, rdx
    rcx = v4805;

    // 0x14110ec24: mov r9, rdx
    r9 = v4805;

    // 0x14110ec5a: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2796;

    // 0x14110ec7e: sub rax, r8
    rax = v4920;

    // 0x14110ec81: imul rax, rcx
    rax = v4922;

    // 0x14110ec85: mov rcx, r10
    rcx = v4781;

    // 0x14110ec98: mov r10, r12
    r10 = v4705;

    // 0x14110ec9b: xor r10, r9
    r10 = v4945;

    // 0x14110eca2: mov rcx, r10
    rcx = v4956;

    // 0x14110eca9: mov r11, r10
    r11 = v4956;

    // 0x14110ecbd: mov r13, qword ptr [rbp - 8]
    r13 = v3026;

    // 0x14110ecf5: mov r10, rdx
    r10 = v5053;

    // 0x14110ed06: mov rdi, r12
    rdi = v4705;

    // 0x14110ed09: xor rdi, rdx
    rdi = v5073;

    // 0x14110ed10: mov rcx, rdi
    rcx = v5084;

    // 0x14110ed17: mov r9, rdi
    r9 = v5084;

    // 0x14110ed2b: add rax, r8
    rax = v4930;

    // 0x14110ed42: add r13, rax
    r13 = v5131;

    // 0x14110ed4f: mov r8, r15
    r8 = v4590;

    // 0x14110ed52: xor r8, rsi
    r8 = t2;

    // 0x14110ed55: imul r8, rsi
    r8 = t3;

    // 0x14110ed59: mov rcx, r8
    rcx = v5180;

    // 0x14110ed5c: shr rcx, 0x3c
    rcx = t4;

    // 0x14110ed60: mov rdx, r8
    rdx = v5180;

    // 0x14110ed63: shr rdx, 0x20
    rdx = t5;

    // 0x14110ed67: shr rdx, cl
    rdx = t6;

    // 0x14110ed74: mov r10, r15
    r10 = v4590;

    // 0x14110ed77: mov rdi, r15
    rdi = v4590;

    // 0x14110ed7a: xor r10, r9
    r10 = t7;

    // 0x14110ed7d: imul r10, r9
    r10 = t8;

    // 0x14110ed81: mov rcx, r10
    rcx = v5222;

    // 0x14110ed84: shr rcx, 0x3c
    rcx = t9;

    // 0x14110ed88: mov rax, r10
    rax = v5222;

    // 0x14110ed8b: shr rax, 0x20
    rax = t10;

    // 0x14110ed8f: shr rax, cl
    rax = t11;

    // 0x14110ed92: xor rdx, r8
    rdx = t12;

    // 0x14110ed95: imul rdx, rsi
    rdx = t13;

    // 0x14110ed99: xor rax, r10
    rax = t14;

    // 0x14110ed9c: imul rax, r9
    rax = t15;

    // 0x14110eda9: mov r14, rbx
    r14 = v4894;

    // 0x14110edc7: mov r15, rsi
    r15 = v5309;

    // 0x14110edca: xor rdx, rax
    rdx = t16;

    // 0x14110eddc: sete sil
    rsi = t17;

    // 0x14110ede0: mov ebx, esi
    rbx = t18;

    // 0x14110edf2: mov r9, rdi
    r9 = v5213;

    // 0x14110edf5: mov rsi, rdi
    rsi = v5213;

    // 0x14110edf8: xor rsi, rdx
    rsi = t19;

    // 0x14110edfb: imul rsi, rdx
    rsi = t20;

    // 0x14110edff: mov rcx, rsi
    rcx = v5364;

    // 0x14110ee02: shr rcx, 0x3c
    rcx = t21;

    // 0x14110ee06: mov r8, rsi
    r8 = v5364;

    // 0x14110ee09: shr r8, 0x20
    r8 = t22;

    // 0x14110ee0d: shr r8, cl
    r8 = t23;

    // 0x14110ee10: xor r8, rsi
    r8 = t24;

    // 0x14110ee13: imul r8, rdx
    r8 = t25;

    // 0x14110ee17: mov edx, ebx
    rdx = t18;

    // 0x14110ee1c: xor r8, rax
    r8 = t26;

    // 0x14110ee2e: sete sil
    rsi = t27;

    // 0x14110ee32: mov edi, esi
    rdi = t28;

    // 0x14110ee44: mov r8, r9
    r8 = v5353;

    // 0x14110ee4e: xor r8, rsi
    r8 = t29;

    // 0x14110ee51: imul r8, rsi
    r8 = t30;

    // 0x14110ee55: mov rcx, r8
    rcx = v5471;

    // 0x14110ee58: shr rcx, 0x3c
    rcx = t31;

    // 0x14110ee5c: mov r10, r8
    r10 = v5471;

    // 0x14110ee5f: shr r10, 0x20
    r10 = t32;

    // 0x14110ee63: shr r10, cl
    r10 = t33;

    // 0x14110ee66: xor r10, r8
    r10 = t34;

    // 0x14110ee69: imul r10, rsi
    r10 = t35;

    // 0x14110ee6d: xor r10, rax
    r10 = t36;

    // 0x14110ee7f: sete sil
    rsi = t37;

    // 0x14110ee83: mov r8d, esi
    r8 = t38;

    // 0x14110ee96: mov r10, r9
    r10 = v5353;

    // 0x14110ee99: xor r10, rsi
    r10 = t39;

    // 0x14110ee9c: imul r10, rsi
    r10 = t40;

    // 0x14110eea0: mov rcx, r10
    rcx = v5558;

    // 0x14110eea3: shr rcx, 0x3c
    rcx = t41;

    // 0x14110eea7: mov r11, r10
    r11 = v5558;

    // 0x14110eeaa: shr r11, 0x20
    r11 = t42;

    // 0x14110eeae: shr r11, cl
    r11 = t43;

    // 0x14110eeb1: mov ecx, edi
    rcx = t28;

    // 0x14110eeb3: and ecx, r8d
    rcx = t44;

    // 0x14110eeb8: mov r8, rcx
    r8 = v5597;

    // 0x14110eec2: xor r11, r10
    r11 = t45;

    // 0x14110eec5: imul r11, rsi
    r11 = t46;

    // 0x14110eec9: xor r11, rax
    r11 = t47;

    // 0x14110eed3: mov rdx, r11
    rdx = v5628;

    // 0x14110eed6: sub rdx, r13
    rdx = t48;

    // 0x14110eedd: sub rdx, r15
    rdx = v5648;

    // 0x14110eeea: mov rsi, r12
    rsi = v4705;

    // 0x14110eeed: mov r11, r12
    r11 = v4705;

    // 0x14110eef0: xor r11, r10
    r11 = v5675;

    // 0x14110eef7: mov rcx, r11
    rcx = v5688;

    // 0x14110eefe: mov rax, r11
    rax = v5688;

    // 0x14110ef12: add rdi, rdx
    rdi = t49;

    // 0x14110ef26: mov r10, r12
    r10 = v4705;

    // 0x14110ef29: xor r10, rdx
    r10 = v5738;

    // 0x14110ef30: mov rcx, r10
    rcx = v5749;

    // 0x14110ef37: mov r11, r10
    r11 = v5749;

    // 0x14110ef4c: mov r8, qword ptr [rbp - 0x80]
    r8 = v3318;

    // 0x14110ef5a: add rbx, r13
    rbx = v5161;

    // 0x14110ef9a: mov r11, r12
    r11 = v4705;

    // 0x14110ef9d: xor r11, r10
    r11 = v5874;

    // 0x14110efa4: mov rcx, r11
    rcx = v5885;

    // 0x14110efab: mov r14, r11
    r14 = v5885;

    // 0x14110efbf: mov r15, qword ptr [rbp - 0x48]
    r15 = v3086;

    // 0x14110efc3: mov r12, qword ptr [rbp - 0x40]
    r12 = v3124;

    // 0x14110effd: mov r14, rsi
    r14 = v5677;

    // 0x14110f000: xor r14, r11
    r14 = v5984;

    // 0x14110f007: mov rcx, r14
    rcx = v5995;

    // 0x14110f00e: mov r12, r14
    r12 = v5995;

    // 0x14110f022: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3233;

    // 0x14110f029: mov r15, qword ptr [rbp - 0x18]
    r15 = v3195;

    // 0x14110f05e: mov r8, rcx
    r8 = v6089;

    // 0x14110f06b: xor rsi, r10
    rsi = v6098;

    // 0x14110f072: mov rcx, rsi
    rcx = v6107;

    // 0x14110f079: mov rdx, rsi
    rdx = v6107;

    // 0x14110f094: mov rax, rdx
    rax = v6147;

    // 0x14110f09a: sub rax, qword ptr [rbp - 0x58]
    rax = v6167;

    // 0x14110f09e: sub rax, rdi
    rax = v6175;

    // 0x14110f0a1: sub rax, r9
    rax = v6183;

    // 0x14110f0b5: add rbx, r9
    rbx = v6209;

    // 0x14110f0bc: mov r9, r8
    r9 = v6096;

    // 0x14110f0cc: add rbx, rcx
    rbx = v6233;

    // 0x14110f0d3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4872;

    // 0x14110f0da: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4562;

    // 0x14110f0fe: mov rdx, rsi
    rdx = v6262;

    // 0x14110f101: add rax, rsi
    rax = v6262;

    // 0x14110f104: mov rsi, rcx
    rsi = v6276;

    // 0x14110f107: sub rsi, rdx
    rsi = t50;

    // 0x14110f114: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2796;

    // 0x14110f12b: add rdx, rsi
    rdx = v6292;

    // 0x14110f13f: add rdi, rsi
    rdi = t51;

    // 0x14110f142: mov r15, qword ptr [rbp - 8]
    r15 = v5053;

    // 0x14110f146: mov rsi, r15
    rsi = v6354;

    // 0x14110f149: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4907;

    // 0x14110f150: or rsi, r14
    rsi = v6358;

    // 0x14110f157: imul rdx, rsi
    rdx = v6321;

    // 0x14110f15b: add rax, rdx
    rax = t52;

    // 0x14110f15e: sub rcx, rdx
    rcx = t53;

    // 0x14110f161: sub rdi, rdx
    rdi = t54;

    // 0x14110f164: mov r10, qword ptr [rbp - 0xe0]
    r10 = v5597;

    // 0x14110f16b: mov rsi, r10
    rsi = v6406;

    // 0x14110f16e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5296;

    // 0x14110f175: or rsi, r8
    rsi = v6410;

    // 0x14110f17c: mov rdx, rcx
    rdx = v6390;

    // 0x14110f183: sub rdi, rdx
    rdi = v6398;

    // 0x14110f190: add rsi, rdi
    rsi = t55;

    // 0x14110f193: add rax, rdx
    rax = v6382;

    // 0x14110f196: sub rcx, rdx
    rcx = v6390;

    // 0x14110f199: mov r12, qword ptr [rbp - 0x10]
    r12 = v5824;

    // 0x14110f1a1: add rax, rsi
    rax = v6454;

    // 0x14110f1a4: sub rcx, rsi
    rcx = v6462;

    // 0x14110f1a7: mov r11, r9
    r11 = v6229;

    // 0x14110f1b2: add rcx, rax
    rcx = v6476;

    // 0x14110f1c0: mov rsi, rax
    rsi = v6517;

    // 0x14110f1c3: or rsi, rdx
    rsi = v6519;

    // 0x14110f1c6: add rdx, rax
    rdx = v6519;

    // 0x14110f1cc: lea rdi, [rax + rsi]
    rdi = v6538;

    // 0x14110f1f2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3401;

    // 0x14110f1f9: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4089;

    // 0x14110f215: or rsi, r9
    rsi = v6615;

    // 0x14110f218: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5029;

    // 0x14110f22c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4575;

    // 0x14110f233: sub rdx, rsi
    rdx = v6642;

    // 0x14110f236: or r10, r11
    r10 = v6492;

    // 0x14110f239: mov r11, r8
    r11 = v6410;

    // 0x14110f23c: or r11, r12
    r11 = v6470;

    // 0x14110f23f: mov r8, r10
    r8 = v6652;

    // 0x14110f242: or r8, r11
    r8 = v6661;

    // 0x14110f252: mov r9, qword ptr [rbp - 0x78]
    r9 = v2673;

    // 0x14110f25d: setne cl
    rcx = t56;

    // 0x14110f260: or cl, al
    rcx = t56;

    // 0x14110f262: and cl, dil
    rcx = t57;

    // 0x14110f268: or rcx, r8
    rcx = v6670;

    // 0x14110f273: add rdx, rsi
    rdx = v6622;

    // 0x14110f27a: mov rax, qword ptr [rbp - 0x128]
    rax = v4326;

    // 0x14110f288: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4635;

    // 0x14110f292: or r11, r14
    r11 = v6358;

    // 0x14110f295: or r11, r10
    r11 = v6794;

    // 0x14110f298: or rcx, r15
    rcx = v6787;

    // 0x14110f29e: mov rax, rcx
    rax = v6815;

    // 0x14110f2ab: imul rcx, rax
    rcx = v6824;

    // 0x14110f2bc: imul rsi, qword ptr [rbp - 0x60]
    rsi = v2792;

    // 0x14110f2c8: mov rdx, r9
    rdx = v6693;

    // 0x14110f2ec: mov rax, qword ptr [rbp - 0xc8]
    rax = v4872;

    // 0x14110f2f3: mov rsi, rax
    rsi = v6888;

    // 0x14110f2f6: mov r9, qword ptr [rbp - 0x100]
    r9 = v5353;

    // 0x14110f307: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4622;

    // 0x14110f31f: add rcx, r9
    rcx = v6892;

    // 0x14110f322: sub rdi, r9
    rdi = t58;

    // 0x14110f333: add rdi, r9
    rdi = v6936;

    // 0x14110f336: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6950;

    // 0x14110f33b: add rcx, rdi
    rcx = t59;

    // 0x14110f33e: sub r9, rdi
    r9 = t60;

    // 0x14110f345: add r9, rcx
    r9 = v6962;

    // 0x14110f348: mov r8, rdx
    r8 = v6855;

    // 0x14110f35c: imul rdi, qword ptr [rbp - 0xd0]
    rdi = t61;

    // 0x14110f371: add rdi, r10
    rdi = t62;

    // 0x14110f378: mov rdx, rax
    rdx = v6888;

    // 0x14110f3a5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3420;

    // 0x14110f3bb: mov rcx, rdx
    rcx = v7055;

    // 0x14110f3c2: add rcx, r14
    rcx = v7051;

    // 0x14110f3d2: mov rax, qword ptr [rbp - 0xd8]
    rax = v3233;

    // 0x14110f3d9: add rax, r9
    rax = v7085;

    // 0x14110f3dc: add rax, rdx
    rax = v7087;

    // 0x14110f3df: imul rax, qword ptr [rbp - 0x38]
    rax = v7095;

    // 0x14110f3e8: mov r14, rdx
    r14 = v7075;

    // 0x14110f3ee: add r14, rsi
    r14 = v7113;

    // 0x14110f3f1: add rdx, r9
    rdx = v7081;

    // 0x14110f3f4: add rcx, rax
    rcx = v7103;

    // 0x14110f3fa: mov r9, r14
    r9 = v7121;

    // 0x14110f402: sub rdx, r9
    rdx = v7145;

    // 0x14110f40c: add rcx, r9
    rcx = v7137;

    // 0x14110f40f: sub r14, r9
    r14 = v7121;

    // 0x14110f417: add rcx, rdx
    rcx = v7175;

    // 0x14110f41a: sub r14, rdx
    r14 = v7183;

    // 0x14110f422: add r14, rcx
    r14 = v7195;

    // 0x14110f42c: add r10, qword ptr [rbp - 0xd0]
    r10 = t63;

    // 0x14110f433: or r11, qword ptr [rbp - 8]
    r11 = v6801;

    // 0x14110f437: sub r10, rdi
    r10 = v7234;

    // 0x14110f43a: imul r10, r11
    r10 = v7249;

    // 0x14110f43e: add rdi, rbx
    rdi = v6859;

    // 0x14110f44e: add rax, r10
    rax = t64;

    // 0x14110f458: mov rax, qword ptr [rbp - 0x160]
    rax = v3279;

    // 0x14110f45f: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4605;

    // 0x14110f466: sub rcx, rax
    rcx = t65;

    // 0x14110f46e: add rcx, rax
    rcx = v7298;

    // 0x14110f48d: mov eax, dword ptr [rbp - 0x8c]
    rax = t66;

    // 0x14110f496: mov r10d, dword ptr [rbp - 0x94]
    r10 = t67;

    // 0x14110f49d: and r10d, dword ptr [rbp - 0x90]
    r10 = t68;

    // 0x14110f4a7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4549;

    // 0x14110f4ab: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x14110f4cd: add rdx, qword ptr [rbp - 0x130]
    rdx = t69;

    // 0x14110f4de: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5296;

    // 0x14110f4e9: mov edi, edx
    rdi = t70;

    // 0x14110f4eb: sub edi, esi
    rdi = t70;

    // 0x14110f4ed: add edi, r8d
    rdi = t71;

    // 0x14110f501: shr rdx, 0x20
    rdx = t72;

    // 0x14110f505: sub edx, eax
    rdx = t73;

    // 0x14110f507: add edx, r8d
    rdx = t74;

    // 0x14110f58d: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x14110f5ca: mov r12, r14
    r12 = v7657;

    // 0x14110f617: add rax, r13
    rax = v7841;

    // 0x14110f61a: imul rax, qword ptr [rbp - 0xb8]
    rax = v7843;

    // 0x14110f637: sub r13, rdx
    r13 = v7855;

    // 0x14110f64c: sub r13, rsi
    r13 = v7877;

    // 0x14110f661: sub r13, rdi
    r13 = v7899;

    // 0x14110f67e: add r15, qword ptr [rbp - 0x50]
    r15 = v2794;

    // 0x14110f685: add r15, rdx
    r15 = v7953;

    // 0x14110f688: add r15, rsi
    r15 = v7961;

    // 0x14110f68b: add r15, rdi
    r15 = v7969;

    // 0x14110f68e: add r15, r8
    r15 = v7977;

    // 0x14110f6a9: pop rbp
    rbp = v2057;

    // 0x1403e49bb: mov rsp, r12
    rsp = v7757;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6509;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6757;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v6982;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7215;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7279;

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
    rdx = v7314;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14004b841: mov r12, r9
    r12 = v8067;

    // 0x14004b844: mov r14, r8
    r14 = v8043;

    // 0x14004b847: mov r13, rdx
    r13 = v8093;

    // 0x14004b84e: movabs rbx, 0xaadba254931fb033
    rbx = 0xaadba254931fb033;

    // 0x14004b862: imul rdx, rax
    rdx = t75;

    // 0x14004b866: mov rbp, rdx
    rbp = v8233;

    // 0x14004b869: shr rbp, 0x20
    rbp = t76;

    // 0x14004b86d: mov rcx, rdx
    rcx = v8233;

    // 0x14004b870: shr rcx, 0x3c
    rcx = t77;

    // 0x14004b874: shr rbp, cl
    rbp = t78;

    // 0x14004b877: xor rbp, rdx
    rbp = t79;

    // 0x14004b87a: imul rbp, rax
    rbp = t80;

    // 0x14004b87e: xor rbp, r13
    rbp = t81;

    // 0x14004b881: lea r15, [rsp + 0x60]
    r15 = 0x7fff001fea00;

    // 0x14004b88d: lea rdi, [rsp + 0x50]
    rdi = 0x7fff001fe9f0;

    // 0x14004b8b2: imul rax, rbp
    rax = t82;

    // 0x14004b8c0: xor rcx, r13
    rcx = t83;

    // 0x14004b8c3: xor rcx, rax
    rcx = t84;

    // 0x14004b8c6: imul edx, ebp, -0x44
    rdx = t85;

    // 0x14004b8c9: xor dl, 0x89
    rdx = t86;

    // 0x14004b8d6: imul rax, rbp
    rax = t87;

    // 0x14004b8e1: sub r9, rax
    r9 = t88;

    // 0x14004b8eb: xor r8d, r8d
    r8 = 0x0;

    // 0x14004b8ee: call r9
    rsp = 0x7fff001fe998;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t89;
    *(uint8_t*)0x7fff001fee4e = t90;
    *(uint8_t*)0x7fff001fee4d = t91;
    *(uint8_t*)0x7fff001fee4c = t92;
    *(uint8_t*)0x7fff001fee4b = t93;
    *(uint8_t*)0x7fff001fee4a = t94;
    *(uint8_t*)0x7fff001fee49 = t95;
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
    *(uint8_t*)0x7fff001fee77 = t96;
    *(uint8_t*)0x7fff001fee76 = t97;
    *(uint8_t*)0x7fff001fee75 = t98;
    *(uint8_t*)0x7fff001fee74 = t99;
    *(uint8_t*)0x7fff001fee73 = t100;
    *(uint8_t*)0x7fff001fee72 = t101;
    *(uint8_t*)0x7fff001fee71 = t102;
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
    *(uint8_t*)0x7fff001fee97 = t103;
    *(uint8_t*)0x7fff001fee96 = t104;
    *(uint8_t*)0x7fff001fee95 = t105;
    *(uint8_t*)0x7fff001fee94 = t106;
    *(uint8_t*)0x7fff001fee93 = t107;
    *(uint8_t*)0x7fff001fee92 = t108;
    *(uint8_t*)0x7fff001fee91 = t109;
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
    *(uint8_t*)0x7fff001feecf = t110;
    *(uint8_t*)0x7fff001feece = t111;
    *(uint8_t*)0x7fff001feecd = t112;
    *(uint8_t*)0x7fff001feecc = t113;
    *(uint8_t*)0x7fff001feecb = t114;
    *(uint8_t*)0x7fff001feeca = t115;
    *(uint8_t*)0x7fff001feec9 = t116;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t117;
    *(uint8_t*)0x7fff001fee26 = t118;
    *(uint8_t*)0x7fff001fee25 = t119;
    *(uint8_t*)0x7fff001fee24 = t120;
    *(uint8_t*)0x7fff001fee23 = t121;
    *(uint8_t*)0x7fff001fee22 = t122;
    *(uint8_t*)0x7fff001fee21 = t123;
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
    *(uint8_t*)0x7fff001fef2f = t124;
    *(uint8_t*)0x7fff001fef2e = t125;
    *(uint8_t*)0x7fff001fef2d = t126;
    *(uint8_t*)0x7fff001fef2c = t127;
    *(uint8_t*)0x7fff001fef2b = t128;
    *(uint8_t*)0x7fff001fef2a = t129;
    *(uint8_t*)0x7fff001fef29 = t130;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t131;
    *(uint8_t*)0x7fff001fef3e = t132;
    *(uint8_t*)0x7fff001fef3d = t133;
    *(uint8_t*)0x7fff001fef3c = t134;
    *(uint8_t*)0x7fff001fef3b = t135;
    *(uint8_t*)0x7fff001fef3a = t136;
    *(uint8_t*)0x7fff001fef39 = t137;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t138;
    *(uint8_t*)0x7fff001fef46 = t139;
    *(uint8_t*)0x7fff001fef45 = t140;
    *(uint8_t*)0x7fff001fef44 = t141;
    *(uint8_t*)0x7fff001fef43 = t142;
    *(uint8_t*)0x7fff001fef42 = t143;
    *(uint8_t*)0x7fff001fef41 = t144;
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
    *(uint8_t*)0x7fff001fef67 = t145;
    *(uint8_t*)0x7fff001fef66 = t146;
    *(uint8_t*)0x7fff001fef65 = t147;
    *(uint8_t*)0x7fff001fef64 = t148;
    *(uint8_t*)0x7fff001fef63 = t149;
    *(uint8_t*)0x7fff001fef62 = t150;
    *(uint8_t*)0x7fff001fef61 = t151;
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
    *(uint8_t*)0x7fff001fef97 = t152;
    *(uint8_t*)0x7fff001fef96 = t153;
    *(uint8_t*)0x7fff001fef95 = t154;
    *(uint8_t*)0x7fff001fef94 = t155;
    *(uint8_t*)0x7fff001fef93 = t156;
    *(uint8_t*)0x7fff001fef92 = t157;
    *(uint8_t*)0x7fff001fef91 = t158;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t159;
    *(uint8_t*)0x7fff001fef9e = t160;
    *(uint8_t*)0x7fff001fef9d = t161;
    *(uint8_t*)0x7fff001fef9c = t162;
    *(uint8_t*)0x7fff001fef9b = t163;
    *(uint8_t*)0x7fff001fef9a = t164;
    *(uint8_t*)0x7fff001fef99 = t165;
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
    *(uint8_t*)0x7fff001fefb7 = t166;
    *(uint8_t*)0x7fff001fefb6 = t167;
    *(uint8_t*)0x7fff001fefb5 = t168;
    *(uint8_t*)0x7fff001fefb4 = t169;
    *(uint8_t*)0x7fff001fefb3 = t170;
    *(uint8_t*)0x7fff001fefb2 = t171;
    *(uint8_t*)0x7fff001fefb1 = t172;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403a3fb2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142aa39cb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142aa39dc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14110e5d1: push rbp
    *(uint8_t*)0x7fff001fee37 = t145;
    *(uint8_t*)0x7fff001fee36 = t146;
    *(uint8_t*)0x7fff001fee35 = t147;
    *(uint8_t*)0x7fff001fee34 = t148;
    *(uint8_t*)0x7fff001fee33 = t149;
    *(uint8_t*)0x7fff001fee32 = t150;
    *(uint8_t*)0x7fff001fee31 = t151;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14110e60d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf5b221aedc71d7f0;

    // 0x14110e613: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x14110e622: cmp r9, rax
    *(bytes<0>*)<sym> = 0x16c5c18e73d713a;

    // 0x14110e629: mov dword ptr [rbp - 0x10], edi
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x14110e636: cmp r9, rax
    *(bytes<0>*)<sym> = 0x16c5c18e73d7139;

    // 0x14110e668: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x14110e66f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0xdf;
    *(uint8_t*)0x7fff001fee16 = 0xbd;
    *(uint8_t*)0x7fff001fee15 = 0xfe;
    *(uint8_t*)0x7fff001fee14 = 0x77;
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x14110e6bd: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3026;

    // 0x14110e6eb: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3086;

    // 0x14110e70c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3124;

    // 0x14110e737: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x14110e73e: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x6e;
    *(uint8_t*)0x7fff001fee1e = 0x14;
    *(uint8_t*)0x7fff001fee1d = 0x73;
    *(uint8_t*)0x7fff001fee1c = 0xe;
    *(uint64_t*)0x7fff001fee18 = v3195;

    // 0x14110e75f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x13;
    *(uint8_t*)0x7fff001fed59 = 0x44;
    *(uint64_t*)0x7fff001fed58 = v3233;

    // 0x14110e78b: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t173;
    *(uint8_t*)0x7fff001fecd6 = t174;
    *(uint8_t*)0x7fff001fecd5 = t175;
    *(uint8_t*)0x7fff001fecd4 = t176;
    *(uint8_t*)0x7fff001fecd3 = t177;
    *(uint8_t*)0x7fff001fecd2 = t178;
    *(uint8_t*)0x7fff001fecd1 = t179;
    *(uint64_t*)0x7fff001fecd0 = v3279;

    // 0x14110e7a2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf3673bc32dbc0f6c;

    // 0x14110e7ab: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3318;

    // 0x14110e7bf: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xce;
    *(uint8_t*)0x7fff001fed8e = 0xab;
    *(uint8_t*)0x7fff001fed8d = 0x5d;
    *(uint8_t*)0x7fff001fed8c = 0x5c;
    *(uint8_t*)0x7fff001fed8b = 0xb6;
    *(uint8_t*)0x7fff001fed8a = 0xa9;
    *(uint8_t*)0x7fff001fed89 = 0xa;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x14110e7e6: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xeb;
    *(uint8_t*)0x7fff001fecf6 = 0x1b;
    *(uint8_t*)0x7fff001fecf5 = 0x32;
    *(uint8_t*)0x7fff001fecf4 = 0x71;
    *(uint8_t*)0x7fff001fecf3 = 0x66;
    *(uint8_t*)0x7fff001fecf2 = 0x69;
    *(uint8_t*)0x7fff001fecf1 = 0x8;
    *(uint64_t*)0x7fff001fecf0 = v3401;

    // 0x14110e7f5: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3420;

    // 0x14110e812: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3458;

    // 0x14110e83b: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14110e899: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e8a1: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e8f6: cmp qword ptr [rbp - 0x28], r13
    *(bytes<0>*)<sym> = v3458;

    // 0x14110e8fe: cmp r8, r13
    *(bytes<0>*)<sym> = v3546;

    // 0x14110e90d: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e91f: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e940: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e94e: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e97a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xea;
    *(uint8_t*)0x7fff001fece6 = 0x23;
    *(uint8_t*)0x7fff001fece5 = 0x34;
    *(uint8_t*)0x7fff001fece4 = 0x64;
    *(uint8_t*)0x7fff001fece3 = 0xa2;
    *(uint8_t*)0x7fff001fece2 = 0x15;
    *(uint8_t*)0x7fff001fece1 = 0x53;
    *(uint64_t*)0x7fff001fece0 = v4029;

    // 0x14110e9ad: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x4;
    *(uint8_t*)0x7fff001fecf9 = 0xb8;
    *(uint64_t*)0x7fff001fecf8 = v4089;

    // 0x14110ea45: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x6d;
    *(uint8_t*)0x7fff001fecde = 0x51;
    *(uint8_t*)0x7fff001fecdd = 0x4a;
    *(uint8_t*)0x7fff001fecdc = 0xbd;
    *(uint8_t*)0x7fff001fecdb = 0x9f;
    *(uint8_t*)0x7fff001fecda = 0xbe;
    *(uint8_t*)0x7fff001fecd9 = 0x92;
    *(uint64_t*)0x7fff001fecd8 = v4267;

    // 0x14110ea6a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5651fe198924446f;

    // 0x14110ea71: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4326;

    // 0x14110ea7d: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x14110eac0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x58865a63f9f095a4;

    // 0x14110eac7: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4432;

    // 0x14110ead4: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x14110eb1d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4e630a177c31cd59;

    // 0x14110eb27: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x13;
    *(uint8_t*)0x7fff001fee0e = 0x38;
    *(uint8_t*)0x7fff001fee0d = 0xac;
    *(uint8_t*)0x7fff001fee0c = 0x52;
    *(uint8_t*)0x7fff001fee0b = 0x14;
    *(uint8_t*)0x7fff001fee0a = 0x7b;
    *(uint8_t*)0x7fff001fee09 = 0x30;
    *(uint64_t*)0x7fff001fee08 = v4549;

    // 0x14110eb2f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t180;
    *(uint8_t*)0x7fff001fedfe = t181;
    *(uint8_t*)0x7fff001fedfd = t182;
    *(uint8_t*)0x7fff001fedfc = t183;
    *(uint8_t*)0x7fff001fedfb = t184;
    *(uint8_t*)0x7fff001fedfa = t185;
    *(uint8_t*)0x7fff001fedf9 = t186;
    *(uint64_t*)0x7fff001fedf8 = v4562;

    // 0x14110eb37: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t187;
    *(uint8_t*)0x7fff001fed26 = t188;
    *(uint8_t*)0x7fff001fed25 = t189;
    *(uint8_t*)0x7fff001fed24 = t190;
    *(uint8_t*)0x7fff001fed23 = t191;
    *(uint8_t*)0x7fff001fed22 = t192;
    *(uint8_t*)0x7fff001fed21 = t193;
    *(uint64_t*)0x7fff001fed20 = v4575;

    // 0x14110eb50: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t194;
    *(uint8_t*)0x7fff001fed66 = t195;
    *(uint8_t*)0x7fff001fed65 = t196;
    *(uint8_t*)0x7fff001fed64 = t197;
    *(uint8_t*)0x7fff001fed63 = t198;
    *(uint8_t*)0x7fff001fed62 = t199;
    *(uint8_t*)0x7fff001fed61 = t200;
    *(uint64_t*)0x7fff001fed60 = v4592;

    // 0x14110eb5e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t201;
    *(uint8_t*)0x7fff001fecee = t202;
    *(uint8_t*)0x7fff001feced = t203;
    *(uint8_t*)0x7fff001fecec = t204;
    *(uint8_t*)0x7fff001feceb = t205;
    *(uint8_t*)0x7fff001fecea = t206;
    *(uint8_t*)0x7fff001fece9 = t207;
    *(uint64_t*)0x7fff001fece8 = v4605;

    // 0x14110eb77: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4622;

    // 0x14110eb82: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4635;

    // 0x14110ec02: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x97;
    *(uint8_t*)0x7fff001fed46 = 0x36;
    *(uint8_t*)0x7fff001fed45 = 0xf1;
    *(uint8_t*)0x7fff001fed44 = 0x10;
    *(uint8_t*)0x7fff001fed43 = 0xd6;
    *(uint8_t*)0x7fff001fed42 = 0xc;
    *(uint8_t*)0x7fff001fed41 = 0xae;
    *(uint64_t*)0x7fff001fed40 = v4774;

    // 0x14110ec45: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xf3;
    *(uint8_t*)0x7fff001fed3e = 0x99;
    *(uint8_t*)0x7fff001fed3d = 0x2f;
    *(uint8_t*)0x7fff001fed3c = 0x70;
    *(uint8_t*)0x7fff001fed3b = 0x9a;
    *(uint8_t*)0x7fff001fed3a = 0x86;
    *(uint8_t*)0x7fff001fed39 = 0xe1;
    *(uint64_t*)0x7fff001fed38 = v4854;

    // 0x14110ec4f: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4872;

    // 0x14110ec6d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4907;

    // 0x14110ecc1: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001ff037 = t208;
    *(uint8_t*)0x7fff001ff036 = t209;
    *(uint8_t*)0x7fff001ff035 = t210;
    *(uint8_t*)0x7fff001ff034 = t211;
    *(uint8_t*)0x7fff001ff033 = t212;
    *(uint8_t*)0x7fff001ff032 = t213;
    *(uint8_t*)0x7fff001ff031 = t214;
    *(uint64_t*)0x7fff001ff030 = v4588;

    // 0x14110ece1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x92;
    *(uint8_t*)0x7fff001fed4e = 0xa8;
    *(uint8_t*)0x7fff001fed4d = 0xfc;
    *(uint8_t*)0x7fff001fed4c = 0x60;
    *(uint8_t*)0x7fff001fed4b = 0x8f;
    *(uint8_t*)0x7fff001fed4a = 0x6b;
    *(uint8_t*)0x7fff001fed49 = 0x48;
    *(uint64_t*)0x7fff001fed48 = v5029;

    // 0x14110ecf8: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5053;

    // 0x14110edbc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5296;

    // 0x14110edd9: cmp rdx, rcx
    *(bytes<0>*)<sym> = t215;

    // 0x14110ede0: mov ebx, esi
    *(bytes<0>*)<sym> = t216;

    // 0x14110ede2: mov dword ptr [rbp - 0x94], esi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t217;
    *(uint32_t*)0x7fff001fed9c = t216;

    // 0x14110ee2b: cmp r8, rcx
    *(bytes<0>*)<sym> = t218;

    // 0x14110ee32: mov edi, esi
    *(bytes<0>*)<sym> = t219;

    // 0x14110ee34: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t220;
    *(uint32_t*)0x7fff001feda0 = t219;

    // 0x14110ee47: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t221;
    *(uint8_t*)0x7fff001fed36 = t222;
    *(uint8_t*)0x7fff001fed35 = t223;
    *(uint8_t*)0x7fff001fed34 = t224;
    *(uint8_t*)0x7fff001fed33 = t225;
    *(uint8_t*)0x7fff001fed32 = t226;
    *(uint8_t*)0x7fff001fed31 = t227;
    *(uint64_t*)0x7fff001fed30 = v5353;

    // 0x14110ee7c: cmp r10, rcx
    *(bytes<0>*)<sym> = t228;

    // 0x14110ee83: mov r8d, esi
    *(bytes<0>*)<sym> = t229;

    // 0x14110ee86: mov dword ptr [rbp - 0x8c], esi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t230;
    *(uint32_t*)0x7fff001feda4 = t229;

    // 0x14110eeb3: and ecx, r8d
    *(bytes<0>*)<sym> = t231;

    // 0x14110eebb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5597;

    // 0x14110eecc: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t232;
    *(uint8_t*)0x7fff001fed06 = t233;
    *(uint8_t*)0x7fff001fed05 = t234;
    *(uint8_t*)0x7fff001fed04 = t235;
    *(uint8_t*)0x7fff001fed03 = t236;
    *(uint8_t*)0x7fff001fed02 = t237;
    *(uint8_t*)0x7fff001fed01 = t238;
    *(uint64_t*)0x7fff001fed00 = v5628;

    // 0x14110eed9: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v5313;

    // 0x14110ef6d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5824;

    // 0x14110ef84: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x48224f7d3b4fe1de;

    // 0x14110ef8a: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14110efc7: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x1;
    *(uint8_t*)0x7fff001ff02b = 0x40;
    *(uint8_t*)0x7fff001ff02a = 0x32;
    *(uint8_t*)0x7fff001ff029 = 0xd5;
    *(uint64_t*)0x7fff001ff028 = v5918;

    // 0x14110efe7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5404f43ec46e1d67;

    // 0x14110efed: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x14110f02d: mov qword ptr [rcx + r15], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x1;
    *(uint8_t*)0x7fff001ff023 = 0x40;
    *(uint8_t*)0x7fff001ff022 = 0x13;
    *(uint8_t*)0x7fff001ff021 = 0x44;
    *(uint64_t*)0x7fff001ff020 = v6026;

    // 0x14110f045: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x50548675ec0c67b;

    // 0x14110f08d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x1f;
    *(uint8_t*)0x7fff001fed2e = 0xdc;
    *(uint8_t*)0x7fff001fed2d = 0x35;
    *(uint8_t*)0x7fff001fed2c = 0x8a;
    *(uint8_t*)0x7fff001fed2b = 0xb4;
    *(uint8_t*)0x7fff001fed2a = 0x31;
    *(uint8_t*)0x7fff001fed29 = 0xc8;
    *(uint64_t*)0x7fff001fed28 = v6147;

    // 0x14110f0cf: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x56;
    *(uint8_t*)0x7fff001fedde = 0x7d;
    *(uint8_t*)0x7fff001feddd = 0x7d;
    *(uint8_t*)0x7fff001feddc = 0x5d;
    *(uint8_t*)0x7fff001feddb = 0x8b;
    *(uint8_t*)0x7fff001fedda = 0x4c;
    *(uint8_t*)0x7fff001fedd9 = 0xb9;
    *(uint64_t*)0x7fff001fedd8 = v6241;

    // 0x14110f153: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6360;

    // 0x14110f178: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6412;

    // 0x14110f1aa: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6229;

    // 0x14110f1da: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xfffffffffff80001;

    // 0x14110f1e1: cmp rdx, rdi
    *(bytes<0>*)<sym> = v6530;

    // 0x14110f200: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0xb8;
    *(uint64_t*)0x7fff001ff008 = v6593;

    // 0x14110f256: mov qword ptr [r9], rbx
    *(uint8_t*)0x7fff001fee47 = 0x56;
    *(uint8_t*)0x7fff001fee46 = 0x7d;
    *(uint8_t*)0x7fff001fee45 = 0x7d;
    *(uint8_t*)0x7fff001fee44 = 0x5d;
    *(uint8_t*)0x7fff001fee43 = 0x8b;
    *(uint8_t*)0x7fff001fee42 = 0x4c;
    *(uint8_t*)0x7fff001fee41 = 0xb9;
    *(uint64_t*)0x7fff001fee40 = v6241;

    // 0x14110f259: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t239;
    *(uint8_t*)0x7fff001fee4e = t240;
    *(uint8_t*)0x7fff001fee4d = t241;
    *(uint8_t*)0x7fff001fee4c = t242;
    *(uint8_t*)0x7fff001fee4b = t243;
    *(uint8_t*)0x7fff001fee4a = t244;
    *(uint8_t*)0x7fff001fee49 = t245;
    *(uint64_t*)0x7fff001fee48 = v6509;

    // 0x14110f26b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6735;

    // 0x14110f276: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6757;

    // 0x14110f2c1: mov qword ptr [r9 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6840;

    // 0x14110f2e5: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x51;
    *(uint8_t*)0x7fff001fedd6 = 0x5e;
    *(uint8_t*)0x7fff001fedd5 = 0x62;
    *(uint8_t*)0x7fff001fedd4 = 0x8a;
    *(uint8_t*)0x7fff001fedd3 = 0xdf;
    *(uint8_t*)0x7fff001fedd2 = 0x71;
    *(uint8_t*)0x7fff001fedd1 = 0x13;
    *(uint64_t*)0x7fff001fedd0 = v6868;

    // 0x14110f34b: mov qword ptr [rdx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t246;
    *(uint8_t*)0x7fff001fef2e = t247;
    *(uint8_t*)0x7fff001fef2d = t248;
    *(uint8_t*)0x7fff001fef2c = t249;
    *(uint8_t*)0x7fff001fef2b = t250;
    *(uint8_t*)0x7fff001fef2a = t251;
    *(uint8_t*)0x7fff001fef29 = t252;
    *(uint64_t*)0x7fff001fef28 = v6982;

    // 0x14110f425: mov qword ptr [r8 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1;
    *(uint8_t*)0x7fff001fef33 = 0x40;
    *(uint8_t*)0x7fff001fef32 = 0x13;
    *(uint8_t*)0x7fff001fef31 = 0x44;
    *(uint64_t*)0x7fff001fef30 = v7215;

    // 0x14110f451: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t253;
    *(uint8_t*)0x7fff001fef46 = t254;
    *(uint8_t*)0x7fff001fef45 = t255;
    *(uint8_t*)0x7fff001fef44 = t256;
    *(uint8_t*)0x7fff001fef43 = t257;
    *(uint8_t*)0x7fff001fef42 = t258;
    *(uint8_t*)0x7fff001fef41 = t259;
    *(uint64_t*)0x7fff001fef40 = v7279;

    // 0x14110f471: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t260;
    *(uint8_t*)0x7fff001fefb6 = t261;
    *(uint8_t*)0x7fff001fefb5 = t262;
    *(uint8_t*)0x7fff001fefb4 = t263;
    *(uint8_t*)0x7fff001fefb3 = t264;
    *(uint8_t*)0x7fff001fefb2 = t265;
    *(uint8_t*)0x7fff001fefb1 = t266;
    *(uint64_t*)0x7fff001fefb0 = v7314;

    // 0x14110f48a: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x14110f48d: mov eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t229;

    // 0x14110f496: mov r10d, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t216;

    // 0x14110f49d: and r10d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t267;

    // 0x14110f4e9: mov edi, edx
    *(bytes<0>*)<sym> = t268;

    // 0x14110f4ed: add edi, r8d
    *(bytes<0>*)<sym> = t269;

    // 0x14110f505: sub edx, eax
    *(bytes<0>*)<sym> = t270;

    // 0x14110f507: add edx, r8d
    *(bytes<0>*)<sym> = t271;

    // 0x14110f53a: mov dword ptr [rbp - 0x18], ebx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14110f591: mov dword ptr [r14 + 0x198], r12d
    *(uint32_t*)0x7fff001fefd8 = 0x7912447f;

    // 0x14110f5cd: mov dword ptr [r14 + 0x19c], r8d
    *(uint32_t*)0x7fff001fefdc = 0xc689a36c;

    // 0x14110f5dc: mov dword ptr [r14 + 0x1a0], esi
    *(uint32_t*)0x7fff001fefe0 = 0xb3f9607e;

    // 0x14110f5ea: mov dword ptr [r14 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x13bd12f1;

    // 0x14110f606: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7822;

    // 0x1403e49be: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x1403e49c3;

    // 0x1403e49cb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x1403e49cf;

    // 0x14004b82e: push r15
    *(uint8_t*)0x7fff001feff7 = t272;
    *(uint8_t*)0x7fff001feff6 = t273;
    *(uint8_t*)0x7fff001feff5 = t274;
    *(uint8_t*)0x7fff001feff4 = t275;
    *(uint8_t*)0x7fff001feff3 = t276;
    *(uint8_t*)0x7fff001feff2 = t277;
    *(uint8_t*)0x7fff001feff1 = t278;
    *(uint64_t*)0x7fff001feff0 = v8073;

    // 0x14004b830: push r14
    *(uint8_t*)0x7fff001fefef = t279;
    *(uint8_t*)0x7fff001fefee = t280;
    *(uint8_t*)0x7fff001fefed = t281;
    *(uint8_t*)0x7fff001fefec = t282;
    *(uint8_t*)0x7fff001fefeb = t283;
    *(uint8_t*)0x7fff001fefea = t284;
    *(uint8_t*)0x7fff001fefe9 = t285;
    *(uint64_t*)0x7fff001fefe8 = v8049;

    // 0x14004b832: push r13
    *(uint8_t*)0x7fff001fefe7 = t286;
    *(uint8_t*)0x7fff001fefe6 = t287;
    *(uint8_t*)0x7fff001fefe5 = t288;
    *(uint8_t*)0x7fff001fefe4 = t289;
    *(uint8_t*)0x7fff001fefe3 = t290;
    *(uint8_t*)0x7fff001fefe2 = t291;
    *(uint8_t*)0x7fff001fefe1 = t292;
    *(uint64_t*)0x7fff001fefe0 = v8071;

    // 0x14004b834: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8047;

    // 0x14004b836: push rsi
    *(uint8_t*)0x7fff001fefd7 = t293;
    *(uint8_t*)0x7fff001fefd6 = t294;
    *(uint8_t*)0x7fff001fefd5 = t295;
    *(uint8_t*)0x7fff001fefd4 = t296;
    *(uint8_t*)0x7fff001fefd3 = t297;
    *(uint8_t*)0x7fff001fefd2 = t298;
    *(uint8_t*)0x7fff001fefd1 = t299;
    *(uint64_t*)0x7fff001fefd0 = v8057;

    // 0x14004b837: push rdi
    *(uint8_t*)0x7fff001fefcf = t300;
    *(uint8_t*)0x7fff001fefce = t301;
    *(uint8_t*)0x7fff001fefcd = t302;
    *(uint8_t*)0x7fff001fefcc = t303;
    *(uint8_t*)0x7fff001fefcb = t304;
    *(uint8_t*)0x7fff001fefca = t305;
    *(uint8_t*)0x7fff001fefc9 = t306;
    *(uint64_t*)0x7fff001fefc8 = v8089;

    // 0x14004b838: push rbp
    *(uint8_t*)0x7fff001fefc7 = t307;
    *(uint8_t*)0x7fff001fefc6 = t308;
    *(uint8_t*)0x7fff001fefc5 = t309;
    *(uint8_t*)0x7fff001fefc4 = t310;
    *(uint8_t*)0x7fff001fefc3 = t311;
    *(uint8_t*)0x7fff001fefc2 = t312;
    *(uint8_t*)0x7fff001fefc1 = t313;
    *(uint64_t*)0x7fff001fefc0 = v8079;

    // 0x14004b839: push rbx
    *(uint8_t*)0x7fff001fefbf = t314;
    *(uint8_t*)0x7fff001fefbe = t315;
    *(uint8_t*)0x7fff001fefbd = t316;
    *(uint8_t*)0x7fff001fefbc = t317;
    *(uint8_t*)0x7fff001fefbb = t318;
    *(uint8_t*)0x7fff001fefba = t319;
    *(uint8_t*)0x7fff001fefb9 = t320;
    *(uint64_t*)0x7fff001fefb8 = v8087;

    // 0x14004b84a: mov byte ptr [rsp + 0x2f], cl
    *(uint8_t*)0x7fff001fe9cf = t321;
    *(uint8_t*)0x7fff001fe9cf = t321;

    // 0x14004b886: mov qword ptr [r15 + 8], r15
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x7f;
    *(uint8_t*)0x7fff001fea0c = 0xff;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x1f;
    *(uint8_t*)0x7fff001fea09 = 0xea;
    *(uint64_t*)0x7fff001fea08 = v8280;

    // 0x14004b88a: mov qword ptr [r15], r15
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x7f;
    *(uint8_t*)0x7fff001fea04 = 0xff;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x1f;
    *(uint8_t*)0x7fff001fea01 = 0xea;
    *(uint64_t*)0x7fff001fea00 = v8280;

    // 0x14004b892: mov qword ptr [rdi + 8], rdi
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x7f;
    *(uint8_t*)0x7fff001fe9fc = 0xff;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x1f;
    *(uint8_t*)0x7fff001fe9f9 = 0xe9;
    *(uint64_t*)0x7fff001fe9f8 = v8304;

    // 0x14004b896: mov qword ptr [rdi], rdi
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x7f;
    *(uint8_t*)0x7fff001fe9f4 = 0xff;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x1f;
    *(uint8_t*)0x7fff001fe9f1 = 0xe9;
    *(uint64_t*)0x7fff001fe9f0 = v8304;

    // 0x14004b8a1: mov qword ptr [rax + 8], rax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x7f;
    *(uint8_t*)0x7fff001fea4c = 0xff;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x1f;
    *(uint8_t*)0x7fff001fea49 = 0xea;
    *(uint64_t*)0x7fff001fea48 = v8328;

    // 0x14004b8a5: mov qword ptr [rax], rax
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x7f;
    *(uint8_t*)0x7fff001fea44 = 0xff;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x1f;
    *(uint8_t*)0x7fff001fea41 = 0xea;
    *(uint64_t*)0x7fff001fea40 = v8328;

    // 0x14004b8c6: imul edx, ebp, -0x44
    *(bytes<0>*)<sym> = t322;

    // 0x14004b8e4: mov dword ptr [rsp + 0x80], edx
    *(uint8_t*)0x7fff001fea23 = t323;
    *(uint8_t*)0x7fff001fea22 = t324;
    *(uint8_t*)0x7fff001fea21 = t325;
    *(uint8_t*)0x7fff001fea20 = t326;
    *(uint32_t*)0x7fff001fea20 = t327;

    // 0x14004b8ee: call r9
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x1;
    *(uint8_t*)0x7fff001fe99b = 0x40;
    *(uint8_t*)0x7fff001fe99a = 0x4;
    *(uint8_t*)0x7fff001fe999 = 0xb8;
    *(uint64_t*)0x7fff001fe998 = 0x14004b8f1;

    // 0x248f6ad01523d753: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t328;
    *(uint8_t*)0xcb528edfcbf6e35c = t328;

    // 0x248f6ad01523d755: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t329;
    *(uint8_t*)0xcb528edfcbf6e35c = t329;

    // 0x248f6ad01523d757: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t330;
    *(uint8_t*)0xcb528edfcbf6e35c = t330;

    // 0x248f6ad01523d759: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t331;
    *(uint8_t*)0xcb528edfcbf6e35c = t331;

    // 0x248f6ad01523d75b: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t332;
    *(uint8_t*)0xcb528edfcbf6e35c = t332;

    // 0x248f6ad01523d75d: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t333;
    *(uint8_t*)0xcb528edfcbf6e35c = t333;

    // 0x248f6ad01523d75f: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t334;
    *(uint8_t*)0xcb528edfcbf6e35c = t334;

    // 0x248f6ad01523d761: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t335;
    *(uint8_t*)0xcb528edfcbf6e35c = t335;

    // 0x248f6ad01523d763: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t336;
    *(uint8_t*)0xcb528edfcbf6e35c = t336;

    // 0x248f6ad01523d765: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t337;
    *(uint8_t*)0xcb528edfcbf6e35c = t337;

    // 0x248f6ad01523d767: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t338;
    *(uint8_t*)0xcb528edfcbf6e35c = t338;

    // 0x248f6ad01523d769: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t339;
    *(uint8_t*)0xcb528edfcbf6e35c = t339;

    // 0x248f6ad01523d76b: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t340;
    *(uint8_t*)0xcb528edfcbf6e35c = t340;

    // 0x248f6ad01523d76d: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t341;
    *(uint8_t*)0xcb528edfcbf6e35c = t341;

    // 0x248f6ad01523d76f: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t342;
    *(uint8_t*)0xcb528edfcbf6e35c = t342;

    // 0x248f6ad01523d771: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t343;
    *(uint8_t*)0xcb528edfcbf6e35c = t343;

    // 0x248f6ad01523d773: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t344;
    *(uint8_t*)0xcb528edfcbf6e35c = t344;

    // 0x248f6ad01523d775: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t345;
    *(uint8_t*)0xcb528edfcbf6e35c = t345;

    // 0x248f6ad01523d777: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t346;
    *(uint8_t*)0xcb528edfcbf6e35c = t346;

    // 0x248f6ad01523d779: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t347;
    *(uint8_t*)0xcb528edfcbf6e35c = t347;

    // 0x248f6ad01523d77b: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t348;
    *(uint8_t*)0xcb528edfcbf6e35c = t348;

    // 0x248f6ad01523d77d: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t349;
    *(uint8_t*)0xcb528edfcbf6e35c = t349;

    // 0x248f6ad01523d77f: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t350;
    *(uint8_t*)0xcb528edfcbf6e35c = t350;

    // 0x248f6ad01523d781: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t351;
    *(uint8_t*)0xcb528edfcbf6e35c = t351;

    // 0x248f6ad01523d783: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t352;
    *(uint8_t*)0xcb528edfcbf6e35c = t352;

    // 0x248f6ad01523d785: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t353;
    *(uint8_t*)0xcb528edfcbf6e35c = t353;

    // 0x248f6ad01523d787: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t354;
    *(uint8_t*)0xcb528edfcbf6e35c = t354;

    // 0x248f6ad01523d789: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t355;
    *(uint8_t*)0xcb528edfcbf6e35c = t355;

    // 0x248f6ad01523d78b: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t356;
    *(uint8_t*)0xcb528edfcbf6e35c = t356;

    // 0x248f6ad01523d78d: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t357;
    *(uint8_t*)0xcb528edfcbf6e35c = t357;

    // 0x248f6ad01523d78f: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t358;
    *(uint8_t*)0xcb528edfcbf6e35c = t358;

    // 0x248f6ad01523d791: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t359;
    *(uint8_t*)0xcb528edfcbf6e35c = t359;

    // 0x248f6ad01523d793: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t360;
    *(uint8_t*)0xcb528edfcbf6e35c = t360;

    // 0x248f6ad01523d795: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t361;
    *(uint8_t*)0xcb528edfcbf6e35c = t361;

    // 0x248f6ad01523d797: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t362;
    *(uint8_t*)0xcb528edfcbf6e35c = t362;

    // 0x248f6ad01523d799: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t363;
    *(uint8_t*)0xcb528edfcbf6e35c = t363;

    // 0x248f6ad01523d79b: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t364;
    *(uint8_t*)0xcb528edfcbf6e35c = t364;

    // 0x248f6ad01523d79d: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t365;
    *(uint8_t*)0xcb528edfcbf6e35c = t365;

    // 0x248f6ad01523d79f: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t366;
    *(uint8_t*)0xcb528edfcbf6e35c = t366;

    // 0x248f6ad01523d7a1: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t367;
    *(uint8_t*)0xcb528edfcbf6e35c = t367;

    // 0x248f6ad01523d7a3: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t368;
    *(uint8_t*)0xcb528edfcbf6e35c = t368;

    // 0x248f6ad01523d7a5: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t369;
    *(uint8_t*)0xcb528edfcbf6e35c = t369;

    // 0x248f6ad01523d7a7: add byte ptr [rax], al
    *(uint8_t*)0xcb528edfcbf6e35c = t370;
    *(uint8_t*)0xcb528edfcbf6e35c = t370;
```

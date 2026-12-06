# Devirtualized pseudocode — chain bdll_1803a556e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a556e` |
| seed | `0xcb1a756926a0198b` |
| insns_emulated | `3172` |
| expected_insns | `753` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x28e8982065fe565f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 760 |
| raw mem_writes | 5664 |
| stmts after lifting | 1870 |
| constant-only writes before fold | 1049 |
| constant-only writes after fold  | 1049 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 546 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x28e8982065fe4441
   rcx = 0xb4ff4007e4f6e861
   rdx = 0x13f8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fedc8
   rip = 0x28e8982065fe5661
```

## CSE common sub-expressions

```
    t1 = (v4647 ^ v4643)
    t2 = (v4649 * v4643)
    t3 = (v4660 >> 0x3c)
    t4 = (v4669 >> 0x20)
    t5 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
    t6 = (v4687 ^ v4685)
    t7 = (v4689 * v4685)
    t8 = (v4700 >> 0x3c)
    t9 = (v4709 >> 0x20)
   t10 = (v4711 >> (zext<64>(extract<7:0>(v4702)) & 0x3f))
   t11 = (v4678 ^ v4656)
   t12 = (v4725 * v4643)
   t13 = (v4718 ^ v4696)
   t14 = (v4736 * v4685)
   t15 = (v4732 ^ v4743)
   t16 = (v4754 ^ v4747)
   t17 = (v4765 ^ v4763)
   t18 = (v4767 * v4763)
   t19 = (v4778 >> 0x3c)
   t20 = (v4787 >> 0x20)
   t21 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
   t22 = (v4796 ^ v4774)
   t23 = (v4803 * v4763)
   t24 = (v4810 ^ v4743)
   t25 = (v4821 ^ v4814)
   t26 = (v4823 | v4756)
   t27 = concat(extract<63:8>(v4756), ((v4909 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v4756), (((v4909 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v4922 ^ v4920)
   t30 = (v4924 * v4920)
   t31 = (v4935 >> 0x3c)
   t32 = (v4944 >> 0x20)
   t33 = (v4946 >> (zext<64>(extract<7:0>(v4937)) & 0x3f))
   t34 = (v4953 ^ v4931)
   t35 = (v4960 * v4920)
   t36 = (v4967 ^ v4743)
   t37 = concat(0x0, ((v4993 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4998)
   t39 = zext<?>(v5001)
   t40 = (v5011 ^ v5009)
   t41 = (v5013 * v5009)
   t42 = (v5024 >> 0x3c)
   t43 = (v5033 >> 0x20)
   t44 = (v5035 >> (zext<64>(extract<7:0>(v5026)) & 0x3f))
   t45 = (v5042 ^ v5020)
   t46 = (v5049 * v5009)
   t47 = (v5056 ^ v4743)
   t48 = (v5060 - v4635)
   t49 = (v5067 - v4862)
   t50 = (v5091 + v5083)
   t51 = (v5093 * v5002)
   t52 = (v5119 + v5127)
   t53 = (v5387 - v5416)
   t54 = (v5441 + v5433)
   t55 = (v5462 ^ v5476)
   t56 = (v5485 - v5416)
   t57 = (v5493 - v5472)
   t58 = (v5472 + v5416)
   t59 = (v5414 - v5509)
   t60 = (v5539 * v5002)
   t61 = (v5547 + v5555)
   t62 = (v5632 ^ v5476)
   t63 = (v5652 - v5634)
   t64 = (v5634 + v5664)
   t65 = (v5670 - v5679)
   t66 = (v5689 + v5681)
   t67 = (v5664 + v5699)
   t68 = (v5654 - v5703)
   t69 = (v5721 - v5679)
   t70 = (v5723 - v5699)
   t71 = (v5699 + v5679)
   t72 = (v5751 * v5002)
   t73 = (v5759 + v5767)
   t74 = (v5899 & 0xffffffffffffff00)
   t75 = (v5910 + v5918)
   t76 = (v5944 - v5940)
   t77 = (v5920 - v5940)
   t78 = (v5964 - v5960)
   t79 = (v5960 + v5940)
   t80 = (v5928 - v5980)
   t81 = (v6010 * v5002)
   t82 = (v6026 + v6048)
   t83 = (v6130 ^ v5476)
   t84 = (v6197 - v6193)
   t85 = (v6215 + v6213)
   t86 = (v6235 - v6193)
   t87 = (v6271 * v5002)
   t88 = (v6279 + v6287)
   t89 = (v5476 - v6359)
   t90 = (v6352 | v5002)
   t91 = (v6369 | v5938)
   t92 = (v6361 * v6376)
   t93 = (v6383 + v6359)
   t94 = (v6418 * v6376)
   t95 = (v6426 + v5613)
   t96 = (v6533 * v5002)
   t97 = (v6561 + v6541)
   t98 = (v6577 + v6569)
   t99 = (v6579 + v5131)
  t100 = (v6824 * v6822)
  t101 = (v6830 >> 0x20)
  t102 = (v6839 >> 0x3c)
  t103 = (v6832 >> (zext<64>(extract<7:0>(v6841)) & 0x3f))
  t104 = (v6848 ^ v6826)
  t105 = (v6855 * v6822)
  t106 = (v6862 ^ v6651)
  t107 = (0x13f8 + v6809)
  t108 = (v6886 * v6866)
  t109 = (v6892 ^ v6651)
  t110 = (v6894 ^ v6888)
  t111 = (v6818 * v6866)
  t112 = (v6912 - v6908)
  t113 = extract<63:56>(v2059)
  t114 = extract<55:48>(v2059)
  t115 = extract<47:40>(v2059)
  t116 = extract<39:32>(v2059)
  t117 = extract<31:24>(v2059)
  t118 = extract<23:16>(v2059)
  t119 = extract<15:8>(v2059)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2056)
  t128 = extract<55:48>(v2056)
  t129 = extract<47:40>(v2056)
  t130 = extract<39:32>(v2056)
  t131 = extract<31:24>(v2056)
  t132 = extract<23:16>(v2056)
  t133 = extract<15:8>(v2056)
  t134 = extract<63:56>(v2048)
  t135 = extract<55:48>(v2048)
  t136 = extract<47:40>(v2048)
  t137 = extract<39:32>(v2048)
  t138 = extract<31:24>(v2048)
  t139 = extract<23:16>(v2048)
  t140 = extract<15:8>(v2048)
  t141 = extract<63:56>(v2049)
  t142 = extract<55:48>(v2049)
  t143 = extract<47:40>(v2049)
  t144 = extract<39:32>(v2049)
  t145 = extract<31:24>(v2049)
  t146 = extract<23:16>(v2049)
  t147 = extract<15:8>(v2049)
  t148 = extract<63:56>(v2055)
  t149 = extract<55:48>(v2055)
  t150 = extract<47:40>(v2055)
  t151 = extract<39:32>(v2055)
  t152 = extract<31:24>(v2055)
  t153 = extract<23:16>(v2055)
  t154 = extract<15:8>(v2055)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2051)
  t163 = extract<55:48>(v2051)
  t164 = extract<47:40>(v2051)
  t165 = extract<39:32>(v2051)
  t166 = extract<31:24>(v2051)
  t167 = extract<23:16>(v2051)
  t168 = extract<15:8>(v2051)
  t169 = extract<63:56>(v2247)
  t170 = extract<55:48>(v2247)
  t171 = extract<47:40>(v2247)
  t172 = extract<39:32>(v2247)
  t173 = extract<31:24>(v2247)
  t174 = extract<23:16>(v2247)
  t175 = extract<15:8>(v2247)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2057)
  t191 = extract<55:48>(v2057)
  t192 = extract<47:40>(v2057)
  t193 = extract<39:32>(v2057)
  t194 = extract<31:24>(v2057)
  t195 = extract<23:16>(v2057)
  t196 = extract<15:8>(v2057)
  t197 = extract<63:56>(v2805)
  t198 = extract<55:48>(v2805)
  t199 = extract<47:40>(v2805)
  t200 = extract<39:32>(v2805)
  t201 = extract<31:24>(v2805)
  t202 = extract<23:16>(v2805)
  t203 = extract<15:8>(v2805)
  t204 = extract<63:56>(v2818)
  t205 = extract<55:48>(v2818)
  t206 = extract<47:40>(v2818)
  t207 = extract<39:32>(v2818)
  t208 = extract<31:24>(v2818)
  t209 = extract<23:16>(v2818)
  t210 = extract<15:8>(v2818)
  t211 = extract<63:56>(v2930)
  t212 = extract<55:48>(v2930)
  t213 = extract<47:40>(v2930)
  t214 = extract<39:32>(v2930)
  t215 = extract<31:24>(v2930)
  t216 = extract<23:16>(v2930)
  t217 = extract<15:8>(v2930)
  t218 = extract<63:56>(v2965)
  t219 = extract<55:48>(v2965)
  t220 = extract<47:40>(v2965)
  t221 = extract<39:32>(v2965)
  t222 = extract<31:24>(v2965)
  t223 = extract<23:16>(v2965)
  t224 = extract<15:8>(v2965)
  t225 = extract<63:56>(v2978)
  t226 = extract<55:48>(v2978)
  t227 = extract<47:40>(v2978)
  t228 = extract<39:32>(v2978)
  t229 = extract<31:24>(v2978)
  t230 = extract<23:16>(v2978)
  t231 = extract<15:8>(v2978)
  t232 = extract<63:56>(v2991)
  t233 = extract<55:48>(v2991)
  t234 = extract<47:40>(v2991)
  t235 = extract<39:32>(v2991)
  t236 = extract<31:24>(v2991)
  t237 = extract<23:16>(v2991)
  t238 = extract<15:8>(v2991)
  t239 = extract<63:56>(v3004)
  t240 = extract<55:48>(v3004)
  t241 = extract<47:40>(v3004)
  t242 = extract<39:32>(v3004)
  t243 = extract<31:24>(v3004)
  t244 = extract<23:16>(v3004)
  t245 = extract<15:8>(v3004)
  t246 = (v4971 - v4978)
  t247 = (((v4909 == 1) ? 0x1 : 0x0) & 0x1)
  t248 = zext<?>(v4997)
  t249 = (extract<31:0>(v4995) & v4998)
  t250 = extract<63:56>(v5131)
  t251 = extract<55:48>(v5131)
  t252 = extract<47:40>(v5131)
  t253 = extract<39:32>(v5131)
  t254 = extract<31:24>(v5131)
  t255 = extract<23:16>(v5131)
  t256 = extract<15:8>(v5131)
  t257 = extract<63:56>(v5139)
  t258 = extract<55:48>(v5139)
  t259 = extract<47:40>(v5139)
  t260 = extract<39:32>(v5139)
  t261 = extract<31:24>(v5139)
  t262 = extract<23:16>(v5139)
  t263 = extract<15:8>(v5139)
  t264 = extract<63:56>(v5559)
  t265 = extract<55:48>(v5559)
  t266 = extract<47:40>(v5559)
  t267 = extract<39:32>(v5559)
  t268 = extract<31:24>(v5559)
  t269 = extract<23:16>(v5559)
  t270 = extract<15:8>(v5559)
  t271 = extract<63:56>(v5634)
  t272 = extract<55:48>(v5634)
  t273 = extract<47:40>(v5634)
  t274 = extract<39:32>(v5634)
  t275 = extract<31:24>(v5634)
  t276 = extract<23:16>(v5634)
  t277 = extract<15:8>(v5634)
  t278 = extract<63:56>(v5771)
  t279 = extract<55:48>(v5771)
  t280 = extract<47:40>(v5771)
  t281 = extract<39:32>(v5771)
  t282 = extract<31:24>(v5771)
  t283 = extract<23:16>(v5771)
  t284 = extract<15:8>(v5771)
  t285 = extract<63:56>(v6087)
  t286 = extract<55:48>(v6087)
  t287 = extract<47:40>(v6087)
  t288 = extract<39:32>(v6087)
  t289 = extract<31:24>(v6087)
  t290 = extract<23:16>(v6087)
  t291 = extract<15:8>(v6087)
  t292 = extract<63:56>(v6291)
  t293 = extract<55:48>(v6291)
  t294 = extract<47:40>(v6291)
  t295 = extract<39:32>(v6291)
  t296 = extract<31:24>(v6291)
  t297 = extract<23:16>(v6291)
  t298 = extract<15:8>(v6291)
  t299 = extract<63:56>(v6387)
  t300 = extract<55:48>(v6387)
  t301 = extract<47:40>(v6387)
  t302 = extract<39:32>(v6387)
  t303 = extract<31:24>(v6387)
  t304 = extract<23:16>(v6387)
  t305 = extract<15:8>(v6387)
  t306 = extract<63:56>(v6430)
  t307 = extract<55:48>(v6430)
  t308 = extract<47:40>(v6430)
  t309 = extract<39:32>(v6430)
  t310 = extract<31:24>(v6430)
  t311 = extract<23:16>(v6430)
  t312 = extract<15:8>(v6430)
  t313 = extract<63:56>(v6645)
  t314 = extract<55:48>(v6645)
  t315 = extract<47:40>(v6645)
  t316 = extract<39:32>(v6645)
  t317 = extract<31:24>(v6645)
  t318 = extract<23:16>(v6645)
  t319 = extract<15:8>(v6645)
  t320 = extract<63:56>(v6649)
  t321 = extract<55:48>(v6649)
  t322 = extract<47:40>(v6649)
  t323 = extract<39:32>(v6649)
  t324 = extract<31:24>(v6649)
  t325 = extract<23:16>(v6649)
  t326 = extract<15:8>(v6649)
  t327 = extract<63:56>(v6669)
  t328 = extract<55:48>(v6669)
  t329 = extract<47:40>(v6669)
  t330 = extract<39:32>(v6669)
  t331 = extract<31:24>(v6669)
  t332 = extract<23:16>(v6669)
  t333 = extract<15:8>(v6669)
  t334 = extract<63:56>(v6665)
  t335 = extract<55:48>(v6665)
  t336 = extract<47:40>(v6665)
  t337 = extract<39:32>(v6665)
  t338 = extract<31:24>(v6665)
  t339 = extract<23:16>(v6665)
  t340 = extract<15:8>(v6665)
  t341 = extract<63:56>(v6623)
  t342 = extract<55:48>(v6623)
  t343 = extract<47:40>(v6623)
  t344 = extract<39:32>(v6623)
  t345 = extract<31:24>(v6623)
  t346 = extract<23:16>(v6623)
  t347 = extract<15:8>(v6623)
  t348 = extract<63:56>(v6679)
  t349 = extract<55:48>(v6679)
  t350 = extract<47:40>(v6679)
  t351 = extract<39:32>(v6679)
  t352 = extract<31:24>(v6679)
  t353 = extract<23:16>(v6679)
  t354 = extract<15:8>(v6679)
  t355 = extract<63:56>(v6657)
  t356 = extract<55:48>(v6657)
  t357 = extract<47:40>(v6657)
  t358 = extract<39:32>(v6657)
  t359 = extract<31:24>(v6657)
  t360 = extract<23:16>(v6657)
  t361 = extract<15:8>(v6657)
  t362 = extract<31:24>(v6637)
  t363 = extract<23:16>(v6637)
  t364 = extract<15:8>(v6637)
  t365 = extract<31:0>(v6637)
  t366 = extract<63:56>(v6873)
  t367 = extract<55:48>(v6873)
  t368 = extract<47:40>(v6873)
  t369 = extract<39:32>(v6873)
  t370 = extract<31:24>(v6873)
  t371 = extract<23:16>(v6873)
  t372 = extract<15:8>(v6873)
  t373 = extract<7:0>(v6914)
  t374 = (0x2 * extract<7:0>(v6914))
  t375 = (0x3 * extract<7:0>(v6914))
  t376 = (0x4 * extract<7:0>(v6914))
  t377 = (0x5 * extract<7:0>(v6914))
  t378 = (0x6 * extract<7:0>(v6914))
  t379 = (0x7 * extract<7:0>(v6914))
  t380 = (0x8 * extract<7:0>(v6914))
  t381 = (0x9 * extract<7:0>(v6914))
  t382 = (0xa * extract<7:0>(v6914))
  t383 = (0xb * extract<7:0>(v6914))
  t384 = (0xc * extract<7:0>(v6914))
  t385 = (0xd * extract<7:0>(v6914))
  t386 = (0xe * extract<7:0>(v6914))
  t387 = (0xf * extract<7:0>(v6914))
  t388 = (0x10 * extract<7:0>(v6914))
  t389 = (0x11 * extract<7:0>(v6914))
  t390 = (0x12 * extract<7:0>(v6914))
  t391 = (0x13 * extract<7:0>(v6914))
  t392 = (0x14 * extract<7:0>(v6914))
  t393 = (0x15 * extract<7:0>(v6914))
  t394 = (0x16 * extract<7:0>(v6914))
  t395 = (0x17 * extract<7:0>(v6914))
  t396 = (0x18 * extract<7:0>(v6914))
  t397 = (0x19 * extract<7:0>(v6914))
  t398 = (0x1a * extract<7:0>(v6914))
  t399 = (0x1b * extract<7:0>(v6914))
  t400 = (0x1c * extract<7:0>(v6914))
  t401 = (0x1d * extract<7:0>(v6914))
  t402 = (0x1e * extract<7:0>(v6914))
  t403 = (0x1f * extract<7:0>(v6914))
  t404 = (0x20 * extract<7:0>(v6914))
  t405 = (0x21 * extract<7:0>(v6914))
  t406 = (0x22 * extract<7:0>(v6914))
  t407 = (0x23 * extract<7:0>(v6914))
  t408 = (0x24 * extract<7:0>(v6914))
  t409 = (0x25 * extract<7:0>(v6914))
  t410 = (0x26 * extract<7:0>(v6914))
  t411 = (0x27 * extract<7:0>(v6914))
  t412 = (0x28 * extract<7:0>(v6914))
  t413 = (0x29 * extract<7:0>(v6914))
  t414 = (0x2a * extract<7:0>(v6914))
  t415 = (0x2b * extract<7:0>(v6914))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181511f27: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181752664: mov rbp, rsp
    rbp = v2770;

    // 0x18175266e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181752676: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181752682: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18175268b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181752694: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18175269c: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1817526c8: mov r8, rsi
    r8 = v2885;

    // 0x1817526d9: mov rdx, rax
    rdx = v2902;

    // 0x1817526ec: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1817526f8: imul rsi, r8
    rsi = v2922;

    // 0x1817526ff: mov r8, rdi
    r8 = v2844;

    // 0x181752705: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x181752714: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x181752720: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x18175272f: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x18175273e: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x181752762: mov rdi, r9
    rdi = v3032;

    // 0x181752765: xor rdi, rsi
    rdi = v3034;

    // 0x18175276c: mov rcx, rdi
    rcx = v3045;

    // 0x181752773: mov rdx, rdi
    rdx = v3045;

    // 0x18175278e: mov rdi, r9
    rdi = v3032;

    // 0x181752791: xor rdi, rsi
    rdi = v3085;

    // 0x181752798: mov rcx, rdi
    rcx = v3096;

    // 0x18175279f: mov r10, rdi
    r10 = v3096;

    // 0x1817527ca: mov rsi, r9
    rsi = v3032;

    // 0x1817527cd: xor rsi, rdx
    rsi = v3152;

    // 0x1817527d4: mov rcx, rsi
    rcx = v3163;

    // 0x1817527db: mov rdi, rsi
    rdi = v3163;

    // 0x181752832: or rcx, rbx
    rcx = v3145;

    // 0x181752843: mov rbx, r9
    rbx = v3032;

    // 0x181752846: xor rbx, rsi
    rbx = v3288;

    // 0x18175284d: mov rcx, rbx
    rcx = v3299;

    // 0x181752854: mov r15, rbx
    r15 = v3299;

    // 0x181752887: imul r11, rcx
    r11 = v3264;

    // 0x181752894: imul rdi, qword ptr [rbp - 8]
    rdi = v3390;

    // 0x1817528b4: mov rax, r9
    rax = v3032;

    // 0x1817528c4: add rdx, r9
    rdx = v3441;

    // 0x1817528ca: mov rcx, r9
    rcx = v3032;

    // 0x1817528e5: mov rdx, r15
    rdx = v3428;

    // 0x1817528ec: mov rsi, r15
    rsi = v3428;

    // 0x1817528f5: mov rbx, r9
    rbx = v3032;

    // 0x1817528f8: sub rbx, r15
    rbx = v3533;

    // 0x1817528fb: mov r11, rbx
    r11 = v3535;

    // 0x181752917: add rbx, rax
    rbx = v3594;

    // 0x18175292f: mov rax, r9
    rax = v3032;

    // 0x181752935: mov rsi, r10
    rsi = v3430;

    // 0x18175293b: sub r15, r9
    r15 = v3428;

    // 0x181752945: mov r10, r9
    r10 = v3032;

    // 0x181752980: or rdi, r11
    rdi = v3545;

    // 0x181752991: mov rax, rdi
    rax = v3802;

    // 0x181752994: xor rax, r12
    rax = v3820;

    // 0x18175299b: mov rcx, rax
    rcx = v3831;

    // 0x1817529a2: mov r14, rax
    r14 = v3831;

    // 0x1817529b6: mov rdx, rdi
    rdx = v3802;

    // 0x1817529b9: xor rdx, r9
    rdx = v3860;

    // 0x1817529c0: mov rcx, rdx
    rcx = v3871;

    // 0x1817529c7: mov r11, rdx
    r11 = v3871;

    // 0x1817529f9: mov r9, rdi
    r9 = v3802;

    // 0x1817529fc: xor r9, rdx
    r9 = v3938;

    // 0x181752a03: mov rcx, r9
    rcx = v3949;

    // 0x181752a0a: mov r14, r9
    r14 = v3949;

    // 0x181752a38: xor rdi, rax
    rdi = v4012;

    // 0x181752a3f: mov rcx, rdi
    rcx = v4021;

    // 0x181752a46: mov r9, rdi
    r9 = v4021;

    // 0x181752a7f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3360;

    // 0x181752a86: imul rax, r13
    rax = v3499;

    // 0x181752a9b: imul rdx, qword ptr [rbp - 8]
    rdx = v4147;

    // 0x181752aae: mov rsi, rax
    rsi = v4159;

    // 0x181752ab1: mov r11, rax
    r11 = v4159;

    // 0x181752ab4: xor rsi, rdx
    rsi = v4161;

    // 0x181752abb: mov rcx, rsi
    rcx = v4174;

    // 0x181752ac2: mov rax, rsi
    rax = v4174;

    // 0x181752ad6: mov r8, r11
    r8 = v4165;

    // 0x181752ad9: xor r8, rdi
    r8 = v4203;

    // 0x181752ae0: mov rcx, r8
    rcx = v4214;

    // 0x181752ae7: mov r9, r8
    r9 = v4214;

    // 0x181752b09: mov rdi, r11
    rdi = v4165;

    // 0x181752b0c: xor rdi, rsi
    rdi = v4265;

    // 0x181752b13: mov rcx, rdi
    rcx = v4276;

    // 0x181752b1a: mov rdx, rdi
    rdx = v4276;

    // 0x181752b38: mov rdi, r11
    rdi = v4165;

    // 0x181752b3f: xor rdi, rsi
    rdi = v4323;

    // 0x181752b46: mov rcx, rdi
    rcx = v4345;

    // 0x181752b4d: mov r8, rdi
    r8 = v4345;

    // 0x181752b7b: mov rdx, r9
    rdx = v4261;

    // 0x181752ba7: mov rdi, r11
    rdi = v4165;

    // 0x181752baa: xor rdi, rsi
    rdi = v4456;

    // 0x181752bb1: mov rcx, rdi
    rcx = v4467;

    // 0x181752bb8: mov r8, rdi
    r8 = v4467;

    // 0x181752bea: xor r10, rax
    r10 = v4533;

    // 0x181752bf1: mov rcx, r10
    rcx = v4542;

    // 0x181752bf8: mov rdi, r10
    rdi = v4542;

    // 0x181752c18: mov rax, rdi
    rax = v4589;

    // 0x181752c1b: sub rax, r9
    rax = v4611;

    // 0x181752c2b: imul r10, rbx
    r10 = v4623;

    // 0x181752c2f: add r10, r9
    r10 = v4631;

    // 0x181752c3c: mov r14, qword ptr [rbp - 0x18]
    r14 = v2978;

    // 0x181752c40: mov rsi, r14
    rsi = v4645;

    // 0x181752c43: xor rsi, rdx
    rsi = t1;

    // 0x181752c46: imul rsi, rdx
    rsi = t2;

    // 0x181752c4a: mov rcx, rsi
    rcx = v4656;

    // 0x181752c4d: shr rcx, 0x3c
    rcx = t3;

    // 0x181752c51: mov rax, rsi
    rax = v4656;

    // 0x181752c54: shr rax, 0x20
    rax = t4;

    // 0x181752c58: shr rax, cl
    rax = t5;

    // 0x181752c65: mov rbx, r14
    rbx = v4645;

    // 0x181752c68: xor rbx, r8
    rbx = t6;

    // 0x181752c6b: imul rbx, r8
    rbx = t7;

    // 0x181752c6f: mov rcx, rbx
    rcx = v4696;

    // 0x181752c72: shr rcx, 0x3c
    rcx = t8;

    // 0x181752c76: mov r9, rbx
    r9 = v4696;

    // 0x181752c79: shr r9, 0x20
    r9 = t9;

    // 0x181752c7d: shr r9, cl
    r9 = t10;

    // 0x181752c80: xor rax, rsi
    rax = t11;

    // 0x181752c83: imul rax, rdx
    rax = t12;

    // 0x181752c87: xor r9, rbx
    r9 = t13;

    // 0x181752c8a: imul r9, r8
    r9 = t14;

    // 0x181752c8e: xor rax, r9
    rax = t15;

    // 0x181752c9b: xor rsi, rax
    rsi = t16;

    // 0x181752ca8: mov rdx, r14
    rdx = v4645;

    // 0x181752cab: xor rdx, rax
    rdx = t17;

    // 0x181752cae: imul rdx, rax
    rdx = t18;

    // 0x181752cb2: mov rcx, rdx
    rcx = v4774;

    // 0x181752cb5: shr rcx, 0x3c
    rcx = t19;

    // 0x181752cb9: mov r8, rdx
    r8 = v4774;

    // 0x181752cbc: shr r8, 0x20
    r8 = t20;

    // 0x181752cc0: shr r8, cl
    r8 = t21;

    // 0x181752cc3: xor r8, rdx
    r8 = t22;

    // 0x181752cc6: imul r8, rax
    r8 = t23;

    // 0x181752cca: xor r8, r9
    r8 = t24;

    // 0x181752cd7: xor rcx, r8
    rcx = t25;

    // 0x181752cda: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2846;

    // 0x181752cde: mov rax, qword ptr [rbp - 8]
    rax = v2885;

    // 0x181752cf5: imul rdi, rdx
    rdi = v4854;

    // 0x181752d20: or rcx, rsi
    rcx = t26;

    // 0x181752d23: sete sil
    rsi = t27;

    // 0x181752d27: and sil, al
    rsi = t28;

    // 0x181752d34: mov rdx, r14
    rdx = v4645;

    // 0x181752d37: xor rdx, r13
    rdx = t29;

    // 0x181752d3a: imul rdx, r13
    rdx = t30;

    // 0x181752d3e: mov rcx, rdx
    rcx = v4931;

    // 0x181752d41: shr rcx, 0x3c
    rcx = t31;

    // 0x181752d45: mov rax, rdx
    rax = v4931;

    // 0x181752d48: shr rax, 0x20
    rax = t32;

    // 0x181752d4c: shr rax, cl
    rax = t33;

    // 0x181752d4f: xor rax, rdx
    rax = t34;

    // 0x181752d52: imul rax, r13
    rax = t35;

    // 0x181752d56: xor rax, r9
    rax = t36;

    // 0x181752d69: sete r13b
    r13 = t37;

    // 0x181752d6d: movzx eax, sil
    rax = t38;

    // 0x181752d71: and r13d, eax
    r13 = t39;

    // 0x181752d7e: mov rsi, r14
    rsi = v4645;

    // 0x181752d81: xor rsi, rax
    rsi = t40;

    // 0x181752d84: imul rsi, rax
    rsi = t41;

    // 0x181752d88: mov rcx, rsi
    rcx = v5020;

    // 0x181752d8b: shr rcx, 0x3c
    rcx = t42;

    // 0x181752d8f: mov rdx, rsi
    rdx = v5020;

    // 0x181752d92: shr rdx, 0x20
    rdx = t43;

    // 0x181752d96: shr rdx, cl
    rdx = t44;

    // 0x181752d99: xor rdx, rsi
    rdx = t45;

    // 0x181752d9c: imul rdx, rax
    rdx = t46;

    // 0x181752da0: xor rdx, r9
    rdx = t47;

    // 0x181752da3: sub rdx, r10
    rdx = t48;

    // 0x181752da6: sub rdx, rdi
    rdx = t49;

    // 0x181752da9: sub rdx, r8
    rdx = v5075;

    // 0x181752db6: add rax, rdx
    rax = t50;

    // 0x181752dbd: add rbx, r8
    rbx = v5101;

    // 0x181752dcd: imul rax, r13
    rax = t51;

    // 0x181752dd1: add rcx, rax
    rcx = t52;

    // 0x181752dd4: mov r14, rcx
    r14 = v5131;

    // 0x181752de3: mov rcx, rax
    rcx = v5152;

    // 0x181752de6: or rcx, rdx
    rcx = v5154;

    // 0x181752dec: add rcx, rax
    rcx = v5165;

    // 0x181752df6: lea rsi, [rax + rdx]
    rsi = v5154;

    // 0x181752e1a: or rcx, rdi
    rcx = v5224;

    // 0x181752e20: mov rax, rsi
    rax = v5247;

    // 0x181752e23: or rax, rdx
    rax = v5154;

    // 0x181752e26: add rdx, rsi
    rdx = v5154;

    // 0x181752e2c: add rax, rsi
    rax = v5266;

    // 0x181752e4b: or rax, rdi
    rax = v5323;

    // 0x181752e4e: sub rax, rcx
    rax = v5337;

    // 0x181752e51: mov r11, qword ptr [rbp - 0x30]
    r11 = v4109;

    // 0x181752e59: add rax, rcx
    rax = v5240;

    // 0x181752e66: mov r9, qword ptr [rbp - 0x40]
    r9 = v2846;

    // 0x181752e6d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2831;

    // 0x181752e71: sub rdx, rax
    rdx = v5377;

    // 0x181752e77: or r15, qword ptr [rbp - 0x28]
    r15 = v3360;

    // 0x181752e7b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2818;

    // 0x181752e7f: sub rcx, rax
    rcx = v5402;

    // 0x181752e82: mov rsi, rcx
    rsi = v5404;

    // 0x181752e85: mov r8, rcx
    r8 = v5404;

    // 0x181752e88: imul rsi, r15
    rsi = v5412;

    // 0x181752e8c: mov r12, r15
    r12 = v5395;

    // 0x181752e93: sub rdx, rsi
    rdx = t53;

    // 0x181752ea0: add rcx, rdx
    rcx = t54;

    // 0x181752ebd: mov r15, qword ptr [rbp - 0x10]
    r15 = v4834;

    // 0x181752ec1: imul rcx, r15
    rcx = v5443;

    // 0x181752ec5: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3004;

    // 0x181752ecc: xor rdi, rbx
    rdi = t55;

    // 0x181752ecf: sub rdi, rax
    rdi = v5478;

    // 0x181752ed2: sub rdi, rsi
    rdi = t56;

    // 0x181752ed5: sub rdi, rcx
    rdi = t57;

    // 0x181752ed8: add rcx, rsi
    rcx = t58;

    // 0x181752edb: sub r8, rcx
    r8 = t59;

    // 0x181752ede: add rcx, rax
    rcx = v5509;

    // 0x181752ee1: mov r10, qword ptr [rbp - 0x88]
    r10 = v4887;

    // 0x181752eec: sub r8, rdi
    r8 = v5517;

    // 0x181752eef: add rcx, rdi
    rcx = v5525;

    // 0x181752ef2: imul r8, r13
    r8 = t60;

    // 0x181752ef6: add rcx, r8
    rcx = t61;

    // 0x181752ef9: mov r8, qword ptr [rbp - 0x50]
    r8 = v2673;

    // 0x181752f26: mov rax, r14
    rax = v5613;

    // 0x181752f29: xor rax, rbx
    rax = t62;

    // 0x181752f30: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2930;

    // 0x181752f37: sub rdi, rax
    rdi = t63;

    // 0x181752f3a: mov rcx, r12
    rcx = v5420;

    // 0x181752f3d: imul rcx, rdi
    rcx = v5654;

    // 0x181752f4e: mov r14, r9
    r14 = v5368;

    // 0x181752f51: lea rsi, [rax + rcx]
    rsi = t64;

    // 0x181752f55: sub rdx, rsi
    rdx = t65;

    // 0x181752f62: add rax, rdx
    rax = t66;

    // 0x181752f65: imul rax, r15
    rax = v5691;

    // 0x181752f69: add rcx, rax
    rcx = t67;

    // 0x181752f6c: sub rdi, rcx
    rdi = t68;

    // 0x181752f6f: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2805;

    // 0x181752f76: mov rcx, r9
    rcx = v5719;

    // 0x181752f79: sub rcx, rsi
    rcx = t69;

    // 0x181752f7c: sub rcx, rax
    rcx = t70;

    // 0x181752f7f: add rax, rsi
    rax = t71;

    // 0x181752f86: sub rdi, rcx
    rdi = v5711;

    // 0x181752f89: add rax, rcx
    rax = v5739;

    // 0x181752f8c: imul rdi, r13
    rdi = t72;

    // 0x181752f90: add rax, rdi
    rax = t73;

    // 0x181752f97: mov rax, qword ptr [rbp - 0x98]
    rax = v3662;

    // 0x181752fb3: mov rcx, rax
    rcx = v5802;

    // 0x181752fb6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3744;

    // 0x181752fc6: or rax, rcx
    rax = v5817;

    // 0x181752fcd: add rdx, qword ptr [rbp - 0xa8]
    rdx = v3694;

    // 0x181752fd7: imul rdx, r11
    rdx = v5860;

    // 0x181752fde: mov rsi, rdx
    rsi = v5872;

    // 0x181752fea: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2965;

    // 0x181752ff1: mov rax, rdx
    rax = v5899;

    // 0x181752ff4: and rdx, 0xffffffffffffff00
    rdx = t74;

    // 0x181752ffb: sub rdx, rsi
    rdx = v5903;

    // 0x181753001: add rdx, rcx
    rdx = t75;

    // 0x181753004: sub rax, rsi
    rax = v5901;

    // 0x181753007: mov rcx, rax
    rcx = v5928;

    // 0x18175300a: mov r11, qword ptr [rbp - 0x70]
    r11 = v5395;

    // 0x18175300e: imul rcx, r11
    rcx = v5936;

    // 0x181753012: sub r9, rsi
    r9 = v5719;

    // 0x181753015: sub r9, rcx
    r9 = t76;

    // 0x181753018: imul r9, r15
    r9 = v5952;

    // 0x18175301c: sub rdx, rcx
    rdx = t77;

    // 0x18175301f: sub rdx, r9
    rdx = t78;

    // 0x181753022: add r9, rcx
    r9 = t79;

    // 0x181753025: sub rax, r9
    rax = t80;

    // 0x181753028: add r9, rsi
    r9 = v5980;

    // 0x18175302f: mov r12, r10
    r12 = v5533;

    // 0x181753032: sub rax, rdx
    rax = v5988;

    // 0x181753035: add r9, rdx
    r9 = v5996;

    // 0x181753038: mov r10, r9
    r10 = v6018;

    // 0x181753058: imul rax, r13
    rax = t81;

    // 0x181753062: mov r9, qword ptr [rbp - 0x48]
    r9 = v4165;

    // 0x181753069: mov r15, qword ptr [rbp - 0x38]
    r15 = v3032;

    // 0x18175306d: mov rdx, r15
    rdx = v6076;

    // 0x181753073: add r10, rax
    r10 = t82;

    // 0x181753076: mov r8, qword ptr [rbp - 0x50]
    r8 = v2673;

    // 0x181753081: sub rdx, r9
    rdx = v6080;

    // 0x181753089: add rdx, r9
    rdx = v6069;

    // 0x181753099: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2955;

    // 0x1817530a0: sub rcx, rdx
    rcx = v6138;

    // 0x1817530a6: sub r15, rdx
    r15 = v6076;

    // 0x1817530ad: xor rax, rbx
    rax = t83;

    // 0x1817530b0: sub rax, rdx
    rax = v6168;

    // 0x1817530b3: sub rax, r15
    rax = v6175;

    // 0x1817530b6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4834;

    // 0x1817530ba: imul rax, rdi
    rax = v6183;

    // 0x1817530be: sub rcx, r15
    rcx = v6148;

    // 0x1817530c1: sub rcx, rax
    rcx = t84;

    // 0x1817530c4: mov rsi, rcx
    rsi = v6205;

    // 0x1817530d1: add rcx, rsi
    rcx = t85;

    // 0x1817530d4: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2991;

    // 0x1817530db: sub rsi, rdx
    rsi = v6225;

    // 0x1817530de: sub rsi, r15
    rsi = v6227;

    // 0x1817530e1: add r15, rdx
    r15 = v6120;

    // 0x1817530e4: sub rsi, rax
    rsi = t86;

    // 0x1817530e7: add r15, rax
    r15 = v6193;

    // 0x1817530ee: sub rsi, rcx
    rsi = v6251;

    // 0x1817530f1: add r15, rcx
    r15 = v6259;

    // 0x1817530f4: imul rsi, r13
    rsi = t87;

    // 0x1817530f8: add r15, rsi
    r15 = t88;

    // 0x18175310c: imul rax, r11
    rax = v6310;

    // 0x18175311d: imul rcx, rdi
    rcx = v6318;

    // 0x181753135: or r12, rdi
    r12 = v6191;

    // 0x181753138: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5634;

    // 0x18175313c: sub rbx, rdi
    rbx = t89;

    // 0x18175313f: or r12, r13
    r12 = t90;

    // 0x181753142: or r12, r11
    r12 = t91;

    // 0x181753145: imul rbx, r12
    rbx = t92;

    // 0x181753149: add rbx, rdi
    rbx = t93;

    // 0x181753153: mov r9, qword ptr [rbp - 0x68]
    r9 = v3017;

    // 0x181753168: imul rdi, r12
    rdi = t94;

    // 0x18175316c: add rdi, qword ptr [rbp - 0x20]
    rdi = t95;

    // 0x181753188: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4412;

    // 0x18175318f: mov r9, qword ptr [rbp - 0x78]
    r9 = v4589;

    // 0x1817531a3: imul rsi, qword ptr [rbp - 0x28]
    rsi = v6476;

    // 0x1817531ac: mov r9, rdi
    r9 = v6488;

    // 0x1817531d0: imul rsi, r11
    rsi = v6527;

    // 0x1817531d4: sub rax, rdx
    rax = v6330;

    // 0x1817531d7: imul rax, r13
    rax = t96;

    // 0x1817531e2: add rsi, rdx
    rsi = v6553;

    // 0x1817531e5: add rsi, rax
    rsi = t97;

    // 0x1817531f2: add rax, rsi
    rax = t98;

    // 0x1817531f5: add rax, qword ptr [rbp - 8]
    rax = t99;

    // 0x1817531f9: mov r12, r8
    r12 = v6095;

    // 0x181753203: pop rbp
    rbp = v2057;

    // 0x1803a62d9: mov rsp, r12
    rsp = v6595;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5559;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5771;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6087;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6291;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6387;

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
    rax = v6430;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18018a079: mov rsi, r9
    rsi = v6651;

    // 0x18018a07c: mov rbp, r8
    rbp = v6629;

    // 0x18018a07f: mov r13, rdx
    r13 = v6639;

    // 0x18018a090: movabs r14, 0x7793d9114e601a9a
    r14 = 0x7793d9114e601a9a;

    // 0x18018a0a4: mov rdx, r9
    rdx = v6651;

    // 0x18018a0a7: imul rdx, rax
    rdx = t100;

    // 0x18018a0ab: mov rbx, rdx
    rbx = v6826;

    // 0x18018a0ae: shr rbx, 0x20
    rbx = t101;

    // 0x18018a0b2: mov rcx, rdx
    rcx = v6826;

    // 0x18018a0b5: shr rcx, 0x3c
    rcx = t102;

    // 0x18018a0b9: shr rbx, cl
    rbx = t103;

    // 0x18018a0bc: xor rbx, rdx
    rbx = t104;

    // 0x18018a0bf: imul rbx, rax
    rbx = t105;

    // 0x18018a0c3: xor rbx, r9
    rbx = t106;

    // 0x18018a0c6: lea rdx, [r13 + 0x13f8]
    rdx = t107;

    // 0x18018a0dc: imul rax, rbx
    rax = t108;

    // 0x18018a0ea: xor r15, r9
    r15 = t109;

    // 0x18018a0ed: xor r15, rax
    r15 = t110;

    // 0x18018a0f0: imul rdi, rbx
    rdi = t111;

    // 0x18018a0fb: sub rax, rdi
    rax = t112;

    // 0x18018a0fe: mov rcx, r15
    rcx = v6901;

    // 0x18018a101: call rax
    rsp = 0x7fff001fedc8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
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
    *(uint8_t*)0x7fff001fee7f = t120;
    *(uint8_t*)0x7fff001fee7e = t121;
    *(uint8_t*)0x7fff001fee7d = t122;
    *(uint8_t*)0x7fff001fee7c = t123;
    *(uint8_t*)0x7fff001fee7b = t124;
    *(uint8_t*)0x7fff001fee7a = t125;
    *(uint8_t*)0x7fff001fee79 = t126;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t127;
    *(uint8_t*)0x7fff001fee26 = t128;
    *(uint8_t*)0x7fff001fee25 = t129;
    *(uint8_t*)0x7fff001fee24 = t130;
    *(uint8_t*)0x7fff001fee23 = t131;
    *(uint8_t*)0x7fff001fee22 = t132;
    *(uint8_t*)0x7fff001fee21 = t133;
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
    *(uint8_t*)0x7fff001feebf = t134;
    *(uint8_t*)0x7fff001feebe = t135;
    *(uint8_t*)0x7fff001feebd = t136;
    *(uint8_t*)0x7fff001feebc = t137;
    *(uint8_t*)0x7fff001feebb = t138;
    *(uint8_t*)0x7fff001feeba = t139;
    *(uint8_t*)0x7fff001feeb9 = t140;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t141;
    *(uint8_t*)0x7fff001feec6 = t142;
    *(uint8_t*)0x7fff001feec5 = t143;
    *(uint8_t*)0x7fff001feec4 = t144;
    *(uint8_t*)0x7fff001feec3 = t145;
    *(uint8_t*)0x7fff001feec2 = t146;
    *(uint8_t*)0x7fff001feec1 = t147;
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
    *(uint8_t*)0x7fff001feee7 = t148;
    *(uint8_t*)0x7fff001feee6 = t149;
    *(uint8_t*)0x7fff001feee5 = t150;
    *(uint8_t*)0x7fff001feee4 = t151;
    *(uint8_t*)0x7fff001feee3 = t152;
    *(uint8_t*)0x7fff001feee2 = t153;
    *(uint8_t*)0x7fff001feee1 = t154;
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
    *(uint8_t*)0x7fff001feeff = t155;
    *(uint8_t*)0x7fff001feefe = t156;
    *(uint8_t*)0x7fff001feefd = t157;
    *(uint8_t*)0x7fff001feefc = t158;
    *(uint8_t*)0x7fff001feefb = t159;
    *(uint8_t*)0x7fff001feefa = t160;
    *(uint8_t*)0x7fff001feef9 = t161;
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
    *(uint8_t*)0x7fff001fef0f = t162;
    *(uint8_t*)0x7fff001fef0e = t163;
    *(uint8_t*)0x7fff001fef0d = t164;
    *(uint8_t*)0x7fff001fef0c = t165;
    *(uint8_t*)0x7fff001fef0b = t166;
    *(uint8_t*)0x7fff001fef0a = t167;
    *(uint8_t*)0x7fff001fef09 = t168;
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
    *(uint8_t*)0x7fff001fef37 = t169;
    *(uint8_t*)0x7fff001fef36 = t170;
    *(uint8_t*)0x7fff001fef35 = t171;
    *(uint8_t*)0x7fff001fef34 = t172;
    *(uint8_t*)0x7fff001fef33 = t173;
    *(uint8_t*)0x7fff001fef32 = t174;
    *(uint8_t*)0x7fff001fef31 = t175;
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
    *(uint8_t*)0x7fff001fef67 = t176;
    *(uint8_t*)0x7fff001fef66 = t177;
    *(uint8_t*)0x7fff001fef65 = t178;
    *(uint8_t*)0x7fff001fef64 = t179;
    *(uint8_t*)0x7fff001fef63 = t180;
    *(uint8_t*)0x7fff001fef62 = t181;
    *(uint8_t*)0x7fff001fef61 = t182;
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
    *(uint8_t*)0x7fff001fef7f = t183;
    *(uint8_t*)0x7fff001fef7e = t184;
    *(uint8_t*)0x7fff001fef7d = t185;
    *(uint8_t*)0x7fff001fef7c = t186;
    *(uint8_t*)0x7fff001fef7b = t187;
    *(uint8_t*)0x7fff001fef7a = t188;
    *(uint8_t*)0x7fff001fef79 = t189;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t190;
    *(uint8_t*)0x7fff001fefbe = t191;
    *(uint8_t*)0x7fff001fefbd = t192;
    *(uint8_t*)0x7fff001fefbc = t193;
    *(uint8_t*)0x7fff001fefbb = t194;
    *(uint8_t*)0x7fff001fefba = t195;
    *(uint8_t*)0x7fff001fefb9 = t196;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a5585: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181511f38: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181511f49: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181752663: push rbp
    *(uint8_t*)0x7fff001fee37 = t190;
    *(uint8_t*)0x7fff001fee36 = t191;
    *(uint8_t*)0x7fff001fee35 = t192;
    *(uint8_t*)0x7fff001fee34 = t193;
    *(uint8_t*)0x7fff001fee33 = t194;
    *(uint8_t*)0x7fff001fee32 = t195;
    *(uint8_t*)0x7fff001fee31 = t196;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181752672: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x38;
    *(uint8_t*)0x7fff001fedd6 = 0x9d;
    *(uint8_t*)0x7fff001fedd5 = 0xf0;
    *(uint8_t*)0x7fff001fedd4 = 0x51;
    *(uint8_t*)0x7fff001fedd3 = 0x1d;
    *(uint8_t*)0x7fff001fedd2 = 0xf3;
    *(uint8_t*)0x7fff001fedd1 = 0xbf;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x18175267b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t197;
    *(uint8_t*)0x7fff001fed6e = t198;
    *(uint8_t*)0x7fff001fed6d = t199;
    *(uint8_t*)0x7fff001fed6c = t200;
    *(uint8_t*)0x7fff001fed6b = t201;
    *(uint8_t*)0x7fff001fed6a = t202;
    *(uint8_t*)0x7fff001fed69 = t203;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x181752687: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t204;
    *(uint8_t*)0x7fff001fee16 = t205;
    *(uint8_t*)0x7fff001fee15 = t206;
    *(uint8_t*)0x7fff001fee14 = t207;
    *(uint8_t*)0x7fff001fee13 = t208;
    *(uint8_t*)0x7fff001fee12 = t209;
    *(uint8_t*)0x7fff001fee11 = t210;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x181752690: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x7f;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x1817526bd: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4526b0c5becf5316;

    // 0x1817526c0: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0xf8;
    *(uint8_t*)0x7fff001fedf6 = 0x66;
    *(uint8_t*)0x7fff001fedf5 = 0xa2;
    *(uint8_t*)0x7fff001fedf4 = 0x3b;
    *(uint8_t*)0x7fff001fedf3 = 0x7a;
    *(uint8_t*)0x7fff001fedf2 = 0x7f;
    *(uint8_t*)0x7fff001fedf1 = 0xe1;
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x1817526cb: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2885;

    // 0x1817526f1: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t211;
    *(uint8_t*)0x7fff001fed7e = t212;
    *(uint8_t*)0x7fff001fed7d = t213;
    *(uint8_t*)0x7fff001fed7c = t214;
    *(uint8_t*)0x7fff001fed7b = t215;
    *(uint8_t*)0x7fff001fed7a = t216;
    *(uint8_t*)0x7fff001fed79 = t217;
    *(uint64_t*)0x7fff001fed78 = v2930;

    // 0x18175270d: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t218;
    *(uint8_t*)0x7fff001fed66 = t219;
    *(uint8_t*)0x7fff001fed65 = t220;
    *(uint8_t*)0x7fff001fed64 = t221;
    *(uint8_t*)0x7fff001fed63 = t222;
    *(uint8_t*)0x7fff001fed62 = t223;
    *(uint8_t*)0x7fff001fed61 = t224;
    *(uint64_t*)0x7fff001fed60 = v2965;

    // 0x18175271c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t225;
    *(uint8_t*)0x7fff001fee1e = t226;
    *(uint8_t*)0x7fff001fee1d = t227;
    *(uint8_t*)0x7fff001fee1c = t228;
    *(uint8_t*)0x7fff001fee1b = t229;
    *(uint8_t*)0x7fff001fee1a = t230;
    *(uint8_t*)0x7fff001fee19 = t231;
    *(uint64_t*)0x7fff001fee18 = v2978;

    // 0x181752728: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t232;
    *(uint8_t*)0x7fff001fed5e = t233;
    *(uint8_t*)0x7fff001fed5d = t234;
    *(uint8_t*)0x7fff001fed5c = t235;
    *(uint8_t*)0x7fff001fed5b = t236;
    *(uint8_t*)0x7fff001fed5a = t237;
    *(uint8_t*)0x7fff001fed59 = t238;
    *(uint64_t*)0x7fff001fed58 = v2991;

    // 0x181752737: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t239;
    *(uint8_t*)0x7fff001fed86 = t240;
    *(uint8_t*)0x7fff001fed85 = t241;
    *(uint8_t*)0x7fff001fed84 = t242;
    *(uint8_t*)0x7fff001fed83 = t243;
    *(uint8_t*)0x7fff001fed82 = t244;
    *(uint8_t*)0x7fff001fed81 = t245;
    *(uint64_t*)0x7fff001fed80 = v3004;

    // 0x181752746: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3017;

    // 0x1817527ef: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3132;

    // 0x181752825: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2955;

    // 0x181752872: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181752880: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3360;

    // 0x1817528d1: cmp rdx, rax
    *(bytes<0>*)<sym> = v3451;

    // 0x181752901: cmp r11, rax
    *(bytes<0>*)<sym> = v3545;

    // 0x181752909: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18175291d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18175293e: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3662;

    // 0x181752948: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3032;

    // 0x18175294f: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3694;

    // 0x181752956: cmp r15, rax
    *(bytes<0>*)<sym> = v3694;

    // 0x18175295c: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181752965: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3744;

    // 0x181752983: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x181752a7b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4109;

    // 0x181752b3b: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4165;

    // 0x181752b81: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x78;
    *(uint8_t*)0x7fff001fed96 = 0x6;
    *(uint8_t*)0x7fff001fed95 = 0x8e;
    *(uint8_t*)0x7fff001fed94 = 0x43;
    *(uint8_t*)0x7fff001fed93 = 0x98;
    *(uint8_t*)0x7fff001fed92 = 0xf3;
    *(uint8_t*)0x7fff001fed91 = 0x90;
    *(uint64_t*)0x7fff001fed90 = v4412;

    // 0x181752bd9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x645f72ab4974133d;

    // 0x181752c10: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x8;
    *(uint8_t*)0x7fff001fedbe = 0x9d;
    *(uint8_t*)0x7fff001fedbd = 0xc8;
    *(uint8_t*)0x7fff001fedbc = 0xc3;
    *(uint8_t*)0x7fff001fedbb = 0xd3;
    *(uint8_t*)0x7fff001fedba = 0xca;
    *(uint8_t*)0x7fff001fedb9 = 0xfb;
    *(uint64_t*)0x7fff001fedb8 = v4589;

    // 0x181752ce4: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4834;

    // 0x181752d15: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4887;

    // 0x181752d66: cmp rax, rcx
    *(bytes<0>*)<sym> = t246;

    // 0x181752d6d: movzx eax, sil
    *(bytes<0>*)<sym> = t247;
    *(bytes<0>*)<sym> = t248;

    // 0x181752d71: and r13d, eax
    *(bytes<0>*)<sym> = t249;

    // 0x181752dd7: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t250;
    *(uint8_t*)0x7fff001fee2e = t251;
    *(uint8_t*)0x7fff001fee2d = t252;
    *(uint8_t*)0x7fff001fee2c = t253;
    *(uint8_t*)0x7fff001fee2b = t254;
    *(uint8_t*)0x7fff001fee2a = t255;
    *(uint8_t*)0x7fff001fee29 = t256;
    *(uint64_t*)0x7fff001fee28 = v5131;

    // 0x181752dfc: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x181752e03: cmp rsi, rcx
    *(bytes<0>*)<sym> = v5189;

    // 0x181752e37: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x181752e3e: cmp rdx, rax
    *(bytes<0>*)<sym> = v5258;

    // 0x181752e8f: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5395;

    // 0x181752efd: mov qword ptr [r8], r14
    *(uint8_t*)0x7fff001fee47 = t257;
    *(uint8_t*)0x7fff001fee46 = t258;
    *(uint8_t*)0x7fff001fee45 = t259;
    *(uint8_t*)0x7fff001fee44 = t260;
    *(uint8_t*)0x7fff001fee43 = t261;
    *(uint8_t*)0x7fff001fee42 = t262;
    *(uint8_t*)0x7fff001fee41 = t263;
    *(uint64_t*)0x7fff001fee40 = v5139;

    // 0x181752f00: mov qword ptr [r8 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t264;
    *(uint8_t*)0x7fff001fee7e = t265;
    *(uint8_t*)0x7fff001fee7d = t266;
    *(uint8_t*)0x7fff001fee7c = t267;
    *(uint8_t*)0x7fff001fee7b = t268;
    *(uint8_t*)0x7fff001fee7a = t269;
    *(uint8_t*)0x7fff001fee79 = t270;
    *(uint64_t*)0x7fff001fee78 = v5559;

    // 0x181752f11: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xa3;
    *(uint8_t*)0x7fff001fee1e = 0xf8;
    *(uint8_t*)0x7fff001fee1d = 0xfa;
    *(uint8_t*)0x7fff001fee1c = 0xe2;
    *(uint8_t*)0x7fff001fee1b = 0x12;
    *(uint8_t*)0x7fff001fee1a = 0x57;
    *(uint8_t*)0x7fff001fee19 = 0x9a;
    *(uint64_t*)0x7fff001fee18 = v5593;

    // 0x181752f22: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x76;
    *(uint8_t*)0x7fff001fee16 = 0xc4;
    *(uint8_t*)0x7fff001fee15 = 0xbd;
    *(uint8_t*)0x7fff001fee14 = 0x6;
    *(uint8_t*)0x7fff001fee13 = 0xc9;
    *(uint8_t*)0x7fff001fee12 = 0x2e;
    *(uint8_t*)0x7fff001fee11 = 0x35;
    *(uint64_t*)0x7fff001fee10 = v5613;

    // 0x181752f2c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t271;
    *(uint8_t*)0x7fff001fedb6 = t272;
    *(uint8_t*)0x7fff001fedb5 = t273;
    *(uint8_t*)0x7fff001fedb4 = t274;
    *(uint8_t*)0x7fff001fedb3 = t275;
    *(uint8_t*)0x7fff001fedb2 = t276;
    *(uint8_t*)0x7fff001fedb1 = t277;
    *(uint64_t*)0x7fff001fedb0 = v5634;

    // 0x181752f93: mov qword ptr [r8 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t278;
    *(uint8_t*)0x7fff001feebe = t279;
    *(uint8_t*)0x7fff001feebd = t280;
    *(uint8_t*)0x7fff001feebc = t281;
    *(uint8_t*)0x7fff001feebb = t282;
    *(uint8_t*)0x7fff001feeba = t283;
    *(uint8_t*)0x7fff001feeb9 = t284;
    *(uint64_t*)0x7fff001feeb8 = v5771;

    // 0x181752faf: cmp rax, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x18175307a: mov qword ptr [r8 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t285;
    *(uint8_t*)0x7fff001feec6 = t286;
    *(uint8_t*)0x7fff001feec5 = t287;
    *(uint8_t*)0x7fff001feec4 = t288;
    *(uint8_t*)0x7fff001feec3 = t289;
    *(uint8_t*)0x7fff001feec2 = t290;
    *(uint8_t*)0x7fff001feec1 = t291;
    *(uint64_t*)0x7fff001feec0 = v6087;

    // 0x1817530fb: mov qword ptr [r8 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t292;
    *(uint8_t*)0x7fff001fef0e = t293;
    *(uint8_t*)0x7fff001fef0d = t294;
    *(uint8_t*)0x7fff001fef0c = t295;
    *(uint8_t*)0x7fff001fef0b = t296;
    *(uint8_t*)0x7fff001fef0a = t297;
    *(uint8_t*)0x7fff001fef09 = t298;
    *(uint64_t*)0x7fff001fef08 = v6291;

    // 0x18175314c: mov qword ptr [r8 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
    *(uint64_t*)0x7fff001fef60 = v6387;

    // 0x181753170: mov qword ptr [r8 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t306;
    *(uint8_t*)0x7fff001fefb6 = t307;
    *(uint8_t*)0x7fff001fefb5 = t308;
    *(uint8_t*)0x7fff001fefb4 = t309;
    *(uint8_t*)0x7fff001fefb3 = t310;
    *(uint8_t*)0x7fff001fefb2 = t311;
    *(uint8_t*)0x7fff001fefb1 = t312;
    *(uint64_t*)0x7fff001fefb0 = v6430;

    // 0x181753181: mov qword ptr [r8 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6449;

    // 0x1817531bf: mov qword ptr [r8 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v6508;

    // 0x1803a62dc: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x62;
    *(uint64_t*)0x7fff001fee38 = 0x1803a62e1;

    // 0x1803a62e9: call 0x18018a066
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x62;
    *(uint64_t*)0x7fff001feff8 = 0x1803a62ee;

    // 0x18018a066: push r15
    *(uint8_t*)0x7fff001feff7 = t313;
    *(uint8_t*)0x7fff001feff6 = t314;
    *(uint8_t*)0x7fff001feff5 = t315;
    *(uint8_t*)0x7fff001feff4 = t316;
    *(uint8_t*)0x7fff001feff3 = t317;
    *(uint8_t*)0x7fff001feff2 = t318;
    *(uint8_t*)0x7fff001feff1 = t319;
    *(uint64_t*)0x7fff001feff0 = v6645;

    // 0x18018a068: push r14
    *(uint8_t*)0x7fff001fefef = t320;
    *(uint8_t*)0x7fff001fefee = t321;
    *(uint8_t*)0x7fff001fefed = t322;
    *(uint8_t*)0x7fff001fefec = t323;
    *(uint8_t*)0x7fff001fefeb = t324;
    *(uint8_t*)0x7fff001fefea = t325;
    *(uint8_t*)0x7fff001fefe9 = t326;
    *(uint64_t*)0x7fff001fefe8 = v6649;

    // 0x18018a06a: push r13
    *(uint8_t*)0x7fff001fefe7 = t327;
    *(uint8_t*)0x7fff001fefe6 = t328;
    *(uint8_t*)0x7fff001fefe5 = t329;
    *(uint8_t*)0x7fff001fefe4 = t330;
    *(uint8_t*)0x7fff001fefe3 = t331;
    *(uint8_t*)0x7fff001fefe2 = t332;
    *(uint8_t*)0x7fff001fefe1 = t333;
    *(uint64_t*)0x7fff001fefe0 = v6669;

    // 0x18018a06c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6659;

    // 0x18018a06e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t334;
    *(uint8_t*)0x7fff001fefd6 = t335;
    *(uint8_t*)0x7fff001fefd5 = t336;
    *(uint8_t*)0x7fff001fefd4 = t337;
    *(uint8_t*)0x7fff001fefd3 = t338;
    *(uint8_t*)0x7fff001fefd2 = t339;
    *(uint8_t*)0x7fff001fefd1 = t340;
    *(uint64_t*)0x7fff001fefd0 = v6665;

    // 0x18018a06f: push rdi
    *(uint8_t*)0x7fff001fefcf = t341;
    *(uint8_t*)0x7fff001fefce = t342;
    *(uint8_t*)0x7fff001fefcd = t343;
    *(uint8_t*)0x7fff001fefcc = t344;
    *(uint8_t*)0x7fff001fefcb = t345;
    *(uint8_t*)0x7fff001fefca = t346;
    *(uint8_t*)0x7fff001fefc9 = t347;
    *(uint64_t*)0x7fff001fefc8 = v6623;

    // 0x18018a070: push rbp
    *(uint8_t*)0x7fff001fefc7 = t348;
    *(uint8_t*)0x7fff001fefc6 = t349;
    *(uint8_t*)0x7fff001fefc5 = t350;
    *(uint8_t*)0x7fff001fefc4 = t351;
    *(uint8_t*)0x7fff001fefc3 = t352;
    *(uint8_t*)0x7fff001fefc2 = t353;
    *(uint8_t*)0x7fff001fefc1 = t354;
    *(uint64_t*)0x7fff001fefc0 = v6679;

    // 0x18018a071: push rbx
    *(uint8_t*)0x7fff001fefbf = t355;
    *(uint8_t*)0x7fff001fefbe = t356;
    *(uint8_t*)0x7fff001fefbd = t357;
    *(uint8_t*)0x7fff001fefbc = t358;
    *(uint8_t*)0x7fff001fefbb = t359;
    *(uint8_t*)0x7fff001fefba = t360;
    *(uint8_t*)0x7fff001fefb9 = t361;
    *(uint64_t*)0x7fff001fefb8 = v6657;

    // 0x18018a082: mov dword ptr [rsp + 0x28], ecx
    *(uint8_t*)0x7fff001fedfb = t362;
    *(uint8_t*)0x7fff001fedfa = t363;
    *(uint8_t*)0x7fff001fedf9 = t364;
    *(uint32_t*)0x7fff001fedf8 = t365;

    // 0x18018a0cd: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t366;
    *(uint8_t*)0x7fff001fee06 = t367;
    *(uint8_t*)0x7fff001fee05 = t368;
    *(uint8_t*)0x7fff001fee04 = t369;
    *(uint8_t*)0x7fff001fee03 = t370;
    *(uint8_t*)0x7fff001fee02 = t371;
    *(uint8_t*)0x7fff001fee01 = t372;
    *(uint64_t*)0x7fff001fee00 = v6873;

    // 0x18018a101: call rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x80;
    *(uint8_t*)0x7fff001fedca = 0x18;
    *(uint8_t*)0x7fff001fedc9 = 0xa1;
    *(uint64_t*)0x7fff001fedc8 = 0x18018a103;

    // 0x28e8982065fe4441: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t373;
    *(uint8_t*)0x28e8982065fe4441 = t373;

    // 0x28e8982065fe4443: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t374;
    *(uint8_t*)0x28e8982065fe4441 = t374;

    // 0x28e8982065fe4445: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t375;
    *(uint8_t*)0x28e8982065fe4441 = t375;

    // 0x28e8982065fe4447: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t376;
    *(uint8_t*)0x28e8982065fe4441 = t376;

    // 0x28e8982065fe4449: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t377;
    *(uint8_t*)0x28e8982065fe4441 = t377;

    // 0x28e8982065fe444b: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t378;
    *(uint8_t*)0x28e8982065fe4441 = t378;

    // 0x28e8982065fe444d: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t379;
    *(uint8_t*)0x28e8982065fe4441 = t379;

    // 0x28e8982065fe444f: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t380;
    *(uint8_t*)0x28e8982065fe4441 = t380;

    // 0x28e8982065fe4451: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t381;
    *(uint8_t*)0x28e8982065fe4441 = t381;

    // 0x28e8982065fe4453: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t382;
    *(uint8_t*)0x28e8982065fe4441 = t382;

    // 0x28e8982065fe4455: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t383;
    *(uint8_t*)0x28e8982065fe4441 = t383;

    // 0x28e8982065fe4457: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t384;
    *(uint8_t*)0x28e8982065fe4441 = t384;

    // 0x28e8982065fe4459: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t385;
    *(uint8_t*)0x28e8982065fe4441 = t385;

    // 0x28e8982065fe445b: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t386;
    *(uint8_t*)0x28e8982065fe4441 = t386;

    // 0x28e8982065fe445d: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t387;
    *(uint8_t*)0x28e8982065fe4441 = t387;

    // 0x28e8982065fe445f: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t388;
    *(uint8_t*)0x28e8982065fe4441 = t388;

    // 0x28e8982065fe4461: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t389;
    *(uint8_t*)0x28e8982065fe4441 = t389;

    // 0x28e8982065fe4463: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t390;
    *(uint8_t*)0x28e8982065fe4441 = t390;

    // 0x28e8982065fe4465: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t391;
    *(uint8_t*)0x28e8982065fe4441 = t391;

    // 0x28e8982065fe4467: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t392;
    *(uint8_t*)0x28e8982065fe4441 = t392;

    // 0x28e8982065fe4469: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t393;
    *(uint8_t*)0x28e8982065fe4441 = t393;

    // 0x28e8982065fe446b: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t394;
    *(uint8_t*)0x28e8982065fe4441 = t394;

    // 0x28e8982065fe446d: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t395;
    *(uint8_t*)0x28e8982065fe4441 = t395;

    // 0x28e8982065fe446f: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t396;
    *(uint8_t*)0x28e8982065fe4441 = t396;

    // 0x28e8982065fe4471: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t397;
    *(uint8_t*)0x28e8982065fe4441 = t397;

    // 0x28e8982065fe4473: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t398;
    *(uint8_t*)0x28e8982065fe4441 = t398;

    // 0x28e8982065fe4475: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t399;
    *(uint8_t*)0x28e8982065fe4441 = t399;

    // 0x28e8982065fe4477: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t400;
    *(uint8_t*)0x28e8982065fe4441 = t400;

    // 0x28e8982065fe4479: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t401;
    *(uint8_t*)0x28e8982065fe4441 = t401;

    // 0x28e8982065fe447b: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t402;
    *(uint8_t*)0x28e8982065fe4441 = t402;

    // 0x28e8982065fe447d: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t403;
    *(uint8_t*)0x28e8982065fe4441 = t403;

    // 0x28e8982065fe447f: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t404;
    *(uint8_t*)0x28e8982065fe4441 = t404;

    // 0x28e8982065fe4481: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t405;
    *(uint8_t*)0x28e8982065fe4441 = t405;

    // 0x28e8982065fe4483: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t406;
    *(uint8_t*)0x28e8982065fe4441 = t406;

    // 0x28e8982065fe4485: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t407;
    *(uint8_t*)0x28e8982065fe4441 = t407;

    // 0x28e8982065fe4487: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t408;
    *(uint8_t*)0x28e8982065fe4441 = t408;

    // 0x28e8982065fe4489: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t409;
    *(uint8_t*)0x28e8982065fe4441 = t409;

    // 0x28e8982065fe448b: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t410;
    *(uint8_t*)0x28e8982065fe4441 = t410;

    // 0x28e8982065fe448d: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t411;
    *(uint8_t*)0x28e8982065fe4441 = t411;

    // 0x28e8982065fe448f: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t412;
    *(uint8_t*)0x28e8982065fe4441 = t412;

    // 0x28e8982065fe4491: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t413;
    *(uint8_t*)0x28e8982065fe4441 = t413;

    // 0x28e8982065fe4493: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t414;
    *(uint8_t*)0x28e8982065fe4441 = t414;

    // 0x28e8982065fe4495: add byte ptr [rax], al
    *(uint8_t*)0x28e8982065fe4441 = t415;
    *(uint8_t*)0x28e8982065fe4441 = t415;
```

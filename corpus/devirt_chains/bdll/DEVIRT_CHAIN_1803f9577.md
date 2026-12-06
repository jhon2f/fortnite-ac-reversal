# Devirtualized pseudocode — chain bdll_1803f9577

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f9577` |
| seed | `0x8511e97b65f0f814` |
| insns_emulated | `3633` |
| expected_insns | `956` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x146e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 901 |
| raw mem_writes | 6392 |
| stmts after lifting | 2147 |
| constant-only writes before fold | 1375 |
| constant-only writes after fold  | 1375 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 755 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x18031d900
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1470
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2931 + v2048)
    t3 = concat(extract<63:8>(v2247), 0x1)
    t4 = (v5359 ^ v5355)
    t5 = (v5361 * v5355)
    t6 = (v5372 >> 0x3c)
    t7 = (v5381 >> 0x20)
    t8 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
    t9 = (v5390 ^ v5368)
   t10 = (v5405 * v5355)
   t11 = (v5418 ^ v5416)
   t12 = (v5420 * v5416)
   t13 = (v5431 >> 0x3c)
   t14 = (v5440 >> 0x20)
   t15 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
   t16 = (v5449 ^ v5427)
   t17 = (v5456 * v5416)
   t18 = (v5412 ^ v5463)
   t19 = (v5474 ^ v5467)
   t20 = (v5485 ^ v5483)
   t21 = (v5487 * v5483)
   t22 = (v5498 >> 0x3c)
   t23 = (v5507 >> 0x20)
   t24 = (v5509 >> (zext<64>(extract<7:0>(v5500)) & 0x3f))
   t25 = (v5516 ^ v5494)
   t26 = (v5523 * v5483)
   t27 = (v5530 ^ v5463)
   t28 = (v5543 ^ v5541)
   t29 = (v5545 * v5541)
   t30 = (v5556 >> 0x3c)
   t31 = (v5565 >> 0x20)
   t32 = (v5567 >> (zext<64>(extract<7:0>(v5558)) & 0x3f))
   t33 = (v5581 ^ v5534)
   t34 = (v5583 | v5476)
   t35 = (v5574 ^ v5552)
   t36 = (v5597 * v5541)
   t37 = (v5604 ^ v5463)
   t38 = (v5615 ^ v5608)
   t39 = (v5617 | v5590)
   t40 = concat(0x0, ((v5678 == 1) ? 0x1 : 0x0))
   t41 = (v5357 ^ v5682)
   t42 = (v5684 * v5682)
   t43 = (v5695 >> 0x3c)
   t44 = (v5704 >> 0x20)
   t45 = (v5706 >> (zext<64>(extract<7:0>(v5697)) & 0x3f))
   t46 = (v5713 ^ v5691)
   t47 = (v5724 * v5682)
   t48 = (v5731 ^ v5463)
   t49 = (v5742 + v5735)
   t50 = zext<?>(v5752)
   t51 = (v5770 * v5753)
   t52 = (v5662 + v5778)
   t53 = (v5639 - v5795)
   t54 = (v5822 + v5814)
   t55 = (v6200 | v5782)
   t56 = (v6223 * v6214)
   t57 = (v6183 - v6231)
   t58 = -(v5778)
   t59 = (v6309 + v6302)
   t60 = (v6317 - v5958)
   t61 = (v6333 + v6325)
   t62 = (v6343 + v5795)
   t63 = (v6351 + v5958)
   t64 = (v6367 + v6359)
   t65 = (v6415 - v6422)
   t66 = (v6432 + v6424)
   t67 = (v6455 + v6422)
   t68 = (v6491 * v6493)
   t69 = (v6508 - v6495)
   t70 = (v6524 + v6516)
   t71 = (v6493 - v6495)
   t72 = (v6538 - v6534)
   t73 = (v6534 + v6495)
   t74 = (v6562 + v6554)
   t75 = (v6672 - v6679)
   t76 = (v6689 + v6681)
   t77 = (v6699 + v6679)
   t78 = (v6214 | v6446)
   t79 = (v6736 * v6729)
   t80 = (v6742 + v6738)
   t81 = (v6744 * v2978)
   t82 = (v6231 + v6758)
   t83 = (v6774 + v6766)
   t84 = (v6776 + v6762)
   t85 = zext<?>(v6899)
   t86 = (v7415 * v5753)
   t87 = -(v7423)
   t88 = (v7435 + v7427)
   t89 = (v7427 - v7445)
   t90 = (v7457 + v7449)
   t91 = (v7495 + v7423)
   t92 = (v7503 + v7445)
   t93 = (v7527 + v7519)
   t94 = (v7529 + v6390)
   t95 = extract<63:56>(v2059)
   t96 = extract<55:48>(v2059)
   t97 = extract<47:40>(v2059)
   t98 = extract<39:32>(v2059)
   t99 = extract<31:24>(v2059)
  t100 = extract<23:16>(v2059)
  t101 = extract<15:8>(v2059)
  t102 = extract<63:56>(v2050)
  t103 = extract<55:48>(v2050)
  t104 = extract<47:40>(v2050)
  t105 = extract<39:32>(v2050)
  t106 = extract<31:24>(v2050)
  t107 = extract<23:16>(v2050)
  t108 = extract<15:8>(v2050)
  t109 = extract<63:56>(v2056)
  t110 = extract<55:48>(v2056)
  t111 = extract<47:40>(v2056)
  t112 = extract<39:32>(v2056)
  t113 = extract<31:24>(v2056)
  t114 = extract<23:16>(v2056)
  t115 = extract<15:8>(v2056)
  t116 = extract<63:56>(v2048)
  t117 = extract<55:48>(v2048)
  t118 = extract<47:40>(v2048)
  t119 = extract<39:32>(v2048)
  t120 = extract<31:24>(v2048)
  t121 = extract<23:16>(v2048)
  t122 = extract<15:8>(v2048)
  t123 = extract<63:56>(v2049)
  t124 = extract<55:48>(v2049)
  t125 = extract<47:40>(v2049)
  t126 = extract<39:32>(v2049)
  t127 = extract<31:24>(v2049)
  t128 = extract<23:16>(v2049)
  t129 = extract<15:8>(v2049)
  t130 = extract<63:56>(v2055)
  t131 = extract<55:48>(v2055)
  t132 = extract<47:40>(v2055)
  t133 = extract<39:32>(v2055)
  t134 = extract<31:24>(v2055)
  t135 = extract<23:16>(v2055)
  t136 = extract<15:8>(v2055)
  t137 = extract<63:56>(v2054)
  t138 = extract<55:48>(v2054)
  t139 = extract<47:40>(v2054)
  t140 = extract<39:32>(v2054)
  t141 = extract<31:24>(v2054)
  t142 = extract<23:16>(v2054)
  t143 = extract<15:8>(v2054)
  t144 = extract<63:56>(v2051)
  t145 = extract<55:48>(v2051)
  t146 = extract<47:40>(v2051)
  t147 = extract<39:32>(v2051)
  t148 = extract<31:24>(v2051)
  t149 = extract<23:16>(v2051)
  t150 = extract<15:8>(v2051)
  t151 = extract<63:56>(v2247)
  t152 = extract<55:48>(v2247)
  t153 = extract<47:40>(v2247)
  t154 = extract<39:32>(v2247)
  t155 = extract<31:24>(v2247)
  t156 = extract<23:16>(v2247)
  t157 = extract<15:8>(v2247)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2053)
  t166 = extract<55:48>(v2053)
  t167 = extract<47:40>(v2053)
  t168 = extract<39:32>(v2053)
  t169 = extract<31:24>(v2053)
  t170 = extract<23:16>(v2053)
  t171 = extract<15:8>(v2053)
  t172 = extract<63:56>(v2057)
  t173 = extract<55:48>(v2057)
  t174 = extract<47:40>(v2057)
  t175 = extract<39:32>(v2057)
  t176 = extract<31:24>(v2057)
  t177 = extract<23:16>(v2057)
  t178 = extract<15:8>(v2057)
  t179 = extract<63:56>(v2805)
  t180 = extract<55:48>(v2805)
  t181 = extract<47:40>(v2805)
  t182 = extract<39:32>(v2805)
  t183 = extract<31:24>(v2805)
  t184 = extract<23:16>(v2805)
  t185 = extract<15:8>(v2805)
  t186 = extract<63:56>(v2818)
  t187 = extract<55:48>(v2818)
  t188 = extract<47:40>(v2818)
  t189 = extract<39:32>(v2818)
  t190 = extract<31:24>(v2818)
  t191 = extract<23:16>(v2818)
  t192 = extract<15:8>(v2818)
  t193 = extract<63:56>(v2933)
  t194 = extract<55:48>(v2933)
  t195 = extract<47:40>(v2933)
  t196 = extract<39:32>(v2933)
  t197 = extract<31:24>(v2933)
  t198 = extract<23:16>(v2933)
  t199 = extract<15:8>(v2933)
  t200 = extract<63:56>(v2952)
  t201 = extract<55:48>(v2952)
  t202 = extract<47:40>(v2952)
  t203 = extract<39:32>(v2952)
  t204 = extract<31:24>(v2952)
  t205 = extract<23:16>(v2952)
  t206 = extract<15:8>(v2952)
  t207 = extract<63:56>(v2965)
  t208 = extract<55:48>(v2965)
  t209 = extract<47:40>(v2965)
  t210 = extract<39:32>(v2965)
  t211 = extract<31:24>(v2965)
  t212 = extract<23:16>(v2965)
  t213 = extract<15:8>(v2965)
  t214 = extract<63:56>(v3006)
  t215 = extract<55:48>(v3006)
  t216 = extract<47:40>(v3006)
  t217 = extract<39:32>(v3006)
  t218 = extract<31:24>(v3006)
  t219 = extract<23:16>(v3006)
  t220 = extract<15:8>(v3006)
  t221 = extract<63:56>(v2978)
  t222 = extract<55:48>(v2978)
  t223 = extract<47:40>(v2978)
  t224 = extract<39:32>(v2978)
  t225 = extract<31:24>(v2978)
  t226 = extract<23:16>(v2978)
  t227 = extract<15:8>(v2978)
  t228 = extract<63:56>(v3071)
  t229 = extract<55:48>(v3071)
  t230 = extract<47:40>(v3071)
  t231 = extract<39:32>(v3071)
  t232 = extract<31:24>(v3071)
  t233 = extract<23:16>(v3071)
  t234 = extract<15:8>(v3071)
  t235 = extract<15:0>(v3006)
  t236 = extract<31:24>(v4284)
  t237 = extract<23:16>(v4284)
  t238 = extract<15:8>(v4284)
  t239 = extract<31:0>(v4284)
  t240 = extract<15:0>(v4284)
  t241 = (extract<31:0>(v5680) & 0x1)
  t242 = extract<63:56>(v5753)
  t243 = extract<55:48>(v5753)
  t244 = extract<47:40>(v5753)
  t245 = extract<39:32>(v5753)
  t246 = extract<31:24>(v5752)
  t247 = extract<23:16>(v5752)
  t248 = extract<15:8>(v5752)
  t249 = extract<63:56>(v5795)
  t250 = extract<55:48>(v5795)
  t251 = extract<47:40>(v5795)
  t252 = extract<39:32>(v5795)
  t253 = extract<31:24>(v5795)
  t254 = extract<23:16>(v5795)
  t255 = extract<15:8>(v5795)
  t256 = extract<63:56>(v6390)
  t257 = extract<55:48>(v6390)
  t258 = extract<47:40>(v6390)
  t259 = extract<39:32>(v6390)
  t260 = extract<31:24>(v6390)
  t261 = extract<23:16>(v6390)
  t262 = extract<15:8>(v6390)
  t263 = extract<63:56>(v6398)
  t264 = extract<55:48>(v6398)
  t265 = extract<47:40>(v6398)
  t266 = extract<39:32>(v6398)
  t267 = extract<31:24>(v6398)
  t268 = extract<23:16>(v6398)
  t269 = extract<15:8>(v6398)
  t270 = extract<63:56>(v6459)
  t271 = extract<55:48>(v6459)
  t272 = extract<47:40>(v6459)
  t273 = extract<39:32>(v6459)
  t274 = extract<31:24>(v6459)
  t275 = extract<23:16>(v6459)
  t276 = extract<15:8>(v6459)
  t277 = extract<63:56>(v6576)
  t278 = extract<55:48>(v6576)
  t279 = extract<47:40>(v6576)
  t280 = extract<39:32>(v6576)
  t281 = extract<31:24>(v6576)
  t282 = extract<23:16>(v6576)
  t283 = extract<15:8>(v6576)
  t284 = extract<63:56>(v6703)
  t285 = extract<55:48>(v6703)
  t286 = extract<47:40>(v6703)
  t287 = extract<39:32>(v6703)
  t288 = extract<31:24>(v6703)
  t289 = extract<23:16>(v6703)
  t290 = extract<15:8>(v6703)
  t291 = (0x1 | v5752)
  t292 = extract<63:56>(v6752)
  t293 = extract<55:48>(v6752)
  t294 = extract<47:40>(v6752)
  t295 = extract<39:32>(v6752)
  t296 = extract<31:24>(v6752)
  t297 = extract<23:16>(v6752)
  t298 = extract<15:8>(v6752)
  t299 = extract<63:56>(v6784)
  t300 = extract<55:48>(v6784)
  t301 = extract<47:40>(v6784)
  t302 = extract<39:32>(v6784)
  t303 = extract<31:24>(v6784)
  t304 = extract<23:16>(v6784)
  t305 = extract<15:8>(v6784)
  t306 = extract<7:0>(v7625)
  t307 = (0x2 * extract<7:0>(v7625))
  t308 = (0x3 * extract<7:0>(v7625))
  t309 = (0x4 * extract<7:0>(v7625))
  t310 = (0x5 * extract<7:0>(v7625))
  t311 = (0x6 * extract<7:0>(v7625))
  t312 = (0x7 * extract<7:0>(v7625))
  t313 = (0x8 * extract<7:0>(v7625))
  t314 = (0x9 * extract<7:0>(v7625))
  t315 = (0xa * extract<7:0>(v7625))
  t316 = (0xb * extract<7:0>(v7625))
  t317 = (0xc * extract<7:0>(v7625))
  t318 = (0xd * extract<7:0>(v7625))
  t319 = (0xe * extract<7:0>(v7625))
  t320 = (0xf * extract<7:0>(v7625))
  t321 = (0x10 * extract<7:0>(v7625))
  t322 = (0x11 * extract<7:0>(v7625))
  t323 = (0x12 * extract<7:0>(v7625))
  t324 = (0x13 * extract<7:0>(v7625))
  t325 = (0x14 * extract<7:0>(v7625))
  t326 = (0x15 * extract<7:0>(v7625))
  t327 = (0x16 * extract<7:0>(v7625))
  t328 = (0x17 * extract<7:0>(v7625))
  t329 = (0x18 * extract<7:0>(v7625))
  t330 = (0x19 * extract<7:0>(v7625))
  t331 = (0x1a * extract<7:0>(v7625))
  t332 = (0x1b * extract<7:0>(v7625))
  t333 = (0x1c * extract<7:0>(v7625))
  t334 = (0x1d * extract<7:0>(v7625))
  t335 = (0x1e * extract<7:0>(v7625))
  t336 = (0x1f * extract<7:0>(v7625))
  t337 = (0x20 * extract<7:0>(v7625))
  t338 = (0x21 * extract<7:0>(v7625))
  t339 = (0x22 * extract<7:0>(v7625))
  t340 = (0x23 * extract<7:0>(v7625))
  t341 = (0x24 * extract<7:0>(v7625))
  t342 = (0x25 * extract<7:0>(v7625))
  t343 = (0x26 * extract<7:0>(v7625))
  t344 = (0x27 * extract<7:0>(v7625))
  t345 = (0x28 * extract<7:0>(v7625))
  t346 = (0x29 * extract<7:0>(v7625))
  t347 = (0x2a * extract<7:0>(v7625))
  t348 = (0x2b * extract<7:0>(v7625))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801773c1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181103d5f: mov rbp, rsp
    rbp = v2770;

    // 0x181103d69: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181103d74: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181103d7d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181103d89: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x181103d91: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x181103db3: setb bl
    rbx = t1;

    // 0x181103dd1: mov rax, rcx
    rax = v2875;

    // 0x181103dd4: mov rdi, rcx
    rdi = v2875;

    // 0x181103dda: mov rcx, rax
    rcx = v2881;

    // 0x181103ded: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x181103df2: imul rdx, r10
    rdx = v2901;

    // 0x181103e06: add rcx, qword ptr [r12 + 0x78]
    rcx = t2;

    // 0x181103e12: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181103e21: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181103e30: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x181103e50: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x181103e5c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181103e94: mov rcx, r11
    rcx = v2978;

    // 0x181103eab: mov r8, rax
    r8 = v2881;

    // 0x181103ebe: imul r11, r10
    r11 = v3105;

    // 0x181103f14: mov rsi, rax
    rsi = v2881;

    // 0x181103f27: imul r11, r10
    r11 = v3215;

    // 0x181103f66: mov r11, rax
    r11 = v2881;

    // 0x181103f79: imul r14, r10
    r14 = v3296;

    // 0x181103f9e: mov r11, rax
    r11 = v2881;

    // 0x181103fb1: imul r14, r10
    r14 = v3358;

    // 0x181103fd8: mov r11, rax
    r11 = v2881;

    // 0x181103feb: imul r14, r10
    r14 = v3428;

    // 0x181104010: mov rsi, rdi
    rsi = v2879;

    // 0x18110401a: mov r11, rsi
    r11 = v3491;

    // 0x18110402d: imul r14, r10
    r14 = v3511;

    // 0x181104054: mov r8, rax
    r8 = v2881;

    // 0x181104079: or bl, cl
    rbx = t3;

    // 0x181104082: imul r14, rdi
    r14 = v3564;

    // 0x1811040a5: mov rdx, r15
    rdx = v2833;

    // 0x1811040c8: imul r14, r10
    r14 = v3668;

    // 0x1811040cc: mov rbx, rax
    rbx = v2881;

    // 0x1811040e8: imul r15, rcx
    r15 = v3700;

    // 0x1811040fd: mov r9, qword ptr [rbp - 0x30]
    r9 = v2993;

    // 0x181104101: mov r14, r9
    r14 = v3751;

    // 0x181104113: mov r8, qword ptr [rbp - 0x38]
    r8 = v2980;

    // 0x181104117: mov r12, r8
    r12 = v3776;

    // 0x18110411d: imul r12, r10
    r12 = v3780;

    // 0x181104121: imul r14, r10
    r14 = v3755;

    // 0x181104166: imul rbx, r10
    rbx = v3858;

    // 0x18110416a: mov r12, qword ptr [rbp - 0x48]
    r12 = v2909;

    // 0x18110419e: mov r15, rdx
    r15 = v3640;

    // 0x1811041b1: imul r11, r10
    r11 = v3922;

    // 0x1811041b5: mov rsi, rax
    rsi = v2881;

    // 0x1811041e0: imul rbx, rcx
    rbx = v3954;

    // 0x1811041f3: sub r9, rcx
    r9 = v3751;

    // 0x181104202: sbb r8, r14
    r8 = v3776;

    // 0x18110420d: add r9, rcx
    r9 = v3994;

    // 0x181104234: mov rdi, rax
    rdi = v2881;

    // 0x18110424b: imul r11, r10
    r11 = v4106;

    // 0x181104270: mov rdi, rax
    rdi = v2881;

    // 0x181104283: imul r11, r10
    r11 = v4179;

    // 0x1811042a8: mov rsi, rax
    rsi = v2881;

    // 0x1811042bb: mov r8, qword ptr [rbp - 0x20]
    r8 = v3598;

    // 0x1811042bf: imul rdi, r8
    rdi = v4241;

    // 0x1811042da: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3006;

    // 0x1811042fe: imul rsi, r8
    rsi = v4312;

    // 0x181104363: mov r13, qword ptr [rbp - 0x18]
    r13 = v3019;

    // 0x181104367: mov rdi, r13
    rdi = v4420;

    // 0x18110436a: xor rdi, rsi
    rdi = v4418;

    // 0x181104371: mov rcx, rdi
    rcx = v4431;

    // 0x181104378: mov r8, rdi
    r8 = v4431;

    // 0x181104396: mov r9, r8
    r9 = v4477;

    // 0x1811043a3: mov rdi, r13
    rdi = v4420;

    // 0x1811043a6: mov rbx, r13
    rbx = v4420;

    // 0x1811043a9: xor rdi, rsi
    rdi = v4483;

    // 0x1811043b0: mov rcx, rdi
    rcx = v4496;

    // 0x1811043b7: mov rdx, rdi
    rdx = v4496;

    // 0x1811043ce: mov r8, r13
    r8 = v4420;

    // 0x1811043d1: xor r8, rdi
    r8 = v4532;

    // 0x1811043d8: mov rcx, r8
    rcx = v4543;

    // 0x1811043df: mov r11, r8
    r11 = v4543;

    // 0x1811043f8: imul rax, r10
    rax = v4462;

    // 0x18110440a: imul r13, r10
    r13 = v4615;

    // 0x18110444c: mov rax, rbx
    rax = v4487;

    // 0x18110444f: mov r8, rbx
    r8 = v4487;

    // 0x181104452: xor r8, rdi
    r8 = v4692;

    // 0x181104459: mov rcx, r8
    rcx = v4705;

    // 0x181104460: mov r11, r8
    r11 = v4705;

    // 0x181104491: mov r8, rax
    r8 = v4694;

    // 0x181104494: xor r8, rdi
    r8 = v4768;

    // 0x18110449b: mov rcx, r8
    rcx = v4779;

    // 0x1811044a2: mov r11, r8
    r11 = v4779;

    // 0x1811044da: mov rdx, rax
    rdx = v4694;

    // 0x1811044dd: xor rdx, r8
    rdx = v4861;

    // 0x1811044e4: mov rcx, rdx
    rcx = v4872;

    // 0x1811044eb: mov rdi, rdx
    rdi = v4872;

    // 0x181104502: mov r14, rax
    r14 = v4694;

    // 0x181104505: xor r14, r11
    r14 = v4908;

    // 0x18110450c: mov rcx, r14
    rcx = v4919;

    // 0x181104513: mov rdx, r14
    rdx = v4919;

    // 0x181104535: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3910;

    // 0x18110453b: mov r12, qword ptr [rbp - 0x80]
    r12 = v2873;

    // 0x181104550: sub r8, r15
    r8 = v5011;

    // 0x181104553: imul r8, rcx
    r8 = v5013;

    // 0x18110457c: mov r11, rax
    r11 = v4694;

    // 0x18110457f: xor r11, rdi
    r11 = v5060;

    // 0x181104586: mov rcx, r11
    rcx = v5071;

    // 0x18110458d: mov rbx, r11
    rbx = v5071;

    // 0x1811045c0: mov r11, rax
    r11 = v4694;

    // 0x1811045c3: xor r11, rdi
    r11 = v5134;

    // 0x1811045ca: mov rcx, r11
    rcx = v5145;

    // 0x1811045d1: mov r14, r11
    r14 = v5145;

    // 0x181104611: xor rax, rdi
    rax = v5236;

    // 0x181104618: mov rcx, rax
    rcx = v5245;

    // 0x18110461f: mov r9, rax
    r9 = v5245;

    // 0x18110463a: add r8, r15
    r8 = v5021;

    // 0x18110463d: mov rax, r9
    rax = v5285;

    // 0x181104668: mov r9, qword ptr [rbp - 0x10]
    r9 = v2805;

    // 0x18110466c: mov rdx, r9
    rdx = v5357;

    // 0x18110466f: xor rdx, rax
    rdx = t4;

    // 0x181104672: imul rdx, rax
    rdx = t5;

    // 0x181104676: mov rcx, rdx
    rcx = v5368;

    // 0x181104679: shr rcx, 0x3c
    rcx = t6;

    // 0x18110467d: mov r11, rdx
    r11 = v5368;

    // 0x181104680: shr r11, 0x20
    r11 = t7;

    // 0x181104684: shr r11, cl
    r11 = t8;

    // 0x181104687: add r10, r8
    r10 = v5303;

    // 0x18110468a: xor r11, rdx
    r11 = t9;

    // 0x18110468d: imul r11, rax
    r11 = t10;

    // 0x18110469b: mov r8, r9
    r8 = v5357;

    // 0x18110469e: xor r8, rdx
    r8 = t11;

    // 0x1811046a1: imul r8, rdx
    r8 = t12;

    // 0x1811046a5: mov rcx, r8
    rcx = v5427;

    // 0x1811046a8: shr rcx, 0x3c
    rcx = t13;

    // 0x1811046ac: mov rax, r8
    rax = v5427;

    // 0x1811046af: shr rax, 0x20
    rax = t14;

    // 0x1811046b3: shr rax, cl
    rax = t15;

    // 0x1811046b6: xor rax, r8
    rax = t16;

    // 0x1811046b9: imul rax, rdx
    rax = t17;

    // 0x1811046bd: xor r11, rax
    r11 = t18;

    // 0x1811046ca: xor rdx, r11
    rdx = t19;

    // 0x1811046d7: mov rbx, r9
    rbx = v5357;

    // 0x1811046da: xor rbx, r11
    rbx = t20;

    // 0x1811046dd: imul rbx, r11
    rbx = t21;

    // 0x1811046e1: mov rcx, rbx
    rcx = v5494;

    // 0x1811046e4: shr rcx, 0x3c
    rcx = t22;

    // 0x1811046e8: mov r8, rbx
    r8 = v5494;

    // 0x1811046eb: shr r8, 0x20
    r8 = t23;

    // 0x1811046ef: shr r8, cl
    r8 = t24;

    // 0x1811046f2: xor r8, rbx
    r8 = t25;

    // 0x1811046f5: imul r8, r11
    r8 = t26;

    // 0x1811046f9: xor r8, rax
    r8 = t27;

    // 0x181104706: mov rbx, r9
    rbx = v5357;

    // 0x181104709: xor rbx, r11
    rbx = t28;

    // 0x18110470c: imul rbx, r11
    rbx = t29;

    // 0x181104710: mov rcx, rbx
    rcx = v5552;

    // 0x181104713: shr rcx, 0x3c
    rcx = t30;

    // 0x181104717: mov r14, rbx
    r14 = v5552;

    // 0x18110471a: shr r14, 0x20
    r14 = t31;

    // 0x18110471e: shr r14, cl
    r14 = t32;

    // 0x18110472b: xor rcx, r8
    rcx = t33;

    // 0x18110472e: or rcx, rdx
    rcx = t34;

    // 0x181104731: xor r14, rbx
    r14 = t35;

    // 0x181104734: imul r14, r11
    r14 = t36;

    // 0x181104738: xor r14, rax
    r14 = t37;

    // 0x181104745: xor r8, r14
    r8 = t38;

    // 0x18110474a: mov r11, rsi
    r11 = v4987;

    // 0x18110474d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3589;

    // 0x181104754: mov rdx, r10
    rdx = v5397;

    // 0x181104761: mov r15, rdx
    r15 = v5639;

    // 0x181104764: imul r15, rsi
    r15 = v5660;

    // 0x18110476a: or r8, rcx
    r8 = t39;

    // 0x18110476d: sete sil
    rsi = t40;

    // 0x18110477b: xor r9, r8
    r9 = t41;

    // 0x18110477e: imul r9, r8
    r9 = t42;

    // 0x181104782: mov rcx, r9
    rcx = v5691;

    // 0x181104785: shr rcx, 0x3c
    rcx = t43;

    // 0x181104789: mov rbx, r9
    rbx = v5691;

    // 0x18110478c: shr rbx, 0x20
    rbx = t44;

    // 0x181104790: shr rbx, cl
    rbx = t45;

    // 0x18110479f: xor rbx, r9
    rbx = t46;

    // 0x1811047a2: imul rbx, r8
    rbx = t47;

    // 0x1811047a6: xor rbx, rax
    rbx = t48;

    // 0x1811047b3: add r14, rbx
    r14 = t49;

    // 0x1811047b6: and esi, edi
    rsi = t50;

    // 0x1811047b8: mov r9, rdx
    r9 = v5639;

    // 0x1811047be: add r14, r9
    r14 = v5744;

    // 0x1811047c1: imul r14, rsi
    r14 = t51;

    // 0x1811047c5: mov r8, rsi
    r8 = v5753;

    // 0x1811047cc: add r15, r14
    r15 = t52;

    // 0x1811047d3: sub rdx, r15
    rdx = t53;

    // 0x1811047e0: add r12, rdx
    r12 = t54;

    // 0x1811047ed: mov rsi, r13
    rsi = v5722;

    // 0x1811047f0: xor rsi, rdx
    rsi = v5832;

    // 0x1811047f7: mov rcx, rsi
    rcx = v5843;

    // 0x1811047fe: mov rax, rsi
    rax = v5843;

    // 0x181104815: mov r15, r13
    r15 = v5722;

    // 0x181104818: xor r15, rbx
    r15 = v5879;

    // 0x18110481f: mov rcx, r15
    rcx = v5890;

    // 0x181104826: mov rdi, r15
    rdi = v5890;

    // 0x18110483e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4389;

    // 0x18110484c: imul r12, rcx
    r12 = v5824;

    // 0x181104865: mov r15, rdx
    r15 = v5986;

    // 0x181104879: mov rdx, r13
    rdx = v5722;

    // 0x18110487c: xor rdx, rax
    rdx = v6001;

    // 0x181104883: mov rcx, rdx
    rcx = v6012;

    // 0x18110488a: mov rbx, rdx
    rbx = v6012;

    // 0x1811048bd: mov rbx, r13
    rbx = v5722;

    // 0x1811048c0: xor rbx, rax
    rbx = v6075;

    // 0x1811048c7: mov rcx, rbx
    rcx = v6086;

    // 0x1811048ce: mov rdx, rbx
    rdx = v6086;

    // 0x18110491f: mov rax, qword ptr [rbp - 0x20]
    rax = v5647;

    // 0x181104927: or rax, qword ptr [rbp - 0x30]
    rax = v6193;

    // 0x18110492b: or rax, r8
    rax = t55;

    // 0x18110492e: or rax, qword ptr [rbp - 0x28]
    rax = v6207;

    // 0x181104932: mov r15, qword ptr [rbp - 0x18]
    r15 = v3019;

    // 0x181104936: add r15, rdx
    r15 = v6183;

    // 0x181104939: imul r15, rax
    r15 = t56;

    // 0x18110493d: sub rdx, r15
    rdx = t57;

    // 0x181104940: add rdx, r13
    rdx = v6235;

    // 0x181104943: mov r11, r13
    r11 = v5722;

    // 0x181104950: xor r11, rsi
    r11 = v6253;

    // 0x181104957: mov rcx, r11
    rcx = v6262;

    // 0x18110495e: mov r13, r11
    r13 = v6262;

    // 0x181104972: sub r9, r14
    r9 = t58;

    // 0x181104975: add r9, r13
    r9 = t59;

    // 0x181104978: sub r9, r12
    r9 = t60;

    // 0x181104985: add rcx, r9
    rcx = t61;

    // 0x18110498f: add r10, qword ptr [rbp - 0x40]
    r10 = t62;

    // 0x181104993: add r10, r12
    r10 = t63;

    // 0x1811049a0: add rsi, r10
    rsi = t64;

    // 0x1811049af: add rsi, rcx
    rsi = v6369;

    // 0x1811049b2: mov r9, rsi
    r9 = v6390;

    // 0x1811049c3: mov r11, qword ptr [rbp - 0x60]
    r11 = v3910;

    // 0x1811049ca: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2818;

    // 0x1811049d1: sub rcx, rsi
    rcx = t65;

    // 0x1811049de: add rdi, rcx
    rdi = t66;

    // 0x1811049e1: mov rcx, r10
    rcx = v6379;

    // 0x1811049e4: mov r14, r10
    r14 = v6379;

    // 0x1811049e7: mov r8, qword ptr [rbp - 0x68]
    r8 = v5945;

    // 0x1811049eb: or rcx, r8
    rcx = v6446;

    // 0x1811049ee: imul rdi, rcx
    rdi = v6434;

    // 0x1811049f2: add rdi, rsi
    rdi = t67;

    // 0x1811049f5: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x181104a05: mov rdi, rax
    rdi = v6214;

    // 0x181104a08: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2933;

    // 0x181104a0f: imul rdi, rsi
    rdi = t68;

    // 0x181104a24: sub r9, rdi
    r9 = t69;

    // 0x181104a31: add r10, r9
    r10 = t70;

    // 0x181104a34: imul r10, r8
    r10 = v6526;

    // 0x181104a38: sub rsi, rdi
    rsi = t71;

    // 0x181104a3b: sub rsi, r10
    rsi = t72;

    // 0x181104a3e: add r10, rdi
    r10 = t73;

    // 0x181104a4b: add rdi, r10
    rdi = t74;

    // 0x181104a52: add rdi, rsi
    rdi = v6564;

    // 0x181104a5a: mov r10, r11
    r10 = v6413;

    // 0x181104a65: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2952;

    // 0x181104a6c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4602;

    // 0x181104a73: sub rsi, r9
    rsi = v6608;

    // 0x181104a7c: or rdi, r14
    rdi = v6444;

    // 0x181104a87: add rdi, r9
    rdi = v6610;

    // 0x181104a9f: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2965;

    // 0x181104aa6: sub rdi, rsi
    rdi = t75;

    // 0x181104ab3: add r9, rdi
    r9 = t76;

    // 0x181104ab6: imul r9, rcx
    r9 = v6691;

    // 0x181104aba: add r9, rsi
    r9 = t77;

    // 0x181104ac5: or rax, r8
    rax = t78;

    // 0x181104ac8: or rax, r14
    rax = v6722;

    // 0x181104ad5: imul r9, rax
    r9 = t79;

    // 0x181104ae3: add rdi, r9
    rdi = t80;

    // 0x181104ae6: imul rdi, qword ptr [rbp - 0xe8]
    rdi = t81;

    // 0x181104b00: imul rdx, rcx
    rdx = v6243;

    // 0x181104b04: add r15, rax
    r15 = t82;

    // 0x181104b11: add rbx, r15
    rbx = t83;

    // 0x181104b14: add rbx, rdx
    rbx = t84;

    // 0x181104b17: mov rax, qword ptr [rbp - 0x98]
    rax = v3045;

    // 0x181104b1e: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3994;

    // 0x181104b25: sub rax, r8
    rax = v6792;

    // 0x181104b28: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3032;

    // 0x181104b2f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4015;

    // 0x181104b36: sbb r14, r12
    r14 = v6804;

    // 0x181104b39: mov r15, qword ptr [rbp - 0x70]
    r15 = v4389;

    // 0x181104b40: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2873;

    // 0x181104b59: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4679;

    // 0x181104b77: or r9d, dword ptr [rbp - 0x10]
    r9 = t85;

    // 0x181104b7b: or r9d, edx
    r9 = t85;

    // 0x181104b85: mov rsi, rax
    rsi = v6918;

    // 0x181104b88: add r14, rdx
    r14 = v6919;

    // 0x181104b8b: mov r9, rax
    r9 = v6918;

    // 0x181104b8e: add r9, r8
    r9 = v6794;

    // 0x181104b91: mov r10, r14
    r10 = v6925;

    // 0x181104ba3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5986;

    // 0x181104bb6: mov rax, qword ptr [rbp - 0x98]
    rax = v3045;

    // 0x181104bce: add rdx, r11
    rdx = v6984;

    // 0x181104bd1: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3032;

    // 0x181104bdc: add r11, rdx
    r11 = v6995;

    // 0x181104bdf: sub rax, r8
    rax = v6990;

    // 0x181104be2: sbb r11, r12
    r11 = v7009;

    // 0x181104be5: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x181104bf4: sub rax, rsi
    rax = v7017;

    // 0x181104bf7: sbb r11, r14
    r11 = v7025;

    // 0x181104c0a: add rax, r9
    rax = v6935;

    // 0x181104c2a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x181104c4c: mov r8, qword ptr [rbp - 0x30]
    r8 = v4965;

    // 0x181104c61: sub rdi, rax
    rdi = v7121;

    // 0x181104c71: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4993;

    // 0x181104c75: imul r9, rsi
    r9 = v7175;

    // 0x181104c7c: add r9, rax
    r9 = v7185;

    // 0x181104c82: mov r10, qword ptr [rbp - 0x28]
    r10 = v5333;

    // 0x181104c8a: add r9, rcx
    r9 = v7197;

    // 0x181104c8d: sub rdi, rcx
    rdi = v7189;

    // 0x181104caa: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5647;

    // 0x181104cae: imul rcx, rbx
    rcx = v7247;

    // 0x181104cc8: mov r14, qword ptr [rbp - 0x40]
    r14 = v6444;

    // 0x181104cd0: add rdi, rax
    rdi = v7287;

    // 0x181104ce5: imul rax, rbx
    rax = v7320;

    // 0x181104d1a: add rcx, rdx
    rcx = v7357;

    // 0x181104d1d: imul rcx, rsi
    rcx = v7359;

    // 0x181104d35: sub rdx, rdi
    rdx = v7371;

    // 0x181104d38: imul rbx, rdx
    rbx = v7393;

    // 0x181104d49: add r9, rdx
    r9 = v7413;

    // 0x181104d4c: imul r9, qword ptr [rbp - 0x10]
    r9 = t86;

    // 0x181104d51: sub rdx, r9
    rdx = t87;

    // 0x181104d5e: add r10, rdx
    r10 = t88;

    // 0x181104d61: imul r10, qword ptr [rbp - 0x68]
    r10 = v7437;

    // 0x181104d66: sub rdx, r10
    rdx = t89;

    // 0x181104d73: add r11, rdx
    r11 = t90;

    // 0x181104d7a: add rax, qword ptr [rbp - 0x48]
    rax = v2909;

    // 0x181104d81: add rax, rdi
    rax = v7479;

    // 0x181104d87: add rax, r9
    rax = t91;

    // 0x181104d8a: add rax, r10
    rax = t92;

    // 0x181104d8d: add rax, r11
    rax = v7511;

    // 0x181104d9a: add rcx, rax
    rcx = t93;

    // 0x181104d9d: add rcx, qword ptr [rbp - 0x18]
    rcx = t94;

    // 0x181104da8: pop rbp
    rbp = v2057;

    // 0x1803d9e80: mov rsp, r12
    rsp = v7033;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6459;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6576;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6651;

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
    r9 = v6703;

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
    rsi = v6752;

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
    rax = v6784;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803d9e90: call qword ptr [rax + 0x110]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t95;
    *(uint8_t*)0x7fff001fee4e = t96;
    *(uint8_t*)0x7fff001fee4d = t97;
    *(uint8_t*)0x7fff001fee4c = t98;
    *(uint8_t*)0x7fff001fee4b = t99;
    *(uint8_t*)0x7fff001fee4a = t100;
    *(uint8_t*)0x7fff001fee49 = t101;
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
    *(uint8_t*)0x7fff001fee7f = t102;
    *(uint8_t*)0x7fff001fee7e = t103;
    *(uint8_t*)0x7fff001fee7d = t104;
    *(uint8_t*)0x7fff001fee7c = t105;
    *(uint8_t*)0x7fff001fee7b = t106;
    *(uint8_t*)0x7fff001fee7a = t107;
    *(uint8_t*)0x7fff001fee79 = t108;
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
    *(uint8_t*)0x7fff001fee27 = t109;
    *(uint8_t*)0x7fff001fee26 = t110;
    *(uint8_t*)0x7fff001fee25 = t111;
    *(uint8_t*)0x7fff001fee24 = t112;
    *(uint8_t*)0x7fff001fee23 = t113;
    *(uint8_t*)0x7fff001fee22 = t114;
    *(uint8_t*)0x7fff001fee21 = t115;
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
    *(uint8_t*)0x7fff001feebf = t116;
    *(uint8_t*)0x7fff001feebe = t117;
    *(uint8_t*)0x7fff001feebd = t118;
    *(uint8_t*)0x7fff001feebc = t119;
    *(uint8_t*)0x7fff001feebb = t120;
    *(uint8_t*)0x7fff001feeba = t121;
    *(uint8_t*)0x7fff001feeb9 = t122;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t123;
    *(uint8_t*)0x7fff001feec6 = t124;
    *(uint8_t*)0x7fff001feec5 = t125;
    *(uint8_t*)0x7fff001feec4 = t126;
    *(uint8_t*)0x7fff001feec3 = t127;
    *(uint8_t*)0x7fff001feec2 = t128;
    *(uint8_t*)0x7fff001feec1 = t129;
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
    *(uint8_t*)0x7fff001feee7 = t130;
    *(uint8_t*)0x7fff001feee6 = t131;
    *(uint8_t*)0x7fff001feee5 = t132;
    *(uint8_t*)0x7fff001feee4 = t133;
    *(uint8_t*)0x7fff001feee3 = t134;
    *(uint8_t*)0x7fff001feee2 = t135;
    *(uint8_t*)0x7fff001feee1 = t136;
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
    *(uint8_t*)0x7fff001feeff = t137;
    *(uint8_t*)0x7fff001feefe = t138;
    *(uint8_t*)0x7fff001feefd = t139;
    *(uint8_t*)0x7fff001feefc = t140;
    *(uint8_t*)0x7fff001feefb = t141;
    *(uint8_t*)0x7fff001feefa = t142;
    *(uint8_t*)0x7fff001feef9 = t143;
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
    *(uint8_t*)0x7fff001fef0f = t144;
    *(uint8_t*)0x7fff001fef0e = t145;
    *(uint8_t*)0x7fff001fef0d = t146;
    *(uint8_t*)0x7fff001fef0c = t147;
    *(uint8_t*)0x7fff001fef0b = t148;
    *(uint8_t*)0x7fff001fef0a = t149;
    *(uint8_t*)0x7fff001fef09 = t150;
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
    *(uint8_t*)0x7fff001fef37 = t151;
    *(uint8_t*)0x7fff001fef36 = t152;
    *(uint8_t*)0x7fff001fef35 = t153;
    *(uint8_t*)0x7fff001fef34 = t154;
    *(uint8_t*)0x7fff001fef33 = t155;
    *(uint8_t*)0x7fff001fef32 = t156;
    *(uint8_t*)0x7fff001fef31 = t157;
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
    *(uint8_t*)0x7fff001fef67 = t158;
    *(uint8_t*)0x7fff001fef66 = t159;
    *(uint8_t*)0x7fff001fef65 = t160;
    *(uint8_t*)0x7fff001fef64 = t161;
    *(uint8_t*)0x7fff001fef63 = t162;
    *(uint8_t*)0x7fff001fef62 = t163;
    *(uint8_t*)0x7fff001fef61 = t164;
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
    *(uint8_t*)0x7fff001fef7f = t165;
    *(uint8_t*)0x7fff001fef7e = t166;
    *(uint8_t*)0x7fff001fef7d = t167;
    *(uint8_t*)0x7fff001fef7c = t168;
    *(uint8_t*)0x7fff001fef7b = t169;
    *(uint8_t*)0x7fff001fef7a = t170;
    *(uint8_t*)0x7fff001fef79 = t171;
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
    *(uint8_t*)0x7fff001fefbf = t172;
    *(uint8_t*)0x7fff001fefbe = t173;
    *(uint8_t*)0x7fff001fefbd = t174;
    *(uint8_t*)0x7fff001fefbc = t175;
    *(uint8_t*)0x7fff001fefbb = t176;
    *(uint8_t*)0x7fff001fefba = t177;
    *(uint8_t*)0x7fff001fefb9 = t178;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803f958e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801773d2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801773e3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181103d5e: push rbp
    *(uint8_t*)0x7fff001fee37 = t172;
    *(uint8_t*)0x7fff001fee36 = t173;
    *(uint8_t*)0x7fff001fee35 = t174;
    *(uint8_t*)0x7fff001fee34 = t175;
    *(uint8_t*)0x7fff001fee33 = t176;
    *(uint8_t*)0x7fff001fee32 = t177;
    *(uint8_t*)0x7fff001fee31 = t178;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181103d6d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x94;
    *(uint8_t*)0x7fff001fed8e = 0x2a;
    *(uint8_t*)0x7fff001fed8d = 0xf;
    *(uint8_t*)0x7fff001fed8c = 0x54;
    *(uint8_t*)0x7fff001fed8b = 0x84;
    *(uint8_t*)0x7fff001fed8a = 0xd6;
    *(uint8_t*)0x7fff001fed89 = 0x23;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x181103d79: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t179;
    *(uint8_t*)0x7fff001fee26 = t180;
    *(uint8_t*)0x7fff001fee25 = t181;
    *(uint8_t*)0x7fff001fee24 = t182;
    *(uint8_t*)0x7fff001fee23 = t183;
    *(uint8_t*)0x7fff001fee22 = t184;
    *(uint8_t*)0x7fff001fee21 = t185;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x181103d82: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t186;
    *(uint8_t*)0x7fff001fed2e = t187;
    *(uint8_t*)0x7fff001fed2d = t188;
    *(uint8_t*)0x7fff001fed2c = t189;
    *(uint8_t*)0x7fff001fed2b = t190;
    *(uint8_t*)0x7fff001fed2a = t191;
    *(uint8_t*)0x7fff001fed29 = t192;
    *(uint64_t*)0x7fff001fed28 = v2818;

    // 0x181103db0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x83c843505a27f21f;

    // 0x181103dc3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x83c843505a27f220;

    // 0x181103e0b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t193;
    *(uint8_t*)0x7fff001fed46 = t194;
    *(uint8_t*)0x7fff001fed45 = t195;
    *(uint8_t*)0x7fff001fed44 = t196;
    *(uint8_t*)0x7fff001fed43 = t197;
    *(uint8_t*)0x7fff001fed42 = t198;
    *(uint8_t*)0x7fff001fed41 = t199;
    *(uint64_t*)0x7fff001fed40 = v2933;

    // 0x181103e1a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t200;
    *(uint8_t*)0x7fff001fed3e = t201;
    *(uint8_t*)0x7fff001fed3d = t202;
    *(uint8_t*)0x7fff001fed3c = t203;
    *(uint8_t*)0x7fff001fed3b = t204;
    *(uint8_t*)0x7fff001fed3a = t205;
    *(uint8_t*)0x7fff001fed39 = t206;
    *(uint64_t*)0x7fff001fed38 = v2952;

    // 0x181103e29: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t207;
    *(uint8_t*)0x7fff001fed36 = t208;
    *(uint8_t*)0x7fff001fed35 = t209;
    *(uint8_t*)0x7fff001fed34 = t210;
    *(uint8_t*)0x7fff001fed33 = t211;
    *(uint8_t*)0x7fff001fed32 = t212;
    *(uint8_t*)0x7fff001fed31 = t213;
    *(uint64_t*)0x7fff001fed30 = v2965;

    // 0x181103e40: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2980;

    // 0x181103e4c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2993;

    // 0x181103e58: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t214;
    *(uint8_t*)0x7fff001fee0e = t215;
    *(uint8_t*)0x7fff001fee0d = t216;
    *(uint8_t*)0x7fff001fee0c = t217;
    *(uint8_t*)0x7fff001fee0b = t218;
    *(uint8_t*)0x7fff001fee0a = t219;
    *(uint8_t*)0x7fff001fee09 = t220;
    *(uint64_t*)0x7fff001fee08 = v3006;

    // 0x181103e64: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3019;

    // 0x181103e70: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3032;

    // 0x181103e7f: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3045;

    // 0x181103e90: mov qword ptr [r8 + rsi], r11
    *(uint8_t*)0x7fff001fed17 = t221;
    *(uint8_t*)0x7fff001fed16 = t222;
    *(uint8_t*)0x7fff001fed15 = t223;
    *(uint8_t*)0x7fff001fed14 = t224;
    *(uint8_t*)0x7fff001fed13 = t225;
    *(uint8_t*)0x7fff001fed12 = t226;
    *(uint8_t*)0x7fff001fed11 = t227;
    *(uint64_t*)0x7fff001fed10 = v2978;

    // 0x181103e97: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t221;
    *(uint8_t*)0x7fff001fed4e = t222;
    *(uint8_t*)0x7fff001fed4d = t223;
    *(uint8_t*)0x7fff001fed4c = t224;
    *(uint8_t*)0x7fff001fed4b = t225;
    *(uint8_t*)0x7fff001fed4a = t226;
    *(uint8_t*)0x7fff001fed49 = t227;
    *(uint64_t*)0x7fff001fed48 = v2978;

    // 0x181103f55: mov qword ptr [r11 + r8], rsi
    *(uint64_t*)0x7fff001fed10 = v3254;

    // 0x181103f8d: mov qword ptr [r11 + r8], rcx
    *(uint8_t*)0x7fff001fed17 = t228;
    *(uint8_t*)0x7fff001fed16 = t229;
    *(uint8_t*)0x7fff001fed15 = t230;
    *(uint8_t*)0x7fff001fed14 = t231;
    *(uint8_t*)0x7fff001fed13 = t232;
    *(uint8_t*)0x7fff001fed12 = t233;
    *(uint8_t*)0x7fff001fed11 = t234;
    *(uint64_t*)0x7fff001fed10 = v3071;

    // 0x181103fff: mov qword ptr [r11 + r8], rsi
    *(uint64_t*)0x7fff001fed10 = v3254;

    // 0x181104013: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xb6;
    *(uint64_t*)0x7fff001fede8 = v2909;

    // 0x181104073: cmp r15, r8
    *(bytes<0>*)<sym> = 0x572b579a83deb33c;

    // 0x18110407e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3598;

    // 0x181104096: mov word ptr [rbx + r11], dx
    *(uint8_t*)0x7fff001fed11 = t220;
    *(uint16_t*)0x7fff001fed10 = t235;

    // 0x1811040ec: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3589;

    // 0x18110410c: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1811041ec: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3994;

    // 0x1811041fb: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4015;

    // 0x181104221: movdqu xmmword ptr [rbx + r11], xmm1
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x181104247: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2873;

    // 0x18110425f: mov qword ptr [rdi + rdx], rsi
    *(uint64_t*)0x7fff001fed10 = v3972;

    // 0x181104297: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001fed17 = 0xab;
    *(uint8_t*)0x7fff001fed16 = 0x4b;
    *(uint8_t*)0x7fff001fed15 = 0x66;
    *(uint8_t*)0x7fff001fed14 = 0xae;
    *(uint64_t*)0x7fff001fed10 = v3972;

    // 0x1811042c3: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x1811042de: mov dword ptr [rsi + rdx], ecx
    *(uint8_t*)0x7fff001fed13 = t236;
    *(uint8_t*)0x7fff001fed12 = t237;
    *(uint8_t*)0x7fff001fed11 = t238;
    *(uint32_t*)0x7fff001fed10 = t239;

    // 0x181104312: mov word ptr [rax + rdx], cx
    *(uint8_t*)0x7fff001fed11 = t238;
    *(uint16_t*)0x7fff001fed10 = t240;

    // 0x181104320: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0xe5;
    *(uint8_t*)0x7fff001fedd6 = 0x5d;
    *(uint8_t*)0x7fff001fedd5 = 0x49;
    *(uint8_t*)0x7fff001fedd4 = 0xe2;
    *(uint8_t*)0x7fff001fedd3 = 0xf;
    *(uint8_t*)0x7fff001fedd2 = 0x8d;
    *(uint8_t*)0x7fff001fedd1 = 0x3c;
    *(uint64_t*)0x7fff001fedd0 = v3910;

    // 0x181104324: cmp r15, rax
    *(bytes<0>*)<sym> = 0x48e148b7c2f95551;

    // 0x181104327: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x181104338: cmp r15, rax
    *(bytes<0>*)<sym> = 0x48e148b7c2f95552;

    // 0x1811043f4: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4389;

    // 0x181104400: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4602;

    // 0x181104411: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x68;
    *(uint8_t*)0x7fff001fed66 = 0x87;
    *(uint8_t*)0x7fff001fed65 = 0x46;
    *(uint8_t*)0x7fff001fed64 = 0xab;
    *(uint8_t*)0x7fff001fed63 = 0xcc;
    *(uint8_t*)0x7fff001fed62 = 0xd9;
    *(uint8_t*)0x7fff001fed61 = 0x9d;
    *(uint64_t*)0x7fff001fed60 = v4627;

    // 0x181104434: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xee5a503e7d00ce06;

    // 0x18110443b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4679;

    // 0x18110447e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4bf7c1bedcc3aa62;

    // 0x181104484: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1811044c5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe5ab2eb6fe63ebd4;

    // 0x1811044cd: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x18110452d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4965;

    // 0x181104542: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4993;

    // 0x181104566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x399cb1c340a0120b;

    // 0x18110456f: mov dword ptr [rbp - 0x50], ebx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1811045ab: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x14c2125b63ceb1ed;

    // 0x1811045b2: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1811045fa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd3c829c63f7341e7;

    // 0x181104604: mov dword ptr [rbp - 0x4c], edi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x181104633: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xe3;
    *(uint8_t*)0x7fff001fed7e = 0xac;
    *(uint8_t*)0x7fff001fed7d = 0x36;
    *(uint8_t*)0x7fff001fed7c = 0x27;
    *(uint8_t*)0x7fff001fed7b = 0x21;
    *(uint8_t*)0x7fff001fed7a = 0x9e;
    *(uint8_t*)0x7fff001fed79 = 0xcc;
    *(uint64_t*)0x7fff001fed78 = v5285;

    // 0x181104656: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5333;

    // 0x18110475d: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5647;

    // 0x1811047b6: and esi, edi
    *(bytes<0>*)<sym> = t241;

    // 0x1811047c8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t242;
    *(uint8_t*)0x7fff001fee26 = t243;
    *(uint8_t*)0x7fff001fee25 = t244;
    *(uint8_t*)0x7fff001fee24 = t245;
    *(uint8_t*)0x7fff001fee23 = t246;
    *(uint8_t*)0x7fff001fee22 = t247;
    *(uint8_t*)0x7fff001fee21 = t248;
    *(uint64_t*)0x7fff001fee20 = v5753;

    // 0x1811047cf: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t249;
    *(uint8_t*)0x7fff001fedf6 = t250;
    *(uint8_t*)0x7fff001fedf5 = t251;
    *(uint8_t*)0x7fff001fedf4 = t252;
    *(uint8_t*)0x7fff001fedf3 = t253;
    *(uint8_t*)0x7fff001fedf2 = t254;
    *(uint8_t*)0x7fff001fedf1 = t255;
    *(uint64_t*)0x7fff001fedf0 = v5795;

    // 0x181104848: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5945;

    // 0x18110485f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x29a69339a81a4c35;

    // 0x181104868: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5986;

    // 0x1811048a8: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xac04b9f83b41ac40;

    // 0x1811048af: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1811048f7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa6bc402c4dca89cf;

    // 0x1811048fd: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1811049b5: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t256;
    *(uint8_t*)0x7fff001fee1e = t257;
    *(uint8_t*)0x7fff001fee1d = t258;
    *(uint8_t*)0x7fff001fee1c = t259;
    *(uint8_t*)0x7fff001fee1b = t260;
    *(uint8_t*)0x7fff001fee1a = t261;
    *(uint8_t*)0x7fff001fee19 = t262;
    *(uint64_t*)0x7fff001fee18 = v6390;

    // 0x1811049fc: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t263;
    *(uint8_t*)0x7fff001fee46 = t264;
    *(uint8_t*)0x7fff001fee45 = t265;
    *(uint8_t*)0x7fff001fee44 = t266;
    *(uint8_t*)0x7fff001fee43 = t267;
    *(uint8_t*)0x7fff001fee42 = t268;
    *(uint8_t*)0x7fff001fee41 = t269;
    *(uint64_t*)0x7fff001fee40 = v6398;

    // 0x181104a00: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t270;
    *(uint8_t*)0x7fff001fee7e = t271;
    *(uint8_t*)0x7fff001fee7d = t272;
    *(uint8_t*)0x7fff001fee7c = t273;
    *(uint8_t*)0x7fff001fee7b = t274;
    *(uint8_t*)0x7fff001fee7a = t275;
    *(uint8_t*)0x7fff001fee79 = t276;
    *(uint64_t*)0x7fff001fee78 = v6459;

    // 0x181104a55: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t277;
    *(uint8_t*)0x7fff001feebe = t278;
    *(uint8_t*)0x7fff001feebd = t279;
    *(uint8_t*)0x7fff001feebc = t280;
    *(uint8_t*)0x7fff001feebb = t281;
    *(uint8_t*)0x7fff001feeba = t282;
    *(uint8_t*)0x7fff001feeb9 = t283;
    *(uint64_t*)0x7fff001feeb8 = v6576;

    // 0x181104a7f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6444;

    // 0x181104a8a: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6651;

    // 0x181104abd: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t284;
    *(uint8_t*)0x7fff001fef0e = t285;
    *(uint8_t*)0x7fff001fef0d = t286;
    *(uint8_t*)0x7fff001fef0c = t287;
    *(uint8_t*)0x7fff001fef0b = t288;
    *(uint8_t*)0x7fff001fef0a = t289;
    *(uint8_t*)0x7fff001fef09 = t290;
    *(uint64_t*)0x7fff001fef08 = v6703;

    // 0x181104b77: or r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t291;

    // 0x181104bec: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
    *(uint64_t*)0x7fff001fef60 = v6752;

    // 0x181104bfa: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t299;
    *(uint8_t*)0x7fff001fefb6 = t300;
    *(uint8_t*)0x7fff001fefb5 = t301;
    *(uint8_t*)0x7fff001fefb4 = t302;
    *(uint8_t*)0x7fff001fefb3 = t303;
    *(uint8_t*)0x7fff001fefb2 = t304;
    *(uint8_t*)0x7fff001fefb1 = t305;
    *(uint64_t*)0x7fff001fefb0 = v6784;

    // 0x181104c10: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7081;

    // 0x181104c18: mov qword ptr [r12 + 0x188], r11
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7089;

    // 0x181104cd3: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xfe;
    *(uint8_t*)0x7fff001fefde = 0xe9;
    *(uint8_t*)0x7fff001fefdd = 0xc1;
    *(uint8_t*)0x7fff001fefdc = 0xee;
    *(uint8_t*)0x7fff001fefdb = 0x5d;
    *(uint8_t*)0x7fff001fefda = 0xf6;
    *(uint8_t*)0x7fff001fefd9 = 0x25;
    *(uint64_t*)0x7fff001fefd8 = v7301;

    // 0x181104cec: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x9d;
    *(uint8_t*)0x7fff001fefe6 = 0x3b;
    *(uint8_t*)0x7fff001fefe5 = 0x3c;
    *(uint8_t*)0x7fff001fefe4 = 0xd3;
    *(uint8_t*)0x7fff001fefe3 = 0xcf;
    *(uint8_t*)0x7fff001fefe2 = 0x91;
    *(uint8_t*)0x7fff001fefe1 = 0xd3;
    *(uint64_t*)0x7fff001fefe0 = v7326;

    // 0x1803d9e83: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x1803d9e88;

    // 0x1803d9e90: call qword ptr [rax + 0x110]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x9e;
    *(uint64_t*)0x7fff001feff8 = 0x1803d9e96;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;
```

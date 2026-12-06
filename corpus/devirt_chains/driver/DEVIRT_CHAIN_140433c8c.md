# Devirtualized pseudocode — chain driver_140433c8c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140433c8c` |
| seed | `0x4cedad99ad0e7aa9` |
| insns_emulated | `3578` |
| expected_insns | `966` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xef29dd6cbddc1a2e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 939 |
| raw mem_writes | 6222 |
| stmts after lifting | 2199 |
| constant-only writes before fold | 1337 |
| constant-only writes after fold  | 1337 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 656 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xcaab35e4170a506e
   rdx = 0xef29dd6cbddc0678
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xef29dd6cbddc1a30
```

## CSE common sub-expressions

```
    t1 = (v2963 - v2848)
    t2 = (v2944 + v2848)
    t3 = (v3345 - v3285)
    t4 = (v5546 - v5544)
    t5 = (v5570 - v5562)
    t6 = (v5548 - v5584)
    t7 = -(v5562)
    t8 = (v5636 - v5580)
    t9 = (v5668 - v5562)
   t10 = (v5677 - v5580)
   t11 = (v5743 + v5733)
   t12 = (v5580 + v5562)
   t13 = (v5809 - v5807)
   t14 = (v5843 - v5807)
   t15 = (v5874 + v5866)
   t16 = zext<?>(v5911)
   t17 = zext<?>(v5919)
   t18 = zext<?>(v5934)
   t19 = zext<?>(v5937)
   t20 = zext<?>(v5945)
   t21 = (v5960 >> 0x19)
   t22 = zext<?>(v5969)
   t23 = zext<?>(v5972)
   t24 = zext<?>(v5989)
   t25 = zext<?>(v5992)
   t26 = concat(0x0, (((~(v6026) & ~(v6030)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v6044)
   t28 = zext<?>(v6060)
   t29 = zext<?>(v6069)
   t30 = (v6061 << 0x19)
   t31 = (v6091 >> 0x32)
   t32 = zext<?>(v6109)
   t33 = concat(0x0, (((~(v6181) & ~(v6185)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v6189)
   t35 = zext<?>(v6198)
   t36 = concat(0x0, ((v6219 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v6223)
   t38 = zext<?>(v6231)
   t39 = zext<?>(v6239)
   t40 = zext<?>(v6250)
   t41 = zext<?>(v6267)
   t42 = (v6278 & v6084)
   t43 = (v6276 << 0x32)
   t44 = (v6280 | v6287)
   t45 = (v6350 - v6294)
   t46 = (v6360 + v6294)
   t47 = (v6294 - v6383)
   t48 = (v6401 - v6383)
   t49 = (v6432 + v6424)
   t50 = zext<?>(v6676)
   t51 = concat(0xa382c3820d2333, extract<7:0>(v6676))
   t52 = concat(extract<63:8>(v6917), 0x0)
   t53 = concat(extract<63:8>(v6917), extract<7:0>(v6676))
   t54 = zext<?>(v6969)
   t55 = zext<?>(v6972)
   t56 = zext<?>(v6977)
   t57 = zext<?>(v6986)
   t58 = (v6987 - v7022)
   t59 = (v7036 - v7022)
   t60 = (v7245 + v7247)
   t61 = (v7257 + v2944)
   t62 = (v7291 ^ v7247)
   t63 = (v7306 - v7299)
   t64 = -(v7326)
   t65 = (v7344 - v7340)
   t66 = (v7326 + v7364)
   t67 = (v7330 - v7364)
   t68 = (v7014 - v7299)
   t69 = (v7394 - v7340)
   t70 = (v7824 * v7822)
   t71 = (v7830 >> 0x20)
   t72 = (v7839 >> 0x3c)
   t73 = (v7832 >> (zext<64>(extract<7:0>(v7841)) & 0x3f))
   t74 = (v7848 ^ v7826)
   t75 = (v7855 * v7822)
   t76 = (v7862 ^ v7766)
   t77 = concat(extract<63:8>(v7760), vip_ctx_208)
   t78 = (v7877 * v7866)
   t79 = (v7883 ^ v7766)
   t80 = (v7885 ^ v7879)
   t81 = (v7899 * v7866)
   t82 = (v7905 - v7901)
   t83 = extract<63:56>(v2048)
   t84 = extract<55:48>(v2048)
   t85 = extract<47:40>(v2048)
   t86 = extract<39:32>(v2048)
   t87 = extract<31:24>(v2048)
   t88 = extract<23:16>(v2048)
   t89 = extract<15:8>(v2048)
   t90 = extract<63:56>(v2050)
   t91 = extract<55:48>(v2050)
   t92 = extract<47:40>(v2050)
   t93 = extract<39:32>(v2050)
   t94 = extract<31:24>(v2050)
   t95 = extract<23:16>(v2050)
   t96 = extract<15:8>(v2050)
   t97 = extract<63:56>(v2054)
   t98 = extract<55:48>(v2054)
   t99 = extract<47:40>(v2054)
  t100 = extract<39:32>(v2054)
  t101 = extract<31:24>(v2054)
  t102 = extract<23:16>(v2054)
  t103 = extract<15:8>(v2054)
  t104 = extract<63:56>(v2058)
  t105 = extract<55:48>(v2058)
  t106 = extract<47:40>(v2058)
  t107 = extract<39:32>(v2058)
  t108 = extract<31:24>(v2058)
  t109 = extract<23:16>(v2058)
  t110 = extract<15:8>(v2058)
  t111 = extract<63:56>(v2056)
  t112 = extract<55:48>(v2056)
  t113 = extract<47:40>(v2056)
  t114 = extract<39:32>(v2056)
  t115 = extract<31:24>(v2056)
  t116 = extract<23:16>(v2056)
  t117 = extract<15:8>(v2056)
  t118 = extract<63:56>(v2051)
  t119 = extract<55:48>(v2051)
  t120 = extract<47:40>(v2051)
  t121 = extract<39:32>(v2051)
  t122 = extract<31:24>(v2051)
  t123 = extract<23:16>(v2051)
  t124 = extract<15:8>(v2051)
  t125 = extract<63:56>(v2053)
  t126 = extract<55:48>(v2053)
  t127 = extract<47:40>(v2053)
  t128 = extract<39:32>(v2053)
  t129 = extract<31:24>(v2053)
  t130 = extract<23:16>(v2053)
  t131 = extract<15:8>(v2053)
  t132 = extract<63:56>(v2055)
  t133 = extract<55:48>(v2055)
  t134 = extract<47:40>(v2055)
  t135 = extract<39:32>(v2055)
  t136 = extract<31:24>(v2055)
  t137 = extract<23:16>(v2055)
  t138 = extract<15:8>(v2055)
  t139 = extract<63:56>(v2057)
  t140 = extract<55:48>(v2057)
  t141 = extract<47:40>(v2057)
  t142 = extract<39:32>(v2057)
  t143 = extract<31:24>(v2057)
  t144 = extract<23:16>(v2057)
  t145 = extract<15:8>(v2057)
  t146 = extract<63:56>(v2403)
  t147 = extract<55:48>(v2403)
  t148 = extract<47:40>(v2403)
  t149 = extract<39:32>(v2403)
  t150 = extract<31:24>(v2403)
  t151 = extract<23:16>(v2403)
  t152 = extract<15:8>(v2403)
  t153 = extract<63:56>(v2059)
  t154 = extract<55:48>(v2059)
  t155 = extract<47:40>(v2059)
  t156 = extract<39:32>(v2059)
  t157 = extract<31:24>(v2059)
  t158 = extract<23:16>(v2059)
  t159 = extract<15:8>(v2059)
  t160 = extract<63:56>(v2049)
  t161 = extract<55:48>(v2049)
  t162 = extract<47:40>(v2049)
  t163 = extract<39:32>(v2049)
  t164 = extract<31:24>(v2049)
  t165 = extract<23:16>(v2049)
  t166 = extract<15:8>(v2049)
  t167 = extract<63:56>(v2805)
  t168 = extract<55:48>(v2805)
  t169 = extract<47:40>(v2805)
  t170 = extract<39:32>(v2805)
  t171 = extract<31:24>(v2805)
  t172 = extract<23:16>(v2805)
  t173 = extract<15:8>(v2805)
  t174 = extract<63:56>(v2848)
  t175 = extract<55:48>(v2848)
  t176 = extract<47:40>(v2848)
  t177 = extract<39:32>(v2848)
  t178 = extract<31:24>(v2848)
  t179 = extract<23:16>(v2848)
  t180 = extract<15:8>(v2848)
  t181 = extract<63:56>(v2977)
  t182 = extract<55:48>(v2977)
  t183 = extract<47:40>(v2977)
  t184 = extract<39:32>(v2977)
  t185 = extract<31:24>(v2977)
  t186 = extract<23:16>(v2977)
  t187 = extract<15:8>(v2977)
  t188 = extract<63:56>(v3003)
  t189 = extract<55:48>(v3003)
  t190 = extract<47:40>(v3003)
  t191 = extract<39:32>(v3003)
  t192 = extract<31:24>(v3003)
  t193 = extract<23:16>(v3003)
  t194 = extract<15:8>(v3003)
  t195 = extract<63:56>(v3016)
  t196 = extract<55:48>(v3016)
  t197 = extract<47:40>(v3016)
  t198 = extract<39:32>(v3016)
  t199 = extract<31:24>(v3016)
  t200 = extract<23:16>(v3016)
  t201 = extract<15:8>(v3016)
  t202 = extract<63:56>(v3033)
  t203 = extract<55:48>(v3033)
  t204 = extract<47:40>(v3033)
  t205 = extract<39:32>(v3033)
  t206 = extract<31:24>(v3033)
  t207 = extract<23:16>(v3033)
  t208 = extract<15:8>(v3033)
  t209 = extract<63:56>(v3059)
  t210 = extract<55:48>(v3059)
  t211 = extract<47:40>(v3059)
  t212 = extract<39:32>(v3059)
  t213 = extract<31:24>(v3059)
  t214 = extract<23:16>(v3059)
  t215 = extract<15:8>(v3059)
  t216 = extract<63:56>(v3072)
  t217 = extract<55:48>(v3072)
  t218 = extract<47:40>(v3072)
  t219 = extract<39:32>(v3072)
  t220 = extract<31:24>(v3072)
  t221 = extract<23:16>(v3072)
  t222 = extract<15:8>(v3072)
  t223 = extract<63:56>(v3085)
  t224 = extract<55:48>(v3085)
  t225 = extract<47:40>(v3085)
  t226 = extract<39:32>(v3085)
  t227 = extract<31:24>(v3085)
  t228 = extract<23:16>(v3085)
  t229 = extract<15:8>(v3085)
  t230 = extract<63:56>(v3098)
  t231 = extract<55:48>(v3098)
  t232 = extract<47:40>(v3098)
  t233 = extract<39:32>(v3098)
  t234 = extract<31:24>(v3098)
  t235 = extract<23:16>(v3098)
  t236 = extract<15:8>(v3098)
  t237 = extract<63:56>(v5888)
  t238 = extract<55:48>(v5888)
  t239 = extract<47:40>(v5888)
  t240 = extract<39:32>(v5888)
  t241 = extract<31:24>(v5888)
  t242 = extract<23:16>(v5888)
  t243 = extract<15:8>(v5888)
  t244 = extract<31:0>(v5909)
  t245 = (v5934 & 0x1ffffff)
  t246 = (v5919 & 0x1ffffff)
  t247 = extract<31:0>(v5962)
  t248 = (v5969 & 0x1ffffff)
  t249 = -(v5945)
  t250 = (v5989 & 0x1ffffff)
  t251 = -(extract<31:0>(v6032))
  t252 = (0x1ffffff & v6060)
  t253 = extract<31:0>(v6093)
  t254 = (v6069 - v6044)
  t255 = (v5992 + extract<31:0>(v6032))
  t256 = -(v6189)
  t257 = (v6198 & 0x1ffffff)
  t258 = (extract<31:0>(v6221) & extract<31:0>(v6032))
  t259 = (v6223 | extract<31:0>(v6187))
  t260 = (v6231 + v6109)
  t261 = (v6250 - v6239)
  t262 = extract<63:56>(v6364)
  t263 = extract<55:48>(v6364)
  t264 = extract<47:40>(v6364)
  t265 = extract<39:32>(v6364)
  t266 = extract<31:24>(v6364)
  t267 = extract<23:16>(v6364)
  t268 = extract<15:8>(v6364)
  t269 = (extract<31:0>(v6674) >> 0x1f)
  t270 = extract<63:56>(v5799)
  t271 = extract<55:48>(v5799)
  t272 = extract<47:40>(v5799)
  t273 = extract<39:32>(v5799)
  t274 = extract<31:24>(v5799)
  t275 = extract<23:16>(v5799)
  t276 = extract<15:8>(v5799)
  t277 = extract<63:56>(v6904)
  t278 = extract<55:48>(v6904)
  t279 = extract<47:40>(v6904)
  t280 = extract<39:32>(v6904)
  t281 = extract<31:24>(v6904)
  t282 = extract<23:16>(v6904)
  t283 = extract<15:8>(v6904)
  t284 = extract<63:56>(v6917)
  t285 = extract<55:48>(v6917)
  t286 = extract<47:40>(v6917)
  t287 = extract<39:32>(v6917)
  t288 = extract<31:24>(v6917)
  t289 = extract<23:16>(v6917)
  t290 = extract<15:8>(v6917)
  t291 = extract<63:56>(v6446)
  t292 = extract<55:48>(v6446)
  t293 = extract<47:40>(v6446)
  t294 = extract<39:32>(v6446)
  t295 = extract<31:24>(v6446)
  t296 = extract<23:16>(v6446)
  t297 = extract<15:8>(v6446)
  t298 = extract<7:0>(v6676)
  t299 = zext<?>(v6968)
  t300 = (v6969 * 0x6702bd55)
  t301 = (v6972 + 0xfa70a4e)
  t302 = (v6977 + 0x8956385d)
  t303 = extract<63:56>(v7068)
  t304 = extract<55:48>(v7068)
  t305 = extract<47:40>(v7068)
  t306 = extract<39:32>(v7068)
  t307 = extract<31:24>(v7068)
  t308 = extract<23:16>(v7068)
  t309 = extract<15:8>(v7068)
  t310 = extract<63:56>(v7261)
  t311 = extract<55:48>(v7261)
  t312 = extract<47:40>(v7261)
  t313 = extract<39:32>(v7261)
  t314 = extract<31:24>(v7261)
  t315 = extract<23:16>(v7261)
  t316 = extract<15:8>(v7261)
  t317 = extract<63:56>(v7438)
  t318 = extract<55:48>(v7438)
  t319 = extract<47:40>(v7438)
  t320 = extract<39:32>(v7438)
  t321 = extract<31:24>(v7438)
  t322 = extract<23:16>(v7438)
  t323 = extract<15:8>(v7438)
  t324 = extract<63:56>(v7730)
  t325 = extract<55:48>(v7730)
  t326 = extract<47:40>(v7730)
  t327 = extract<39:32>(v7730)
  t328 = extract<31:24>(v7730)
  t329 = extract<23:16>(v7730)
  t330 = extract<15:8>(v7730)
  t331 = extract<63:56>(v7760)
  t332 = extract<55:48>(v7760)
  t333 = extract<47:40>(v7760)
  t334 = extract<39:32>(v7760)
  t335 = extract<31:24>(v7760)
  t336 = extract<23:16>(v7760)
  t337 = extract<15:8>(v7760)
  t338 = extract<7:0>(v7901)
  t339 = (0x2 * extract<7:0>(v7901))
  t340 = (0x3 * extract<7:0>(v7901))
  t341 = (0x4 * extract<7:0>(v7901))
  t342 = (0x5 * extract<7:0>(v7901))
  t343 = (0x6 * extract<7:0>(v7901))
  t344 = (0x7 * extract<7:0>(v7901))
  t345 = (0x8 * extract<7:0>(v7901))
  t346 = (0x9 * extract<7:0>(v7901))
  t347 = (0xa * extract<7:0>(v7901))
  t348 = (0xb * extract<7:0>(v7901))
  t349 = (0xc * extract<7:0>(v7901))
  t350 = (0xd * extract<7:0>(v7901))
  t351 = (0xe * extract<7:0>(v7901))
  t352 = (0xf * extract<7:0>(v7901))
  t353 = (0x10 * extract<7:0>(v7901))
  t354 = (0x11 * extract<7:0>(v7901))
  t355 = (0x12 * extract<7:0>(v7901))
  t356 = (0x13 * extract<7:0>(v7901))
  t357 = (0x14 * extract<7:0>(v7901))
  t358 = (0x15 * extract<7:0>(v7901))
  t359 = (0x16 * extract<7:0>(v7901))
  t360 = (0x17 * extract<7:0>(v7901))
  t361 = (0x18 * extract<7:0>(v7901))
  t362 = (0x19 * extract<7:0>(v7901))
  t363 = (0x1a * extract<7:0>(v7901))
  t364 = (0x1b * extract<7:0>(v7901))
  t365 = (0x1c * extract<7:0>(v7901))
  t366 = (0x1d * extract<7:0>(v7901))
  t367 = (0x1e * extract<7:0>(v7901))
  t368 = (0x1f * extract<7:0>(v7901))
  t369 = (0x20 * extract<7:0>(v7901))
  t370 = (0x21 * extract<7:0>(v7901))
  t371 = (0x22 * extract<7:0>(v7901))
  t372 = (0x23 * extract<7:0>(v7901))
  t373 = (0x24 * extract<7:0>(v7901))
  t374 = (0x25 * extract<7:0>(v7901))
  t375 = (0x26 * extract<7:0>(v7901))
  t376 = (0x27 * extract<7:0>(v7901))
  t377 = (0x28 * extract<7:0>(v7901))
  t378 = (0x29 * extract<7:0>(v7901))
  t379 = (0x2a * extract<7:0>(v7901))
  t380 = (0x2b * extract<7:0>(v7901))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f74da2: mov rax, qword ptr [r12]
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
    rcx = v2910;

    // 0x140d01ebe: sub rdx, r11
    rdx = t1;

    // 0x140d01ec1: imul rdx, rcx
    rdx = v2965;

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

    // 0x140d01f82: imul r8, rcx
    r8 = v3155;

    // 0x140d01fcf: mov rdi, r13
    rdi = v3029;

    // 0x140d01fd2: mov rdx, r13
    rdx = v3029;

    // 0x140d01fef: imul rcx, rsi
    rcx = v3273;

    // 0x140d02010: mov rax, r9
    rax = v3031;

    // 0x140d02024: mov rax, r14
    rax = v3003;

    // 0x140d02027: sub rax, rcx
    rax = t3;

    // 0x140d0202a: add rcx, rdi
    rcx = v3285;

    // 0x140d0202d: sub rax, rdi
    rax = v3347;

    // 0x140d02062: imul r8, rsi
    r8 = v3405;

    // 0x140d0209e: sub rax, rcx
    rax = v3476;

    // 0x140d020b1: add r8, rcx
    r8 = v3502;

    // 0x140d020bc: add r8, rdi
    r8 = v3510;

    // 0x140d020f0: imul rax, rsi
    rax = v3580;

    // 0x140d0211b: mov rcx, r13
    rcx = v3375;

    // 0x140d02121: sub rcx, rdi
    rcx = v3641;

    // 0x140d02131: add rax, rdi
    rax = v3631;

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

    // 0x140d0258b: sub rcx, rax
    rcx = v4995;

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

    // 0x140d0265c: add r15, rdx
    r15 = v4589;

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

    // 0x140d02711: sub rbx, rax
    rbx = v5450;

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
    r10 = t4;

    // 0x140d02754: mov rax, qword ptr [rbp - 0x78]
    rax = v4109;

    // 0x140d0275c: add rdi, rax
    rdi = v5544;

    // 0x140d0275f: mov r14, qword ptr [rbp - 0x38]
    r14 = v2990;

    // 0x140d02763: sub r14, rdi
    r14 = t5;

    // 0x140d02766: imul r14, qword ptr [rbp - 0x88]
    r14 = v5572;

    // 0x140d0276e: add rax, r14
    rax = v5580;

    // 0x140d02771: sub r10, rax
    r10 = t6;

    // 0x140d02774: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2818;

    // 0x140d02780: mov r12, qword ptr [rbp - 0x48]
    r12 = v3185;

    // 0x140d02784: mov rax, r12
    rax = v5619;

    // 0x140d0278a: mov rcx, r10
    rcx = v5592;

    // 0x140d02792: sub rax, rdi
    rax = t7;

    // 0x140d02795: sub rax, r14
    rax = t8;

    // 0x140d02798: sub rax, rcx
    rax = v5644;

    // 0x140d0279b: mov r8, qword ptr [rbp - 0x70]
    r8 = v4787;

    // 0x140d027b0: mov r11, rsi
    r11 = v5600;

    // 0x140d027b3: sub rdx, rdi
    rdx = t9;

    // 0x140d027b6: sub rdx, r14
    rdx = t10;

    // 0x140d027b9: sub rdx, rcx
    rdx = v5685;

    // 0x140d027bc: add rcx, rax
    rcx = v5662;

    // 0x140d027bf: sub rdx, rax
    rdx = v5693;

    // 0x140d027c2: mov rax, r10
    rax = v5592;

    // 0x140d027c5: sub rax, rcx
    rax = v5717;

    // 0x140d027c8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4906;

    // 0x140d027d0: sub rdx, rax
    rdx = v5709;

    // 0x140d027d3: mov r10, rax
    r10 = v5729;

    // 0x140d027e0: add rax, rdx
    rax = t11;

    // 0x140d027e3: add r14, rdi
    r14 = t12;

    // 0x140d027e6: add r14, rcx
    r14 = v5753;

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
    rdx = t13;

    // 0x140d02805: or rsi, r8
    rsi = v5660;

    // 0x140d0281d: sub rax, rcx
    rax = t14;

    // 0x140d02820: add rcx, rdx
    rcx = v5807;

    // 0x140d02823: sub rax, rdx
    rax = v5850;

    // 0x140d02830: add rdx, rax
    rdx = t15;

    // 0x140d02837: add rdx, rcx
    rdx = v5858;

    // 0x140d02841: mov r11, qword ptr [rbp - 0x28]
    r11 = v3016;

    // 0x140d02845: or eax, r11d
    rax = t16;

    // 0x140d02848: lea r10d, [r12 + r11]
    r10 = t17;

    // 0x140d0284c: mov r8d, r10d
    r8 = t17;

    // 0x140d02857: mov eax, r11d
    rax = t18;

    // 0x140d0285a: and eax, edx
    rax = t19;

    // 0x140d0285c: and r8d, edx
    r8 = t20;

    // 0x140d02862: mov rcx, r11
    rcx = v5909;

    // 0x140d02865: shr rcx, 0x19
    rcx = t21;

    // 0x140d02869: mov r15d, ecx
    r15 = t22;

    // 0x140d0286c: and r15d, edx
    r15 = t23;

    // 0x140d0286f: mov rdi, r12
    rdi = v5619;

    // 0x140d02876: lea r13d, [rdi + rcx]
    r13 = t24;

    // 0x140d0287a: or ecx, edi
    rcx = t25;

    // 0x140d0288b: seta bl
    rbx = t26;

    // 0x140d0288e: add r13d, r9d
    r13 = t24;

    // 0x140d02891: mov esi, r13d
    rsi = t24;

    // 0x140d02894: and esi, edx
    rsi = t27;

    // 0x140d02899: sub r13d, ebx
    r13 = t28;

    // 0x140d0289c: and edx, r13d
    rdx = t29;

    // 0x140d0289f: shl r13, 0x19
    r13 = t30;

    // 0x140d028a3: or r10, r13
    r10 = v6077;

    // 0x140d028a6: mov r13, r11
    r13 = v5909;

    // 0x140d028a9: shr r13, 0x32
    r13 = t31;

    // 0x140d028b4: or r8d, r13d
    r8 = t32;

    // 0x140d028d9: seta al
    rax = t33;

    // 0x140d028dc: add ecx, ebx
    rcx = t34;

    // 0x140d028de: neg ecx
    rcx = t35;

    // 0x140d028e8: sete dl
    rdx = t36;

    // 0x140d028eb: and edx, ebx
    rdx = t37;

    // 0x140d028ed: or edx, eax
    rdx = t38;

    // 0x140d028ef: add edx, r8d
    rdx = t39;

    // 0x140d028f2: mov rax, r12
    rax = v6100;

    // 0x140d028f5: add eax, r13d
    rax = t40;

    // 0x140d028f8: add eax, r15d
    rax = t40;

    // 0x140d028fb: sub eax, edx
    rax = t41;

    // 0x140d028fd: mov rcx, rax
    rcx = v6268;

    // 0x140d0290a: and rax, r10
    rax = t42;

    // 0x140d0290d: shl rcx, 0x32
    rcx = t43;

    // 0x140d02911: or rax, rcx
    rax = t44;

    // 0x140d0291a: mov rbx, rdx
    rbx = v6301;

    // 0x140d02924: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2897;

    // 0x140d02928: or rcx, rsi
    rcx = v6325;

    // 0x140d0292b: or rcx, qword ptr [rbp - 0x10]
    rcx = v6327;

    // 0x140d0292f: mov r10, qword ptr [rbp - 0x18]
    r10 = v5777;

    // 0x140d02933: or rcx, r10
    rcx = v6334;

    // 0x140d02936: mov rdx, r11
    rdx = v5909;

    // 0x140d02939: sub rdx, rax
    rdx = t45;

    // 0x140d0293c: imul rdx, rcx
    rdx = v6352;

    // 0x140d02940: add rdx, rax
    rdx = t46;

    // 0x140d02947: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3033;

    // 0x140d0294e: sub rax, rdx
    rax = t47;

    // 0x140d02960: mov r15, qword ptr [rbp - 0x30]
    r15 = v2818;

    // 0x140d02967: sub rcx, rdx
    rcx = t48;

    // 0x140d0296a: add rdx, rax
    rdx = v6383;

    // 0x140d0296d: sub rcx, rax
    rcx = v6408;

    // 0x140d0297a: add r11, rcx
    r11 = t49;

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
    rcx = v6511;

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
    rcx = t50;

    // 0x140d02a5b: or sil, cl
    rsi = t51;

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
    rcx = t52;

    // 0x140d02b40: or cl, r8b
    rcx = t52;

    // 0x140d02b43: or cl, sil
    rcx = t53;

    // 0x140d02b46: movzx ecx, cl
    rcx = t54;

    // 0x140d02b49: imul ecx, edx
    rcx = t55;

    // 0x140d02b4c: add ecx, r9d
    rcx = t56;

    // 0x140d02b4f: add ecx, 0x8956385d
    rcx = t57;

    // 0x140d02b77: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2848;

    // 0x140d02b7e: sub rcx, rsi
    rcx = t58;

    // 0x140d02b86: mov rdx, rax
    rdx = v7014;

    // 0x140d02b89: sub rdx, rsi
    rdx = t59;

    // 0x140d02b8c: add rsi, rcx
    rsi = v7022;

    // 0x140d02b8f: sub rdx, rcx
    rdx = v7038;

    // 0x140d02b92: mov r12, qword ptr [rbp - 0x18]
    r12 = v5777;

    // 0x140d02b9a: add rdx, rsi
    rdx = v7046;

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

    // 0x140d02c0f: or r9, r15
    r9 = v7141;

    // 0x140d02c12: or r9, rdx
    r9 = v7100;

    // 0x140d02c18: mov r10, qword ptr [rbp - 0x98]
    r10 = v3059;

    // 0x140d02c1f: sub r10, rdx
    r10 = v7198;

    // 0x140d02c22: or r9, qword ptr [rbp - 0x10]
    r9 = v4906;

    // 0x140d02c26: or r9, r12
    r9 = v7062;

    // 0x140d02c2d: add r9, rdx
    r9 = v7196;

    // 0x140d02c37: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2921;

    // 0x140d02c3e: mov r10, qword ptr [rbp - 0x130]
    r10 = v3072;

    // 0x140d02c45: add rdx, r10
    rdx = t60;

    // 0x140d02c48: imul rdx, qword ptr [rbp - 0x58]
    rdx = v7249;

    // 0x140d02c4d: add rdx, qword ptr [rbp - 0x128]
    rdx = t61;

    // 0x140d02c76: xor r9, r10
    r9 = t62;

    // 0x140d02c79: mov r12, qword ptr [rbp - 0x138]
    r12 = v3098;

    // 0x140d02c80: sub r12, r9
    r12 = t63;

    // 0x140d02c83: mov rdx, r11
    rdx = v7098;

    // 0x140d02c8e: lea r10, [rdx + r9]
    r10 = v7299;

    // 0x140d02c92: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5143;

    // 0x140d02c99: sub r13, r10
    r13 = t64;

    // 0x140d02c9c: mov r11, r13
    r11 = v7330;

    // 0x140d02c9f: imul r11, r14
    r11 = v7338;

    // 0x140d02ca3: sub r12, rdx
    r12 = v7308;

    // 0x140d02ca6: sub r12, r11
    r12 = t65;

    // 0x140d02cad: lea r14, [r11 + r12]
    r14 = v7340;

    // 0x140d02cb1: add r10, r14
    r10 = t66;

    // 0x140d02cb4: sub r13, r14
    r13 = t67;

    // 0x140d02cbc: sub rax, r9
    rax = t68;

    // 0x140d02cbf: sub rax, rdx
    rax = v7386;

    // 0x140d02cc2: sub rax, r11
    rax = t69;

    // 0x140d02cc5: sub rax, r12
    rax = v7402;

    // 0x140d02cc8: add r10, r13
    r10 = v7366;

    // 0x140d02ccb: sub rax, r13
    rax = v7410;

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

    // 0x140d02d45: sub rsi, rcx
    rsi = v7158;

    // 0x140d02d4f: sub rsi, r8
    rsi = v7556;

    // 0x140d02d67: sub rsi, rax
    rsi = v7576;

    // 0x140d02d6f: add rbx, qword ptr [rbp - 0x120]
    rbx = v3031;

    // 0x140d02d79: add rbx, qword ptr [rbp - 0x28]
    rbx = v7618;

    // 0x140d02d7d: add rbx, rcx
    rbx = v7626;

    // 0x140d02d80: add rbx, r8
    rbx = v7634;

    // 0x140d02d83: add rbx, rax
    rbx = v7642;

    // 0x140d02d86: add rbx, rsi
    rbx = v7650;

    // 0x140d02da1: pop rbp
    rbp = v2057;

    // 0x1403a70f2: mov rsp, r12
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

    // 0x140015fa8: mov rax, rcx
    rax = v7710;

    // 0x140015fab: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140015fb5: mov r9, rdx
    r9 = v7766;

    // 0x140015fb8: imul r9, r8
    r9 = t70;

    // 0x140015fbc: mov r10, r9
    r10 = v7826;

    // 0x140015fbf: shr r10, 0x20
    r10 = t71;

    // 0x140015fc3: mov rcx, r9
    rcx = v7826;

    // 0x140015fc6: shr rcx, 0x3c
    rcx = t72;

    // 0x140015fca: shr r10, cl
    r10 = t73;

    // 0x140015fcd: xor r10, r9
    r10 = t74;

    // 0x140015fd0: imul r10, r8
    r10 = t75;

    // 0x140015fd4: xor r10, rdx
    r10 = t76;

    // 0x140015fd7: mov bl, byte ptr [rax + 8]
    rbx = t77;

    // 0x140015fda: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140015fed: imul rax, r10
    rax = t78;

    // 0x140015ffb: xor rcx, rdx
    rcx = t79;

    // 0x140015ffe: xor rcx, rax
    rcx = t80;

    // 0x14001600b: imul rax, r10
    rax = t81;

    // 0x140016016: sub rdx, rax
    rdx = t82;

    // 0x140016019: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t83;
    *(uint8_t*)0x7fff001fee4e = t84;
    *(uint8_t*)0x7fff001fee4d = t85;
    *(uint8_t*)0x7fff001fee4c = t86;
    *(uint8_t*)0x7fff001fee4b = t87;
    *(uint8_t*)0x7fff001fee4a = t88;
    *(uint8_t*)0x7fff001fee49 = t89;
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
    *(uint8_t*)0x7fff001fee77 = t90;
    *(uint8_t*)0x7fff001fee76 = t91;
    *(uint8_t*)0x7fff001fee75 = t92;
    *(uint8_t*)0x7fff001fee74 = t93;
    *(uint8_t*)0x7fff001fee73 = t94;
    *(uint8_t*)0x7fff001fee72 = t95;
    *(uint8_t*)0x7fff001fee71 = t96;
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
    *(uint8_t*)0x7fff001fee97 = t97;
    *(uint8_t*)0x7fff001fee96 = t98;
    *(uint8_t*)0x7fff001fee95 = t99;
    *(uint8_t*)0x7fff001fee94 = t100;
    *(uint8_t*)0x7fff001fee93 = t101;
    *(uint8_t*)0x7fff001fee92 = t102;
    *(uint8_t*)0x7fff001fee91 = t103;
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
    *(uint8_t*)0x7fff001feecf = t104;
    *(uint8_t*)0x7fff001feece = t105;
    *(uint8_t*)0x7fff001feecd = t106;
    *(uint8_t*)0x7fff001feecc = t107;
    *(uint8_t*)0x7fff001feecb = t108;
    *(uint8_t*)0x7fff001feeca = t109;
    *(uint8_t*)0x7fff001feec9 = t110;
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
    *(uint8_t*)0x7fff001fee27 = t111;
    *(uint8_t*)0x7fff001fee26 = t112;
    *(uint8_t*)0x7fff001fee25 = t113;
    *(uint8_t*)0x7fff001fee24 = t114;
    *(uint8_t*)0x7fff001fee23 = t115;
    *(uint8_t*)0x7fff001fee22 = t116;
    *(uint8_t*)0x7fff001fee21 = t117;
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
    *(uint8_t*)0x7fff001fef2f = t118;
    *(uint8_t*)0x7fff001fef2e = t119;
    *(uint8_t*)0x7fff001fef2d = t120;
    *(uint8_t*)0x7fff001fef2c = t121;
    *(uint8_t*)0x7fff001fef2b = t122;
    *(uint8_t*)0x7fff001fef2a = t123;
    *(uint8_t*)0x7fff001fef29 = t124;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t125;
    *(uint8_t*)0x7fff001fef3e = t126;
    *(uint8_t*)0x7fff001fef3d = t127;
    *(uint8_t*)0x7fff001fef3c = t128;
    *(uint8_t*)0x7fff001fef3b = t129;
    *(uint8_t*)0x7fff001fef3a = t130;
    *(uint8_t*)0x7fff001fef39 = t131;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t132;
    *(uint8_t*)0x7fff001fef46 = t133;
    *(uint8_t*)0x7fff001fef45 = t134;
    *(uint8_t*)0x7fff001fef44 = t135;
    *(uint8_t*)0x7fff001fef43 = t136;
    *(uint8_t*)0x7fff001fef42 = t137;
    *(uint8_t*)0x7fff001fef41 = t138;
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
    *(uint8_t*)0x7fff001fef67 = t139;
    *(uint8_t*)0x7fff001fef66 = t140;
    *(uint8_t*)0x7fff001fef65 = t141;
    *(uint8_t*)0x7fff001fef64 = t142;
    *(uint8_t*)0x7fff001fef63 = t143;
    *(uint8_t*)0x7fff001fef62 = t144;
    *(uint8_t*)0x7fff001fef61 = t145;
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
    *(uint8_t*)0x7fff001fef97 = t146;
    *(uint8_t*)0x7fff001fef96 = t147;
    *(uint8_t*)0x7fff001fef95 = t148;
    *(uint8_t*)0x7fff001fef94 = t149;
    *(uint8_t*)0x7fff001fef93 = t150;
    *(uint8_t*)0x7fff001fef92 = t151;
    *(uint8_t*)0x7fff001fef91 = t152;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t153;
    *(uint8_t*)0x7fff001fef9e = t154;
    *(uint8_t*)0x7fff001fef9d = t155;
    *(uint8_t*)0x7fff001fef9c = t156;
    *(uint8_t*)0x7fff001fef9b = t157;
    *(uint8_t*)0x7fff001fef9a = t158;
    *(uint8_t*)0x7fff001fef99 = t159;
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
    *(uint8_t*)0x7fff001fefb7 = t160;
    *(uint8_t*)0x7fff001fefb6 = t161;
    *(uint8_t*)0x7fff001fefb5 = t162;
    *(uint8_t*)0x7fff001fefb4 = t163;
    *(uint8_t*)0x7fff001fefb3 = t164;
    *(uint8_t*)0x7fff001fefb2 = t165;
    *(uint8_t*)0x7fff001fefb1 = t166;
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

    // 0x140433ca3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f74db3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f74dc4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d01e00: push rbp
    *(uint8_t*)0x7fff001fee37 = t139;
    *(uint8_t*)0x7fff001fee36 = t140;
    *(uint8_t*)0x7fff001fee35 = t141;
    *(uint8_t*)0x7fff001fee34 = t142;
    *(uint8_t*)0x7fff001fee33 = t143;
    *(uint8_t*)0x7fff001fee32 = t144;
    *(uint8_t*)0x7fff001fee31 = t145;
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
    *(uint8_t*)0x7fff001fed77 = t167;
    *(uint8_t*)0x7fff001fed76 = t168;
    *(uint8_t*)0x7fff001fed75 = t169;
    *(uint8_t*)0x7fff001fed74 = t170;
    *(uint8_t*)0x7fff001fed73 = t171;
    *(uint8_t*)0x7fff001fed72 = t172;
    *(uint8_t*)0x7fff001fed71 = t173;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x140d01e44: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa3b73ebdb87c0ea4;

    // 0x140d01e53: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t174;
    *(uint8_t*)0x7fff001fed1e = t175;
    *(uint8_t*)0x7fff001fed1d = t176;
    *(uint8_t*)0x7fff001fed1c = t177;
    *(uint8_t*)0x7fff001fed1b = t178;
    *(uint8_t*)0x7fff001fed1a = t179;
    *(uint8_t*)0x7fff001fed19 = t180;
    *(uint64_t*)0x7fff001fed18 = v2848;

    // 0x140d01e67: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfa70a4590324aafc;

    // 0x140d01e7a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfa70a4590324aafb;

    // 0x140d01e81: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2897;

    // 0x140d01e98: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x43;
    *(uint8_t*)0x7fff001fecf6 = 0x34;
    *(uint8_t*)0x7fff001fecf5 = 0xf1;
    *(uint8_t*)0x7fff001fecf4 = 0x5e;
    *(uint8_t*)0x7fff001fecf3 = 0x79;
    *(uint8_t*)0x7fff001fecf2 = 0x2;
    *(uint8_t*)0x7fff001fecf1 = 0xbb;
    *(uint64_t*)0x7fff001fecf0 = v2921;

    // 0x140d01eb3: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xbc;
    *(uint8_t*)0x7fff001fed0e = 0xcb;
    *(uint8_t*)0x7fff001fed0d = 0xe;
    *(uint8_t*)0x7fff001fed0c = 0xa1;
    *(uint8_t*)0x7fff001fed0b = 0x86;
    *(uint8_t*)0x7fff001fed0a = 0xfd;
    *(uint8_t*)0x7fff001fed09 = 0x44;
    *(uint64_t*)0x7fff001fed08 = v2944;

    // 0x140d01eca: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t181;
    *(uint8_t*)0x7fff001fede6 = t182;
    *(uint8_t*)0x7fff001fede5 = t183;
    *(uint8_t*)0x7fff001fede4 = t184;
    *(uint8_t*)0x7fff001fede3 = t185;
    *(uint8_t*)0x7fff001fede2 = t186;
    *(uint8_t*)0x7fff001fede1 = t187;
    *(uint64_t*)0x7fff001fede0 = v2977;

    // 0x140d01ed3: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2990;

    // 0x140d01edc: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t188;
    *(uint8_t*)0x7fff001fee1e = t189;
    *(uint8_t*)0x7fff001fee1d = t190;
    *(uint8_t*)0x7fff001fee1c = t191;
    *(uint8_t*)0x7fff001fee1b = t192;
    *(uint8_t*)0x7fff001fee1a = t193;
    *(uint8_t*)0x7fff001fee19 = t194;
    *(uint64_t*)0x7fff001fee18 = v3003;

    // 0x140d01ee8: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t195;
    *(uint8_t*)0x7fff001fee0e = t196;
    *(uint8_t*)0x7fff001fee0d = t197;
    *(uint8_t*)0x7fff001fee0c = t198;
    *(uint8_t*)0x7fff001fee0b = t199;
    *(uint8_t*)0x7fff001fee0a = t200;
    *(uint8_t*)0x7fff001fee09 = t201;
    *(uint64_t*)0x7fff001fee08 = v3016;

    // 0x140d01f04: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t202;
    *(uint8_t*)0x7fff001fed46 = t203;
    *(uint8_t*)0x7fff001fed45 = t204;
    *(uint8_t*)0x7fff001fed44 = t205;
    *(uint8_t*)0x7fff001fed43 = t206;
    *(uint8_t*)0x7fff001fed42 = t207;
    *(uint8_t*)0x7fff001fed41 = t208;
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
    *(uint8_t*)0x7fff001fed9f = t209;
    *(uint8_t*)0x7fff001fed9e = t210;
    *(uint8_t*)0x7fff001fed9d = t211;
    *(uint8_t*)0x7fff001fed9c = t212;
    *(uint8_t*)0x7fff001fed9b = t213;
    *(uint8_t*)0x7fff001fed9a = t214;
    *(uint8_t*)0x7fff001fed99 = t215;
    *(uint64_t*)0x7fff001fed98 = v3059;

    // 0x140d01f2e: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t216;
    *(uint8_t*)0x7fff001fed06 = t217;
    *(uint8_t*)0x7fff001fed05 = t218;
    *(uint8_t*)0x7fff001fed04 = t219;
    *(uint8_t*)0x7fff001fed03 = t220;
    *(uint8_t*)0x7fff001fed02 = t221;
    *(uint8_t*)0x7fff001fed01 = t222;
    *(uint64_t*)0x7fff001fed00 = v3072;

    // 0x140d01f3d: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t223;
    *(uint8_t*)0x7fff001fee16 = t224;
    *(uint8_t*)0x7fff001fee15 = t225;
    *(uint8_t*)0x7fff001fee14 = t226;
    *(uint8_t*)0x7fff001fee13 = t227;
    *(uint8_t*)0x7fff001fee12 = t228;
    *(uint8_t*)0x7fff001fee11 = t229;
    *(uint64_t*)0x7fff001fee10 = v3085;

    // 0x140d01f49: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t230;
    *(uint8_t*)0x7fff001fecfe = t231;
    *(uint8_t*)0x7fff001fecfd = t232;
    *(uint8_t*)0x7fff001fecfc = t233;
    *(uint8_t*)0x7fff001fecfb = t234;
    *(uint8_t*)0x7fff001fecfa = t235;
    *(uint8_t*)0x7fff001fecf9 = t236;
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
    *(bytes<0>*)<sym> = 0x2865ca8578a195ad;

    // 0x140d01fab: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140d01fbb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2865ca8578a195ae;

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
    *(uint8_t*)0x7fff001fed4a = 0x1;
    *(uint8_t*)0x7fff001fed49 = 0x5f;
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
    *(uint8_t*)0x7fff001fee2f = 0x12;

    // 0x140d02349: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x57;
    *(uint8_t*)0x7fff001fee06 = 0x73;
    *(uint8_t*)0x7fff001fee05 = 0x66;
    *(uint8_t*)0x7fff001fee04 = 0x3b;
    *(uint8_t*)0x7fff001fee03 = 0x1b;
    *(uint8_t*)0x7fff001fee02 = 0xe7;
    *(uint8_t*)0x7fff001fee01 = 0x85;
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
    *(uint8_t*)0x7fff001fed97 = 0x42;
    *(uint8_t*)0x7fff001fed96 = 0x11;
    *(uint8_t*)0x7fff001fed95 = 0x69;
    *(uint8_t*)0x7fff001fed94 = 0x3;
    *(uint8_t*)0x7fff001fed93 = 0x94;
    *(uint8_t*)0x7fff001fed92 = 0x3;
    *(uint8_t*)0x7fff001fed91 = 0xcb;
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
    *(uint8_t*)0x7fff001fede7 = t237;
    *(uint8_t*)0x7fff001fede6 = t238;
    *(uint8_t*)0x7fff001fede5 = t239;
    *(uint8_t*)0x7fff001fede4 = t240;
    *(uint8_t*)0x7fff001fede3 = t241;
    *(uint8_t*)0x7fff001fede2 = t242;
    *(uint8_t*)0x7fff001fede1 = t243;
    *(uint64_t*)0x7fff001fede0 = v5888;

    // 0x140d02845: or eax, r11d
    *(bytes<0>*)<sym> = t244;

    // 0x140d02848: lea r10d, [r12 + r11]
    *(bytes<0>*)<sym> = t244;

    // 0x140d02857: mov eax, r11d
    *(bytes<0>*)<sym> = t244;

    // 0x140d0285a: and eax, edx
    *(bytes<0>*)<sym> = t245;

    // 0x140d0285c: and r8d, edx
    *(bytes<0>*)<sym> = t246;

    // 0x140d02869: mov r15d, ecx
    *(bytes<0>*)<sym> = t247;

    // 0x140d0286c: and r15d, edx
    *(bytes<0>*)<sym> = t248;

    // 0x140d02876: lea r13d, [rdi + rcx]
    *(bytes<0>*)<sym> = t247;

    // 0x140d0287a: or ecx, edi
    *(bytes<0>*)<sym> = t247;

    // 0x140d0287f: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d02888: cmp r10d, r8d
    *(bytes<0>*)<sym> = t249;

    // 0x140d02894: and esi, edx
    *(bytes<0>*)<sym> = t250;

    // 0x140d02899: sub r13d, ebx
    *(bytes<0>*)<sym> = t251;

    // 0x140d0289c: and edx, r13d
    *(bytes<0>*)<sym> = t252;

    // 0x140d028b4: or r8d, r13d
    *(bytes<0>*)<sym> = t253;

    // 0x140d028b9: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d028c5: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d028d7: cmp edx, esi
    *(bytes<0>*)<sym> = t254;

    // 0x140d028dc: add ecx, ebx
    *(bytes<0>*)<sym> = t255;

    // 0x140d028de: neg ecx
    *(bytes<0>*)<sym> = t256;

    // 0x140d028e2: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t257;

    // 0x140d028eb: and edx, ebx
    *(bytes<0>*)<sym> = t258;

    // 0x140d028ed: or edx, eax
    *(bytes<0>*)<sym> = t259;

    // 0x140d028ef: add edx, r8d
    *(bytes<0>*)<sym> = t260;

    // 0x140d028f5: add eax, r13d
    *(bytes<0>*)<sym> = t253;

    // 0x140d028fb: sub eax, edx
    *(bytes<0>*)<sym> = t261;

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
    *(uint8_t*)0x7fff001fee0f = t262;
    *(uint8_t*)0x7fff001fee0e = t263;
    *(uint8_t*)0x7fff001fee0d = t264;
    *(uint8_t*)0x7fff001fee0c = t265;
    *(uint8_t*)0x7fff001fee0b = t266;
    *(uint8_t*)0x7fff001fee0a = t267;
    *(uint8_t*)0x7fff001fee09 = t268;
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
    *(bytes<0>*)<sym> = t269;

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
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v6822;

    // 0x140d02af0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d02b0c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x48;
    *(uint8_t*)0x7fff001fedfe = 0x2;
    *(uint8_t*)0x7fff001fedfd = 0x5;
    *(uint8_t*)0x7fff001fedfc = 0xb2;
    *(uint8_t*)0x7fff001fedfb = 0x8c;
    *(uint8_t*)0x7fff001fedfa = 0xdb;
    *(uint8_t*)0x7fff001fedf9 = 0x1d;
    *(uint64_t*)0x7fff001fedf8 = v6867;

    // 0x140d02b14: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = 0x48;
    *(uint8_t*)0x7fff001fee46 = 0x2;
    *(uint8_t*)0x7fff001fee45 = 0x5;
    *(uint8_t*)0x7fff001fee44 = 0xb2;
    *(uint8_t*)0x7fff001fee43 = 0x8c;
    *(uint8_t*)0x7fff001fee42 = 0xdb;
    *(uint8_t*)0x7fff001fee41 = 0x1d;
    *(uint64_t*)0x7fff001fee40 = v6867;

    // 0x140d02b18: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t270;
    *(uint8_t*)0x7fff001fee4e = t271;
    *(uint8_t*)0x7fff001fee4d = t272;
    *(uint8_t*)0x7fff001fee4c = t273;
    *(uint8_t*)0x7fff001fee4b = t274;
    *(uint8_t*)0x7fff001fee4a = t275;
    *(uint8_t*)0x7fff001fee49 = t276;
    *(uint64_t*)0x7fff001fee48 = v5799;

    // 0x140d02b20: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t277;
    *(uint8_t*)0x7fff001fee76 = t278;
    *(uint8_t*)0x7fff001fee75 = t279;
    *(uint8_t*)0x7fff001fee74 = t280;
    *(uint8_t*)0x7fff001fee73 = t281;
    *(uint8_t*)0x7fff001fee72 = t282;
    *(uint8_t*)0x7fff001fee71 = t283;
    *(uint64_t*)0x7fff001fee70 = v6904;

    // 0x140d02b28: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t284;
    *(uint8_t*)0x7fff001feece = t285;
    *(uint8_t*)0x7fff001feecd = t286;
    *(uint8_t*)0x7fff001feecc = t287;
    *(uint8_t*)0x7fff001feecb = t288;
    *(uint8_t*)0x7fff001feeca = t289;
    *(uint8_t*)0x7fff001feec9 = t290;
    *(uint64_t*)0x7fff001feec8 = v6917;

    // 0x140d02b2f: mov qword ptr [r13 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t291;
    *(uint8_t*)0x7fff001fef2e = t292;
    *(uint8_t*)0x7fff001fef2d = t293;
    *(uint8_t*)0x7fff001fef2c = t294;
    *(uint8_t*)0x7fff001fef2b = t295;
    *(uint8_t*)0x7fff001fef2a = t296;
    *(uint8_t*)0x7fff001fef29 = t297;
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
    *(bytes<0>*)<sym> = t298;
    *(bytes<0>*)<sym> = t299;

    // 0x140d02b49: imul ecx, edx
    *(bytes<0>*)<sym> = t300;

    // 0x140d02b4c: add ecx, r9d
    *(bytes<0>*)<sym> = t301;

    // 0x140d02b4f: add ecx, 0x8956385d
    *(bytes<0>*)<sym> = t302;

    // 0x140d02b9d: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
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
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7226;

    // 0x140d02c54: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t310;
    *(uint8_t*)0x7fff001fef96 = t311;
    *(uint8_t*)0x7fff001fef95 = t312;
    *(uint8_t*)0x7fff001fef94 = t313;
    *(uint8_t*)0x7fff001fef93 = t314;
    *(uint8_t*)0x7fff001fef92 = t315;
    *(uint8_t*)0x7fff001fef91 = t316;
    *(uint64_t*)0x7fff001fef90 = v7261;

    // 0x140d02cda: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t317;
    *(uint8_t*)0x7fff001fefb6 = t318;
    *(uint8_t*)0x7fff001fefb5 = t319;
    *(uint8_t*)0x7fff001fefb4 = t320;
    *(uint8_t*)0x7fff001fefb3 = t321;
    *(uint8_t*)0x7fff001fefb2 = t322;
    *(uint8_t*)0x7fff001fefb1 = t323;
    *(uint64_t*)0x7fff001fefb0 = v7438;

    // 0x140d02d3d: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0x11;
    *(uint8_t*)0x7fff001fefde = 0x51;
    *(uint8_t*)0x7fff001fefdd = 0xce;
    *(uint8_t*)0x7fff001fefdc = 0x55;
    *(uint8_t*)0x7fff001fefdb = 0xb8;
    *(uint8_t*)0x7fff001fefda = 0xe3;
    *(uint8_t*)0x7fff001fefd9 = 0x56;
    *(uint64_t*)0x7fff001fefd8 = v7537;

    // 0x1403a70f5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x70;
    *(uint64_t*)0x7fff001fee38 = 0x1403a70fa;

    // 0x1403a7102: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x71;
    *(uint64_t*)0x7fff001feff8 = 0x1403a7106;

    // 0x140015fa2: push rsi
    *(uint8_t*)0x7fff001feff7 = t324;
    *(uint8_t*)0x7fff001feff6 = t325;
    *(uint8_t*)0x7fff001feff5 = t326;
    *(uint8_t*)0x7fff001feff4 = t327;
    *(uint8_t*)0x7fff001feff3 = t328;
    *(uint8_t*)0x7fff001feff2 = t329;
    *(uint8_t*)0x7fff001feff1 = t330;
    *(uint64_t*)0x7fff001feff0 = v7730;

    // 0x140015fa3: push rbx
    *(uint8_t*)0x7fff001fefef = t331;
    *(uint8_t*)0x7fff001fefee = t332;
    *(uint8_t*)0x7fff001fefed = t333;
    *(uint8_t*)0x7fff001fefec = t334;
    *(uint8_t*)0x7fff001fefeb = t335;
    *(uint8_t*)0x7fff001fefea = t336;
    *(uint8_t*)0x7fff001fefe9 = t337;
    *(uint64_t*)0x7fff001fefe8 = v7760;

    // 0x140016019: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x60;
    *(uint64_t*)0x7fff001fefb8 = 0x14001601b;

    // 0xef29dd6cbddc0678: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0xef29dd6cbddc067a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0xef29dd6cbddc067c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0xef29dd6cbddc067e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0xef29dd6cbddc0680: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0xef29dd6cbddc0682: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0xef29dd6cbddc0684: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0xef29dd6cbddc0686: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0xef29dd6cbddc0688: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0xef29dd6cbddc068a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0xef29dd6cbddc068c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0xef29dd6cbddc068e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0xef29dd6cbddc0690: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0xef29dd6cbddc0692: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0xef29dd6cbddc0694: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0xef29dd6cbddc0696: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0xef29dd6cbddc0698: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0xef29dd6cbddc069a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0xef29dd6cbddc069c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0xef29dd6cbddc069e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0xef29dd6cbddc06a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0xef29dd6cbddc06a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0xef29dd6cbddc06a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0xef29dd6cbddc06a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0xef29dd6cbddc06a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0xef29dd6cbddc06aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0xef29dd6cbddc06ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0xef29dd6cbddc06ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0xef29dd6cbddc06b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0xef29dd6cbddc06b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0xef29dd6cbddc06b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0xef29dd6cbddc06b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0xef29dd6cbddc06b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0xef29dd6cbddc06ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0xef29dd6cbddc06bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0xef29dd6cbddc06be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0xef29dd6cbddc06c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0xef29dd6cbddc06c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0xef29dd6cbddc06c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0xef29dd6cbddc06c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0xef29dd6cbddc06c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0xef29dd6cbddc06ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0xef29dd6cbddc06cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;
```

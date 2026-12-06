# Devirtualized pseudocode — chain driver_1404256b2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404256b2` |
| seed | `0xe5ccf37b1d81782b` |
| insns_emulated | `4000` |
| expected_insns | `1205` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbb7ba0adc37bbf7a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1120 |
| raw mem_writes | 6774 |
| stmts after lifting | 7894 |
| constant-only writes before fold | 7031 |
| constant-only writes after fold  | 7031 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 6323 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xbb7ba0adc37baa20
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xbb7ba0adc37bbf7c
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3257 + v3372)
    t3 = (v3259 + v3372)
    t4 = (v3261 + v3372)
    t5 = concat(v4096, v4097, v4098, v4099, v4100, v4101, v4102, v4153)
    t6 = (v4496 >> 0x21)
    t7 = (0x8 + v4327)
    t8 = (v4505 & v4041)
    t9 = zext<?>(v4522)
   t10 = (v4507 - v4541)
   t11 = (v4557 + v4549)
   t12 = (v4523 << 0x21)
   t13 = (v4559 + v4567)
   t14 = (v6080 ^ v6076)
   t15 = (v6082 * v6076)
   t16 = (v6093 >> 0x3c)
   t17 = (v6102 >> 0x20)
   t18 = (v6104 >> (zext<64>(extract<7:0>(v6095)) & 0x3f))
   t19 = (v6111 ^ v6089)
   t20 = (v6136 * v6076)
   t21 = (v6149 ^ v6147)
   t22 = (v6151 * v6147)
   t23 = (v6162 >> 0x3c)
   t24 = (v6171 >> 0x20)
   t25 = (v6173 >> (zext<64>(extract<7:0>(v6164)) & 0x3f))
   t26 = (v6180 ^ v6158)
   t27 = (v6187 * v6147)
   t28 = (v6143 ^ v6194)
   t29 = (v6207 ^ v6205)
   t30 = (v6211 * v6205)
   t31 = (v6222 >> 0x3c)
   t32 = (v6231 >> 0x20)
   t33 = (v6233 >> (zext<64>(extract<7:0>(v6224)) & 0x3f))
   t34 = (v6247 ^ v6198)
   t35 = (v6240 ^ v6218)
   t36 = (v6256 * v6205)
   t37 = (v6263 ^ v6194)
   t38 = (v6274 ^ v6267)
   t39 = (v6276 | v6249)
   t40 = (v6292 ^ v6290)
   t41 = (v6294 * v6290)
   t42 = (v6305 >> 0x3c)
   t43 = (v6314 >> 0x20)
   t44 = (v6316 >> (zext<64>(extract<7:0>(v6307)) & 0x3f))
   t45 = (v6323 ^ v6301)
   t46 = (v6330 * v6290)
   t47 = (v6337 ^ v6194)
   t48 = (v6348 ^ v6341)
   t49 = (v6350 | v6283)
   t50 = concat(0x0, ((v6426 == 1) ? 0x1 : 0x0))
   t51 = (v6438 ^ v6436)
   t52 = (v6440 * v6436)
   t53 = (v6451 >> 0x3c)
   t54 = (v6460 >> 0x20)
   t55 = (v6462 >> (zext<64>(extract<7:0>(v6453)) & 0x3f))
   t56 = (v6469 ^ v6447)
   t57 = (v6494 * v6436)
   t58 = (v6501 ^ v6194)
   t59 = (v6541 + v6533)
   t60 = -(v7614)
   t61 = (v7670 * v7614)
   t62 = (v7672 - v7644)
   t63 = (v7688 + v7614)
   t64 = -(v7688)
   t65 = (v7706 - v7614)
   t66 = (v7708 + v7716)
   t67 = concat(extract<63:8>(v7732), 0x1)
   t68 = concat(0x37038c880b5064, ((v6426 == 0) ? 0x1 : 0x0))
   t69 = concat(0x37038c880b5064, (((v6426 == 0) ? 0x1 : 0x0) | 0x1))
   t70 = concat(0x37038c880b5064, ((((v6426 == 0) ? 0x1 : 0x0) | 0x1) & 0x67))
   t71 = zext<?>(v7841)
   t72 = (v7858 * v7851)
   t73 = (v7860 + v3061)
   t74 = concat(extract<63:8>(v7864), 0x1)
   t75 = (v7928 - v7716)
   t76 = (v7964 + v7930)
   t77 = (v8080 - v8082)
   t78 = (v8092 + v8082)
   t79 = (v7851 * v3567)
   t80 = (v8249 + v8253)
   t81 = zext<?>(v8288)
   t82 = (v8289 - v8280)
   t83 = (v8309 - v8311)
   t84 = (v8321 + v8311)
   t85 = (v8335 - v8301)
   t86 = (v8397 - v8399)
   t87 = (v8413 - v8399)
   t88 = (v8490 - v8492)
   t89 = (v8502 + v8492)
   t90 = (v8525 - v8527)
   t91 = (v8537 + v8527)
   t92 = (v8560 * v3586)
   t93 = (v8573 + v5505)
   t94 = (v8575 - v8569)
   t95 = (v8569 + v8253)
   t96 = (v8624 - v8622)
   t97 = (v8634 + v8626)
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
  t182 = extract<63:56>(v3101)
  t183 = extract<55:48>(v3101)
  t184 = extract<47:40>(v3101)
  t185 = extract<39:32>(v3101)
  t186 = extract<31:24>(v3101)
  t187 = extract<23:16>(v3101)
  t188 = extract<15:8>(v3101)
  t189 = extract<63:56>(v3127)
  t190 = extract<55:48>(v3127)
  t191 = extract<47:40>(v3127)
  t192 = extract<39:32>(v3127)
  t193 = extract<31:24>(v3127)
  t194 = extract<23:16>(v3127)
  t195 = extract<15:8>(v3127)
  t196 = extract<63:56>(v3140)
  t197 = extract<55:48>(v3140)
  t198 = extract<47:40>(v3140)
  t199 = extract<39:32>(v3140)
  t200 = extract<31:24>(v3140)
  t201 = extract<23:16>(v3140)
  t202 = extract<15:8>(v3140)
  t203 = extract<63:56>(v3205)
  t204 = extract<55:48>(v3205)
  t205 = extract<47:40>(v3205)
  t206 = extract<39:32>(v3205)
  t207 = extract<31:24>(v3205)
  t208 = extract<23:16>(v3205)
  t209 = extract<15:8>(v3205)
  t210 = extract<63:56>(v3218)
  t211 = extract<55:48>(v3218)
  t212 = extract<47:40>(v3218)
  t213 = extract<39:32>(v3218)
  t214 = extract<31:24>(v3218)
  t215 = extract<23:16>(v3218)
  t216 = extract<15:8>(v3218)
  t217 = extract<63:56>(v3231)
  t218 = extract<55:48>(v3231)
  t219 = extract<47:40>(v3231)
  t220 = extract<39:32>(v3231)
  t221 = extract<31:24>(v3231)
  t222 = extract<23:16>(v3231)
  t223 = extract<15:8>(v3231)
  t224 = extract<63:56>(v3244)
  t225 = extract<55:48>(v3244)
  t226 = extract<47:40>(v3244)
  t227 = extract<39:32>(v3244)
  t228 = extract<31:24>(v3244)
  t229 = extract<23:16>(v3244)
  t230 = extract<15:8>(v3244)
  t231 = extract<63:56>(v3548)
  t232 = extract<55:48>(v3548)
  t233 = extract<47:40>(v3548)
  t234 = extract<39:32>(v3548)
  t235 = extract<31:24>(v3548)
  t236 = extract<23:16>(v3548)
  t237 = extract<15:8>(v3548)
  t238 = extract<63:56>(v3567)
  t239 = extract<55:48>(v3567)
  t240 = extract<47:40>(v3567)
  t241 = extract<39:32>(v3567)
  t242 = extract<31:24>(v3567)
  t243 = extract<23:16>(v3567)
  t244 = extract<15:8>(v3567)
  t245 = extract<63:56>(v3586)
  t246 = extract<55:48>(v3586)
  t247 = extract<47:40>(v3586)
  t248 = extract<39:32>(v3586)
  t249 = extract<31:24>(v3586)
  t250 = extract<23:16>(v3586)
  t251 = extract<15:8>(v3586)
  t252 = extract<63:56>(v4093)
  t253 = extract<55:48>(v4093)
  t254 = extract<47:40>(v4093)
  t255 = extract<39:32>(v4093)
  t256 = extract<31:24>(v4093)
  t257 = extract<23:16>(v4093)
  t258 = extract<15:8>(v4093)
  t259 = (v4507 - 0x8)
  t260 = (extract<31:0>(v4498) + zext<?>(v4516))
  t261 = ((v6426 == 0) ? 0x1 : 0x0)
  t262 = extract<63:56>(v6505)
  t263 = extract<55:48>(v6505)
  t264 = extract<47:40>(v6505)
  t265 = extract<39:32>(v6505)
  t266 = extract<31:24>(v6505)
  t267 = extract<23:16>(v6505)
  t268 = extract<15:8>(v6505)
  t269 = extract<63:56>(v7763)
  t270 = extract<55:48>(v7763)
  t271 = extract<47:40>(v7763)
  t272 = extract<39:32>(v7763)
  t273 = extract<31:24>(v7763)
  t274 = extract<23:16>(v7763)
  t275 = extract<15:8>(v7763)
  t276 = ((((v6426 == 0) ? 0x1 : 0x0) | 0x1) & 0x67)
  t277 = zext<?>(v7840)
  t278 = extract<63:56>(v7864)
  t279 = extract<55:48>(v7864)
  t280 = extract<47:40>(v7864)
  t281 = extract<39:32>(v7864)
  t282 = extract<31:24>(v7864)
  t283 = extract<23:16>(v7864)
  t284 = extract<15:8>(v7864)
  t285 = extract<63:56>(v7968)
  t286 = extract<55:48>(v7968)
  t287 = extract<47:40>(v7968)
  t288 = extract<39:32>(v7968)
  t289 = extract<31:24>(v7968)
  t290 = extract<23:16>(v7968)
  t291 = extract<15:8>(v7968)
  t292 = extract<63:56>(v8096)
  t293 = extract<55:48>(v8096)
  t294 = extract<47:40>(v8096)
  t295 = extract<39:32>(v8096)
  t296 = extract<31:24>(v8096)
  t297 = extract<23:16>(v8096)
  t298 = extract<15:8>(v8096)
  t299 = extract<63:56>(v8255)
  t300 = extract<55:48>(v8255)
  t301 = extract<47:40>(v8255)
  t302 = extract<39:32>(v8255)
  t303 = extract<31:24>(v8255)
  t304 = extract<23:16>(v8255)
  t305 = extract<15:8>(v8255)
  t306 = (extract<31:0>(v3101) * 0x490a8801)
  t307 = extract<63:56>(v8333)
  t308 = extract<55:48>(v8333)
  t309 = extract<47:40>(v8333)
  t310 = extract<39:32>(v8333)
  t311 = extract<31:24>(v8333)
  t312 = extract<23:16>(v8333)
  t313 = extract<15:8>(v8333)
  t314 = extract<63:56>(v8471)
  t315 = extract<55:48>(v8471)
  t316 = extract<47:40>(v8471)
  t317 = extract<39:32>(v8471)
  t318 = extract<31:24>(v8471)
  t319 = extract<23:16>(v8471)
  t320 = extract<15:8>(v8471)
  t321 = extract<63:56>(v8506)
  t322 = extract<55:48>(v8506)
  t323 = extract<47:40>(v8506)
  t324 = extract<39:32>(v8506)
  t325 = extract<31:24>(v8506)
  t326 = extract<23:16>(v8506)
  t327 = extract<15:8>(v8506)
  t328 = extract<63:56>(v8541)
  t329 = extract<55:48>(v8541)
  t330 = extract<47:40>(v8541)
  t331 = extract<39:32>(v8541)
  t332 = extract<31:24>(v8541)
  t333 = extract<23:16>(v8541)
  t334 = extract<15:8>(v8541)
  t335 = extract<63:56>(v8603)
  t336 = extract<55:48>(v8603)
  t337 = extract<47:40>(v8603)
  t338 = extract<39:32>(v8603)
  t339 = extract<31:24>(v8603)
  t340 = extract<23:16>(v8603)
  t341 = extract<15:8>(v8603)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417cc708: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140dabdd5: mov rbp, rsp
    rbp = v2770;

    // 0x140dabddf: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140dabde7: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140dabe2a: mov rdx, r10
    rdx = v2792;

    // 0x140dabe55: setb bl
    rbx = t1;

    // 0x140dabe7d: sub rcx, r8
    rcx = v2938;

    // 0x140dabe91: mov rdx, rax
    rdx = v2927;

    // 0x140dabe94: add rsi, r8
    rsi = v2890;

    // 0x140dabed5: lea r9, [rsi + rbp]
    r9 = v2782;

    // 0x140dabeff: add r8, rax
    r8 = v3061;

    // 0x140dabf02: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140dabf0d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140dabf22: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140dabf2e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140dabf3a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140dabf67: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140dabf73: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140dabf82: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140dabf91: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140dabfa0: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140dabfaf: mov r13, qword ptr [r12 + 0x30]
    r13 = v2050;

    // 0x140dabfb4: mov r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x140dabfbc: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140dabfd5: mov rsi, r11
    rsi = v2849;

    // 0x140dabfd8: mov r11, r10
    r11 = v2792;

    // 0x140dabfde: mov r8, rsi
    r8 = v3287;

    // 0x140dabff5: or bl, r15b
    rbx = t1;

    // 0x140dabffc: imul r10, r8
    r10 = v3318;

    // 0x140dac034: mov r9, rsi
    r9 = v3287;

    // 0x140dac047: imul r10, r8
    r10 = v3401;

    // 0x140dac05b: mov rcx, qword ptr [r9 + rcx]
    rcx = v3080;

    // 0x140dac073: mov r9, rsi
    r9 = v3287;

    // 0x140dac086: imul r10, r8
    r10 = v3465;

    // 0x140dac09a: mov rcx, qword ptr [r8 + rcx]
    rcx = v3080;

    // 0x140dac0b2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2853;

    // 0x140dac0cd: add r13, rbx
    r13 = t2;

    // 0x140dac0d7: add r14, rbx
    r14 = t3;

    // 0x140dac0e1: add rax, rbx
    rax = t4;

    // 0x140dac0eb: mov r14, rdx
    r14 = v2968;

    // 0x140dac0fc: mov rax, qword ptr [rbp - 0x50]
    rax = v3114;

    // 0x140dac100: mov r10, rax
    r10 = v3613;

    // 0x140dac106: mov r9, rax
    r9 = v3613;

    // 0x140dac133: mov rbx, rax
    rbx = v3676;

    // 0x140dac136: sub rbx, r11
    rbx = v3695;

    // 0x140dac139: add r11, r8
    r11 = v3674;

    // 0x140dac13c: mov rdx, r15
    rdx = v2995;

    // 0x140dac143: mov r15, qword ptr [rbx + r11]
    r15 = v3080;

    // 0x140dac16c: mov rsi, r14
    rsi = v3605;

    // 0x140dac16f: add rbx, r8
    rbx = v3674;

    // 0x140dac172: mov r11, r15
    r11 = v3719;

    // 0x140dac19b: mov rax, qword ptr [r14 + rbx]
    rax = v3080;

    // 0x140dac19f: mov r14, rax
    r14 = v3841;

    // 0x140dac1a2: mov r15, rcx
    r15 = v3611;

    // 0x140dac1bc: mov rbx, rax
    rbx = v3841;

    // 0x140dac1bf: mov rcx, rax
    rcx = v3841;

    // 0x140dac1c9: mov r13, r12
    r13 = v3886;

    // 0x140dac269: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3218;

    // 0x140dac282: mov r14, rdx
    r14 = v3713;

    // 0x140dac29c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2853;

    // 0x140dac2b4: mov r15, qword ptr [rbp - 0x50]
    r15 = v3114;

    // 0x140dac2b8: mov rax, r15
    rax = v4189;

    // 0x140dac2be: sub rax, r11
    rax = v4193;

    // 0x140dac2c1: add r11, r8
    r11 = v3674;

    // 0x140dac2c8: mov rax, qword ptr [rax + r11]
    rax = t5;

    // 0x140dac30c: sub rax, r11
    rax = v4305;

    // 0x140dac30f: lea r9, [r11 + r8]
    r9 = v3674;

    // 0x140dac317: mov rcx, qword ptr [rax + r9]
    rcx = t5;

    // 0x140dac343: add r8, rdx
    r8 = v3674;

    // 0x140dac346: mov r10, qword ptr [rbp - 0x10]
    r10 = v3676;

    // 0x140dac34a: sub r10, rdx
    r10 = v4379;

    // 0x140dac377: mov r11, qword ptr [rbp - 0x20]
    r11 = v2827;

    // 0x140dac37f: add rdx, rax
    rdx = v4391;

    // 0x140dac3af: mov rax, rcx
    rax = v4327;

    // 0x140dac3b2: shr rax, 0x21
    rax = t6;

    // 0x140dac3b6: lea r10, [rcx + 8]
    r10 = t7;

    // 0x140dac3ba: and r10, r12
    r10 = t8;

    // 0x140dac3c1: adc eax, 0
    rax = t9;

    // 0x140dac3c4: mov r15, qword ptr [rbp - 0x40]
    r15 = v3285;

    // 0x140dac3cb: add rdx, r9
    rdx = v4533;

    // 0x140dac3ce: sub r10, rdx
    r10 = t10;

    // 0x140dac3db: add r9, r10
    r9 = t11;

    // 0x140dac3de: shl rax, 0x21
    rax = t12;

    // 0x140dac3e2: add r9, rax
    r9 = t13;

    // 0x140dac3ed: add r9, rdx
    r9 = v4541;

    // 0x140dac422: add rcx, rax
    rcx = v4607;

    // 0x140dac425: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3287;

    // 0x140dac44d: sub rdx, rax
    rdx = v4697;

    // 0x140dac460: add rcx, rax
    rcx = v4723;

    // 0x140dac467: add rcx, rsi
    rcx = v4731;

    // 0x140dac473: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3192;

    // 0x140dac477: mov r14, rdi
    r14 = v4764;

    // 0x140dac47d: mov r12, rdi
    r12 = v4764;

    // 0x140dac48e: mov r11, rbx
    r11 = v4791;

    // 0x140dac49c: add r11, rsi
    r11 = v4804;

    // 0x140dac4a6: mov rdx, r15
    rdx = v4816;

    // 0x140dac4ad: add rdx, r11
    rdx = v4808;

    // 0x140dac4ca: add r10, rdx
    r10 = v4853;

    // 0x140dac4d7: add r13, r13
    r13 = v4865;

    // 0x140dac4da: mov rdx, r10
    rdx = v4855;

    // 0x140dac4dd: sub r10, r13
    r10 = v4855;

    // 0x140dac4fc: mov r14, rdi
    r14 = v4764;

    // 0x140dac51d: mov rbx, rdx
    rbx = v4959;

    // 0x140dac524: mov r13, rax
    r13 = v4846;

    // 0x140dac56e: mov rsi, rdi
    rsi = v4764;

    // 0x140dac57f: mov rax, rsi
    rax = v5110;

    // 0x140dac585: mov rcx, rax
    rcx = v5121;

    // 0x140dac5b6: add rax, rcx
    rax = v5126;

    // 0x140dac5e9: mov rcx, rax
    rcx = v5188;

    // 0x140dac5f5: mov r14, rax
    r14 = v5188;

    // 0x140dac62b: mov r11, rax
    r11 = v5188;

    // 0x140dac66b: mov rax, qword ptr [rbp - 0x10]
    rax = v4466;

    // 0x140dac66f: mov rax, qword ptr [rax + r8]
    rax = t5;

    // 0x140dac6ba: mov r15, qword ptr [rbp - 0x20]
    r15 = v2827;

    // 0x140dac6c2: mov rsi, rcx
    rsi = v5520;

    // 0x140dac6c8: sub rsi, rax
    rsi = v5619;

    // 0x140dac6cb: add rax, r13
    rax = v5128;

    // 0x140dac6d8: mov r9, qword ptr [rbp - 0x50]
    r9 = v3114;

    // 0x140dac6dc: mov r8, r9
    r8 = v5645;

    // 0x140dac6e6: mov rcx, r8
    rcx = v5656;

    // 0x140dac6ed: mov rdx, r8
    rdx = v5656;

    // 0x140dac6fc: add rsi, rax
    rsi = v5635;

    // 0x140dac710: mov rdi, r9
    rdi = v5645;

    // 0x140dac713: mov rbx, r9
    rbx = v5645;

    // 0x140dac71d: mov rcx, rdi
    rcx = v5721;

    // 0x140dac724: mov r11, rdi
    r11 = v5721;

    // 0x140dac73f: mov rcx, r9
    rcx = v5759;

    // 0x140dac746: mov r10, r9
    r10 = v5759;

    // 0x140dac79b: mov r9, rbx
    r9 = v5712;

    // 0x140dac7a5: mov rcx, r9
    rcx = v5885;

    // 0x140dac7ac: mov r10, r9
    r10 = v5885;

    // 0x140dac7ed: mov r9, rbx
    r9 = v5712;

    // 0x140dac7f7: mov rcx, r9
    rcx = v5988;

    // 0x140dac7fe: mov r10, r9
    r10 = v5988;

    // 0x140dac832: mov r11, rdx
    r11 = v6072;

    // 0x140dac83f: mov r10, qword ptr [rbp - 0x78]
    r10 = v3140;

    // 0x140dac843: mov r9, r10
    r9 = v6078;

    // 0x140dac846: xor r9, rdx
    r9 = t14;

    // 0x140dac849: imul r9, rdx
    r9 = t15;

    // 0x140dac84d: mov rcx, r9
    rcx = v6089;

    // 0x140dac850: shr rcx, 0x3c
    rcx = t16;

    // 0x140dac854: mov r8, r9
    r8 = v6089;

    // 0x140dac857: shr r8, 0x20
    r8 = t17;

    // 0x140dac85b: shr r8, cl
    r8 = t18;

    // 0x140dac868: xor r8, r9
    r8 = t19;

    // 0x140dac86b: imul r8, rdx
    r8 = t20;

    // 0x140dac879: mov r9, r10
    r9 = v6078;

    // 0x140dac87c: xor r9, rdi
    r9 = t21;

    // 0x140dac87f: imul r9, rdi
    r9 = t22;

    // 0x140dac883: mov rcx, r9
    rcx = v6158;

    // 0x140dac886: shr rcx, 0x3c
    rcx = t23;

    // 0x140dac88a: mov rdx, r9
    rdx = v6158;

    // 0x140dac88d: shr rdx, 0x20
    rdx = t24;

    // 0x140dac891: shr rdx, cl
    rdx = t25;

    // 0x140dac894: xor rdx, r9
    rdx = t26;

    // 0x140dac897: imul rdx, rdi
    rdx = t27;

    // 0x140dac89b: xor r8, rdx
    r8 = t28;

    // 0x140dac8a8: mov r9, r10
    r9 = v6078;

    // 0x140dac8ab: mov rbx, r10
    rbx = v6078;

    // 0x140dac8ae: xor r9, rdi
    r9 = t29;

    // 0x140dac8b1: imul r9, rdi
    r9 = t30;

    // 0x140dac8b5: mov rcx, r9
    rcx = v6218;

    // 0x140dac8b8: shr rcx, 0x3c
    rcx = t31;

    // 0x140dac8bc: mov r10, r9
    r10 = v6218;

    // 0x140dac8bf: shr r10, 0x20
    r10 = t32;

    // 0x140dac8c3: shr r10, cl
    r10 = t33;

    // 0x140dac8d0: xor rcx, r8
    rcx = t34;

    // 0x140dac8d3: xor r10, r9
    r10 = t35;

    // 0x140dac8d6: imul r10, rdi
    r10 = t36;

    // 0x140dac8da: xor r10, rdx
    r10 = t37;

    // 0x140dac8e7: xor r8, r10
    r8 = t38;

    // 0x140dac8ea: or r8, rcx
    r8 = t39;

    // 0x140dac8f7: mov r9, rbx
    r9 = v6209;

    // 0x140dac8fa: xor r9, rdi
    r9 = t40;

    // 0x140dac8fd: imul r9, rdi
    r9 = t41;

    // 0x140dac901: mov rcx, r9
    rcx = v6301;

    // 0x140dac904: shr rcx, 0x3c
    rcx = t42;

    // 0x140dac908: mov r10, r9
    r10 = v6301;

    // 0x140dac90b: shr r10, 0x20
    r10 = t43;

    // 0x140dac90f: shr r10, cl
    r10 = t44;

    // 0x140dac912: xor r10, r9
    r10 = t45;

    // 0x140dac915: imul r10, rdi
    r10 = t46;

    // 0x140dac919: xor r10, rdx
    r10 = t47;

    // 0x140dac926: xor rcx, r10
    rcx = t48;

    // 0x140dac92d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2794;

    // 0x140dac93f: mov r14, rdi
    r14 = v6361;

    // 0x140dac942: mov r10, r15
    r10 = v5611;

    // 0x140dac956: sub rdi, rax
    rdi = v6400;

    // 0x140dac960: or rcx, r8
    rcx = t49;

    // 0x140dac963: sete r9b
    r9 = t50;

    // 0x140dac967: mov r11, r9
    r11 = v6428;

    // 0x140dac978: mov r9, rbx
    r9 = v6209;

    // 0x140dac97b: xor r9, r8
    r9 = t51;

    // 0x140dac97e: imul r9, r8
    r9 = t52;

    // 0x140dac982: mov rcx, r9
    rcx = v6447;

    // 0x140dac985: shr rcx, 0x3c
    rcx = t53;

    // 0x140dac989: mov rbx, r9
    rbx = v6447;

    // 0x140dac98c: shr rbx, 0x20
    rbx = t54;

    // 0x140dac990: shr rbx, cl
    rbx = t55;

    // 0x140dac99a: xor rbx, r9
    rbx = t56;

    // 0x140dac99d: imul rbx, r8
    rbx = t57;

    // 0x140dac9a1: xor rbx, rdx
    rbx = t58;

    // 0x140dac9ab: add rdi, rax
    rdi = v6357;

    // 0x140dac9ae: mov rax, rbx
    rax = v6505;

    // 0x140dac9b1: sub rax, rdi
    rax = v6531;

    // 0x140dac9be: add r8, rax
    r8 = t59;

    // 0x140dac9c5: add r8, rdi
    r8 = v6523;

    // 0x140dac9d2: mov r11, qword ptr [rbp - 0x80]
    r11 = v3719;

    // 0x140dac9d6: mov rdi, r11
    rdi = v6565;

    // 0x140dac9e0: mov rcx, rdi
    rcx = v6576;

    // 0x140dac9e7: mov rdx, rdi
    rdx = v6576;

    // 0x140dac9fb: mov r10, r11
    r10 = v6565;

    // 0x140dac9fe: mov r15, r11
    r15 = v6565;

    // 0x140daca08: mov rcx, r10
    rcx = v6618;

    // 0x140daca0f: mov rbx, r10
    rbx = v6618;

    // 0x140daca2a: mov r11, qword ptr [rbp - 0x38]
    r11 = v3763;

    // 0x140daca31: mov rax, r8
    rax = v6555;

    // 0x140daca41: sub r12, r8
    r12 = v6690;

    // 0x140daca70: mov rdi, r15
    rdi = v6609;

    // 0x140daca73: mov rbx, r15
    rbx = v6609;

    // 0x140daca7d: mov rcx, rbx
    rcx = v6750;

    // 0x140daca84: mov r15, rbx
    r15 = v6750;

    // 0x140dacabd: mov rbx, rdi
    rbx = v6739;

    // 0x140dacac0: mov r11, rdi
    r11 = v6739;

    // 0x140dacaca: mov rcx, rbx
    rcx = v6839;

    // 0x140dacad1: mov r15, rbx
    r15 = v6839;

    // 0x140dacb06: mov rbx, r11
    rbx = v6830;

    // 0x140dacb10: mov rcx, rbx
    rcx = v6920;

    // 0x140dacb17: mov r11, rbx
    r11 = v6920;

    // 0x140dacb1e: shr r11, cl
    r11 = v6935;

    // 0x140dacb3c: mov rcx, rax
    rcx = v6682;

    // 0x140dacb3f: sub rcx, r12
    rcx = v6998;

    // 0x140dacb4f: add r15, rcx
    r15 = v7010;

    // 0x140dacb56: sub rax, r12
    rax = v6682;

    // 0x140dacb59: sub rax, r15
    rax = v7030;

    // 0x140dacb66: mov r14, qword ptr [rbp - 0x18]
    r14 = v3192;

    // 0x140dacb6a: mov r9, r14
    r9 = v7048;

    // 0x140dacb6d: xor r9, rdx
    r9 = v7046;

    // 0x140dacb74: mov rcx, r9
    rcx = v7059;

    // 0x140dacb7b: mov r13, r9
    r13 = v7059;

    // 0x140dacb82: shr r13, cl
    r13 = v7074;

    // 0x140dacb8f: add r11, rax
    r11 = v7088;

    // 0x140dacba3: mov rdx, r14
    rdx = v7048;

    // 0x140dacba6: xor rdx, rax
    rdx = v7109;

    // 0x140dacbad: mov rcx, rdx
    rcx = v7120;

    // 0x140dacbb4: mov r9, rdx
    r9 = v7120;

    // 0x140dacbc5: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x140dacbc9: mov r10, qword ptr [rbp - 0x68]
    r10 = v4133;

    // 0x140dacc02: mov rdx, r14
    rdx = v7048;

    // 0x140dacc05: xor rdx, rax
    rdx = v7225;

    // 0x140dacc0c: mov rcx, rdx
    rcx = v7236;

    // 0x140dacc13: mov r9, rdx
    r9 = v7236;

    // 0x140dacc27: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4743;

    // 0x140dacc56: mov rdx, r14
    rdx = v7048;

    // 0x140dacc59: xor rdx, rax
    rdx = v7314;

    // 0x140dacc60: mov rcx, rdx
    rcx = v7325;

    // 0x140dacc67: mov rsi, rdx
    rsi = v7325;

    // 0x140dacca1: xor r14, r9
    r14 = v7414;

    // 0x140dacca8: mov rcx, r14
    rcx = v7423;

    // 0x140daccaf: mov r10, r14
    r10 = v7423;

    // 0x140daccc3: mov rcx, r10
    rcx = v7463;

    // 0x140daccc6: sub rcx, r8
    rcx = v7470;

    // 0x140daccc9: sub rcx, r12
    rcx = v7472;

    // 0x140dacccc: sub rcx, r11
    rcx = v7480;

    // 0x140dacccf: sub rcx, r15
    rcx = v7488;

    // 0x140daccdf: add r8, qword ptr [rbp - 0xa8]
    r8 = v3088;

    // 0x140dacce6: add r8, r12
    r8 = v7514;

    // 0x140dacce9: add r8, r15
    r8 = v7522;

    // 0x140daccec: add r8, r11
    r8 = v7530;

    // 0x140dacd05: mov r14, rax
    r14 = v7558;

    // 0x140dacd08: add rcx, r9
    rcx = v7548;

    // 0x140dacd0b: mov rbx, rcx
    rbx = v7571;

    // 0x140dacd12: mov rax, qword ptr [rbp - 0xe8]
    rax = v5861;

    // 0x140dacd20: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6059;

    // 0x140dacd2a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5520;

    // 0x140dacd2e: mov rax, rsi
    rax = v7610;

    // 0x140dacd31: mov r9, qword ptr [rbp - 0x88]
    r9 = v3101;

    // 0x140dacd38: sub rax, r9
    rax = t60;

    // 0x140dacd3b: mov r15, qword ptr [rbp - 0x20]
    r15 = v6476;

    // 0x140dacd3f: or r15, qword ptr [rbp - 0x28]
    r15 = v6382;

    // 0x140dacd43: or rcx, r15
    rcx = v7603;

    // 0x140dacd46: imul rcx, rax
    rcx = v7616;

    // 0x140dacd4a: mov rdx, rcx
    rdx = v7640;

    // 0x140dacd4d: mov r8, qword ptr [rbp - 0x30]
    r8 = v6951;

    // 0x140dacd51: mov rcx, r8
    rcx = v7646;

    // 0x140dacd54: mov r11, qword ptr [rbp - 0xd0]
    r11 = v6700;

    // 0x140dacd5b: or rcx, r11
    rcx = v7650;

    // 0x140dacd6c: imul rax, r9
    rax = t61;

    // 0x140dacd70: sub rax, rdx
    rax = t62;

    // 0x140dacd77: add rax, rdx
    rax = v7644;

    // 0x140dacd7a: lea rcx, [rax + r9]
    rcx = t63;

    // 0x140dacd7e: neg rax
    rax = t64;

    // 0x140dacd81: mov rdi, rax
    rdi = v7698;

    // 0x140dacd84: sub rdi, r9
    rdi = t65;

    // 0x140dacd87: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4221;

    // 0x140dacd8e: add rdi, rdx
    rdi = t66;

    // 0x140dacd91: mov r9, qword ptr [rbp - 0x38]
    r9 = v7171;

    // 0x140dacd99: add rcx, rdi
    rcx = v7696;

    // 0x140dacd9c: sub rax, rdi
    rax = v7698;

    // 0x140dacdaa: add rax, rcx
    rax = v7732;

    // 0x140dacdad: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x140dacdc3: mov cl, byte ptr [rbp - 0x60]
    rcx = t67;

    // 0x140dacdc8: mov bl, byte ptr [rbp - 5]
    rbx = t68;

    // 0x140dacdcb: or bl, cl
    rbx = t69;

    // 0x140dacdcd: and bl, al
    rbx = t70;

    // 0x140dacdcf: or r14, r9
    r14 = v7726;

    // 0x140dacdd2: or r11, r14
    r11 = v7824;

    // 0x140dacdd5: mov r13, r14
    r13 = v7824;

    // 0x140dacdd8: movzx r14d, bl
    r14 = t71;

    // 0x140dacddc: or r11, r14
    r11 = v7842;

    // 0x140dacddf: or r11, r8
    r11 = v7844;

    // 0x140dacde2: mov rax, qword ptr [rbp - 0x138]
    rax = v3548;

    // 0x140dacde9: imul rax, r11
    rax = t72;

    // 0x140dacded: add rax, qword ptr [rbp - 0x90]
    rax = t73;

    // 0x140dacdff: mov al, byte ptr [rbp - 7]
    rax = t74;

    // 0x140dace02: mov cl, byte ptr [rbp - 4]
    rcx = t67;

    // 0x140dace05: or cl, al
    rcx = t67;

    // 0x140dace11: mov rax, qword ptr [rbp - 0x50]
    rax = v3114;

    // 0x140dace15: mov rcx, rdx
    rcx = v7716;

    // 0x140dace18: sub rax, rdx
    rax = t75;

    // 0x140dace1f: mov rbx, r9
    rbx = v7940;

    // 0x140dace22: mov rdx, r13
    rdx = v7838;

    // 0x140dace29: or rbx, r13
    rbx = v7942;

    // 0x140dace2c: imul rax, rbx
    rax = v7932;

    // 0x140dace30: add rax, rcx
    rax = t76;

    // 0x140dace38: mov rax, qword ptr [rbp - 0xa0]
    rax = v3127;

    // 0x140dace3f: sub rax, rsi
    rax = v7987;

    // 0x140dace42: mov rdi, rax
    rdi = v7989;

    // 0x140dace49: mov r13, qword ptr [rbp - 0x10]
    r13 = v5505;

    // 0x140dace4d: sub r13, rsi
    r13 = v8003;

    // 0x140dace50: sub r13, rdi
    r13 = v8005;

    // 0x140dace53: sub rax, rdi
    rax = v7989;

    // 0x140dace56: add rdi, rsi
    rdi = v7610;

    // 0x140dace5e: add rdi, r13
    rdi = v8037;

    // 0x140dace61: sub rax, r13
    rax = v8021;

    // 0x140dace68: add rax, rdi
    rax = v8041;

    // 0x140dace70: mov rax, qword ptr [rbp - 0x78]
    rax = v3140;

    // 0x140dace74: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3841;

    // 0x140dace7b: sub rax, rcx
    rax = t77;

    // 0x140dace7e: imul rax, rbx
    rax = v8084;

    // 0x140dace82: add rax, rcx
    rax = t78;

    // 0x140dace8f: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3179;

    // 0x140dace9e: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3166;

    // 0x140daceb6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4133;

    // 0x140dacebf: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7212;

    // 0x140dacecf: or r9, rcx
    r9 = v7940;

    // 0x140daced2: mov rax, r9
    rax = v8186;

    // 0x140daced5: mul rdi
    rax = v8110;

    // 0x140daced8: imul rsi, r9
    rsi = v8122;

    // 0x140dacedc: or rdx, rsi
    rdx = v8200;

    // 0x140dacef5: imul r11, qword ptr [rbp - 0x140]
    r11 = t79;

    // 0x140dacefd: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3061;

    // 0x140dacf04: add r11, rdx
    r11 = t80;

    // 0x140dacf0f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5592;

    // 0x140dacf1a: add rcx, qword ptr [rbp - 0x100]
    rcx = v5128;

    // 0x140dacf21: imul eax, dword ptr [rbp - 0x88], 0x490a8801
    rax = t81;

    // 0x140dacf2b: sub rax, rcx
    rax = t82;

    // 0x140dacf2e: mov rsi, rcx
    rsi = v8280;

    // 0x140dacf31: mov r8, qword ptr [rbp - 0x18]
    r8 = v7652;

    // 0x140dacf39: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3205;

    // 0x140dacf40: mov r9, qword ptr [rbp - 0x120]
    r9 = v4327;

    // 0x140dacf47: sub rcx, r9
    rcx = t83;

    // 0x140dacf4a: imul rcx, rbx
    rcx = v8313;

    // 0x140dacf4e: add rcx, r9
    rcx = t84;

    // 0x140dacf51: mov rdi, rcx
    rdi = v8325;

    // 0x140dacf54: mov rcx, r9
    rcx = v8311;

    // 0x140dacf57: sub rcx, rsi
    rcx = t85;

    // 0x140dacf5a: add rsi, rax
    rsi = v8301;

    // 0x140dacf5d: sub rcx, rax
    rcx = v8337;

    // 0x140dacf60: mov r9, qword ptr [rbp - 0x60]
    r9 = v7838;

    // 0x140dacf68: add rcx, rsi
    rcx = v8345;

    // 0x140dacf7b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3218;

    // 0x140dacf82: mov rax, qword ptr [rbp - 0xa0]
    rax = v3127;

    // 0x140dacf89: sub rcx, rax
    rcx = t86;

    // 0x140dacf90: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3495;

    // 0x140dacf97: sub rdi, rax
    rdi = t87;

    // 0x140dacf9a: add rax, r15
    rax = v8399;

    // 0x140dacf9d: sub rdi, r15
    rdi = v8415;

    // 0x140dacfa0: sub rcx, r15
    rcx = v8401;

    // 0x140dacfa7: add rax, rdi
    rax = v8423;

    // 0x140dacfaa: sub rcx, rdi
    rcx = v8439;

    // 0x140dacfb1: add rcx, rax
    rcx = v8451;

    // 0x140dacfbc: mov rax, qword ptr [rbp - 0x180]
    rax = v3231;

    // 0x140dacfc3: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3431;

    // 0x140dacfca: sub rax, rcx
    rax = t88;

    // 0x140dacfcd: imul rax, rbx
    rax = v8494;

    // 0x140dacfd1: add rax, rcx
    rax = t89;

    // 0x140dacfdc: mov rax, qword ptr [rbp - 0x188]
    rax = v3244;

    // 0x140dacfe3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3719;

    // 0x140dacfe7: sub rax, rcx
    rax = t90;

    // 0x140dacfea: imul rax, rbx
    rax = v8529;

    // 0x140dacfee: add rax, rcx
    rax = t91;

    // 0x140dacff9: or r14, r8
    r14 = v7842;

    // 0x140dacffc: mov rbx, r8
    rbx = v8303;

    // 0x140dacfff: imul r14, qword ptr [rbp - 0x160]
    r14 = t92;

    // 0x140dad007: mov rax, qword ptr [rbp - 0x168]
    rax = v3372;

    // 0x140dad00e: add rax, qword ptr [rbp - 0x10]
    rax = t93;

    // 0x140dad012: sub rax, r14
    rax = t94;

    // 0x140dad019: add r14, rdx
    r14 = t95;

    // 0x140dad01c: add r14, rax
    r14 = v8595;

    // 0x140dad027: mov r8, qword ptr [rbp - 0x110]
    r8 = v5810;

    // 0x140dad02e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6505;

    // 0x140dad035: sub rcx, r8
    rcx = t96;

    // 0x140dad042: add rax, rcx
    rax = t97;

    // 0x140dad045: mov r9, qword ptr [rbp - 0x20]
    r9 = v6476;

    // 0x140dad04d: lea rcx, [r8 + rax]
    rcx = v8622;

    // 0x140dad051: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3088;

    // 0x140dad058: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5520;

    // 0x140dad076: sub r10, rdx
    r10 = v8682;

    // 0x140dad089: add r8, rax
    r8 = v8712;

    // 0x140dad08c: add r8, rdx
    r8 = v8720;

    // 0x140dad09c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7569;

    // 0x140dad0a7: add rax, rcx
    rax = v8738;

    // 0x140dad0eb: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3153;

    // 0x140dad0f2: mov rdx, rdi
    rdx = v8652;

    // 0x140dad105: add rcx, rax
    rcx = v8829;

    // 0x140dad11a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6118;

    // 0x140dad13d: add rcx, rdx
    rcx = v8870;

    // 0x140dad145: sub rdx, rcx
    rdx = v8866;

    // 0x140dad152: add rsi, rdx
    rsi = v8892;

    // 0x140dad159: sub rdx, rsi
    rdx = v8884;

    // 0x140dad166: add rdi, rdx
    rdi = v8914;

    // 0x140dad16d: sub rdx, rdi
    rdx = v8906;

    // 0x140dad17a: add r8, rdx
    r8 = v8936;

    // 0x140dad182: sub rdx, r8
    rdx = v8928;

    // 0x140dad18f: add r9, rdx
    r9 = v8958;

    // 0x140dad196: add rax, r11
    rax = v8815;

    // 0x140dad199: add rax, rcx
    rax = v8972;

    // 0x140dad19c: add rax, rsi
    rax = v8980;

    // 0x140dad19f: add rax, rdi
    rax = v8988;

    // 0x140dad1a2: add rax, r8
    rax = v8996;

    // 0x140dad1a5: add rax, r9
    rax = v9004;

    // 0x140dad1c0: pop rbp
    rbp = v2057;

    // 0x1403f81c9: mov rsp, r12
    rsp = v7771;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7763;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7864;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7968;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8061;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8096;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8255;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8367;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8333;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8471;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8506;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8541;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8603;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f81d9: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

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

    // 0x1404256c9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417cc719: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417cc72a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140dabdd4: push rbp
    *(uint8_t*)0x7fff001fee37 = t154;
    *(uint8_t*)0x7fff001fee36 = t155;
    *(uint8_t*)0x7fff001fee35 = t156;
    *(uint8_t*)0x7fff001fee34 = t157;
    *(uint8_t*)0x7fff001fee33 = t158;
    *(uint8_t*)0x7fff001fee32 = t159;
    *(uint8_t*)0x7fff001fee31 = t160;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140dabdf9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf94d3ac51144a52d;

    // 0x140dabe0c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf94d3ac51144a52e;

    // 0x140dabe12: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2827;

    // 0x140dabe33: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2853;

    // 0x140dabe52: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xabaf9334849ae7df;

    // 0x140dabe58: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x140dabe67: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xabaf9334849ae7e0;

    // 0x140dabea4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa77cf8144aab09d0;

    // 0x140dabef8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc2;
    *(uint8_t*)0x7fff001feda6 = 0xb2;
    *(uint8_t*)0x7fff001feda5 = 0x33;
    *(uint8_t*)0x7fff001feda4 = 0x2;
    *(uint8_t*)0x7fff001feda3 = 0xd;
    *(uint8_t*)0x7fff001feda2 = 0x5d;
    *(uint8_t*)0x7fff001feda1 = 0x64;
    *(uint64_t*)0x7fff001feda0 = v3061;

    // 0x140dabf06: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb8;
    *(uint8_t*)0x7fff001fed8e = 0x51;
    *(uint8_t*)0x7fff001fed8d = 0xc0;
    *(uint8_t*)0x7fff001fed8c = 0x14;
    *(uint8_t*)0x7fff001fed8b = 0x86;
    *(uint8_t*)0x7fff001fed8a = 0xec;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3088;

    // 0x140dabf12: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t182;
    *(uint8_t*)0x7fff001fedae = t183;
    *(uint8_t*)0x7fff001fedad = t184;
    *(uint8_t*)0x7fff001fedac = t185;
    *(uint8_t*)0x7fff001fedab = t186;
    *(uint8_t*)0x7fff001fedaa = t187;
    *(uint8_t*)0x7fff001feda9 = t188;
    *(uint64_t*)0x7fff001feda8 = v3101;

    // 0x140dabf1e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v3114;

    // 0x140dabf27: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t189;
    *(uint8_t*)0x7fff001fed96 = t190;
    *(uint8_t*)0x7fff001fed95 = t191;
    *(uint8_t*)0x7fff001fed94 = t192;
    *(uint8_t*)0x7fff001fed93 = t193;
    *(uint8_t*)0x7fff001fed92 = t194;
    *(uint8_t*)0x7fff001fed91 = t195;
    *(uint64_t*)0x7fff001fed90 = v3127;

    // 0x140dabf36: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t196;
    *(uint8_t*)0x7fff001fedbe = t197;
    *(uint8_t*)0x7fff001fedbd = t198;
    *(uint8_t*)0x7fff001fedbc = t199;
    *(uint8_t*)0x7fff001fedbb = t200;
    *(uint8_t*)0x7fff001fedba = t201;
    *(uint8_t*)0x7fff001fedb9 = t202;
    *(uint64_t*)0x7fff001fedb8 = v3140;

    // 0x140dabf42: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3153;

    // 0x140dabf51: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3166;

    // 0x140dabf60: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3179;

    // 0x140dabf6f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3192;

    // 0x140dabf7b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t203;
    *(uint8_t*)0x7fff001fecbe = t204;
    *(uint8_t*)0x7fff001fecbd = t205;
    *(uint8_t*)0x7fff001fecbc = t206;
    *(uint8_t*)0x7fff001fecbb = t207;
    *(uint8_t*)0x7fff001fecba = t208;
    *(uint8_t*)0x7fff001fecb9 = t209;
    *(uint64_t*)0x7fff001fecb8 = v3205;

    // 0x140dabf8a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t210;
    *(uint8_t*)0x7fff001fed9e = t211;
    *(uint8_t*)0x7fff001fed9d = t212;
    *(uint8_t*)0x7fff001fed9c = t213;
    *(uint8_t*)0x7fff001fed9b = t214;
    *(uint8_t*)0x7fff001fed9a = t215;
    *(uint8_t*)0x7fff001fed99 = t216;
    *(uint64_t*)0x7fff001fed98 = v3218;

    // 0x140dabf99: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t217;
    *(uint8_t*)0x7fff001fecb6 = t218;
    *(uint8_t*)0x7fff001fecb5 = t219;
    *(uint8_t*)0x7fff001fecb4 = t220;
    *(uint8_t*)0x7fff001fecb3 = t221;
    *(uint8_t*)0x7fff001fecb2 = t222;
    *(uint8_t*)0x7fff001fecb1 = t223;
    *(uint64_t*)0x7fff001fecb0 = v3231;

    // 0x140dabfa8: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t224;
    *(uint8_t*)0x7fff001fecae = t225;
    *(uint8_t*)0x7fff001fecad = t226;
    *(uint8_t*)0x7fff001fecac = t227;
    *(uint8_t*)0x7fff001fecab = t228;
    *(uint8_t*)0x7fff001fecaa = t229;
    *(uint8_t*)0x7fff001feca9 = t230;
    *(uint64_t*)0x7fff001feca8 = v3244;

    // 0x140dabfc4: mov qword ptr [rsi + r9], r8
    *(uint64_t*)0x7fff001fec90 = v3080;

    // 0x140dabfe1: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3287;

    // 0x140dac003: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3285;

    // 0x140dac05f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xc2;
    *(uint8_t*)0x7fff001fecc6 = 0xb2;
    *(uint8_t*)0x7fff001fecc5 = 0x33;
    *(uint8_t*)0x7fff001fecc4 = 0x2;
    *(uint8_t*)0x7fff001fecc3 = 0xd;
    *(uint8_t*)0x7fff001fecc2 = 0x5d;
    *(uint8_t*)0x7fff001fecc1 = 0x64;
    *(uint64_t*)0x7fff001fecc0 = v3431;

    // 0x140dac09e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xc2;
    *(uint8_t*)0x7fff001fecde = 0xb2;
    *(uint8_t*)0x7fff001fecdd = 0x33;
    *(uint8_t*)0x7fff001fecdc = 0x2;
    *(uint8_t*)0x7fff001fecdb = 0xd;
    *(uint8_t*)0x7fff001fecda = 0x5d;
    *(uint8_t*)0x7fff001fecd9 = 0x64;
    *(uint64_t*)0x7fff001fecd8 = v3495;

    // 0x140dac0c6: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x3d;
    *(uint8_t*)0x7fff001fecce = 0x4d;
    *(uint8_t*)0x7fff001feccd = 0xcc;
    *(uint8_t*)0x7fff001feccc = 0xfd;
    *(uint8_t*)0x7fff001feccb = 0xf2;
    *(uint8_t*)0x7fff001fecca = 0xa2;
    *(uint8_t*)0x7fff001fecc9 = 0x9b;
    *(uint64_t*)0x7fff001fecc8 = v3372;

    // 0x140dac0d0: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = t231;
    *(uint8_t*)0x7fff001fecfe = t232;
    *(uint8_t*)0x7fff001fecfd = t233;
    *(uint8_t*)0x7fff001fecfc = t234;
    *(uint8_t*)0x7fff001fecfb = t235;
    *(uint8_t*)0x7fff001fecfa = t236;
    *(uint8_t*)0x7fff001fecf9 = t237;
    *(uint64_t*)0x7fff001fecf8 = v3548;

    // 0x140dac0da: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = t238;
    *(uint8_t*)0x7fff001fecf6 = t239;
    *(uint8_t*)0x7fff001fecf5 = t240;
    *(uint8_t*)0x7fff001fecf4 = t241;
    *(uint8_t*)0x7fff001fecf3 = t242;
    *(uint8_t*)0x7fff001fecf2 = t243;
    *(uint8_t*)0x7fff001fecf1 = t244;
    *(uint64_t*)0x7fff001fecf0 = v3567;

    // 0x140dac0e4: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t245;
    *(uint8_t*)0x7fff001fecd6 = t246;
    *(uint8_t*)0x7fff001fecd5 = t247;
    *(uint8_t*)0x7fff001fecd4 = t248;
    *(uint8_t*)0x7fff001fecd3 = t249;
    *(uint8_t*)0x7fff001fecd2 = t250;
    *(uint8_t*)0x7fff001fecd1 = t251;
    *(uint64_t*)0x7fff001fecd0 = v3586;

    // 0x140dac114: cmp rbx, 0x10
    *(bytes<0>*)<sym> = 0x400;

    // 0x140dac12f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3676;

    // 0x140dac147: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0xc2;
    *(uint8_t*)0x7fff001fedb6 = 0xb2;
    *(uint8_t*)0x7fff001fedb5 = 0x33;
    *(uint8_t*)0x7fff001fedb4 = 0x2;
    *(uint8_t*)0x7fff001fedb3 = 0xd;
    *(uint8_t*)0x7fff001fedb2 = 0x5d;
    *(uint8_t*)0x7fff001fedb1 = 0x64;
    *(uint64_t*)0x7fff001fedb0 = v3719;

    // 0x140dac186: cmp r14, r11
    *(bytes<0>*)<sym> = 0xb8;

    // 0x140dac1a8: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x140dac1dd: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xc2;
    *(uint8_t*)0x7fff001fed06 = 0xb2;
    *(uint8_t*)0x7fff001fed05 = 0x33;
    *(uint8_t*)0x7fff001fed04 = 0x2;
    *(uint8_t*)0x7fff001fed03 = 0xd;
    *(uint8_t*)0x7fff001fed02 = 0x5d;
    *(uint8_t*)0x7fff001fed01 = 0x64;
    *(uint64_t*)0x7fff001fed00 = v3841;

    // 0x140dac1e7: cmp r11, r14
    *(bytes<0>*)<sym> = 0xffffffffffffffbb;

    // 0x140dac1f4: cmp r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0xe0d5d649;

    // 0x140dac234: mov qword ptr [r12 + r8], rax
    *(uint64_t*)0x7fff001fec90 = v4008;

    // 0x140dac252: cmp rax, r14
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x140dac270: mov qword ptr [rax + r8], rbx
    *(uint8_t*)0x7fff001fec97 = t252;
    *(uint8_t*)0x7fff001fec96 = t253;
    *(uint8_t*)0x7fff001fec95 = t254;
    *(uint8_t*)0x7fff001fec94 = t255;
    *(uint8_t*)0x7fff001fec93 = t256;
    *(uint8_t*)0x7fff001fec92 = t257;
    *(uint8_t*)0x7fff001fec91 = t258;
    *(uint64_t*)0x7fff001fec90 = v4093;

    // 0x140dac2cc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = v4096;
    *(uint8_t*)0x7fff001fed1e = v4097;
    *(uint8_t*)0x7fff001fed1d = v4098;
    *(uint8_t*)0x7fff001fed1c = v4099;
    *(uint8_t*)0x7fff001fed1b = v4100;
    *(uint8_t*)0x7fff001fed1a = v4101;
    *(uint8_t*)0x7fff001fed19 = v4102;
    *(uint64_t*)0x7fff001fed18 = v4221;

    // 0x140dac2fb: cmp rax, r10
    *(bytes<0>*)<sym> = 0x8;

    // 0x140dac31b: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = v4096;
    *(uint8_t*)0x7fff001fed16 = v4097;
    *(uint8_t*)0x7fff001fed15 = v4098;
    *(uint8_t*)0x7fff001fed14 = v4099;
    *(uint8_t*)0x7fff001fed13 = v4100;
    *(uint8_t*)0x7fff001fed12 = v4101;
    *(uint8_t*)0x7fff001fed11 = v4102;
    *(uint64_t*)0x7fff001fed10 = v4327;

    // 0x140dac3a3: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4466;

    // 0x140dac3ab: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3763;

    // 0x140dac3bd: cmp r10, 8
    *(bytes<0>*)<sym> = t259;

    // 0x140dac3c1: adc eax, 0
    *(bytes<0>*)<sym> = t260;

    // 0x140dac3e5: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4133;

    // 0x140dac40a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x30;
    *(uint8_t*)0x7fff001fedee = 0x13;
    *(uint8_t*)0x7fff001feded = 0xac;
    *(uint8_t*)0x7fff001fedec = 0x75;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0x88;
    *(uint8_t*)0x7fff001fede9 = 0x52;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x140dac46a: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4743;

    // 0x140dac52e: cmp rsi, r11
    *(bytes<0>*)<sym> = v4804;

    // 0x140dac535: cmp rax, r11
    *(bytes<0>*)<sym> = v4846;

    // 0x140dac551: cmp ebx, 0xe1bdd51
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dac55d: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dac606: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dac60d: cmp r12d, esi
    *(bytes<0>*)<sym> = 0xd2424a;

    // 0x140dac646: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dac655: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dac669: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x2eaa3c7;

    // 0x140dac673: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = v4096;
    *(uint8_t*)0x7fff001fee26 = v4097;
    *(uint8_t*)0x7fff001fee25 = v4098;
    *(uint8_t*)0x7fff001fee24 = v4099;
    *(uint8_t*)0x7fff001fee23 = v4100;
    *(uint8_t*)0x7fff001fee22 = v4101;
    *(uint8_t*)0x7fff001fee21 = v4102;
    *(uint64_t*)0x7fff001fee20 = v5505;

    // 0x140dac685: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5520;

    // 0x140dac6a6: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0xbb;
    *(uint8_t*)0x7fff001fed36 = 0x7b;
    *(uint8_t*)0x7fff001fed35 = 0xa0;
    *(uint8_t*)0x7fff001fed34 = 0xad;
    *(uint8_t*)0x7fff001fed33 = 0xc3;
    *(uint8_t*)0x7fff001fed32 = 0x7b;
    *(uint8_t*)0x7fff001fed31 = 0xaa;
    *(uint64_t*)0x7fff001fed30 = v5128;

    // 0x140dac6b3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x58;
    *(uint8_t*)0x7fff001fed2e = 0x5b;
    *(uint8_t*)0x7fff001fed2d = 0xb4;
    *(uint8_t*)0x7fff001fed2c = 0x70;
    *(uint8_t*)0x7fff001fed2b = 0x75;
    *(uint8_t*)0x7fff001fed2a = 0x56;
    *(uint8_t*)0x7fff001fed29 = 0x98;
    *(uint64_t*)0x7fff001fed28 = v5592;

    // 0x140dac761: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xa8;
    *(uint8_t*)0x7fff001fed26 = 0xa3;
    *(uint8_t*)0x7fff001fed25 = 0xed;
    *(uint8_t*)0x7fff001fed24 = 0x9e;
    *(uint8_t*)0x7fff001fed23 = 0xf;
    *(uint8_t*)0x7fff001fed22 = 0x2e;
    *(uint8_t*)0x7fff001fed21 = 0x27;
    *(uint64_t*)0x7fff001fed20 = v5810;

    // 0x140dac78a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5861;

    // 0x140dac7d3: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5948;

    // 0x140dac821: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd22ec1588d6b72dc;

    // 0x140dac828: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6059;

    // 0x140dac861: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6118;

    // 0x140dac938: mov byte ptr [rbp - 6], r9b
    *(uint8_t*)0x7fff001fee2a = 0x66;

    // 0x140dac948: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6382;

    // 0x140dac96a: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t261;
    *(uint8_t*)0x7fff001fee2b = t261;

    // 0x140dac996: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6476;

    // 0x140dac9a4: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t262;
    *(uint8_t*)0x7fff001fed46 = t263;
    *(uint8_t*)0x7fff001fed45 = t264;
    *(uint8_t*)0x7fff001fed44 = t265;
    *(uint8_t*)0x7fff001fed43 = t266;
    *(uint8_t*)0x7fff001fed42 = t267;
    *(uint8_t*)0x7fff001fed41 = t268;
    *(uint64_t*)0x7fff001fed40 = v6505;

    // 0x140daca47: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6700;

    // 0x140daca62: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140dacaa5: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140dacaf1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4f8077211fa98bd3;

    // 0x140dacaf8: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140dacb27: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6951;

    // 0x140dacb35: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x5f;
    *(uint8_t*)0x7fff001fed5e = 0x5f;
    *(uint8_t*)0x7fff001fed5d = 0x2b;
    *(uint8_t*)0x7fff001fed5c = 0xf4;
    *(uint8_t*)0x7fff001fed5b = 0x9b;
    *(uint8_t*)0x7fff001fed5a = 0x2b;
    *(uint8_t*)0x7fff001fed59 = 0x6e;
    *(uint64_t*)0x7fff001fed58 = v6980;

    // 0x140dacbd3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7171;

    // 0x140dacbea: cmp r9, rax
    *(bytes<0>*)<sym> = 0x49fab2ee7b9208d9;

    // 0x140dacbf1: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7212;

    // 0x140dacc2b: mov qword ptr [rcx + rbx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xbb;
    *(uint8_t*)0x7fff001ff00e = 0x7b;
    *(uint8_t*)0x7fff001ff00d = 0xa0;
    *(uint8_t*)0x7fff001ff00c = 0xad;
    *(uint8_t*)0x7fff001ff00b = 0xc3;
    *(uint8_t*)0x7fff001ff00a = 0x7b;
    *(uint8_t*)0x7fff001ff009 = 0xaa;
    *(uint64_t*)0x7fff001ff008 = v5689;

    // 0x140dacc43: cmp r9, rax
    *(bytes<0>*)<sym> = 0xaa5d348a82d52153;

    // 0x140dacc49: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140dacc8e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xeef78eb26898e70e;

    // 0x140dacc94: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140dacd0e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x37;
    *(uint8_t*)0x7fff001fedde = 0x3;
    *(uint8_t*)0x7fff001feddd = 0x8c;
    *(uint8_t*)0x7fff001feddc = 0x88;
    *(uint8_t*)0x7fff001feddb = 0xb;
    *(uint8_t*)0x7fff001fedda = 0x50;
    *(uint8_t*)0x7fff001fedd9 = 0x64;
    *(uint64_t*)0x7fff001fedd8 = v7571;

    // 0x140dacd5e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7652;

    // 0x140dacd9f: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7569;

    // 0x140dacdb4: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x37;
    *(uint8_t*)0x7fff001fee46 = 0x3;
    *(uint8_t*)0x7fff001fee45 = 0x8c;
    *(uint8_t*)0x7fff001fee44 = 0x88;
    *(uint8_t*)0x7fff001fee43 = 0xb;
    *(uint8_t*)0x7fff001fee42 = 0x50;
    *(uint8_t*)0x7fff001fee41 = 0x64;
    *(uint64_t*)0x7fff001fee40 = v7579;

    // 0x140dacdb8: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
    *(uint64_t*)0x7fff001fee48 = v7763;

    // 0x140dacdd8: movzx r14d, bl
    *(bytes<0>*)<sym> = t276;
    *(bytes<0>*)<sym> = t277;

    // 0x140dacdf4: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t278;
    *(uint8_t*)0x7fff001fee76 = t279;
    *(uint8_t*)0x7fff001fee75 = t280;
    *(uint8_t*)0x7fff001fee74 = t281;
    *(uint8_t*)0x7fff001fee73 = t282;
    *(uint8_t*)0x7fff001fee72 = t283;
    *(uint8_t*)0x7fff001fee71 = t284;
    *(uint64_t*)0x7fff001fee70 = v7864;

    // 0x140dace25: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7838;

    // 0x140dace33: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t285;
    *(uint8_t*)0x7fff001fee8e = t286;
    *(uint8_t*)0x7fff001fee8d = t287;
    *(uint8_t*)0x7fff001fee8c = t288;
    *(uint8_t*)0x7fff001fee8b = t289;
    *(uint8_t*)0x7fff001fee8a = t290;
    *(uint8_t*)0x7fff001fee89 = t291;
    *(uint64_t*)0x7fff001fee88 = v7968;

    // 0x140dace6b: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v8061;

    // 0x140dacea8: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t292;
    *(uint8_t*)0x7fff001feece = t293;
    *(uint8_t*)0x7fff001feecd = t294;
    *(uint8_t*)0x7fff001feecc = t295;
    *(uint8_t*)0x7fff001feecb = t296;
    *(uint8_t*)0x7fff001feeca = t297;
    *(uint8_t*)0x7fff001feec9 = t298;
    *(uint64_t*)0x7fff001feec8 = v8096;

    // 0x140dacee5: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8219;

    // 0x140daceed: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8211;

    // 0x140dacf07: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v8255;

    // 0x140dacf21: imul eax, dword ptr [rbp - 0x88], 0x490a8801
    *(bytes<0>*)<sym> = t306;

    // 0x140dacf6b: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xbb;
    *(uint8_t*)0x7fff001fef36 = 0x7b;
    *(uint8_t*)0x7fff001fef35 = 0xa0;
    *(uint8_t*)0x7fff001fef34 = 0xad;
    *(uint8_t*)0x7fff001fef33 = 0xc3;
    *(uint8_t*)0x7fff001fef32 = 0x7b;
    *(uint8_t*)0x7fff001fef31 = 0xaa;
    *(uint64_t*)0x7fff001fef30 = v8367;

    // 0x140dacf73: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t307;
    *(uint8_t*)0x7fff001fef3e = t308;
    *(uint8_t*)0x7fff001fef3d = t309;
    *(uint8_t*)0x7fff001fef3c = t310;
    *(uint8_t*)0x7fff001fef3b = t311;
    *(uint8_t*)0x7fff001fef3a = t312;
    *(uint8_t*)0x7fff001fef39 = t313;
    *(uint64_t*)0x7fff001fef38 = v8333;

    // 0x140dacfb4: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t314;
    *(uint8_t*)0x7fff001fef66 = t315;
    *(uint8_t*)0x7fff001fef65 = t316;
    *(uint8_t*)0x7fff001fef64 = t317;
    *(uint8_t*)0x7fff001fef63 = t318;
    *(uint8_t*)0x7fff001fef62 = t319;
    *(uint8_t*)0x7fff001fef61 = t320;
    *(uint64_t*)0x7fff001fef60 = v8471;

    // 0x140dacfd4: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t321;
    *(uint8_t*)0x7fff001fef96 = t322;
    *(uint8_t*)0x7fff001fef95 = t323;
    *(uint8_t*)0x7fff001fef94 = t324;
    *(uint8_t*)0x7fff001fef93 = t325;
    *(uint8_t*)0x7fff001fef92 = t326;
    *(uint8_t*)0x7fff001fef91 = t327;
    *(uint64_t*)0x7fff001fef90 = v8506;

    // 0x140dacff1: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t328;
    *(uint8_t*)0x7fff001fef9e = t329;
    *(uint8_t*)0x7fff001fef9d = t330;
    *(uint8_t*)0x7fff001fef9c = t331;
    *(uint8_t*)0x7fff001fef9b = t332;
    *(uint8_t*)0x7fff001fef9a = t333;
    *(uint8_t*)0x7fff001fef99 = t334;
    *(uint64_t*)0x7fff001fef98 = v8541;

    // 0x140dad01f: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t335;
    *(uint8_t*)0x7fff001fefb6 = t336;
    *(uint8_t*)0x7fff001fefb5 = t337;
    *(uint8_t*)0x7fff001fefb4 = t338;
    *(uint8_t*)0x7fff001fefb3 = t339;
    *(uint8_t*)0x7fff001fefb2 = t340;
    *(uint8_t*)0x7fff001fefb1 = t341;
    *(uint64_t*)0x7fff001fefb0 = v8603;

    // 0x140dad0aa: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x8d;
    *(uint8_t*)0x7fff001fefdd = 0x54;
    *(uint8_t*)0x7fff001fefdc = 0xd2;
    *(uint8_t*)0x7fff001fefdb = 0x33;
    *(uint8_t*)0x7fff001fefda = 0x39;
    *(uint8_t*)0x7fff001fefd9 = 0x4c;
    *(uint64_t*)0x7fff001fefd8 = v8752;

    // 0x140dad0cd: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xb6;
    *(uint8_t*)0x7fff001fefe6 = 0xf4;
    *(uint8_t*)0x7fff001fefe5 = 0xe1;
    *(uint8_t*)0x7fff001fefe4 = 0x2a;
    *(uint8_t*)0x7fff001fefe3 = 0x1d;
    *(uint8_t*)0x7fff001fefe2 = 0x75;
    *(uint8_t*)0x7fff001fefe1 = 0xbf;
    *(uint64_t*)0x7fff001fefe0 = v8782;

    // 0x140dad108: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3a;
    *(uint8_t*)0x7fff001fefe9 = 0xca;
    *(uint64_t*)0x7fff001fefe8 = v8837;

    // 0x1403f81cc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1403f81d1;

    // 0x1403f81d9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1403f81dd;

    // 0xbb7ba0adc37bbf7a: add byte ptr [rax], al
    *(uint8_t*)0xbb7ba0adc37baa20 = 0xc0;
```

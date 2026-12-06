# Devirtualized pseudocode — chain bdll_1803fae5d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fae5d` |
| seed | `0x3a9a13540c4af2bd` |
| insns_emulated | `4000` |
| expected_insns | `1346` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dce86` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2242 |
| raw mem_writes | 5219 |
| stmts after lifting | 4553 |
| constant-only writes before fold | 3163 |
| constant-only writes after fold  | 3163 |
| byte-stores coalesced | 243 |
| stmts killed by DCE | 2291 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.04 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dce88
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2935)
    t2 = (v2951 - v2945)
    t3 = (v2945 + v2935)
    t4 = (v3031 + v3012)
    t5 = (v8190 - v8192)
    t6 = (v8212 - v8192)
    t7 = (v8214 - v8206)
    t8 = (v8232 + v8206)
    t9 = (v8192 + v8236)
   t10 = (v8194 - v8236)
   t11 = -(v8236)
   t12 = (v8283 + v8316)
   t13 = (v8299 - v8316)
   t14 = (v8336 + v8320)
   t15 = (v8350 - v8348)
   t16 = (v8370 - v8348)
   t17 = (v8377 - v8364)
   t18 = (v8393 + v8385)
   t19 = (v8403 + v8364)
   t20 = (v8348 + v8407)
   t21 = -(v8407)
   t22 = (v8458 + v8415)
   t23 = concat(extract<63:8>(v8688), 0x1)
   t24 = concat(extract<63:8>(v8688), 0x0)
   t25 = (v10483 - v10300)
   t26 = (v10509 + v10501)
   t27 = (v10519 + v10300)
   t28 = (v13247 - v13229)
   t29 = (v13257 + v13249)
   t30 = (v13328 - v13299)
   t31 = (v13344 + v13336)
   t32 = (v13441 + v13318)
   t33 = (v13562 - v13555)
   t34 = (v13564 + v13572)
   t35 = (v13574 - v13618)
   t36 = (v13747 + v13741)
   t37 = (v13791 - v13783)
   t38 = (v13801 + v13793)
   t39 = (v13809 - v13783)
   t40 = (v13819 + v13801)
   t41 = (v13841 - v13837)
   t42 = (v13849 + v13801)
   t43 = (v13827 - v13837)
   t44 = (v13891 + v13837)
   t45 = (v13907 - v13887)
   t46 = (v13915 + v13887)
   t47 = (v13939 + v13931)
   t48 = (v14035 - v13687)
   t49 = (v14051 - v14069)
   t50 = (v15257 * v15255)
   t51 = (v15263 >> 0x20)
   t52 = (v15272 >> 0x3c)
   t53 = (v15265 >> (zext<64>(extract<7:0>(v15274)) & 0x3f))
   t54 = (v15281 ^ v15259)
   t55 = (v15288 * v15255)
   t56 = (v15295 ^ v15253)
   t57 = (v15306 * v15299)
   t58 = -(v15308)
   t59 = (v15324 * v15299)
   t60 = -(v15326)
   t61 = (v15342 * v15299)
   t62 = -(v15344)
   t63 = (v15360 * v15299)
   t64 = -(v15362)
   t65 = (v15378 * v15299)
   t66 = (v15384 ^ v15253)
   t67 = (v15386 ^ v15380)
   t68 = (v15400 * v15299)
   t69 = (v15406 - v15402)
   t70 = extract<63:56>(v2059)
   t71 = extract<55:48>(v2059)
   t72 = extract<47:40>(v2059)
   t73 = extract<39:32>(v2059)
   t74 = extract<31:24>(v2059)
   t75 = extract<23:16>(v2059)
   t76 = extract<15:8>(v2059)
   t77 = extract<63:56>(v2050)
   t78 = extract<55:48>(v2050)
   t79 = extract<47:40>(v2050)
   t80 = extract<39:32>(v2050)
   t81 = extract<31:24>(v2050)
   t82 = extract<23:16>(v2050)
   t83 = extract<15:8>(v2050)
   t84 = extract<63:56>(v2056)
   t85 = extract<55:48>(v2056)
   t86 = extract<47:40>(v2056)
   t87 = extract<39:32>(v2056)
   t88 = extract<31:24>(v2056)
   t89 = extract<23:16>(v2056)
   t90 = extract<15:8>(v2056)
   t91 = extract<63:56>(v2048)
   t92 = extract<55:48>(v2048)
   t93 = extract<47:40>(v2048)
   t94 = extract<39:32>(v2048)
   t95 = extract<31:24>(v2048)
   t96 = extract<23:16>(v2048)
   t97 = extract<15:8>(v2048)
   t98 = extract<63:56>(v2049)
   t99 = extract<55:48>(v2049)
  t100 = extract<47:40>(v2049)
  t101 = extract<39:32>(v2049)
  t102 = extract<31:24>(v2049)
  t103 = extract<23:16>(v2049)
  t104 = extract<15:8>(v2049)
  t105 = extract<63:56>(v2055)
  t106 = extract<55:48>(v2055)
  t107 = extract<47:40>(v2055)
  t108 = extract<39:32>(v2055)
  t109 = extract<31:24>(v2055)
  t110 = extract<23:16>(v2055)
  t111 = extract<15:8>(v2055)
  t112 = extract<63:56>(v2054)
  t113 = extract<55:48>(v2054)
  t114 = extract<47:40>(v2054)
  t115 = extract<39:32>(v2054)
  t116 = extract<31:24>(v2054)
  t117 = extract<23:16>(v2054)
  t118 = extract<15:8>(v2054)
  t119 = extract<63:56>(v2051)
  t120 = extract<55:48>(v2051)
  t121 = extract<47:40>(v2051)
  t122 = extract<39:32>(v2051)
  t123 = extract<31:24>(v2051)
  t124 = extract<23:16>(v2051)
  t125 = extract<15:8>(v2051)
  t126 = extract<63:56>(v2247)
  t127 = extract<55:48>(v2247)
  t128 = extract<47:40>(v2247)
  t129 = extract<39:32>(v2247)
  t130 = extract<31:24>(v2247)
  t131 = extract<23:16>(v2247)
  t132 = extract<15:8>(v2247)
  t133 = extract<63:56>(v2058)
  t134 = extract<55:48>(v2058)
  t135 = extract<47:40>(v2058)
  t136 = extract<39:32>(v2058)
  t137 = extract<31:24>(v2058)
  t138 = extract<23:16>(v2058)
  t139 = extract<15:8>(v2058)
  t140 = extract<63:56>(v2053)
  t141 = extract<55:48>(v2053)
  t142 = extract<47:40>(v2053)
  t143 = extract<39:32>(v2053)
  t144 = extract<31:24>(v2053)
  t145 = extract<23:16>(v2053)
  t146 = extract<15:8>(v2053)
  t147 = extract<63:56>(v2057)
  t148 = extract<55:48>(v2057)
  t149 = extract<47:40>(v2057)
  t150 = extract<39:32>(v2057)
  t151 = extract<31:24>(v2057)
  t152 = extract<23:16>(v2057)
  t153 = extract<15:8>(v2057)
  t154 = extract<63:56>(v2805)
  t155 = extract<55:48>(v2805)
  t156 = extract<47:40>(v2805)
  t157 = extract<39:32>(v2805)
  t158 = extract<31:24>(v2805)
  t159 = extract<23:16>(v2805)
  t160 = extract<15:8>(v2805)
  t161 = extract<63:56>(v2975)
  t162 = extract<55:48>(v2975)
  t163 = extract<47:40>(v2975)
  t164 = extract<39:32>(v2975)
  t165 = extract<31:24>(v2975)
  t166 = extract<23:16>(v2975)
  t167 = extract<15:8>(v2975)
  t168 = extract<63:56>(v3033)
  t169 = extract<55:48>(v3033)
  t170 = extract<47:40>(v3033)
  t171 = extract<39:32>(v3033)
  t172 = extract<31:24>(v3033)
  t173 = extract<23:16>(v3033)
  t174 = extract<15:8>(v3033)
  t175 = extract<63:56>(v4155)
  t176 = extract<55:48>(v4155)
  t177 = extract<47:40>(v4155)
  t178 = extract<39:32>(v4155)
  t179 = extract<31:24>(v4155)
  t180 = extract<23:16>(v4155)
  t181 = extract<15:8>(v4155)
  t182 = extract<63:56>(v4168)
  t183 = extract<55:48>(v4168)
  t184 = extract<47:40>(v4168)
  t185 = extract<39:32>(v4168)
  t186 = extract<31:24>(v4168)
  t187 = extract<23:16>(v4168)
  t188 = extract<15:8>(v4168)
  t189 = extract<63:56>(v4194)
  t190 = extract<55:48>(v4194)
  t191 = extract<47:40>(v4194)
  t192 = extract<39:32>(v4194)
  t193 = extract<31:24>(v4194)
  t194 = extract<23:16>(v4194)
  t195 = extract<15:8>(v4194)
  t196 = extract<63:56>(v4207)
  t197 = extract<55:48>(v4207)
  t198 = extract<47:40>(v4207)
  t199 = extract<39:32>(v4207)
  t200 = extract<31:24>(v4207)
  t201 = extract<23:16>(v4207)
  t202 = extract<15:8>(v4207)
  t203 = extract<63:56>(v8340)
  t204 = extract<55:48>(v8340)
  t205 = extract<47:40>(v8340)
  t206 = extract<39:32>(v8340)
  t207 = extract<31:24>(v8340)
  t208 = extract<23:16>(v8340)
  t209 = extract<15:8>(v8340)
  t210 = extract<63:56>(v8462)
  t211 = extract<55:48>(v8462)
  t212 = extract<47:40>(v8462)
  t213 = extract<39:32>(v8462)
  t214 = extract<31:24>(v8462)
  t215 = extract<23:16>(v8462)
  t216 = extract<15:8>(v8462)
  t217 = extract<63:56>(v8688)
  t218 = extract<55:48>(v8688)
  t219 = extract<47:40>(v8688)
  t220 = extract<39:32>(v8688)
  t221 = extract<31:24>(v8688)
  t222 = extract<23:16>(v8688)
  t223 = extract<15:8>(v8688)
  t224 = extract<63:56>(v9615)
  t225 = extract<55:48>(v9615)
  t226 = extract<47:40>(v9615)
  t227 = extract<39:32>(v9615)
  t228 = extract<31:24>(v9615)
  t229 = extract<23:16>(v9615)
  t230 = extract<15:8>(v9615)
  t231 = extract<63:56>(v10261)
  t232 = extract<55:48>(v10261)
  t233 = extract<47:40>(v10261)
  t234 = extract<39:32>(v10261)
  t235 = extract<31:24>(v10261)
  t236 = extract<23:16>(v10261)
  t237 = extract<15:8>(v10261)
  t238 = extract<63:56>(v10274)
  t239 = extract<55:48>(v10274)
  t240 = extract<47:40>(v10274)
  t241 = extract<39:32>(v10274)
  t242 = extract<31:24>(v10274)
  t243 = extract<23:16>(v10274)
  t244 = extract<15:8>(v10274)
  t245 = extract<63:56>(v10287)
  t246 = extract<55:48>(v10287)
  t247 = extract<47:40>(v10287)
  t248 = extract<39:32>(v10287)
  t249 = extract<31:24>(v10287)
  t250 = extract<23:16>(v10287)
  t251 = extract<15:8>(v10287)
  t252 = extract<63:56>(v10317)
  t253 = extract<55:48>(v10317)
  t254 = extract<47:40>(v10317)
  t255 = extract<39:32>(v10317)
  t256 = extract<31:24>(v10317)
  t257 = extract<23:16>(v10317)
  t258 = extract<15:8>(v10317)
  t259 = extract<63:56>(v10300)
  t260 = extract<55:48>(v10300)
  t261 = extract<47:40>(v10300)
  t262 = extract<39:32>(v10300)
  t263 = extract<31:24>(v10300)
  t264 = extract<23:16>(v10300)
  t265 = extract<15:8>(v10300)
  t266 = extract<63:56>(v10523)
  t267 = extract<55:48>(v10523)
  t268 = extract<47:40>(v10523)
  t269 = extract<39:32>(v10523)
  t270 = extract<31:24>(v10523)
  t271 = extract<23:16>(v10523)
  t272 = extract<15:8>(v10523)
  t273 = extract<63:56>(v13259)
  t274 = extract<55:48>(v13259)
  t275 = extract<47:40>(v13259)
  t276 = extract<39:32>(v13259)
  t277 = extract<31:24>(v13259)
  t278 = extract<23:16>(v13259)
  t279 = extract<15:8>(v13259)
  t280 = extract<63:56>(v13471)
  t281 = extract<55:48>(v13471)
  t282 = extract<47:40>(v13471)
  t283 = extract<39:32>(v13471)
  t284 = extract<31:24>(v13471)
  t285 = extract<23:16>(v13471)
  t286 = extract<15:8>(v13471)
  t287 = extract<63:56>(v13755)
  t288 = extract<55:48>(v13755)
  t289 = extract<47:40>(v13755)
  t290 = extract<39:32>(v13755)
  t291 = extract<31:24>(v13755)
  t292 = extract<23:16>(v13755)
  t293 = extract<15:8>(v13755)
  t294 = extract<63:56>(v13955)
  t295 = extract<55:48>(v13955)
  t296 = extract<47:40>(v13955)
  t297 = extract<39:32>(v13955)
  t298 = extract<31:24>(v13955)
  t299 = extract<23:16>(v13955)
  t300 = extract<15:8>(v13955)
  t301 = extract<63:56>(v14589)
  t302 = extract<55:48>(v14589)
  t303 = extract<47:40>(v14589)
  t304 = extract<39:32>(v14589)
  t305 = extract<31:24>(v14589)
  t306 = extract<23:16>(v14589)
  t307 = extract<15:8>(v14589)
  t308 = extract<63:56>(v14602)
  t309 = extract<55:48>(v14602)
  t310 = extract<47:40>(v14602)
  t311 = extract<39:32>(v14602)
  t312 = extract<31:24>(v14602)
  t313 = extract<23:16>(v14602)
  t314 = extract<15:8>(v14602)
  t315 = extract<63:56>(v14626)
  t316 = extract<55:48>(v14626)
  t317 = extract<47:40>(v14626)
  t318 = extract<39:32>(v14626)
  t319 = extract<31:24>(v14626)
  t320 = extract<23:16>(v14626)
  t321 = extract<15:8>(v14626)
  t322 = extract<63:56>(v15115)
  t323 = extract<55:48>(v15115)
  t324 = extract<47:40>(v15115)
  t325 = extract<39:32>(v15115)
  t326 = extract<31:24>(v15115)
  t327 = extract<23:16>(v15115)
  t328 = extract<15:8>(v15115)
  t329 = extract<63:56>(v15135)
  t330 = extract<55:48>(v15135)
  t331 = extract<47:40>(v15135)
  t332 = extract<39:32>(v15135)
  t333 = extract<31:24>(v15135)
  t334 = extract<23:16>(v15135)
  t335 = extract<15:8>(v15135)
  t336 = extract<63:56>(v15093)
  t337 = extract<55:48>(v15093)
  t338 = extract<47:40>(v15093)
  t339 = extract<39:32>(v15093)
  t340 = extract<31:24>(v15093)
  t341 = extract<23:16>(v15093)
  t342 = extract<15:8>(v15093)
  t343 = extract<63:56>(v15127)
  t344 = extract<55:48>(v15127)
  t345 = extract<47:40>(v15127)
  t346 = extract<39:32>(v15127)
  t347 = extract<31:24>(v15127)
  t348 = extract<23:16>(v15127)
  t349 = extract<15:8>(v15127)
  t350 = extract<7:0>(v15402)
  t351 = (0x2 * extract<7:0>(v15402))
  t352 = (0x3 * extract<7:0>(v15402))
  t353 = (0x4 * extract<7:0>(v15402))
  t354 = (0x5 * extract<7:0>(v15402))
  t355 = (0x6 * extract<7:0>(v15402))
  t356 = (0x7 * extract<7:0>(v15402))
  t357 = (0x8 * extract<7:0>(v15402))
  t358 = (0x9 * extract<7:0>(v15402))
  t359 = (0xa * extract<7:0>(v15402))
  t360 = (0xb * extract<7:0>(v15402))
  t361 = (0xc * extract<7:0>(v15402))
  t362 = (0xd * extract<7:0>(v15402))
  t363 = (0xe * extract<7:0>(v15402))
  t364 = (0xf * extract<7:0>(v15402))
  t365 = (0x10 * extract<7:0>(v15402))
  t366 = (0x11 * extract<7:0>(v15402))
  t367 = (0x12 * extract<7:0>(v15402))
  t368 = (0x13 * extract<7:0>(v15402))
  t369 = (0x14 * extract<7:0>(v15402))
  t370 = (0x15 * extract<7:0>(v15402))
  t371 = (0x16 * extract<7:0>(v15402))
  t372 = (0x17 * extract<7:0>(v15402))
  t373 = (0x18 * extract<7:0>(v15402))
  t374 = (0x19 * extract<7:0>(v15402))
  t375 = (0x1a * extract<7:0>(v15402))
  t376 = (0x1b * extract<7:0>(v15402))
  t377 = (0x1c * extract<7:0>(v15402))
  t378 = (0x1d * extract<7:0>(v15402))
  t379 = (0x1e * extract<7:0>(v15402))
  t380 = (0x1f * extract<7:0>(v15402))
  t381 = (0x20 * extract<7:0>(v15402))
  t382 = (0x21 * extract<7:0>(v15402))
  t383 = (0x22 * extract<7:0>(v15402))
  t384 = (0x23 * extract<7:0>(v15402))
  t385 = (0x24 * extract<7:0>(v15402))
  t386 = (0x25 * extract<7:0>(v15402))
  t387 = (0x26 * extract<7:0>(v15402))
  t388 = (0x27 * extract<7:0>(v15402))
  t389 = (0x28 * extract<7:0>(v15402))
  t390 = (0x29 * extract<7:0>(v15402))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180eefe4e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804ee5b0: mov rbp, rsp
    rbp = v2783;

    // 0x1804ee5ba: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x1804ee5c9: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x1804ee63b: sub r10, rdx
    r10 = t1;

    // 0x1804ee63e: imul r10, rax
    r10 = v2937;

    // 0x1804ee64c: sub rdi, r10
    rdi = t2;

    // 0x1804ee64f: add r10, rdx
    r10 = t3;

    // 0x1804ee652: imul rdi, rcx
    rdi = v2959;

    // 0x1804ee682: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1804ee68a: add rcx, rax
    rcx = t4;

    // 0x1804ee694: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1804ee6af: mov rax, r11
    rax = v3052;

    // 0x1804ee6b8: mov rsi, rax
    rsi = v3083;

    // 0x1804ee6cf: mov r8, rcx
    r8 = v3136;

    // 0x1804ee6d6: or rdx, r8
    rdx = v3074;

    // 0x1804ee6d9: mov rsi, r11
    rsi = v3052;

    // 0x1804ee712: mov r15, r11
    r15 = v3052;

    // 0x1804ee715: xor r15, rbx
    r15 = v3221;

    // 0x1804ee71c: mov rax, r15
    rax = v3232;

    // 0x1804ee732: mov rsi, r15
    rsi = v3232;

    // 0x1804ee73f: or rdx, r14
    rdx = v3214;

    // 0x1804ee753: mov r13, r11
    r13 = v3052;

    // 0x1804ee756: xor r13, r12
    r13 = v3311;

    // 0x1804ee75d: mov rax, r13
    rax = v3322;

    // 0x1804ee764: mov r14, r13
    r14 = v3322;

    // 0x1804ee78c: mov r15, r11
    r15 = v3052;

    // 0x1804ee78f: xor r15, rbx
    r15 = v3384;

    // 0x1804ee796: mov rax, r15
    rax = v3395;

    // 0x1804ee79d: mov r12, r15
    r12 = v3395;

    // 0x1804ee7bb: mov rcx, rax
    rcx = v3434;

    // 0x1804ee7e7: mov r14, rdx
    r14 = v3293;

    // 0x1804ee806: mov r12, r11
    r12 = v3052;

    // 0x1804ee809: xor r12, r15
    r12 = v3531;

    // 0x1804ee810: mov rax, r12
    rax = v3542;

    // 0x1804ee817: mov r13, r12
    r13 = v3542;

    // 0x1804ee857: mov rbx, r8
    rbx = v3635;

    // 0x1804ee861: add rbx, r14
    rbx = v3507;

    // 0x1804ee864: imul rbx, qword ptr [rbp - 0x40]
    rbx = v3651;

    // 0x1804ee873: mov rax, r11
    rax = v3052;

    // 0x1804ee87d: mov r14, r11
    r14 = v3052;

    // 0x1804ee8a1: mov rax, r11
    rax = v3052;

    // 0x1804ee8a4: xor rax, r13
    rax = v3730;

    // 0x1804ee8ab: mov rdx, rax
    rdx = v3741;

    // 0x1804ee8bd: mov r12, rax
    r12 = v3741;

    // 0x1804ee8ce: or r14, r15
    r14 = v3707;

    // 0x1804ee8e2: mov r15, r11
    r15 = v3052;

    // 0x1804ee8e5: mov r9, r11
    r9 = v3052;

    // 0x1804ee8e8: xor r15, rdx
    r15 = v3816;

    // 0x1804ee8ef: mov rax, r15
    rax = v3829;

    // 0x1804ee8f6: mov rsi, r15
    rsi = v3829;

    // 0x1804ee90a: mov r15, r8
    r15 = v3635;

    // 0x1804ee942: mov r12, r9
    r12 = v3820;

    // 0x1804ee94c: xor r12, rdx
    r12 = v3928;

    // 0x1804ee953: mov rax, r12
    rax = v3950;

    // 0x1804ee95a: mov r13, r12
    r13 = v3950;

    // 0x1804ee9a2: mov r12, r9
    r12 = v3820;

    // 0x1804ee9a5: xor r12, r8
    r12 = v4046;

    // 0x1804ee9ac: mov rax, r12
    rax = v4057;

    // 0x1804ee9b3: mov r13, r12
    r13 = v4057;

    // 0x1804ee9dc: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2673;

    // 0x1804ee9e3: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x1804ee9ed: mov r8, qword ptr [r9 + 0x50]
    r8 = v2234;

    // 0x1804ee9f8: mov rcx, qword ptr [r9 + 0x78]
    rcx = v2048;

    // 0x1804eea03: mov rcx, qword ptr [r9 + 0x80]
    rcx = v2049;

    // 0x1804eea1f: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2058;

    // 0x1804eea2d: mov rcx, qword ptr [r9 + 0x178]
    rcx = v2057;

    // 0x1804eea50: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2975;

    // 0x1804eea72: imul r15, rax
    r15 = v3875;

    // 0x1804eea76: mov r10, rax
    r10 = v4263;

    // 0x1804eea8e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2865;

    // 0x1804eea92: imul r15, rdi
    r15 = v4295;

    // 0x1804eea9a: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3820;

    // 0x1804eeaa1: mov rdx, rbx
    rdx = v4324;

    // 0x1804eeaae: mov rax, r15
    rax = v4336;

    // 0x1804eeab1: sub rax, rbx
    rax = v4338;

    // 0x1804eeab4: mov r13, qword ptr [rbp - 0x48]
    r13 = v3617;

    // 0x1804eeab8: mov rcx, r13
    rcx = v4348;

    // 0x1804eeabf: add rcx, rdx
    rcx = v4328;

    // 0x1804eeac2: imul rax, r10
    rax = v4340;

    // 0x1804eead3: mov r9, qword ptr [rbp - 0x60]
    r9 = v2818;

    // 0x1804eeb07: mov rdx, rdi
    rdx = v4307;

    // 0x1804eeb0a: imul r10, rdi
    r10 = v4406;

    // 0x1804eeb11: mov r8, qword ptr [rbp - 0x40]
    r8 = v2895;

    // 0x1804eeb15: imul rcx, r8
    rcx = v4356;

    // 0x1804eeb1c: mov rdi, r11
    rdi = v4303;

    // 0x1804eeb22: imul rax, rdx
    rax = v4452;

    // 0x1804eeb3c: mov r12, qword ptr [rbp - 0x50]
    r12 = v3083;

    // 0x1804eeb44: mov rsi, rdx
    rsi = v4515;

    // 0x1804eeb4b: or rax, rsi
    rax = v4489;

    // 0x1804eeb5c: mov r11, qword ptr [rbp - 0x20]
    r11 = v3156;

    // 0x1804eeb74: or rax, rsi
    rax = v4575;

    // 0x1804eeb77: mov rsi, r15
    rsi = v4336;

    // 0x1804eeb7a: mov rcx, r15
    rcx = v4336;

    // 0x1804eeb83: mov r14, rdi
    r14 = v4460;

    // 0x1804eeb86: mov r10, r13
    r10 = v4348;

    // 0x1804eeb8d: add rcx, rax
    rcx = v4601;

    // 0x1804eeb90: imul rcx, r8
    rcx = v4617;

    // 0x1804eeba5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3667;

    // 0x1804eebac: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3687;

    // 0x1804eebb7: or rdx, rax
    rdx = v4633;

    // 0x1804eebc0: mov r15, r14
    r15 = v4609;

    // 0x1804eebc3: mov r8, qword ptr [rbp - 0x30]
    r8 = v4263;

    // 0x1804eebc7: imul rsi, r8
    rsi = v4674;

    // 0x1804eebdd: mov r14, qword ptr [rbp - 0x18]
    r14 = v2865;

    // 0x1804eebec: imul rsi, r14
    rsi = v4754;

    // 0x1804eec12: or rcx, rax
    rcx = v4790;

    // 0x1804eec39: or rcx, rax
    rcx = v4871;

    // 0x1804eec43: mov rax, r15
    rax = v4885;

    // 0x1804eec57: add rax, rcx
    rax = v4899;

    // 0x1804eec5a: mov r10, qword ptr [rbp - 0x40]
    r10 = v2895;

    // 0x1804eec5e: imul rax, r10
    rax = v4911;

    // 0x1804eec76: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3687;

    // 0x1804eec83: or rdx, rcx
    rdx = v4929;

    // 0x1804eec86: mov rcx, r15
    rcx = v4885;

    // 0x1804eec8f: mov r12, rsi
    r12 = v4897;

    // 0x1804eec92: imul rcx, r8
    rcx = v4972;

    // 0x1804eecb3: mov r15, qword ptr [rbp - 0x18]
    r15 = v2865;

    // 0x1804eecc9: imul rcx, r15
    rcx = v5058;

    // 0x1804eece0: mov r15, qword ptr [rbp - 0x50]
    r15 = v3083;

    // 0x1804eecf0: or rcx, rax
    rcx = v5089;

    // 0x1804eed13: or rcx, rax
    rcx = v5170;

    // 0x1804eed1d: mov rax, rsi
    rax = v5184;

    // 0x1804eed2d: mov r13, qword ptr [rbp - 0x48]
    r13 = v3617;

    // 0x1804eed35: add rax, rcx
    rax = v5198;

    // 0x1804eed38: imul rax, r10
    rax = v5212;

    // 0x1804eed5a: or rdx, rcx
    rdx = v5228;

    // 0x1804eed5d: mov rcx, rsi
    rcx = v5184;

    // 0x1804eed66: imul rcx, r8
    rcx = v5269;

    // 0x1804eed87: mov r8, r9
    r8 = v4378;

    // 0x1804eeda4: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4142;

    // 0x1804eedbe: mov r9, qword ptr [rbp - 0x18]
    r9 = v2865;

    // 0x1804eedc2: imul rcx, r9
    rcx = v5366;

    // 0x1804eedc6: imul r10, r9
    r10 = v5327;

    // 0x1804eedde: mov rdi, r15
    rdi = v5106;

    // 0x1804eedec: or rax, rcx
    rax = v5415;

    // 0x1804eedf4: mov r12, qword ptr [rbp - 0x20]
    r12 = v3156;

    // 0x1804eee13: or rax, rcx
    rax = v5496;

    // 0x1804eee24: mov rdx, r11
    rdx = v5196;

    // 0x1804eee2a: lea rsi, [rcx + rax]
    rsi = v5503;

    // 0x1804eee2e: sub rdx, rcx
    rdx = v5526;

    // 0x1804eee3a: imul rdx, rax
    rdx = v5536;

    // 0x1804eee86: mov r14, rbx
    r14 = v4324;

    // 0x1804eee9d: mov r8, rdi
    r8 = v5430;

    // 0x1804eeea3: mov r10, rsi
    r10 = v5683;

    // 0x1804eeeaa: or rcx, r10
    rcx = v5657;

    // 0x1804eeec4: mov rdi, r15
    rdi = v5494;

    // 0x1804eeeca: or rcx, r10
    rcx = v5741;

    // 0x1804eeed4: mov rdx, rbx
    rdx = v5755;

    // 0x1804eeede: mov rsi, r11
    rsi = v5196;

    // 0x1804eeee4: add rcx, rdx
    rcx = v5748;

    // 0x1804eeee7: sub rsi, rdx
    rsi = v5773;

    // 0x1804eeeea: imul rsi, rax
    rsi = v5789;

    // 0x1804eef0c: mov r10, rsi
    r10 = v5848;

    // 0x1804eef13: or rcx, r10
    rcx = v5822;

    // 0x1804eef30: or rcx, r10
    rcx = v5904;

    // 0x1804eef33: mov rdx, rbx
    rdx = v5755;

    // 0x1804eef36: mov r9, rbx
    r9 = v5755;

    // 0x1804eef40: mov rsi, r11
    rsi = v5196;

    // 0x1804eef46: add rcx, rdx
    rcx = v5911;

    // 0x1804eef49: sub rsi, rdx
    rsi = v5936;

    // 0x1804eef4c: imul rsi, rax
    rsi = v5952;

    // 0x1804eef68: mov r10, rsi
    r10 = v6009;

    // 0x1804eef6f: or rcx, r10
    rcx = v5985;

    // 0x1804eef8c: or rcx, r10
    rcx = v6065;

    // 0x1804eef8f: mov rdx, rbx
    rdx = v5755;

    // 0x1804eef99: mov rsi, r11
    rsi = v5196;

    // 0x1804eef9f: add rcx, rdx
    rcx = v6072;

    // 0x1804eefa2: sub rsi, rdx
    rsi = v6095;

    // 0x1804eefa5: imul rsi, rax
    rsi = v6111;

    // 0x1804eefc8: or rcx, rdx
    rcx = v6146;

    // 0x1804eefe7: or rcx, rdx
    rcx = v6223;

    // 0x1804eefea: mov rdx, r9
    rdx = v5920;

    // 0x1804eeff4: mov rsi, r11
    rsi = v5196;

    // 0x1804eeffa: add rcx, rdx
    rcx = v6230;

    // 0x1804ef001: sub rsi, rdx
    rsi = v6253;

    // 0x1804ef004: imul rsi, rax
    rsi = v6280;

    // 0x1804ef01e: mov rdx, r8
    rdx = v6329;

    // 0x1804ef025: or rax, rdx
    rax = v6305;

    // 0x1804ef040: or rax, rdx
    rax = v6384;

    // 0x1804ef043: mov rcx, r9
    rcx = v5920;

    // 0x1804ef050: add rcx, rax
    rcx = v6415;

    // 0x1804ef064: imul rcx, qword ptr [rbp - 0x40]
    rcx = v6427;

    // 0x1804ef071: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3687;

    // 0x1804ef07c: or rcx, rax
    rcx = v6439;

    // 0x1804ef085: imul r9, qword ptr [rbp - 0x30]
    r9 = v6493;

    // 0x1804ef08d: mov r13, r9
    r13 = v6513;

    // 0x1804ef09a: mov r11, qword ptr [rbp - 0x60]
    r11 = v2818;

    // 0x1804ef0af: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2992;

    // 0x1804ef0e1: mov r8, r14
    r8 = v5651;

    // 0x1804ef0e4: xor r8, rdx
    r8 = v6594;

    // 0x1804ef0eb: mov rax, r8
    rax = v6605;

    // 0x1804ef0f2: mov rsi, r8
    rsi = v6605;

    // 0x1804ef10f: mov r10, r14
    r10 = v5651;

    // 0x1804ef112: xor r10, r8
    r10 = v6647;

    // 0x1804ef119: mov rax, r10
    rax = v6658;

    // 0x1804ef120: mov r15, r10
    r15 = v6658;

    // 0x1804ef14d: mov r8, r14
    r8 = v5651;

    // 0x1804ef150: xor r8, rdx
    r8 = v6724;

    // 0x1804ef157: mov rax, r8
    rax = v6735;

    // 0x1804ef15e: mov r10, r8
    r10 = v6735;

    // 0x1804ef176: mov rax, qword ptr [rbp - 0x18]
    rax = v2865;

    // 0x1804ef17a: imul r13, rax
    r13 = v6779;

    // 0x1804ef182: imul r9, rax
    r9 = v6565;

    // 0x1804ef1a4: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2917;

    // 0x1804ef1ab: imul r12, r8
    r12 = v6831;

    // 0x1804ef1af: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2895;

    // 0x1804ef1c2: mov r11, r8
    r11 = v6833;

    // 0x1804ef1c5: imul r11, rdi
    r11 = v6850;

    // 0x1804ef1dd: imul rdi, rax
    rdi = v6860;

    // 0x1804ef1fb: mov rax, qword ptr [rbp - 0x48]
    rax = v3617;

    // 0x1804ef205: mov r9, rcx
    r9 = v6839;

    // 0x1804ef22c: mov r13, rax
    r13 = v6993;

    // 0x1804ef240: mov rdi, r14
    rdi = v5651;

    // 0x1804ef243: mov r10, r14
    r10 = v5651;

    // 0x1804ef246: xor r10, r8
    r10 = v7008;

    // 0x1804ef24d: mov rax, r10
    rax = v7021;

    // 0x1804ef254: mov r14, r10
    r14 = v7021;

    // 0x1804ef263: mov rax, qword ptr [rbp - 0x28]
    rax = v6261;

    // 0x1804ef267: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6288;

    // 0x1804ef2a2: mov r8, rdi
    r8 = v7010;

    // 0x1804ef2a5: mov r14, rdi
    r14 = v7010;

    // 0x1804ef2a8: xor r8, rsi
    r8 = v7135;

    // 0x1804ef2af: mov rax, r8
    rax = v7148;

    // 0x1804ef2b6: mov r10, r8
    r10 = v7148;

    // 0x1804ef301: mov r10, rdi
    r10 = v7010;

    // 0x1804ef304: xor r10, r8
    r10 = v7253;

    // 0x1804ef30b: mov rax, r10
    rax = v7264;

    // 0x1804ef312: mov rdi, r10
    rdi = v7264;

    // 0x1804ef337: sub r11, qword ptr [rbp - 0x10]
    r11 = v6896;

    // 0x1804ef34f: mov r8, r11
    r8 = v7346;

    // 0x1804ef352: sub r8, r15
    r8 = v7376;

    // 0x1804ef35f: mov rdx, r14
    rdx = v7139;

    // 0x1804ef362: mov rax, r14
    rax = v7139;

    // 0x1804ef365: xor rax, r9
    rax = v7386;

    // 0x1804ef36c: mov rsi, rax
    rsi = v7399;

    // 0x1804ef373: mov r10, rax
    r10 = v7399;

    // 0x1804ef39d: xor r14, r8
    r14 = v7444;

    // 0x1804ef3a4: mov rdi, r14
    rdi = v7453;

    // 0x1804ef3ab: mov rsi, r14
    rsi = v7453;

    // 0x1804ef3c6: mov r9, qword ptr [rbp - 0x18]
    r9 = v2865;

    // 0x1804ef3d7: imul r13, rax
    r13 = v7436;

    // 0x1804ef3fe: mov r14, rax
    r14 = v7581;

    // 0x1804ef40f: mov r8, rdx
    r8 = v7388;

    // 0x1804ef412: xor r8, rdi
    r8 = v7596;

    // 0x1804ef419: mov rax, r8
    rax = v7607;

    // 0x1804ef420: mov r10, r8
    r10 = v7607;

    // 0x1804ef430: mov rax, qword ptr [rbp - 0x20]
    rax = v6446;

    // 0x1804ef475: mov r8, rdx
    r8 = v7388;

    // 0x1804ef478: xor r8, rdi
    r8 = v7719;

    // 0x1804ef47f: mov rax, r8
    rax = v7730;

    // 0x1804ef486: mov r10, r8
    r10 = v7730;

    // 0x1804ef4d3: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3820;

    // 0x1804ef4da: mov r10, r14
    r10 = v7837;

    // 0x1804ef4dd: xor r10, rdi
    r10 = v7835;

    // 0x1804ef4e4: mov rax, r10
    rax = v7848;

    // 0x1804ef4eb: mov r9, r10
    r9 = v7848;

    // 0x1804ef4fb: mov rax, qword ptr [rbp - 0x68]
    rax = v6789;

    // 0x1804ef4ff: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6808;

    // 0x1804ef506: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7646;

    // 0x1804ef523: sub rax, r15
    rax = v7929;

    // 0x1804ef526: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7532;

    // 0x1804ef547: xor r14, rsi
    r14 = v7959;

    // 0x1804ef54e: mov rax, r14
    rax = v7968;

    // 0x1804ef555: mov rdi, r14
    rdi = v7968;

    // 0x1804ef582: mov r13, rax
    r13 = v8032;

    // 0x1804ef58f: sub r11, r15
    r11 = v8056;

    // 0x1804ef595: sub r11, r10
    r11 = v8072;

    // 0x1804ef5b3: add r12, qword ptr [rbp - 0x10]
    r12 = v8106;

    // 0x1804ef5b7: add r12, r15
    r12 = v8114;

    // 0x1804ef5bd: add r12, r10
    r12 = v8130;

    // 0x1804ef5cd: mov r8, qword ptr [rbp - 0x30]
    r8 = v4263;

    // 0x1804ef5d5: imul rax, r8
    rax = v8090;

    // 0x1804ef5e0: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v2805;

    // 0x1804ef5e7: mov rcx, rsi
    rcx = v8188;

    // 0x1804ef5ea: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4155;

    // 0x1804ef5f1: sub rcx, rdx
    rcx = t5;

    // 0x1804ef5f4: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2917;

    // 0x1804ef5fb: mov rax, rbx
    rax = v8202;

    // 0x1804ef5fe: imul rax, rcx
    rax = v8194;

    // 0x1804ef602: mov r11, qword ptr [rbp - 0x178]
    r11 = v4194;

    // 0x1804ef609: mov r15, r11
    r15 = v8210;

    // 0x1804ef60c: sub r15, rdx
    r15 = t6;

    // 0x1804ef60f: sub r15, rax
    r15 = t7;

    // 0x1804ef612: mov r14, qword ptr [rbp - 0x50]
    r14 = v6868;

    // 0x1804ef616: imul r15, r14
    r15 = v8222;

    // 0x1804ef61a: add r15, rax
    r15 = t8;

    // 0x1804ef61d: add rdx, r15
    rdx = t9;

    // 0x1804ef620: sub rcx, r15
    rcx = t10;

    // 0x1804ef623: neg r15
    r15 = t11;

    // 0x1804ef626: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6924;

    // 0x1804ef62a: or rdi, qword ptr [rbp - 0x38]
    rdi = v7328;

    // 0x1804ef62e: mov rax, rdi
    rax = v8270;

    // 0x1804ef635: add rdx, rax
    rdx = v8244;

    // 0x1804ef638: sub rcx, rax
    rcx = v8252;

    // 0x1804ef63b: sub r15, rax
    r15 = v8260;

    // 0x1804ef63e: mov r10, r13
    r10 = v8043;

    // 0x1804ef641: or r10, qword ptr [rbp - 0x28]
    r10 = v7519;

    // 0x1804ef645: imul rcx, r10
    rcx = v8291;

    // 0x1804ef649: add rdx, rcx
    rdx = t12;

    // 0x1804ef64c: sub r15, rcx
    r15 = t13;

    // 0x1804ef64f: imul r15, r8
    r15 = v8328;

    // 0x1804ef653: add r15, rdx
    r15 = t14;

    // 0x1804ef656: mov rdx, qword ptr [rbp - 0x188]
    rdx = v4168;

    // 0x1804ef65d: mov rax, r11
    rax = v8210;

    // 0x1804ef660: sub rax, rdx
    rax = t15;

    // 0x1804ef663: imul rax, rbx
    rax = v8352;

    // 0x1804ef667: mov r11, rax
    r11 = v8360;

    // 0x1804ef674: mov r9, qword ptr [rbp - 0x60]
    r9 = v2818;

    // 0x1804ef67b: sub rax, rdx
    rax = t16;

    // 0x1804ef67e: sub rax, r11
    rax = t17;

    // 0x1804ef68b: add rcx, rax
    rcx = t18;

    // 0x1804ef68e: imul rcx, r14
    rcx = v8395;

    // 0x1804ef692: add rcx, r11
    rcx = t19;

    // 0x1804ef695: add rdx, rcx
    rdx = t20;

    // 0x1804ef698: neg rcx
    rcx = t21;

    // 0x1804ef69b: mov r12, rdi
    r12 = v8270;

    // 0x1804ef69e: or r12, r10
    r12 = v8309;

    // 0x1804ef6a8: imul r12, rcx
    r12 = v8423;

    // 0x1804ef6ac: add r12, rdx
    r12 = t22;

    // 0x1804ef6c8: or rdx, rdi
    rdx = v8270;

    // 0x1804ef6d3: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3012;

    // 0x1804ef6da: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3820;

    // 0x1804ef6e1: add rax, r11
    rax = v8512;

    // 0x1804ef6e4: sub rax, rdx
    rax = v8516;

    // 0x1804ef6e7: add rdx, qword ptr [rbp - 0x58]
    rdx = v6575;

    // 0x1804ef6eb: mov r14, r10
    r14 = v8309;

    // 0x1804ef6f1: imul rax, r14
    rax = v8524;

    // 0x1804ef6f8: mov rax, qword ptr [rbp - 0x138]
    rax = v7106;

    // 0x1804ef706: sub rsi, r11
    rsi = v8188;

    // 0x1804ef709: mov r8, r11
    r8 = v8514;

    // 0x1804ef716: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3595;

    // 0x1804ef73d: or rax, r14
    rax = v8542;

    // 0x1804ef740: imul rax, rsi
    rax = v8570;

    // 0x1804ef752: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4181;

    // 0x1804ef769: mov r11, qword ptr [rbp - 0x108]
    r11 = v7808;

    // 0x1804ef777: add rax, r8
    rax = v8646;

    // 0x1804ef788: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2673;

    // 0x1804ef78f: mov r11, qword ptr [rbp - 0x10]
    r11 = v8169;

    // 0x1804ef7af: mov r12, rbx
    r12 = v8712;

    // 0x1804ef7b2: setne al
    rax = t23;

    // 0x1804ef7b5: or al, sil
    rax = t23;

    // 0x1804ef7b8: and al, r13b
    rax = t24;

    // 0x1804ef7be: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8158;

    // 0x1804ef7c4: imul rax, rcx
    rax = v8671;

    // 0x1804ef7d5: add rcx, rax
    rcx = v8800;

    // 0x1804ef7e0: mov rax, qword ptr [rbp - 0x198]
    rax = v4237;

    // 0x1804ef7e7: sub rax, r8
    rax = v8833;

    // 0x1804ef7ea: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2917;

    // 0x1804ef7f5: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5347;

    // 0x1804ef7fc: sub rdx, r8
    rdx = v8849;

    // 0x1804ef7ff: sub rdx, rax
    rdx = v8851;

    // 0x1804ef802: mov r15, qword ptr [rbp - 0x50]
    r15 = v6868;

    // 0x1804ef806: imul rdx, r15
    rdx = v8859;

    // 0x1804ef80a: add rdx, rax
    rdx = v8869;

    // 0x1804ef81e: lea rcx, [rdx + r8]
    rcx = v8873;

    // 0x1804ef829: sub rdx, r8
    rdx = v8897;

    // 0x1804ef833: sub rdx, rdi
    rdx = v8917;

    // 0x1804ef843: imul rsi, r10
    rsi = v8935;

    // 0x1804ef847: add rcx, rdi
    rcx = v8895;

    // 0x1804ef84a: sub rax, rdi
    rax = v8887;

    // 0x1804ef853: imul rax, rbx
    rax = v8971;

    // 0x1804ef862: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4222;

    // 0x1804ef87a: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v4209;

    // 0x1804ef89a: mov rdi, qword ptr [rbp - 0x148]
    rdi = v6993;

    // 0x1804ef8a9: mov rax, qword ptr [rbp - 0x78]
    rax = v7581;

    // 0x1804ef8b3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2865;

    // 0x1804ef8c1: mov r10, rax
    r10 = v9087;

    // 0x1804ef8cc: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4033;

    // 0x1804ef8db: or rcx, r10
    rcx = v9114;

    // 0x1804ef8de: mov r11, qword ptr [rbp - 0x28]
    r11 = v7519;

    // 0x1804ef8ee: or rax, rdi
    rax = v9141;

    // 0x1804ef8f1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6924;

    // 0x1804ef8f5: or rax, rdi
    rax = v9148;

    // 0x1804ef8ff: mul rdx
    rax = v9026;

    // 0x1804ef902: add rdx, rsi
    rdx = v9171;

    // 0x1804ef938: mov rsi, rdi
    rsi = v9155;

    // 0x1804ef93b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7308;

    // 0x1804ef93f: sub rdx, rcx
    rdx = v9242;

    // 0x1804ef94f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7328;

    // 0x1804ef957: add rax, rcx
    rax = v9236;

    // 0x1804ef95a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7911;

    // 0x1804ef95e: sub rdx, rax
    rdx = v9276;

    // 0x1804ef96e: mov r13, qword ptr [rbp - 0x98]
    r13 = v8032;

    // 0x1804ef979: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8012;

    // 0x1804ef980: sub rdx, rax
    rdx = v9302;

    // 0x1804ef983: sub rdx, rcx
    rdx = v9304;

    // 0x1804ef986: mov r8, rdx
    r8 = v9312;

    // 0x1804ef996: add rax, qword ptr [rbp - 0xf0]
    rax = v4129;

    // 0x1804ef99d: add rax, rcx
    rax = v9332;

    // 0x1804ef9ad: imul rdx, rbx
    rdx = v9324;

    // 0x1804ef9ce: mov r8, r14
    r8 = v8843;

    // 0x1804ef9d1: imul r10, r14
    r10 = v9385;

    // 0x1804ef9df: imul r8, rax
    r8 = v9399;

    // 0x1804ef9f0: imul rax, r15
    rax = v9407;

    // 0x1804efa08: sub r8, rcx
    r8 = v9419;

    // 0x1804efa1c: sub r8, rdx
    r8 = v9441;

    // 0x1804efa2c: imul rsi, r11
    rsi = v9473;

    // 0x1804efa44: sub r8, rdi
    r8 = v9485;

    // 0x1804efa47: mov r9, r8
    r9 = v9507;

    // 0x1804efa57: imul r8, rbx
    r8 = v9519;

    // 0x1804efa5b: mov r9, r10
    r9 = v9395;

    // 0x1804efa68: add r9, rcx
    r9 = v9541;

    // 0x1804efa6b: add r9, rdx
    r9 = v9549;

    // 0x1804efa71: add r9, rdi
    r9 = v9565;

    // 0x1804efa8f: pop rbp
    rbp = v2057;

    // 0x1814b9697: mov rbp, rsp
    rbp = v9620;

    // 0x1814b96a1: mov r8, qword ptr [r12 + 0xb8]
    r8 = v8553;

    // 0x1814b96ad: mov r14, qword ptr [r12 + 0x170]
    r14 = v8983;

    // 0x1814b96b5: mov r15, qword ptr [r12 + 0x198]
    r15 = v9362;

    // 0x1814b96fc: sub rax, r8
    rax = v9717;

    // 0x1814b9713: imul rcx, rdx
    rcx = v9748;

    // 0x1814b9717: mov r11, rdx
    r11 = v9715;

    // 0x1814b971a: add rdi, r8
    rdi = v9661;

    // 0x1814b972a: mov r8, r14
    r8 = v9655;

    // 0x1814b972d: xor r8, rax
    r8 = v9778;

    // 0x1814b9734: mov rdx, r8
    rdx = v9789;

    // 0x1814b9744: mov r9, r8
    r9 = v9789;

    // 0x1814b9762: mov r8, r14
    r8 = v9655;

    // 0x1814b9765: xor r8, rax
    r8 = v9850;

    // 0x1814b976c: mov rdx, r8
    rdx = v9861;

    // 0x1814b9773: mov r10, r8
    r10 = v9861;

    // 0x1814b97a3: mov r10, r14
    r10 = v9655;

    // 0x1814b97a6: xor r10, rax
    r10 = v9923;

    // 0x1814b97ad: mov rdx, r10
    rdx = v9934;

    // 0x1814b97b4: mov rbx, r10
    rbx = v9934;

    // 0x1814b97f2: mov r10, r14
    r10 = v9655;

    // 0x1814b97fc: xor r10, r8
    r10 = v10025;

    // 0x1814b9803: mov rdx, r10
    rdx = v10047;

    // 0x1814b980a: mov rbx, r10
    rbx = v10047;

    // 0x1814b9838: mov rdx, rcx
    rdx = v10112;

    // 0x1814b9859: mov r13, r15
    r13 = v9657;

    // 0x1814b987a: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1814b9886: mov r8, r11
    r8 = v9760;

    // 0x1814b9889: imul rax, r11
    rax = v10162;

    // 0x1814b98c0: mov rcx, qword ptr [r12]
    rcx = v8714;

    // 0x1814b98cb: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1814b98d4: mov rcx, qword ptr [r12 + 0x78]
    rcx = v8340;

    // 0x1814b98e0: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8462;

    // 0x1814b98ef: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1814b98f7: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1814b98ff: mov r15, qword ptr [r12 + 0xf8]
    r15 = v8814;

    // 0x1814b990b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1814b9950: mov rcx, qword ptr [r12 + 0x188]
    rcx = v9196;

    // 0x1814b995f: mov rcx, qword ptr [r12 + 0x180]
    rcx = v9188;

    // 0x1814b997c: mov r9, qword ptr [rbp - 0x20]
    r9 = v9719;

    // 0x1814b9980: mov rdi, r9
    rdi = v10421;

    // 0x1814b9996: mov r14, qword ptr [rbp - 0x40]
    r14 = v9642;

    // 0x1814b999a: add rbx, r14
    rbx = v10134;

    // 0x1814b99a0: imul r10, rdx
    r10 = v10443;

    // 0x1814b99b8: sub rax, rsi
    rax = t25;

    // 0x1814b99c5: add rdi, rax
    rdi = t26;

    // 0x1814b99c8: imul rdi, r8
    rdi = v10511;

    // 0x1814b99cc: add rdi, rsi
    rdi = t27;

    // 0x1814b99ea: mov rdi, r9
    rdi = v10421;

    // 0x1814b99fd: imul r10, r8
    r10 = v10565;

    // 0x1814b9a01: add rax, r14
    rax = v10546;

    // 0x1814b9a22: mov rdi, r9
    rdi = v10421;

    // 0x1814b9a35: imul r10, r8
    r10 = v10623;

    // 0x1814b9a39: add rax, r14
    rax = v10604;

    // 0x1814b9a5a: mov rax, r9
    rax = v10421;

    // 0x1814b9a5d: mov r10, r9
    r10 = v10421;

    // 0x1814b9a74: imul rdi, r8
    rdi = v10695;

    // 0x1814b9a78: add r15, r14
    r15 = v10674;

    // 0x1814b9a9b: imul rax, r8
    rax = v10753;

    // 0x1814b9aac: sub r11, r14
    r11 = v10302;

    // 0x1814b9ac5: imul r10, rdx
    r10 = v10808;

    // 0x1814b9b1e: add rdi, r14
    rdi = v10736;

    // 0x1814b9b27: imul r8, rsi
    r8 = v10919;

    // 0x1814b9b3e: mov r10, r14
    r10 = v10451;

    // 0x1814b9b41: mov r13, r14
    r13 = v10451;

    // 0x1814b9b53: mov r14, r10
    r14 = v11013;

    // 0x1814b9b5a: or rax, r14
    rax = v10978;

    // 0x1814b9b5d: mov r14, r13
    r14 = v10987;

    // 0x1814b9b89: or r14, rax
    r14 = v11072;

    // 0x1814b9b93: mov r11, qword ptr [rbp - 0x18]
    r11 = v10356;

    // 0x1814b9b97: sub r14, r11
    r14 = v11088;

    // 0x1814b9b9a: mov rcx, r13
    rcx = v10987;

    // 0x1814b9b9d: mov r9, qword ptr [rbp - 0x48]
    r9 = v10369;

    // 0x1814b9ba1: sbb r13, r9
    r13 = v10987;

    // 0x1814b9baf: imul r14, rdx
    r14 = v11108;

    // 0x1814b9bb3: mov rdx, r14
    rdx = v11143;

    // 0x1814b9bb6: add rdx, r11
    rdx = v11147;

    // 0x1814b9bc0: mov r12, r13
    r12 = v11139;

    // 0x1814b9bd4: mov rax, rcx
    rax = v11116;

    // 0x1814b9bd7: mov rdi, rcx
    rdi = v11116;

    // 0x1814b9bee: or r8, rax
    r8 = v11189;

    // 0x1814b9bf1: mov rax, rdi
    rax = v11198;

    // 0x1814b9c12: or rcx, rax
    rcx = v11280;

    // 0x1814b9c1c: mov r8, rcx
    r8 = v11296;

    // 0x1814b9c1f: sub r8, r11
    r8 = v11314;

    // 0x1814b9c22: mov rbx, rdi
    rbx = v11198;

    // 0x1814b9c25: sbb rbx, r9
    rbx = v11324;

    // 0x1814b9c2b: sbb rbx, r13
    rbx = v11326;

    // 0x1814b9c38: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10304;

    // 0x1814b9c4f: add r8, rdx
    r8 = v11149;

    // 0x1814b9c5f: mov r13, qword ptr [rbp - 0x38]
    r13 = v10150;

    // 0x1814b9c66: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9719;

    // 0x1814b9c7a: imul rax, qword ptr [rbp - 0x10]
    rax = v11416;

    // 0x1814b9c7f: add rcx, rdi
    rcx = v11397;

    // 0x1814b9c82: mov rdi, rcx
    rdi = v11428;

    // 0x1814b9c8f: mov r15, qword ptr [rbp - 0x98]
    r15 = v9655;

    // 0x1814b9c96: mov r9, r15
    r9 = v11440;

    // 0x1814b9c99: xor r9, r14
    r9 = v11438;

    // 0x1814b9ca0: mov rdx, r9
    rdx = v11451;

    // 0x1814b9ca7: mov rsi, r9
    rsi = v11451;

    // 0x1814b9cbf: mov r12, rsi
    r12 = v11503;

    // 0x1814b9ccc: mov r10, r15
    r10 = v11440;

    // 0x1814b9ccf: mov rdi, r15
    rdi = v11440;

    // 0x1814b9cd2: xor r10, rsi
    r10 = v11512;

    // 0x1814b9cd9: mov rdx, r10
    rdx = v11525;

    // 0x1814b9ce7: mov r9, r10
    r9 = v11525;

    // 0x1814b9d14: mov r10, r15
    r10 = v11440;

    // 0x1814b9d17: xor r10, rsi
    r10 = v11608;

    // 0x1814b9d1e: mov rdx, r10
    rdx = v11619;

    // 0x1814b9d25: mov r11, r10
    r11 = v11619;

    // 0x1814b9d53: mov r11, r15
    r11 = v11440;

    // 0x1814b9d56: xor r11, r10
    r11 = v11679;

    // 0x1814b9d5d: mov rdx, r11
    rdx = v11690;

    // 0x1814b9d64: mov r14, r11
    r14 = v11690;

    // 0x1814b9d9a: mov r10, qword ptr [rbp - 0x10]
    r10 = v10195;

    // 0x1814b9dae: sub r11, r14
    r11 = v11775;

    // 0x1814b9db8: imul r11, rdx
    r11 = v11777;

    // 0x1814b9dd0: xor r15, r10
    r15 = v11818;

    // 0x1814b9dd7: mov rdx, r15
    rdx = v11827;

    // 0x1814b9dde: mov r12, r15
    r12 = v11827;

    // 0x1814b9e10: mov r15, rdx
    r15 = v11894;

    // 0x1814b9e21: mov r10, rdi
    r10 = v11516;

    // 0x1814b9e24: xor r10, rsi
    r10 = v11914;

    // 0x1814b9e2b: mov rdx, r10
    rdx = v11925;

    // 0x1814b9e32: mov rdi, r10
    rdi = v11925;

    // 0x1814b9e3c: shr rdi, cl
    rdi = v11942;

    // 0x1814b9e50: add r11, r14
    r11 = v11798;

    // 0x1814b9e53: mov rax, rdi
    rax = v11969;

    // 0x1814b9e6a: add r13, r11
    r13 = v11987;

    // 0x1814b9e77: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9642;

    // 0x1814b9e7b: mov r11, rsi
    r11 = v12029;

    // 0x1814b9e7e: xor r11, r10
    r11 = v12027;

    // 0x1814b9e85: mov rdx, r11
    rdx = v12040;

    // 0x1814b9e8c: mov r15, qword ptr [rbp - 0x38]
    r15 = v10150;

    // 0x1814b9e97: mov r9, r11
    r9 = v12040;

    // 0x1814b9eb5: mov r14, rsi
    r14 = v12029;

    // 0x1814b9eb8: xor r14, r10
    r14 = v12103;

    // 0x1814b9ebf: mov rdx, r14
    rdx = v12114;

    // 0x1814b9ec6: mov r11, r14
    r11 = v12114;

    // 0x1814b9edd: mov r12, qword ptr [rbp - 0xc0]
    r12 = v10244;

    // 0x1814b9efb: imul r14, rcx
    r14 = v12171;

    // 0x1814b9f1b: mov rdi, rdx
    rdi = v12230;

    // 0x1814b9f2f: mov r10, rsi
    r10 = v12029;

    // 0x1814b9f32: xor r10, r9
    r10 = v12245;

    // 0x1814b9f39: mov rdx, r10
    rdx = v12256;

    // 0x1814b9f40: mov r15, r10
    r15 = v12256;

    // 0x1814b9f89: mov r9, rsi
    r9 = v12029;

    // 0x1814b9f8c: xor r9, r8
    r9 = v12339;

    // 0x1814b9f93: mov rdx, r9
    rdx = v12350;

    // 0x1814b9f9a: mov r10, r9
    r10 = v12350;

    // 0x1814b9fb1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10955;

    // 0x1814b9ff3: xor rsi, rdi
    rsi = v12476;

    // 0x1814b9ffa: mov rdx, rsi
    rdx = v12485;

    // 0x1814ba001: mov r9, rsi
    r9 = v12485;

    // 0x1814ba018: mov r12, r13
    r12 = v12019;

    // 0x1814ba022: mov rbx, r14
    rbx = v12192;

    // 0x1814ba048: mov r11, rax
    r11 = v12580;

    // 0x1814ba04b: mov r15, rax
    r15 = v12580;

    // 0x1814ba04e: xor r11, r10
    r11 = v12584;

    // 0x1814ba055: mov rdx, r11
    rdx = v12597;

    // 0x1814ba05c: mov r13, qword ptr [rbp - 0x38]
    r13 = v10150;

    // 0x1814ba067: mov rdi, r11
    rdi = v12597;

    // 0x1814ba092: mov r10, r15
    r10 = v12588;

    // 0x1814ba095: mov rsi, r15
    rsi = v12588;

    // 0x1814ba098: xor r10, r9
    r10 = v12670;

    // 0x1814ba09f: mov rdx, r10
    rdx = v12683;

    // 0x1814ba0a6: mov r11, r10
    r11 = v12683;

    // 0x1814ba0b0: shr r11, cl
    r11 = v12700;

    // 0x1814ba0cc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v10874;

    // 0x1814ba0d6: lea r13, [rbx + r14]
    r13 = v12557;

    // 0x1814ba0f1: imul r9, rcx
    r9 = v12774;

    // 0x1814ba117: mov r10, rsi
    r10 = v12674;

    // 0x1814ba11a: mov rbx, rsi
    rbx = v12674;

    // 0x1814ba11d: xor r10, r8
    r10 = v12822;

    // 0x1814ba124: mov rdx, r10
    rdx = v12835;

    // 0x1814ba12b: mov r11, r10
    r11 = v12835;

    // 0x1814ba142: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10304;

    // 0x1814ba146: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11484;

    // 0x1814ba17b: mov r10, rbx
    r10 = v12826;

    // 0x1814ba185: xor r10, r8
    r10 = v12926;

    // 0x1814ba18c: mov rdx, r10
    rdx = v12948;

    // 0x1814ba193: mov r11, r10
    r11 = v12948;

    // 0x1814ba1d5: xor rbx, r10
    rbx = v13041;

    // 0x1814ba1dc: mov rdx, rbx
    rdx = v13050;

    // 0x1814ba1e3: mov rsi, rbx
    rsi = v13050;

    // 0x1814ba201: mov rax, rsi
    rax = v13094;

    // 0x1814ba20c: sub rax, r14
    rax = v13122;

    // 0x1814ba245: add rax, rcx
    rax = v13174;

    // 0x1814ba256: mov r13, qword ptr [rbp - 0x38]
    r13 = v10150;

    // 0x1814ba261: mov rax, qword ptr [rbp - 0x78]
    rax = v10261;

    // 0x1814ba265: sub rax, rcx
    rax = t28;

    // 0x1814ba272: add rcx, rax
    rcx = t29;

    // 0x1814ba2aa: mov r8, qword ptr [rbp - 0x40]
    r8 = v9642;

    // 0x1814ba2ae: add rdi, r8
    rdi = v13306;

    // 0x1814ba2b4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10300;

    // 0x1814ba2b8: sub rcx, r8
    rcx = v13326;

    // 0x1814ba2bb: sub rcx, rax
    rcx = t30;

    // 0x1814ba2c8: add rax, rcx
    rax = t31;

    // 0x1814ba2d0: mov r10, qword ptr [rbp - 0x50]
    r10 = v12729;

    // 0x1814ba2d4: or r10, qword ptr [rbp - 0x58]
    r10 = v12179;

    // 0x1814ba2e4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9685;

    // 0x1814ba2eb: or rcx, r8
    rcx = v13369;

    // 0x1814ba2ee: mov r11, qword ptr [rbp - 0x30]
    r11 = v11894;

    // 0x1814ba2f2: or rcx, r11
    rcx = v13396;

    // 0x1814ba2f5: or rcx, r10
    rcx = v13360;

    // 0x1814ba2ff: mov r8, rcx
    r8 = v13405;

    // 0x1814ba302: mov r12, qword ptr [rbp - 0x10]
    r12 = v12782;

    // 0x1814ba309: or r8, qword ptr [rbp - 0x18]
    r8 = v13427;

    // 0x1814ba30d: imul r8, rax
    r8 = v13346;

    // 0x1814ba323: add r8, rdi
    r8 = t32;

    // 0x1814ba35f: mov r8, qword ptr [rbp - 0x88]
    r8 = v10287;

    // 0x1814ba366: sub r8, r9
    r8 = t33;

    // 0x1814ba373: add r8, rdi
    r8 = t34;

    // 0x1814ba376: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10112;

    // 0x1814ba37e: add r9, rsi
    r9 = v13555;

    // 0x1814ba387: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11785;

    // 0x1814ba38b: imul rax, rdx
    rax = v13604;

    // 0x1814ba38f: add rsi, rax
    rsi = v13614;

    // 0x1814ba392: sub r8, rsi
    r8 = t35;

    // 0x1814ba395: mov r14, r8
    r14 = v13626;

    // 0x1814ba398: mov rsi, r8
    rsi = v13626;

    // 0x1814ba39f: mov rcx, r11
    rcx = v13396;

    // 0x1814ba3b5: sub rdi, r14
    rdi = v13661;

    // 0x1814ba3c5: imul r11, r10
    r11 = v13679;

    // 0x1814ba3c9: mov r15, qword ptr [rbp - 0xc8]
    r15 = v11088;

    // 0x1814ba3d0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9642;

    // 0x1814ba3d4: sub r15, rbx
    r15 = v13691;

    // 0x1814ba3d7: imul r15, r10
    r15 = v13695;

    // 0x1814ba3db: mov rdi, r10
    rdi = v13360;

    // 0x1814ba3e1: mov r8, rdx
    r8 = v13612;

    // 0x1814ba3e4: or r8, rcx
    r8 = v13716;

    // 0x1814ba3ea: mov r12, qword ptr [rbp - 0x18]
    r12 = v13184;

    // 0x1814ba3ee: or r8, r12
    r8 = v13725;

    // 0x1814ba3f1: imul r8, qword ptr [rbp - 0x78]
    r8 = v13259;

    // 0x1814ba404: add rcx, r8
    rcx = t36;

    // 0x1814ba41b: add r8, rbx
    r8 = v13776;

    // 0x1814ba41e: mov r13, qword ptr [rbp - 0x90]
    r13 = v10274;

    // 0x1814ba425: sub r13, r8
    r13 = t37;

    // 0x1814ba432: lea r10, [rbx + r13]
    r10 = t38;

    // 0x1814ba43b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v10317;

    // 0x1814ba442: sub rcx, r8
    rcx = t39;

    // 0x1814ba445: sub rcx, r10
    rcx = v13811;

    // 0x1814ba448: add rcx, rbx
    rcx = t40;

    // 0x1814ba44b: mov rdx, rcx
    rdx = v13827;

    // 0x1814ba44e: imul rdx, qword ptr [rbp - 0x20]
    rdx = v13835;

    // 0x1814ba453: sub r13, r10
    r13 = v13793;

    // 0x1814ba456: sub r13, rdx
    r13 = t41;

    // 0x1814ba459: add r13, rbx
    r13 = t42;

    // 0x1814ba45c: mov rbx, r13
    rbx = v13857;

    // 0x1814ba464: sub rcx, rdx
    rcx = t43;

    // 0x1814ba467: sub rcx, rbx
    rcx = v13871;

    // 0x1814ba46a: imul rcx, rdi
    rcx = v13879;

    // 0x1814ba46e: add r10, r8
    r10 = v13783;

    // 0x1814ba471: add r10, rdx
    r10 = t44;

    // 0x1814ba474: sub r13, rbx
    r13 = v13857;

    // 0x1814ba477: add r10, rbx
    r10 = v13899;

    // 0x1814ba47a: sub r13, rcx
    r13 = t45;

    // 0x1814ba47d: add r10, rcx
    r10 = t46;

    // 0x1814ba48a: add rcx, r10
    rcx = t47;

    // 0x1814ba491: mov rdx, r12
    rdx = v13732;

    // 0x1814ba494: add rcx, r13
    rcx = v13941;

    // 0x1814ba4a8: mov r12, qword ptr [rbp - 0x38]
    r12 = v10150;

    // 0x1814ba4b5: sub rcx, r14
    rcx = v13993;

    // 0x1814ba4cb: sub rsi, r14
    rsi = v13636;

    // 0x1814ba4ce: add rax, r14
    rax = v14027;

    // 0x1814ba4d1: sub rsi, r11
    rsi = t48;

    // 0x1814ba4d7: mov r8, qword ptr [rbp - 0x10]
    r8 = v12782;

    // 0x1814ba4db: imul rdi, r8
    rdi = v14019;

    // 0x1814ba4df: sub rsi, rdi
    rsi = t49;

    // 0x1814ba4f6: add r10, rsi
    r10 = v14091;

    // 0x1814ba4f9: mov r14, qword ptr [rbp - 0x120]
    r14 = v11296;

    // 0x1814ba500: mov rcx, r14
    rcx = v14111;

    // 0x1814ba503: mov r13, qword ptr [rbp - 0x40]
    r13 = v9642;

    // 0x1814ba507: sub rcx, r13
    rcx = v14113;

    // 0x1814ba511: add rcx, r15
    rcx = v13703;

    // 0x1814ba514: lea rax, [rcx + r13]
    rax = v14137;

    // 0x1814ba51f: mov r11, rdx
    r11 = v13953;

    // 0x1814ba522: add rcx, rax
    rcx = v14145;

    // 0x1814ba525: mov rdi, qword ptr [rbp - 0x140]
    rdi = v10343;

    // 0x1814ba52c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v11088;

    // 0x1814ba533: sub r8, rdi
    r8 = v14171;

    // 0x1814ba536: mov rsi, r13
    rsi = v14115;

    // 0x1814ba539: mov rdx, qword ptr [rbp - 0x148]
    rdx = v10330;

    // 0x1814ba540: sbb rsi, rdx
    rsi = v14181;

    // 0x1814ba549: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v10244;

    // 0x1814ba555: mov r15, qword ptr [rbp - 0xf8]
    r15 = v12230;

    // 0x1814ba55f: mov r9, r12
    r9 = v13976;

    // 0x1814ba572: mov rax, r8
    rax = v14173;

    // 0x1814ba575: imul rax, r15
    rax = v14251;

    // 0x1814ba579: mov r8, rax
    r8 = v14253;

    // 0x1814ba57c: mov rbx, rax
    rbx = v14253;

    // 0x1814ba57f: mov rax, rdi
    rax = v14169;

    // 0x1814ba582: add r8, rdi
    r8 = v14257;

    // 0x1814ba585: mov rdi, rsi
    rdi = v14247;

    // 0x1814ba58b: mov r12, qword ptr [rbp - 0xb8]
    r12 = v10874;

    // 0x1814ba595: mov r15, r14
    r15 = v14111;

    // 0x1814ba598: sub r15, rax
    r15 = v14290;

    // 0x1814ba59b: mov rax, r13
    rax = v14115;

    // 0x1814ba59e: sbb rax, rdx
    rax = v14300;

    // 0x1814ba5a3: mov r14, rbx
    r14 = v14259;

    // 0x1814ba5af: sbb rax, rsi
    rax = v14302;

    // 0x1814ba5ba: add r8, r15
    r8 = v14263;

    // 0x1814ba5d1: mov r9, qword ptr [rbp - 0xe0]
    r9 = v12913;

    // 0x1814ba5db: sub r14, r15
    r14 = v14319;

    // 0x1814ba5de: sbb rdx, rax
    rdx = v14327;

    // 0x1814ba5e9: mov r15, r9
    r15 = v14395;

    // 0x1814ba5ec: add r14, r8
    r14 = v14359;

    // 0x1814ba5f2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9655;

    // 0x1814ba5f9: mov rax, qword ptr [rbp - 0xd8]
    rax = v13490;

    // 0x1814ba603: imul rsi, qword ptr [rbp - 0xa0]
    rsi = v14448;

    // 0x1814ba60b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v12826;

    // 0x1814ba61b: mov rsi, r11
    rsi = v14159;

    // 0x1814ba61e: or rsi, qword ptr [rbp - 0x10]
    rsi = v12782;

    // 0x1814ba626: add rdi, rax
    rdi = v14470;

    // 0x1814ba629: mov r9, rdi
    r9 = v14499;

    // 0x1814ba62c: mov rdi, qword ptr [rbp - 0x150]
    rdi = v10395;

    // 0x1814ba633: sub rdi, r13
    rdi = v14509;

    // 0x1814ba636: mov r8, qword ptr [rbp - 0x158]
    r8 = v10382;

    // 0x1814ba63d: sbb r8, 0
    r8 = v14519;

    // 0x1814ba647: mov rbx, qword ptr [rbp - 0x80]
    rbx = v13369;

    // 0x1814ba657: mov r12, rbx
    r12 = v14549;

    // 0x1814ba65a: mov rax, qword ptr [rbp - 0x100]
    rax = v12449;

    // 0x1814ba66f: mov rax, qword ptr [rbp - 0x130]
    rax = v8771;

    // 0x1814ba676: mov rbx, qword ptr [rbp - 0x28]
    rbx = v13206;

    // 0x1814ba67d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v13755;

    // 0x1814ba688: mov rbx, qword ptr [rbp - 0x90]
    rbx = v13955;

    // 0x1814ba69a: mov r10, qword ptr [rbp - 0x68]
    r10 = v13471;

    // 0x1814ba6c1: mov r10, rax
    r10 = v14574;

    // 0x1814ba6d4: mov rcx, r8
    rcx = v14521;

    // 0x1814ba6db: mov rdx, rdi
    rdx = v14511;

    // 0x1814ba6e2: add rdx, r13
    rdx = v14115;

    // 0x1814ba6f7: mov rdx, qword ptr [rbp - 0x128]
    rdx = v11579;

    // 0x1814ba6fe: mov rcx, qword ptr [rbp - 0x118]
    rcx = v11969;

    // 0x1814ba715: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11894;

    // 0x1814ba71d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v13094;

    // 0x1814ba727: sub rcx, rax
    rcx = v14792;

    // 0x1814ba72a: mov rsi, rcx
    rsi = v14800;

    // 0x1814ba741: add rdx, rax
    rdx = v14820;

    // 0x1814ba755: add rax, rcx
    rax = v14838;

    // 0x1814ba778: add rax, rcx
    rax = v14875;

    // 0x1814ba77b: imul rax, qword ptr [rbp - 0x20]
    rax = v14877;

    // 0x1814ba794: sub rcx, rdx
    rcx = v14889;

    // 0x1814ba7a4: imul rsi, qword ptr [rbp - 0x58]
    rsi = v14921;

    // 0x1814ba7be: sub rcx, rdi
    rcx = v14933;

    // 0x1814ba7ce: imul r8, qword ptr [rbp - 0x10]
    r8 = v14965;

    // 0x1814ba7ee: add rax, rdx
    rax = v14999;

    // 0x1814ba7f4: add rax, rdi
    rax = v15015;

    // 0x1814ba7fa: add rax, r9
    rax = v15031;

    // 0x1814ba80e: mov r12, r10
    r12 = v14683;

    // 0x1814ba818: pop rbp
    rbp = v9615;

    // 0x1803d8113: mov rsp, r12
    rsp = v15065;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14589;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14602;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14103;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14626;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v14161;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8688;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8814;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14507;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v15109;

    // 0x180185aa0: mov rbx, rcx
    rbx = v15107;

    // 0x180185aad: mov rdx, rcx
    rdx = v15107;

    // 0x180185ab0: imul rdx, rax
    rdx = t50;

    // 0x180185ab4: mov r15, rdx
    r15 = v15259;

    // 0x180185ab7: shr r15, 0x20
    r15 = t51;

    // 0x180185abb: mov rcx, rdx
    rcx = v15259;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t52;

    // 0x180185ac2: shr r15, cl
    r15 = t53;

    // 0x180185ac5: xor r15, rdx
    r15 = t54;

    // 0x180185ac8: imul r15, rax
    r15 = t55;

    // 0x180185acc: xor r15, rbx
    r15 = t56;

    // 0x180185ad9: imul rax, r15
    rax = t57;

    // 0x180185ae4: neg rax
    rax = t58;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t59;

    // 0x180185b00: neg rax
    rax = t60;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t61;

    // 0x180185b1c: neg rax
    rax = t62;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t63;

    // 0x180185b38: neg rax
    rax = t64;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t65;

    // 0x180185b57: xor r8, rbx
    r8 = t66;

    // 0x180185b5a: xor r8, rax
    r8 = t67;

    // 0x180185b67: imul rax, r15
    rax = t68;

    // 0x180185b72: sub r9, rax
    r9 = t69;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t70;
    *(uint8_t*)0x7fff001fee4e = t71;
    *(uint8_t*)0x7fff001fee4d = t72;
    *(uint8_t*)0x7fff001fee4c = t73;
    *(uint8_t*)0x7fff001fee4b = t74;
    *(uint8_t*)0x7fff001fee4a = t75;
    *(uint8_t*)0x7fff001fee49 = t76;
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
    *(uint8_t*)0x7fff001fee7f = t77;
    *(uint8_t*)0x7fff001fee7e = t78;
    *(uint8_t*)0x7fff001fee7d = t79;
    *(uint8_t*)0x7fff001fee7c = t80;
    *(uint8_t*)0x7fff001fee7b = t81;
    *(uint8_t*)0x7fff001fee7a = t82;
    *(uint8_t*)0x7fff001fee79 = t83;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t84;
    *(uint8_t*)0x7fff001fee26 = t85;
    *(uint8_t*)0x7fff001fee25 = t86;
    *(uint8_t*)0x7fff001fee24 = t87;
    *(uint8_t*)0x7fff001fee23 = t88;
    *(uint8_t*)0x7fff001fee22 = t89;
    *(uint8_t*)0x7fff001fee21 = t90;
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
    *(uint8_t*)0x7fff001feebf = t91;
    *(uint8_t*)0x7fff001feebe = t92;
    *(uint8_t*)0x7fff001feebd = t93;
    *(uint8_t*)0x7fff001feebc = t94;
    *(uint8_t*)0x7fff001feebb = t95;
    *(uint8_t*)0x7fff001feeba = t96;
    *(uint8_t*)0x7fff001feeb9 = t97;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t98;
    *(uint8_t*)0x7fff001feec6 = t99;
    *(uint8_t*)0x7fff001feec5 = t100;
    *(uint8_t*)0x7fff001feec4 = t101;
    *(uint8_t*)0x7fff001feec3 = t102;
    *(uint8_t*)0x7fff001feec2 = t103;
    *(uint8_t*)0x7fff001feec1 = t104;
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
    *(uint8_t*)0x7fff001feee7 = t105;
    *(uint8_t*)0x7fff001feee6 = t106;
    *(uint8_t*)0x7fff001feee5 = t107;
    *(uint8_t*)0x7fff001feee4 = t108;
    *(uint8_t*)0x7fff001feee3 = t109;
    *(uint8_t*)0x7fff001feee2 = t110;
    *(uint8_t*)0x7fff001feee1 = t111;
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
    *(uint8_t*)0x7fff001feeff = t112;
    *(uint8_t*)0x7fff001feefe = t113;
    *(uint8_t*)0x7fff001feefd = t114;
    *(uint8_t*)0x7fff001feefc = t115;
    *(uint8_t*)0x7fff001feefb = t116;
    *(uint8_t*)0x7fff001feefa = t117;
    *(uint8_t*)0x7fff001feef9 = t118;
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
    *(uint8_t*)0x7fff001fef0f = t119;
    *(uint8_t*)0x7fff001fef0e = t120;
    *(uint8_t*)0x7fff001fef0d = t121;
    *(uint8_t*)0x7fff001fef0c = t122;
    *(uint8_t*)0x7fff001fef0b = t123;
    *(uint8_t*)0x7fff001fef0a = t124;
    *(uint8_t*)0x7fff001fef09 = t125;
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
    *(uint8_t*)0x7fff001fef37 = t126;
    *(uint8_t*)0x7fff001fef36 = t127;
    *(uint8_t*)0x7fff001fef35 = t128;
    *(uint8_t*)0x7fff001fef34 = t129;
    *(uint8_t*)0x7fff001fef33 = t130;
    *(uint8_t*)0x7fff001fef32 = t131;
    *(uint8_t*)0x7fff001fef31 = t132;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t133;
    *(uint8_t*)0x7fff001fef66 = t134;
    *(uint8_t*)0x7fff001fef65 = t135;
    *(uint8_t*)0x7fff001fef64 = t136;
    *(uint8_t*)0x7fff001fef63 = t137;
    *(uint8_t*)0x7fff001fef62 = t138;
    *(uint8_t*)0x7fff001fef61 = t139;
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
    *(uint8_t*)0x7fff001fef7f = t140;
    *(uint8_t*)0x7fff001fef7e = t141;
    *(uint8_t*)0x7fff001fef7d = t142;
    *(uint8_t*)0x7fff001fef7c = t143;
    *(uint8_t*)0x7fff001fef7b = t144;
    *(uint8_t*)0x7fff001fef7a = t145;
    *(uint8_t*)0x7fff001fef79 = t146;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t147;
    *(uint8_t*)0x7fff001fefbe = t148;
    *(uint8_t*)0x7fff001fefbd = t149;
    *(uint8_t*)0x7fff001fefbc = t150;
    *(uint8_t*)0x7fff001fefbb = t151;
    *(uint8_t*)0x7fff001fefba = t152;
    *(uint8_t*)0x7fff001fefb9 = t153;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fae74: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180eefe5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180eefe6d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180eefe82: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1804ee5af: push rbp
    *(uint8_t*)0x7fff001fee37 = t147;
    *(uint8_t*)0x7fff001fee36 = t148;
    *(uint8_t*)0x7fff001fee35 = t149;
    *(uint8_t*)0x7fff001fee34 = t150;
    *(uint8_t*)0x7fff001fee33 = t151;
    *(uint8_t*)0x7fff001fee32 = t152;
    *(uint8_t*)0x7fff001fee31 = t153;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804ee5c2: mov qword ptr [rbp - 0x1d0], r10
    *(uint8_t*)0x7fff001fec67 = t154;
    *(uint8_t*)0x7fff001fec66 = t155;
    *(uint8_t*)0x7fff001fec65 = t156;
    *(uint8_t*)0x7fff001fec64 = t157;
    *(uint8_t*)0x7fff001fec63 = t158;
    *(uint8_t*)0x7fff001fec62 = t159;
    *(uint8_t*)0x7fff001fec61 = t160;
    *(uint64_t*)0x7fff001fec60 = v2805;

    // 0x1804ee5db: cmp r9, rax
    *(bytes<0>*)<sym> = 0x326477dbdc0fe267;

    // 0x1804ee5ec: cmp r9, rax
    *(bytes<0>*)<sym> = 0x71a2e9cc0baa5ed3;

    // 0x1804ee5ff: cmp r9, rax
    *(bytes<0>*)<sym> = 0x326477dbdc0fe268;

    // 0x1804ee605: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x1804ee615: cmp r9, rax
    *(bytes<0>*)<sym> = 0x71a2e9cc0baa5ed4;

    // 0x1804ee61b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2895;

    // 0x1804ee62d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2917;

    // 0x1804ee656: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t161;
    *(uint8_t*)0x7fff001fee06 = t162;
    *(uint8_t*)0x7fff001fee05 = t163;
    *(uint8_t*)0x7fff001fee04 = t164;
    *(uint8_t*)0x7fff001fee03 = t165;
    *(uint8_t*)0x7fff001fee02 = t166;
    *(uint8_t*)0x7fff001fee01 = t167;
    *(uint64_t*)0x7fff001fee00 = v2975;

    // 0x1804ee667: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2992;

    // 0x1804ee67b: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x3d;
    *(uint8_t*)0x7fff001fec56 = 0x90;
    *(uint8_t*)0x7fff001fec55 = 0x88;
    *(uint8_t*)0x7fff001fec54 = 0xd8;
    *(uint8_t*)0x7fff001fec53 = 0xdc;
    *(uint8_t*)0x7fff001fec52 = 0x33;
    *(uint8_t*)0x7fff001fec51 = 0x87;
    *(uint64_t*)0x7fff001fec50 = v3012;

    // 0x1804ee68d: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t168;
    *(uint8_t*)0x7fff001fec5e = t169;
    *(uint8_t*)0x7fff001fec5d = t170;
    *(uint8_t*)0x7fff001fec5c = t171;
    *(uint8_t*)0x7fff001fec5b = t172;
    *(uint8_t*)0x7fff001fec5a = t173;
    *(uint8_t*)0x7fff001fec59 = t174;
    *(uint64_t*)0x7fff001fec58 = v3033;

    // 0x1804ee6a6: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1804ee6bb: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3083;

    // 0x1804ee6c1: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1804ee6c6: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ee6e0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3156;

    // 0x1804ee6e7: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ee726: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x1804ee742: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1804ee7be: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x54;
    *(uint8_t*)0x7fff001fec76 = 0xbe;
    *(uint8_t*)0x7fff001fec75 = 0x2c;
    *(uint8_t*)0x7fff001fec74 = 0xbd;
    *(uint8_t*)0x7fff001fec73 = 0xf9;
    *(uint8_t*)0x7fff001fec72 = 0xc9;
    *(uint8_t*)0x7fff001fec71 = 0x85;
    *(uint64_t*)0x7fff001fec70 = v3434;

    // 0x1804ee7cf: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3362;

    // 0x1804ee7e0: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0xee;
    *(uint8_t*)0x7fff001fec6e = 0xd2;
    *(uint8_t*)0x7fff001fec6d = 0x48;
    *(uint8_t*)0x7fff001fec6c = 0x20;
    *(uint8_t*)0x7fff001fec6b = 0xc8;
    *(uint8_t*)0x7fff001fec6a = 0x3a;
    *(uint8_t*)0x7fff001fec69 = 0x49;
    *(uint64_t*)0x7fff001fec68 = v3485;

    // 0x1804ee83b: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0xad;
    *(uint8_t*)0x7fff001fec86 = 0x29;
    *(uint8_t*)0x7fff001fec85 = 0x5d;
    *(uint8_t*)0x7fff001fec84 = 0x2c;
    *(uint8_t*)0x7fff001fec83 = 0x6;
    *(uint8_t*)0x7fff001fec82 = 0x2d;
    *(uint8_t*)0x7fff001fec81 = 0x64;
    *(uint64_t*)0x7fff001fec80 = v3595;

    // 0x1804ee84c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3617;

    // 0x1804ee879: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3667;

    // 0x1804ee884: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3687;

    // 0x1804ee88f: cmp r15, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ee929: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ee932: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x1804ee945: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v3820;

    // 0x1804ee978: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3869;

    // 0x1804ee98b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ee991: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4033;

    // 0x1804ee9d9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ee9e6: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4129;

    // 0x1804ee9f1: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v4142;

    // 0x1804ee9fc: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t175;
    *(uint8_t*)0x7fff001fecb6 = t176;
    *(uint8_t*)0x7fff001fecb5 = t177;
    *(uint8_t*)0x7fff001fecb4 = t178;
    *(uint8_t*)0x7fff001fecb3 = t179;
    *(uint8_t*)0x7fff001fecb2 = t180;
    *(uint8_t*)0x7fff001fecb1 = t181;
    *(uint64_t*)0x7fff001fecb0 = v4155;

    // 0x1804eea0a: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t182;
    *(uint8_t*)0x7fff001fecae = t183;
    *(uint8_t*)0x7fff001fecad = t184;
    *(uint8_t*)0x7fff001fecac = t185;
    *(uint8_t*)0x7fff001fecab = t186;
    *(uint8_t*)0x7fff001fecaa = t187;
    *(uint8_t*)0x7fff001feca9 = t188;
    *(uint64_t*)0x7fff001feca8 = v4168;

    // 0x1804eea18: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v4181;

    // 0x1804eea26: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t189;
    *(uint8_t*)0x7fff001fecbe = t190;
    *(uint8_t*)0x7fff001fecbd = t191;
    *(uint8_t*)0x7fff001fecbc = t192;
    *(uint8_t*)0x7fff001fecbb = t193;
    *(uint8_t*)0x7fff001fecba = t194;
    *(uint8_t*)0x7fff001fecb9 = t195;
    *(uint64_t*)0x7fff001fecb8 = v4194;

    // 0x1804eea3b: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4209;

    // 0x1804eea49: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4222;

    // 0x1804eea58: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4237;

    // 0x1804eea67: mov dword ptr [rbp - 0xbc], edx
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x1804eea79: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4263;

    // 0x1804eea96: mov qword ptr [r15 + rax], rcx
    *(uint8_t*)0x7fff001fed67 = t196;
    *(uint8_t*)0x7fff001fed66 = t197;
    *(uint8_t*)0x7fff001fed65 = t198;
    *(uint8_t*)0x7fff001fed64 = t199;
    *(uint8_t*)0x7fff001fed63 = t200;
    *(uint8_t*)0x7fff001fed62 = t201;
    *(uint8_t*)0x7fff001fed61 = t202;
    *(uint64_t*)0x7fff001fed60 = v4207;

    // 0x1804eeb26: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fed60 = v4438;

    // 0x1804eeb36: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eeb50: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eeba9: cmp rax, rdi
    *(bytes<0>*)<sym> = v4633;

    // 0x1804eec03: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1804eec1b: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eec73: cmp rcx, rdi
    *(bytes<0>*)<sym> = v4929;

    // 0x1804eeccd: mov dword ptr [rcx + rax], edx
    *(uint32_t*)0x7fff001fed60 = 0x23;

    // 0x1804eecda: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1804eecf5: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eed4d: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eedb1: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v5347;

    // 0x1804eedcd: mov qword ptr [rcx + rax], r10
    *(uint64_t*)0x7fff001fed60 = v5392;

    // 0x1804eeddb: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x20;

    // 0x1804eedf1: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eee4b: mov qword ptr [rbp - 0x160], r10
    *(uint64_t*)0x7fff001fecd0 = v5561;

    // 0x1804eee61: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fecc8 = v5588;

    // 0x1804eee6c: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v5607;

    // 0x1804eee97: cmp ecx, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eeeb0: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eef02: cmp ecx, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eef19: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eef5e: cmp ecx, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eef75: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eefb9: cmp ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x60;

    // 0x1804eefd3: cmp esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804eeffd: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6261;

    // 0x1804ef008: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6288;

    // 0x1804ef015: cmp eax, 0x70
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ef02a: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ef069: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6446;

    // 0x1804ef06d: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v6439;

    // 0x1804ef0a8: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v6534;

    // 0x1804ef0d3: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6575;

    // 0x1804ef135: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v6695;

    // 0x1804ef17e: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v6789;

    // 0x1804ef18a: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v6808;

    // 0x1804ef1d9: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6868;

    // 0x1804ef1e1: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v6881;

    // 0x1804ef201: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6924;

    // 0x1804ef20c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6944;

    // 0x1804ef222: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v6975;

    // 0x1804ef22f: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v6993;

    // 0x1804ef26b: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001fed50 = 0xffffffffffffffffc10c8718201488c8;

    // 0x1804ef289: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v7106;

    // 0x1804ef295: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1804ef2e5: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v7224;

    // 0x1804ef2f1: mov dword ptr [rbp - 0xb8], eax
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1804ef329: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v7308;

    // 0x1804ef333: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7328;

    // 0x1804ef3d3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7519;

    // 0x1804ef3db: mov qword ptr [rbp - 0x100], r13
    *(uint64_t*)0x7fff001fed30 = v7532;

    // 0x1804ef3f4: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v7563;

    // 0x1804ef401: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7581;

    // 0x1804ef43e: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v7646;

    // 0x1804ef45e: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v7692;

    // 0x1804ef468: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1804ef4b9: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v7808;

    // 0x1804ef4c3: mov dword ptr [rbp - 0xb4], ebx
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x1804ef50d: mov qword ptr [rax + rdx], rcx
    *(uint64_t*)0x7fff001fed60 = v7885;

    // 0x1804ef51b: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v7911;

    // 0x1804ef571: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v8012;

    // 0x1804ef585: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v8032;

    // 0x1804ef5dc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8169;

    // 0x1804ef6a4: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8158;

    // 0x1804ef793: mov qword ptr [rbx], r11
    *(uint64_t*)0x7fff001fee40 = v8714;

    // 0x1804ef796: mov qword ptr [rbx + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t203;
    *(uint8_t*)0x7fff001feebe = t204;
    *(uint8_t*)0x7fff001feebd = t205;
    *(uint8_t*)0x7fff001feebc = t206;
    *(uint8_t*)0x7fff001feebb = t207;
    *(uint8_t*)0x7fff001feeba = t208;
    *(uint8_t*)0x7fff001feeb9 = t209;
    *(uint64_t*)0x7fff001feeb8 = v8340;

    // 0x1804ef79a: mov qword ptr [rbx + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t210;
    *(uint8_t*)0x7fff001feec6 = t211;
    *(uint8_t*)0x7fff001feec5 = t212;
    *(uint8_t*)0x7fff001feec4 = t213;
    *(uint8_t*)0x7fff001feec3 = t214;
    *(uint8_t*)0x7fff001feec2 = t215;
    *(uint8_t*)0x7fff001feec1 = t216;
    *(uint64_t*)0x7fff001feec0 = v8462;

    // 0x1804ef7a1: mov qword ptr [rbx + 0xb8], rdx
    *(uint64_t*)0x7fff001feef8 = v8553;

    // 0x1804ef7a8: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t217;
    *(uint8_t*)0x7fff001fef36 = t218;
    *(uint8_t*)0x7fff001fef35 = t219;
    *(uint8_t*)0x7fff001fef34 = t220;
    *(uint8_t*)0x7fff001fef33 = t221;
    *(uint8_t*)0x7fff001fef32 = t222;
    *(uint8_t*)0x7fff001fef31 = t223;
    *(uint64_t*)0x7fff001fef30 = v8688;

    // 0x1804ef7d8: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8814;

    // 0x1804ef85a: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8983;

    // 0x1804ef913: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9196;

    // 0x1804ef91b: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9188;

    // 0x1804ef9b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9362;

    // 0x1814b9696: push rbp
    *(uint8_t*)0x7fff001fee37 = t224;
    *(uint8_t*)0x7fff001fee36 = t225;
    *(uint8_t*)0x7fff001fee35 = t226;
    *(uint8_t*)0x7fff001fee34 = t227;
    *(uint8_t*)0x7fff001fee33 = t228;
    *(uint8_t*)0x7fff001fee32 = t229;
    *(uint8_t*)0x7fff001fee31 = t230;
    *(uint64_t*)0x7fff001fee30 = v9615;

    // 0x1814b96a9: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9642;

    // 0x1814b96d6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6c54aa15a2fe23a9;

    // 0x1814b96dc: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v9685;

    // 0x1814b96ef: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6c54aa15a2fe23aa;

    // 0x1814b96ff: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9719;

    // 0x1814b97cf: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v9846;

    // 0x1814b97f5: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9655;

    // 0x1814b982b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x402adc84f3c4b316;

    // 0x1814b983b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10112;

    // 0x1814b987f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v10176;

    // 0x1814b9899: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4eac096d7812c7db;

    // 0x1814b989f: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1814b98b1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4eac096d7812c7dc;

    // 0x1814b98c4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x92;
    *(uint8_t*)0x7fff001fed66 = 0x8f;
    *(uint8_t*)0x7fff001fed65 = 0x2;
    *(uint8_t*)0x7fff001fed64 = 0xd1;
    *(uint8_t*)0x7fff001fed63 = 0xcd;
    *(uint8_t*)0x7fff001fed62 = 0x9b;
    *(uint8_t*)0x7fff001fed61 = 0xa7;
    *(uint64_t*)0x7fff001fed60 = v10248;

    // 0x1814b98d0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t231;
    *(uint8_t*)0x7fff001fedbe = t232;
    *(uint8_t*)0x7fff001fedbd = t233;
    *(uint8_t*)0x7fff001fedbc = t234;
    *(uint8_t*)0x7fff001fedbb = t235;
    *(uint8_t*)0x7fff001fedba = t236;
    *(uint8_t*)0x7fff001fedb9 = t237;
    *(uint64_t*)0x7fff001fedb8 = v10261;

    // 0x1814b98d9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t238;
    *(uint8_t*)0x7fff001feda6 = t239;
    *(uint8_t*)0x7fff001feda5 = t240;
    *(uint8_t*)0x7fff001feda4 = t241;
    *(uint8_t*)0x7fff001feda3 = t242;
    *(uint8_t*)0x7fff001feda2 = t243;
    *(uint8_t*)0x7fff001feda1 = t244;
    *(uint64_t*)0x7fff001feda0 = v10274;

    // 0x1814b98e8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t245;
    *(uint8_t*)0x7fff001fedae = t246;
    *(uint8_t*)0x7fff001fedad = t247;
    *(uint8_t*)0x7fff001fedac = t248;
    *(uint8_t*)0x7fff001fedab = t249;
    *(uint8_t*)0x7fff001fedaa = t250;
    *(uint8_t*)0x7fff001feda9 = t251;
    *(uint64_t*)0x7fff001feda8 = v10287;

    // 0x1814b9907: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v10304;

    // 0x1814b9913: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t252;
    *(uint8_t*)0x7fff001fecfe = t253;
    *(uint8_t*)0x7fff001fecfd = t254;
    *(uint8_t*)0x7fff001fecfc = t255;
    *(uint8_t*)0x7fff001fecfb = t256;
    *(uint8_t*)0x7fff001fecfa = t257;
    *(uint8_t*)0x7fff001fecf9 = t258;
    *(uint64_t*)0x7fff001fecf8 = v10317;

    // 0x1814b9922: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10330;

    // 0x1814b9931: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10343;

    // 0x1814b9940: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10356;

    // 0x1814b994c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10369;

    // 0x1814b9958: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10382;

    // 0x1814b9967: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10395;

    // 0x1814b9978: mov qword ptr [r10 + rdi], r14
    *(uint64_t*)0x7fff001fecc0 = v9655;

    // 0x1814b99b4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t259;
    *(uint8_t*)0x7fff001fedb6 = t260;
    *(uint8_t*)0x7fff001fedb5 = t261;
    *(uint8_t*)0x7fff001fedb4 = t262;
    *(uint8_t*)0x7fff001fedb3 = t263;
    *(uint8_t*)0x7fff001fedb2 = t264;
    *(uint8_t*)0x7fff001fedb1 = t265;
    *(uint64_t*)0x7fff001fedb0 = v10300;

    // 0x1814b99d9: mov qword ptr [rax + rbx], rdi
    *(uint8_t*)0x7fff001fecc7 = t266;
    *(uint8_t*)0x7fff001fecc6 = t267;
    *(uint8_t*)0x7fff001fecc5 = t268;
    *(uint8_t*)0x7fff001fecc4 = t269;
    *(uint8_t*)0x7fff001fecc3 = t270;
    *(uint8_t*)0x7fff001fecc2 = t271;
    *(uint8_t*)0x7fff001fecc1 = t272;
    *(uint64_t*)0x7fff001fecc0 = v10523;

    // 0x1814b9a11: mov dword ptr [rdi + rax], r15d
    *(uint32_t*)0x7fff001fecc0 = 0x400;

    // 0x1814b9a49: movups xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x1814b9a70: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v10195;

    // 0x1814b9ad5: cmp r13, rbx
    *(bytes<0>*)<sym> = 0x2cf5e16141968bb1;

    // 0x1814b9adb: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1814b9aed: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0xdb;
    *(uint8_t*)0x7fff001fedfe = 0x1f;
    *(uint8_t*)0x7fff001fedfd = 0x2a;
    *(uint8_t*)0x7fff001fedfc = 0xf4;
    *(uint8_t*)0x7fff001fedfb = 0xf5;
    *(uint8_t*)0x7fff001fedfa = 0x4c;
    *(uint8_t*)0x7fff001fedf9 = 0x98;
    *(uint64_t*)0x7fff001fedf8 = v10150;

    // 0x1814b9af1: cmp r13, rbx
    *(bytes<0>*)<sym> = 0x2cf5e16141968bb2;

    // 0x1814b9b2e: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v10955;

    // 0x1814b9b4a: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814b9b64: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814b9b8c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11088;

    // 0x1814b9ba4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10244;

    // 0x1814b9bb9: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v8771;

    // 0x1814b9be2: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1814b9bf8: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814b9c15: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11296;

    // 0x1814b9c40: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10874;

    // 0x1814b9cb8: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v11484;

    // 0x1814b9cfc: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x1a;
    *(uint8_t*)0x7fff001fed0e = 0x64;
    *(uint8_t*)0x7fff001fed0d = 0xc;
    *(uint8_t*)0x7fff001fed0c = 0x19;
    *(uint8_t*)0x7fff001fed0b = 0xb0;
    *(uint8_t*)0x7fff001fed0a = 0x17;
    *(uint8_t*)0x7fff001fed09 = 0x7c;
    *(uint64_t*)0x7fff001fed08 = v11579;

    // 0x1814b9db4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11785;

    // 0x1814b9dff: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4571d11f0a7c1012;

    // 0x1814b9e13: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11894;

    // 0x1814b9e49: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x2b;
    *(uint8_t*)0x7fff001fed1e = 0xd1;
    *(uint8_t*)0x7fff001fed1d = 0x55;
    *(uint8_t*)0x7fff001fed1c = 0x98;
    *(uint8_t*)0x7fff001fed1b = 0x15;
    *(uint8_t*)0x7fff001fed1a = 0xea;
    *(uint8_t*)0x7fff001fed19 = 0xe5;
    *(uint64_t*)0x7fff001fed18 = v11969;

    // 0x1814b9ef7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12179;

    // 0x1814b9f11: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x42;
    *(uint8_t*)0x7fff001fed26 = 0xf1;
    *(uint8_t*)0x7fff001fed25 = 0xd7;
    *(uint8_t*)0x7fff001fed24 = 0xf3;
    *(uint8_t*)0x7fff001fed23 = 0x4c;
    *(uint8_t*)0x7fff001fed22 = 0xa5;
    *(uint8_t*)0x7fff001fed21 = 0xc;
    *(uint64_t*)0x7fff001fed20 = v12212;

    // 0x1814b9f1e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12230;

    // 0x1814b9f6e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x2;
    *(uint8_t*)0x7fff001fed2e = 0xc;
    *(uint8_t*)0x7fff001fed2d = 0x7;
    *(uint8_t*)0x7fff001fed2c = 0x68;
    *(uint8_t*)0x7fff001fed2b = 0x20;
    *(uint8_t*)0x7fff001fed2a = 0x9d;
    *(uint8_t*)0x7fff001fed29 = 0xc5;
    *(uint64_t*)0x7fff001fed28 = v12313;

    // 0x1814b9f7c: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1814b9fb5: movdqu xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint128_t*)0x7fff001ff100 = 0x10;

    // 0x1814b9fdc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x9;
    *(uint8_t*)0x7fff001fed36 = 0x3d;
    *(uint8_t*)0x7fff001fed35 = 0x96;
    *(uint8_t*)0x7fff001fed34 = 0x31;
    *(uint8_t*)0x7fff001fed33 = 0x89;
    *(uint8_t*)0x7fff001fed32 = 0x8;
    *(uint8_t*)0x7fff001fed31 = 0xc5;
    *(uint64_t*)0x7fff001fed30 = v12449;

    // 0x1814b9fe6: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1814ba01b: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v12019;

    // 0x1814ba025: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v12192;

    // 0x1814ba0c1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12729;

    // 0x1814ba0ed: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12782;

    // 0x1814ba102: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x58445e0869042c02;

    // 0x1814ba109: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814ba163: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2ba941591e32a8da;

    // 0x1814ba16a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12913;

    // 0x1814ba17e: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12826;

    // 0x1814ba1bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf5a805e0aa9bf38;

    // 0x1814ba1c5: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1814ba1fa: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x8;
    *(uint8_t*)0x7fff001fed46 = 0x7d;
    *(uint8_t*)0x7fff001fed45 = 0xed;
    *(uint8_t*)0x7fff001fed44 = 0xc2;
    *(uint8_t*)0x7fff001fed43 = 0xb9;
    *(uint8_t*)0x7fff001fed42 = 0x15;
    *(uint8_t*)0x7fff001fed41 = 0x4b;
    *(uint64_t*)0x7fff001fed40 = v13094;

    // 0x1814ba23d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13184;

    // 0x1814ba248: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xea;
    *(uint8_t*)0x7fff001fee0e = 0x26;
    *(uint8_t*)0x7fff001fee0d = 0xb1;
    *(uint8_t*)0x7fff001fee0c = 0x5e;
    *(uint8_t*)0x7fff001fee0b = 0x52;
    *(uint8_t*)0x7fff001fee0a = 0x9a;
    *(uint8_t*)0x7fff001fee09 = 0x36;
    *(uint64_t*)0x7fff001fee08 = v13206;

    // 0x1814ba25d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xd5;
    *(uint8_t*)0x7fff001fedc6 = 0x4a;
    *(uint8_t*)0x7fff001fedc5 = 0x2;
    *(uint8_t*)0x7fff001fedc4 = 0x88;
    *(uint8_t*)0x7fff001fedc3 = 0x25;
    *(uint8_t*)0x7fff001fedc2 = 0x4b;
    *(uint8_t*)0x7fff001fedc1 = 0xc5;
    *(uint64_t*)0x7fff001fedc0 = v13229;

    // 0x1814ba275: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t273;
    *(uint8_t*)0x7fff001fedbe = t274;
    *(uint8_t*)0x7fff001fedbd = t275;
    *(uint8_t*)0x7fff001fedbc = t276;
    *(uint8_t*)0x7fff001fedbb = t277;
    *(uint8_t*)0x7fff001fedba = t278;
    *(uint8_t*)0x7fff001fedb9 = t279;
    *(uint64_t*)0x7fff001fedb8 = v13259;

    // 0x1814ba2e0: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13369;

    // 0x1814ba2f8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13405;

    // 0x1814ba326: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t280;
    *(uint8_t*)0x7fff001fedce = t281;
    *(uint8_t*)0x7fff001fedcd = t282;
    *(uint8_t*)0x7fff001fedcc = t283;
    *(uint8_t*)0x7fff001fedcb = t284;
    *(uint8_t*)0x7fff001fedca = t285;
    *(uint8_t*)0x7fff001fedc9 = t286;
    *(uint64_t*)0x7fff001fedc8 = v13471;

    // 0x1814ba32c: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x7;
    *(uint64_t*)0x7fff001fed58 = v13490;

    // 0x1814ba407: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t287;
    *(uint8_t*)0x7fff001fedae = t288;
    *(uint8_t*)0x7fff001fedad = t289;
    *(uint8_t*)0x7fff001fedac = t290;
    *(uint8_t*)0x7fff001fedab = t291;
    *(uint8_t*)0x7fff001fedaa = t292;
    *(uint8_t*)0x7fff001feda9 = t293;
    *(uint64_t*)0x7fff001feda8 = v13755;

    // 0x1814ba497: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t294;
    *(uint8_t*)0x7fff001feda6 = t295;
    *(uint8_t*)0x7fff001feda5 = t296;
    *(uint8_t*)0x7fff001feda4 = t297;
    *(uint8_t*)0x7fff001feda3 = t298;
    *(uint8_t*)0x7fff001feda2 = t299;
    *(uint8_t*)0x7fff001feda1 = t300;
    *(uint64_t*)0x7fff001feda0 = v13955;

    // 0x1814ba67a: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = 0xea;
    *(uint8_t*)0x7fff001fee46 = 0x26;
    *(uint8_t*)0x7fff001fee45 = 0xb1;
    *(uint8_t*)0x7fff001fee44 = 0x5e;
    *(uint8_t*)0x7fff001fee43 = 0x52;
    *(uint8_t*)0x7fff001fee42 = 0x9a;
    *(uint8_t*)0x7fff001fee41 = 0x36;
    *(uint64_t*)0x7fff001fee40 = v14576;

    // 0x1814ba684: mov qword ptr [rax + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t301;
    *(uint8_t*)0x7fff001fee7e = t302;
    *(uint8_t*)0x7fff001fee7d = t303;
    *(uint8_t*)0x7fff001fee7c = t304;
    *(uint8_t*)0x7fff001fee7b = t305;
    *(uint8_t*)0x7fff001fee7a = t306;
    *(uint8_t*)0x7fff001fee79 = t307;
    *(uint64_t*)0x7fff001fee78 = v14589;

    // 0x1814ba68f: mov qword ptr [rax + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t308;
    *(uint8_t*)0x7fff001feebe = t309;
    *(uint8_t*)0x7fff001feebd = t310;
    *(uint8_t*)0x7fff001feebc = t311;
    *(uint8_t*)0x7fff001feebb = t312;
    *(uint8_t*)0x7fff001feeba = t313;
    *(uint8_t*)0x7fff001feeb9 = t314;
    *(uint64_t*)0x7fff001feeb8 = v14602;

    // 0x1814ba693: mov qword ptr [rax + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v14103;

    // 0x1814ba69e: mov qword ptr [rax + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t315;
    *(uint8_t*)0x7fff001feee6 = t316;
    *(uint8_t*)0x7fff001feee5 = t317;
    *(uint8_t*)0x7fff001feee4 = t318;
    *(uint8_t*)0x7fff001feee3 = t319;
    *(uint8_t*)0x7fff001feee2 = t320;
    *(uint8_t*)0x7fff001feee1 = t321;
    *(uint64_t*)0x7fff001feee0 = v14626;

    // 0x1814ba6a5: mov qword ptr [rax + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v14161;

    // 0x1814ba6ac: mov qword ptr [rax + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v14436;

    // 0x1814ba6b3: mov qword ptr [rax + 0x140], r14
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v14428;

    // 0x1814ba6ba: mov qword ptr [rax + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14507;

    // 0x1814ba6e9: mov qword ptr [r10 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v14732;

    // 0x1814ba6f0: mov qword ptr [r10 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v14724;

    // 0x1814ba758: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14850;

    // 0x1803d8116: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1803d811b;

    // 0x1803d8123: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1803d8128;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t322;
    *(uint8_t*)0x7fff001feff6 = t323;
    *(uint8_t*)0x7fff001feff5 = t324;
    *(uint8_t*)0x7fff001feff4 = t325;
    *(uint8_t*)0x7fff001feff3 = t326;
    *(uint8_t*)0x7fff001feff2 = t327;
    *(uint8_t*)0x7fff001feff1 = t328;
    *(uint64_t*)0x7fff001feff0 = v15115;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v15119;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v15129;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t329;
    *(uint8_t*)0x7fff001fefde = t330;
    *(uint8_t*)0x7fff001fefdd = t331;
    *(uint8_t*)0x7fff001fefdc = t332;
    *(uint8_t*)0x7fff001fefdb = t333;
    *(uint8_t*)0x7fff001fefda = t334;
    *(uint8_t*)0x7fff001fefd9 = t335;
    *(uint64_t*)0x7fff001fefd8 = v15135;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t336;
    *(uint8_t*)0x7fff001fefd6 = t337;
    *(uint8_t*)0x7fff001fefd5 = t338;
    *(uint8_t*)0x7fff001fefd4 = t339;
    *(uint8_t*)0x7fff001fefd3 = t340;
    *(uint8_t*)0x7fff001fefd2 = t341;
    *(uint8_t*)0x7fff001fefd1 = t342;
    *(uint64_t*)0x7fff001fefd0 = v15093;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t343;
    *(uint8_t*)0x7fff001fefce = t344;
    *(uint8_t*)0x7fff001fefcd = t345;
    *(uint8_t*)0x7fff001fefcc = t346;
    *(uint8_t*)0x7fff001fefcb = t347;
    *(uint8_t*)0x7fff001fefca = t348;
    *(uint8_t*)0x7fff001fefc9 = t349;
    *(uint64_t*)0x7fff001fefc8 = v15127;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t354;
    *(uint8_t*)0x0 = t354;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t355;
    *(uint8_t*)0x0 = t355;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t356;
    *(uint8_t*)0x0 = t356;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t357;
    *(uint8_t*)0x0 = t357;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t358;
    *(uint8_t*)0x0 = t358;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t359;
    *(uint8_t*)0x0 = t359;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t360;
    *(uint8_t*)0x0 = t360;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t361;
    *(uint8_t*)0x0 = t361;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t362;
    *(uint8_t*)0x0 = t362;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t363;
    *(uint8_t*)0x0 = t363;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t364;
    *(uint8_t*)0x0 = t364;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;
```

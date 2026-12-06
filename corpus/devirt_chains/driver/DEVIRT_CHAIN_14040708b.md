# Devirtualized pseudocode — chain driver_14040708b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040708b` |
| seed | `0x89e12078faa79618` |
| insns_emulated | `1387` |
| expected_insns | `1169` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1255 |
| raw mem_writes | 1482 |
| stmts after lifting | 2737 |
| constant-only writes before fold | 1805 |
| constant-only writes after fold  | 1805 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 1098 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3080 + v3165)
    t2 = (v3082 + v3223)
    t3 = (v6271 - v6269)
    t4 = (v6291 - v6298)
    t5 = (v6308 + v6300)
    t6 = (v6322 - v6318)
    t7 = (v6365 - v6269)
    t8 = (v6367 - v6318)
    t9 = (v6318 + v6298)
   t10 = (v6938 * v6940)
   t11 = (v6940 - v6883)
   t12 = (v6942 - v6968)
   t13 = (v7102 - v6850)
   t14 = concat(extract<63:8>(v6495), 0x1)
   t15 = (v7268 + v6850)
   t16 = (v7293 + v7291)
   t17 = (v7325 - v7321)
   t18 = (v7327 + v7291)
   t19 = (v7295 - v7321)
   t20 = (v7321 + v7355)
   t21 = (v7621 - v7614)
   t22 = (v7848 - v7850)
   t23 = (v7862 + v7850)
   t24 = (v7897 + v7895)
   t25 = (v7995 - v7993)
   t26 = (v6357 - v7993)
   t27 = (v8076 - v8078)
   t28 = (v8088 + v8078)
   t29 = (v8206 * v8208)
   t30 = (v8208 - v8179)
   t31 = (v8214 - v8272)
   t32 = (v8210 - v8250)
   t33 = (v8326 - v8268)
   t34 = (v8864 * v8862)
   t35 = (v8870 >> 0x20)
   t36 = (v8879 >> 0x3c)
   t37 = (v8872 >> (zext<64>(extract<7:0>(v8881)) & 0x3f))
   t38 = (v8888 ^ v8866)
   t39 = (v8897 * v8862)
   t40 = (v8904 ^ v8860)
   t41 = (v8942 * v8908)
   t42 = (v8948 ^ v8860)
   t43 = (v8950 ^ v8944)
   t44 = (v8908 * v8895)
   t45 = (v8968 - v8964)
   t46 = (v9100 * v9098)
   t47 = (v9106 >> 0x20)
   t48 = (v9115 >> 0x3c)
   t49 = (v9108 >> (zext<64>(extract<7:0>(v9117)) & 0x3f))
   t50 = (v9124 ^ v9102)
   t51 = (v9133 * v9098)
   t52 = (v9140 ^ v9096)
   t53 = (v9131 * v9144)
   t54 = -(v9151)
   t55 = zext<?>(v9167)
   t56 = zext<?>(v9174)
   t57 = (v9191 * v9144)
   t58 = -(v9193)
   t59 = (v9209 * v9144)
   t60 = -(v9211)
   t61 = (v9227 * v9144)
   t62 = (v9233 ^ v9096)
   t63 = (v9235 ^ v9229)
   t64 = (v9265 * v9144)
   t65 = (v9271 - v9267)
   t66 = (v9355 * v9353)
   t67 = (v9361 >> 0x20)
   t68 = (v9370 >> 0x3c)
   t69 = (v9363 >> (zext<64>(extract<7:0>(v9372)) & 0x3f))
   t70 = (v9379 ^ v9357)
   t71 = (v9388 * v9353)
   t72 = (v9395 ^ v9349)
   t73 = (v9420 * v9399)
   t74 = -(v9422)
   t75 = (v9438 * v9399)
   t76 = (v9444 ^ v9349)
   t77 = (v9446 ^ v9440)
   t78 = (v9460 * v9399)
   t79 = (v9466 - v9462)
   t80 = (v9532 * v9530)
   t81 = (v9538 >> 0x20)
   t82 = (v9547 >> 0x3c)
   t83 = (v9540 >> (zext<64>(extract<7:0>(v9549)) & 0x3f))
   t84 = (v9556 ^ v9534)
   t85 = (v9563 * v9530)
   t86 = (v9570 ^ v9528)
   t87 = (v9581 * v9574)
   t88 = (v9587 ^ v9583)
   t89 = (v9596 * v9574)
   t90 = (v9602 ^ v9598)
   t91 = (v9611 * v9574)
   t92 = (v9617 ^ v9613)
   t93 = extract<63:56>(v2048)
   t94 = extract<55:48>(v2048)
   t95 = extract<47:40>(v2048)
   t96 = extract<39:32>(v2048)
   t97 = extract<31:24>(v2048)
   t98 = extract<23:16>(v2048)
   t99 = extract<15:8>(v2048)
  t100 = extract<63:56>(v2050)
  t101 = extract<55:48>(v2050)
  t102 = extract<47:40>(v2050)
  t103 = extract<39:32>(v2050)
  t104 = extract<31:24>(v2050)
  t105 = extract<23:16>(v2050)
  t106 = extract<15:8>(v2050)
  t107 = extract<63:56>(v2054)
  t108 = extract<55:48>(v2054)
  t109 = extract<47:40>(v2054)
  t110 = extract<39:32>(v2054)
  t111 = extract<31:24>(v2054)
  t112 = extract<23:16>(v2054)
  t113 = extract<15:8>(v2054)
  t114 = extract<63:56>(v2058)
  t115 = extract<55:48>(v2058)
  t116 = extract<47:40>(v2058)
  t117 = extract<39:32>(v2058)
  t118 = extract<31:24>(v2058)
  t119 = extract<23:16>(v2058)
  t120 = extract<15:8>(v2058)
  t121 = extract<63:56>(v2056)
  t122 = extract<55:48>(v2056)
  t123 = extract<47:40>(v2056)
  t124 = extract<39:32>(v2056)
  t125 = extract<31:24>(v2056)
  t126 = extract<23:16>(v2056)
  t127 = extract<15:8>(v2056)
  t128 = extract<63:56>(v2051)
  t129 = extract<55:48>(v2051)
  t130 = extract<47:40>(v2051)
  t131 = extract<39:32>(v2051)
  t132 = extract<31:24>(v2051)
  t133 = extract<23:16>(v2051)
  t134 = extract<15:8>(v2051)
  t135 = extract<63:56>(v2053)
  t136 = extract<55:48>(v2053)
  t137 = extract<47:40>(v2053)
  t138 = extract<39:32>(v2053)
  t139 = extract<31:24>(v2053)
  t140 = extract<23:16>(v2053)
  t141 = extract<15:8>(v2053)
  t142 = extract<63:56>(v2055)
  t143 = extract<55:48>(v2055)
  t144 = extract<47:40>(v2055)
  t145 = extract<39:32>(v2055)
  t146 = extract<31:24>(v2055)
  t147 = extract<23:16>(v2055)
  t148 = extract<15:8>(v2055)
  t149 = extract<63:56>(v2057)
  t150 = extract<55:48>(v2057)
  t151 = extract<47:40>(v2057)
  t152 = extract<39:32>(v2057)
  t153 = extract<31:24>(v2057)
  t154 = extract<23:16>(v2057)
  t155 = extract<15:8>(v2057)
  t156 = extract<63:56>(v2403)
  t157 = extract<55:48>(v2403)
  t158 = extract<47:40>(v2403)
  t159 = extract<39:32>(v2403)
  t160 = extract<31:24>(v2403)
  t161 = extract<23:16>(v2403)
  t162 = extract<15:8>(v2403)
  t163 = extract<63:56>(v2059)
  t164 = extract<55:48>(v2059)
  t165 = extract<47:40>(v2059)
  t166 = extract<39:32>(v2059)
  t167 = extract<31:24>(v2059)
  t168 = extract<23:16>(v2059)
  t169 = extract<15:8>(v2059)
  t170 = extract<63:56>(v2049)
  t171 = extract<55:48>(v2049)
  t172 = extract<47:40>(v2049)
  t173 = extract<39:32>(v2049)
  t174 = extract<31:24>(v2049)
  t175 = extract<23:16>(v2049)
  t176 = extract<15:8>(v2049)
  t177 = extract<63:56>(v2805)
  t178 = extract<55:48>(v2805)
  t179 = extract<47:40>(v2805)
  t180 = extract<39:32>(v2805)
  t181 = extract<31:24>(v2805)
  t182 = extract<23:16>(v2805)
  t183 = extract<15:8>(v2805)
  t184 = extract<63:56>(v2818)
  t185 = extract<55:48>(v2818)
  t186 = extract<47:40>(v2818)
  t187 = extract<39:32>(v2818)
  t188 = extract<31:24>(v2818)
  t189 = extract<23:16>(v2818)
  t190 = extract<15:8>(v2818)
  t191 = extract<63:56>(v2961)
  t192 = extract<55:48>(v2961)
  t193 = extract<47:40>(v2961)
  t194 = extract<39:32>(v2961)
  t195 = extract<31:24>(v2961)
  t196 = extract<23:16>(v2961)
  t197 = extract<15:8>(v2961)
  t198 = extract<63:56>(v3002)
  t199 = extract<55:48>(v3002)
  t200 = extract<47:40>(v3002)
  t201 = extract<39:32>(v3002)
  t202 = extract<31:24>(v3002)
  t203 = extract<23:16>(v3002)
  t204 = extract<15:8>(v3002)
  t205 = extract<63:56>(v3028)
  t206 = extract<55:48>(v3028)
  t207 = extract<47:40>(v3028)
  t208 = extract<39:32>(v3028)
  t209 = extract<31:24>(v3028)
  t210 = extract<23:16>(v3028)
  t211 = extract<15:8>(v3028)
  t212 = extract<63:56>(v3041)
  t213 = extract<55:48>(v3041)
  t214 = extract<47:40>(v3041)
  t215 = extract<39:32>(v3041)
  t216 = extract<31:24>(v3041)
  t217 = extract<23:16>(v3041)
  t218 = extract<15:8>(v3041)
  t219 = extract<63:56>(v3054)
  t220 = extract<55:48>(v3054)
  t221 = extract<47:40>(v3054)
  t222 = extract<39:32>(v3054)
  t223 = extract<31:24>(v3054)
  t224 = extract<23:16>(v3054)
  t225 = extract<15:8>(v3054)
  t226 = extract<63:56>(v3067)
  t227 = extract<55:48>(v3067)
  t228 = extract<47:40>(v3067)
  t229 = extract<39:32>(v3067)
  t230 = extract<31:24>(v3067)
  t231 = extract<23:16>(v3067)
  t232 = extract<15:8>(v3067)
  t233 = extract<63:56>(v3184)
  t234 = extract<55:48>(v3184)
  t235 = extract<47:40>(v3184)
  t236 = extract<39:32>(v3184)
  t237 = extract<31:24>(v3184)
  t238 = extract<23:16>(v3184)
  t239 = extract<15:8>(v3184)
  t240 = extract<63:56>(v3242)
  t241 = extract<55:48>(v3242)
  t242 = extract<47:40>(v3242)
  t243 = extract<39:32>(v3242)
  t244 = extract<31:24>(v3242)
  t245 = extract<23:16>(v3242)
  t246 = extract<15:8>(v3242)
  t247 = extract<63:56>(v6495)
  t248 = extract<55:48>(v6495)
  t249 = extract<47:40>(v6495)
  t250 = extract<39:32>(v6495)
  t251 = extract<31:24>(v6495)
  t252 = extract<23:16>(v6495)
  t253 = extract<15:8>(v6495)
  t254 = extract<63:56>(v7272)
  t255 = extract<55:48>(v7272)
  t256 = extract<47:40>(v7272)
  t257 = extract<39:32>(v7272)
  t258 = extract<31:24>(v7272)
  t259 = extract<23:16>(v7272)
  t260 = extract<15:8>(v7272)
  t261 = extract<63:56>(v7403)
  t262 = extract<55:48>(v7403)
  t263 = extract<47:40>(v7403)
  t264 = extract<39:32>(v7403)
  t265 = extract<31:24>(v7403)
  t266 = extract<23:16>(v7403)
  t267 = extract<15:8>(v7403)
  t268 = extract<63:56>(v7866)
  t269 = extract<55:48>(v7866)
  t270 = extract<47:40>(v7866)
  t271 = extract<39:32>(v7866)
  t272 = extract<31:24>(v7866)
  t273 = extract<23:16>(v7866)
  t274 = extract<15:8>(v7866)
  t275 = extract<63:56>(v8057)
  t276 = extract<55:48>(v8057)
  t277 = extract<47:40>(v8057)
  t278 = extract<39:32>(v8057)
  t279 = extract<31:24>(v8057)
  t280 = extract<23:16>(v8057)
  t281 = extract<15:8>(v8057)
  t282 = extract<63:56>(v8092)
  t283 = extract<55:48>(v8092)
  t284 = extract<47:40>(v8092)
  t285 = extract<39:32>(v8092)
  t286 = extract<31:24>(v8092)
  t287 = extract<23:16>(v8092)
  t288 = extract<15:8>(v8092)
  t289 = extract<63:56>(v8736)
  t290 = extract<55:48>(v8736)
  t291 = extract<47:40>(v8736)
  t292 = extract<39:32>(v8736)
  t293 = extract<31:24>(v8736)
  t294 = extract<23:16>(v8736)
  t295 = extract<15:8>(v8736)
  t296 = extract<63:56>(v8744)
  t297 = extract<55:48>(v8744)
  t298 = extract<47:40>(v8744)
  t299 = extract<39:32>(v8744)
  t300 = extract<31:24>(v8744)
  t301 = extract<23:16>(v8744)
  t302 = extract<15:8>(v8744)
  t303 = extract<63:56>(v8776)
  t304 = extract<55:48>(v8776)
  t305 = extract<47:40>(v8776)
  t306 = extract<39:32>(v8776)
  t307 = extract<31:24>(v8776)
  t308 = extract<23:16>(v8776)
  t309 = extract<15:8>(v8776)
  t310 = extract<63:56>(v8774)
  t311 = extract<55:48>(v8774)
  t312 = extract<47:40>(v8774)
  t313 = extract<39:32>(v8774)
  t314 = extract<31:24>(v8774)
  t315 = extract<23:16>(v8774)
  t316 = extract<15:8>(v8774)
  t317 = extract<63:56>(v8760)
  t318 = extract<55:48>(v8760)
  t319 = extract<47:40>(v8760)
  t320 = extract<39:32>(v8760)
  t321 = extract<31:24>(v8760)
  t322 = extract<23:16>(v8760)
  t323 = extract<15:8>(v8760)
  t324 = extract<63:56>(v8758)
  t325 = extract<55:48>(v8758)
  t326 = extract<47:40>(v8758)
  t327 = extract<39:32>(v8758)
  t328 = extract<31:24>(v8758)
  t329 = extract<23:16>(v8758)
  t330 = extract<15:8>(v8758)
  t331 = extract<63:56>(v8957)
  t332 = extract<55:48>(v8957)
  t333 = extract<47:40>(v8957)
  t334 = extract<39:32>(v8957)
  t335 = extract<31:24>(v8957)
  t336 = extract<23:16>(v8957)
  t337 = extract<15:8>(v8957)
  t338 = extract<63:56>(v8964)
  t339 = extract<55:48>(v8964)
  t340 = extract<47:40>(v8964)
  t341 = extract<39:32>(v8964)
  t342 = extract<31:24>(v8964)
  t343 = extract<23:16>(v8964)
  t344 = extract<15:8>(v8964)
  t345 = (extract<31:0>(v9144) * 0xcdddc476)
  t346 = (v9167 ^ 0xffffffff)
  t347 = (v9174 - 0xe2eaae55)
  t348 = extract<63:56>(v9157)
  t349 = extract<55:48>(v9157)
  t350 = extract<47:40>(v9157)
  t351 = extract<39:32>(v9157)
  t352 = extract<31:24>(v9157)
  t353 = extract<23:16>(v9157)
  t354 = extract<15:8>(v9157)
  t355 = extract<63:56>(v9096)
  t356 = extract<55:48>(v9096)
  t357 = extract<47:40>(v9096)
  t358 = extract<39:32>(v9096)
  t359 = extract<31:24>(v9096)
  t360 = extract<23:16>(v9096)
  t361 = extract<15:8>(v9096)
  t362 = extract<63:56>(v9168)
  t363 = extract<55:48>(v9168)
  t364 = extract<47:40>(v9168)
  t365 = extract<39:32>(v9168)
  t366 = extract<31:24>(v9167)
  t367 = extract<23:16>(v9167)
  t368 = extract<15:8>(v9167)
  t369 = extract<63:56>(v9349)
  t370 = extract<55:48>(v9349)
  t371 = extract<47:40>(v9349)
  t372 = extract<39:32>(v9349)
  t373 = extract<31:24>(v9349)
  t374 = extract<23:16>(v9349)
  t375 = extract<15:8>(v9349)
  t376 = extract<63:56>(v9399)
  t377 = extract<55:48>(v9399)
  t378 = extract<47:40>(v9399)
  t379 = extract<39:32>(v9399)
  t380 = extract<31:24>(v9399)
  t381 = extract<23:16>(v9399)
  t382 = extract<15:8>(v9399)
  t383 = (v9604 & v9589)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fa62cd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ffa34d: mov rbp, rsp
    rbp = v2770;

    // 0x141ffa357: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141ffa362: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141ffa36b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141ffa37d: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141ffa385: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141ffa3be: mov rdi, rsi
    rdi = v2888;

    // 0x141ffa3cb: mov rdx, rax
    rdx = v2894;

    // 0x141ffa3de: imul rsi, rdi
    rsi = v2914;

    // 0x141ffa402: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141ffa40b: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141ffa431: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141ffa440: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141ffa44c: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141ffa45b: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141ffa46a: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141ffa479: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141ffa488: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141ffa490: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141ffa4d0: mov rsi, r15
    rsi = v2844;

    // 0x141ffa4ea: mov r9, rsi
    r9 = v3135;

    // 0x141ffa4f7: add r10, r9
    r10 = t1;

    // 0x141ffa51f: add r8, rsi
    r8 = t2;

    // 0x141ffa529: mov r10, rdi
    r10 = v2890;

    // 0x141ffa530: imul rcx, rdi
    rcx = v3125;

    // 0x141ffa598: mov r13, r9
    r13 = v3380;

    // 0x141ffa5ab: sub rdx, r8
    rdx = v3393;

    // 0x141ffa5be: add rcx, r8
    rcx = v3419;

    // 0x141ffa5c5: add rcx, r9
    rcx = v3427;

    // 0x141ffa5f2: imul r8, r10
    r8 = v3475;

    // 0x141ffa607: mov r14, rbx
    r14 = v2974;

    // 0x141ffa638: sub r9, rbx
    r9 = v3546;

    // 0x141ffa64e: add rdx, rbx
    rdx = v3584;

    // 0x141ffa669: add r8, r10
    r8 = v3602;

    // 0x141ffa687: mov rcx, rax
    rcx = v2894;

    // 0x141ffa6a1: imul r8, rcx
    r8 = v3667;

    // 0x141ffa6c8: mov r8, rax
    r8 = v2894;

    // 0x141ffa6db: imul r9, rcx
    r9 = v3729;

    // 0x141ffa6ef: mov rdx, qword ptr [r8 + rdx]
    rdx = v2953;

    // 0x141ffa707: mov r8, rax
    r8 = v2894;

    // 0x141ffa71a: imul r9, rcx
    r9 = v3793;

    // 0x141ffa72e: mov rdx, qword ptr [r8 + rdx]
    rdx = v2953;

    // 0x141ffa746: mov r8, rax
    r8 = v2894;

    // 0x141ffa759: imul r9, rcx
    r9 = v3857;

    // 0x141ffa76d: mov rdx, qword ptr [r8 + rdx]
    rdx = v2953;

    // 0x141ffa785: mov r8, rax
    r8 = v2894;

    // 0x141ffa798: imul r9, rcx
    r9 = v3921;

    // 0x141ffa7ac: mov r9, qword ptr [rbp - 0x90]
    r9 = v3165;

    // 0x141ffa7cb: mov rdx, rax
    rdx = v2894;

    // 0x141ffa7de: imul r8, rcx
    r8 = v3993;

    // 0x141ffa7f9: mov rdx, rax
    rdx = v2894;

    // 0x141ffa80c: imul r8, rcx
    r8 = v4053;

    // 0x141ffa82a: mov rdx, rax
    rdx = v2894;

    // 0x141ffa83d: imul r8, rcx
    r8 = v4113;

    // 0x141ffa86f: imul rdx, rcx
    rdx = v4182;

    // 0x141ffa88a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3015;

    // 0x141ffa88e: mov r10, rdi
    r10 = v4223;

    // 0x141ffa891: xor r10, r8
    r10 = v4221;

    // 0x141ffa898: mov rdx, r10
    rdx = v4234;

    // 0x141ffa8a6: mov r9, r10
    r9 = v4234;

    // 0x141ffa8c4: mov r10, rdi
    r10 = v4223;

    // 0x141ffa8c7: xor r10, r8
    r10 = v4295;

    // 0x141ffa8ce: mov rdx, r10
    rdx = v4306;

    // 0x141ffa8d5: mov rbx, r10
    rbx = v4306;

    // 0x141ffa903: mov rbx, rdi
    rbx = v4223;

    // 0x141ffa906: xor rbx, r10
    rbx = v4367;

    // 0x141ffa90d: mov rdx, rbx
    rdx = v4378;

    // 0x141ffa914: mov r14, rbx
    r14 = v4378;

    // 0x141ffa942: mov r14, rdi
    r14 = v4223;

    // 0x141ffa945: xor r14, rbx
    r14 = v4438;

    // 0x141ffa94c: mov rdx, r14
    rdx = v4449;

    // 0x141ffa953: mov r15, r14
    r15 = v4449;

    // 0x141ffa989: mov r14, rdi
    r14 = v4223;

    // 0x141ffa98c: xor r14, r10
    r14 = v4525;

    // 0x141ffa993: mov rdx, r14
    rdx = v4536;

    // 0x141ffa99a: mov r15, r14
    r15 = v4536;

    // 0x141ffa9a4: shr r15, cl
    r15 = v4553;

    // 0x141ffa9c3: mov rsi, rcx
    rsi = v4604;

    // 0x141ffa9d0: mov r10, rdi
    r10 = v4223;

    // 0x141ffa9d3: xor r10, r9
    r10 = v4608;

    // 0x141ffa9da: mov rdx, r10
    rdx = v4619;

    // 0x141ffa9e8: mov r14, r10
    r14 = v4619;

    // 0x141ffa9f2: shr r14, cl
    r14 = v4653;

    // 0x141ffaa0f: mov rbx, rdi
    rbx = v4223;

    // 0x141ffaa12: xor rbx, r10
    rbx = v4698;

    // 0x141ffaa19: mov rdx, rbx
    rdx = v4709;

    // 0x141ffaa20: mov r9, rbx
    r9 = v4709;

    // 0x141ffaa4e: mov r14, rdi
    r14 = v4223;

    // 0x141ffaa51: xor r14, rbx
    r14 = v4769;

    // 0x141ffaa58: mov rdx, r14
    rdx = v4780;

    // 0x141ffaa5f: mov r15, r14
    r15 = v4780;

    // 0x141ffaa87: mov r13, r11
    r13 = v2846;

    // 0x141ffaa96: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2890;

    // 0x141ffaaaa: sub rbx, r8
    rbx = v4881;

    // 0x141ffaab4: imul rbx, rdx
    rbx = v4891;

    // 0x141ffaac9: mov r11, rdi
    r11 = v4223;

    // 0x141ffaacc: mov r15, rdi
    r15 = v4223;

    // 0x141ffaacf: xor r15, r14
    r15 = v4912;

    // 0x141ffaad6: mov rdx, r15
    rdx = v4925;

    // 0x141ffaae4: mov r12, r15
    r12 = v4925;

    // 0x141ffab19: mov rsi, rdx
    rsi = v5010;

    // 0x141ffab2a: mov r10, r11
    r10 = v4914;

    // 0x141ffab2d: xor r10, rdi
    r10 = v5030;

    // 0x141ffab34: mov rdx, r10
    rdx = v5041;

    // 0x141ffab3b: mov r14, r10
    r14 = v5041;

    // 0x141ffab45: shr r14, cl
    r14 = v5058;

    // 0x141ffab52: add rbx, r8
    rbx = v4899;

    // 0x141ffab69: add rax, rbx
    rax = v5092;

    // 0x141ffab6c: mov r10, rax
    r10 = v5122;

    // 0x141ffab79: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3823;

    // 0x141ffab80: mov r9, r11
    r9 = v5134;

    // 0x141ffab8a: mov rdx, r9
    rdx = v5145;

    // 0x141ffab98: mov r8, r9
    r8 = v5145;

    // 0x141ffabb6: mov r9, r11
    r9 = v5134;

    // 0x141ffabc0: mov rdx, r9
    rdx = v5217;

    // 0x141ffabc7: mov rbx, r9
    rbx = v5217;

    // 0x141ffabf5: mov rbx, r11
    rbx = v5134;

    // 0x141ffabff: mov rdx, rbx
    rdx = v5288;

    // 0x141ffac06: mov r14, rbx
    r14 = v5288;

    // 0x141ffac2d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3311;

    // 0x141ffac67: mov r14, r11
    r14 = v5134;

    // 0x141ffac6a: mov r12, r11
    r12 = v5134;

    // 0x141ffac74: mov rdx, r14
    rdx = v5430;

    // 0x141ffac7b: mov r15, r14
    r15 = v5430;

    // 0x141ffacae: mov r11, rcx
    r11 = v5515;

    // 0x141ffacbb: mov r9, r12
    r9 = v5421;

    // 0x141ffacc5: mov rdx, r9
    rdx = v5530;

    // 0x141ffaccc: mov r14, r9
    r14 = v5530;

    // 0x141ffacf7: mov rsi, r14
    rsi = v5594;

    // 0x141ffacfd: mov r10, rdi
    r10 = v5393;

    // 0x141ffad04: sub rsi, rdi
    rsi = v5614;

    // 0x141ffad20: mov r14, r15
    r14 = v5645;

    // 0x141ffad23: xor r14, rbx
    r14 = v5649;

    // 0x141ffad2a: mov rax, r14
    rax = v5660;

    // 0x141ffad31: mov rdi, r13
    rdi = v4844;

    // 0x141ffad40: mov r8, r14
    r8 = v5660;

    // 0x141ffad64: mov r12, r15
    r12 = v5645;

    // 0x141ffad67: xor r12, rsi
    r12 = v5733;

    // 0x141ffad6e: mov rax, r12
    rax = v5744;

    // 0x141ffad75: mov r13, r12
    r13 = v5744;

    // 0x141ffad94: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3382;

    // 0x141ffada5: add r14, qword ptr [rbp - 0x18]
    r14 = v5130;

    // 0x141ffade3: mov rbx, r15
    rbx = v5645;

    // 0x141ffade6: xor rbx, rsi
    rbx = v5874;

    // 0x141ffaded: mov rax, rbx
    rax = v5885;

    // 0x141ffadf4: mov r13, rbx
    r13 = v5885;

    // 0x141ffae1d: mov rax, rcx
    rax = v5953;

    // 0x141ffae31: mov r13, r15
    r13 = v5645;

    // 0x141ffae3b: xor r13, rdi
    r13 = v5968;

    // 0x141ffae42: mov rsi, r13
    rsi = v5990;

    // 0x141ffae49: mov rbx, r13
    rbx = v5990;

    // 0x141ffae8a: xor r15, rax
    r15 = v6083;

    // 0x141ffae91: mov rsi, r15
    rsi = v6092;

    // 0x141ffae98: mov r11, r15
    r11 = v6092;

    // 0x141ffaeb6: mov rax, r11
    rax = v6136;

    // 0x141ffaebd: sub rax, qword ptr [rbp - 0x28]
    rax = v6156;

    // 0x141ffaec1: sub rax, r9
    rax = v6164;

    // 0x141ffaec4: sub rax, r12
    rax = v6172;

    // 0x141ffaedb: add r14, r12
    r14 = v6198;

    // 0x141ffaef5: mov r10, rdx
    r10 = v6226;

    // 0x141ffaefc: add rax, rcx
    rax = v6216;

    // 0x141ffaf03: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3054;

    // 0x141ffaf0a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2805;

    // 0x141ffaf0e: sub rdi, r9
    rdi = t3;

    // 0x141ffaf11: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4669;

    // 0x141ffaf26: mov r8, qword ptr [rbp - 0x70]
    r8 = v4844;

    // 0x141ffaf2d: lea rax, [r9 + rcx]
    rax = v6269;

    // 0x141ffaf31: sub rsi, rax
    rsi = t4;

    // 0x141ffaf3e: add rdx, rsi
    rdx = t5;

    // 0x141ffaf41: imul rdx, qword ptr [rbp - 0x80]
    rdx = v6310;

    // 0x141ffaf46: sub rdi, rcx
    rdi = v6273;

    // 0x141ffaf49: sub rdi, rdx
    rdi = t6;

    // 0x141ffaf6a: mov rsi, r11
    rsi = v6357;

    // 0x141ffaf6d: sub rsi, r9
    rsi = t7;

    // 0x141ffaf70: sub rsi, rdx
    rsi = t8;

    // 0x141ffaf73: sub rsi, rcx
    rsi = v6375;

    // 0x141ffaf76: add rdx, rax
    rdx = t9;

    // 0x141ffaf79: mov rax, qword ptr [rbp - 0x38]
    rax = v5380;

    // 0x141ffaf7d: or rax, qword ptr [rbp - 0xa0]
    rax = v5565;

    // 0x141ffaf88: mov r8, rax
    r8 = v6401;

    // 0x141ffaf8b: or r8, qword ptr [rbp - 0x10]
    r8 = v5010;

    // 0x141ffaf93: mov rcx, rdi
    rcx = v6330;

    // 0x141ffaf96: mov rax, rdi
    rax = v6330;

    // 0x141ffaf9d: sub rsi, rax
    rsi = v6383;

    // 0x141ffafa0: sub rcx, rax
    rcx = v6439;

    // 0x141ffafa3: add rdx, rax
    rdx = v6391;

    // 0x141ffafab: sub rcx, rsi
    rcx = v6455;

    // 0x141ffafae: add rdx, rsi
    rdx = v6463;

    // 0x141ffafb5: add rdx, rcx
    rdx = v6483;

    // 0x141ffafbd: mov r15, qword ptr [rbp - 0x40]
    r15 = v3015;

    // 0x141ffafc1: mov r8, r15
    r8 = v6505;

    // 0x141ffafc7: mov rax, r15
    rax = v6505;

    // 0x141ffafd8: mov r13, r9
    r13 = v6532;

    // 0x141ffafe6: add r13, r12
    r13 = v6545;

    // 0x141ffaff0: mov rsi, rcx
    rsi = v6557;

    // 0x141ffaff7: add rsi, r13
    rsi = v6549;

    // 0x141ffb014: mov rbx, rsi
    rbx = v6570;

    // 0x141ffb01a: add rbx, rbx
    rbx = v6598;

    // 0x141ffb01d: add rsi, r10
    rsi = v6594;

    // 0x141ffb020: mov r14, rsi
    r14 = v6613;

    // 0x141ffb023: sub rsi, rbx
    rsi = v6613;

    // 0x141ffb06a: mov r8, rdi
    r8 = v6587;

    // 0x141ffb0a4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4013;

    // 0x141ffb0a8: mov r14, qword ptr [rax + rcx]
    r14 = v2953;

    // 0x141ffb0b6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4073;

    // 0x141ffb0bd: mov rax, qword ptr [rax + rcx]
    rax = v2953;

    // 0x141ffb0cf: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4144;

    // 0x141ffb0d6: mov rcx, qword ptr [rax + rcx]
    rcx = v2953;

    // 0x141ffb11b: mov r13, qword ptr [rbp - 0x30]
    r13 = v6421;

    // 0x141ffb11f: or r13, r10
    r13 = v6922;

    // 0x141ffb12c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2818;

    // 0x141ffb130: imul rax, rbx
    rax = t10;

    // 0x141ffb134: sub rbx, r8
    rbx = t11;

    // 0x141ffb13b: mov r15, rsi
    r15 = v6901;

    // 0x141ffb141: add r8, rbx
    r8 = v6883;

    // 0x141ffb144: sub r15, rbx
    r15 = v6960;

    // 0x141ffb147: mov r9, qword ptr [rbp - 0x20]
    r9 = v5834;

    // 0x141ffb14f: sub rax, r8
    rax = t12;

    // 0x141ffb152: add r8, r15
    r8 = v6968;

    // 0x141ffb155: sub rax, r15
    rax = v6990;

    // 0x141ffb158: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6226;

    // 0x141ffb160: add rax, r8
    rax = v6998;

    // 0x141ffb163: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2831;

    // 0x141ffb16a: mov r15, qword ptr [rbp - 0x38]
    r15 = v6401;

    // 0x141ffb175: sub rsi, r14
    rsi = v7044;

    // 0x141ffb178: mov r8, r9
    r8 = v6984;

    // 0x141ffb17f: add rsi, r14
    rsi = v7040;

    // 0x141ffb182: add rdi, rsi
    rdi = v7028;

    // 0x141ffb18c: add rsi, rdi
    rsi = v7074;

    // 0x141ffb18f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2961;

    // 0x141ffb193: sub rdi, rcx
    rdi = t13;

    // 0x141ffb196: mov r9, rbx
    r9 = v7014;

    // 0x141ffb199: or r9, r8
    r9 = v7060;

    // 0x141ffb19c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5497;

    // 0x141ffb1b4: mov rbx, qword ptr [rbp - 0x110]
    rbx = v4202;

    // 0x141ffb1bb: mov r8, qword ptr [r8 + rbx]
    r8 = v2953;

    // 0x141ffb1c3: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2673;

    // 0x141ffb1ca: mov r8, qword ptr [rbp - 0x18]
    r8 = v6250;

    // 0x141ffb1e0: mov dl, byte ptr [rbp - 3]
    rdx = t14;

    // 0x141ffb1f3: or rax, r9
    rax = v7222;

    // 0x141ffb1fa: mov rsi, r9
    rsi = v7114;

    // 0x141ffb201: mov rdx, rdi
    rdx = v7104;

    // 0x141ffb204: imul rdx, rax
    rdx = v7266;

    // 0x141ffb208: add rdx, rcx
    rdx = t15;

    // 0x141ffb219: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3184;

    // 0x141ffb220: add rdi, rdx
    rdi = t16;

    // 0x141ffb223: mov r9, qword ptr [rbp - 0x88]
    r9 = v4669;

    // 0x141ffb22a: or r9, qword ptr [rbp - 0x80]
    r9 = v4863;

    // 0x141ffb22e: or r9, qword ptr [rbp - 0x10]
    r9 = v7305;

    // 0x141ffb232: mov rcx, r9
    rcx = v7312;

    // 0x141ffb235: imul rcx, rdi
    rcx = v7295;

    // 0x141ffb239: mov r8, qword ptr [rbp - 0x90]
    r8 = v3953;

    // 0x141ffb240: sub r8, rcx
    r8 = t17;

    // 0x141ffb243: add r8, rdx
    r8 = t18;

    // 0x141ffb246: mov rdx, r8
    rdx = v7335;

    // 0x141ffb262: sub rdi, rcx
    rdi = t19;

    // 0x141ffb265: sub rdi, rdx
    rdi = v7367;

    // 0x141ffb268: add rcx, r8
    rcx = t20;

    // 0x141ffb26b: add rcx, rdx
    rcx = v7383;

    // 0x141ffb272: add rcx, rdi
    rcx = v7391;

    // 0x141ffb27f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2989;

    // 0x141ffb28e: mov r15, qword ptr [rbp - 0x140]
    r15 = v2976;

    // 0x141ffb2a1: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3382;

    // 0x141ffb2ae: mov rax, qword ptr [rbp - 0xc8]
    rax = v5953;

    // 0x141ffb2b9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4844;

    // 0x141ffb2c4: imul r15, rax
    r15 = v7429;

    // 0x141ffb2c8: mul rdi
    rax = v7417;

    // 0x141ffb2cb: or rdx, r15
    rdx = v7491;

    // 0x141ffb2f3: mov r12, rsi
    r12 = v7468;

    // 0x141ffb310: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2844;

    // 0x141ffb331: mov r15, qword ptr [rbp - 0x150]
    r15 = v3002;

    // 0x141ffb338: sub r15, rcx
    r15 = t21;

    // 0x141ffb342: sub rdx, r13
    rdx = v7635;

    // 0x141ffb352: add rcx, r13
    rcx = v7614;

    // 0x141ffb355: mov rdx, r15
    rdx = v7623;

    // 0x141ffb358: sub rdx, r13
    rdx = v7669;

    // 0x141ffb35b: mov r13, qword ptr [rbp - 0x20]
    r13 = v5834;

    // 0x141ffb363: add rcx, rbx
    rcx = v7661;

    // 0x141ffb366: sub rdx, rbx
    rdx = v7671;

    // 0x141ffb369: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6226;

    // 0x141ffb371: add rdx, rcx
    rdx = v7685;

    // 0x141ffb391: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3015;

    // 0x141ffb39c: mov r15, qword ptr [rbp - 0x38]
    r15 = v6401;

    // 0x141ffb3a0: or r9, r15
    r9 = v7312;

    // 0x141ffb3a3: imul r9, rdx
    r9 = v7758;

    // 0x141ffb3aa: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5645;

    // 0x141ffb3b1: sub rdx, r9
    rdx = v7787;

    // 0x141ffb3b8: sub rcx, r9
    rcx = v7754;

    // 0x141ffb3bb: sub rcx, rdx
    rcx = v7801;

    // 0x141ffb3be: add rdx, r9
    rdx = v7779;

    // 0x141ffb3c5: add rdx, rcx
    rdx = v7825;

    // 0x141ffb3cf: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3028;

    // 0x141ffb3d6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6833;

    // 0x141ffb3da: sub rcx, rdx
    rcx = t22;

    // 0x141ffb3dd: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7235;

    // 0x141ffb3e1: imul rcx, rdi
    rcx = v7852;

    // 0x141ffb3e5: add rcx, rdx
    rcx = t23;

    // 0x141ffb3ef: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3223;

    // 0x141ffb407: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3242;

    // 0x141ffb40e: add rdx, rcx
    rdx = t24;

    // 0x141ffb411: or r10, qword ptr [rbp - 0x10]
    r10 = v5010;

    // 0x141ffb419: sub rsi, r10
    rsi = v7887;

    // 0x141ffb423: sub rdx, r10
    rdx = v7899;

    // 0x141ffb426: sub rdx, rsi
    rdx = v7938;

    // 0x141ffb42e: add r10, rax
    r10 = v7589;

    // 0x141ffb431: add r10, rsi
    r10 = v7958;

    // 0x141ffb434: add r10, rdx
    r10 = v7966;

    // 0x141ffb43e: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3041;

    // 0x141ffb445: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3759;

    // 0x141ffb44c: sub rdx, rcx
    rdx = t25;

    // 0x141ffb453: sub r11, rcx
    r11 = t26;

    // 0x141ffb456: sub r11, rdx
    r11 = v8009;

    // 0x141ffb45d: add r11, rdx
    r11 = v8005;

    // 0x141ffb460: add rcx, r11
    rcx = v7993;

    // 0x141ffb46a: add r11, rcx
    r11 = v8037;

    // 0x141ffb474: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3054;

    // 0x141ffb47b: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3887;

    // 0x141ffb482: sub rcx, rdx
    rcx = t27;

    // 0x141ffb485: imul rcx, rdi
    rcx = v8080;

    // 0x141ffb489: add rcx, rdx
    rcx = t28;

    // 0x141ffb49d: mov rdi, r12
    rdi = v7558;

    // 0x141ffb4c4: mov r8, r12
    r8 = v7558;

    // 0x141ffb4ff: mov r9, qword ptr [rbp - 0x180]
    r9 = v3067;

    // 0x141ffb506: imul r8, r9
    r8 = t29;

    // 0x141ffb50a: sub r9, rdx
    r9 = t30;

    // 0x141ffb516: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4669;

    // 0x141ffb521: add rdx, rcx
    rdx = v8179;

    // 0x141ffb527: mov r10, qword ptr [rbp - 0x80]
    r10 = v4863;

    // 0x141ffb52b: imul rax, r10
    rax = v8258;

    // 0x141ffb52f: add rcx, rax
    rcx = v8268;

    // 0x141ffb532: sub r9, rcx
    r9 = t31;

    // 0x141ffb540: sub rsi, r9
    rsi = v8300;

    // 0x141ffb550: sub r8, rdx
    r8 = t32;

    // 0x141ffb556: sub r8, rax
    r8 = t33;

    // 0x141ffb559: add rdx, r9
    rdx = v8334;

    // 0x141ffb55c: sub r8, r9
    r8 = v8342;

    // 0x141ffb563: add rdx, rcx
    rdx = v8350;

    // 0x141ffb566: sub r8, rcx
    r8 = v8358;

    // 0x141ffb56d: add r8, rdx
    r8 = v8370;

    // 0x141ffb577: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x141ffb57e: mov rax, qword ptr [rbp - 0xf0]
    rax = v6136;

    // 0x141ffb588: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7134;

    // 0x141ffb58f: mov rdx, rax
    rdx = v8423;

    // 0x141ffb5a3: add rax, rsi
    rax = v8421;

    // 0x141ffb5da: mov r8, qword ptr [rbp - 0x178]
    r8 = v2974;

    // 0x141ffb5e4: mov rdx, rcx
    rdx = v8503;

    // 0x141ffb5f4: add rcx, rax
    rcx = v8515;

    // 0x141ffb608: mov rdi, r10
    rdi = v8266;

    // 0x141ffb60b: imul rax, r10
    rax = v8542;

    // 0x141ffb619: imul rdi, rcx
    rdi = v8550;

    // 0x141ffb62f: sub rdi, rcx
    rdi = v8552;

    // 0x141ffb643: sub rdi, rdx
    rdi = v8570;

    // 0x141ffb657: sub rdi, rsi
    rdi = v8592;

    // 0x141ffb65a: mov r9, rdi
    r9 = v8614;

    // 0x141ffb671: add rax, rcx
    rax = v8638;

    // 0x141ffb674: add rax, rdx
    rax = v8646;

    // 0x141ffb677: add rax, rsi
    rax = v8654;

    // 0x141ffb67a: add rax, rdi
    rax = v8662;

    // 0x141ffb68e: mov r12, r14
    r12 = v7147;

    // 0x141ffb698: pop rbp
    rbp = v2057;

    // 0x140487be0: mov rsp, r12
    rsp = v8696;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6495;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7020;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7094;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7272;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7403;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7707;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7829;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7866;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7974;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8057;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8092;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8390;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023595: mov rsi, rdx
    rsi = v8780;

    // 0x140023598: mov rax, rcx
    rax = v8724;

    // 0x1400235a5: mov r10, rcx
    r10 = v8724;

    // 0x1400235a8: imul r10, rdx
    r10 = t34;

    // 0x1400235ac: mov rbx, r10
    rbx = v8866;

    // 0x1400235af: shr rbx, 0x20
    rbx = t35;

    // 0x1400235b3: mov rcx, r10
    rcx = v8866;

    // 0x1400235b6: shr rcx, 0x3c
    rcx = t36;

    // 0x1400235ba: shr rbx, cl
    rbx = t37;

    // 0x1400235c7: xor rbx, r10
    rbx = t38;

    // 0x1400235ca: imul rbx, rdx
    rbx = t39;

    // 0x1400235ce: xor rbx, rax
    rbx = t40;

    // 0x1400235ee: imul rdx, rbx
    rdx = t41;

    // 0x1400235fc: xor rdi, rax
    rdi = t42;

    // 0x1400235ff: xor rdi, rdx
    rdi = t43;

    // 0x140023602: imul rbx, rcx
    rbx = t44;

    // 0x14002360d: sub rax, rbx
    rax = t45;

    // 0x140023610: mov rcx, rdi
    rcx = v8957;

    // 0x1400bd968: mov rsi, rcx
    rsi = v8978;

    // 0x1400bd975: mov rdx, rcx
    rdx = v8978;

    // 0x1400bd978: imul rdx, rax
    rdx = t46;

    // 0x1400bd97c: mov r15, rdx
    r15 = v9102;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t47;

    // 0x1400bd983: mov rcx, rdx
    rcx = v9102;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t48;

    // 0x1400bd98a: shr r15, cl
    r15 = t49;

    // 0x1400bd997: xor r15, rdx
    r15 = t50;

    // 0x1400bd99a: imul r15, rax
    r15 = t51;

    // 0x1400bd99e: xor r15, rsi
    r15 = t52;

    // 0x1400bd9a1: imul r14, r15
    r14 = t53;

    // 0x1400bd9ac: neg r14
    r14 = t54;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t55;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t55;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t56;

    // 0x1400bd9d4: imul rax, r15
    rax = t57;

    // 0x1400bd9df: neg rax
    rax = t58;

    // 0x1400bd9f0: imul rax, r15
    rax = t59;

    // 0x1400bd9fb: neg rax
    rax = t60;

    // 0x1400bda0c: imul rax, r15
    rax = t61;

    // 0x1400bda1a: xor r8, rsi
    r8 = t62;

    // 0x1400bda1d: xor r8, rax
    r8 = t63;

    // 0x1400bda3b: imul rax, r15
    rax = t64;

    // 0x1400bda46: sub r10, rax
    r10 = t65;

    // 0x14014ff78: mov rsi, r8
    rsi = v9242;

    // 0x14014ff7b: mov rax, rcx
    rax = v9258;

    // 0x14014ff88: mov r10, rsi
    r10 = v9349;

    // 0x14014ff8b: imul r10, r8
    r10 = t66;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9357;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t67;

    // 0x14014ff96: mov rcx, r10
    rcx = v9357;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t68;

    // 0x14014ff9d: shr rbx, cl
    rbx = t69;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9225;

    // 0x14014ffa3: xor rbx, r10
    rbx = t70;

    // 0x14014ffa6: imul rbx, r8
    rbx = t71;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t72;

    // 0x14014ffb1: or rax, r9
    rax = v9251;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t73;

    // 0x14014ffc9: neg rcx
    rcx = t74;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t75;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t76;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t77;

    // 0x14014fff8: imul rdx, rbx
    rdx = t78;

    // 0x140150003: sub r9, rdx
    r9 = t79;

    // 0x140150006: mov rdx, rax
    rdx = v9413;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feea0;

    // 0x140097d91: mov r9, rdx
    r9 = v9476;

    // 0x140097d94: mov rax, rcx
    rax = v9453;

    // 0x140097da1: mov r10, rcx
    r10 = v9453;

    // 0x140097da4: imul r10, rdx
    r10 = t80;

    // 0x140097da8: mov rsi, r10
    rsi = v9534;

    // 0x140097dab: shr rsi, 0x20
    rsi = t81;

    // 0x140097daf: mov rcx, r10
    rcx = v9534;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t82;

    // 0x140097db6: shr rsi, cl
    rsi = t83;

    // 0x140097db9: xor rsi, r10
    rsi = t84;

    // 0x140097dbc: imul rsi, rdx
    rsi = t85;

    // 0x140097dc0: xor rsi, rax
    rsi = t86;

    // 0x140097dcd: imul rax, rsi
    rax = t87;

    // 0x140097ddb: xor rcx, rax
    rcx = t88;

    // 0x140097de8: imul rax, rsi
    rax = t89;

    // 0x140097df6: xor r11, rax
    r11 = t90;

    // 0x140097e03: imul rax, rsi
    rax = t91;

    // 0x140097e11: xor rsi, rax
    rsi = t92;

    // 0x140097e14: mov r10, rcx
    r10 = v9589;

    // 0x140097e1c: mov rax, r10
    rax = v9626;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t93;
    *(uint8_t*)0x7fff001fee4e = t94;
    *(uint8_t*)0x7fff001fee4d = t95;
    *(uint8_t*)0x7fff001fee4c = t96;
    *(uint8_t*)0x7fff001fee4b = t97;
    *(uint8_t*)0x7fff001fee4a = t98;
    *(uint8_t*)0x7fff001fee49 = t99;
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
    *(uint8_t*)0x7fff001fee77 = t100;
    *(uint8_t*)0x7fff001fee76 = t101;
    *(uint8_t*)0x7fff001fee75 = t102;
    *(uint8_t*)0x7fff001fee74 = t103;
    *(uint8_t*)0x7fff001fee73 = t104;
    *(uint8_t*)0x7fff001fee72 = t105;
    *(uint8_t*)0x7fff001fee71 = t106;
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
    *(uint8_t*)0x7fff001fee97 = t107;
    *(uint8_t*)0x7fff001fee96 = t108;
    *(uint8_t*)0x7fff001fee95 = t109;
    *(uint8_t*)0x7fff001fee94 = t110;
    *(uint8_t*)0x7fff001fee93 = t111;
    *(uint8_t*)0x7fff001fee92 = t112;
    *(uint8_t*)0x7fff001fee91 = t113;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t114;
    *(uint8_t*)0x7fff001feece = t115;
    *(uint8_t*)0x7fff001feecd = t116;
    *(uint8_t*)0x7fff001feecc = t117;
    *(uint8_t*)0x7fff001feecb = t118;
    *(uint8_t*)0x7fff001feeca = t119;
    *(uint8_t*)0x7fff001feec9 = t120;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t121;
    *(uint8_t*)0x7fff001fee26 = t122;
    *(uint8_t*)0x7fff001fee25 = t123;
    *(uint8_t*)0x7fff001fee24 = t124;
    *(uint8_t*)0x7fff001fee23 = t125;
    *(uint8_t*)0x7fff001fee22 = t126;
    *(uint8_t*)0x7fff001fee21 = t127;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t128;
    *(uint8_t*)0x7fff001fef2e = t129;
    *(uint8_t*)0x7fff001fef2d = t130;
    *(uint8_t*)0x7fff001fef2c = t131;
    *(uint8_t*)0x7fff001fef2b = t132;
    *(uint8_t*)0x7fff001fef2a = t133;
    *(uint8_t*)0x7fff001fef29 = t134;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t135;
    *(uint8_t*)0x7fff001fef3e = t136;
    *(uint8_t*)0x7fff001fef3d = t137;
    *(uint8_t*)0x7fff001fef3c = t138;
    *(uint8_t*)0x7fff001fef3b = t139;
    *(uint8_t*)0x7fff001fef3a = t140;
    *(uint8_t*)0x7fff001fef39 = t141;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t142;
    *(uint8_t*)0x7fff001fef46 = t143;
    *(uint8_t*)0x7fff001fef45 = t144;
    *(uint8_t*)0x7fff001fef44 = t145;
    *(uint8_t*)0x7fff001fef43 = t146;
    *(uint8_t*)0x7fff001fef42 = t147;
    *(uint8_t*)0x7fff001fef41 = t148;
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
    *(uint8_t*)0x7fff001fef67 = t149;
    *(uint8_t*)0x7fff001fef66 = t150;
    *(uint8_t*)0x7fff001fef65 = t151;
    *(uint8_t*)0x7fff001fef64 = t152;
    *(uint8_t*)0x7fff001fef63 = t153;
    *(uint8_t*)0x7fff001fef62 = t154;
    *(uint8_t*)0x7fff001fef61 = t155;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t156;
    *(uint8_t*)0x7fff001fef96 = t157;
    *(uint8_t*)0x7fff001fef95 = t158;
    *(uint8_t*)0x7fff001fef94 = t159;
    *(uint8_t*)0x7fff001fef93 = t160;
    *(uint8_t*)0x7fff001fef92 = t161;
    *(uint8_t*)0x7fff001fef91 = t162;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t163;
    *(uint8_t*)0x7fff001fef9e = t164;
    *(uint8_t*)0x7fff001fef9d = t165;
    *(uint8_t*)0x7fff001fef9c = t166;
    *(uint8_t*)0x7fff001fef9b = t167;
    *(uint8_t*)0x7fff001fef9a = t168;
    *(uint8_t*)0x7fff001fef99 = t169;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t170;
    *(uint8_t*)0x7fff001fefb6 = t171;
    *(uint8_t*)0x7fff001fefb5 = t172;
    *(uint8_t*)0x7fff001fefb4 = t173;
    *(uint8_t*)0x7fff001fefb3 = t174;
    *(uint8_t*)0x7fff001fefb2 = t175;
    *(uint8_t*)0x7fff001fefb1 = t176;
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

    // 0x1404070a2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fa62de: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fa62ef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ffa34c: push rbp
    *(uint8_t*)0x7fff001fee37 = t149;
    *(uint8_t*)0x7fff001fee36 = t150;
    *(uint8_t*)0x7fff001fee35 = t151;
    *(uint8_t*)0x7fff001fee34 = t152;
    *(uint8_t*)0x7fff001fee33 = t153;
    *(uint8_t*)0x7fff001fee32 = t154;
    *(uint8_t*)0x7fff001fee31 = t155;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ffa35b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xa9;
    *(uint8_t*)0x7fff001fed76 = 0x87;
    *(uint8_t*)0x7fff001fed75 = 0x70;
    *(uint8_t*)0x7fff001fed74 = 0x77;
    *(uint8_t*)0x7fff001fed73 = 0x66;
    *(uint8_t*)0x7fff001fed72 = 0x42;
    *(uint8_t*)0x7fff001fed71 = 0x39;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x141ffa367: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t177;
    *(uint8_t*)0x7fff001fee06 = t178;
    *(uint8_t*)0x7fff001fee05 = t179;
    *(uint8_t*)0x7fff001fee04 = t180;
    *(uint8_t*)0x7fff001fee03 = t181;
    *(uint8_t*)0x7fff001fee02 = t182;
    *(uint8_t*)0x7fff001fee01 = t183;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x141ffa370: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t184;
    *(uint8_t*)0x7fff001fedd6 = t185;
    *(uint8_t*)0x7fff001fedd5 = t186;
    *(uint8_t*)0x7fff001fedd4 = t187;
    *(uint8_t*)0x7fff001fedd3 = t188;
    *(uint8_t*)0x7fff001fedd2 = t189;
    *(uint8_t*)0x7fff001fedd1 = t190;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x141ffa379: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x141ffa3a4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1b285b69c8e00ae3;

    // 0x141ffa3b7: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1b285b69c8e00ae4;

    // 0x141ffa407: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t191;
    *(uint8_t*)0x7fff001fedde = t192;
    *(uint8_t*)0x7fff001feddd = t193;
    *(uint8_t*)0x7fff001feddc = t194;
    *(uint8_t*)0x7fff001feddb = t195;
    *(uint8_t*)0x7fff001fedda = t196;
    *(uint8_t*)0x7fff001fedd9 = t197;
    *(uint64_t*)0x7fff001fedd8 = v2961;

    // 0x141ffa41b: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2976;

    // 0x141ffa42a: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2989;

    // 0x141ffa439: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t198;
    *(uint8_t*)0x7fff001fece6 = t199;
    *(uint8_t*)0x7fff001fece5 = t200;
    *(uint8_t*)0x7fff001fece4 = t201;
    *(uint8_t*)0x7fff001fece3 = t202;
    *(uint8_t*)0x7fff001fece2 = t203;
    *(uint8_t*)0x7fff001fece1 = t204;
    *(uint64_t*)0x7fff001fece0 = v3002;

    // 0x141ffa448: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3015;

    // 0x141ffa454: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t205;
    *(uint8_t*)0x7fff001fecce = t206;
    *(uint8_t*)0x7fff001feccd = t207;
    *(uint8_t*)0x7fff001feccc = t208;
    *(uint8_t*)0x7fff001feccb = t209;
    *(uint8_t*)0x7fff001fecca = t210;
    *(uint8_t*)0x7fff001fecc9 = t211;
    *(uint64_t*)0x7fff001fecc8 = v3028;

    // 0x141ffa463: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t212;
    *(uint8_t*)0x7fff001fecc6 = t213;
    *(uint8_t*)0x7fff001fecc5 = t214;
    *(uint8_t*)0x7fff001fecc4 = t215;
    *(uint8_t*)0x7fff001fecc3 = t216;
    *(uint8_t*)0x7fff001fecc2 = t217;
    *(uint8_t*)0x7fff001fecc1 = t218;
    *(uint64_t*)0x7fff001fecc0 = v3041;

    // 0x141ffa472: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t219;
    *(uint8_t*)0x7fff001fed7e = t220;
    *(uint8_t*)0x7fff001fed7d = t221;
    *(uint8_t*)0x7fff001fed7c = t222;
    *(uint8_t*)0x7fff001fed7b = t223;
    *(uint8_t*)0x7fff001fed7a = t224;
    *(uint8_t*)0x7fff001fed79 = t225;
    *(uint64_t*)0x7fff001fed78 = v3054;

    // 0x141ffa481: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t226;
    *(uint8_t*)0x7fff001fecb6 = t227;
    *(uint8_t*)0x7fff001fecb5 = t228;
    *(uint8_t*)0x7fff001fecb4 = t229;
    *(uint8_t*)0x7fff001fecb3 = t230;
    *(uint8_t*)0x7fff001fecb2 = t231;
    *(uint8_t*)0x7fff001fecb1 = t232;
    *(uint64_t*)0x7fff001fecb0 = v3067;

    // 0x141ffa4a2: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001feca7 = 0xa6;
    *(uint8_t*)0x7fff001feca6 = 0xf4;
    *(uint8_t*)0x7fff001feca5 = 0x6a;
    *(uint8_t*)0x7fff001feca4 = 0x2f;
    *(uint8_t*)0x7fff001feca3 = 0x97;
    *(uint8_t*)0x7fff001feca2 = 0xe8;
    *(uint8_t*)0x7fff001feca1 = 0x9e;
    *(uint64_t*)0x7fff001feca0 = v2953;

    // 0x141ffa4e3: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0xaa;
    *(uint8_t*)0x7fff001fed16 = 0x77;
    *(uint8_t*)0x7fff001fed15 = 0x4b;
    *(uint8_t*)0x7fff001fed14 = 0x20;
    *(uint8_t*)0x7fff001fed13 = 0xb8;
    *(uint8_t*)0x7fff001fed12 = 0x1e;
    *(uint8_t*)0x7fff001fed11 = 0x39;
    *(uint64_t*)0x7fff001fed10 = v3145;

    // 0x141ffa4f0: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3165;

    // 0x141ffa4fa: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t233;
    *(uint8_t*)0x7fff001fed1e = t234;
    *(uint8_t*)0x7fff001fed1d = t235;
    *(uint8_t*)0x7fff001fed1c = t236;
    *(uint8_t*)0x7fff001fed1b = t237;
    *(uint8_t*)0x7fff001fed1a = t238;
    *(uint8_t*)0x7fff001fed19 = t239;
    *(uint64_t*)0x7fff001fed18 = v3184;

    // 0x141ffa50e: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0xc;
    *(uint8_t*)0x7fff001fecee = 0x26;
    *(uint8_t*)0x7fff001feced = 0x4b;
    *(uint8_t*)0x7fff001fecec = 0x16;
    *(uint8_t*)0x7fff001feceb = 0x3e;
    *(uint8_t*)0x7fff001fecea = 0x7d;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3205;

    // 0x141ffa518: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xf3;
    *(uint8_t*)0x7fff001fecde = 0xd9;
    *(uint8_t*)0x7fff001fecdd = 0x34;
    *(uint8_t*)0x7fff001fecdc = 0xea;
    *(uint8_t*)0x7fff001fecdb = 0xc1;
    *(uint8_t*)0x7fff001fecda = 0x62;
    *(uint8_t*)0x7fff001fecd9 = 0xd2;
    *(uint64_t*)0x7fff001fecd8 = v3223;

    // 0x141ffa522: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t240;
    *(uint8_t*)0x7fff001fecd6 = t241;
    *(uint8_t*)0x7fff001fecd5 = t242;
    *(uint8_t*)0x7fff001fecd4 = t243;
    *(uint8_t*)0x7fff001fecd3 = t244;
    *(uint8_t*)0x7fff001fecd2 = t245;
    *(uint8_t*)0x7fff001fecd1 = t246;
    *(uint64_t*)0x7fff001fecd0 = v3242;

    // 0x141ffa52c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2890;

    // 0x141ffa53e: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xfe7b63ce05d027f7;

    // 0x141ffa545: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141ffa555: cmp r11, r8
    *(bytes<0>*)<sym> = 0xfe7b63ce05d027f8;

    // 0x141ffa580: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3311;

    // 0x141ffa591: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x834ce2a51db69520;

    // 0x141ffa60a: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v2974;

    // 0x141ffa65e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3382;

    // 0x141ffa676: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v3625;

    // 0x141ffa6f3: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xa6;
    *(uint8_t*)0x7fff001fed06 = 0xf4;
    *(uint8_t*)0x7fff001fed05 = 0x6a;
    *(uint8_t*)0x7fff001fed04 = 0x2f;
    *(uint8_t*)0x7fff001fed03 = 0x97;
    *(uint8_t*)0x7fff001fed02 = 0xe8;
    *(uint8_t*)0x7fff001fed01 = 0x9e;
    *(uint64_t*)0x7fff001fed00 = v3759;

    // 0x141ffa732: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xa6;
    *(uint8_t*)0x7fff001fed86 = 0xf4;
    *(uint8_t*)0x7fff001fed85 = 0x6a;
    *(uint8_t*)0x7fff001fed84 = 0x2f;
    *(uint8_t*)0x7fff001fed83 = 0x97;
    *(uint8_t*)0x7fff001fed82 = 0xe8;
    *(uint8_t*)0x7fff001fed81 = 0x9e;
    *(uint64_t*)0x7fff001fed80 = v3823;

    // 0x141ffa771: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xa6;
    *(uint8_t*)0x7fff001fed0e = 0xf4;
    *(uint8_t*)0x7fff001fed0d = 0x6a;
    *(uint8_t*)0x7fff001fed0c = 0x2f;
    *(uint8_t*)0x7fff001fed0b = 0x97;
    *(uint8_t*)0x7fff001fed0a = 0xe8;
    *(uint8_t*)0x7fff001fed09 = 0x9e;
    *(uint64_t*)0x7fff001fed08 = v3887;

    // 0x141ffa7b7: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xfc;
    *(uint8_t*)0x7fff001feda6 = 0x7c;
    *(uint8_t*)0x7fff001feda5 = 0x9f;
    *(uint8_t*)0x7fff001feda4 = 0xf;
    *(uint8_t*)0x7fff001feda3 = 0xdf;
    *(uint8_t*)0x7fff001feda2 = 0xaa;
    *(uint8_t*)0x7fff001feda1 = 0x75;
    *(uint64_t*)0x7fff001feda0 = v3953;

    // 0x141ffa7e8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4013;

    // 0x141ffa816: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x44;
    *(uint8_t*)0x7fff001fed36 = 0x7a;
    *(uint8_t*)0x7fff001fed35 = 0x42;
    *(uint8_t*)0x7fff001fed34 = 0x6b;
    *(uint8_t*)0x7fff001fed33 = 0x52;
    *(uint8_t*)0x7fff001fed32 = 0x49;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v4073;

    // 0x141ffa844: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2844;

    // 0x141ffa84b: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x25;
    *(uint8_t*)0x7fff001fed3e = 0xc5;
    *(uint8_t*)0x7fff001fed3d = 0x99;
    *(uint8_t*)0x7fff001fed3c = 0x48;
    *(uint8_t*)0x7fff001fed3b = 0x48;
    *(uint8_t*)0x7fff001fed3a = 0xc6;
    *(uint8_t*)0x7fff001fed39 = 0x44;
    *(uint64_t*)0x7fff001fed38 = v4144;

    // 0x141ffa879: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x7f;
    *(uint8_t*)0x7fff001fed26 = 0x60;
    *(uint8_t*)0x7fff001fed25 = 0x59;
    *(uint8_t*)0x7fff001fed24 = 0xee;
    *(uint8_t*)0x7fff001fed23 = 0xa0;
    *(uint8_t*)0x7fff001fed22 = 0xbf;
    *(uint8_t*)0x7fff001fed21 = 0xed;
    *(uint64_t*)0x7fff001fed20 = v4202;

    // 0x141ffa9bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x104c6e2fc630fa0;

    // 0x141ffa9f7: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4669;

    // 0x141ffaa90: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0xbe;

    // 0x141ffaa9c: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4863;

    // 0x141ffaadd: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141ffab08: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6aa963bca4cb4d35;

    // 0x141ffab1c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5010;

    // 0x141ffac3e: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5130;

    // 0x141ffac48: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5380;

    // 0x141ffac53: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x6f;
    *(uint8_t*)0x7fff001fed56 = 0x3f;
    *(uint8_t*)0x7fff001fed55 = 0x33;
    *(uint8_t*)0x7fff001fed54 = 0xb2;
    *(uint8_t*)0x7fff001fed53 = 0xce;
    *(uint8_t*)0x7fff001fed52 = 0xf3;
    *(uint8_t*)0x7fff001fed51 = 0x6d;
    *(uint64_t*)0x7fff001fed50 = v5397;

    // 0x141ffaca4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x23;
    *(uint8_t*)0x7fff001fed66 = 0x55;
    *(uint8_t*)0x7fff001fed65 = 0x46;
    *(uint8_t*)0x7fff001fed64 = 0xbb;
    *(uint8_t*)0x7fff001fed63 = 0x37;
    *(uint8_t*)0x7fff001fed62 = 0xe;
    *(uint8_t*)0x7fff001fed61 = 0x29;
    *(uint64_t*)0x7fff001fed60 = v5497;

    // 0x141ffacdf: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5565;

    // 0x141ffacf0: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0xa5;
    *(uint8_t*)0x7fff001fed2e = 0xbf;
    *(uint8_t*)0x7fff001fed2d = 0xa8;
    *(uint8_t*)0x7fff001fed2c = 0x9c;
    *(uint8_t*)0x7fff001fed2b = 0x5d;
    *(uint8_t*)0x7fff001fed2a = 0xa5;
    *(uint8_t*)0x7fff001fed29 = 0x9d;
    *(uint64_t*)0x7fff001fed28 = v5594;

    // 0x141ffad00: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5393;

    // 0x141ffad34: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x42;
    *(uint8_t*)0x7fff001fedc6 = 0xf2;
    *(uint8_t*)0x7fff001fedc5 = 0x2d;
    *(uint8_t*)0x7fff001fedc4 = 0xab;
    *(uint8_t*)0x7fff001fedc3 = 0xc4;
    *(uint8_t*)0x7fff001fedc2 = 0x6f;
    *(uint8_t*)0x7fff001fedc1 = 0xc0;
    *(uint64_t*)0x7fff001fedc0 = v4844;

    // 0x141ffadb9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5834;

    // 0x141ffadce: cmp r13, rax
    *(bytes<0>*)<sym> = 0x993d5030484f8afd;

    // 0x141ffadd5: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141ffae17: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb5340f823c20980f;

    // 0x141ffae20: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5953;

    // 0x141ffae34: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5645;

    // 0x141ffae72: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x41ffc8d143102f7d;

    // 0x141ffae7a: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x141ffaeaf: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x9d;
    *(uint8_t*)0x7fff001fed46 = 0x4c;
    *(uint8_t*)0x7fff001fed45 = 0xa;
    *(uint8_t*)0x7fff001fed44 = 0x8e;
    *(uint8_t*)0x7fff001fed43 = 0xf0;
    *(uint8_t*)0x7fff001fed42 = 0x87;
    *(uint8_t*)0x7fff001fed41 = 0xc;
    *(uint64_t*)0x7fff001fed40 = v6136;

    // 0x141ffaef8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6226;

    // 0x141ffaeff: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x20;
    *(uint8_t*)0x7fff001fee1e = 0x67;
    *(uint8_t*)0x7fff001fee1d = 0x6b;
    *(uint8_t*)0x7fff001fee1c = 0x17;
    *(uint8_t*)0x7fff001fee1b = 0x8b;
    *(uint8_t*)0x7fff001fee1a = 0xb3;
    *(uint8_t*)0x7fff001fee19 = 0x43;
    *(uint64_t*)0x7fff001fee18 = v6250;

    // 0x141ffaf84: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6401;

    // 0x141ffaf8f: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6421;

    // 0x141ffb038: cmp rsi, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffb073: cmp r12, r13
    *(bytes<0>*)<sym> = v6545;

    // 0x141ffb079: cmp rdi, r13
    *(bytes<0>*)<sym> = v6587;

    // 0x141ffb097: cmp r14, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ffb0c1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xa6;
    *(uint8_t*)0x7fff001fedee = 0xf4;
    *(uint8_t*)0x7fff001feded = 0x6a;
    *(uint8_t*)0x7fff001fedec = 0x2f;
    *(uint8_t*)0x7fff001fedeb = 0x97;
    *(uint8_t*)0x7fff001fedea = 0xe8;
    *(uint8_t*)0x7fff001fede9 = 0x9e;
    *(uint64_t*)0x7fff001fede8 = v6833;

    // 0x141ffb1bf: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xa6;
    *(uint8_t*)0x7fff001fedce = 0xf4;
    *(uint8_t*)0x7fff001fedcd = 0x6a;
    *(uint8_t*)0x7fff001fedcc = 0x2f;
    *(uint8_t*)0x7fff001fedcb = 0x97;
    *(uint8_t*)0x7fff001fedca = 0xe8;
    *(uint8_t*)0x7fff001fedc9 = 0x9e;
    *(uint64_t*)0x7fff001fedc8 = v7134;

    // 0x141ffb1ce: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = 0x20;
    *(uint8_t*)0x7fff001fee46 = 0x67;
    *(uint8_t*)0x7fff001fee45 = 0x6b;
    *(uint8_t*)0x7fff001fee44 = 0x17;
    *(uint8_t*)0x7fff001fee43 = 0x8b;
    *(uint8_t*)0x7fff001fee42 = 0xb3;
    *(uint8_t*)0x7fff001fee41 = 0x43;
    *(uint64_t*)0x7fff001fee40 = v7149;

    // 0x141ffb1d1: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
    *(uint64_t*)0x7fff001fee48 = v6495;

    // 0x141ffb1d5: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0xb0;
    *(uint8_t*)0x7fff001fee76 = 0xf;
    *(uint8_t*)0x7fff001fee75 = 0x82;
    *(uint8_t*)0x7fff001fee74 = 0xe5;
    *(uint8_t*)0x7fff001fee73 = 0xf1;
    *(uint8_t*)0x7fff001fee72 = 0x25;
    *(uint8_t*)0x7fff001fee71 = 0xd3;
    *(uint64_t*)0x7fff001fee70 = v7020;

    // 0x141ffb1d9: mov qword ptr [r14 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7094;

    // 0x141ffb1ef: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7222;

    // 0x141ffb1f6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7235;

    // 0x141ffb1fd: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7114;

    // 0x141ffb20b: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t254;
    *(uint8_t*)0x7fff001fee96 = t255;
    *(uint8_t*)0x7fff001fee95 = t256;
    *(uint8_t*)0x7fff001fee94 = t257;
    *(uint8_t*)0x7fff001fee93 = t258;
    *(uint8_t*)0x7fff001fee92 = t259;
    *(uint8_t*)0x7fff001fee91 = t260;
    *(uint64_t*)0x7fff001fee90 = v7272;

    // 0x141ffb2d4: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
    *(uint64_t*)0x7fff001feec8 = v7403;

    // 0x141ffb2db: mov qword ptr [r14 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7507;

    // 0x141ffb2e2: mov qword ptr [r14 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7515;

    // 0x141ffb374: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0xf;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf1;
    *(uint64_t*)0x7fff001fef28 = v7707;

    // 0x141ffb3c8: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7829;

    // 0x141ffb3e8: mov qword ptr [r14 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t268;
    *(uint8_t*)0x7fff001fef3e = t269;
    *(uint8_t*)0x7fff001fef3d = t270;
    *(uint8_t*)0x7fff001fef3c = t271;
    *(uint8_t*)0x7fff001fef3b = t272;
    *(uint8_t*)0x7fff001fef3a = t273;
    *(uint8_t*)0x7fff001fef39 = t274;
    *(uint64_t*)0x7fff001fef38 = v7866;

    // 0x141ffb437: mov qword ptr [r14 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf1;
    *(uint64_t*)0x7fff001fef60 = v7974;

    // 0x141ffb46d: mov qword ptr [r14 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t275;
    *(uint8_t*)0x7fff001fef96 = t276;
    *(uint8_t*)0x7fff001fef95 = t277;
    *(uint8_t*)0x7fff001fef94 = t278;
    *(uint8_t*)0x7fff001fef93 = t279;
    *(uint8_t*)0x7fff001fef92 = t280;
    *(uint8_t*)0x7fff001fef91 = t281;
    *(uint64_t*)0x7fff001fef90 = v8057;

    // 0x141ffb48c: mov qword ptr [r14 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t282;
    *(uint8_t*)0x7fff001fef9e = t283;
    *(uint8_t*)0x7fff001fef9d = t284;
    *(uint8_t*)0x7fff001fef9c = t285;
    *(uint8_t*)0x7fff001fef9b = t286;
    *(uint8_t*)0x7fff001fef9a = t287;
    *(uint8_t*)0x7fff001fef99 = t288;
    *(uint64_t*)0x7fff001fef98 = v8092;

    // 0x141ffb570: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x7;
    *(uint64_t*)0x7fff001fefb0 = v8390;

    // 0x141ffb5a6: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8447;

    // 0x141ffb5ba: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8468;

    // 0x141ffb5f7: mov qword ptr [r14 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8523;

    // 0x140487be3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x7b;
    *(uint64_t*)0x7fff001fee38 = 0x140487be8;

    // 0x140487bf0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x7b;
    *(uint64_t*)0x7fff001feff8 = 0x140487bf4;

    // 0x14002358c: push r14
    *(uint8_t*)0x7fff001feff7 = t289;
    *(uint8_t*)0x7fff001feff6 = t290;
    *(uint8_t*)0x7fff001feff5 = t291;
    *(uint8_t*)0x7fff001feff4 = t292;
    *(uint8_t*)0x7fff001feff3 = t293;
    *(uint8_t*)0x7fff001feff2 = t294;
    *(uint8_t*)0x7fff001feff1 = t295;
    *(uint64_t*)0x7fff001feff0 = v8736;

    // 0x14002358e: push rsi
    *(uint8_t*)0x7fff001fefef = t296;
    *(uint8_t*)0x7fff001fefee = t297;
    *(uint8_t*)0x7fff001fefed = t298;
    *(uint8_t*)0x7fff001fefec = t299;
    *(uint8_t*)0x7fff001fefeb = t300;
    *(uint8_t*)0x7fff001fefea = t301;
    *(uint8_t*)0x7fff001fefe9 = t302;
    *(uint64_t*)0x7fff001fefe8 = v8744;

    // 0x14002358f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t303;
    *(uint8_t*)0x7fff001fefe6 = t304;
    *(uint8_t*)0x7fff001fefe5 = t305;
    *(uint8_t*)0x7fff001fefe4 = t306;
    *(uint8_t*)0x7fff001fefe3 = t307;
    *(uint8_t*)0x7fff001fefe2 = t308;
    *(uint8_t*)0x7fff001fefe1 = t309;
    *(uint64_t*)0x7fff001fefe0 = v8776;

    // 0x140023590: push rbx
    *(uint8_t*)0x7fff001fefdf = t310;
    *(uint8_t*)0x7fff001fefde = t311;
    *(uint8_t*)0x7fff001fefdd = t312;
    *(uint8_t*)0x7fff001fefdc = t313;
    *(uint8_t*)0x7fff001fefdb = t314;
    *(uint8_t*)0x7fff001fefda = t315;
    *(uint8_t*)0x7fff001fefd9 = t316;
    *(uint64_t*)0x7fff001fefd8 = v8774;

    // 0x1400235d8: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff177 = 0xb0;
    *(uint8_t*)0x7fff001ff176 = 0xf;
    *(uint8_t*)0x7fff001ff175 = 0x82;
    *(uint8_t*)0x7fff001ff174 = 0xe5;
    *(uint8_t*)0x7fff001ff173 = 0xf1;
    *(uint8_t*)0x7fff001ff172 = 0x25;
    *(uint8_t*)0x7fff001ff171 = 0xd3;
    *(uint64_t*)0x7fff001ff170 = v8730;

    // 0x140023613: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x36;
    *(uint64_t*)0x7fff001fefa8 = 0x140023615;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefa7 = t317;
    *(uint8_t*)0x7fff001fefa6 = t318;
    *(uint8_t*)0x7fff001fefa5 = t319;
    *(uint8_t*)0x7fff001fefa4 = t320;
    *(uint8_t*)0x7fff001fefa3 = t321;
    *(uint8_t*)0x7fff001fefa2 = t322;
    *(uint8_t*)0x7fff001fefa1 = t323;
    *(uint64_t*)0x7fff001fefa0 = v8760;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8940;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fef97 = t324;
    *(uint8_t*)0x7fff001fef96 = t325;
    *(uint8_t*)0x7fff001fef95 = t326;
    *(uint8_t*)0x7fff001fef94 = t327;
    *(uint8_t*)0x7fff001fef93 = t328;
    *(uint8_t*)0x7fff001fef92 = t329;
    *(uint8_t*)0x7fff001fef91 = t330;
    *(uint64_t*)0x7fff001fef90 = v8758;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x60;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x4;
    *(uint64_t*)0x7fff001fef88 = v8734;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf1;
    *(uint64_t*)0x7fff001fef80 = v8922;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef7f = t331;
    *(uint8_t*)0x7fff001fef7e = t332;
    *(uint8_t*)0x7fff001fef7d = t333;
    *(uint8_t*)0x7fff001fef7c = t334;
    *(uint8_t*)0x7fff001fef7b = t335;
    *(uint8_t*)0x7fff001fef7a = t336;
    *(uint8_t*)0x7fff001fef79 = t337;
    *(uint64_t*)0x7fff001fef78 = v8957;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x7f;
    *(uint8_t*)0x7fff001fef74 = 0xff;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x1f;
    *(uint8_t*)0x7fff001fef71 = 0xf1;
    *(uint64_t*)0x7fff001fef70 = v8766;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef6f = t338;
    *(uint8_t*)0x7fff001fef6e = t339;
    *(uint8_t*)0x7fff001fef6d = t340;
    *(uint8_t*)0x7fff001fef6c = t341;
    *(uint8_t*)0x7fff001fef6b = t342;
    *(uint8_t*)0x7fff001fef6a = t343;
    *(uint8_t*)0x7fff001fef69 = t344;
    *(uint64_t*)0x7fff001fef68 = v8964;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t345;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t346;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t347;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0xb;
    *(uint8_t*)0x7fff001fef09 = 0xda;
    *(uint64_t*)0x7fff001fef08 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef07 = t348;
    *(uint8_t*)0x7fff001fef06 = t349;
    *(uint8_t*)0x7fff001fef05 = t350;
    *(uint8_t*)0x7fff001fef04 = t351;
    *(uint8_t*)0x7fff001fef03 = t352;
    *(uint8_t*)0x7fff001fef02 = t353;
    *(uint8_t*)0x7fff001fef01 = t354;
    *(uint64_t*)0x7fff001fef00 = v9157;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feeff = t355;
    *(uint8_t*)0x7fff001feefe = t356;
    *(uint8_t*)0x7fff001feefd = t357;
    *(uint8_t*)0x7fff001feefc = t358;
    *(uint8_t*)0x7fff001feefb = t359;
    *(uint8_t*)0x7fff001feefa = t360;
    *(uint8_t*)0x7fff001feef9 = t361;
    *(uint64_t*)0x7fff001feef8 = v9096;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feef7 = t331;
    *(uint8_t*)0x7fff001feef6 = t332;
    *(uint8_t*)0x7fff001feef5 = t333;
    *(uint8_t*)0x7fff001feef4 = t334;
    *(uint8_t*)0x7fff001feef3 = t335;
    *(uint8_t*)0x7fff001feef2 = t336;
    *(uint8_t*)0x7fff001feef1 = t337;
    *(uint64_t*)0x7fff001feef0 = v8957;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeef = t362;
    *(uint8_t*)0x7fff001feeee = t363;
    *(uint8_t*)0x7fff001feeed = t364;
    *(uint8_t*)0x7fff001feeec = t365;
    *(uint8_t*)0x7fff001feeeb = t366;
    *(uint8_t*)0x7fff001feeea = t367;
    *(uint8_t*)0x7fff001feee9 = t368;
    *(uint64_t*)0x7fff001feee8 = v9168;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x15;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feeb7 = t369;
    *(uint8_t*)0x7fff001feeb6 = t370;
    *(uint8_t*)0x7fff001feeb5 = t371;
    *(uint8_t*)0x7fff001feeb4 = t372;
    *(uint8_t*)0x7fff001feeb3 = t373;
    *(uint8_t*)0x7fff001feeb2 = t374;
    *(uint8_t*)0x7fff001feeb1 = t375;
    *(uint64_t*)0x7fff001feeb0 = v9349;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v9386;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feea7 = t376;
    *(uint8_t*)0x7fff001feea6 = t377;
    *(uint8_t*)0x7fff001feea5 = t378;
    *(uint8_t*)0x7fff001feea4 = t379;
    *(uint8_t*)0x7fff001feea3 = t380;
    *(uint8_t*)0x7fff001feea2 = t381;
    *(uint8_t*)0x7fff001feea1 = t382;
    *(uint64_t*)0x7fff001feea0 = v9399;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t383;
```

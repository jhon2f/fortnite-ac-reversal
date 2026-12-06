# Devirtualized pseudocode — chain bdll_1803b656d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b656d` |
| seed | `0x2abb540a2321fb94` |
| insns_emulated | `10000` |
| expected_insns | `1320` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8dd6ae6344c9a991` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1295 |
| raw mem_writes | 18555 |
| stmts after lifting | 19850 |
| constant-only writes before fold | 18875 |
| constant-only writes after fold  | 18875 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 18214 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef78
   rip = 0x8dd6ae6344c9a993
```

## CSE common sub-expressions

```
    t1 = (v6198 ^ v6194)
    t2 = (v6200 * v6194)
    t3 = (v6211 >> 0x3c)
    t4 = (v6220 >> 0x20)
    t5 = (v6222 >> (zext<64>(extract<7:0>(v6213)) & 0x3f))
    t6 = (v6229 ^ v6207)
    t7 = (v6245 ^ v6243)
    t8 = (v6247 * v6243)
    t9 = (v6258 >> 0x3c)
   t10 = (v6267 >> 0x20)
   t11 = (v6269 >> (zext<64>(extract<7:0>(v6260)) & 0x3f))
   t12 = (v6236 * v6194)
   t13 = (v6276 ^ v6254)
   t14 = (v6287 * v6243)
   t15 = (v6294 ^ v6283)
   t16 = (v6307 ^ v6305)
   t17 = (v6309 * v6305)
   t18 = (v6320 >> 0x3c)
   t19 = (v6329 >> 0x20)
   t20 = (v6331 >> (zext<64>(extract<7:0>(v6322)) & 0x3f))
   t21 = (v6345 ^ v6298)
   t22 = (v6338 ^ v6316)
   t23 = (v6354 * v6305)
   t24 = (v6361 ^ v6283)
   t25 = (v6372 ^ v6365)
   t26 = (v6374 | v6347)
   t27 = concat(0x0, ((v6403 == 1) ? 0x1 : 0x0))
   t28 = (v6409 ^ v6407)
   t29 = (v6411 * v6407)
   t30 = (v6422 >> 0x3c)
   t31 = (v6431 >> 0x20)
   t32 = (v6433 >> (zext<64>(extract<7:0>(v6424)) & 0x3f))
   t33 = (v6440 ^ v6418)
   t34 = (v6447 * v6407)
   t35 = (v6454 ^ v6283)
   t36 = concat(0x0, ((v6480 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v6484)
   t38 = zext<?>(v6833)
   t39 = (v6383 * v6834)
   t40 = (v6885 - v6881)
   t41 = (v6895 + v6887)
   t42 = (v6905 + v6881)
   t43 = (v7152 - v6909)
   t44 = (v7343 - v6909)
   t45 = (v7350 - v7166)
   t46 = (v7377 + v7369)
   t47 = (v7391 + v6909)
   t48 = (v7412 - v7404)
   t49 = (v7885 - v6909)
   t50 = (v7887 - v7895)
   t51 = (v7905 - v7563)
   t52 = (v7921 + v7913)
   t53 = (v8000 - v6909)
   t54 = (v8002 - v7895)
   t55 = (v8018 - v7563)
   t56 = (v8046 + v8038)
   t57 = (v6909 + v3289)
   t58 = (v8056 + v7391)
   t59 = (v8064 + v7563)
   t60 = (v8088 + v8080)
   t61 = (v8121 * v8123)
   t62 = (v8150 - v8143)
   t63 = (v8160 + v8152)
   t64 = (v8268 - v8266)
   t65 = (v8259 - v8266)
   t66 = (v8295 - v8278)
   t67 = (v8313 + v8305)
   t68 = (v8325 + v8278)
   t69 = (v8337 * v8303)
   t70 = (v8329 + v8303)
   t71 = (v8339 - v8329)
   t72 = -(v8329)
   t73 = -(v8421)
   t74 = (v8437 - v8431)
   t75 = (v8453 + v8431)
   t76 = (v8465 * v8421)
   t77 = (v8421 + v8457)
   t78 = (v8467 - v8457)
   t79 = -(v8499)
   t80 = (v8791 | v8767)
   t81 = (v8783 * v8793)
   t82 = (v8817 - v8800)
   t83 = (v8827 + v8819)
   t84 = (v7993 - v8800)
   t85 = (v8870 + v8862)
   t86 = (v8891 * v8804)
   t87 = (v8897 + v8893)
   t88 = (v8893 - v8909)
   t89 = (v8921 + v8913)
   t90 = (v8913 - v8933)
   t91 = (v8945 + v8937)
   t92 = (v8967 + v8959)
   t93 = (v8977 * v3419)
   t94 = (v8800 + v9267)
   t95 = (v9285 + v9277)
   t96 = (v9403 * v8793)
   t97 = (v9405 + v3328)
   t98 = (v8909 + v9409)
   t99 = (v9417 + v8933)
  t100 = (v9449 + v9441)
  t101 = (v9451 + v8102)
  t102 = zext<?>(v9679)
  t103 = extract<63:56>(v2059)
  t104 = extract<55:48>(v2059)
  t105 = extract<47:40>(v2059)
  t106 = extract<39:32>(v2059)
  t107 = extract<31:24>(v2059)
  t108 = extract<23:16>(v2059)
  t109 = extract<15:8>(v2059)
  t110 = extract<63:56>(v2050)
  t111 = extract<55:48>(v2050)
  t112 = extract<47:40>(v2050)
  t113 = extract<39:32>(v2050)
  t114 = extract<31:24>(v2050)
  t115 = extract<23:16>(v2050)
  t116 = extract<15:8>(v2050)
  t117 = extract<63:56>(v2056)
  t118 = extract<55:48>(v2056)
  t119 = extract<47:40>(v2056)
  t120 = extract<39:32>(v2056)
  t121 = extract<31:24>(v2056)
  t122 = extract<23:16>(v2056)
  t123 = extract<15:8>(v2056)
  t124 = extract<63:56>(v2048)
  t125 = extract<55:48>(v2048)
  t126 = extract<47:40>(v2048)
  t127 = extract<39:32>(v2048)
  t128 = extract<31:24>(v2048)
  t129 = extract<23:16>(v2048)
  t130 = extract<15:8>(v2048)
  t131 = extract<63:56>(v2049)
  t132 = extract<55:48>(v2049)
  t133 = extract<47:40>(v2049)
  t134 = extract<39:32>(v2049)
  t135 = extract<31:24>(v2049)
  t136 = extract<23:16>(v2049)
  t137 = extract<15:8>(v2049)
  t138 = extract<63:56>(v2055)
  t139 = extract<55:48>(v2055)
  t140 = extract<47:40>(v2055)
  t141 = extract<39:32>(v2055)
  t142 = extract<31:24>(v2055)
  t143 = extract<23:16>(v2055)
  t144 = extract<15:8>(v2055)
  t145 = extract<63:56>(v2054)
  t146 = extract<55:48>(v2054)
  t147 = extract<47:40>(v2054)
  t148 = extract<39:32>(v2054)
  t149 = extract<31:24>(v2054)
  t150 = extract<23:16>(v2054)
  t151 = extract<15:8>(v2054)
  t152 = extract<63:56>(v2051)
  t153 = extract<55:48>(v2051)
  t154 = extract<47:40>(v2051)
  t155 = extract<39:32>(v2051)
  t156 = extract<31:24>(v2051)
  t157 = extract<23:16>(v2051)
  t158 = extract<15:8>(v2051)
  t159 = extract<63:56>(v2247)
  t160 = extract<55:48>(v2247)
  t161 = extract<47:40>(v2247)
  t162 = extract<39:32>(v2247)
  t163 = extract<31:24>(v2247)
  t164 = extract<23:16>(v2247)
  t165 = extract<15:8>(v2247)
  t166 = extract<63:56>(v2058)
  t167 = extract<55:48>(v2058)
  t168 = extract<47:40>(v2058)
  t169 = extract<39:32>(v2058)
  t170 = extract<31:24>(v2058)
  t171 = extract<23:16>(v2058)
  t172 = extract<15:8>(v2058)
  t173 = extract<63:56>(v2053)
  t174 = extract<55:48>(v2053)
  t175 = extract<47:40>(v2053)
  t176 = extract<39:32>(v2053)
  t177 = extract<31:24>(v2053)
  t178 = extract<23:16>(v2053)
  t179 = extract<15:8>(v2053)
  t180 = extract<63:56>(v2057)
  t181 = extract<55:48>(v2057)
  t182 = extract<47:40>(v2057)
  t183 = extract<39:32>(v2057)
  t184 = extract<31:24>(v2057)
  t185 = extract<23:16>(v2057)
  t186 = extract<15:8>(v2057)
  t187 = extract<63:56>(v3302)
  t188 = extract<55:48>(v3302)
  t189 = extract<47:40>(v3302)
  t190 = extract<39:32>(v3302)
  t191 = extract<31:24>(v3302)
  t192 = extract<23:16>(v3302)
  t193 = extract<15:8>(v3302)
  t194 = extract<63:56>(v3315)
  t195 = extract<55:48>(v3315)
  t196 = extract<47:40>(v3315)
  t197 = extract<39:32>(v3315)
  t198 = extract<31:24>(v3315)
  t199 = extract<23:16>(v3315)
  t200 = extract<15:8>(v3315)
  t201 = extract<63:56>(v3341)
  t202 = extract<55:48>(v3341)
  t203 = extract<47:40>(v3341)
  t204 = extract<39:32>(v3341)
  t205 = extract<31:24>(v3341)
  t206 = extract<23:16>(v3341)
  t207 = extract<15:8>(v3341)
  t208 = extract<63:56>(v3354)
  t209 = extract<55:48>(v3354)
  t210 = extract<47:40>(v3354)
  t211 = extract<39:32>(v3354)
  t212 = extract<31:24>(v3354)
  t213 = extract<23:16>(v3354)
  t214 = extract<15:8>(v3354)
  t215 = extract<63:56>(v3367)
  t216 = extract<55:48>(v3367)
  t217 = extract<47:40>(v3367)
  t218 = extract<39:32>(v3367)
  t219 = extract<31:24>(v3367)
  t220 = extract<23:16>(v3367)
  t221 = extract<15:8>(v3367)
  t222 = extract<63:56>(v3380)
  t223 = extract<55:48>(v3380)
  t224 = extract<47:40>(v3380)
  t225 = extract<39:32>(v3380)
  t226 = extract<31:24>(v3380)
  t227 = extract<23:16>(v3380)
  t228 = extract<15:8>(v3380)
  t229 = extract<63:56>(v3393)
  t230 = extract<55:48>(v3393)
  t231 = extract<47:40>(v3393)
  t232 = extract<39:32>(v3393)
  t233 = extract<31:24>(v3393)
  t234 = extract<23:16>(v3393)
  t235 = extract<15:8>(v3393)
  t236 = extract<63:56>(v3419)
  t237 = extract<55:48>(v3419)
  t238 = extract<47:40>(v3419)
  t239 = extract<39:32>(v3419)
  t240 = extract<31:24>(v3419)
  t241 = extract<23:16>(v3419)
  t242 = extract<15:8>(v3419)
  t243 = extract<63:56>(v3432)
  t244 = extract<55:48>(v3432)
  t245 = extract<47:40>(v3432)
  t246 = extract<39:32>(v3432)
  t247 = extract<31:24>(v3432)
  t248 = extract<23:16>(v3432)
  t249 = extract<15:8>(v3432)
  t250 = (v6458 - v6465)
  t251 = (extract<31:0>(v6482) & extract<31:0>(v6405))
  t252 = (0x1 | v6484)
  t253 = extract<63:56>(v6834)
  t254 = extract<55:48>(v6834)
  t255 = extract<47:40>(v6834)
  t256 = extract<39:32>(v6834)
  t257 = extract<31:24>(v6833)
  t258 = extract<23:16>(v6833)
  t259 = extract<15:8>(v6833)
  t260 = extract<63:56>(v7166)
  t261 = extract<55:48>(v7166)
  t262 = extract<47:40>(v7166)
  t263 = extract<39:32>(v7166)
  t264 = extract<31:24>(v7166)
  t265 = extract<23:16>(v7166)
  t266 = extract<15:8>(v7166)
  t267 = extract<63:56>(v7391)
  t268 = extract<55:48>(v7391)
  t269 = extract<47:40>(v7391)
  t270 = extract<39:32>(v7391)
  t271 = extract<31:24>(v7391)
  t272 = extract<23:16>(v7391)
  t273 = extract<15:8>(v7391)
  t274 = extract<63:56>(v8102)
  t275 = extract<55:48>(v8102)
  t276 = extract<47:40>(v8102)
  t277 = extract<39:32>(v8102)
  t278 = extract<31:24>(v8102)
  t279 = extract<23:16>(v8102)
  t280 = extract<15:8>(v8102)
  t281 = extract<63:56>(v8634)
  t282 = extract<55:48>(v8634)
  t283 = extract<47:40>(v8634)
  t284 = extract<39:32>(v8634)
  t285 = extract<31:24>(v8634)
  t286 = extract<23:16>(v8634)
  t287 = extract<15:8>(v8634)
  t288 = extract<63:56>(v8133)
  t289 = extract<55:48>(v8133)
  t290 = extract<47:40>(v8133)
  t291 = extract<39:32>(v8133)
  t292 = extract<31:24>(v8133)
  t293 = extract<23:16>(v8133)
  t294 = extract<15:8>(v8133)
  t295 = extract<63:56>(v8409)
  t296 = extract<55:48>(v8409)
  t297 = extract<47:40>(v8409)
  t298 = extract<39:32>(v8409)
  t299 = extract<31:24>(v8409)
  t300 = extract<23:16>(v8409)
  t301 = extract<15:8>(v8409)
  t302 = extract<63:56>(v8519)
  t303 = extract<55:48>(v8519)
  t304 = extract<47:40>(v8519)
  t305 = extract<39:32>(v8519)
  t306 = extract<31:24>(v8519)
  t307 = extract<23:16>(v8519)
  t308 = extract<15:8>(v8519)
  t309 = extract<63:56>(v8793)
  t310 = extract<55:48>(v8793)
  t311 = extract<47:40>(v8793)
  t312 = extract<39:32>(v8793)
  t313 = extract<31:24>(v8793)
  t314 = extract<23:16>(v8793)
  t315 = extract<15:8>(v8793)
  t316 = extract<63:56>(v8872)
  t317 = extract<55:48>(v8872)
  t318 = extract<47:40>(v8872)
  t319 = extract<39:32>(v8872)
  t320 = extract<31:24>(v8872)
  t321 = extract<23:16>(v8872)
  t322 = extract<15:8>(v8872)
  t323 = extract<63:56>(v9120)
  t324 = extract<55:48>(v9120)
  t325 = extract<47:40>(v9120)
  t326 = extract<39:32>(v9120)
  t327 = extract<31:24>(v9120)
  t328 = extract<23:16>(v9120)
  t329 = extract<15:8>(v9120)
  t330 = extract<63:56>(v9190)
  t331 = extract<55:48>(v9190)
  t332 = extract<47:40>(v9190)
  t333 = extract<39:32>(v9190)
  t334 = extract<31:24>(v9190)
  t335 = extract<23:16>(v9190)
  t336 = extract<15:8>(v9190)
  t337 = extract<63:56>(v9295)
  t338 = extract<55:48>(v9295)
  t339 = extract<47:40>(v9295)
  t340 = extract<39:32>(v9295)
  t341 = extract<31:24>(v9295)
  t342 = extract<23:16>(v9295)
  t343 = extract<15:8>(v9295)
  t344 = extract<63:56>(v9517)
  t345 = extract<55:48>(v9517)
  t346 = extract<47:40>(v9517)
  t347 = extract<39:32>(v9517)
  t348 = extract<31:24>(v9517)
  t349 = extract<23:16>(v9517)
  t350 = extract<15:8>(v9517)
  t351 = extract<63:56>(v9521)
  t352 = extract<55:48>(v9521)
  t353 = extract<47:40>(v9521)
  t354 = extract<39:32>(v9521)
  t355 = extract<31:24>(v9521)
  t356 = extract<23:16>(v9521)
  t357 = extract<15:8>(v9521)
  t358 = extract<63:56>(v9541)
  t359 = extract<55:48>(v9541)
  t360 = extract<47:40>(v9541)
  t361 = extract<39:32>(v9541)
  t362 = extract<31:24>(v9541)
  t363 = extract<23:16>(v9541)
  t364 = extract<15:8>(v9541)
  t365 = extract<63:56>(v9537)
  t366 = extract<55:48>(v9537)
  t367 = extract<47:40>(v9537)
  t368 = extract<39:32>(v9537)
  t369 = extract<31:24>(v9537)
  t370 = extract<23:16>(v9537)
  t371 = extract<15:8>(v9537)
  t372 = extract<63:56>(v9495)
  t373 = extract<55:48>(v9495)
  t374 = extract<47:40>(v9495)
  t375 = extract<39:32>(v9495)
  t376 = extract<31:24>(v9495)
  t377 = extract<23:16>(v9495)
  t378 = extract<15:8>(v9495)
  t379 = extract<63:56>(v9551)
  t380 = extract<55:48>(v9551)
  t381 = extract<47:40>(v9551)
  t382 = extract<39:32>(v9551)
  t383 = extract<31:24>(v9551)
  t384 = extract<23:16>(v9551)
  t385 = extract<15:8>(v9551)
  t386 = extract<31:0>(v9509)
  t387 = (v9717 - 0xffffffffffffffff)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f05357: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18049a7ea: mov rbp, rsp
    rbp = v2770;

    // 0x18049a7f4: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x18049a7fc: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18049a80b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18049a841: mov rdi, rcx
    rdi = v2830;

    // 0x18049a844: mov r11, rcx
    r11 = v2830;

    // 0x18049a847: xor rdi, rsi
    rdi = v2832;

    // 0x18049a84e: mov rcx, rdi
    rcx = v2845;

    // 0x18049a855: mov r8, rdi
    r8 = v2845;

    // 0x18049a869: mov r9, r8
    r9 = v2889;

    // 0x18049a876: mov rdi, r11
    rdi = v2836;

    // 0x18049a879: mov rbx, r11
    rbx = v2836;

    // 0x18049a87c: xor rdi, rsi
    rdi = v2895;

    // 0x18049a883: mov rcx, rdi
    rcx = v2908;

    // 0x18049a88a: mov r8, rdi
    r8 = v2908;

    // 0x18049a89e: mov r11, r9
    r11 = v2893;

    // 0x18049a8b8: mov r8, rbx
    r8 = v2899;

    // 0x18049a8c2: xor r8, rsi
    r8 = v2966;

    // 0x18049a8c9: mov rcx, r8
    rcx = v2988;

    // 0x18049a8d0: mov r9, r8
    r9 = v2988;

    // 0x18049a8f7: or rcx, rdi
    rcx = v2959;

    // 0x18049a908: mov r8, rbx
    r8 = v2899;

    // 0x18049a90b: xor r8, rdi
    r8 = v3071;

    // 0x18049a912: mov rcx, r8
    rcx = v3082;

    // 0x18049a919: mov r9, r8
    r9 = v3082;

    // 0x18049a94b: imul rcx, r14
    rcx = v3139;

    // 0x18049a960: mov r11, r10
    r11 = v2807;

    // 0x18049a9a2: imul rdx, rdi
    rdx = v3253;

    // 0x18049a9a9: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18049a9b4: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18049a9bd: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18049a9c9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18049a9d5: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18049a9e1: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18049a9f0: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18049a9ff: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18049aa0e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18049aa2c: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18049aa3b: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18049aa70: mov rdx, rcx
    rdx = v3460;

    // 0x18049aa73: mov r8, rcx
    r8 = v3460;

    // 0x18049aa76: xor rdx, rax
    rdx = v3462;

    // 0x18049aa7d: mov rcx, rdx
    rcx = v3475;

    // 0x18049aa84: mov rdi, rdx
    rdi = v3475;

    // 0x18049aa9b: mov rsi, r8
    rsi = v3466;

    // 0x18049aa9e: mov r9, r8
    r9 = v3466;

    // 0x18049aaa1: xor rsi, rdx
    rsi = v3511;

    // 0x18049aaa8: mov rcx, rsi
    rcx = v3524;

    // 0x18049aaaf: mov r8, rsi
    r8 = v3524;

    // 0x18049aae1: mov r10, r8
    r10 = v3564;

    // 0x18049ab07: mov r8, r9
    r8 = v3515;

    // 0x18049ab0a: mov rbx, r9
    rbx = v3515;

    // 0x18049ab14: xor r8, rdi
    r8 = v3625;

    // 0x18049ab1b: mov rcx, r8
    rcx = v3649;

    // 0x18049ab22: mov r9, r8
    r9 = v3649;

    // 0x18049ab36: mov r13, r10
    r13 = v3594;

    // 0x18049ab61: mov r9, rbx
    r9 = v3629;

    // 0x18049ab64: xor r9, r8
    r9 = v3738;

    // 0x18049ab6b: mov rcx, r9
    rcx = v3749;

    // 0x18049ab72: mov r10, r9
    r10 = v3749;

    // 0x18049ab9f: or rcx, rdi
    rcx = v3736;

    // 0x18049aba2: or rax, r14
    rax = v3145;

    // 0x18049aba5: or rax, rcx
    rax = v3832;

    // 0x18049abac: imul rcx, rax
    rcx = v3846;

    // 0x18049abb0: mov r14, qword ptr [rbp - 0x28]
    r14 = v3226;

    // 0x18049abba: mov r9, qword ptr [rbp - 0x10]
    r9 = v2792;

    // 0x18049abc4: mov rdi, qword ptr [rbp - 8]
    rdi = v3200;

    // 0x18049abc8: imul rsi, rdi
    rsi = v3862;

    // 0x18049ac02: imul rsi, rax
    rsi = v3936;

    // 0x18049ac12: imul rdx, rdi
    rdx = v3950;

    // 0x18049ac34: mov r12, r11
    r12 = v3169;

    // 0x18049ac4e: mov rsi, r8
    rsi = v3915;

    // 0x18049ac54: mov r9, rcx
    r9 = v3988;

    // 0x18049ac5d: mov r10, r8
    r10 = v3915;

    // 0x18049ac60: sub r10, rcx
    r10 = v4039;

    // 0x18049ac84: or r8, r10
    r8 = v4063;

    // 0x18049ac91: mov r10, r8
    r10 = v4117;

    // 0x18049ac94: xor r10, rsi
    r10 = v4124;

    // 0x18049ac9b: mov rcx, r10
    rcx = v4135;

    // 0x18049aca2: mov r9, r10
    r9 = v4135;

    // 0x18049acb9: mov rbx, r8
    rbx = v4117;

    // 0x18049acbc: mov r11, r8
    r11 = v4117;

    // 0x18049acbf: xor rbx, r10
    rbx = v4171;

    // 0x18049acc6: mov rcx, rbx
    rcx = v4184;

    // 0x18049accd: mov r8, rbx
    r8 = v4184;

    // 0x18049ad09: mov r10, r11
    r10 = v4175;

    // 0x18049ad10: xor r10, r9
    r10 = v4264;

    // 0x18049ad17: mov rcx, r10
    rcx = v4286;

    // 0x18049ad1e: mov rbx, r10
    rbx = v4286;

    // 0x18049ad28: or rsi, rax
    rsi = v3839;

    // 0x18049ad5c: mov r10, r11
    r10 = v4175;

    // 0x18049ad5f: xor r10, r9
    r10 = v4380;

    // 0x18049ad66: mov rcx, r10
    rcx = v4391;

    // 0x18049ad6d: mov rbx, r10
    rbx = v4391;

    // 0x18049ad99: or r13, rax
    r13 = v4378;

    // 0x18049ad9c: or r13, rsi
    r13 = v4315;

    // 0x18049ada3: imul rax, r13
    rax = v4481;

    // 0x18049adad: mov r9, qword ptr [rbp - 0x10]
    r9 = v2792;

    // 0x18049adb7: mov r8, qword ptr [rbp - 8]
    r8 = v3200;

    // 0x18049adbb: imul rdi, r8
    rdi = v4495;

    // 0x18049adda: mov rdx, r12
    rdx = v3999;

    // 0x18049adf5: imul rsi, r13
    rsi = v4571;

    // 0x18049ae02: mov r12, r9
    r12 = v4503;

    // 0x18049ae08: imul rcx, r8
    rcx = v4585;

    // 0x18049ae37: mov rsi, rcx
    rsi = v4625;

    // 0x18049ae4a: mov rdi, rbx
    rdi = v4537;

    // 0x18049ae4d: sub rdi, rcx
    rdi = v4665;

    // 0x18049ae6e: or rbx, rdi
    rbx = v4689;

    // 0x18049ae7b: mov rdi, rbx
    rdi = v4743;

    // 0x18049ae7e: xor rdi, rsi
    rdi = v4750;

    // 0x18049ae85: mov rcx, rdi
    rcx = v4761;

    // 0x18049ae8c: mov rdx, rdi
    rdx = v4761;

    // 0x18049ae99: mov r8, rdx
    r8 = v4790;

    // 0x18049aea6: mov rdx, rbx
    rdx = v4743;

    // 0x18049aea9: xor rdx, rdi
    rdx = v4799;

    // 0x18049aeb0: mov rcx, rdx
    rcx = v4810;

    // 0x18049aeb7: mov r9, rdx
    r9 = v4810;

    // 0x18049aeef: mov rdi, rbx
    rdi = v4743;

    // 0x18049aef2: xor rdi, rsi
    rdi = v4890;

    // 0x18049aef9: mov rcx, rdi
    rcx = v4901;

    // 0x18049af00: mov r9, rdi
    r9 = v4901;

    // 0x18049af14: mov r11, r8
    r11 = v4839;

    // 0x18049af3f: mov r8, rbx
    r8 = v4743;

    // 0x18049af42: xor r8, rdi
    r8 = v4990;

    // 0x18049af49: mov rcx, r8
    rcx = v5001;

    // 0x18049af50: mov r9, r8
    r9 = v5001;

    // 0x18049af7a: or rcx, rsi
    rcx = v4988;

    // 0x18049af7d: or rdx, r13
    rdx = v4474;

    // 0x18049af80: or rdx, rcx
    rdx = v5084;

    // 0x18049af8a: imul rcx, rdx
    rcx = v5098;

    // 0x18049af91: mov rsi, r10
    rsi = v4629;

    // 0x18049af9a: mov r10, qword ptr [rbp - 8]
    r10 = v3200;

    // 0x18049af9e: imul rax, r10
    rax = v5112;

    // 0x18049afb3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3999;

    // 0x18049afba: mov rax, r15
    rax = v2820;

    // 0x18049afcd: imul r12, rdx
    r12 = v5186;

    // 0x18049aff6: imul r13, r10
    r13 = v5230;

    // 0x18049b040: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2794;

    // 0x18049b047: mov r8, rdi
    r8 = v5321;

    // 0x18049b04a: xor r8, rdx
    r8 = v5319;

    // 0x18049b051: mov rcx, r8
    rcx = v5332;

    // 0x18049b058: mov rsi, r8
    rsi = v5332;

    // 0x18049b080: mov r8, rdi
    r8 = v5321;

    // 0x18049b083: xor r8, rdx
    r8 = v5382;

    // 0x18049b08a: mov rcx, r8
    rcx = v5393;

    // 0x18049b091: mov r15, r8
    r15 = v5393;

    // 0x18049b0bc: mov rax, rdi
    rax = v5321;

    // 0x18049b0bf: xor rax, r8
    rax = v5449;

    // 0x18049b0c6: mov rcx, rax
    rcx = v5460;

    // 0x18049b0cd: mov r15, rax
    r15 = v5460;

    // 0x18049b109: xor rdi, rax
    rdi = v5543;

    // 0x18049b110: mov rcx, rdi
    rcx = v5552;

    // 0x18049b117: mov r8, rdi
    r8 = v5552;

    // 0x18049b142: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5144;

    // 0x18049b16b: add rax, r10
    rax = v5649;

    // 0x18049b17e: imul rax, qword ptr [rbp - 0x18]
    rax = v5667;

    // 0x18049b19e: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3515;

    // 0x18049b1a5: xor rsi, rax
    rsi = v5715;

    // 0x18049b1ac: mov rcx, rsi
    rcx = v5726;

    // 0x18049b1b3: mov rdi, rsi
    rdi = v5726;

    // 0x18049b1c8: mov rax, rdx
    rax = v5613;

    // 0x18049b1d8: mov rsi, r15
    rsi = v5713;

    // 0x18049b1e1: mov rcx, rax
    rcx = v5773;

    // 0x18049b1e4: mov r9, rax
    r9 = v5773;

    // 0x18049b1ee: sub rcx, r15
    rcx = v5801;

    // 0x18049b1f4: mov r12, qword ptr [rbp - 0x30]
    r12 = v3999;

    // 0x18049b207: mov r8, r15
    r8 = v5713;

    // 0x18049b224: or r9, rcx
    r9 = v5824;

    // 0x18049b231: mov r8, r9
    r8 = v5913;

    // 0x18049b234: xor r8, rdx
    r8 = v5920;

    // 0x18049b23b: mov rcx, r8
    rcx = v5931;

    // 0x18049b242: mov rsi, r8
    rsi = v5931;

    // 0x18049b25d: mov r8, r9
    r8 = v5913;

    // 0x18049b260: xor r8, rdx
    r8 = v5971;

    // 0x18049b267: mov rcx, r8
    rcx = v5982;

    // 0x18049b26e: mov r11, r8
    r11 = v5982;

    // 0x18049b289: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4175;

    // 0x18049b28d: xor rdx, r14
    rdx = v6022;

    // 0x18049b294: mov rcx, rdx
    rcx = v6033;

    // 0x18049b29b: mov r10, rdx
    r10 = v6033;

    // 0x18049b2b2: xor rbx, rdx
    rbx = v6069;

    // 0x18049b2b9: mov rcx, rbx
    rcx = v6078;

    // 0x18049b2c0: mov r8, rbx
    r8 = v6078;

    // 0x18049b2f7: mov r10, r8
    r10 = v6173;

    // 0x18049b30b: mov r13, qword ptr [rbp - 0x48]
    r13 = v3302;

    // 0x18049b30f: mov rsi, r13
    rsi = v6196;

    // 0x18049b312: xor rsi, rdx
    rsi = t1;

    // 0x18049b315: imul rsi, rdx
    rsi = t2;

    // 0x18049b319: mov rcx, rsi
    rcx = v6207;

    // 0x18049b31c: shr rcx, 0x3c
    rcx = t3;

    // 0x18049b320: mov rax, rsi
    rax = v6207;

    // 0x18049b323: shr rax, 0x20
    rax = t4;

    // 0x18049b327: shr rax, cl
    rax = t5;

    // 0x18049b32a: xor rax, rsi
    rax = t6;

    // 0x18049b337: mov r8, r13
    r8 = v6196;

    // 0x18049b33a: xor r8, rdi
    r8 = t7;

    // 0x18049b33d: imul r8, rdi
    r8 = t8;

    // 0x18049b341: mov rcx, r8
    rcx = v6254;

    // 0x18049b344: shr rcx, 0x3c
    rcx = t9;

    // 0x18049b348: mov rsi, r8
    rsi = v6254;

    // 0x18049b34b: shr rsi, 0x20
    rsi = t10;

    // 0x18049b34f: shr rsi, cl
    rsi = t11;

    // 0x18049b352: imul rax, rdx
    rax = t12;

    // 0x18049b356: xor rsi, r8
    rsi = t13;

    // 0x18049b359: imul rsi, rdi
    rsi = t14;

    // 0x18049b35d: xor rsi, rax
    rsi = t15;

    // 0x18049b36a: mov rdi, r13
    rdi = v6196;

    // 0x18049b36d: xor rdi, rdx
    rdi = t16;

    // 0x18049b370: imul rdi, rdx
    rdi = t17;

    // 0x18049b374: mov rcx, rdi
    rcx = v6316;

    // 0x18049b377: shr rcx, 0x3c
    rcx = t18;

    // 0x18049b37b: mov r8, rdi
    r8 = v6316;

    // 0x18049b37e: shr r8, 0x20
    r8 = t19;

    // 0x18049b382: shr r8, cl
    r8 = t20;

    // 0x18049b38f: xor rcx, rsi
    rcx = t21;

    // 0x18049b392: xor r8, rdi
    r8 = t22;

    // 0x18049b395: imul r8, rdx
    r8 = t23;

    // 0x18049b399: xor r8, rax
    r8 = t24;

    // 0x18049b3a6: xor rdi, r8
    rdi = t25;

    // 0x18049b3b8: or rdi, rcx
    rdi = t26;

    // 0x18049b3bb: sete sil
    rsi = t27;

    // 0x18049b3c9: mov r8, r13
    r8 = v6196;

    // 0x18049b3cc: xor r8, rdi
    r8 = t28;

    // 0x18049b3cf: imul r8, rdi
    r8 = t29;

    // 0x18049b3d3: mov rcx, r8
    rcx = v6418;

    // 0x18049b3d6: shr rcx, 0x3c
    rcx = t30;

    // 0x18049b3da: mov r10, r8
    r10 = v6418;

    // 0x18049b3dd: shr r10, 0x20
    r10 = t31;

    // 0x18049b3e1: shr r10, cl
    r10 = t32;

    // 0x18049b3e4: xor r10, r8
    r10 = t33;

    // 0x18049b3e7: imul r10, rdi
    r10 = t34;

    // 0x18049b3eb: xor r10, rax
    r10 = t35;

    // 0x18049b3fd: sete al
    rax = t36;

    // 0x18049b400: and eax, esi
    rax = t37;

    // 0x18049b402: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3718;

    // 0x18049b409: or rbx, qword ptr [rbp - 0xa8]
    rbx = v3605;

    // 0x18049b410: or rbx, qword ptr [rbp - 0x98]
    rbx = v3805;

    // 0x18049b421: mov rdi, r9
    rdi = v5913;

    // 0x18049b424: xor rdi, rsi
    rdi = v6508;

    // 0x18049b42b: mov rcx, rdi
    rcx = v6519;

    // 0x18049b432: mov r8, rdi
    r8 = v6519;

    // 0x18049b45d: mov r8, r9
    r8 = v5913;

    // 0x18049b460: xor r8, rdi
    r8 = v6575;

    // 0x18049b467: mov rcx, r8
    rcx = v6586;

    // 0x18049b46e: mov r10, r8
    r10 = v6586;

    // 0x18049b499: xor r9, r8
    r9 = v6642;

    // 0x18049b4a0: mov rcx, r9
    rcx = v6651;

    // 0x18049b4a7: mov r10, r9
    r10 = v6651;

    // 0x18049b4cf: or rbx, qword ptr [rbp - 0x80]
    rbx = v4447;

    // 0x18049b4d3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4360;

    // 0x18049b4da: or rcx, qword ptr [rbp - 0x90]
    rcx = v4244;

    // 0x18049b4e1: or rcx, rbx
    rcx = v6717;

    // 0x18049b4e4: or rcx, qword ptr [rbp - 0x60]
    rcx = v5057;

    // 0x18049b4e8: mov r8, qword ptr [rbp - 0x68]
    r8 = v4970;

    // 0x18049b4ec: or r8, qword ptr [rbp - 0x78]
    r8 = v4870;

    // 0x18049b4f0: or r8, rcx
    r8 = v6740;

    // 0x18049b4f3: or r8, rsi
    r8 = v6568;

    // 0x18049b4f8: or r8, rdi
    r8 = v6635;

    // 0x18049b509: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2899;

    // 0x18049b510: xor r8, rdi
    r8 = v6786;

    // 0x18049b517: mov rcx, r8
    rcx = v6797;

    // 0x18049b51e: mov r10, r8
    r10 = v6797;

    // 0x18049b52b: or r9d, eax
    r9 = t38;

    // 0x18049b544: imul rdx, r9
    rdx = t39;

    // 0x18049b548: mov rcx, r10
    rcx = v6863;

    // 0x18049b54b: sub rcx, rdx
    rcx = t40;

    // 0x18049b558: add rax, rcx
    rax = t41;

    // 0x18049b55b: imul rax, qword ptr [rbp - 0xe0]
    rax = v6897;

    // 0x18049b563: add rax, rdx
    rax = t42;

    // 0x18049b570: mov r8, r15
    r8 = v5713;

    // 0x18049b573: xor r8, rdi
    r8 = v6917;

    // 0x18049b57a: mov rcx, r8
    rcx = v6928;

    // 0x18049b581: mov rsi, r8
    rsi = v6928;

    // 0x18049b595: mov r10, r15
    r10 = v5713;

    // 0x18049b598: mov r11, r15
    r11 = v5713;

    // 0x18049b59b: xor r10, r9
    r10 = v6957;

    // 0x18049b5a2: mov rcx, r10
    rcx = v6970;

    // 0x18049b5a9: mov rdx, r10
    rdx = v6970;

    // 0x18049b5d1: mov r10, rcx
    r10 = v7030;

    // 0x18049b5e5: mov rdi, r15
    rdi = v5713;

    // 0x18049b5e8: xor rdi, rsi
    rdi = v7050;

    // 0x18049b5ef: mov rcx, rdi
    rcx = v7061;

    // 0x18049b5f6: mov r8, rdi
    r8 = v7061;

    // 0x18049b61e: mov r15, r12
    r15 = v5831;

    // 0x18049b624: mov r9, qword ptr [rbp - 8]
    r9 = v3200;

    // 0x18049b639: sub rdi, rax
    rdi = t43;

    // 0x18049b63c: imul rdi, rcx
    rdi = v7154;

    // 0x18049b640: mov r14, rdi
    r14 = v7162;

    // 0x18049b643: mov rcx, r10
    rcx = v7037;

    // 0x18049b656: mov rdi, r11
    rdi = v6961;

    // 0x18049b659: xor rdi, rsi
    rdi = v7179;

    // 0x18049b660: mov rcx, rdi
    rcx = v7190;

    // 0x18049b667: mov r8, rdi
    r8 = v7190;

    // 0x18049b678: mov rcx, r9
    rcx = v7132;

    // 0x18049b69f: mov r10, rsi
    r10 = v7272;

    // 0x18049b6b0: mov rdi, r11
    rdi = v6961;

    // 0x18049b6b3: xor rdi, rsi
    rdi = v7292;

    // 0x18049b6ba: mov rcx, rdi
    rcx = v7303;

    // 0x18049b6c1: mov r8, rdi
    r8 = v7303;

    // 0x18049b6d5: sub r8, rax
    r8 = t44;

    // 0x18049b6dc: sub r8, r14
    r8 = t45;

    // 0x18049b6e9: add r9, r8
    r9 = t46;

    // 0x18049b6f0: lea rcx, [r14 + r9]
    rcx = v7166;

    // 0x18049b6f8: add rcx, rax
    rcx = t47;

    // 0x18049b705: sub r13, rcx
    r13 = t48;

    // 0x18049b712: mov r8, r11
    r8 = v6961;

    // 0x18049b715: mov r10, r11
    r10 = v6961;

    // 0x18049b718: xor r10, rsi
    r10 = v7422;

    // 0x18049b71f: mov rcx, r10
    rcx = v7435;

    // 0x18049b726: mov rdx, r10
    rdx = v7435;

    // 0x18049b73a: mov r14, r11
    r14 = v6961;

    // 0x18049b73d: xor r14, rbx
    r14 = v7464;

    // 0x18049b744: mov rcx, r14
    rcx = v7475;

    // 0x18049b74b: mov r12, r14
    r12 = v7475;

    // 0x18049b76f: mov r11, qword ptr [rbp - 0x18]
    r11 = v5289;

    // 0x18049b77d: imul r13, rcx
    r13 = v7414;

    // 0x18049b7a7: mov rbx, r8
    rbx = v7424;

    // 0x18049b7aa: xor rbx, r10
    rbx = v7603;

    // 0x18049b7b1: mov rcx, rbx
    rcx = v7614;

    // 0x18049b7b8: mov r12, rbx
    r12 = v7614;

    // 0x18049b7f8: mov rbx, r8
    rbx = v7424;

    // 0x18049b7ff: xor rbx, r10
    rbx = v7699;

    // 0x18049b806: mov rcx, rbx
    rcx = v7721;

    // 0x18049b80d: mov r12, rbx
    r12 = v7721;

    // 0x18049b859: xor r8, rbx
    r8 = v7818;

    // 0x18049b860: mov rcx, r8
    rcx = v7827;

    // 0x18049b867: mov rsi, r8
    rsi = v7827;

    // 0x18049b87f: mov rcx, rsi
    rcx = v7867;

    // 0x18049b882: sub rcx, rax
    rcx = t49;

    // 0x18049b885: mov r8, qword ptr [rbp - 0x50]
    r8 = v7166;

    // 0x18049b889: sub rcx, r8
    rcx = t50;

    // 0x18049b88c: sub rcx, r9
    rcx = v7897;

    // 0x18049b88f: sub rcx, r13
    rcx = t51;

    // 0x18049b89c: add r12, rcx
    r12 = t52;

    // 0x18049b89f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5619;

    // 0x18049b8b0: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2794;

    // 0x18049b8b7: mov rdx, r11
    rdx = v7942;

    // 0x18049b8ba: xor rdx, rbx
    rdx = v7940;

    // 0x18049b8c1: mov rcx, rdx
    rcx = v7953;

    // 0x18049b8c8: mov rdi, rdx
    rdi = v7953;

    // 0x18049b8e0: mov rcx, rdi
    rcx = v7993;

    // 0x18049b8e3: sub rcx, rax
    rcx = t53;

    // 0x18049b8e6: sub rcx, r8
    rcx = t54;

    // 0x18049b8e9: sub rcx, r9
    rcx = v8010;

    // 0x18049b8f0: sub rcx, r13
    rcx = t55;

    // 0x18049b8f3: sub rcx, r12
    rcx = v8030;

    // 0x18049b900: add rdx, rcx
    rdx = t56;

    // 0x18049b903: add rax, qword ptr [rbp - 0xd8]
    rax = t57;

    // 0x18049b90a: add rax, qword ptr [rbp - 0x60]
    rax = t58;

    // 0x18049b90e: add rax, r13
    rax = t59;

    // 0x18049b911: add rax, r12
    rax = v8072;

    // 0x18049b91e: add r8, rax
    r8 = t60;

    // 0x18049b925: add r8, rdx
    r8 = v8090;

    // 0x18049b936: mov rax, qword ptr [rbp - 0x48]
    rax = v3302;

    // 0x18049b93a: imul r9, rax
    r9 = t61;

    // 0x18049b942: add r9, rax
    r9 = v8123;

    // 0x18049b952: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3315;

    // 0x18049b959: sub rdx, rax
    rdx = t62;

    // 0x18049b966: add rcx, rdx
    rcx = t63;

    // 0x18049b984: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5259;

    // 0x18049b988: or rdx, rsi
    rdx = v7933;

    // 0x18049b98f: or rax, rdx
    rax = v8202;

    // 0x18049b992: mov r12, r14
    r12 = v7811;

    // 0x18049b995: or rax, r14
    rax = v7811;

    // 0x18049b99c: add r10, rcx
    r10 = v8172;

    // 0x18049b99f: mov rbx, qword ptr [rbp - 8]
    rbx = v7272;

    // 0x18049b9a3: or rbx, qword ptr [rbp - 0x78]
    rbx = v7134;

    // 0x18049b9b4: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3341;

    // 0x18049b9bb: mov r14, qword ptr [rbp - 0x120]
    r14 = v3367;

    // 0x18049b9c2: sub r14, rdx
    r14 = t64;

    // 0x18049b9c5: imul r14, rbx
    r14 = v8270;

    // 0x18049b9c9: mov r15, rbx
    r15 = v8250;

    // 0x18049b9d0: sub rcx, rdx
    rcx = t65;

    // 0x18049b9d3: mov rbx, rdx
    rbx = v8266;

    // 0x18049b9d6: sub rcx, r14
    rcx = t66;

    // 0x18049b9e3: add rdx, rcx
    rdx = t67;

    // 0x18049b9e6: mov r13, qword ptr [rbp - 0x38]
    r13 = v7550;

    // 0x18049b9ea: imul rdx, r13
    rdx = v8315;

    // 0x18049b9ee: add rdx, r14
    rdx = t68;

    // 0x18049b9fb: imul r14, rbx
    r14 = t69;

    // 0x18049b9ff: lea rcx, [rdx + rbx]
    rcx = t70;

    // 0x18049ba03: sub r14, rdx
    r14 = t71;

    // 0x18049ba06: neg rdx
    rdx = t72;

    // 0x18049ba11: add rcx, rdx
    rcx = v8343;

    // 0x18049ba14: sub r14, rdx
    r14 = v8345;

    // 0x18049ba1b: mov r8, rsi
    r8 = v7933;

    // 0x18049ba22: add r14, rcx
    r14 = v8376;

    // 0x18049ba25: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7424;

    // 0x18049ba29: mov rcx, rsi
    rcx = v8417;

    // 0x18049ba2c: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3354;

    // 0x18049ba33: sub rcx, rbx
    rcx = t73;

    // 0x18049ba36: imul rcx, r15
    rcx = v8423;

    // 0x18049ba3a: mov rdx, r11
    rdx = v7942;

    // 0x18049ba3d: sub rdx, rbx
    rdx = t73;

    // 0x18049ba40: sub rdx, rcx
    rdx = t74;

    // 0x18049ba43: imul rdx, r13
    rdx = v8445;

    // 0x18049ba47: add rdx, rcx
    rdx = t75;

    // 0x18049ba54: imul rcx, rbx
    rcx = t76;

    // 0x18049ba58: add rbx, rdx
    rbx = t77;

    // 0x18049ba5b: sub rcx, rdx
    rcx = t78;

    // 0x18049ba62: add rbx, rcx
    rbx = v8471;

    // 0x18049ba65: add rcx, rdx
    rcx = v8457;

    // 0x18049ba68: neg rcx
    rcx = t79;

    // 0x18049ba6f: add rcx, rbx
    rcx = v8491;

    // 0x18049ba72: mov r15, qword ptr [rbp - 0x138]
    r15 = v3380;

    // 0x18049ba79: sub r15, rsi
    r15 = v8527;

    // 0x18049ba80: mov r13, r11
    r13 = v7942;

    // 0x18049ba83: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3393;

    // 0x18049ba8a: sub rbx, r11
    rbx = v8543;

    // 0x18049ba91: mov r12, rbx
    r12 = v8553;

    // 0x18049ba94: mov rax, qword ptr [rbp - 0x80]
    rax = v7248;

    // 0x18049ba9f: add r15, rsi
    r15 = v8417;

    // 0x18049baa2: add r12, r11
    r12 = v7942;

    // 0x18049bab9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8180;

    // 0x18049baca: mov rax, qword ptr [rbp - 0xf0]
    rax = v2673;

    // 0x18049bad1: mov r11, qword ptr [rbp - 0x18]
    r11 = v8102;

    // 0x18049bb1a: sub rax, r13
    rax = v8737;

    // 0x18049bb1d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6834;

    // 0x18049bb29: sub rbx, rax
    rbx = v8755;

    // 0x18049bb2c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3145;

    // 0x18049bb37: add rbx, rax
    rbx = v8751;

    // 0x18049bb4b: mov rax, rsi
    rax = v8749;

    // 0x18049bb4e: or rax, rcx
    rax = t80;

    // 0x18049bb51: imul r11, rax
    r11 = t81;

    // 0x18049bb55: mov rcx, rax
    rcx = v8793;

    // 0x18049bb5c: mov rax, qword ptr [rbp - 0x70]
    rax = v7867;

    // 0x18049bb60: sub rax, r11
    rax = t82;

    // 0x18049bb6d: add rsi, rax
    rsi = t83;

    // 0x18049bb70: mov r14, qword ptr [rbp - 0x58]
    r14 = v8227;

    // 0x18049bb7f: sub rdi, r11
    rdi = t84;

    // 0x18049bb82: sub rdi, rsi
    rdi = v8854;

    // 0x18049bb8f: add rax, rdi
    rax = t85;

    // 0x18049bba3: imul rax, rcx
    rax = t86;

    // 0x18049bbb1: add rsi, rax
    rsi = t87;

    // 0x18049bbb4: mov rcx, qword ptr [rbp - 8]
    rcx = v8250;

    // 0x18049bbb8: imul rsi, rcx
    rsi = v8899;

    // 0x18049bbbc: sub rax, rsi
    rax = t88;

    // 0x18049bbc9: add r12, rax
    r12 = t89;

    // 0x18049bbcc: mov r8, qword ptr [rbp - 0x38]
    r8 = v7550;

    // 0x18049bbd0: imul r12, r8
    r12 = v8923;

    // 0x18049bbd4: sub rax, r12
    rax = t90;

    // 0x18049bbe1: add r15, rax
    r15 = t91;

    // 0x18049bbe8: sub rax, r15
    rax = v8937;

    // 0x18049bbf5: add r9, rax
    r9 = t92;

    // 0x18049bc02: imul rdx, qword ptr [rbp - 0xf8]
    rdx = t93;

    // 0x18049bc0a: mov rax, qword ptr [rbp - 0x20]
    rax = v7933;

    // 0x18049bc27: mov r13, r8
    r13 = v8931;

    // 0x18049bc2a: sub r10, rbx
    r10 = v8991;

    // 0x18049bc2d: mov r8, rbx
    r8 = v8773;

    // 0x18049bc37: sub r10, rcx
    r10 = v9006;

    // 0x18049bc3e: sub r8, rcx
    r8 = v9016;

    // 0x18049bc41: sub r8, r10
    r8 = v9040;

    // 0x18049bc48: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8872;

    // 0x18049bc57: or rax, r13
    rax = v9004;

    // 0x18049bc5a: or rax, r14
    rax = v9070;

    // 0x18049bc62: or rax, r13
    rax = v9077;

    // 0x18049bc65: mov r13, qword ptr [rbp - 0x100]
    r13 = v3406;

    // 0x18049bc6c: imul r13, rax
    r13 = v9093;

    // 0x18049bc70: add r13, qword ptr [rbp - 0x48]
    r13 = v9095;

    // 0x18049bc74: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2673;

    // 0x18049bc82: add rdx, qword ptr [rbp - 0xf8]
    rdx = v3419;

    // 0x18049bc90: add rdi, rcx
    rdi = v9024;

    // 0x18049bc93: add rdi, r10
    rdi = v9036;

    // 0x18049bc96: add r8, rdi
    r8 = v9147;

    // 0x18049bca0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3432;

    // 0x18049bca7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7424;

    // 0x18049bcab: sub rcx, rdx
    rcx = v9174;

    // 0x18049bcae: imul rcx, rax
    rcx = v9178;

    // 0x18049bcb2: add rcx, rdx
    rcx = v9186;

    // 0x18049bcbc: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7677;

    // 0x18049bcca: mov rax, qword ptr [rbp - 0xa8]
    rax = v7590;

    // 0x18049bcd1: or rax, qword ptr [rbp - 0x28]
    rax = v9218;

    // 0x18049bcd8: mov rcx, rax
    rcx = v9227;

    // 0x18049bce5: imul rax, rcx
    rax = v9236;

    // 0x18049bd05: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3289;

    // 0x18049bd0c: add r11, rcx
    r11 = t94;

    // 0x18049bd0f: add r11, qword ptr [rbp - 0xd0]
    r11 = v9269;

    // 0x18049bd20: add rax, r11
    rax = t95;

    // 0x18049bd23: add rax, rbx
    rax = v9287;

    // 0x18049bd4f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6173;

    // 0x18049bd56: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6863;

    // 0x18049bd6d: imul rax, qword ptr [rbp - 0xe0]
    rax = v9354;

    // 0x18049bd99: imul rax, qword ptr [rbp - 0x10]
    rax = t96;

    // 0x18049bd9e: add rax, qword ptr [rbp - 0x150]
    rax = t97;

    // 0x18049bda5: add rsi, rax
    rsi = t98;

    // 0x18049bda8: add rsi, r12
    rsi = t99;

    // 0x18049bdab: add rsi, r15
    rsi = v9425;

    // 0x18049bdae: add rsi, r9
    rsi = v9433;

    // 0x18049bdbb: add rax, rsi
    rax = t100;

    // 0x18049bdbe: add rax, qword ptr [rbp - 0x18]
    rax = t101;

    // 0x18049bdc2: mov r12, r14
    r12 = v9107;

    // 0x18049bdcc: pop rbp
    rbp = v2057;

    // 0x18039cf54: mov rsp, r12
    rsp = v9467;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8133;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8240;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8409;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8519;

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
    r9 = v8568;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8576;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9099;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9120;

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
    rax = v9155;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9190;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9252;

    // 0x18019ce27: mov rbx, r9
    rbx = v9523;

    // 0x18019ce2a: mov eax, ecx
    rax = t102;

    // 0x18019ce36: mov r10, rbx
    r10 = v9677;

    // 0x18019ce39: imul r10, r9
    r10 = 0x0;

    // 0x18019ce3d: mov r13, r10
    r13 = v9686;

    // 0x18019ce44: mov rcx, r10
    rcx = v9686;

    // 0x18019ce4e: mov edi, r8d
    rdi = 0x2;

    // 0x18019ce51: mov rsi, rdx
    rsi = v9511;

    // 0x18019ce54: xor r13, r10
    r13 = v9708;

    // 0x18019ce5b: xor r13, rbx
    r13 = v9726;

    // 0x18019ceb1: xor ebp, 0xb5c8b67
    rbp = 0xb5c8b67;

    // 0x18019cee6: xor r14d, r14d
    r14 = 0x0;

    // 0x18019cf0b: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019cf27: mov r15, qword ptr [rdx + rax]
    r15 = 0x0;

    // 0x18019cf43: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019cf5f: xor r8, rbx
    r8 = v9869;

    // 0x18019cf62: xor r8, rax
    r8 = v9871;

    // 0x18019cf6f: imul rax, r13
    rax = 0x0;

    // 0x18019cf7a: sub r9, rax
    r9 = v9891;

    // 0x18019cf7d: call r9
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t103;
    *(uint8_t*)0x7fff001fee4e = t104;
    *(uint8_t*)0x7fff001fee4d = t105;
    *(uint8_t*)0x7fff001fee4c = t106;
    *(uint8_t*)0x7fff001fee4b = t107;
    *(uint8_t*)0x7fff001fee4a = t108;
    *(uint8_t*)0x7fff001fee49 = t109;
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
    *(uint8_t*)0x7fff001fee7f = t110;
    *(uint8_t*)0x7fff001fee7e = t111;
    *(uint8_t*)0x7fff001fee7d = t112;
    *(uint8_t*)0x7fff001fee7c = t113;
    *(uint8_t*)0x7fff001fee7b = t114;
    *(uint8_t*)0x7fff001fee7a = t115;
    *(uint8_t*)0x7fff001fee79 = t116;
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
    *(uint8_t*)0x7fff001fee27 = t117;
    *(uint8_t*)0x7fff001fee26 = t118;
    *(uint8_t*)0x7fff001fee25 = t119;
    *(uint8_t*)0x7fff001fee24 = t120;
    *(uint8_t*)0x7fff001fee23 = t121;
    *(uint8_t*)0x7fff001fee22 = t122;
    *(uint8_t*)0x7fff001fee21 = t123;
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
    *(uint8_t*)0x7fff001feebf = t124;
    *(uint8_t*)0x7fff001feebe = t125;
    *(uint8_t*)0x7fff001feebd = t126;
    *(uint8_t*)0x7fff001feebc = t127;
    *(uint8_t*)0x7fff001feebb = t128;
    *(uint8_t*)0x7fff001feeba = t129;
    *(uint8_t*)0x7fff001feeb9 = t130;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t131;
    *(uint8_t*)0x7fff001feec6 = t132;
    *(uint8_t*)0x7fff001feec5 = t133;
    *(uint8_t*)0x7fff001feec4 = t134;
    *(uint8_t*)0x7fff001feec3 = t135;
    *(uint8_t*)0x7fff001feec2 = t136;
    *(uint8_t*)0x7fff001feec1 = t137;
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
    *(uint8_t*)0x7fff001feee7 = t138;
    *(uint8_t*)0x7fff001feee6 = t139;
    *(uint8_t*)0x7fff001feee5 = t140;
    *(uint8_t*)0x7fff001feee4 = t141;
    *(uint8_t*)0x7fff001feee3 = t142;
    *(uint8_t*)0x7fff001feee2 = t143;
    *(uint8_t*)0x7fff001feee1 = t144;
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
    *(uint8_t*)0x7fff001feeff = t145;
    *(uint8_t*)0x7fff001feefe = t146;
    *(uint8_t*)0x7fff001feefd = t147;
    *(uint8_t*)0x7fff001feefc = t148;
    *(uint8_t*)0x7fff001feefb = t149;
    *(uint8_t*)0x7fff001feefa = t150;
    *(uint8_t*)0x7fff001feef9 = t151;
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
    *(uint8_t*)0x7fff001fef0f = t152;
    *(uint8_t*)0x7fff001fef0e = t153;
    *(uint8_t*)0x7fff001fef0d = t154;
    *(uint8_t*)0x7fff001fef0c = t155;
    *(uint8_t*)0x7fff001fef0b = t156;
    *(uint8_t*)0x7fff001fef0a = t157;
    *(uint8_t*)0x7fff001fef09 = t158;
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
    *(uint8_t*)0x7fff001fef37 = t159;
    *(uint8_t*)0x7fff001fef36 = t160;
    *(uint8_t*)0x7fff001fef35 = t161;
    *(uint8_t*)0x7fff001fef34 = t162;
    *(uint8_t*)0x7fff001fef33 = t163;
    *(uint8_t*)0x7fff001fef32 = t164;
    *(uint8_t*)0x7fff001fef31 = t165;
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
    *(uint8_t*)0x7fff001fef67 = t166;
    *(uint8_t*)0x7fff001fef66 = t167;
    *(uint8_t*)0x7fff001fef65 = t168;
    *(uint8_t*)0x7fff001fef64 = t169;
    *(uint8_t*)0x7fff001fef63 = t170;
    *(uint8_t*)0x7fff001fef62 = t171;
    *(uint8_t*)0x7fff001fef61 = t172;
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
    *(uint8_t*)0x7fff001fef7f = t173;
    *(uint8_t*)0x7fff001fef7e = t174;
    *(uint8_t*)0x7fff001fef7d = t175;
    *(uint8_t*)0x7fff001fef7c = t176;
    *(uint8_t*)0x7fff001fef7b = t177;
    *(uint8_t*)0x7fff001fef7a = t178;
    *(uint8_t*)0x7fff001fef79 = t179;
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
    *(uint8_t*)0x7fff001fefbf = t180;
    *(uint8_t*)0x7fff001fefbe = t181;
    *(uint8_t*)0x7fff001fefbd = t182;
    *(uint8_t*)0x7fff001fefbc = t183;
    *(uint8_t*)0x7fff001fefbb = t184;
    *(uint8_t*)0x7fff001fefba = t185;
    *(uint8_t*)0x7fff001fefb9 = t186;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b6584: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f05368: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f05379: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18049a7e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t180;
    *(uint8_t*)0x7fff001fee36 = t181;
    *(uint8_t*)0x7fff001fee35 = t182;
    *(uint8_t*)0x7fff001fee34 = t183;
    *(uint8_t*)0x7fff001fee33 = t184;
    *(uint8_t*)0x7fff001fee32 = t185;
    *(uint8_t*)0x7fff001fee31 = t186;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18049a804: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x18049a8bb: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v2899;

    // 0x18049a8e4: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2955;

    // 0x18049a937: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049a94f: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3145;

    // 0x18049a963: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x82f8c7461b188e0d;

    // 0x18049a979: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x82f8c7461b188e0e;

    // 0x18049a980: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3200;

    // 0x18049a98b: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x18049a992: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3226;

    // 0x18049a9ad: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x10;
    *(uint8_t*)0x7fff001fed5e = 0xd9;
    *(uint8_t*)0x7fff001fed5d = 0x9e;
    *(uint8_t*)0x7fff001fed5c = 0xb;
    *(uint8_t*)0x7fff001fed5b = 0xe9;
    *(uint8_t*)0x7fff001fed5a = 0x8;
    *(uint8_t*)0x7fff001fed59 = 0xbb;
    *(uint64_t*)0x7fff001fed58 = v3289;

    // 0x18049a9b9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t187;
    *(uint8_t*)0x7fff001fedee = t188;
    *(uint8_t*)0x7fff001feded = t189;
    *(uint8_t*)0x7fff001fedec = t190;
    *(uint8_t*)0x7fff001fedeb = t191;
    *(uint8_t*)0x7fff001fedea = t192;
    *(uint8_t*)0x7fff001fede9 = t193;
    *(uint64_t*)0x7fff001fede8 = v3302;

    // 0x18049a9c2: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t194;
    *(uint8_t*)0x7fff001fed76 = t195;
    *(uint8_t*)0x7fff001fed75 = t196;
    *(uint8_t*)0x7fff001fed74 = t197;
    *(uint8_t*)0x7fff001fed73 = t198;
    *(uint8_t*)0x7fff001fed72 = t199;
    *(uint8_t*)0x7fff001fed71 = t200;
    *(uint64_t*)0x7fff001fed70 = v3315;

    // 0x18049a9ce: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x7f;
    *(uint8_t*)0x7fff001fece2 = 0xff;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint64_t*)0x7fff001fece0 = v3328;

    // 0x18049a9da: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t201;
    *(uint8_t*)0x7fff001fed0e = t202;
    *(uint8_t*)0x7fff001fed0d = t203;
    *(uint8_t*)0x7fff001fed0c = t204;
    *(uint8_t*)0x7fff001fed0b = t205;
    *(uint8_t*)0x7fff001fed0a = t206;
    *(uint8_t*)0x7fff001fed09 = t207;
    *(uint64_t*)0x7fff001fed08 = v3341;

    // 0x18049a9e9: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t208;
    *(uint8_t*)0x7fff001fed06 = t209;
    *(uint8_t*)0x7fff001fed05 = t210;
    *(uint8_t*)0x7fff001fed04 = t211;
    *(uint8_t*)0x7fff001fed03 = t212;
    *(uint8_t*)0x7fff001fed02 = t213;
    *(uint8_t*)0x7fff001fed01 = t214;
    *(uint64_t*)0x7fff001fed00 = v3354;

    // 0x18049a9f8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t215;
    *(uint8_t*)0x7fff001fed16 = t216;
    *(uint8_t*)0x7fff001fed15 = t217;
    *(uint8_t*)0x7fff001fed14 = t218;
    *(uint8_t*)0x7fff001fed13 = t219;
    *(uint8_t*)0x7fff001fed12 = t220;
    *(uint8_t*)0x7fff001fed11 = t221;
    *(uint64_t*)0x7fff001fed10 = v3367;

    // 0x18049aa07: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t222;
    *(uint8_t*)0x7fff001fecfe = t223;
    *(uint8_t*)0x7fff001fecfd = t224;
    *(uint8_t*)0x7fff001fecfc = t225;
    *(uint8_t*)0x7fff001fecfb = t226;
    *(uint8_t*)0x7fff001fecfa = t227;
    *(uint8_t*)0x7fff001fecf9 = t228;
    *(uint64_t*)0x7fff001fecf8 = v3380;

    // 0x18049aa16: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t229;
    *(uint8_t*)0x7fff001fed6e = t230;
    *(uint8_t*)0x7fff001fed6d = t231;
    *(uint8_t*)0x7fff001fed6c = t232;
    *(uint8_t*)0x7fff001fed6b = t233;
    *(uint8_t*)0x7fff001fed6a = t234;
    *(uint8_t*)0x7fff001fed69 = t235;
    *(uint64_t*)0x7fff001fed68 = v3393;

    // 0x18049aa25: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3406;

    // 0x18049aa34: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t236;
    *(uint8_t*)0x7fff001fed3e = t237;
    *(uint8_t*)0x7fff001fed3d = t238;
    *(uint8_t*)0x7fff001fed3c = t239;
    *(uint8_t*)0x7fff001fed3b = t240;
    *(uint8_t*)0x7fff001fed3a = t241;
    *(uint8_t*)0x7fff001fed39 = t242;
    *(uint64_t*)0x7fff001fed38 = v3419;

    // 0x18049aa43: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t243;
    *(uint8_t*)0x7fff001fecf6 = t244;
    *(uint8_t*)0x7fff001fecf5 = t245;
    *(uint8_t*)0x7fff001fecf4 = t246;
    *(uint8_t*)0x7fff001fecf3 = t247;
    *(uint8_t*)0x7fff001fecf2 = t248;
    *(uint8_t*)0x7fff001fecf1 = t249;
    *(uint64_t*)0x7fff001fecf0 = v3432;

    // 0x18049aa52: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3445;

    // 0x18049aaf3: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3605;

    // 0x18049ab0d: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3515;

    // 0x18049ab39: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3594;

    // 0x18049ab4c: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3718;

    // 0x18049ab95: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3805;

    // 0x18049abd9: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x18049ac6e: cmp r10, rsi
    *(bytes<0>*)<sym> = v4063;

    // 0x18049ac75: cmp r9, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18049acf4: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4244;

    // 0x18049ad0c: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4175;

    // 0x18049ad35: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4224;

    // 0x18049ad48: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4360;

    // 0x18049ad91: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4447;

    // 0x18049addd: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0xfa;
    *(uint8_t*)0x7fff001fee06 = 0x4b;
    *(uint8_t*)0x7fff001fee05 = 0x98;
    *(uint8_t*)0x7fff001fee04 = 0xdb;
    *(uint8_t*)0x7fff001fee03 = 0x54;
    *(uint8_t*)0x7fff001fee02 = 0x39;
    *(uint8_t*)0x7fff001fee01 = 0x8b;
    *(uint64_t*)0x7fff001fee00 = v3999;

    // 0x18049ae5b: cmp rdi, rsi
    *(bytes<0>*)<sym> = v4689;

    // 0x18049ae61: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18049aede: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4870;

    // 0x18049af17: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x3;
    *(uint8_t*)0x7fff001fed2e = 0xb7;
    *(uint8_t*)0x7fff001fed2d = 0x1d;
    *(uint8_t*)0x7fff001fed2c = 0x6d;
    *(uint8_t*)0x7fff001fed2b = 0x32;
    *(uint8_t*)0x7fff001fed2a = 0xa5;
    *(uint8_t*)0x7fff001fed29 = 0x24;
    *(uint64_t*)0x7fff001fed28 = v4839;

    // 0x18049af2d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4970;

    // 0x18049af73: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5057;

    // 0x18049afa5: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5144;

    // 0x18049afe2: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5207;

    // 0x18049b006: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x2651a7a6e444ea05;

    // 0x18049b00c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5259;

    // 0x18049b01c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x2651a7a6e444ea06;

    // 0x18049b022: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5289;

    // 0x18049b0de: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x3c;
    *(uint8_t*)0x7fff001fed26 = 0x36;
    *(uint8_t*)0x7fff001fed25 = 0x2e;
    *(uint8_t*)0x7fff001fed24 = 0x66;
    *(uint8_t*)0x7fff001fed23 = 0x82;
    *(uint8_t*)0x7fff001fed22 = 0x25;
    *(uint8_t*)0x7fff001fed21 = 0xef;
    *(uint64_t*)0x7fff001fed20 = v5378;

    // 0x18049b135: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5c7077930c596a78;

    // 0x18049b155: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5619;

    // 0x18049b1e7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5773;

    // 0x18049b20e: cmp rcx, rdx
    *(bytes<0>*)<sym> = v5824;

    // 0x18049b215: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18049b2fa: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x43;
    *(uint8_t*)0x7fff001fed86 = 0x83;
    *(uint8_t*)0x7fff001fed85 = 0xf4;
    *(uint8_t*)0x7fff001fed84 = 0xd0;
    *(uint8_t*)0x7fff001fed83 = 0xf3;
    *(uint8_t*)0x7fff001fed82 = 0x7c;
    *(uint8_t*)0x7fff001fed81 = 0x3b;
    *(uint64_t*)0x7fff001fed80 = v6173;

    // 0x18049b3fa: cmp r10, rcx
    *(bytes<0>*)<sym> = t250;

    // 0x18049b400: and eax, esi
    *(bytes<0>*)<sym> = t251;

    // 0x18049b4c8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18049b52b: or r9d, eax
    *(bytes<0>*)<sym> = t252;

    // 0x18049b52e: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
    *(uint64_t*)0x7fff001fee20 = v6834;

    // 0x18049b53d: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x3b;
    *(uint8_t*)0x7fff001fed7e = 0xbb;
    *(uint8_t*)0x7fff001fed7d = 0x73;
    *(uint8_t*)0x7fff001fed7c = 0x74;
    *(uint8_t*)0x7fff001fed7b = 0xad;
    *(uint8_t*)0x7fff001fed7a = 0xaf;
    *(uint8_t*)0x7fff001fed79 = 0xf4;
    *(uint64_t*)0x7fff001fed78 = v6863;

    // 0x18049b5d4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x1d;
    *(uint8_t*)0x7fff001feda6 = 0xd5;
    *(uint8_t*)0x7fff001feda5 = 0x47;
    *(uint8_t*)0x7fff001feda4 = 0x98;
    *(uint8_t*)0x7fff001feda3 = 0xb2;
    *(uint8_t*)0x7fff001feda2 = 0x24;
    *(uint8_t*)0x7fff001feda1 = 0x79;
    *(uint64_t*)0x7fff001feda0 = v7030;

    // 0x18049b617: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x72;
    *(uint8_t*)0x7fff001fedae = 0x4b;
    *(uint8_t*)0x7fff001fedad = 0x8e;
    *(uint8_t*)0x7fff001fedac = 0x54;
    *(uint8_t*)0x7fff001fedab = 0x15;
    *(uint8_t*)0x7fff001fedaa = 0x5a;
    *(uint8_t*)0x7fff001feda9 = 0x6f;
    *(uint64_t*)0x7fff001feda8 = v7110;

    // 0x18049b62b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7134;

    // 0x18049b68d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xc8;
    *(uint8_t*)0x7fff001fedb6 = 0x67;
    *(uint8_t*)0x7fff001fedb5 = 0x5c;
    *(uint8_t*)0x7fff001fedb4 = 0xfb;
    *(uint8_t*)0x7fff001fedb3 = 0x55;
    *(uint8_t*)0x7fff001fedb2 = 0x4d;
    *(uint8_t*)0x7fff001fedb1 = 0x24;
    *(uint64_t*)0x7fff001fedb0 = v7248;

    // 0x18049b6a2: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7272;

    // 0x18049b6d8: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t260;
    *(uint8_t*)0x7fff001fede6 = t261;
    *(uint8_t*)0x7fff001fede5 = t262;
    *(uint8_t*)0x7fff001fede4 = t263;
    *(uint8_t*)0x7fff001fede3 = t264;
    *(uint8_t*)0x7fff001fede2 = t265;
    *(uint8_t*)0x7fff001fede1 = t266;
    *(uint64_t*)0x7fff001fede0 = v7166;

    // 0x18049b6f4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t267;
    *(uint8_t*)0x7fff001fedd6 = t268;
    *(uint8_t*)0x7fff001fedd5 = t269;
    *(uint8_t*)0x7fff001fedd4 = t270;
    *(uint8_t*)0x7fff001fedd3 = t271;
    *(uint8_t*)0x7fff001fedd2 = t272;
    *(uint8_t*)0x7fff001fedd1 = t273;
    *(uint64_t*)0x7fff001fedd0 = v7391;

    // 0x18049b779: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7550;

    // 0x18049b796: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7590;

    // 0x18049b7e0: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7677;

    // 0x18049b7fb: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7424;

    // 0x18049b830: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc288185dc2faff7b;

    // 0x18049b837: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7792;

    // 0x18049b87b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xde;
    *(uint8_t*)0x7fff001fedc6 = 0xc0;
    *(uint8_t*)0x7fff001fedc5 = 0xd3;
    *(uint8_t*)0x7fff001fedc4 = 0x8b;
    *(uint8_t*)0x7fff001fedc3 = 0xc9;
    *(uint8_t*)0x7fff001fedc2 = 0x29;
    *(uint8_t*)0x7fff001fedc1 = 0x59;
    *(uint64_t*)0x7fff001fedc0 = v7867;

    // 0x18049b928: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t274;
    *(uint8_t*)0x7fff001fee1e = t275;
    *(uint8_t*)0x7fff001fee1d = t276;
    *(uint8_t*)0x7fff001fee1c = t277;
    *(uint8_t*)0x7fff001fee1b = t278;
    *(uint8_t*)0x7fff001fee1a = t279;
    *(uint8_t*)0x7fff001fee19 = t280;
    *(uint64_t*)0x7fff001fee18 = v8102;

    // 0x18049b97a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8180;

    // 0x18049b98b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8202;

    // 0x18049b9cc: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8250;

    // 0x18049ba0d: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8227;

    // 0x18049ba1e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7933;

    // 0x18049baa8: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8584;

    // 0x18049baac: sub qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v3406;

    // 0x18049bad5: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t281;
    *(uint8_t*)0x7fff001fee46 = t282;
    *(uint8_t*)0x7fff001fee45 = t283;
    *(uint8_t*)0x7fff001fee44 = t284;
    *(uint8_t*)0x7fff001fee43 = t285;
    *(uint8_t*)0x7fff001fee42 = t286;
    *(uint8_t*)0x7fff001fee41 = t287;
    *(uint64_t*)0x7fff001fee40 = v8634;

    // 0x18049bad8: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
    *(uint64_t*)0x7fff001fee48 = v8133;

    // 0x18049badc: mov qword ptr [rax + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8240;

    // 0x18049bae0: mov qword ptr [rax + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t295;
    *(uint8_t*)0x7fff001feebe = t296;
    *(uint8_t*)0x7fff001feebd = t297;
    *(uint8_t*)0x7fff001feebc = t298;
    *(uint8_t*)0x7fff001feebb = t299;
    *(uint8_t*)0x7fff001feeba = t300;
    *(uint8_t*)0x7fff001feeb9 = t301;
    *(uint64_t*)0x7fff001feeb8 = v8409;

    // 0x18049bae4: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t302;
    *(uint8_t*)0x7fff001feec6 = t303;
    *(uint8_t*)0x7fff001feec5 = t304;
    *(uint8_t*)0x7fff001feec4 = t305;
    *(uint8_t*)0x7fff001feec3 = t306;
    *(uint8_t*)0x7fff001feec2 = t307;
    *(uint8_t*)0x7fff001feec1 = t308;
    *(uint64_t*)0x7fff001feec0 = v8519;

    // 0x18049baeb: mov qword ptr [rax + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v8568;

    // 0x18049baf2: mov qword ptr [rax + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8576;

    // 0x18049bb58: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t309;
    *(uint8_t*)0x7fff001fee26 = t310;
    *(uint8_t*)0x7fff001fee25 = t311;
    *(uint8_t*)0x7fff001fee24 = t312;
    *(uint8_t*)0x7fff001fee23 = t313;
    *(uint8_t*)0x7fff001fee22 = t314;
    *(uint8_t*)0x7fff001fee21 = t315;
    *(uint64_t*)0x7fff001fee20 = v8793;

    // 0x18049bb78: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8839;

    // 0x18049bb92: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t316;
    *(uint8_t*)0x7fff001fed6e = t317;
    *(uint8_t*)0x7fff001fed6d = t318;
    *(uint8_t*)0x7fff001fed6c = t319;
    *(uint8_t*)0x7fff001fed6b = t320;
    *(uint8_t*)0x7fff001fed6a = t321;
    *(uint8_t*)0x7fff001fed69 = t322;
    *(uint64_t*)0x7fff001fed68 = v8872;

    // 0x18049bc7b: mov qword ptr [r14 + 0xf8], r13
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9099;

    // 0x18049bc89: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
    *(uint64_t*)0x7fff001fef60 = v9120;

    // 0x18049bc99: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9155;

    // 0x18049bcb5: mov qword ptr [r14 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t330;
    *(uint8_t*)0x7fff001fefbe = t331;
    *(uint8_t*)0x7fff001fefbd = t332;
    *(uint8_t*)0x7fff001fefbc = t333;
    *(uint8_t*)0x7fff001fefbb = t334;
    *(uint8_t*)0x7fff001fefba = t335;
    *(uint8_t*)0x7fff001fefb9 = t336;
    *(uint64_t*)0x7fff001fefb8 = v9190;

    // 0x18049bcfe: mov qword ptr [r14 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v9252;

    // 0x18049bd26: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t337;
    *(uint8_t*)0x7fff001fefde = t338;
    *(uint8_t*)0x7fff001fefdd = t339;
    *(uint8_t*)0x7fff001fefdc = t340;
    *(uint8_t*)0x7fff001fefdb = t341;
    *(uint8_t*)0x7fff001fefda = t342;
    *(uint8_t*)0x7fff001fefd9 = t343;
    *(uint64_t*)0x7fff001fefd8 = v9295;

    // 0x18049bd37: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9314;

    // 0x18049bd48: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9327;

    // 0x18049bd88: mov qword ptr [r14 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v9384;

    // 0x18039cf57: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x18039cf5c;

    // 0x18039cf64: call 0x18019ce17
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x18039cf69;

    // 0x18019ce17: push r15
    *(uint8_t*)0x7fff001feff7 = t344;
    *(uint8_t*)0x7fff001feff6 = t345;
    *(uint8_t*)0x7fff001feff5 = t346;
    *(uint8_t*)0x7fff001feff4 = t347;
    *(uint8_t*)0x7fff001feff3 = t348;
    *(uint8_t*)0x7fff001feff2 = t349;
    *(uint8_t*)0x7fff001feff1 = t350;
    *(uint64_t*)0x7fff001feff0 = v9517;

    // 0x18019ce19: push r14
    *(uint8_t*)0x7fff001fefef = t351;
    *(uint8_t*)0x7fff001fefee = t352;
    *(uint8_t*)0x7fff001fefed = t353;
    *(uint8_t*)0x7fff001fefec = t354;
    *(uint8_t*)0x7fff001fefeb = t355;
    *(uint8_t*)0x7fff001fefea = t356;
    *(uint8_t*)0x7fff001fefe9 = t357;
    *(uint64_t*)0x7fff001fefe8 = v9521;

    // 0x18019ce1b: push r13
    *(uint8_t*)0x7fff001fefe7 = t358;
    *(uint8_t*)0x7fff001fefe6 = t359;
    *(uint8_t*)0x7fff001fefe5 = t360;
    *(uint8_t*)0x7fff001fefe4 = t361;
    *(uint8_t*)0x7fff001fefe3 = t362;
    *(uint8_t*)0x7fff001fefe2 = t363;
    *(uint8_t*)0x7fff001fefe1 = t364;
    *(uint64_t*)0x7fff001fefe0 = v9541;

    // 0x18019ce1d: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9531;

    // 0x18019ce1f: push rsi
    *(uint8_t*)0x7fff001fefd7 = t365;
    *(uint8_t*)0x7fff001fefd6 = t366;
    *(uint8_t*)0x7fff001fefd5 = t367;
    *(uint8_t*)0x7fff001fefd4 = t368;
    *(uint8_t*)0x7fff001fefd3 = t369;
    *(uint8_t*)0x7fff001fefd2 = t370;
    *(uint8_t*)0x7fff001fefd1 = t371;
    *(uint64_t*)0x7fff001fefd0 = v9537;

    // 0x18019ce20: push rdi
    *(uint8_t*)0x7fff001fefcf = t372;
    *(uint8_t*)0x7fff001fefce = t373;
    *(uint8_t*)0x7fff001fefcd = t374;
    *(uint8_t*)0x7fff001fefcc = t375;
    *(uint8_t*)0x7fff001fefcb = t376;
    *(uint8_t*)0x7fff001fefca = t377;
    *(uint8_t*)0x7fff001fefc9 = t378;
    *(uint64_t*)0x7fff001fefc8 = v9495;

    // 0x18019ce21: push rbp
    *(uint8_t*)0x7fff001fefc7 = t379;
    *(uint8_t*)0x7fff001fefc6 = t380;
    *(uint8_t*)0x7fff001fefc5 = t381;
    *(uint8_t*)0x7fff001fefc4 = t382;
    *(uint8_t*)0x7fff001fefc3 = t383;
    *(uint8_t*)0x7fff001fefc2 = t384;
    *(uint8_t*)0x7fff001fefc1 = t385;
    *(uint64_t*)0x7fff001fefc0 = v9551;

    // 0x18019ce22: push rbx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9529;

    // 0x18019ce2a: mov eax, ecx
    *(bytes<0>*)<sym> = t386;

    // 0x18019ce5e: mov qword ptr [rsp + 0x28], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x18019ce6a: cmp r8d, 0x1f
    *(bytes<0>*)<sym> = 0xffffffe3;

    // 0x18019ce70: cmp edi, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x18019cec6: test eax, eax
    *(bytes<0>*)<sym> = v9679;

    // 0x18019cee9: cmp rsi, -1
    *(bytes<0>*)<sym> = t387;

    // 0x18019cf7d: call r9
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x19;
    *(uint8_t*)0x7fff001fef79 = 0xcf;
    *(uint64_t*)0x7fff001fef78 = 0x18019cf80;

    // 0x8dd6ae6344c9a991: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

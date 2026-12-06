# Devirtualized pseudocode — chain bdll_180406b6f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180406b6f` |
| seed | `0xc5073a2aff37f9da` |
| insns_emulated | `838` |
| expected_insns | `746` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 748 |
| raw mem_writes | 975 |
| stmts after lifting | 1723 |
| constant-only writes before fold | 953 |
| constant-only writes after fold  | 953 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 442 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v3205 ^ v3203)
    t2 = (v3207 * v3203)
    t3 = (v3218 >> 0x3c)
    t4 = (v3227 >> 0x20)
    t5 = (v3229 >> (zext<64>(extract<7:0>(v3220)) & 0x3f))
    t6 = (v3245 ^ v3243)
    t7 = (v3247 * v3243)
    t8 = (v3258 >> 0x3c)
    t9 = (v3267 >> 0x20)
   t10 = (v3269 >> (zext<64>(extract<7:0>(v3260)) & 0x3f))
   t11 = (v3236 ^ v3214)
   t12 = (v3283 * v3203)
   t13 = (v3276 ^ v3254)
   t14 = (v3294 * v3243)
   t15 = (v3307 ^ v3305)
   t16 = (v3309 * v3305)
   t17 = (v3320 >> 0x3c)
   t18 = (v3329 >> 0x20)
   t19 = (v3331 >> (zext<64>(extract<7:0>(v3322)) & 0x3f))
   t20 = (v3338 ^ v3316)
   t21 = (v3345 * v3305)
   t22 = (v3352 ^ v3290)
   t23 = (v3365 ^ v3363)
   t24 = (v3378 * v3363)
   t25 = (v3389 >> 0x3c)
   t26 = (v3398 >> 0x20)
   t27 = (v3400 >> (zext<64>(extract<7:0>(v3391)) & 0x3f))
   t28 = (v3414 ^ v3356)
   t29 = (v3407 ^ v3385)
   t30 = (v3423 * v3363)
   t31 = (v3430 ^ v3290)
   t32 = (v3441 ^ v3434)
   t33 = (v3301 ^ v3290)
   t34 = (v3468 + v3450)
   t35 = (v3443 | v3416)
   t36 = concat(0x0, ((v3490 == 1) ? 0x1 : 0x0))
   t37 = (v3496 ^ v3494)
   t38 = (v3498 * v3494)
   t39 = (v3509 >> 0x3c)
   t40 = (v3518 >> 0x20)
   t41 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
   t42 = (v3527 ^ v3505)
   t43 = (v3692 * v3494)
   t44 = (v3699 ^ v3290)
   t45 = concat(0x0, ((v3718 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3728)
   t47 = (v3470 * v3736)
   t48 = (v3960 - v3934)
   t49 = (v3970 + v3934)
   t50 = (v4161 - v4153)
   t51 = (v4171 + v4163)
   t52 = (v4415 - v4225)
   t53 = (v4619 - v4225)
   t54 = (v4637 + v4629)
   t55 = (v4859 - v4851)
   t56 = (v5072 - v4225)
   t57 = (v5111 + v5103)
   t58 = (v4851 + v3534)
   t59 = (v5129 + v5141)
   t60 = zext<?>(v5183)
   t61 = (v5191 - v5193)
   t62 = (v5214 * v5181)
   t63 = (v5220 * v5181)
   t64 = (v5181 * v5195)
   t65 = (v5226 + v5193)
   t66 = (v5234 - v5241)
   t67 = (v5251 + v5243)
   t68 = (v5241 + v5261)
   t69 = (v5261 + v5226)
   t70 = (v5283 - v5281)
   t71 = (v5295 * v5285)
   t72 = (v5317 - v5273)
   t73 = (v5319 - v5193)
   t74 = (v5327 - v5281)
   t75 = (v5348 - v5313)
   t76 = (v5281 + v5370)
   t77 = (v5386 - v5370)
   t78 = -(v5410)
   t79 = (v5527 - v5509)
   t80 = (v5529 - v5500)
   t81 = (v5545 + v5537)
   t82 = (v5573 - v5575)
   t83 = (v5585 * v5577)
   t84 = (v5616 + v5519)
   t85 = (v5519 - v5575)
   t86 = (v5639 - v5587)
   t87 = (v5575 + v5659)
   t88 = (v5577 - v5659)
   t89 = -(v5697)
   t90 = (v5791 - v5781)
   t91 = (v5793 - v5772)
   t92 = (v5817 + v5809)
   t93 = (v5843 * v5835)
   t94 = (v5827 + v5801)
   t95 = (v5857 - v5845)
   t96 = (v5835 - v5879)
   t97 = -(v5917)
   t98 = (v5997 - v5995)
   t99 = (v6007 + v5999)
  t100 = (v6017 + v5222)
  t101 = (v6031 - v5273)
  t102 = (v5222 - v6027)
  t103 = (v6055 + v6047)
  t104 = -(v6135)
  t105 = (v6223 - v5995)
  t106 = (v6241 + v6233)
  t107 = (v6221 + v3534)
  t108 = (v6269 + v6267)
  t109 = (v6310 + v6302)
  t110 = (v6332 + v6324)
  t111 = (v6334 + 0x4bfab)
  t112 = (v6362 + v6354)
  t113 = (v6384 + v6376)
  t114 = (v5216 + v2792)
  t115 = (v6398 + v6027)
  t116 = (v6454 + v6446)
  t117 = (v6456 + v5151)
  t118 = (v6620 * v6618)
  t119 = (v6626 >> 0x20)
  t120 = (v6635 >> 0x3c)
  t121 = (v6628 >> (zext<64>(extract<7:0>(v6637)) & 0x3f))
  t122 = (v6644 ^ v6622)
  t123 = (v6651 * v6618)
  t124 = (v6658 ^ v6616)
  t125 = (v6669 * v6662)
  t126 = (v6675 ^ v6671)
  t127 = (v6662 * v6692)
  t128 = (v6698 ^ v6694)
  t129 = (v6717 * v6614)
  t130 = extract<127:64>((zext<?>(v6717) * zext<?>(v6614)))
  t131 = extract<63:0>(bvudiv(concat(v6720, v6719), zext<?>(v6506)))
  t132 = extract<63:0>(bvurem(concat(v6720, v6719), zext<?>(v6506)))
  t133 = extract<63:56>(v2059)
  t134 = extract<55:48>(v2059)
  t135 = extract<47:40>(v2059)
  t136 = extract<39:32>(v2059)
  t137 = extract<31:24>(v2059)
  t138 = extract<23:16>(v2059)
  t139 = extract<15:8>(v2059)
  t140 = extract<63:56>(v2050)
  t141 = extract<55:48>(v2050)
  t142 = extract<47:40>(v2050)
  t143 = extract<39:32>(v2050)
  t144 = extract<31:24>(v2050)
  t145 = extract<23:16>(v2050)
  t146 = extract<15:8>(v2050)
  t147 = extract<63:56>(v2056)
  t148 = extract<55:48>(v2056)
  t149 = extract<47:40>(v2056)
  t150 = extract<39:32>(v2056)
  t151 = extract<31:24>(v2056)
  t152 = extract<23:16>(v2056)
  t153 = extract<15:8>(v2056)
  t154 = extract<63:56>(v2048)
  t155 = extract<55:48>(v2048)
  t156 = extract<47:40>(v2048)
  t157 = extract<39:32>(v2048)
  t158 = extract<31:24>(v2048)
  t159 = extract<23:16>(v2048)
  t160 = extract<15:8>(v2048)
  t161 = extract<63:56>(v2049)
  t162 = extract<55:48>(v2049)
  t163 = extract<47:40>(v2049)
  t164 = extract<39:32>(v2049)
  t165 = extract<31:24>(v2049)
  t166 = extract<23:16>(v2049)
  t167 = extract<15:8>(v2049)
  t168 = extract<63:56>(v2055)
  t169 = extract<55:48>(v2055)
  t170 = extract<47:40>(v2055)
  t171 = extract<39:32>(v2055)
  t172 = extract<31:24>(v2055)
  t173 = extract<23:16>(v2055)
  t174 = extract<15:8>(v2055)
  t175 = extract<63:56>(v2054)
  t176 = extract<55:48>(v2054)
  t177 = extract<47:40>(v2054)
  t178 = extract<39:32>(v2054)
  t179 = extract<31:24>(v2054)
  t180 = extract<23:16>(v2054)
  t181 = extract<15:8>(v2054)
  t182 = extract<63:56>(v2051)
  t183 = extract<55:48>(v2051)
  t184 = extract<47:40>(v2051)
  t185 = extract<39:32>(v2051)
  t186 = extract<31:24>(v2051)
  t187 = extract<23:16>(v2051)
  t188 = extract<15:8>(v2051)
  t189 = extract<63:56>(v2247)
  t190 = extract<55:48>(v2247)
  t191 = extract<47:40>(v2247)
  t192 = extract<39:32>(v2247)
  t193 = extract<31:24>(v2247)
  t194 = extract<23:16>(v2247)
  t195 = extract<15:8>(v2247)
  t196 = extract<63:56>(v2058)
  t197 = extract<55:48>(v2058)
  t198 = extract<47:40>(v2058)
  t199 = extract<39:32>(v2058)
  t200 = extract<31:24>(v2058)
  t201 = extract<23:16>(v2058)
  t202 = extract<15:8>(v2058)
  t203 = extract<63:56>(v2053)
  t204 = extract<55:48>(v2053)
  t205 = extract<47:40>(v2053)
  t206 = extract<39:32>(v2053)
  t207 = extract<31:24>(v2053)
  t208 = extract<23:16>(v2053)
  t209 = extract<15:8>(v2053)
  t210 = extract<63:56>(v2057)
  t211 = extract<55:48>(v2057)
  t212 = extract<47:40>(v2057)
  t213 = extract<39:32>(v2057)
  t214 = extract<31:24>(v2057)
  t215 = extract<23:16>(v2057)
  t216 = extract<15:8>(v2057)
  t217 = extract<63:56>(v2973)
  t218 = extract<55:48>(v2973)
  t219 = extract<47:40>(v2973)
  t220 = extract<39:32>(v2973)
  t221 = extract<31:24>(v2973)
  t222 = extract<23:16>(v2973)
  t223 = extract<15:8>(v2973)
  t224 = extract<63:56>(v3450)
  t225 = extract<55:48>(v3450)
  t226 = extract<47:40>(v3450)
  t227 = extract<39:32>(v3450)
  t228 = extract<31:24>(v3450)
  t229 = extract<23:16>(v3450)
  t230 = extract<15:8>(v3450)
  t231 = extract<63:56>(v3547)
  t232 = extract<55:48>(v3547)
  t233 = extract<47:40>(v3547)
  t234 = extract<39:32>(v3547)
  t235 = extract<31:24>(v3547)
  t236 = extract<23:16>(v3547)
  t237 = extract<15:8>(v3547)
  t238 = extract<63:56>(v3560)
  t239 = extract<55:48>(v3560)
  t240 = extract<47:40>(v3560)
  t241 = extract<39:32>(v3560)
  t242 = extract<31:24>(v3560)
  t243 = extract<23:16>(v3560)
  t244 = extract<15:8>(v3560)
  t245 = extract<63:56>(v3573)
  t246 = extract<55:48>(v3573)
  t247 = extract<47:40>(v3573)
  t248 = extract<39:32>(v3573)
  t249 = extract<31:24>(v3573)
  t250 = extract<23:16>(v3573)
  t251 = extract<15:8>(v3573)
  t252 = extract<63:56>(v3586)
  t253 = extract<55:48>(v3586)
  t254 = extract<47:40>(v3586)
  t255 = extract<39:32>(v3586)
  t256 = extract<31:24>(v3586)
  t257 = extract<23:16>(v3586)
  t258 = extract<15:8>(v3586)
  t259 = extract<63:56>(v3599)
  t260 = extract<55:48>(v3599)
  t261 = extract<47:40>(v3599)
  t262 = extract<39:32>(v3599)
  t263 = extract<31:24>(v3599)
  t264 = extract<23:16>(v3599)
  t265 = extract<15:8>(v3599)
  t266 = extract<63:56>(v3625)
  t267 = extract<55:48>(v3625)
  t268 = extract<47:40>(v3625)
  t269 = extract<39:32>(v3625)
  t270 = extract<31:24>(v3625)
  t271 = extract<23:16>(v3625)
  t272 = extract<15:8>(v3625)
  t273 = extract<63:56>(v3638)
  t274 = extract<55:48>(v3638)
  t275 = extract<47:40>(v3638)
  t276 = extract<39:32>(v3638)
  t277 = extract<31:24>(v3638)
  t278 = extract<23:16>(v3638)
  t279 = extract<15:8>(v3638)
  t280 = extract<63:56>(v3664)
  t281 = extract<55:48>(v3664)
  t282 = extract<47:40>(v3664)
  t283 = extract<39:32>(v3664)
  t284 = extract<31:24>(v3664)
  t285 = extract<23:16>(v3664)
  t286 = extract<15:8>(v3664)
  t287 = (v3703 - v3710)
  t288 = (extract<31:0>(v3726) & extract<31:0>(v3492))
  t289 = extract<63:56>(v3729)
  t290 = extract<55:48>(v3729)
  t291 = extract<47:40>(v3729)
  t292 = extract<39:32>(v3729)
  t293 = extract<31:24>(v3728)
  t294 = extract<23:16>(v3728)
  t295 = extract<15:8>(v3728)
  t296 = extract<63:56>(v5151)
  t297 = extract<55:48>(v5151)
  t298 = extract<47:40>(v5151)
  t299 = extract<39:32>(v5151)
  t300 = extract<31:24>(v5151)
  t301 = extract<23:16>(v5151)
  t302 = extract<15:8>(v5151)
  t303 = (0x70 & v3728)
  t304 = extract<63:56>(v5195)
  t305 = extract<55:48>(v5195)
  t306 = extract<47:40>(v5195)
  t307 = extract<39:32>(v5195)
  t308 = extract<31:24>(v5195)
  t309 = extract<23:16>(v5195)
  t310 = extract<15:8>(v5195)
  t311 = extract<63:56>(v5295)
  t312 = extract<55:48>(v5295)
  t313 = extract<47:40>(v5295)
  t314 = extract<39:32>(v5295)
  t315 = extract<31:24>(v5183)
  t316 = extract<23:16>(v5183)
  t317 = extract<15:8>(v5183)
  t318 = extract<63:56>(v5329)
  t319 = extract<55:48>(v5329)
  t320 = extract<47:40>(v5329)
  t321 = extract<39:32>(v5329)
  t322 = extract<31:24>(v5329)
  t323 = extract<23:16>(v5329)
  t324 = extract<15:8>(v5329)
  t325 = extract<63:56>(v5472)
  t326 = extract<55:48>(v5472)
  t327 = extract<47:40>(v5472)
  t328 = extract<39:32>(v5472)
  t329 = extract<31:24>(v5472)
  t330 = extract<23:16>(v5472)
  t331 = extract<15:8>(v5472)
  t332 = extract<63:56>(v5470)
  t333 = extract<55:48>(v5470)
  t334 = extract<47:40>(v5470)
  t335 = extract<39:32>(v5470)
  t336 = extract<31:24>(v5470)
  t337 = extract<23:16>(v5470)
  t338 = extract<15:8>(v5470)
  t339 = extract<63:56>(v5620)
  t340 = extract<55:48>(v5620)
  t341 = extract<47:40>(v5620)
  t342 = extract<39:32>(v5620)
  t343 = extract<31:24>(v5620)
  t344 = extract<23:16>(v5620)
  t345 = extract<15:8>(v5620)
  t346 = extract<63:56>(v5749)
  t347 = extract<55:48>(v5749)
  t348 = extract<47:40>(v5749)
  t349 = extract<39:32>(v5749)
  t350 = extract<31:24>(v5749)
  t351 = extract<23:16>(v5749)
  t352 = extract<15:8>(v5749)
  t353 = extract<63:56>(v5965)
  t354 = extract<55:48>(v5965)
  t355 = extract<47:40>(v5965)
  t356 = extract<39:32>(v5965)
  t357 = extract<31:24>(v5965)
  t358 = extract<23:16>(v5965)
  t359 = extract<15:8>(v5965)
  t360 = extract<63:56>(v5849)
  t361 = extract<55:48>(v5849)
  t362 = extract<47:40>(v5849)
  t363 = extract<39:32>(v5849)
  t364 = extract<31:24>(v5849)
  t365 = extract<23:16>(v5849)
  t366 = extract<15:8>(v5849)
  t367 = extract<63:56>(v6187)
  t368 = extract<55:48>(v6187)
  t369 = extract<47:40>(v6187)
  t370 = extract<39:32>(v6187)
  t371 = extract<31:24>(v6187)
  t372 = extract<23:16>(v6187)
  t373 = extract<15:8>(v6187)
  t374 = extract<63:56>(v6208)
  t375 = extract<55:48>(v6208)
  t376 = extract<47:40>(v6208)
  t377 = extract<39:32>(v6208)
  t378 = extract<31:24>(v6208)
  t379 = extract<23:16>(v6208)
  t380 = extract<15:8>(v6208)
  t381 = extract<63:56>(v6283)
  t382 = extract<55:48>(v6283)
  t383 = extract<47:40>(v6283)
  t384 = extract<39:32>(v6283)
  t385 = extract<31:24>(v6283)
  t386 = extract<23:16>(v6283)
  t387 = extract<15:8>(v6283)
  t388 = extract<63:56>(v6542)
  t389 = extract<55:48>(v6542)
  t390 = extract<47:40>(v6542)
  t391 = extract<39:32>(v6542)
  t392 = extract<31:24>(v6542)
  t393 = extract<23:16>(v6542)
  t394 = extract<15:8>(v6542)
  t395 = extract<63:56>(v6500)
  t396 = extract<55:48>(v6500)
  t397 = extract<47:40>(v6500)
  t398 = extract<39:32>(v6500)
  t399 = extract<31:24>(v6500)
  t400 = extract<23:16>(v6500)
  t401 = extract<15:8>(v6500)
  t402 = extract<63:56>(v6534)
  t403 = extract<55:48>(v6534)
  t404 = extract<47:40>(v6534)
  t405 = extract<39:32>(v6534)
  t406 = extract<31:24>(v6534)
  t407 = extract<23:16>(v6534)
  t408 = extract<15:8>(v6534)
  t409 = (v6528 & v6677)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813ac69d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18104e44c: mov rbp, rsp
    rbp = v2770;

    // 0x18104e456: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18104e45b: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18104e4b2: imul rdx, r10
    rdx = v2857;

    // 0x18104e4fd: mov rbx, rax
    rbx = v2900;

    // 0x18104e516: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x18104e52e: sub rsi, rcx
    rsi = v2984;

    // 0x18104e549: add rdx, rcx
    rdx = v3025;

    // 0x18104e54c: add rdx, rdi
    rdx = v3033;

    // 0x18104e579: imul r11, r10
    r11 = v3077;

    // 0x18104e5b5: sub rcx, rsi
    rcx = v3149;

    // 0x18104e5cc: add r11, rsi
    r11 = v3179;

    // 0x18104e5cf: add r11, rdi
    r11 = v3187;

    // 0x18104e5dc: mov r8, r14
    r8 = v2973;

    // 0x18104e5df: xor r8, rsi
    r8 = t1;

    // 0x18104e5e2: imul r8, rsi
    r8 = t2;

    // 0x18104e5e6: mov rcx, r8
    rcx = v3214;

    // 0x18104e5e9: shr rcx, 0x3c
    rcx = t3;

    // 0x18104e5ed: mov rdi, r8
    rdi = v3214;

    // 0x18104e5f0: shr rdi, 0x20
    rdi = t4;

    // 0x18104e5f4: shr rdi, cl
    rdi = t5;

    // 0x18104e601: mov rbx, r14
    rbx = v2973;

    // 0x18104e604: xor rbx, r9
    rbx = t6;

    // 0x18104e607: imul rbx, r9
    rbx = t7;

    // 0x18104e60b: mov rcx, rbx
    rcx = v3254;

    // 0x18104e60e: shr rcx, 0x3c
    rcx = t8;

    // 0x18104e612: mov rax, rbx
    rax = v3254;

    // 0x18104e615: shr rax, 0x20
    rax = t9;

    // 0x18104e619: shr rax, cl
    rax = t10;

    // 0x18104e61c: xor rdi, r8
    rdi = t11;

    // 0x18104e61f: imul rdi, rsi
    rdi = t12;

    // 0x18104e623: xor rax, rbx
    rax = t13;

    // 0x18104e626: imul rax, r9
    rax = t14;

    // 0x18104e634: mov r9, r14
    r9 = v2973;

    // 0x18104e637: xor r9, r8
    r9 = t15;

    // 0x18104e63a: imul r9, r8
    r9 = t16;

    // 0x18104e63e: mov rcx, r9
    rcx = v3316;

    // 0x18104e641: shr rcx, 0x3c
    rcx = t17;

    // 0x18104e645: mov rsi, r9
    rsi = v3316;

    // 0x18104e648: shr rsi, 0x20
    rsi = t18;

    // 0x18104e64c: shr rsi, cl
    rsi = t19;

    // 0x18104e64f: xor rsi, r9
    rsi = t20;

    // 0x18104e652: imul rsi, r8
    rsi = t21;

    // 0x18104e656: xor rsi, rdi
    rsi = t22;

    // 0x18104e663: mov r9, r14
    r9 = v2973;

    // 0x18104e66d: xor r9, r8
    r9 = t23;

    // 0x18104e670: imul r9, r8
    r9 = t24;

    // 0x18104e674: mov rcx, r9
    rcx = v3385;

    // 0x18104e677: shr rcx, 0x3c
    rcx = t25;

    // 0x18104e67b: mov rbx, r9
    rbx = v3385;

    // 0x18104e67e: shr rbx, 0x20
    rbx = t26;

    // 0x18104e682: shr rbx, cl
    rbx = t27;

    // 0x18104e68f: xor rcx, rsi
    rcx = t28;

    // 0x18104e692: xor rbx, r9
    rbx = t29;

    // 0x18104e695: imul rbx, r8
    rbx = t30;

    // 0x18104e699: xor rbx, rdi
    rbx = t31;

    // 0x18104e6a6: xor rsi, rbx
    rsi = t32;

    // 0x18104e6a9: xor rax, rdi
    rax = t33;

    // 0x18104e6bd: add r8, rax
    r8 = t34;

    // 0x18104e6c2: or rsi, rcx
    rsi = t35;

    // 0x18104e6c5: sete bl
    rbx = t36;

    // 0x18104e6d2: mov rax, r14
    rax = v2973;

    // 0x18104e6d5: xor rax, r9
    rax = t37;

    // 0x18104e6d8: imul rax, r9
    rax = t38;

    // 0x18104e6dc: mov rcx, rax
    rcx = v3505;

    // 0x18104e6df: shr rcx, 0x3c
    rcx = t39;

    // 0x18104e6e3: mov r15, rax
    r15 = v3505;

    // 0x18104e6e6: shr r15, 0x20
    r15 = t40;

    // 0x18104e6ea: shr r15, cl
    r15 = t41;

    // 0x18104e6ed: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18104e6f5: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18104e6fe: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18104e70a: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18104e716: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18104e725: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18104e734: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x18104e740: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18104e74c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18104e76a: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18104e779: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18104e78f: xor r15, rax
    r15 = t42;

    // 0x18104e792: imul r15, r9
    r15 = t43;

    // 0x18104e796: xor r15, rdi
    r15 = t44;

    // 0x18104e7b9: sete al
    rax = t45;

    // 0x18104e7bc: and eax, ebx
    rax = t46;

    // 0x18104e7be: mov r15, rax
    r15 = v3729;

    // 0x18104e7d2: mov r11, r14
    r11 = v3722;

    // 0x18104e7d5: xor r11, r9
    r11 = v3749;

    // 0x18104e7dc: mov rcx, r11
    rcx = v3760;

    // 0x18104e7e3: mov rdi, r11
    rdi = v3760;

    // 0x18104e7f7: mov rbx, r14
    rbx = v3722;

    // 0x18104e7fa: xor rbx, rdx
    rbx = v3789;

    // 0x18104e801: mov rcx, rbx
    rcx = v3800;

    // 0x18104e808: mov rax, rbx
    rax = v3800;

    // 0x18104e83a: mov rdi, r14
    rdi = v3722;

    // 0x18104e83d: xor rdi, rdx
    rdi = v3867;

    // 0x18104e844: mov rcx, rdi
    rcx = v3878;

    // 0x18104e84b: mov r11, rdi
    r11 = v3878;

    // 0x18104e86c: imul r8, r15
    r8 = t47;

    // 0x18104e870: mov r15, r13
    r15 = v2794;

    // 0x18104e887: sub rdi, r8
    rdi = t48;

    // 0x18104e88a: imul rdi, rdx
    rdi = v3962;

    // 0x18104e89e: mov r11, r14
    r11 = v3722;

    // 0x18104e8a1: xor r11, r9
    r11 = v3983;

    // 0x18104e8a8: mov rcx, r11
    rcx = v3994;

    // 0x18104e8af: mov rbx, r11
    rbx = v3994;

    // 0x18104e8e1: mov r10, rdx
    r10 = v4064;

    // 0x18104e8f2: mov r9, r14
    r9 = v3722;

    // 0x18104e8f5: xor r9, rdx
    r9 = v4084;

    // 0x18104e8fc: mov rcx, r9
    rcx = v4095;

    // 0x18104e903: mov r11, r9
    r11 = v4095;

    // 0x18104e91e: add rdi, r8
    rdi = t49;

    // 0x18104e921: mov rax, r11
    rax = v4135;

    // 0x18104e924: sub rax, rdi
    rax = t50;

    // 0x18104e931: add r8, rax
    r8 = t51;

    // 0x18104e942: mov r9, rsi
    r9 = v3677;

    // 0x18104e945: xor r9, rdx
    r9 = v4185;

    // 0x18104e94c: mov rcx, r9
    rcx = v4196;

    // 0x18104e953: mov rax, r9
    rax = v4196;

    // 0x18104e95d: add r8, rdi
    r8 = v4153;

    // 0x18104e971: mov rdi, rsi
    rdi = v3677;

    // 0x18104e974: xor rdi, rdx
    rdi = v4244;

    // 0x18104e97b: mov rcx, rdi
    rcx = v4255;

    // 0x18104e982: mov r9, rdi
    r9 = v4255;

    // 0x18104e9ad: mov r9, rsi
    r9 = v3677;

    // 0x18104e9b0: xor r9, rdi
    r9 = v4311;

    // 0x18104e9b7: mov rcx, r9
    rcx = v4322;

    // 0x18104e9be: mov r10, r9
    r10 = v4322;

    // 0x18104e9df: mov rdi, r13
    rdi = v2794;

    // 0x18104e9f0: mov r10, qword ptr [rbp - 0x10]
    r10 = v2900;

    // 0x18104ea01: sub r9, r8
    r9 = t52;

    // 0x18104ea22: mov r10, rsi
    r10 = v3677;

    // 0x18104ea25: xor r10, rdi
    r10 = v4458;

    // 0x18104ea2c: mov rcx, r10
    rcx = v4469;

    // 0x18104ea33: mov r11, r10
    r11 = v4469;

    // 0x18104ea62: mov r10, rdi
    r10 = v4532;

    // 0x18104ea73: xor rsi, rdx
    rsi = v4552;

    // 0x18104ea7a: mov rcx, rsi
    rcx = v4561;

    // 0x18104ea81: mov rdi, rsi
    rdi = v4561;

    // 0x18104ea88: shr rdi, cl
    rdi = v4576;

    // 0x18104ea9c: mov rax, rdi
    rax = v4601;

    // 0x18104ea9f: sub rax, r8
    rax = t53;

    // 0x18104eaa2: sub rax, r9
    rax = v4621;

    // 0x18104eaaf: add rdi, rax
    rdi = t54;

    // 0x18104eabc: mov rdx, r14
    rdx = v3722;

    // 0x18104eabf: xor rdx, rax
    rdx = v4647;

    // 0x18104eac6: mov rcx, rdx
    rcx = v4658;

    // 0x18104eacd: mov rsi, rdx
    rsi = v4658;

    // 0x18104eae1: mov r15, r14
    r15 = v3722;

    // 0x18104eae4: xor r15, r11
    r15 = v4687;

    // 0x18104eaeb: mov rcx, r15
    rcx = v4698;

    // 0x18104eaf2: mov rbx, r15
    rbx = v4698;

    // 0x18104eb24: mov r11, r14
    r11 = v3722;

    // 0x18104eb27: xor r11, rax
    r11 = v4765;

    // 0x18104eb2e: mov rcx, r11
    rcx = v4776;

    // 0x18104eb35: mov rbx, r11
    rbx = v4776;

    // 0x18104eb5a: mov rax, qword ptr [rbp - 0x40]
    rax = v2794;

    // 0x18104eb60: mov rax, qword ptr [rbp - 0x20]
    rax = v2971;

    // 0x18104eb6a: add r10, r8
    r10 = v4225;

    // 0x18104eb77: sub rdx, r10
    rdx = t55;

    // 0x18104eb9c: mov r12, r14
    r12 = v3722;

    // 0x18104eba6: xor r12, rax
    r12 = v4902;

    // 0x18104ebad: mov rcx, r12
    rcx = v4935;

    // 0x18104ebb4: mov r15, r12
    r15 = v4935;

    // 0x18104ebda: mov r11, rax
    r11 = v4999;

    // 0x18104ebe7: xor r14, r15
    r14 = v5003;

    // 0x18104ebee: mov rcx, r14
    rcx = v5012;

    // 0x18104ebf5: mov r12, r14
    r12 = v5012;

    // 0x18104ec13: sub r12, r8
    r12 = t56;

    // 0x18104ec16: sub r12, r9
    r12 = v5079;

    // 0x18104ec19: sub r12, rdi
    r12 = v5087;

    // 0x18104ec1c: sub r12, rdx
    r12 = v5095;

    // 0x18104ec29: add rax, r12
    rax = t57;

    // 0x18104ec2c: add r10, qword ptr [rbp - 0x80]
    r10 = t58;

    // 0x18104ec30: add r10, rdx
    r10 = v5121;

    // 0x18104ec41: add r10, rcx
    r10 = t59;

    // 0x18104ec44: add r10, rax
    r10 = v5143;

    // 0x18104ec54: mov r8, qword ptr [rbp - 0x90]
    r8 = v3729;

    // 0x18104ec5b: and eax, r8d
    rax = t60;

    // 0x18104ec5e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3625;

    // 0x18104ec62: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3651;

    // 0x18104ec69: sub rcx, rsi
    rcx = t61;

    // 0x18104ec7a: imul r11, r8
    r11 = t62;

    // 0x18104ec88: imul rdx, r8
    rdx = t63;

    // 0x18104ec8c: imul r8, rcx
    r8 = t64;

    // 0x18104ec9a: mov r14, qword ptr [rbp - 0x40]
    r14 = v2794;

    // 0x18104eca1: lea r13, [r8 + rsi]
    r13 = t65;

    // 0x18104eca5: sub r9, r13
    r9 = t66;

    // 0x18104ecb2: add r10, r9
    r10 = t67;

    // 0x18104ecb5: imul r10, qword ptr [rbp - 0x68]
    r10 = v5253;

    // 0x18104ecba: add r13, r10
    r13 = t68;

    // 0x18104ecbd: add r10, r8
    r10 = t69;

    // 0x18104ecc0: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2973;

    // 0x18104ecc7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3560;

    // 0x18104ecce: sub rcx, rbx
    rcx = t70;

    // 0x18104ecd1: mov r8, rax
    r8 = v5184;

    // 0x18104ecd4: or r8d, dword ptr [rbp - 0x70]
    r8 = t60;

    // 0x18104ecdc: imul r8, rcx
    r8 = t71;

    // 0x18104ece0: mov rax, qword ptr [rbp - 0x58]
    rax = v3547;

    // 0x18104ece4: sub rax, r10
    rax = t72;

    // 0x18104ece7: mov r9, rsi
    r9 = v5193;

    // 0x18104ecea: sub rax, rsi
    rax = t73;

    // 0x18104ecf1: sub r9, rbx
    r9 = t74;

    // 0x18104ecf4: sub r9, r8
    r9 = t75;

    // 0x18104ecf7: mov r12, qword ptr [rbp - 0x48]
    r12 = v4425;

    // 0x18104ecff: add r9, r8
    r9 = v5313;

    // 0x18104ed02: add rbx, r9
    rbx = t76;

    // 0x18104ed05: mov rax, rcx
    rax = v5285;

    // 0x18104ed08: sub rax, r9
    rax = t77;

    // 0x18104ed0b: mov r8, rax
    r8 = v5388;

    // 0x18104ed13: add rbx, r8
    rbx = v5378;

    // 0x18104ed16: add r9, r8
    r9 = v5370;

    // 0x18104ed19: sub rax, r8
    rax = v5388;

    // 0x18104ed1c: neg r9
    r9 = t78;

    // 0x18104ed1f: mov r15, qword ptr [rbp - 0x38]
    r15 = v4869;

    // 0x18104ed27: add rbx, r9
    rbx = v5402;

    // 0x18104ed2a: sub rax, r9
    rax = v5418;

    // 0x18104ed2d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5043;

    // 0x18104ed35: add rax, rbx
    rax = v5440;

    // 0x18104ed38: mov r8, rax
    r8 = v5462;

    // 0x18104ed3b: mov rax, qword ptr [rbp - 0x20]
    rax = v5151;

    // 0x18104ed3f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x18104ed61: mov rax, qword ptr [rbp - 0x78]
    rax = v3612;

    // 0x18104ed6b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3638;

    // 0x18104ed72: sub rsi, rax
    rsi = t79;

    // 0x18104ed75: sub rsi, r8
    rsi = t80;

    // 0x18104ed82: add rcx, rsi
    rcx = t81;

    // 0x18104ed90: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3573;

    // 0x18104ed97: mov rax, qword ptr [rbp - 0xc8]
    rax = v3664;

    // 0x18104ed9e: sub rsi, rax
    rsi = t82;

    // 0x18104eda1: mov r15, qword ptr [rbp - 0x18]
    r15 = v5295;

    // 0x18104eda5: imul r15, rsi
    r15 = t83;

    // 0x18104edb1: mov r14, qword ptr [rbp - 0x10]
    r14 = v4532;

    // 0x18104edb5: or r8, r14
    r8 = v5593;

    // 0x18104edb8: or r8, rdi
    r8 = v5602;

    // 0x18104edbb: imul rcx, r8
    rcx = v5547;

    // 0x18104edbf: add rcx, r9
    rcx = t84;

    // 0x18104edc6: sub r9, rax
    r9 = t85;

    // 0x18104edc9: sub r9, r15
    r9 = t86;

    // 0x18104edd0: add r9, r15
    r9 = v5587;

    // 0x18104edd3: add rax, r9
    rax = t87;

    // 0x18104edd6: sub rsi, r9
    rsi = t88;

    // 0x18104edd9: mov rbx, rsi
    rbx = v5675;

    // 0x18104ede0: add rax, rbx
    rax = v5667;

    // 0x18104ede3: add r9, rbx
    r9 = v5659;

    // 0x18104ede6: sub rsi, rbx
    rsi = v5675;

    // 0x18104ede9: neg r9
    r9 = t89;

    // 0x18104edec: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4869;

    // 0x18104edf4: add rax, r9
    rax = v5689;

    // 0x18104edf7: sub rsi, r9
    rsi = v5705;

    // 0x18104edfa: mov r12, rdi
    r12 = v5456;

    // 0x18104ee01: add rsi, rax
    rsi = v5727;

    // 0x18104ee04: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2673;

    // 0x18104ee24: mov rax, qword ptr [rbp - 0x78]
    rax = v3612;

    // 0x18104ee2b: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3599;

    // 0x18104ee32: sub r15, rax
    r15 = t90;

    // 0x18104ee38: sub r15, r9
    r15 = t91;

    // 0x18104ee45: add r9, r15
    r9 = t92;

    // 0x18104ee48: imul r9, r8
    r9 = v5819;

    // 0x18104ee4c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3586;

    // 0x18104ee53: mov r15, qword ptr [rbp - 0x98]
    r15 = v3722;

    // 0x18104ee5a: sub r8, r15
    r8 = v5831;

    // 0x18104ee5d: mov rax, qword ptr [rbp - 0x18]
    rax = v5295;

    // 0x18104ee61: imul rax, r8
    rax = t93;

    // 0x18104ee65: add r9, rbx
    r9 = t94;

    // 0x18104ee68: sub rbx, r15
    rbx = v5801;

    // 0x18104ee6b: sub rbx, rax
    rbx = t95;

    // 0x18104ee6e: mov r14, qword ptr [rbp - 0x48]
    r14 = v4425;

    // 0x18104ee76: add rbx, rax
    rbx = v5845;

    // 0x18104ee79: add r15, rbx
    r15 = v5879;

    // 0x18104ee7c: sub r8, rbx
    r8 = t96;

    // 0x18104ee7f: mov rsi, r8
    rsi = v5895;

    // 0x18104ee87: add r15, rsi
    r15 = v5887;

    // 0x18104ee8a: add rbx, rsi
    rbx = v5879;

    // 0x18104ee8d: sub r8, rsi
    r8 = v5895;

    // 0x18104ee90: neg rbx
    rbx = t97;

    // 0x18104ee97: add r15, rbx
    r15 = v5909;

    // 0x18104ee9a: sub r8, rbx
    r8 = v5925;

    // 0x18104eea1: add r8, r15
    r8 = v5945;

    // 0x18104eeb2: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3450;

    // 0x18104eeb9: mov rax, qword ptr [rbp - 0xb0]
    rax = v4135;

    // 0x18104eec0: sub rax, r15
    rax = t98;

    // 0x18104eecd: add r9, rax
    r9 = t99;

    // 0x18104eeda: add rsi, rdx
    rsi = t100;

    // 0x18104eedd: imul rsi, qword ptr [rbp - 0x68]
    rsi = v6019;

    // 0x18104eee2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5195;

    // 0x18104eee6: sub rdi, r10
    rdi = t101;

    // 0x18104eee9: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4064;

    // 0x18104eef1: sub rdx, rsi
    rdx = t102;

    // 0x18104eefe: add r8, rdx
    r8 = t103;

    // 0x18104ef09: mov rax, qword ptr [rbp - 0x58]
    rax = v5329;

    // 0x18104ef0d: sub rax, rbx
    rax = v6073;

    // 0x18104ef14: add rax, rbx
    rax = v6069;

    // 0x18104ef17: add r13, rax
    r13 = v5265;

    // 0x18104ef1a: sub rdi, rax
    rdi = v6033;

    // 0x18104ef1d: add rax, r10
    rax = v5273;

    // 0x18104ef20: mov rcx, rdi
    rcx = v6103;

    // 0x18104ef23: mov r10, qword ptr [rbp - 0x10]
    r10 = v4532;

    // 0x18104ef2b: add r13, rcx
    r13 = v6095;

    // 0x18104ef2e: add rax, rcx
    rax = v6111;

    // 0x18104ef31: sub rdi, rcx
    rdi = v6103;

    // 0x18104ef34: neg rax
    rax = t104;

    // 0x18104ef37: mov r14, qword ptr [rbp - 0x38]
    r14 = v4869;

    // 0x18104ef3f: add r13, rax
    r13 = v6127;

    // 0x18104ef42: sub rdi, rax
    rdi = v6143;

    // 0x18104ef45: mov r12, qword ptr [rbp - 0x60]
    r12 = v5043;

    // 0x18104ef4d: add rdi, r13
    rdi = v6165;

    // 0x18104ef50: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2673;

    // 0x18104ef5b: mov rax, qword ptr [rbp - 0x28]
    rax = v5620;

    // 0x18104ef66: mov rdi, r15
    rdi = v5995;

    // 0x18104ef69: mov rax, qword ptr [rbp - 0xa0]
    rax = v4601;

    // 0x18104ef70: sub rax, r15
    rax = t105;

    // 0x18104ef73: sub rax, r9
    rax = v6225;

    // 0x18104ef80: add rcx, rax
    rcx = t106;

    // 0x18104ef83: add rdi, qword ptr [rbp - 0x80]
    rdi = t107;

    // 0x18104ef87: add rdi, r9
    rdi = v6251;

    // 0x18104ef8a: mov r9, rdi
    r9 = v6259;

    // 0x18104ef97: add rdi, r9
    rdi = t108;

    // 0x18104ef9e: add rdi, rcx
    rdi = v6271;

    // 0x18104efa8: sub rdx, r8
    rdx = v6047;

    // 0x18104efb5: add rcx, rdx
    rcx = t109;

    // 0x18104efbd: sub rdx, rcx
    rdx = v6302;

    // 0x18104efca: add rdi, rdx
    rdi = t110;

    // 0x18104efcd: add rdi, 0x4bfab
    rdi = t111;

    // 0x18104efd8: sub rdx, rdi
    rdx = v6324;

    // 0x18104efe5: add r9, rdx
    r9 = t112;

    // 0x18104efec: sub rdx, r9
    rdx = v6354;

    // 0x18104eff9: add r10, rdx
    r10 = t113;

    // 0x18104f000: add r11, qword ptr [rbp - 0xf0]
    r11 = t114;

    // 0x18104f007: add r11, rsi
    r11 = t115;

    // 0x18104f00a: add r11, r8
    r11 = v6406;

    // 0x18104f00d: add r11, rcx
    r11 = v6414;

    // 0x18104f010: add r11, rdi
    r11 = v6422;

    // 0x18104f013: add r11, r9
    r11 = v6430;

    // 0x18104f016: add r11, r10
    r11 = v6438;

    // 0x18104f023: add rax, r11
    rax = t116;

    // 0x18104f026: add rax, qword ptr [rbp - 0x20]
    rax = t117;

    // 0x18104f02a: mov r12, rbx
    r12 = v6195;

    // 0x18104f034: pop rbp
    rbp = v2057;

    // 0x1803e6f51: mov rsp, r12
    rsp = v6472;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5470;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5749;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5965;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5849;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6187;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6208;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6516;

    // 0x18014a178: mov rax, rcx
    rax = v6514;

    // 0x18014a185: mov rsi, rcx
    rsi = v6514;

    // 0x18014a188: imul rsi, r11
    rsi = t118;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6622;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t119;

    // 0x18014a193: mov rcx, rsi
    rcx = v6622;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t120;

    // 0x18014a19a: shr rdx, cl
    rdx = t121;

    // 0x18014a19d: xor rdx, rsi
    rdx = t122;

    // 0x18014a1a0: imul rdx, r11
    rdx = t123;

    // 0x18014a1a4: xor rdx, rax
    rdx = t124;

    // 0x18014a1b1: imul rax, rdx
    rax = t125;

    // 0x18014a1bf: xor rcx, rax
    rcx = t126;

    // 0x18014a1d1: imul rdx, rax
    rdx = t127;

    // 0x18014a1df: xor rsi, rdx
    rsi = t128;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6677;

    // 0x18014a1ea: mov rax, r11
    rax = v6707;

    // 0x18014a1ed: mul r10
    rax = t129;
    rdx = t130;

    // 0x18014a1f0: div r8
    rax = t131;
    rdx = t132;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t133;
    *(uint8_t*)0x7fff001fee4e = t134;
    *(uint8_t*)0x7fff001fee4d = t135;
    *(uint8_t*)0x7fff001fee4c = t136;
    *(uint8_t*)0x7fff001fee4b = t137;
    *(uint8_t*)0x7fff001fee4a = t138;
    *(uint8_t*)0x7fff001fee49 = t139;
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
    *(uint8_t*)0x7fff001fee7f = t140;
    *(uint8_t*)0x7fff001fee7e = t141;
    *(uint8_t*)0x7fff001fee7d = t142;
    *(uint8_t*)0x7fff001fee7c = t143;
    *(uint8_t*)0x7fff001fee7b = t144;
    *(uint8_t*)0x7fff001fee7a = t145;
    *(uint8_t*)0x7fff001fee79 = t146;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t147;
    *(uint8_t*)0x7fff001fee26 = t148;
    *(uint8_t*)0x7fff001fee25 = t149;
    *(uint8_t*)0x7fff001fee24 = t150;
    *(uint8_t*)0x7fff001fee23 = t151;
    *(uint8_t*)0x7fff001fee22 = t152;
    *(uint8_t*)0x7fff001fee21 = t153;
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
    *(uint8_t*)0x7fff001feebf = t154;
    *(uint8_t*)0x7fff001feebe = t155;
    *(uint8_t*)0x7fff001feebd = t156;
    *(uint8_t*)0x7fff001feebc = t157;
    *(uint8_t*)0x7fff001feebb = t158;
    *(uint8_t*)0x7fff001feeba = t159;
    *(uint8_t*)0x7fff001feeb9 = t160;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t161;
    *(uint8_t*)0x7fff001feec6 = t162;
    *(uint8_t*)0x7fff001feec5 = t163;
    *(uint8_t*)0x7fff001feec4 = t164;
    *(uint8_t*)0x7fff001feec3 = t165;
    *(uint8_t*)0x7fff001feec2 = t166;
    *(uint8_t*)0x7fff001feec1 = t167;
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
    *(uint8_t*)0x7fff001feee7 = t168;
    *(uint8_t*)0x7fff001feee6 = t169;
    *(uint8_t*)0x7fff001feee5 = t170;
    *(uint8_t*)0x7fff001feee4 = t171;
    *(uint8_t*)0x7fff001feee3 = t172;
    *(uint8_t*)0x7fff001feee2 = t173;
    *(uint8_t*)0x7fff001feee1 = t174;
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
    *(uint8_t*)0x7fff001feeff = t175;
    *(uint8_t*)0x7fff001feefe = t176;
    *(uint8_t*)0x7fff001feefd = t177;
    *(uint8_t*)0x7fff001feefc = t178;
    *(uint8_t*)0x7fff001feefb = t179;
    *(uint8_t*)0x7fff001feefa = t180;
    *(uint8_t*)0x7fff001feef9 = t181;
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
    *(uint8_t*)0x7fff001fef0f = t182;
    *(uint8_t*)0x7fff001fef0e = t183;
    *(uint8_t*)0x7fff001fef0d = t184;
    *(uint8_t*)0x7fff001fef0c = t185;
    *(uint8_t*)0x7fff001fef0b = t186;
    *(uint8_t*)0x7fff001fef0a = t187;
    *(uint8_t*)0x7fff001fef09 = t188;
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
    *(uint8_t*)0x7fff001fef37 = t189;
    *(uint8_t*)0x7fff001fef36 = t190;
    *(uint8_t*)0x7fff001fef35 = t191;
    *(uint8_t*)0x7fff001fef34 = t192;
    *(uint8_t*)0x7fff001fef33 = t193;
    *(uint8_t*)0x7fff001fef32 = t194;
    *(uint8_t*)0x7fff001fef31 = t195;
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
    *(uint8_t*)0x7fff001fef67 = t196;
    *(uint8_t*)0x7fff001fef66 = t197;
    *(uint8_t*)0x7fff001fef65 = t198;
    *(uint8_t*)0x7fff001fef64 = t199;
    *(uint8_t*)0x7fff001fef63 = t200;
    *(uint8_t*)0x7fff001fef62 = t201;
    *(uint8_t*)0x7fff001fef61 = t202;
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
    *(uint8_t*)0x7fff001fef7f = t203;
    *(uint8_t*)0x7fff001fef7e = t204;
    *(uint8_t*)0x7fff001fef7d = t205;
    *(uint8_t*)0x7fff001fef7c = t206;
    *(uint8_t*)0x7fff001fef7b = t207;
    *(uint8_t*)0x7fff001fef7a = t208;
    *(uint8_t*)0x7fff001fef79 = t209;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t210;
    *(uint8_t*)0x7fff001fefbe = t211;
    *(uint8_t*)0x7fff001fefbd = t212;
    *(uint8_t*)0x7fff001fefbc = t213;
    *(uint8_t*)0x7fff001fefbb = t214;
    *(uint8_t*)0x7fff001fefba = t215;
    *(uint8_t*)0x7fff001fefb9 = t216;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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

    // 0x180406b86: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813ac6ae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813ac6bf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18104e44b: push rbp
    *(uint8_t*)0x7fff001fee37 = t210;
    *(uint8_t*)0x7fff001fee36 = t211;
    *(uint8_t*)0x7fff001fee35 = t212;
    *(uint8_t*)0x7fff001fee34 = t213;
    *(uint8_t*)0x7fff001fee33 = t214;
    *(uint8_t*)0x7fff001fee32 = t215;
    *(uint8_t*)0x7fff001fee31 = t216;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18104e47a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x28cc28e27c487271;

    // 0x18104e48e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x28cc28e27c487272;

    // 0x18104e4c0: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xcc8f4ca7e5d281ab;

    // 0x18104e4c3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18104e4d3: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xcc8f4ca7e5d281ac;

    // 0x18104e500: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2900;

    // 0x18104e510: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xa871ec726db77f7a;

    // 0x18104e542: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2971;

    // 0x18104e58d: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x18104e666: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t217;
    *(uint8_t*)0x7fff001fed7e = t218;
    *(uint8_t*)0x7fff001fed7d = t219;
    *(uint8_t*)0x7fff001fed7c = t220;
    *(uint8_t*)0x7fff001fed7b = t221;
    *(uint8_t*)0x7fff001fed7a = t222;
    *(uint8_t*)0x7fff001fed79 = t223;
    *(uint64_t*)0x7fff001fed78 = v2973;

    // 0x18104e6ac: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t224;
    *(uint8_t*)0x7fff001fed4e = t225;
    *(uint8_t*)0x7fff001fed4d = t226;
    *(uint8_t*)0x7fff001fed4c = t227;
    *(uint8_t*)0x7fff001fed4b = t228;
    *(uint8_t*)0x7fff001fed4a = t229;
    *(uint8_t*)0x7fff001fed49 = t230;
    *(uint64_t*)0x7fff001fed48 = v3450;

    // 0x18104e6f1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x38;
    *(uint8_t*)0x7fff001fedb6 = 0xd4;
    *(uint8_t*)0x7fff001fedb5 = 0xb5;
    *(uint8_t*)0x7fff001fedb4 = 0x4b;
    *(uint8_t*)0x7fff001fedb3 = 0x82;
    *(uint8_t*)0x7fff001fedb2 = 0x41;
    *(uint8_t*)0x7fff001fedb1 = 0x97;
    *(uint64_t*)0x7fff001fedb0 = v3534;

    // 0x18104e6fa: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t231;
    *(uint8_t*)0x7fff001fedde = t232;
    *(uint8_t*)0x7fff001feddd = t233;
    *(uint8_t*)0x7fff001feddc = t234;
    *(uint8_t*)0x7fff001feddb = t235;
    *(uint8_t*)0x7fff001fedda = t236;
    *(uint8_t*)0x7fff001fedd9 = t237;
    *(uint64_t*)0x7fff001fedd8 = v3547;

    // 0x18104e703: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t238;
    *(uint8_t*)0x7fff001fedae = t239;
    *(uint8_t*)0x7fff001fedad = t240;
    *(uint8_t*)0x7fff001fedac = t241;
    *(uint8_t*)0x7fff001fedab = t242;
    *(uint8_t*)0x7fff001fedaa = t243;
    *(uint8_t*)0x7fff001feda9 = t244;
    *(uint64_t*)0x7fff001feda8 = v3560;

    // 0x18104e70f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t245;
    *(uint8_t*)0x7fff001fed66 = t246;
    *(uint8_t*)0x7fff001fed65 = t247;
    *(uint8_t*)0x7fff001fed64 = t248;
    *(uint8_t*)0x7fff001fed63 = t249;
    *(uint8_t*)0x7fff001fed62 = t250;
    *(uint8_t*)0x7fff001fed61 = t251;
    *(uint64_t*)0x7fff001fed60 = v3573;

    // 0x18104e71e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t252;
    *(uint8_t*)0x7fff001fed56 = t253;
    *(uint8_t*)0x7fff001fed55 = t254;
    *(uint8_t*)0x7fff001fed54 = t255;
    *(uint8_t*)0x7fff001fed53 = t256;
    *(uint8_t*)0x7fff001fed52 = t257;
    *(uint8_t*)0x7fff001fed51 = t258;
    *(uint64_t*)0x7fff001fed50 = v3586;

    // 0x18104e72d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t259;
    *(uint8_t*)0x7fff001fed5e = t260;
    *(uint8_t*)0x7fff001fed5d = t261;
    *(uint8_t*)0x7fff001fed5c = t262;
    *(uint8_t*)0x7fff001fed5b = t263;
    *(uint8_t*)0x7fff001fed5a = t264;
    *(uint8_t*)0x7fff001fed59 = t265;
    *(uint64_t*)0x7fff001fed58 = v3599;

    // 0x18104e73c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v3612;

    // 0x18104e748: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t266;
    *(uint8_t*)0x7fff001fede6 = t267;
    *(uint8_t*)0x7fff001fede5 = t268;
    *(uint8_t*)0x7fff001fede4 = t269;
    *(uint8_t*)0x7fff001fede3 = t270;
    *(uint8_t*)0x7fff001fede2 = t271;
    *(uint8_t*)0x7fff001fede1 = t272;
    *(uint64_t*)0x7fff001fede0 = v3625;

    // 0x18104e754: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t273;
    *(uint8_t*)0x7fff001fed76 = t274;
    *(uint8_t*)0x7fff001fed75 = t275;
    *(uint8_t*)0x7fff001fed74 = t276;
    *(uint8_t*)0x7fff001fed73 = t277;
    *(uint8_t*)0x7fff001fed72 = t278;
    *(uint8_t*)0x7fff001fed71 = t279;
    *(uint64_t*)0x7fff001fed70 = v3638;

    // 0x18104e763: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v3651;

    // 0x18104e772: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t280;
    *(uint8_t*)0x7fff001fed6e = t281;
    *(uint8_t*)0x7fff001fed6d = t282;
    *(uint8_t*)0x7fff001fed6c = t283;
    *(uint8_t*)0x7fff001fed6b = t284;
    *(uint8_t*)0x7fff001fed6a = t285;
    *(uint8_t*)0x7fff001fed69 = t286;
    *(uint64_t*)0x7fff001fed68 = v3664;

    // 0x18104e78b: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x1803209ff = 0x0;
    *(uint8_t*)0x1803209fe = 0x0;
    *(uint8_t*)0x1803209fd = 0x0;
    *(uint8_t*)0x1803209fc = 0x0;
    *(uint8_t*)0x1803209fb = 0x0;
    *(uint8_t*)0x1803209fa = 0x0;
    *(uint8_t*)0x1803209f9 = 0x0;
    *(uint64_t*)0x1803209f8 = v3677;

    // 0x18104e7a3: cmp r15, rax
    *(bytes<0>*)<sym> = t287;

    // 0x18104e7bc: and eax, ebx
    *(bytes<0>*)<sym> = t288;

    // 0x18104e7c1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t289;
    *(uint8_t*)0x7fff001feda6 = t290;
    *(uint8_t*)0x7fff001feda5 = t291;
    *(uint8_t*)0x7fff001feda4 = t292;
    *(uint8_t*)0x7fff001feda3 = t293;
    *(uint8_t*)0x7fff001feda2 = t294;
    *(uint8_t*)0x7fff001feda1 = t295;
    *(uint64_t*)0x7fff001feda0 = v3729;

    // 0x18104e879: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3942;

    // 0x18104e8d0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x636df8f5e395efc7;

    // 0x18104e8e4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4064;

    // 0x18104e917: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x66;
    *(uint8_t*)0x7fff001fed86 = 0x92;
    *(uint8_t*)0x7fff001fed85 = 0xea;
    *(uint8_t*)0x7fff001fed84 = 0xda;
    *(uint8_t*)0x7fff001fed83 = 0x9c;
    *(uint8_t*)0x7fff001fed82 = 0x82;
    *(uint8_t*)0x7fff001fed81 = 0x7;
    *(uint64_t*)0x7fff001fed80 = v4135;

    // 0x18104e9e2: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x4c;
    *(uint8_t*)0x7fff001fedf6 = 0xc6;
    *(uint8_t*)0x7fff001fedf5 = 0x8f;
    *(uint8_t*)0x7fff001fedf4 = 0x33;
    *(uint8_t*)0x7fff001fedf3 = 0xf;
    *(uint8_t*)0x7fff001fedf2 = 0x66;
    *(uint8_t*)0x7fff001fedf1 = 0xfb;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x18104ea07: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4425;

    // 0x18104ea51: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9c955c5c9d4b6117;

    // 0x18104ea65: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4532;

    // 0x18104ea95: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x55;
    *(uint8_t*)0x7fff001fed96 = 0x61;
    *(uint8_t*)0x7fff001fed95 = 0xf;
    *(uint8_t*)0x7fff001fed94 = 0x92;
    *(uint8_t*)0x7fff001fed93 = 0xfc;
    *(uint8_t*)0x7fff001fed92 = 0x87;
    *(uint8_t*)0x7fff001fed91 = 0xa7;
    *(uint64_t*)0x7fff001fed90 = v4601;

    // 0x18104eb7e: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4869;

    // 0x18104eb98: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x18104eb9f: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3722;

    // 0x18104ebd4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8c981bc6d1c5215;

    // 0x18104ec05: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5043;

    // 0x18104ec47: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t296;
    *(uint8_t*)0x7fff001fee16 = t297;
    *(uint8_t*)0x7fff001fee15 = t298;
    *(uint8_t*)0x7fff001fee14 = t299;
    *(uint8_t*)0x7fff001fee13 = t300;
    *(uint8_t*)0x7fff001fee12 = t301;
    *(uint8_t*)0x7fff001fee11 = t302;
    *(uint64_t*)0x7fff001fee10 = v5151;

    // 0x18104ec5b: and eax, r8d
    *(bytes<0>*)<sym> = t303;

    // 0x18104ec6c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t304;
    *(uint8_t*)0x7fff001fede6 = t305;
    *(uint8_t*)0x7fff001fede5 = t306;
    *(uint8_t*)0x7fff001fede4 = t307;
    *(uint8_t*)0x7fff001fede3 = t308;
    *(uint8_t*)0x7fff001fede2 = t309;
    *(uint8_t*)0x7fff001fede1 = t310;
    *(uint64_t*)0x7fff001fede0 = v5195;

    // 0x18104ecd8: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t311;
    *(uint8_t*)0x7fff001fee1e = t312;
    *(uint8_t*)0x7fff001fee1d = t313;
    *(uint8_t*)0x7fff001fee1c = t314;
    *(uint8_t*)0x7fff001fee1b = t315;
    *(uint8_t*)0x7fff001fee1a = t316;
    *(uint8_t*)0x7fff001fee19 = t317;
    *(uint64_t*)0x7fff001fee18 = v5295;

    // 0x18104eced: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t318;
    *(uint8_t*)0x7fff001fedde = t319;
    *(uint8_t*)0x7fff001feddd = t320;
    *(uint8_t*)0x7fff001feddc = t321;
    *(uint8_t*)0x7fff001feddb = t322;
    *(uint8_t*)0x7fff001fedda = t323;
    *(uint8_t*)0x7fff001fedd9 = t324;
    *(uint64_t*)0x7fff001fedd8 = v5329;

    // 0x18104ed43: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t325;
    *(uint8_t*)0x7fff001fee46 = t326;
    *(uint8_t*)0x7fff001fee45 = t327;
    *(uint8_t*)0x7fff001fee44 = t328;
    *(uint8_t*)0x7fff001fee43 = t329;
    *(uint8_t*)0x7fff001fee42 = t330;
    *(uint8_t*)0x7fff001fee41 = t331;
    *(uint64_t*)0x7fff001fee40 = v5472;

    // 0x18104ed46: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t332;
    *(uint8_t*)0x7fff001fee7e = t333;
    *(uint8_t*)0x7fff001fee7d = t334;
    *(uint8_t*)0x7fff001fee7c = t335;
    *(uint8_t*)0x7fff001fee7b = t336;
    *(uint8_t*)0x7fff001fee7a = t337;
    *(uint8_t*)0x7fff001fee79 = t338;
    *(uint64_t*)0x7fff001fee78 = v5470;

    // 0x18104edc2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t339;
    *(uint8_t*)0x7fff001fee0e = t340;
    *(uint8_t*)0x7fff001fee0d = t341;
    *(uint8_t*)0x7fff001fee0c = t342;
    *(uint8_t*)0x7fff001fee0b = t343;
    *(uint8_t*)0x7fff001fee0a = t344;
    *(uint8_t*)0x7fff001fee09 = t345;
    *(uint64_t*)0x7fff001fee08 = v5620;

    // 0x18104ee08: mov qword ptr [rdi + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t346;
    *(uint8_t*)0x7fff001feebe = t347;
    *(uint8_t*)0x7fff001feebd = t348;
    *(uint8_t*)0x7fff001feebc = t349;
    *(uint8_t*)0x7fff001feebb = t350;
    *(uint8_t*)0x7fff001feeba = t351;
    *(uint8_t*)0x7fff001feeb9 = t352;
    *(uint64_t*)0x7fff001feeb8 = v5749;

    // 0x18104eea4: mov qword ptr [rdi + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t353;
    *(uint8_t*)0x7fff001feec6 = t354;
    *(uint8_t*)0x7fff001feec5 = t355;
    *(uint8_t*)0x7fff001feec4 = t356;
    *(uint8_t*)0x7fff001feec3 = t357;
    *(uint8_t*)0x7fff001feec2 = t358;
    *(uint8_t*)0x7fff001feec1 = t359;
    *(uint64_t*)0x7fff001feec0 = v5965;

    // 0x18104eeab: mov qword ptr [rdi + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t360;
    *(uint8_t*)0x7fff001feee6 = t361;
    *(uint8_t*)0x7fff001feee5 = t362;
    *(uint8_t*)0x7fff001feee4 = t363;
    *(uint8_t*)0x7fff001feee3 = t364;
    *(uint8_t*)0x7fff001feee2 = t365;
    *(uint8_t*)0x7fff001feee1 = t366;
    *(uint64_t*)0x7fff001feee0 = v5849;

    // 0x18104ef54: mov qword ptr [rbx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t367;
    *(uint8_t*)0x7fff001fef0e = t368;
    *(uint8_t*)0x7fff001fef0d = t369;
    *(uint8_t*)0x7fff001fef0c = t370;
    *(uint8_t*)0x7fff001fef0b = t371;
    *(uint8_t*)0x7fff001fef0a = t372;
    *(uint8_t*)0x7fff001fef09 = t373;
    *(uint64_t*)0x7fff001fef08 = v6187;

    // 0x18104ef5f: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t374;
    *(uint8_t*)0x7fff001fef36 = t375;
    *(uint8_t*)0x7fff001fef35 = t376;
    *(uint8_t*)0x7fff001fef34 = t377;
    *(uint8_t*)0x7fff001fef33 = t378;
    *(uint8_t*)0x7fff001fef32 = t379;
    *(uint8_t*)0x7fff001fef31 = t380;
    *(uint64_t*)0x7fff001fef30 = v6208;

    // 0x18104efa1: mov qword ptr [rbx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t381;
    *(uint8_t*)0x7fff001fefde = t382;
    *(uint8_t*)0x7fff001fefdd = t383;
    *(uint8_t*)0x7fff001fefdc = t384;
    *(uint8_t*)0x7fff001fefdb = t385;
    *(uint8_t*)0x7fff001fefda = t386;
    *(uint8_t*)0x7fff001fefd9 = t387;
    *(uint64_t*)0x7fff001fefd8 = v6283;

    // 0x1803e6f54: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x1803e6f59;

    // 0x1803e6f61: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x6f;
    *(uint64_t*)0x7fff001feff8 = 0x1803e6f66;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t388;
    *(uint8_t*)0x7fff001feff6 = t389;
    *(uint8_t*)0x7fff001feff5 = t390;
    *(uint8_t*)0x7fff001feff4 = t391;
    *(uint8_t*)0x7fff001feff3 = t392;
    *(uint8_t*)0x7fff001feff2 = t393;
    *(uint8_t*)0x7fff001feff1 = t394;
    *(uint64_t*)0x7fff001feff0 = v6542;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t395;
    *(uint8_t*)0x7fff001fefee = t396;
    *(uint8_t*)0x7fff001fefed = t397;
    *(uint8_t*)0x7fff001fefec = t398;
    *(uint8_t*)0x7fff001fefeb = t399;
    *(uint8_t*)0x7fff001fefea = t400;
    *(uint8_t*)0x7fff001fefe9 = t401;
    *(uint64_t*)0x7fff001fefe8 = v6500;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t402;
    *(uint8_t*)0x7fff001fefe6 = t403;
    *(uint8_t*)0x7fff001fefe5 = t404;
    *(uint8_t*)0x7fff001fefe4 = t405;
    *(uint8_t*)0x7fff001fefe3 = t406;
    *(uint8_t*)0x7fff001fefe2 = t407;
    *(uint8_t*)0x7fff001fefe1 = t408;
    *(uint64_t*)0x7fff001fefe0 = v6534;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6528;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t409;
```

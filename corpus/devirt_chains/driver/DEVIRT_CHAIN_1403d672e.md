# Devirtualized pseudocode — chain driver_1403d672e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d672e` |
| seed | `0x4ee9ae1ca5596720` |
| insns_emulated | `4000` |
| expected_insns | `1097` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1632` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1036 |
| raw mem_writes | 6774 |
| stmts after lifting | 7810 |
| constant-only writes before fold | 7027 |
| constant-only writes after fold  | 7027 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 6453 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1634
```

## CSE common sub-expressions

```
    t1 = (v3142 + v3576)
    t2 = (v3634 - v3632)
    t3 = (v3644 + v3636)
    t4 = (v3656 - v3142)
    t5 = (v3664 - v3576)
    t6 = (v3672 - v3680)
    t7 = (v3705 + v3697)
    t8 = (v3680 + v3632)
    t9 = (v3910 + v3064)
   t10 = (v3953 - v3899)
   t11 = (v3961 - v3930)
   t12 = (v4000 - v3985)
   t13 = (v4016 + v4008)
   t14 = (v4026 + v3985)
   t15 = zext<?>(v4463)
   t16 = zext<?>(v4466)
   t17 = zext<?>(v4474)
   t18 = zext<?>(v4477)
   t19 = (v4494 >> 0x15)
   t20 = zext<?>(v4503)
   t21 = zext<?>(v4506)
   t22 = zext<?>(v4539)
   t23 = (v4540 << 0x15)
   t24 = (v4478 | v4550)
   t25 = zext<?>(v4564)
   t26 = (v4583 >> 0x2a)
   t27 = zext<?>(v4592)
   t28 = zext<?>(v4595)
   t29 = (v4660 & v4557)
   t30 = zext<?>(v4669)
   t31 = zext<?>(v4678)
   t32 = (v4670 << 0x2a)
   t33 = (v4662 | v4686)
   t34 = (v4722 >> 0x3f)
   t35 = zext<?>(v4731)
   t36 = concat(extract<63:8>(v4679), 0x0)
   t37 = concat(0x0, extract<7:0>(v4724))
   t38 = zext<?>(v4794)
   t39 = (v4795 << 0x3f)
   t40 = ((extract<0:0>((v4693 >> 0x3f)) == 0) ? v4693 : (v4693 & (v4693 - 0x8000000000000000)))
   t41 = (v4805 | v4797)
   t42 = (v5097 ^ v5095)
   t43 = (v5099 * v5095)
   t44 = (v5110 >> 0x3c)
   t45 = (v5119 >> 0x20)
   t46 = (v5121 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
   t47 = (v5128 ^ v5106)
   t48 = (v5146 ^ v5144)
   t49 = (v5148 * v5144)
   t50 = (v5159 >> 0x3c)
   t51 = (v5168 >> 0x20)
   t52 = (v5170 >> (zext<64>(extract<7:0>(v5161)) & 0x3f))
   t53 = (v5142 * v5095)
   t54 = (v5177 ^ v5155)
   t55 = (v5188 * v5144)
   t56 = (v5201 ^ v5199)
   t57 = (v5203 * v5199)
   t58 = (v5214 >> 0x3c)
   t59 = (v5223 >> 0x20)
   t60 = (v5225 >> (zext<64>(extract<7:0>(v5216)) & 0x3f))
   t61 = (v5232 ^ v5210)
   t62 = (v5239 * v5199)
   t63 = (v5250 - v4814)
   t64 = (v5184 ^ v5195)
   t65 = (v5301 + v5283)
   t66 = (v5246 ^ v5195)
   t67 = (v5318 ^ v5311)
   t68 = concat(0x0, ((v5332 == 0) ? 0x1 : 0x0))
   t69 = (v5349 ^ v5347)
   t70 = (v5351 * v5347)
   t71 = (v5362 >> 0x3c)
   t72 = (v5371 >> 0x20)
   t73 = (v5373 >> (zext<64>(extract<7:0>(v5364)) & 0x3f))
   t74 = (v5380 ^ v5358)
   t75 = (v5387 * v5347)
   t76 = (v5394 ^ v5195)
   t77 = (v5405 ^ v5398)
   t78 = concat(0x0, ((v5419 == 0) ? 0x1 : 0x0))
   t79 = (v5414 | v5327)
   t80 = concat(0x0, ((v5446 == 1) ? 0x1 : 0x0))
   t81 = (v4461 ^ v5450)
   t82 = (v5452 * v5450)
   t83 = (v5463 >> 0x3c)
   t84 = (v5472 >> 0x20)
   t85 = (v5474 >> (zext<64>(extract<7:0>(v5465)) & 0x3f))
   t86 = (v5481 ^ v5459)
   t87 = (v5501 * v5450)
   t88 = (v5508 ^ v5195)
   t89 = concat(0x0, ((v5534 == 0) ? 0x1 : 0x0))
   t90 = concat(0x0, ((v5534 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5553)
   t92 = (v5303 * v5561)
   t93 = (v5791 - v5763)
   t94 = (v5801 + v5763)
   t95 = (v5983 - v5990)
   t96 = (v6006 + v5998)
   t97 = -(v6228)
   t98 = (v6238 - v6062)
   t99 = (v6437 - v6261)
  t100 = (v6429 + v6439)
  t101 = (v6230 - v6261)
  t102 = (v6519 + v6469)
  t103 = (v6853 - v6062)
  t104 = (v6860 - v6261)
  t105 = (v6892 + v6884)
  t106 = (v6062 + v2983)
  t107 = (v6902 + v6261)
  t108 = (v6934 + v6926)
  t109 = (v7093 * v5554)
  t110 = (v7099 * v7095)
  t111 = (v7105 * v7095)
  t112 = (v7101 + v7086)
  t113 = (v7107 - v7086)
  t114 = (v7127 + v7119)
  t115 = (v7111 + v7139)
  t116 = (v7151 + v7119)
  t117 = (v7153 - v7139)
  t118 = (v7119 + v7177)
  t119 = (v7179 - v7139)
  t120 = (v7143 + v7203)
  t121 = (v7161 - v7203)
  t122 = (v7119 + v2880)
  t123 = (v7221 - v7139)
  t124 = (v7237 - v7199)
  t125 = (v7328 - v7321)
  t126 = (v7338 + v7330)
  t127 = (v7422 + v7416)
  t128 = (v7438 | v5334)
  t129 = (v7447 | v7440)
  t130 = (v7458 * v7177)
  t131 = (v7449 | v7137)
  t132 = (v7464 | v7361)
  t133 = (v7478 * v7177)
  t134 = (v7491 * v7489)
  t135 = (v7493 + v7460)
  t136 = (v7513 * v7177)
  t137 = (v7485 * v7456)
  t138 = (v7177 * v7489)
  t139 = (v7519 + v7527)
  t140 = (v7531 + v7527)
  t141 = (v7902 + v3116)
  t142 = (v7923 + v7896)
  t143 = (v7985 * v7987)
  t144 = (v7993 * v7989)
  t145 = (v7999 * v7989)
  t146 = (v7995 + v7983)
  t147 = (v8001 - v7983)
  t148 = (v8021 + v8013)
  t149 = (v8013 + v3144)
  t150 = (v8005 + v8041)
  t151 = (v8031 - v8041)
  t152 = (v8086 + v8045)
  t153 = (v8148 + v5283)
  t154 = (v8175 * v7987)
  t155 = (v8181 * v7987)
  t156 = (v8187 + v8183)
  t157 = (v8183 - v8197)
  t158 = (v8209 + v8201)
  t159 = (v8231 + v8223)
  t160 = (v8223 - v8241)
  t161 = (v8253 + v8245)
  t162 = (v8275 + v8267)
  t163 = (v8297 + v8289)
  t164 = (v8177 + v3103)
  t165 = (v8311 + v8197)
  t166 = (v8327 + v8241)
  t167 = (v8367 + v8359)
  t168 = (v8369 + v6948)
  t169 = extract<63:56>(v2048)
  t170 = extract<55:48>(v2048)
  t171 = extract<47:40>(v2048)
  t172 = extract<39:32>(v2048)
  t173 = extract<31:24>(v2048)
  t174 = extract<23:16>(v2048)
  t175 = extract<15:8>(v2048)
  t176 = extract<63:56>(v2050)
  t177 = extract<55:48>(v2050)
  t178 = extract<47:40>(v2050)
  t179 = extract<39:32>(v2050)
  t180 = extract<31:24>(v2050)
  t181 = extract<23:16>(v2050)
  t182 = extract<15:8>(v2050)
  t183 = extract<63:56>(v2054)
  t184 = extract<55:48>(v2054)
  t185 = extract<47:40>(v2054)
  t186 = extract<39:32>(v2054)
  t187 = extract<31:24>(v2054)
  t188 = extract<23:16>(v2054)
  t189 = extract<15:8>(v2054)
  t190 = extract<63:56>(v2058)
  t191 = extract<55:48>(v2058)
  t192 = extract<47:40>(v2058)
  t193 = extract<39:32>(v2058)
  t194 = extract<31:24>(v2058)
  t195 = extract<23:16>(v2058)
  t196 = extract<15:8>(v2058)
  t197 = extract<63:56>(v2056)
  t198 = extract<55:48>(v2056)
  t199 = extract<47:40>(v2056)
  t200 = extract<39:32>(v2056)
  t201 = extract<31:24>(v2056)
  t202 = extract<23:16>(v2056)
  t203 = extract<15:8>(v2056)
  t204 = extract<63:56>(v2051)
  t205 = extract<55:48>(v2051)
  t206 = extract<47:40>(v2051)
  t207 = extract<39:32>(v2051)
  t208 = extract<31:24>(v2051)
  t209 = extract<23:16>(v2051)
  t210 = extract<15:8>(v2051)
  t211 = extract<63:56>(v2053)
  t212 = extract<55:48>(v2053)
  t213 = extract<47:40>(v2053)
  t214 = extract<39:32>(v2053)
  t215 = extract<31:24>(v2053)
  t216 = extract<23:16>(v2053)
  t217 = extract<15:8>(v2053)
  t218 = extract<63:56>(v2055)
  t219 = extract<55:48>(v2055)
  t220 = extract<47:40>(v2055)
  t221 = extract<39:32>(v2055)
  t222 = extract<31:24>(v2055)
  t223 = extract<23:16>(v2055)
  t224 = extract<15:8>(v2055)
  t225 = extract<63:56>(v2057)
  t226 = extract<55:48>(v2057)
  t227 = extract<47:40>(v2057)
  t228 = extract<39:32>(v2057)
  t229 = extract<31:24>(v2057)
  t230 = extract<23:16>(v2057)
  t231 = extract<15:8>(v2057)
  t232 = extract<63:56>(v2403)
  t233 = extract<55:48>(v2403)
  t234 = extract<47:40>(v2403)
  t235 = extract<39:32>(v2403)
  t236 = extract<31:24>(v2403)
  t237 = extract<23:16>(v2403)
  t238 = extract<15:8>(v2403)
  t239 = extract<63:56>(v2059)
  t240 = extract<55:48>(v2059)
  t241 = extract<47:40>(v2059)
  t242 = extract<39:32>(v2059)
  t243 = extract<31:24>(v2059)
  t244 = extract<23:16>(v2059)
  t245 = extract<15:8>(v2059)
  t246 = extract<63:56>(v2049)
  t247 = extract<55:48>(v2049)
  t248 = extract<47:40>(v2049)
  t249 = extract<39:32>(v2049)
  t250 = extract<31:24>(v2049)
  t251 = extract<23:16>(v2049)
  t252 = extract<15:8>(v2049)
  t253 = extract<63:56>(v3038)
  t254 = extract<55:48>(v3038)
  t255 = extract<47:40>(v3038)
  t256 = extract<39:32>(v3038)
  t257 = extract<31:24>(v3038)
  t258 = extract<23:16>(v3038)
  t259 = extract<15:8>(v3038)
  t260 = extract<63:56>(v3051)
  t261 = extract<55:48>(v3051)
  t262 = extract<47:40>(v3051)
  t263 = extract<39:32>(v3051)
  t264 = extract<31:24>(v3051)
  t265 = extract<23:16>(v3051)
  t266 = extract<15:8>(v3051)
  t267 = extract<63:56>(v3064)
  t268 = extract<55:48>(v3064)
  t269 = extract<47:40>(v3064)
  t270 = extract<39:32>(v3064)
  t271 = extract<31:24>(v3064)
  t272 = extract<23:16>(v3064)
  t273 = extract<15:8>(v3064)
  t274 = extract<63:56>(v3077)
  t275 = extract<55:48>(v3077)
  t276 = extract<47:40>(v3077)
  t277 = extract<39:32>(v3077)
  t278 = extract<31:24>(v3077)
  t279 = extract<23:16>(v3077)
  t280 = extract<15:8>(v3077)
  t281 = extract<63:56>(v3116)
  t282 = extract<55:48>(v3116)
  t283 = extract<47:40>(v3116)
  t284 = extract<39:32>(v3116)
  t285 = extract<31:24>(v3116)
  t286 = extract<23:16>(v3116)
  t287 = extract<15:8>(v3116)
  t288 = extract<63:56>(v3144)
  t289 = extract<55:48>(v3144)
  t290 = extract<47:40>(v3144)
  t291 = extract<39:32>(v3144)
  t292 = extract<31:24>(v3144)
  t293 = extract<23:16>(v3144)
  t294 = extract<15:8>(v3144)
  t295 = extract<31:0>(v4461)
  t296 = (v4463 & 0x1fffff)
  t297 = (v4474 & 0x1fffff)
  t298 = extract<31:0>(v4496)
  t299 = (v4503 & 0x1fffff)
  t300 = (v4539 & 0x1fffff)
  t301 = extract<31:0>(v4585)
  t302 = (v4592 & 0x1fffff)
  t303 = (0x1fffff & v4669)
  t304 = extract<31:0>(v4724)
  t305 = extract<7:0>(v4724)
  t306 = zext<?>(v4793)
  t307 = extract<63:56>(v4814)
  t308 = extract<55:48>(v4814)
  t309 = extract<47:40>(v4814)
  t310 = extract<39:32>(v4814)
  t311 = extract<31:24>(v4814)
  t312 = extract<23:16>(v4814)
  t313 = extract<15:8>(v4814)
  t314 = extract<63:56>(v5283)
  t315 = extract<55:48>(v5283)
  t316 = extract<47:40>(v5283)
  t317 = extract<39:32>(v5283)
  t318 = extract<31:24>(v5283)
  t319 = extract<23:16>(v5283)
  t320 = extract<15:8>(v5283)
  t321 = extract<63:56>(v5275)
  t322 = extract<55:48>(v5275)
  t323 = extract<47:40>(v5275)
  t324 = extract<39:32>(v5275)
  t325 = extract<31:24>(v5275)
  t326 = extract<23:16>(v5275)
  t327 = extract<15:8>(v5275)
  t328 = (v5512 - v5519)
  t329 = (extract<31:0>(v5551) & extract<31:0>(v5448))
  t330 = extract<63:56>(v5554)
  t331 = extract<55:48>(v5554)
  t332 = extract<47:40>(v5554)
  t333 = extract<39:32>(v5554)
  t334 = extract<31:24>(v5553)
  t335 = extract<23:16>(v5553)
  t336 = extract<15:8>(v5553)
  t337 = extract<63:56>(v6948)
  t338 = extract<55:48>(v6948)
  t339 = extract<47:40>(v6948)
  t340 = extract<39:32>(v6948)
  t341 = extract<31:24>(v6948)
  t342 = extract<23:16>(v6948)
  t343 = extract<15:8>(v6948)
  t344 = extract<63:56>(v7798)
  t345 = extract<55:48>(v7798)
  t346 = extract<47:40>(v7798)
  t347 = extract<39:32>(v7798)
  t348 = extract<31:24>(v7798)
  t349 = extract<23:16>(v7798)
  t350 = extract<15:8>(v7798)
  t351 = extract<63:56>(v7309)
  t352 = extract<55:48>(v7309)
  t353 = extract<47:40>(v7309)
  t354 = extract<39:32>(v7309)
  t355 = extract<31:24>(v7309)
  t356 = extract<23:16>(v7309)
  t357 = extract<15:8>(v7309)
  t358 = extract<63:56>(v7430)
  t359 = extract<55:48>(v7430)
  t360 = extract<47:40>(v7430)
  t361 = extract<39:32>(v7430)
  t362 = extract<31:24>(v7430)
  t363 = extract<23:16>(v7430)
  t364 = extract<15:8>(v7430)
  t365 = extract<63:56>(v7575)
  t366 = extract<55:48>(v7575)
  t367 = extract<47:40>(v7575)
  t368 = extract<39:32>(v7575)
  t369 = extract<31:24>(v7575)
  t370 = extract<23:16>(v7575)
  t371 = extract<15:8>(v7575)
  t372 = extract<63:56>(v7929)
  t373 = extract<55:48>(v7929)
  t374 = extract<47:40>(v7929)
  t375 = extract<39:32>(v7929)
  t376 = extract<31:24>(v7929)
  t377 = extract<23:16>(v7929)
  t378 = extract<15:8>(v7929)
  t379 = extract<63:56>(v8090)
  t380 = extract<55:48>(v8090)
  t381 = extract<47:40>(v8090)
  t382 = extract<39:32>(v8090)
  t383 = extract<31:24>(v8090)
  t384 = extract<23:16>(v8090)
  t385 = extract<15:8>(v8090)
  t386 = extract<63:56>(v8156)
  t387 = extract<55:48>(v8156)
  t388 = extract<47:40>(v8156)
  t389 = extract<39:32>(v8156)
  t390 = extract<31:24>(v8156)
  t391 = extract<23:16>(v8156)
  t392 = extract<15:8>(v8156)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417a4c5b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419dddd0: mov rbp, rsp
    rbp = v2770;

    // 0x1419ddddf: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1419dde1b: mov rax, rdi
    rax = v2792;

    // 0x1419dde3f: mov r9, rdx
    r9 = v2872;

    // 0x1419dde4c: mov rcx, rdi
    rcx = v2792;

    // 0x1419dde4f: mov r10, rdi
    r10 = v2792;

    // 0x1419dde61: mov r8, rcx
    r8 = v2921;

    // 0x1419dde6b: mov r8, r10
    r8 = v2895;

    // 0x1419dde6e: mov r15, r10
    r15 = v2895;

    // 0x1419dde85: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1419ddea8: add rdx, rcx
    rdx = v3022;

    // 0x1419ddeab: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1419ddeb7: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1419ddec3: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1419ddecc: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1419dded8: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1419ddee4: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1419ddef0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1419ddeff: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1419ddf0b: mov r14, qword ptr [r12 + 0x150]
    r14 = v2403;

    // 0x1419ddf13: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1419ddf59: mov rax, rdi
    rax = v3090;

    // 0x1419ddf8c: mov r10, rdx
    r10 = v3277;

    // 0x1419ddfc0: mov rax, qword ptr [rdi + rsi]
    rax = v2947;

    // 0x1419ddfdc: mov rcx, qword ptr [rcx + rsi]
    rcx = v2947;

    // 0x1419de084: lea rdi, [r14 + rcx]
    rdi = t1;

    // 0x1419de088: mov r10, rsi
    r10 = v2845;

    // 0x1419de08b: sub r10, rdi
    r10 = t2;

    // 0x1419de098: add rbx, r10
    rbx = t3;

    // 0x1419de09b: mov r15, qword ptr [rbp - 0x18]
    r15 = v3090;

    // 0x1419de0a2: sub r9, r14
    r9 = t4;

    // 0x1419de0a5: sub r9, rcx
    r9 = t5;

    // 0x1419de0a8: imul rbx, rax
    rbx = v3646;

    // 0x1419de0ac: mov r10, rax
    r10 = v3630;

    // 0x1419de0b3: sub r9, rbx
    r9 = t6;

    // 0x1419de0c0: add rcx, r9
    rcx = t7;

    // 0x1419de0c3: add rbx, rdi
    rbx = t8;

    // 0x1419de0ca: add rbx, rcx
    rbx = v3715;

    // 0x1419de0e7: mov rcx, rdi
    rcx = v3737;

    // 0x1419de0ea: mov rax, rdi
    rax = v3737;

    // 0x1419de104: mov r9, rcx
    r9 = v3789;

    // 0x1419de10e: mov r9, rax
    r9 = v3752;

    // 0x1419de13c: add r8, rcx
    r8 = v3864;

    // 0x1419de143: mov r12, r13
    r12 = v2843;

    // 0x1419de161: mov r14, r15
    r14 = v3654;

    // 0x1419de167: mov r13, qword ptr [rbp - 0x28]
    r13 = v2895;

    // 0x1419de172: imul rcx, r10
    rcx = v3922;

    // 0x1419de18a: add rdi, qword ptr [rbp - 0x68]
    rdi = t9;

    // 0x1419de18e: sub rdi, r9
    rdi = t10;

    // 0x1419de191: sub rdi, rcx
    rdi = t11;

    // 0x1419de197: imul rdi, r15
    rdi = v3969;

    // 0x1419de1a2: sub rdx, rdi
    rdx = t12;

    // 0x1419de1af: add r9, rdx
    r9 = t13;

    // 0x1419de1b5: mov r11, r14
    r11 = v3908;

    // 0x1419de1b8: add rcx, rdi
    rcx = t14;

    // 0x1419de1bf: add rcx, r9
    rcx = v4036;

    // 0x1419de1e7: mov rdi, r10
    rdi = v4060;

    // 0x1419de1ff: or r8, rdi
    r8 = v4075;

    // 0x1419de205: mov rdi, r10
    rdi = v4060;

    // 0x1419de220: add r8, rcx
    r8 = v4180;

    // 0x1419de27f: mov r14, qword ptr [rbp - 0x60]
    r14 = v3600;

    // 0x1419de283: or r14, r15
    r14 = v3951;

    // 0x1419de286: imul r14, rsi
    r14 = v4372;

    // 0x1419de2be: mov r12, qword ptr [rbp - 0x58]
    r12 = v3077;

    // 0x1419de2c2: mov ecx, r12d
    rcx = t15;

    // 0x1419de2c5: and ecx, esi
    rcx = t16;

    // 0x1419de2c7: lea r13d, [r10 + r12]
    r13 = t17;

    // 0x1419de2cb: and r13d, esi
    r13 = t18;

    // 0x1419de2ce: mov rbx, r10
    rbx = v4060;

    // 0x1419de2d5: mov rdx, r12
    rdx = v4461;

    // 0x1419de2d8: shr rdx, 0x15
    rdx = t19;

    // 0x1419de2dc: mov eax, edx
    rax = t20;

    // 0x1419de2de: and eax, esi
    rax = t21;

    // 0x1419de2eb: add edx, ebx
    rdx = t22;

    // 0x1419de2ed: mov ecx, edx
    rcx = t22;

    // 0x1419de2ef: shl rdx, 0x15
    rdx = t23;

    // 0x1419de2f3: or r13, rdx
    r13 = t24;

    // 0x1419de2f6: and ecx, esi
    rcx = t25;

    // 0x1419de2f8: mov r9, r10
    r9 = v4060;

    // 0x1419de2fb: mov r11, r10
    r11 = v4060;

    // 0x1419de302: mov r15, r12
    r15 = v4461;

    // 0x1419de305: shr r15, 0x2a
    r15 = t26;

    // 0x1419de309: mov r8d, r15d
    r8 = t27;

    // 0x1419de30c: and r8d, esi
    r8 = t28;

    // 0x1419de334: and r10, r13
    r10 = t29;

    // 0x1419de337: add r15d, eax
    r15 = t30;

    // 0x1419de33a: and esi, r15d
    rsi = t31;

    // 0x1419de33d: shl r15, 0x2a
    r15 = t32;

    // 0x1419de341: or r10, r15
    r10 = t33;

    // 0x1419de344: mov r9, r11
    r9 = v4574;

    // 0x1419de347: mov rbx, r11
    rbx = v4574;

    // 0x1419de352: mov r15, r12
    r15 = v4461;

    // 0x1419de355: shr r15, 0x3f
    r15 = t34;

    // 0x1419de359: xor r15d, r9d
    r15 = t35;

    // 0x1419de35f: seta sil
    rsi = t36;

    // 0x1419de375: xor al, r15b
    rax = t37;

    // 0x1419de378: movzx eax, al
    rax = t38;

    // 0x1419de37b: shl rax, 0x3f
    rax = t39;

    // 0x1419de37f: btr r10, 0x3f
    r10 = t40;

    // 0x1419de384: or r10, rax
    r10 = t41;

    // 0x1419de387: mov rax, r10
    rax = v4807;

    // 0x1419de394: mov r11, qword ptr [rbp - 0x38]
    r11 = v2794;

    // 0x1419de3b8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3630;

    // 0x1419de3bc: imul r10, rdi
    r10 = v4846;

    // 0x1419de3e0: mov r9, qword ptr [rbp - 8]
    r9 = v3951;

    // 0x1419de3e4: imul rdx, r9
    rdx = v4887;

    // 0x1419de40f: mov r15, qword ptr [rbp - 0x20]
    r15 = v3884;

    // 0x1419de417: add r10, rsi
    r10 = v4944;

    // 0x1419de444: imul rsi, rdi
    rsi = v4994;

    // 0x1419de45c: lea rdi, [rdx + rbx]
    rdi = v5024;

    // 0x1419de464: imul rdi, r9
    rdi = v5032;

    // 0x1419de47f: add rcx, rdx
    rcx = v5072;

    // 0x1419de490: mov rdi, r12
    rdi = v4461;

    // 0x1419de493: xor rdi, rdx
    rdi = t42;

    // 0x1419de496: imul rdi, rdx
    rdi = t43;

    // 0x1419de49a: mov rcx, rdi
    rcx = v5106;

    // 0x1419de49d: shr rcx, 0x3c
    rcx = t44;

    // 0x1419de4a1: mov r8, rdi
    r8 = v5106;

    // 0x1419de4a4: shr r8, 0x20
    r8 = t45;

    // 0x1419de4a8: shr r8, cl
    r8 = t46;

    // 0x1419de4ab: xor r8, rdi
    r8 = t47;

    // 0x1419de4ae: mov r11, r8
    r11 = v5135;

    // 0x1419de4bb: mov r8, r12
    r8 = v4461;

    // 0x1419de4be: xor r8, rdi
    r8 = t48;

    // 0x1419de4c1: imul r8, rdi
    r8 = t49;

    // 0x1419de4c5: mov rcx, r8
    rcx = v5155;

    // 0x1419de4c8: shr rcx, 0x3c
    rcx = t50;

    // 0x1419de4cc: mov r13, r8
    r13 = v5155;

    // 0x1419de4cf: shr r13, 0x20
    r13 = t51;

    // 0x1419de4d3: shr r13, cl
    r13 = t52;

    // 0x1419de4d6: imul r11, rdx
    r11 = t53;

    // 0x1419de4da: xor r13, r8
    r13 = t54;

    // 0x1419de4dd: imul r13, rdi
    r13 = t55;

    // 0x1419de4eb: mov rdi, r12
    rdi = v4461;

    // 0x1419de4ee: xor rdi, rdx
    rdi = t56;

    // 0x1419de4f1: imul rdi, rdx
    rdi = t57;

    // 0x1419de4f5: mov rcx, rdi
    rcx = v5210;

    // 0x1419de4f8: shr rcx, 0x3c
    rcx = t58;

    // 0x1419de4fc: mov r9, rdi
    r9 = v5210;

    // 0x1419de4ff: shr r9, 0x20
    r9 = t59;

    // 0x1419de503: shr r9, cl
    r9 = t60;

    // 0x1419de506: xor r9, rdi
    r9 = t61;

    // 0x1419de509: imul r9, rdx
    r9 = t62;

    // 0x1419de50d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3277;

    // 0x1419de518: sub rsi, rax
    rsi = t63;

    // 0x1419de51f: add rsi, rax
    rsi = v4814;

    // 0x1419de522: xor r11, r13
    r11 = t64;

    // 0x1419de536: add rdx, r11
    rdx = t65;

    // 0x1419de539: xor r9, r13
    r9 = t66;

    // 0x1419de548: xor r8, r9
    r8 = t67;

    // 0x1419de54b: setne cl
    rcx = t68;

    // 0x1419de55f: mov r9, r12
    r9 = v4461;

    // 0x1419de562: xor r9, rdi
    r9 = t69;

    // 0x1419de565: imul r9, rdi
    r9 = t70;

    // 0x1419de569: mov rcx, r9
    rcx = v5358;

    // 0x1419de56c: shr rcx, 0x3c
    rcx = t71;

    // 0x1419de570: mov r15, r9
    r15 = v5358;

    // 0x1419de573: shr r15, 0x20
    r15 = t72;

    // 0x1419de577: shr r15, cl
    r15 = t73;

    // 0x1419de57a: xor r15, r9
    r15 = t74;

    // 0x1419de57d: imul r15, rdi
    r15 = t75;

    // 0x1419de581: xor r15, r13
    r15 = t76;

    // 0x1419de590: xor rcx, r15
    rcx = t77;

    // 0x1419de593: setne dil
    rdi = t78;

    // 0x1419de5a0: or rcx, r8
    rcx = t79;

    // 0x1419de5a3: sete dil
    rdi = t80;

    // 0x1419de5b1: xor r12, r8
    r12 = t81;

    // 0x1419de5b4: imul r12, r8
    r12 = t82;

    // 0x1419de5b8: mov rcx, r12
    rcx = v5459;

    // 0x1419de5bb: shr rcx, 0x3c
    rcx = t83;

    // 0x1419de5bf: mov r15, r12
    r15 = v5459;

    // 0x1419de5c2: shr r15, 0x20
    r15 = t84;

    // 0x1419de5c6: shr r15, cl
    r15 = t85;

    // 0x1419de5c9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4444;

    // 0x1419de5d1: xor r15, r12
    r15 = t86;

    // 0x1419de5d4: imul r15, r8
    r15 = t87;

    // 0x1419de5d8: xor r15, r13
    r15 = t88;

    // 0x1419de5ea: setne sil
    rsi = t89;

    // 0x1419de5f7: sete cl
    rcx = t90;

    // 0x1419de5fa: and ecx, edi
    rcx = t91;

    // 0x1419de5fc: mov rax, rcx
    rax = v5554;

    // 0x1419de60d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3129;

    // 0x1419de611: mov r15, rdi
    r15 = v5576;

    // 0x1419de614: xor r15, r11
    r15 = v5574;

    // 0x1419de61b: mov rcx, r15
    rcx = v5587;

    // 0x1419de622: mov r8, r15
    r8 = v5587;

    // 0x1419de636: mov r12, rdi
    r12 = v5576;

    // 0x1419de639: mov r13, rdi
    r13 = v5576;

    // 0x1419de63c: xor r12, r9
    r12 = v5616;

    // 0x1419de643: mov rcx, r12
    rcx = v5629;

    // 0x1419de64a: mov rdi, r12
    rdi = v5629;

    // 0x1419de67c: mov r9, r13
    r9 = v5620;

    // 0x1419de67f: xor r9, r8
    r9 = v5696;

    // 0x1419de686: mov rcx, r9
    rcx = v5707;

    // 0x1419de68d: mov r15, r9
    r15 = v5707;

    // 0x1419de6ae: imul rdx, rax
    rdx = t92;

    // 0x1419de6b2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2794;

    // 0x1419de6b8: mov rax, qword ptr [rbp - 0x10]
    rax = v3630;

    // 0x1419de6cc: sub r8, rdx
    r8 = t93;

    // 0x1419de6cf: imul r8, rsi
    r8 = v5793;

    // 0x1419de6e4: mov r15, r13
    r15 = v5620;

    // 0x1419de6e7: xor r15, r11
    r15 = v5814;

    // 0x1419de6ee: mov rcx, r15
    rcx = v5825;

    // 0x1419de6f5: mov r12, r15
    r12 = v5825;

    // 0x1419de6fc: shr r12, cl
    r12 = v5840;

    // 0x1419de709: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5076;

    // 0x1419de718: mov rsi, rax
    rsi = v5771;

    // 0x1419de73c: mov r15, rcx
    r15 = v5912;

    // 0x1419de74d: mov rsi, r13
    rsi = v5620;

    // 0x1419de750: xor rsi, rax
    rsi = v5932;

    // 0x1419de757: mov rcx, rsi
    rcx = v5943;

    // 0x1419de75e: mov r9, rsi
    r9 = v5943;

    // 0x1419de772: add r8, rdx
    r8 = t94;

    // 0x1419de775: sub r9, r8
    r9 = t95;

    // 0x1419de782: add r11, r9
    r11 = t96;

    // 0x1419de793: mov r14, qword ptr [rbp - 0x80]
    r14 = v4574;

    // 0x1419de797: mov rsi, r14
    rsi = v6022;

    // 0x1419de79a: xor rsi, rdx
    rsi = v6020;

    // 0x1419de7a1: mov rcx, rsi
    rcx = v6033;

    // 0x1419de7a8: mov rax, rsi
    rax = v6033;

    // 0x1419de7b2: add r11, r8
    r11 = v5990;

    // 0x1419de7c6: mov rsi, r14
    rsi = v6022;

    // 0x1419de7c9: xor rsi, rdx
    rsi = v6081;

    // 0x1419de7d0: mov rcx, rsi
    rcx = v6092;

    // 0x1419de7d7: mov rdi, rsi
    rdi = v6092;

    // 0x1419de802: mov rdi, r14
    rdi = v6022;

    // 0x1419de805: xor rdi, rsi
    rdi = v6148;

    // 0x1419de80c: mov rcx, rdi
    rcx = v6159;

    // 0x1419de813: mov r8, rdi
    r8 = v6159;

    // 0x1419de834: mov rdi, qword ptr [rbp - 8]
    rdi = v3951;

    // 0x1419de83d: mov r12, rbx
    r12 = v5767;

    // 0x1419de840: mov r8, r11
    r8 = v6062;

    // 0x1419de843: neg r8
    r8 = t97;

    // 0x1419de850: sub r10, r11
    r10 = t98;

    // 0x1419de85b: imul r10, rsi
    r10 = v6240;

    // 0x1419de872: mov r9, r14
    r9 = v6022;

    // 0x1419de875: xor r9, rsi
    r9 = v6281;

    // 0x1419de87c: mov rcx, r9
    rcx = v6292;

    // 0x1419de883: mov r15, r9
    r15 = v6292;

    // 0x1419de8aa: mov rdi, rsi
    rdi = v6356;

    // 0x1419de8b7: mov r9, r14
    r9 = v6022;

    // 0x1419de8ba: xor r9, rsi
    r9 = v6360;

    // 0x1419de8c1: mov rcx, r9
    rcx = v6371;

    // 0x1419de8c8: mov r15, r9
    r15 = v6371;

    // 0x1419de8ee: mov rax, r8
    rax = v6230;

    // 0x1419de8f1: sub rax, r10
    rax = t99;

    // 0x1419de8f4: add rdx, rax
    rdx = t100;

    // 0x1419de8fb: mov rbx, rdi
    rbx = v6402;

    // 0x1419de8fe: sub r8, r10
    r8 = t101;

    // 0x1419de901: sub r8, rdx
    r8 = v6461;

    // 0x1419de90e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3355;

    // 0x1419de915: mov r9, rdi
    r9 = v6479;

    // 0x1419de91f: mov rcx, r9
    rcx = v6490;

    // 0x1419de926: mov rax, r9
    rax = v6490;

    // 0x1419de93a: add r13, r8
    r13 = t102;

    // 0x1419de94e: mov r9, rdi
    r9 = v6479;

    // 0x1419de958: mov rcx, r9
    rcx = v6551;

    // 0x1419de95f: mov rsi, r9
    rsi = v6551;

    // 0x1419de97d: mov r9, rdi
    r9 = v6479;

    // 0x1419de987: mov rcx, r9
    rcx = v6609;

    // 0x1419de98e: mov r15, r9
    r15 = v6609;

    // 0x1419de9bf: mov r12, qword ptr [rbp - 0x20]
    r12 = v3884;

    // 0x1419de9e3: mov r9, rdi
    r9 = v6479;

    // 0x1419de9ed: mov rcx, r9
    rcx = v6722;

    // 0x1419de9f4: mov r15, r9
    r15 = v6722;

    // 0x1419dea30: mov rcx, rdi
    rcx = v6804;

    // 0x1419dea37: mov r9, rdi
    r9 = v6804;

    // 0x1419dea52: sub r9, r11
    r9 = t103;

    // 0x1419dea55: sub r9, r10
    r9 = t104;

    // 0x1419dea58: sub r9, r13
    r9 = v6868;

    // 0x1419dea5b: sub r9, rdx
    r9 = v6876;

    // 0x1419dea68: add rax, r9
    rax = t105;

    // 0x1419dea6b: add r11, qword ptr [rbp - 0x70]
    r11 = t106;

    // 0x1419dea6f: add r11, r10
    r11 = t107;

    // 0x1419dea72: add r11, rdx
    r11 = v6910;

    // 0x1419dea75: add r11, r13
    r11 = v6918;

    // 0x1419dea82: add rcx, r11
    rcx = t108;

    // 0x1419dea89: add rcx, rax
    rcx = v6936;

    // 0x1419dea9a: mov rcx, r14
    rcx = v6022;

    // 0x1419deaa0: add rdx, rdx
    rdx = v6971;

    // 0x1419deaad: lea rax, [r14 + rdi]
    rax = v6986;

    // 0x1419deab1: mov r8, rax
    r8 = v6988;

    // 0x1419deab4: sub rax, rdx
    rax = v6988;

    // 0x1419deac4: mov rsi, r14
    rsi = v6022;

    // 0x1419deaf0: mov rdi, rsi
    rdi = v7086;

    // 0x1419deaf3: imul rdi, qword ptr [rbp - 0x28]
    rdi = t109;

    // 0x1419deb02: imul rax, rdi
    rax = t110;

    // 0x1419deb10: imul rdx, rdi
    rdx = t111;

    // 0x1419deb14: add rax, rsi
    rax = t112;

    // 0x1419deb17: sub rdx, rsi
    rdx = t113;

    // 0x1419deb1a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4814;

    // 0x1419deb21: add rcx, rdx
    rcx = t114;

    // 0x1419deb24: mov r10, qword ptr [rbp - 0x18]
    r10 = v5773;

    // 0x1419deb28: imul rcx, r10
    rcx = v7129;

    // 0x1419deb2c: add rax, rcx
    rax = t115;

    // 0x1419deb2f: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3038;

    // 0x1419deb36: add r14, rdx
    r14 = t116;

    // 0x1419deb39: sub r14, rcx
    r14 = t117;

    // 0x1419deb3c: mov rsi, r14
    rsi = v7161;

    // 0x1419deb3f: mov r9, qword ptr [rbp - 0x10]
    r9 = v5912;

    // 0x1419deb47: mov r13, qword ptr [rbp - 0x58]
    r13 = v3077;

    // 0x1419deb4b: lea rdi, [rdx + r13]
    rdi = t118;

    // 0x1419deb4f: sub rdi, rcx
    rdi = t119;

    // 0x1419deb52: sub rdi, rsi
    rdi = v7181;

    // 0x1419deb55: mov r11, qword ptr [rbp - 0x30]
    r11 = v6248;

    // 0x1419deb59: imul rdi, r11
    rdi = v7189;

    // 0x1419deb5d: lea r8, [rsi + rdi]
    r8 = v7199;

    // 0x1419deb61: add rax, r8
    rax = t120;

    // 0x1419deb64: sub r14, r8
    r14 = t121;

    // 0x1419deb67: add rdx, qword ptr [rbp - 0xb8]
    rdx = t122;

    // 0x1419deb6e: sub rdx, rcx
    rdx = t123;

    // 0x1419deb71: sub rdx, rsi
    rdx = v7229;

    // 0x1419deb74: sub rdx, rdi
    rdx = t124;

    // 0x1419deb77: mov rsi, r14
    rsi = v7213;

    // 0x1419deb7e: add rax, rsi
    rax = v7205;

    // 0x1419deb81: sub rdx, rsi
    rdx = v7245;

    // 0x1419deb84: sub r14, rsi
    r14 = v7213;

    // 0x1419deb87: mov r8, qword ptr [rbp - 8]
    r8 = v6685;

    // 0x1419deb8f: add rax, rdx
    rax = v7259;

    // 0x1419deb92: sub r14, rdx
    r14 = v7275;

    // 0x1419deb99: add r14, rax
    r14 = v7289;

    // 0x1419deba6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2794;

    // 0x1419debad: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3051;

    // 0x1419debb4: sub rcx, rax
    rcx = t125;

    // 0x1419debc1: add rdi, rcx
    rdi = t126;

    // 0x1419debce: mov rdx, r9
    rdx = v7171;

    // 0x1419debd1: or rdx, r11
    rdx = v7197;

    // 0x1419debd4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3600;

    // 0x1419debd8: or rcx, r15
    rcx = v7352;

    // 0x1419debdb: or rcx, r8
    rcx = v7283;

    // 0x1419debde: or rcx, rdx
    rcx = v7361;

    // 0x1419debe1: or rcx, r12
    rcx = v7384;

    // 0x1419debe8: or rcx, rbx
    rcx = v7391;

    // 0x1419debeb: imul rcx, rdi
    rcx = v7340;

    // 0x1419debfc: add rdi, rcx
    rdi = t127;

    // 0x1419debff: mov rax, qword ptr [rbp - 0x90]
    rax = v5421;

    // 0x1419dec06: or rax, qword ptr [rbp - 0x98]
    rax = t128;

    // 0x1419dec0d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5536;

    // 0x1419dec11: or rcx, rax
    rcx = t129;

    // 0x1419dec22: imul r9, r13
    r9 = t130;

    // 0x1419dec26: or rcx, r10
    rcx = t131;

    // 0x1419dec29: or rcx, rdx
    rcx = t132;

    // 0x1419dec2c: or rcx, rbx
    rcx = v7471;

    // 0x1419dec2f: imul rcx, r13
    rcx = t133;

    // 0x1419dec3d: mov rax, rcx
    rax = v7485;

    // 0x1419dec40: imul rax, r11
    rax = t134;

    // 0x1419dec44: add rax, r9
    rax = t135;

    // 0x1419dec5d: imul r9, r13
    r9 = t136;

    // 0x1419dec61: add rbx, r9
    rbx = v7515;

    // 0x1419dec64: imul rcx, rsi
    rcx = t137;

    // 0x1419dec68: imul r13, r11
    r13 = t138;

    // 0x1419dec6c: add rbx, rcx
    rbx = t139;

    // 0x1419dec6f: add r13, rcx
    r13 = t140;

    // 0x1419dec76: add rax, rbx
    rax = v7497;

    // 0x1419dec79: sub r13, rbx
    r13 = v7543;

    // 0x1419dec80: add r13, rax
    r13 = v7555;

    // 0x1419dec83: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3380;

    // 0x1419decc3: mov rcx, r10
    rcx = v7677;

    // 0x1419dece3: mov r11, r9
    r11 = v7731;

    // 0x1419ded04: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2673;

    // 0x1419ded0b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6948;

    // 0x1419ded3d: or rax, rdi
    rax = v7854;

    // 0x1419ded40: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2813;

    // 0x1419ded47: or r8, r15
    r8 = v7885;

    // 0x1419ded66: add rdi, qword ptr [rbp - 0xe0]
    rdi = t141;

    // 0x1419ded6d: mov rax, r8
    rax = v7887;

    // 0x1419ded70: or rax, r12
    rax = v7914;

    // 0x1419ded73: imul rdi, rax
    rdi = v7906;

    // 0x1419ded77: mov r8, rax
    r8 = v7916;

    // 0x1419ded7a: add rdi, rsi
    rdi = t142;

    // 0x1419ded8e: add rax, qword ptr [rbp - 0x50]
    rax = v7948;

    // 0x1419ded92: imul rax, r8
    rax = v7950;

    // 0x1419dedaa: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3737;

    // 0x1419dedb1: mov rdi, rcx
    rdi = v7983;

    // 0x1419dedb4: mov r8, qword ptr [rbp - 0x28]
    r8 = v5554;

    // 0x1419dedb8: imul rdi, r8
    rdi = t143;

    // 0x1419dedc6: imul rax, rdi
    rax = t144;

    // 0x1419dedd4: imul rsi, rdi
    rsi = t145;

    // 0x1419dedd8: add rax, rcx
    rax = t146;

    // 0x1419deddb: sub rsi, rcx
    rsi = t147;

    // 0x1419dedde: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3064;

    // 0x1419dede2: add rdi, rsi
    rdi = t148;

    // 0x1419dede5: add rsi, qword ptr [rbp - 0xe8]
    rsi = t149;

    // 0x1419dedec: mov r9, qword ptr [rbp - 0x18]
    r9 = v5773;

    // 0x1419dedf0: imul rdi, r9
    rdi = v8023;

    // 0x1419dedf4: add rax, rdi
    rax = t150;

    // 0x1419dedf7: sub rsi, rdi
    rsi = t151;

    // 0x1419dedfa: mov r11, qword ptr [rbp - 8]
    r11 = v6685;

    // 0x1419dedfe: or rdx, r11
    rdx = v7361;

    // 0x1419dee01: or rdx, r12
    rdx = v8063;

    // 0x1419dee04: mov r10, qword ptr [rbp - 0x40]
    r10 = v6459;

    // 0x1419dee08: or rdx, r10
    rdx = v8070;

    // 0x1419dee0b: imul rsi, rdx
    rsi = v8053;

    // 0x1419dee0f: add rsi, rax
    rsi = t152;

    // 0x1419dee23: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2983;

    // 0x1419dee38: add rdx, rax
    rdx = v8125;

    // 0x1419dee4f: add rax, qword ptr [rbp - 0xa0]
    rax = t153;

    // 0x1419dee67: imul rax, r8
    rax = t154;

    // 0x1419dee75: imul rsi, r8
    rsi = t155;

    // 0x1419dee83: add rdx, rsi
    rdx = t156;

    // 0x1419dee86: imul rdx, r9
    rdx = v8189;

    // 0x1419dee8a: sub rsi, rdx
    rsi = t157;

    // 0x1419dee97: add rdi, rsi
    rdi = t158;

    // 0x1419dee9f: sub rsi, rdi
    rsi = v8201;

    // 0x1419deeac: add r8, rsi
    r8 = t159;

    // 0x1419deeaf: imul r8, qword ptr [rbp - 0x30]
    r8 = v8233;

    // 0x1419deeb4: sub rsi, r8
    rsi = t160;

    // 0x1419deec1: add r9, rsi
    r9 = t161;

    // 0x1419deec8: sub rsi, r9
    rsi = v8245;

    // 0x1419deed5: add r10, rsi
    r10 = t162;

    // 0x1419deedc: sub rsi, r10
    rsi = v8267;

    // 0x1419deee9: add r11, rsi
    r11 = t163;

    // 0x1419deef0: add rax, qword ptr [rbp - 0x78]
    rax = t164;

    // 0x1419deef4: add rax, rdx
    rax = t165;

    // 0x1419deef7: add rax, rdi
    rax = v8319;

    // 0x1419deefa: add rax, r8
    rax = t166;

    // 0x1419deefd: add rax, r9
    rax = v8335;

    // 0x1419def00: add rax, r10
    rax = v8343;

    // 0x1419def03: add rax, r11
    rax = v8351;

    // 0x1419def10: add rdx, rax
    rdx = t167;

    // 0x1419def13: add rdx, qword ptr [rbp - 0x20]
    rdx = t168;

    // 0x1419def17: mov r12, rbx
    r12 = v7796;

    // 0x1419def21: pop rbp
    rbp = v2057;

    // 0x140401778: mov rsp, r12
    rsp = v8385;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7309;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7430;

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
    rsi = v7575;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7929;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7964;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v8090;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140401788: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t169;
    *(uint8_t*)0x7fff001fee4e = t170;
    *(uint8_t*)0x7fff001fee4d = t171;
    *(uint8_t*)0x7fff001fee4c = t172;
    *(uint8_t*)0x7fff001fee4b = t173;
    *(uint8_t*)0x7fff001fee4a = t174;
    *(uint8_t*)0x7fff001fee49 = t175;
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
    *(uint8_t*)0x7fff001fee77 = t176;
    *(uint8_t*)0x7fff001fee76 = t177;
    *(uint8_t*)0x7fff001fee75 = t178;
    *(uint8_t*)0x7fff001fee74 = t179;
    *(uint8_t*)0x7fff001fee73 = t180;
    *(uint8_t*)0x7fff001fee72 = t181;
    *(uint8_t*)0x7fff001fee71 = t182;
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
    *(uint8_t*)0x7fff001fee97 = t183;
    *(uint8_t*)0x7fff001fee96 = t184;
    *(uint8_t*)0x7fff001fee95 = t185;
    *(uint8_t*)0x7fff001fee94 = t186;
    *(uint8_t*)0x7fff001fee93 = t187;
    *(uint8_t*)0x7fff001fee92 = t188;
    *(uint8_t*)0x7fff001fee91 = t189;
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
    *(uint8_t*)0x7fff001feecf = t190;
    *(uint8_t*)0x7fff001feece = t191;
    *(uint8_t*)0x7fff001feecd = t192;
    *(uint8_t*)0x7fff001feecc = t193;
    *(uint8_t*)0x7fff001feecb = t194;
    *(uint8_t*)0x7fff001feeca = t195;
    *(uint8_t*)0x7fff001feec9 = t196;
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
    *(uint8_t*)0x7fff001fee27 = t197;
    *(uint8_t*)0x7fff001fee26 = t198;
    *(uint8_t*)0x7fff001fee25 = t199;
    *(uint8_t*)0x7fff001fee24 = t200;
    *(uint8_t*)0x7fff001fee23 = t201;
    *(uint8_t*)0x7fff001fee22 = t202;
    *(uint8_t*)0x7fff001fee21 = t203;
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
    *(uint8_t*)0x7fff001fef2f = t204;
    *(uint8_t*)0x7fff001fef2e = t205;
    *(uint8_t*)0x7fff001fef2d = t206;
    *(uint8_t*)0x7fff001fef2c = t207;
    *(uint8_t*)0x7fff001fef2b = t208;
    *(uint8_t*)0x7fff001fef2a = t209;
    *(uint8_t*)0x7fff001fef29 = t210;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t211;
    *(uint8_t*)0x7fff001fef3e = t212;
    *(uint8_t*)0x7fff001fef3d = t213;
    *(uint8_t*)0x7fff001fef3c = t214;
    *(uint8_t*)0x7fff001fef3b = t215;
    *(uint8_t*)0x7fff001fef3a = t216;
    *(uint8_t*)0x7fff001fef39 = t217;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t218;
    *(uint8_t*)0x7fff001fef46 = t219;
    *(uint8_t*)0x7fff001fef45 = t220;
    *(uint8_t*)0x7fff001fef44 = t221;
    *(uint8_t*)0x7fff001fef43 = t222;
    *(uint8_t*)0x7fff001fef42 = t223;
    *(uint8_t*)0x7fff001fef41 = t224;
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
    *(uint8_t*)0x7fff001fef67 = t225;
    *(uint8_t*)0x7fff001fef66 = t226;
    *(uint8_t*)0x7fff001fef65 = t227;
    *(uint8_t*)0x7fff001fef64 = t228;
    *(uint8_t*)0x7fff001fef63 = t229;
    *(uint8_t*)0x7fff001fef62 = t230;
    *(uint8_t*)0x7fff001fef61 = t231;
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
    *(uint8_t*)0x7fff001fef97 = t232;
    *(uint8_t*)0x7fff001fef96 = t233;
    *(uint8_t*)0x7fff001fef95 = t234;
    *(uint8_t*)0x7fff001fef94 = t235;
    *(uint8_t*)0x7fff001fef93 = t236;
    *(uint8_t*)0x7fff001fef92 = t237;
    *(uint8_t*)0x7fff001fef91 = t238;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t239;
    *(uint8_t*)0x7fff001fef9e = t240;
    *(uint8_t*)0x7fff001fef9d = t241;
    *(uint8_t*)0x7fff001fef9c = t242;
    *(uint8_t*)0x7fff001fef9b = t243;
    *(uint8_t*)0x7fff001fef9a = t244;
    *(uint8_t*)0x7fff001fef99 = t245;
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
    *(uint8_t*)0x7fff001fefb7 = t246;
    *(uint8_t*)0x7fff001fefb6 = t247;
    *(uint8_t*)0x7fff001fefb5 = t248;
    *(uint8_t*)0x7fff001fefb4 = t249;
    *(uint8_t*)0x7fff001fefb3 = t250;
    *(uint8_t*)0x7fff001fefb2 = t251;
    *(uint8_t*)0x7fff001fefb1 = t252;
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

    // 0x1403d6745: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417a4c6c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417a4c7d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419dddcf: push rbp
    *(uint8_t*)0x7fff001fee37 = t225;
    *(uint8_t*)0x7fff001fee36 = t226;
    *(uint8_t*)0x7fff001fee35 = t227;
    *(uint8_t*)0x7fff001fee34 = t228;
    *(uint8_t*)0x7fff001fee33 = t229;
    *(uint8_t*)0x7fff001fee32 = t230;
    *(uint8_t*)0x7fff001fee31 = t231;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419dddf3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xefa0464964eef71b;

    // 0x1419dddf9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2813;

    // 0x1419dde0d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xefa0464964eef71c;

    // 0x1419dde58: cmp edx, 8
    *(bytes<0>*)<sym> = 0x400;

    // 0x1419dde71: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2895;

    // 0x1419dde79: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xc000;

    // 0x1419dde89: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xd2;
    *(uint8_t*)0x7fff001fedc6 = 0x9f;
    *(uint8_t*)0x7fff001fedc5 = 0xd5;
    *(uint8_t*)0x7fff001fedc4 = 0xb3;
    *(uint8_t*)0x7fff001fedc3 = 0x90;
    *(uint8_t*)0x7fff001fedc2 = 0x8d;
    *(uint8_t*)0x7fff001fedc1 = 0xbc;
    *(uint64_t*)0x7fff001fedc0 = v2983;

    // 0x1419ddeb0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t253;
    *(uint8_t*)0x7fff001fed86 = t254;
    *(uint8_t*)0x7fff001fed85 = t255;
    *(uint8_t*)0x7fff001fed84 = t256;
    *(uint8_t*)0x7fff001fed83 = t257;
    *(uint8_t*)0x7fff001fed82 = t258;
    *(uint8_t*)0x7fff001fed81 = t259;
    *(uint64_t*)0x7fff001fed80 = v3038;

    // 0x1419ddebc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t260;
    *(uint8_t*)0x7fff001fed76 = t261;
    *(uint8_t*)0x7fff001fed75 = t262;
    *(uint8_t*)0x7fff001fed74 = t263;
    *(uint8_t*)0x7fff001fed73 = t264;
    *(uint8_t*)0x7fff001fed72 = t265;
    *(uint8_t*)0x7fff001fed71 = t266;
    *(uint64_t*)0x7fff001fed70 = v3051;

    // 0x1419ddec8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t267;
    *(uint8_t*)0x7fff001fedce = t268;
    *(uint8_t*)0x7fff001fedcd = t269;
    *(uint8_t*)0x7fff001fedcc = t270;
    *(uint8_t*)0x7fff001fedcb = t271;
    *(uint8_t*)0x7fff001fedca = t272;
    *(uint8_t*)0x7fff001fedc9 = t273;
    *(uint64_t*)0x7fff001fedc8 = v3064;

    // 0x1419dded4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t274;
    *(uint8_t*)0x7fff001fedde = t275;
    *(uint8_t*)0x7fff001feddd = t276;
    *(uint8_t*)0x7fff001feddc = t277;
    *(uint8_t*)0x7fff001feddb = t278;
    *(uint8_t*)0x7fff001fedda = t279;
    *(uint8_t*)0x7fff001fedd9 = t280;
    *(uint64_t*)0x7fff001fedd8 = v3077;

    // 0x1419ddee0: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3090;

    // 0x1419ddeec: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3103;

    // 0x1419ddef8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t281;
    *(uint8_t*)0x7fff001fed56 = t282;
    *(uint8_t*)0x7fff001fed55 = t283;
    *(uint8_t*)0x7fff001fed54 = t284;
    *(uint8_t*)0x7fff001fed53 = t285;
    *(uint8_t*)0x7fff001fed52 = t286;
    *(uint8_t*)0x7fff001fed51 = t287;
    *(uint64_t*)0x7fff001fed50 = v3116;

    // 0x1419ddf07: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3129;

    // 0x1419ddf1b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t288;
    *(uint8_t*)0x7fff001fed4e = t289;
    *(uint8_t*)0x7fff001fed4d = t290;
    *(uint8_t*)0x7fff001fed4c = t291;
    *(uint8_t*)0x7fff001fed4b = t292;
    *(uint8_t*)0x7fff001fed4a = t293;
    *(uint8_t*)0x7fff001fed49 = t294;
    *(uint64_t*)0x7fff001fed48 = v3144;

    // 0x1419ddf22: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x18;
    *(uint8_t*)0x7fff001fed7e = 0x80;
    *(uint8_t*)0x7fff001fed7d = 0x13;
    *(uint8_t*)0x7fff001fed7c = 0xcb;
    *(uint8_t*)0x7fff001fed7b = 0x3;
    *(uint8_t*)0x7fff001fed7a = 0xb8;
    *(uint8_t*)0x7fff001fed79 = 0xc1;
    *(uint64_t*)0x7fff001fed78 = v2880;

    // 0x1419ddf29: mov qword ptr [rax + rsi], r9
    *(uint64_t*)0x7fff001fed38 = v2880;

    // 0x1419ddf44: mov word ptr [rdx + rsi], cx
    *(uint16_t*)0x7fff001fed38 = 0x3bcc;

    // 0x1419ddf48: mov qword ptr [rax + rsi], r9
    *(uint64_t*)0x7fff001fed38 = v2880;

    // 0x1419ddf8f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3277;

    // 0x1419ddfb4: mov qword ptr [rdi + rsi], r10
    *(uint64_t*)0x7fff001fed38 = v3285;

    // 0x1419ddfbc: mov qword ptr [rcx + rsi], r15
    *(uint64_t*)0x7fff001fed38 = v2947;

    // 0x1419ddfc4: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v3355;

    // 0x1419ddfd5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v3380;

    // 0x1419de015: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1419de02d: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x800;

    // 0x1419de034: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x400;

    // 0x1419de068: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x7d46c82d6308ad13;

    // 0x1419de06e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3600;

    // 0x1419de07e: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x7d46c82d6308ad14;

    // 0x1419de0af: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3630;

    // 0x1419de0ed: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xb3;
    *(uint8_t*)0x7fff001fed62 = 0x4c;
    *(uint8_t*)0x7fff001fed61 = 0x20;
    *(uint64_t*)0x7fff001fed60 = v3737;

    // 0x1419de0fa: cmp r8d, 4
    *(bytes<0>*)<sym> = 0x334c2052;

    // 0x1419de115: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0xc001;

    // 0x1419de150: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0xdd;
    *(uint8_t*)0x7fff001fedfe = 0xf;
    *(uint8_t*)0x7fff001fedfd = 0x85;
    *(uint8_t*)0x7fff001fedfc = 0x13;
    *(uint8_t*)0x7fff001fedfb = 0xa0;
    *(uint8_t*)0x7fff001fedfa = 0xd2;
    *(uint8_t*)0x7fff001fedf9 = 0xed;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1419de183: cmp r11, r10
    *(bytes<0>*)<sym> = 0x21f1d58fcbc4636e;

    // 0x1419de19b: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3951;

    // 0x1419de1f3: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x4;

    // 0x1419de20c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419de24a: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3884;

    // 0x1419de260: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x4004;

    // 0x1419de266: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffff7a26;

    // 0x1419de278: mov dword ptr [r8 + rsi], eax
    *(uint32_t*)0x7fff001fed38 = 0xaeb5a74;

    // 0x1419de2b5: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4444;

    // 0x1419de2c2: mov ecx, r12d
    *(bytes<0>*)<sym> = t295;

    // 0x1419de2c5: and ecx, esi
    *(bytes<0>*)<sym> = t296;

    // 0x1419de2c7: lea r13d, [r10 + r12]
    *(bytes<0>*)<sym> = t295;

    // 0x1419de2cb: and r13d, esi
    *(bytes<0>*)<sym> = t297;

    // 0x1419de2dc: mov eax, edx
    *(bytes<0>*)<sym> = t298;

    // 0x1419de2de: and eax, esi
    *(bytes<0>*)<sym> = t299;

    // 0x1419de2e2: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419de2eb: add edx, ebx
    *(bytes<0>*)<sym> = t298;

    // 0x1419de2f6: and ecx, esi
    *(bytes<0>*)<sym> = t300;

    // 0x1419de309: mov r8d, r15d
    *(bytes<0>*)<sym> = t301;

    // 0x1419de30c: and r8d, esi
    *(bytes<0>*)<sym> = t302;

    // 0x1419de311: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419de318: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419de337: add r15d, eax
    *(bytes<0>*)<sym> = t301;

    // 0x1419de33a: and esi, r15d
    *(bytes<0>*)<sym> = t303;

    // 0x1419de34a: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4574;

    // 0x1419de359: xor r15d, r9d
    *(bytes<0>*)<sym> = t304;

    // 0x1419de35c: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419de368: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419de378: movzx eax, al
    *(bytes<0>*)<sym> = t305;
    *(bytes<0>*)<sym> = t306;

    // 0x1419de482: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5076;

    // 0x1419de511: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t307;
    *(uint8_t*)0x7fff001fedae = t308;
    *(uint8_t*)0x7fff001fedad = t309;
    *(uint8_t*)0x7fff001fedac = t310;
    *(uint8_t*)0x7fff001fedab = t311;
    *(uint8_t*)0x7fff001fedaa = t312;
    *(uint8_t*)0x7fff001feda9 = t313;
    *(uint64_t*)0x7fff001feda8 = v4814;

    // 0x1419de525: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t314;
    *(uint8_t*)0x7fff001fed96 = t315;
    *(uint8_t*)0x7fff001fed95 = t316;
    *(uint8_t*)0x7fff001fed94 = t317;
    *(uint8_t*)0x7fff001fed93 = t318;
    *(uint8_t*)0x7fff001fed92 = t319;
    *(uint8_t*)0x7fff001fed91 = t320;
    *(uint64_t*)0x7fff001fed90 = v5283;

    // 0x1419de54e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5334;

    // 0x1419de597: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5421;

    // 0x1419de5cd: mov qword ptr [rcx + r14], rsi
    *(uint8_t*)0x7fff001fed3f = t321;
    *(uint8_t*)0x7fff001fed3e = t322;
    *(uint8_t*)0x7fff001fed3d = t323;
    *(uint8_t*)0x7fff001fed3c = t324;
    *(uint8_t*)0x7fff001fed3b = t325;
    *(uint8_t*)0x7fff001fed3a = t326;
    *(uint8_t*)0x7fff001fed39 = t327;
    *(uint64_t*)0x7fff001fed38 = v5275;

    // 0x1419de5e7: cmp r15, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x1419de5ee: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5536;

    // 0x1419de5fa: and ecx, edi
    *(bytes<0>*)<sym> = t329;

    // 0x1419de5ff: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t330;
    *(uint8_t*)0x7fff001fee0e = t331;
    *(uint8_t*)0x7fff001fee0d = t332;
    *(uint8_t*)0x7fff001fee0c = t333;
    *(uint8_t*)0x7fff001fee0b = t334;
    *(uint8_t*)0x7fff001fee0a = t335;
    *(uint8_t*)0x7fff001fee09 = t336;
    *(uint64_t*)0x7fff001fee08 = v5554;

    // 0x1419de6be: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5773;

    // 0x1419de70d: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5856;

    // 0x1419de72b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5147d7fa622222cd;

    // 0x1419de73f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5912;

    // 0x1419de857: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6248;

    // 0x1419de8a3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x300c0f64cf9f7bcb;

    // 0x1419de9ca: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6685;

    // 0x1419dea18: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xafc83e9363c2b706;

    // 0x1419dea8c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t337;
    *(uint8_t*)0x7fff001fee16 = t338;
    *(uint8_t*)0x7fff001fee15 = t339;
    *(uint8_t*)0x7fff001fee14 = t340;
    *(uint8_t*)0x7fff001fee13 = t341;
    *(uint8_t*)0x7fff001fee12 = t342;
    *(uint8_t*)0x7fff001fee11 = t343;
    *(uint64_t*)0x7fff001fee10 = v6948;

    // 0x1419dead5: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419deade: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419debe4: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6459;

    // 0x1419decc9: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xfffff800;

    // 0x1419decd0: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x334c2452;

    // 0x1419decf7: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419ded01: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1419ded0f: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t344;
    *(uint8_t*)0x7fff001fee46 = t345;
    *(uint8_t*)0x7fff001fee45 = t346;
    *(uint8_t*)0x7fff001fee44 = t347;
    *(uint8_t*)0x7fff001fee43 = t348;
    *(uint8_t*)0x7fff001fee42 = t349;
    *(uint8_t*)0x7fff001fee41 = t350;
    *(uint64_t*)0x7fff001fee40 = v7798;

    // 0x1419ded12: mov qword ptr [rbx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
    *(uint64_t*)0x7fff001fee48 = v7309;

    // 0x1419ded16: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t358;
    *(uint8_t*)0x7fff001fee76 = t359;
    *(uint8_t*)0x7fff001fee75 = t360;
    *(uint8_t*)0x7fff001fee74 = t361;
    *(uint8_t*)0x7fff001fee73 = t362;
    *(uint8_t*)0x7fff001fee72 = t363;
    *(uint8_t*)0x7fff001fee71 = t364;
    *(uint64_t*)0x7fff001fee70 = v7430;

    // 0x1419ded1a: mov qword ptr [rbx + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t365;
    *(uint8_t*)0x7fff001feece = t366;
    *(uint8_t*)0x7fff001feecd = t367;
    *(uint8_t*)0x7fff001feecc = t368;
    *(uint8_t*)0x7fff001feecb = t369;
    *(uint8_t*)0x7fff001feeca = t370;
    *(uint8_t*)0x7fff001feec9 = t371;
    *(uint64_t*)0x7fff001feec8 = v7575;

    // 0x1419ded7d: mov qword ptr [rbx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t372;
    *(uint8_t*)0x7fff001fef2e = t373;
    *(uint8_t*)0x7fff001fef2d = t374;
    *(uint8_t*)0x7fff001fef2c = t375;
    *(uint8_t*)0x7fff001fef2b = t376;
    *(uint8_t*)0x7fff001fef2a = t377;
    *(uint8_t*)0x7fff001fef29 = t378;
    *(uint64_t*)0x7fff001fef28 = v7929;

    // 0x1419deda3: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7964;

    // 0x1419dee12: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t379;
    *(uint8_t*)0x7fff001fefb6 = t380;
    *(uint8_t*)0x7fff001fefb5 = t381;
    *(uint8_t*)0x7fff001fefb4 = t382;
    *(uint8_t*)0x7fff001fefb3 = t383;
    *(uint8_t*)0x7fff001fefb2 = t384;
    *(uint8_t*)0x7fff001fefb1 = t385;
    *(uint64_t*)0x7fff001fefb0 = v8090;

    // 0x1419dee3b: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xd0;
    *(uint8_t*)0x7fff001fefde = 0xc7;
    *(uint8_t*)0x7fff001fefdd = 0xa2;
    *(uint8_t*)0x7fff001fefdc = 0xdf;
    *(uint8_t*)0x7fff001fefdb = 0x3f;
    *(uint8_t*)0x7fff001fefda = 0xd3;
    *(uint8_t*)0x7fff001fefd9 = 0xb1;
    *(uint64_t*)0x7fff001fefd8 = v8127;

    // 0x1419dee56: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t386;
    *(uint8_t*)0x7fff001fefe6 = t387;
    *(uint8_t*)0x7fff001fefe5 = t388;
    *(uint8_t*)0x7fff001fefe4 = t389;
    *(uint8_t*)0x7fff001fefe3 = t390;
    *(uint8_t*)0x7fff001fefe2 = t391;
    *(uint8_t*)0x7fff001fefe1 = t392;
    *(uint64_t*)0x7fff001fefe0 = v8156;

    // 0x14040177b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x140401780;

    // 0x140401788: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x14040178c;

    // 0x1632: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

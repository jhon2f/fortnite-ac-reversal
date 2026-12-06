# Devirtualized pseudocode — chain driver_140497036

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140497036` |
| seed | `0x6eb3922dd26ff8cd` |
| insns_emulated | `3627` |
| expected_insns | `745` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8b27e8343ac43322` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 734 |
| raw mem_writes | 6671 |
| stmts after lifting | 1903 |
| constant-only writes before fold | 1139 |
| constant-only writes after fold  | 1139 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 529 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.12 |

## Final register state (meta.final_regs)

```
   rax = 0x28ba8cc821d6a615
   rcx = 0xa26bbe5d015e0a40
   rdx = 0x8b27e8343ac41d50
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8b27e8343ac43324
```

## CSE common sub-expressions

```
    t1 = (v3320 ^ v3318)
    t2 = (v3322 * v3318)
    t3 = (v3333 >> 0x3c)
    t4 = (v3342 >> 0x20)
    t5 = (v3344 >> (zext<64>(extract<7:0>(v3335)) & 0x3f))
    t6 = (v3360 ^ v3358)
    t7 = (v3362 * v3358)
    t8 = (v3373 >> 0x3c)
    t9 = (v3382 >> 0x20)
   t10 = (v3384 >> (zext<64>(extract<7:0>(v3375)) & 0x3f))
   t11 = (v3351 ^ v3329)
   t12 = (v3398 * v3318)
   t13 = (v3391 ^ v3369)
   t14 = (v3409 * v3358)
   t15 = (v3405 ^ v3416)
   t16 = (v3427 ^ v3420)
   t17 = (v3449 ^ v3436)
   t18 = (v3451 * v3436)
   t19 = (v3462 >> 0x3c)
   t20 = (v3471 >> 0x20)
   t21 = (v3473 >> (zext<64>(extract<7:0>(v3464)) & 0x3f))
   t22 = (v3480 ^ v3458)
   t23 = (v3487 * v3436)
   t24 = (v3494 ^ v3416)
   t25 = (v3516 ^ v3498)
   t26 = (v3518 | v3429)
   t27 = concat(extract<63:8>(v3429), ((v3541 == 1) ? 0x1 : 0x0))
   t28 = (v3316 ^ v3545)
   t29 = (v3547 * v3545)
   t30 = (v3558 >> 0x3c)
   t31 = (v3567 >> 0x20)
   t32 = (v3569 >> (zext<64>(extract<7:0>(v3560)) & 0x3f))
   t33 = (v3576 ^ v3554)
   t34 = (v3583 * v3545)
   t35 = concat(extract<63:8>(v3429), 0x0)
   t36 = (v3590 ^ v3416)
   t37 = concat(0x0, ((v3616 == 1) ? 0x1 : 0x0))
   t38 = (v5087 ^ v5095)
   t39 = (v5095 ^ v5115)
   t40 = (v5117 * v5115)
   t41 = (v5128 >> 0x3c)
   t42 = (v5137 >> 0x20)
   t43 = (v5139 >> (zext<64>(extract<7:0>(v5130)) & 0x3f))
   t44 = (v5146 ^ v5124)
   t45 = (v5153 * v5115)
   t46 = (v5160 ^ v3416)
   t47 = (v5187 - v5057)
   t48 = (v5247 + v5197)
   t49 = (v5164 - v5465)
   t50 = (v5506 + v5498)
   t51 = (v5578 - v5580)
   t52 = (v5596 * v5580)
   t53 = (v5598 - v5592)
   t54 = (v5616 - v5580)
   t55 = (v5618 - v5592)
   t56 = (v5634 + v5580)
   t57 = -(v5634)
   t58 = (v5750 * v5752)
   t59 = (v5766 * v5764)
   t60 = (v5768 + v5754)
   t61 = (v5760 * v5748)
   t62 = (v5784 * v5752)
   t63 = (v5752 * v5764)
   t64 = (v5786 + v5794)
   t65 = (v5796 + v5780)
   t66 = (v5790 + v5780)
   t67 = -(v5794)
   t68 = (v5885 * v5869)
   t69 = (v5887 - v5881)
   t70 = (v5990 - v5992)
   t71 = (v6033 - v5992)
   t72 = (v6129 + v5903)
   t73 = -(v5903)
   t74 = (v6243 - v6245)
   t75 = (v6255 + v6245)
   t76 = (v6621 * v6619)
   t77 = (v6627 >> 0x20)
   t78 = (v6636 >> 0x3c)
   t79 = (v6629 >> (zext<64>(extract<7:0>(v6638)) & 0x3f))
   t80 = (v6645 ^ v6623)
   t81 = (v6652 * v6619)
   t82 = (v6659 ^ v6563)
   t83 = concat(extract<63:8>(v6557), 0x0)
   t84 = (v6674 * v6663)
   t85 = (v6680 ^ v6563)
   t86 = (v6682 ^ v6676)
   t87 = (v6696 * v6663)
   t88 = (v6702 - v6698)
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
  t173 = extract<63:56>(v3316)
  t174 = extract<55:48>(v3316)
  t175 = extract<47:40>(v3316)
  t176 = extract<39:32>(v3316)
  t177 = extract<31:24>(v3316)
  t178 = extract<23:16>(v3316)
  t179 = extract<15:8>(v3316)
  t180 = extract<63:56>(v3416)
  t181 = extract<55:48>(v3416)
  t182 = extract<47:40>(v3416)
  t183 = extract<39:32>(v3416)
  t184 = extract<31:24>(v3416)
  t185 = extract<23:16>(v3416)
  t186 = extract<15:8>(v3416)
  t187 = (v3601 - v3608)
  t188 = extract<63:56>(v4067)
  t189 = extract<55:48>(v4067)
  t190 = extract<47:40>(v4067)
  t191 = extract<39:32>(v4067)
  t192 = extract<31:24>(v4067)
  t193 = extract<23:16>(v4067)
  t194 = extract<15:8>(v4067)
  t195 = extract<63:56>(v4095)
  t196 = extract<55:48>(v4095)
  t197 = extract<47:40>(v4095)
  t198 = extract<39:32>(v4095)
  t199 = extract<31:24>(v4095)
  t200 = extract<23:16>(v4095)
  t201 = extract<15:8>(v4095)
  t202 = extract<63:56>(v4108)
  t203 = extract<55:48>(v4108)
  t204 = extract<47:40>(v4108)
  t205 = extract<39:32>(v4108)
  t206 = extract<31:24>(v4108)
  t207 = extract<23:16>(v4108)
  t208 = extract<15:8>(v4108)
  t209 = extract<63:56>(v4121)
  t210 = extract<55:48>(v4121)
  t211 = extract<47:40>(v4121)
  t212 = extract<39:32>(v4121)
  t213 = extract<31:24>(v4121)
  t214 = extract<23:16>(v4121)
  t215 = extract<15:8>(v4121)
  t216 = extract<63:56>(v4134)
  t217 = extract<55:48>(v4134)
  t218 = extract<47:40>(v4134)
  t219 = extract<39:32>(v4134)
  t220 = extract<31:24>(v4134)
  t221 = extract<23:16>(v4134)
  t222 = extract<15:8>(v4134)
  t223 = extract<63:56>(v4160)
  t224 = extract<55:48>(v4160)
  t225 = extract<47:40>(v4160)
  t226 = extract<39:32>(v4160)
  t227 = extract<31:24>(v4160)
  t228 = extract<23:16>(v4160)
  t229 = extract<15:8>(v4160)
  t230 = extract<63:56>(v4173)
  t231 = extract<55:48>(v4173)
  t232 = extract<47:40>(v4173)
  t233 = extract<39:32>(v4173)
  t234 = extract<31:24>(v4173)
  t235 = extract<23:16>(v4173)
  t236 = extract<15:8>(v4173)
  t237 = extract<63:56>(v5097)
  t238 = extract<55:48>(v5097)
  t239 = extract<47:40>(v5097)
  t240 = extract<39:32>(v5097)
  t241 = extract<31:24>(v5097)
  t242 = extract<23:16>(v5097)
  t243 = extract<15:8>(v5097)
  t244 = extract<63:56>(v5714)
  t245 = extract<55:48>(v5714)
  t246 = extract<47:40>(v5714)
  t247 = extract<39:32>(v5714)
  t248 = extract<31:24>(v5714)
  t249 = extract<23:16>(v5714)
  t250 = extract<15:8>(v5714)
  t251 = extract<63:56>(v5846)
  t252 = extract<55:48>(v5846)
  t253 = extract<47:40>(v5846)
  t254 = extract<39:32>(v5846)
  t255 = extract<31:24>(v5846)
  t256 = extract<23:16>(v5846)
  t257 = extract<15:8>(v5846)
  t258 = extract<63:56>(v5994)
  t259 = extract<55:48>(v5994)
  t260 = extract<47:40>(v5994)
  t261 = extract<39:32>(v5994)
  t262 = extract<31:24>(v5994)
  t263 = extract<23:16>(v5994)
  t264 = extract<15:8>(v5994)
  t265 = extract<63:56>(v6151)
  t266 = extract<55:48>(v6151)
  t267 = extract<47:40>(v6151)
  t268 = extract<39:32>(v6151)
  t269 = extract<31:24>(v6151)
  t270 = extract<23:16>(v6151)
  t271 = extract<15:8>(v6151)
  t272 = extract<63:56>(v6259)
  t273 = extract<55:48>(v6259)
  t274 = extract<47:40>(v6259)
  t275 = extract<39:32>(v6259)
  t276 = extract<31:24>(v6259)
  t277 = extract<23:16>(v6259)
  t278 = extract<15:8>(v6259)
  t279 = extract<63:56>(v6278)
  t280 = extract<55:48>(v6278)
  t281 = extract<47:40>(v6278)
  t282 = extract<39:32>(v6278)
  t283 = extract<31:24>(v6278)
  t284 = extract<23:16>(v6278)
  t285 = extract<15:8>(v6278)
  t286 = extract<63:56>(v6331)
  t287 = extract<55:48>(v6331)
  t288 = extract<47:40>(v6331)
  t289 = extract<39:32>(v6331)
  t290 = extract<31:24>(v6331)
  t291 = extract<23:16>(v6331)
  t292 = extract<15:8>(v6331)
  t293 = extract<63:56>(v6527)
  t294 = extract<55:48>(v6527)
  t295 = extract<47:40>(v6527)
  t296 = extract<39:32>(v6527)
  t297 = extract<31:24>(v6527)
  t298 = extract<23:16>(v6527)
  t299 = extract<15:8>(v6527)
  t300 = extract<63:56>(v6557)
  t301 = extract<55:48>(v6557)
  t302 = extract<47:40>(v6557)
  t303 = extract<39:32>(v6557)
  t304 = extract<31:24>(v6557)
  t305 = extract<23:16>(v6557)
  t306 = extract<15:8>(v6557)
  t307 = extract<7:0>(v6698)
  t308 = (0x2 * extract<7:0>(v6698))
  t309 = (0x3 * extract<7:0>(v6698))
  t310 = (0x4 * extract<7:0>(v6698))
  t311 = (0x5 * extract<7:0>(v6698))
  t312 = (0x6 * extract<7:0>(v6698))
  t313 = (0x7 * extract<7:0>(v6698))
  t314 = (0x8 * extract<7:0>(v6698))
  t315 = (0x9 * extract<7:0>(v6698))
  t316 = (0xa * extract<7:0>(v6698))
  t317 = (0xb * extract<7:0>(v6698))
  t318 = (0xc * extract<7:0>(v6698))
  t319 = (0xd * extract<7:0>(v6698))
  t320 = (0xe * extract<7:0>(v6698))
  t321 = (0xf * extract<7:0>(v6698))
  t322 = (0x10 * extract<7:0>(v6698))
  t323 = (0x11 * extract<7:0>(v6698))
  t324 = (0x12 * extract<7:0>(v6698))
  t325 = (0x13 * extract<7:0>(v6698))
  t326 = (0x14 * extract<7:0>(v6698))
  t327 = (0x15 * extract<7:0>(v6698))
  t328 = (0x16 * extract<7:0>(v6698))
  t329 = (0x17 * extract<7:0>(v6698))
  t330 = (0x18 * extract<7:0>(v6698))
  t331 = (0x19 * extract<7:0>(v6698))
  t332 = (0x1a * extract<7:0>(v6698))
  t333 = (0x1b * extract<7:0>(v6698))
  t334 = (0x1c * extract<7:0>(v6698))
  t335 = (0x1d * extract<7:0>(v6698))
  t336 = (0x1e * extract<7:0>(v6698))
  t337 = (0x1f * extract<7:0>(v6698))
  t338 = (0x20 * extract<7:0>(v6698))
  t339 = (0x21 * extract<7:0>(v6698))
  t340 = (0x22 * extract<7:0>(v6698))
  t341 = (0x23 * extract<7:0>(v6698))
  t342 = (0x24 * extract<7:0>(v6698))
  t343 = (0x25 * extract<7:0>(v6698))
  t344 = (0x26 * extract<7:0>(v6698))
  t345 = (0x27 * extract<7:0>(v6698))
  t346 = (0x28 * extract<7:0>(v6698))
  t347 = (0x29 * extract<7:0>(v6698))
  t348 = (0x2a * extract<7:0>(v6698))
  t349 = (0x2b * extract<7:0>(v6698))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140051c36: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419d37e4: mov rbp, rsp
    rbp = v2783;

    // 0x1419d37ee: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1419d37fa: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1419d3802: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1419d3886: mov rsi, r13
    rsi = v2818;

    // 0x1419d3889: xor rsi, r8
    rsi = v2948;

    // 0x1419d3890: mov rcx, rsi
    rcx = v2959;

    // 0x1419d3897: mov rdi, rsi
    rdi = v2959;

    // 0x1419d38ae: mov r10, r13
    r10 = v2818;

    // 0x1419d38b1: xor r10, r9
    r10 = v2995;

    // 0x1419d38b8: mov rcx, r10
    rcx = v3006;

    // 0x1419d38bf: mov rax, r10
    rax = v3006;

    // 0x1419d38d7: mov rsi, rax
    rsi = v3046;

    // 0x1419d38fe: mov r8, r13
    r8 = v2818;

    // 0x1419d3901: xor r8, rdi
    r8 = v3099;

    // 0x1419d3908: mov rcx, r8
    rcx = v3110;

    // 0x1419d390f: mov r9, r8
    r9 = v3110;

    // 0x1419d3951: mov r8, r13
    r8 = v2818;

    // 0x1419d3954: xor r8, rdi
    r8 = v3208;

    // 0x1419d395b: mov rcx, r8
    rcx = v3219;

    // 0x1419d3962: mov r9, r8
    r9 = v3219;

    // 0x1419d3997: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1419d39a9: mov r9, rax
    r9 = v3316;

    // 0x1419d39ac: xor r9, r8
    r9 = t1;

    // 0x1419d39af: imul r9, r8
    r9 = t2;

    // 0x1419d39b3: mov rcx, r9
    rcx = v3329;

    // 0x1419d39b6: shr rcx, 0x3c
    rcx = t3;

    // 0x1419d39ba: mov rdi, r9
    rdi = v3329;

    // 0x1419d39bd: shr rdi, 0x20
    rdi = t4;

    // 0x1419d39c1: shr rdi, cl
    rdi = t5;

    // 0x1419d39ce: mov r11, rax
    r11 = v3316;

    // 0x1419d39d1: xor r11, r10
    r11 = t6;

    // 0x1419d39d4: imul r11, r10
    r11 = t7;

    // 0x1419d39d8: mov rcx, r11
    rcx = v3369;

    // 0x1419d39db: shr rcx, 0x3c
    rcx = t8;

    // 0x1419d39df: mov r14, r11
    r14 = v3369;

    // 0x1419d39e2: shr r14, 0x20
    r14 = t9;

    // 0x1419d39e6: shr r14, cl
    r14 = t10;

    // 0x1419d39e9: xor rdi, r9
    rdi = t11;

    // 0x1419d39ec: imul rdi, r8
    rdi = t12;

    // 0x1419d39f0: xor r14, r11
    r14 = t13;

    // 0x1419d39f3: imul r14, r10
    r14 = t14;

    // 0x1419d39f7: xor rdi, r14
    rdi = t15;

    // 0x1419d3a04: xor r8, rdi
    r8 = t16;

    // 0x1419d3a15: mov r9, rax
    r9 = v3316;

    // 0x1419d3a18: xor r9, rdi
    r9 = t17;

    // 0x1419d3a1b: imul r9, rdi
    r9 = t18;

    // 0x1419d3a1f: mov rcx, r9
    rcx = v3458;

    // 0x1419d3a22: shr rcx, 0x3c
    rcx = t19;

    // 0x1419d3a26: mov r10, r9
    r10 = v3458;

    // 0x1419d3a29: shr r10, 0x20
    r10 = t20;

    // 0x1419d3a2d: shr r10, cl
    r10 = t21;

    // 0x1419d3a30: xor r10, r9
    r10 = t22;

    // 0x1419d3a33: imul r10, rdi
    r10 = t23;

    // 0x1419d3a37: xor r10, r14
    r10 = t24;

    // 0x1419d3a4b: xor rcx, r10
    rcx = t25;

    // 0x1419d3a57: or rcx, r8
    rcx = t26;

    // 0x1419d3a5a: sete r8b
    r8 = t27;

    // 0x1419d3a68: xor rax, r9
    rax = t28;

    // 0x1419d3a6b: imul rax, r9
    rax = t29;

    // 0x1419d3a6f: mov rcx, rax
    rcx = v3554;

    // 0x1419d3a72: shr rcx, 0x3c
    rcx = t30;

    // 0x1419d3a76: mov r11, rax
    r11 = v3554;

    // 0x1419d3a79: shr r11, 0x20
    r11 = t31;

    // 0x1419d3a7d: shr r11, cl
    r11 = t32;

    // 0x1419d3a80: xor r11, rax
    r11 = t33;

    // 0x1419d3a83: imul r11, r9
    r11 = t34;

    // 0x1419d3a87: and r8b, sil
    r8 = t35;

    // 0x1419d3a8a: xor r11, r14
    r11 = t36;

    // 0x1419d3aa0: sete r9b
    r9 = t37;

    // 0x1419d3aab: mov rax, r9
    rax = v3624;

    // 0x1419d3abf: mov r9, r13
    r9 = v2818;

    // 0x1419d3ac2: xor r9, r8
    r9 = v3644;

    // 0x1419d3ac9: mov rcx, r9
    rcx = v3655;

    // 0x1419d3ad0: mov r11, r9
    r11 = v3655;

    // 0x1419d3ae4: mov r14, r13
    r14 = v2818;

    // 0x1419d3ae7: xor r14, r10
    r14 = v3684;

    // 0x1419d3aee: mov rcx, r14
    rcx = v3695;

    // 0x1419d3af9: mov r12, r14
    r12 = v3695;

    // 0x1419d3b2b: mov r10, r13
    r10 = v2818;

    // 0x1419d3b2e: xor r10, r8
    r10 = v3773;

    // 0x1419d3b35: mov rcx, r10
    rcx = v3784;

    // 0x1419d3b3c: mov r14, r10
    r14 = v3784;

    // 0x1419d3b60: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2839;

    // 0x1419d3b7b: mov r14, r13
    r14 = v2818;

    // 0x1419d3b7e: xor r14, r10
    r14 = v3860;

    // 0x1419d3b85: mov rcx, r14
    rcx = v3871;

    // 0x1419d3b8c: mov r12, r14
    r12 = v3871;

    // 0x1419d3bd0: mov rdi, rcx
    rdi = v3959;

    // 0x1419d3bd3: mov r9, qword ptr [rbp - 0x70]
    r9 = v2935;

    // 0x1419d3bd7: or rdi, r9
    rdi = v3974;

    // 0x1419d3bec: or rcx, qword ptr [rbp - 0x18]
    rcx = v3303;

    // 0x1419d3bf4: or rcx, qword ptr [rbp - 0x20]
    rcx = v4014;

    // 0x1419d3bf8: or rcx, r10
    rcx = v4021;

    // 0x1419d3bfb: or rdi, rax
    rdi = v3631;

    // 0x1419d3bfe: or rdi, rcx
    rdi = v4028;

    // 0x1419d3c0b: imul rcx, rdi
    rcx = v4049;

    // 0x1419d3c1c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x1419d3c20: imul rdi, qword ptr [rcx + 0x158]
    rdi = v2059;

    // 0x1419d3c2f: mov rdi, qword ptr [rcx]
    rdi = v2710;

    // 0x1419d3c39: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1419d3c44: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x1419d3c4f: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x1419d3c5a: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x1419d3c65: mov r12, qword ptr [rcx + 0xc0]
    r12 = v2390;

    // 0x1419d3c73: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x1419d3c7e: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x1419d3c89: mov r8, qword ptr [rcx + 0x198]
    r8 = v2729;

    // 0x1419d3ca8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2805;

    // 0x1419d3cac: mov rdx, rdi
    rdx = v4219;

    // 0x1419d3cfb: mov r10, rdi
    r10 = v4219;

    // 0x1419d3d3f: sub rdx, rdi
    rdx = v4382;

    // 0x1419d3d52: add rcx, rdi
    rcx = v4408;

    // 0x1419d3d59: add rcx, r8
    rcx = v4416;

    // 0x1419d3d66: mov r9, rbx
    r9 = v2820;

    // 0x1419d3d9d: add rdi, r8
    rdi = v4488;

    // 0x1419d3db8: mov r8, r13
    r8 = v2818;

    // 0x1419d3dbb: xor r8, rdi
    r8 = v4517;

    // 0x1419d3dc2: mov rcx, r8
    rcx = v4528;

    // 0x1419d3dc9: mov rdx, r8
    rdx = v4528;

    // 0x1419d3de0: mov r14, r13
    r14 = v2818;

    // 0x1419d3de3: xor r14, rbx
    r14 = v4564;

    // 0x1419d3dea: mov rcx, r14
    rcx = v4575;

    // 0x1419d3df1: mov r8, r14
    r8 = v4575;

    // 0x1419d3e13: mov r14, r13
    r14 = v2818;

    // 0x1419d3e16: xor r14, rbx
    r14 = v4626;

    // 0x1419d3e1d: mov rcx, r14
    rcx = v4637;

    // 0x1419d3e24: mov r12, r14
    r12 = v4637;

    // 0x1419d3e5c: mov r14, r13
    r14 = v2818;

    // 0x1419d3e5f: xor r14, rbx
    r14 = v4703;

    // 0x1419d3e66: mov rcx, r14
    rcx = v4714;

    // 0x1419d3e6d: mov r12, r14
    r12 = v4714;

    // 0x1419d3ea0: mov r14, r13
    r14 = v2818;

    // 0x1419d3ea3: xor r14, r8
    r14 = v4786;

    // 0x1419d3eaa: mov rcx, r14
    rcx = v4797;

    // 0x1419d3eb1: mov r12, r14
    r12 = v4797;

    // 0x1419d3ef0: sub rdi, rdx
    rdi = v4894;

    // 0x1419d3efa: imul rdi, rcx
    rdi = v4904;

    // 0x1419d3efe: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3177;

    // 0x1419d3f11: mov r10, qword ptr [rbp - 0x40]
    r10 = v3290;

    // 0x1419d3f26: mov r8, r13
    r8 = v2818;

    // 0x1419d3f29: xor r8, rax
    r8 = v4956;

    // 0x1419d3f30: mov rcx, r8
    rcx = v4967;

    // 0x1419d3f37: mov rsi, r8
    rsi = v4967;

    // 0x1419d3f53: add rdi, rdx
    rdi = v4912;

    // 0x1419d3f56: mov rax, rsi
    rax = v5007;

    // 0x1419d3f6d: add rsi, rdi
    rsi = v5025;

    // 0x1419d3f91: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3316;

    // 0x1419d3f95: xor rcx, rdx
    rcx = t38;

    // 0x1419d3fa6: xor rdx, rdi
    rdx = t39;

    // 0x1419d3fa9: imul rdx, rdi
    rdx = t40;

    // 0x1419d3fad: mov rcx, rdx
    rcx = v5124;

    // 0x1419d3fb0: shr rcx, 0x3c
    rcx = t41;

    // 0x1419d3fb4: mov rax, rdx
    rax = v5124;

    // 0x1419d3fb7: shr rax, 0x20
    rax = t42;

    // 0x1419d3fbb: shr rax, cl
    rax = t43;

    // 0x1419d3fbe: xor rax, rdx
    rax = t44;

    // 0x1419d3fc1: imul rax, rdi
    rax = t45;

    // 0x1419d3fc5: xor rax, qword ptr [rbp - 0xe0]
    rax = t46;

    // 0x1419d3fd9: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3959;

    // 0x1419d3fe4: mov rdi, rax
    rdi = v5164;

    // 0x1419d3fe7: sub rdi, rsi
    rdi = t47;

    // 0x1419d3fea: sub rdi, rdx
    rdi = v5189;

    // 0x1419d3ff7: mov r12, r13
    r12 = v2818;

    // 0x1419d3ffa: mov r14, r13
    r14 = v2818;

    // 0x1419d3ffd: xor r14, r8
    r14 = v5205;

    // 0x1419d4004: mov rcx, r14
    rcx = v5218;

    // 0x1419d400b: mov r15, r14
    r15 = v5218;

    // 0x1419d401f: add rcx, rdi
    rcx = t48;

    // 0x1419d402c: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3624;

    // 0x1419d403b: add rdi, rsi
    rdi = v5057;

    // 0x1419d4041: sub r15, rdx
    r15 = v5291;

    // 0x1419d4044: sub r15, rcx
    r15 = v5299;

    // 0x1419d4054: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3994;

    // 0x1419d405f: sub r15, rcx
    r15 = v5307;

    // 0x1419d4076: add rdi, rcx
    rdi = v5349;

    // 0x1419d4086: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3941;

    // 0x1419d408e: add r13, rdx
    r13 = v5367;

    // 0x1419d4095: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3086;

    // 0x1419d409d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3976;

    // 0x1419d40a4: or r14, qword ptr [rbp - 0x20]
    r14 = v3195;

    // 0x1419d40b8: sub rcx, r12
    rcx = v5427;

    // 0x1419d40d6: mov rdx, qword ptr [rbp - 8]
    rdx = v5007;

    // 0x1419d40e5: sub rax, rdx
    rax = t49;

    // 0x1419d40e8: sub rax, rdi
    rax = v5490;

    // 0x1419d40f5: add rdx, rax
    rdx = t50;

    // 0x1419d40f8: or r14, r8
    r14 = v5418;

    // 0x1419d410d: sub rdi, r15
    rdi = v5529;

    // 0x1419d4120: or r8, r10
    r8 = v5181;

    // 0x1419d4123: mov rax, qword ptr [rbp - 0x80]
    rax = v4160;

    // 0x1419d4127: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4095;

    // 0x1419d412e: sub rax, rsi
    rax = t51;

    // 0x1419d4131: mov r10, qword ptr [rbp - 0x30]
    r10 = v4876;

    // 0x1419d4135: imul rax, r10
    rax = v5582;

    // 0x1419d4143: imul rdx, rsi
    rdx = t52;

    // 0x1419d4147: sub rdx, rax
    rdx = t53;

    // 0x1419d414a: mov r12, qword ptr [rbp - 0x40]
    r12 = v4938;

    // 0x1419d4152: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2871;

    // 0x1419d4159: sub rcx, rsi
    rcx = t54;

    // 0x1419d415c: sub rcx, rax
    rcx = t55;

    // 0x1419d415f: add rax, rdx
    rax = v5592;

    // 0x1419d4162: sub rcx, rdx
    rcx = v5626;

    // 0x1419d4165: lea rdx, [rax + rsi]
    rdx = t56;

    // 0x1419d4169: neg rax
    rax = t57;

    // 0x1419d416c: mov rsi, rax
    rsi = v5652;

    // 0x1419d4173: add rdx, rsi
    rdx = v5650;

    // 0x1419d4176: sub rcx, rsi
    rcx = v5642;

    // 0x1419d4179: sub rax, rsi
    rax = v5652;

    // 0x1419d4180: add rdx, rcx
    rdx = v5666;

    // 0x1419d4183: sub rax, rcx
    rax = v5682;

    // 0x1419d418a: add rax, rdx
    rax = v5694;

    // 0x1419d418d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x1419d4198: mov r13, rcx
    r13 = v5722;

    // 0x1419d41a9: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4108;

    // 0x1419d41b0: imul rdx, r9
    rdx = t58;

    // 0x1419d41b4: mov rcx, r14
    rcx = v5516;

    // 0x1419d41b7: imul rcx, r9
    rcx = v5752;

    // 0x1419d41c5: mov r14, rcx
    r14 = v5760;

    // 0x1419d41c8: imul r14, rsi
    r14 = t59;

    // 0x1419d41cc: add r14, rdx
    r14 = t60;

    // 0x1419d41cf: imul rcx, rax
    rcx = t61;

    // 0x1419d41d7: imul rax, r9
    rax = t62;

    // 0x1419d41db: imul r9, rsi
    r9 = t63;

    // 0x1419d41df: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4134;

    // 0x1419d41e3: add rax, rsi
    rax = t64;

    // 0x1419d41e6: add rax, rcx
    rax = t65;

    // 0x1419d41e9: add r9, rcx
    r9 = t66;

    // 0x1419d41f0: mov rcx, r11
    rcx = v5325;

    // 0x1419d41f3: add r14, rax
    r14 = v5772;

    // 0x1419d41f6: sub r9, rax
    r9 = v5812;

    // 0x1419d41fd: add r9, r14
    r9 = v5826;

    // 0x1419d4204: mov r11, qword ptr [rbp - 0x60]
    r11 = v5207;

    // 0x1419d420b: mov r9, rsi
    r9 = v5794;

    // 0x1419d420e: sub rdx, rsi
    rdx = t67;

    // 0x1419d4211: mov rsi, r10
    rsi = v5590;

    // 0x1419d4214: imul rdx, r10
    rdx = v5871;

    // 0x1419d4222: imul rax, r9
    rax = t68;

    // 0x1419d4226: sub rax, rdx
    rax = t69;

    // 0x1419d422d: add rax, rdx
    rax = v5881;

    // 0x1419d4230: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4438;

    // 0x1419d4241: or r10, qword ptr [rbp - 0x70]
    r10 = v2935;

    // 0x1419d424f: mov rdx, rsi
    rdx = v5879;

    // 0x1419d4252: imul r9, rsi
    r9 = v5931;

    // 0x1419d4256: mov r14, rsi
    r14 = v5879;

    // 0x1419d4263: imul rdx, rsi
    rdx = v5941;

    // 0x1419d4267: mov rsi, rdx
    rsi = v5943;

    // 0x1419d426a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4268;

    // 0x1419d426e: sub rdx, r11
    rdx = v5949;

    // 0x1419d4271: sub rdx, r15
    rdx = v5951;

    // 0x1419d4274: sub rdx, rdi
    rdx = v5959;

    // 0x1419d427f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4173;

    // 0x1419d4283: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5097;

    // 0x1419d4287: sub rdx, rbx
    rdx = t70;

    // 0x1419d428e: mov r15, r12
    r15 = v5610;

    // 0x1419d4291: or r10, r12
    r10 = v5610;

    // 0x1419d4294: or r10, r8
    r10 = v5571;

    // 0x1419d429b: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4121;

    // 0x1419d42a2: sub r12, rbx
    r12 = t71;

    // 0x1419d42a5: sub r12, r10
    r12 = v6035;

    // 0x1419d42bd: sub rsi, r11
    rsi = v5947;

    // 0x1419d42d1: sub rsi, r13
    rsi = v6069;

    // 0x1419d42e5: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3941;

    // 0x1419d42e9: or rcx, rbx
    rcx = v6113;

    // 0x1419d42ec: or rcx, r8
    rcx = v5571;

    // 0x1419d42ef: mov r8, qword ptr [rbp - 0x78]
    r8 = v4134;

    // 0x1419d42f3: add r8, rax
    r8 = t72;

    // 0x1419d42f6: neg rax
    rax = t73;

    // 0x1419d42fd: add rax, r8
    rax = v6131;

    // 0x1419d4300: mov r8, qword ptr [rbp - 0x48]
    r8 = v2673;

    // 0x1419d430b: add rdi, qword ptr [rbp - 0x18]
    rdi = v5523;

    // 0x1419d430f: add rdi, qword ptr [rbp - 0x50]
    rdi = v5975;

    // 0x1419d4313: mov rax, qword ptr [rbp - 0x60]
    rax = v5207;

    // 0x1419d4317: add rax, rdi
    rax = v6180;

    // 0x1419d4321: add rdi, rax
    rdi = v6190;

    // 0x1419d432b: or r14, r15
    r14 = v5939;

    // 0x1419d432e: or r14, rcx
    r14 = v6229;

    // 0x1419d4331: mov rax, qword ptr [rbp - 0x80]
    rax = v4160;

    // 0x1419d4335: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4186;

    // 0x1419d433c: sub rax, rcx
    rax = t74;

    // 0x1419d433f: imul r14, rax
    r14 = v6247;

    // 0x1419d4343: add r14, rcx
    r14 = t75;

    // 0x1419d434d: mov rax, qword ptr [rbp - 0x100]
    rax = v4067;

    // 0x1419d435b: mov rax, qword ptr [rbp - 0x10]
    rax = v5097;

    // 0x1419d435f: add rax, r10
    rax = v6291;

    // 0x1419d4362: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5994;

    // 0x1419d4366: sub rcx, r10
    rcx = v6301;

    // 0x1419d4369: add rax, r12
    rax = v6293;

    // 0x1419d436c: sub rcx, r12
    rcx = v6303;

    // 0x1419d4373: add rcx, rax
    rcx = v6311;

    // 0x1419d437d: mov rax, qword ptr [rbp - 8]
    rax = v5007;

    // 0x1419d4388: add rax, qword ptr [rbp - 0x28]
    rax = v6352;

    // 0x1419d438c: mov rcx, rax
    rcx = v6360;

    // 0x1419d439c: add rax, qword ptr [rbp - 0x20]
    rax = v6372;

    // 0x1419d43a7: mov r12, r8
    r12 = v6159;

    // 0x1419d43aa: sub rsi, rdx
    rsi = v6091;

    // 0x1419d43c5: add r9, r11
    r9 = v6423;

    // 0x1419d43c8: add r9, r13
    r9 = v6431;

    // 0x1419d43cb: add r9, rdx
    r9 = v6439;

    // 0x1419d43ce: add r9, rax
    r9 = v6447;

    // 0x1419d43e9: pop rbp
    rbp = v2057;

    // 0x140487556: mov rsp, r12
    rsp = v6399;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5714;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5846;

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
    rsi = v6151;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6210;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6259;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6278;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6331;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v6507;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v6563;

    // 0x14000fc5a: imul r9, r8
    r9 = t76;

    // 0x14000fc5e: mov r10, r9
    r10 = v6623;

    // 0x14000fc61: shr r10, 0x20
    r10 = t77;

    // 0x14000fc65: mov rcx, r9
    rcx = v6623;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t78;

    // 0x14000fc6c: shr r10, cl
    r10 = t79;

    // 0x14000fc6f: xor r10, r9
    r10 = t80;

    // 0x14000fc72: imul r10, r8
    r10 = t81;

    // 0x14000fc76: xor r10, rdx
    r10 = t82;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t83;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t84;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t85;

    // 0x14000fca0: xor rcx, rax
    rcx = t86;

    // 0x14000fcad: imul rax, r10
    rax = t87;

    // 0x14000fcb8: sub rdx, rax
    rdx = t88;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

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

    // 0x14049704d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140051c47: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140051c55: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140051c6a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x35;
    *(uint8_t*)0x7fff001fefe6 = 0x3a;
    *(uint8_t*)0x7fff001fefe5 = 0x7b;
    *(uint8_t*)0x7fff001fefe4 = 0x42;
    *(uint8_t*)0x7fff001fefe3 = 0xfd;
    *(uint8_t*)0x7fff001fefe2 = 0xfe;
    *(uint8_t*)0x7fff001fefe1 = 0x1d;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1419d37e3: push rbp
    *(uint8_t*)0x7fff001fee37 = t145;
    *(uint8_t*)0x7fff001fee36 = t146;
    *(uint8_t*)0x7fff001fee35 = t147;
    *(uint8_t*)0x7fff001fee34 = t148;
    *(uint8_t*)0x7fff001fee33 = t149;
    *(uint8_t*)0x7fff001fee32 = t150;
    *(uint8_t*)0x7fff001fee31 = t151;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419d37f6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1419d3816: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9d459118ba592ca6;

    // 0x1419d381c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2839;

    // 0x1419d3840: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x89;
    *(uint8_t*)0x7fff001fed2e = 0x63;
    *(uint8_t*)0x7fff001fed2d = 0xe6;
    *(uint8_t*)0x7fff001fed2c = 0x31;
    *(uint8_t*)0x7fff001fed2b = 0xa1;
    *(uint8_t*)0x7fff001fed2a = 0x10;
    *(uint8_t*)0x7fff001fed29 = 0x63;
    *(uint64_t*)0x7fff001fed28 = v2871;

    // 0x1419d385f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf5df2c381ee23972;

    // 0x1419d3872: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x170bf67c338e10bd;

    // 0x1419d3878: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2935;

    // 0x1419d38e9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3068;

    // 0x1419d38f0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3086;

    // 0x1419d3923: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x13;
    *(uint8_t*)0x7fff001fed96 = 0xc4;
    *(uint8_t*)0x7fff001fed95 = 0xb6;
    *(uint8_t*)0x7fff001fed94 = 0xac;
    *(uint8_t*)0x7fff001fed93 = 0x84;
    *(uint8_t*)0x7fff001fed92 = 0x6e;
    *(uint8_t*)0x7fff001fed91 = 0x86;
    *(uint64_t*)0x7fff001fed90 = v3057;

    // 0x1419d3939: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xe9;
    *(uint8_t*)0x7fff001fed8e = 0x1d;
    *(uint8_t*)0x7fff001fed8d = 0xb9;
    *(uint8_t*)0x7fff001fed8c = 0x7c;
    *(uint8_t*)0x7fff001fed8b = 0xe5;
    *(uint8_t*)0x7fff001fed8a = 0x8d;
    *(uint8_t*)0x7fff001fed89 = 0xac;
    *(uint64_t*)0x7fff001fed88 = v3177;

    // 0x1419d3943: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3195;

    // 0x1419d3985: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7964bc1bc6bbd0e4;

    // 0x1419d398b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3290;

    // 0x1419d3993: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3303;

    // 0x1419d3a11: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t173;
    *(uint8_t*)0x7fff001fedfe = t174;
    *(uint8_t*)0x7fff001fedfd = t175;
    *(uint8_t*)0x7fff001fedfc = t176;
    *(uint8_t*)0x7fff001fedfb = t177;
    *(uint8_t*)0x7fff001fedfa = t178;
    *(uint8_t*)0x7fff001fedf9 = t179;
    *(uint64_t*)0x7fff001fedf8 = v3316;

    // 0x1419d3a3a: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t180;
    *(uint8_t*)0x7fff001fed56 = t181;
    *(uint8_t*)0x7fff001fed55 = t182;
    *(uint8_t*)0x7fff001fed54 = t183;
    *(uint8_t*)0x7fff001fed53 = t184;
    *(uint8_t*)0x7fff001fed52 = t185;
    *(uint8_t*)0x7fff001fed51 = t186;
    *(uint64_t*)0x7fff001fed50 = v3416;

    // 0x1419d3a97: cmp r11, rcx
    *(bytes<0>*)<sym> = t187;

    // 0x1419d3aae: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3624;

    // 0x1419d3af5: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1419d3bad: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfa6d834e02bafe37;

    // 0x1419d3bc1: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3941;

    // 0x1419d3bc9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3959;

    // 0x1419d3bda: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3976;

    // 0x1419d3be5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3994;

    // 0x1419d3c28: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t188;
    *(uint8_t*)0x7fff001fed36 = t189;
    *(uint8_t*)0x7fff001fed35 = t190;
    *(uint8_t*)0x7fff001fed34 = t191;
    *(uint8_t*)0x7fff001fed33 = t192;
    *(uint8_t*)0x7fff001fed32 = t193;
    *(uint8_t*)0x7fff001fed31 = t194;
    *(uint64_t*)0x7fff001fed30 = v4067;

    // 0x1419d3c32: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xbb;
    *(uint8_t*)0x7fff001fedae = 0xe5;
    *(uint8_t*)0x7fff001fedad = 0x9;
    *(uint8_t*)0x7fff001fedac = 0x2c;
    *(uint8_t*)0x7fff001fedab = 0xf4;
    *(uint8_t*)0x7fff001fedaa = 0xec;
    *(uint8_t*)0x7fff001feda9 = 0xbb;
    *(uint64_t*)0x7fff001feda8 = v4082;

    // 0x1419d3c3d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t195;
    *(uint8_t*)0x7fff001fed5e = t196;
    *(uint8_t*)0x7fff001fed5d = t197;
    *(uint8_t*)0x7fff001fed5c = t198;
    *(uint8_t*)0x7fff001fed5b = t199;
    *(uint8_t*)0x7fff001fed5a = t200;
    *(uint8_t*)0x7fff001fed59 = t201;
    *(uint64_t*)0x7fff001fed58 = v4095;

    // 0x1419d3c48: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t202;
    *(uint8_t*)0x7fff001fed86 = t203;
    *(uint8_t*)0x7fff001fed85 = t204;
    *(uint8_t*)0x7fff001fed84 = t205;
    *(uint8_t*)0x7fff001fed83 = t206;
    *(uint8_t*)0x7fff001fed82 = t207;
    *(uint8_t*)0x7fff001fed81 = t208;
    *(uint64_t*)0x7fff001fed80 = v4108;

    // 0x1419d3c53: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t209;
    *(uint8_t*)0x7fff001fed46 = t210;
    *(uint8_t*)0x7fff001fed45 = t211;
    *(uint8_t*)0x7fff001fed44 = t212;
    *(uint8_t*)0x7fff001fed43 = t213;
    *(uint8_t*)0x7fff001fed42 = t214;
    *(uint8_t*)0x7fff001fed41 = t215;
    *(uint64_t*)0x7fff001fed40 = v4121;

    // 0x1419d3c61: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t216;
    *(uint8_t*)0x7fff001fedbe = t217;
    *(uint8_t*)0x7fff001fedbd = t218;
    *(uint8_t*)0x7fff001fedbc = t219;
    *(uint8_t*)0x7fff001fedbb = t220;
    *(uint8_t*)0x7fff001fedba = t221;
    *(uint8_t*)0x7fff001fedb9 = t222;
    *(uint64_t*)0x7fff001fedb8 = v4134;

    // 0x1419d3c6c: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v4147;

    // 0x1419d3c7a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t223;
    *(uint8_t*)0x7fff001fedb6 = t224;
    *(uint8_t*)0x7fff001fedb5 = t225;
    *(uint8_t*)0x7fff001fedb4 = t226;
    *(uint8_t*)0x7fff001fedb3 = t227;
    *(uint8_t*)0x7fff001fedb2 = t228;
    *(uint8_t*)0x7fff001fedb1 = t229;
    *(uint64_t*)0x7fff001fedb0 = v4160;

    // 0x1419d3c85: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t230;
    *(uint8_t*)0x7fff001fedde = t231;
    *(uint8_t*)0x7fff001feddd = t232;
    *(uint8_t*)0x7fff001feddc = t233;
    *(uint8_t*)0x7fff001feddb = t234;
    *(uint8_t*)0x7fff001fedda = t235;
    *(uint8_t*)0x7fff001fedd9 = t236;
    *(uint64_t*)0x7fff001fedd8 = v4173;

    // 0x1419d3c90: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x9c;
    *(uint8_t*)0x7fff001fed3e = 0x55;
    *(uint8_t*)0x7fff001fed3d = 0x97;
    *(uint8_t*)0x7fff001fed3c = 0x23;
    *(uint8_t*)0x7fff001fed3b = 0xc4;
    *(uint8_t*)0x7fff001fed3a = 0xe1;
    *(uint8_t*)0x7fff001fed39 = 0x1c;
    *(uint64_t*)0x7fff001fed38 = v4186;

    // 0x1419d3c97: mov qword ptr [rdx + r15], rdi
    *(uint8_t*)0x7fff001fed27 = t223;
    *(uint8_t*)0x7fff001fed26 = t224;
    *(uint8_t*)0x7fff001fed25 = t225;
    *(uint8_t*)0x7fff001fed24 = t226;
    *(uint8_t*)0x7fff001fed23 = t227;
    *(uint8_t*)0x7fff001fed22 = t228;
    *(uint8_t*)0x7fff001fed21 = t229;
    *(uint64_t*)0x7fff001fed20 = v4160;

    // 0x1419d3cdf: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4268;

    // 0x1419d3ce7: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001fed27 = 0x97;
    *(uint8_t*)0x7fff001fed26 = 0x5b;
    *(uint8_t*)0x7fff001fed25 = 0x26;
    *(uint8_t*)0x7fff001fed24 = 0xc;
    *(uint8_t*)0x7fff001fed23 = 0xa1;
    *(uint8_t*)0x7fff001fed22 = 0x42;
    *(uint8_t*)0x7fff001fed21 = 0x64;
    *(uint64_t*)0x7fff001fed20 = v4268;

    // 0x1419d3d1a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x170bf67c338e10be;

    // 0x1419d3daa: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v4496;

    // 0x1419d3ed1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2430fba96394995f;

    // 0x1419d3ee2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4876;

    // 0x1419d3f18: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4938;

    // 0x1419d3f4f: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x5;
    *(uint8_t*)0x7fff001fee2e = 0x4;
    *(uint8_t*)0x7fff001fee2d = 0x82;
    *(uint8_t*)0x7fff001fee2c = 0x6c;
    *(uint8_t*)0x7fff001fee2b = 0x9c;
    *(uint8_t*)0x7fff001fee2a = 0x53;
    *(uint8_t*)0x7fff001fee29 = 0x28;
    *(uint64_t*)0x7fff001fee28 = v5007;

    // 0x1419d3f7a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x35;
    *(uint8_t*)0x7fff001feda6 = 0x3a;
    *(uint8_t*)0x7fff001feda5 = 0x7b;
    *(uint8_t*)0x7fff001feda4 = 0x42;
    *(uint8_t*)0x7fff001feda3 = 0xfd;
    *(uint8_t*)0x7fff001feda2 = 0xfe;
    *(uint8_t*)0x7fff001feda1 = 0x1d;
    *(uint64_t*)0x7fff001feda0 = v4438;

    // 0x1419d3f98: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t237;
    *(uint8_t*)0x7fff001fee26 = t238;
    *(uint8_t*)0x7fff001fee25 = t239;
    *(uint8_t*)0x7fff001fee24 = t240;
    *(uint8_t*)0x7fff001fee23 = t241;
    *(uint8_t*)0x7fff001fee22 = t242;
    *(uint8_t*)0x7fff001fee21 = t243;
    *(uint64_t*)0x7fff001fee20 = v5097;

    // 0x1419d4091: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x58;
    *(uint8_t*)0x7fff001fedfe = 0x45;
    *(uint8_t*)0x7fff001fedfd = 0xb4;
    *(uint8_t*)0x7fff001fedfc = 0xc3;
    *(uint8_t*)0x7fff001fedfb = 0xae;
    *(uint8_t*)0x7fff001fedfa = 0xf6;
    *(uint8_t*)0x7fff001fedf9 = 0xfb;
    *(uint64_t*)0x7fff001fedf8 = v5381;

    // 0x1419d40bb: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5207;

    // 0x1419d40e1: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5475;

    // 0x1419d4110: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5523;

    // 0x1419d411c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5556;

    // 0x1419d4191: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = 0x58;
    *(uint8_t*)0x7fff001fee46 = 0x45;
    *(uint8_t*)0x7fff001fee45 = 0xb4;
    *(uint8_t*)0x7fff001fee44 = 0xc3;
    *(uint8_t*)0x7fff001fee43 = 0xae;
    *(uint8_t*)0x7fff001fee42 = 0xf6;
    *(uint8_t*)0x7fff001fee41 = 0xfb;
    *(uint64_t*)0x7fff001fee40 = v5381;

    // 0x1419d4194: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
    *(uint64_t*)0x7fff001fee48 = v5714;

    // 0x1419d4200: mov qword ptr [r13 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
    *(uint64_t*)0x7fff001fee70 = v5846;

    // 0x1419d427b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5975;

    // 0x1419d428a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t258;
    *(uint8_t*)0x7fff001fedde = t259;
    *(uint8_t*)0x7fff001feddd = t260;
    *(uint8_t*)0x7fff001feddc = t261;
    *(uint8_t*)0x7fff001feddb = t262;
    *(uint8_t*)0x7fff001fedda = t263;
    *(uint8_t*)0x7fff001fedd9 = t264;
    *(uint64_t*)0x7fff001fedd8 = v5994;

    // 0x1419d4304: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
    *(uint64_t*)0x7fff001feec8 = v6151;

    // 0x1419d4324: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6210;

    // 0x1419d4346: mov qword ptr [r8 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t272;
    *(uint8_t*)0x7fff001fef46 = t273;
    *(uint8_t*)0x7fff001fef45 = t274;
    *(uint8_t*)0x7fff001fef44 = t275;
    *(uint8_t*)0x7fff001fef43 = t276;
    *(uint8_t*)0x7fff001fef42 = t277;
    *(uint8_t*)0x7fff001fef41 = t278;
    *(uint64_t*)0x7fff001fef40 = v6259;

    // 0x1419d4354: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t279;
    *(uint8_t*)0x7fff001fef9e = t280;
    *(uint8_t*)0x7fff001fef9d = t281;
    *(uint8_t*)0x7fff001fef9c = t282;
    *(uint8_t*)0x7fff001fef9b = t283;
    *(uint8_t*)0x7fff001fef9a = t284;
    *(uint8_t*)0x7fff001fef99 = t285;
    *(uint64_t*)0x7fff001fef98 = v6278;

    // 0x1419d4376: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t286;
    *(uint8_t*)0x7fff001fefb6 = t287;
    *(uint8_t*)0x7fff001fefb5 = t288;
    *(uint8_t*)0x7fff001fefb4 = t289;
    *(uint8_t*)0x7fff001fefb3 = t290;
    *(uint8_t*)0x7fff001fefb2 = t291;
    *(uint8_t*)0x7fff001fefb1 = t292;
    *(uint64_t*)0x7fff001fefb0 = v6331;

    // 0x1419d43a0: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x87;
    *(uint8_t*)0x7fff001fefde = 0xe5;
    *(uint8_t*)0x7fff001fefdd = 0x37;
    *(uint8_t*)0x7fff001fefdc = 0xeb;
    *(uint8_t*)0x7fff001fefdb = 0x31;
    *(uint8_t*)0x7fff001fefda = 0xa4;
    *(uint8_t*)0x7fff001fefd9 = 0xa2;
    *(uint64_t*)0x7fff001fefd8 = v6380;

    // 0x140487559: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x75;
    *(uint64_t*)0x7fff001fee38 = 0x14048755e;

    // 0x140487566: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x75;
    *(uint64_t*)0x7fff001feff8 = 0x14048756a;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t293;
    *(uint8_t*)0x7fff001feff6 = t294;
    *(uint8_t*)0x7fff001feff5 = t295;
    *(uint8_t*)0x7fff001feff4 = t296;
    *(uint8_t*)0x7fff001feff3 = t297;
    *(uint8_t*)0x7fff001feff2 = t298;
    *(uint8_t*)0x7fff001feff1 = t299;
    *(uint64_t*)0x7fff001feff0 = v6527;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t300;
    *(uint8_t*)0x7fff001fefee = t301;
    *(uint8_t*)0x7fff001fefed = t302;
    *(uint8_t*)0x7fff001fefec = t303;
    *(uint8_t*)0x7fff001fefeb = t304;
    *(uint8_t*)0x7fff001fefea = t305;
    *(uint8_t*)0x7fff001fefe9 = t306;
    *(uint64_t*)0x7fff001fefe8 = v6557;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0x8b27e8343ac41d50: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t307;
    *(uint8_t*)0x28ba8cc821d6a615 = t307;

    // 0x8b27e8343ac41d52: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t308;
    *(uint8_t*)0x28ba8cc821d6a615 = t308;

    // 0x8b27e8343ac41d54: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t309;
    *(uint8_t*)0x28ba8cc821d6a615 = t309;

    // 0x8b27e8343ac41d56: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t310;
    *(uint8_t*)0x28ba8cc821d6a615 = t310;

    // 0x8b27e8343ac41d58: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t311;
    *(uint8_t*)0x28ba8cc821d6a615 = t311;

    // 0x8b27e8343ac41d5a: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t312;
    *(uint8_t*)0x28ba8cc821d6a615 = t312;

    // 0x8b27e8343ac41d5c: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t313;
    *(uint8_t*)0x28ba8cc821d6a615 = t313;

    // 0x8b27e8343ac41d5e: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t314;
    *(uint8_t*)0x28ba8cc821d6a615 = t314;

    // 0x8b27e8343ac41d60: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t315;
    *(uint8_t*)0x28ba8cc821d6a615 = t315;

    // 0x8b27e8343ac41d62: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t316;
    *(uint8_t*)0x28ba8cc821d6a615 = t316;

    // 0x8b27e8343ac41d64: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t317;
    *(uint8_t*)0x28ba8cc821d6a615 = t317;

    // 0x8b27e8343ac41d66: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t318;
    *(uint8_t*)0x28ba8cc821d6a615 = t318;

    // 0x8b27e8343ac41d68: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t319;
    *(uint8_t*)0x28ba8cc821d6a615 = t319;

    // 0x8b27e8343ac41d6a: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t320;
    *(uint8_t*)0x28ba8cc821d6a615 = t320;

    // 0x8b27e8343ac41d6c: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t321;
    *(uint8_t*)0x28ba8cc821d6a615 = t321;

    // 0x8b27e8343ac41d6e: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t322;
    *(uint8_t*)0x28ba8cc821d6a615 = t322;

    // 0x8b27e8343ac41d70: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t323;
    *(uint8_t*)0x28ba8cc821d6a615 = t323;

    // 0x8b27e8343ac41d72: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t324;
    *(uint8_t*)0x28ba8cc821d6a615 = t324;

    // 0x8b27e8343ac41d74: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t325;
    *(uint8_t*)0x28ba8cc821d6a615 = t325;

    // 0x8b27e8343ac41d76: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t326;
    *(uint8_t*)0x28ba8cc821d6a615 = t326;

    // 0x8b27e8343ac41d78: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t327;
    *(uint8_t*)0x28ba8cc821d6a615 = t327;

    // 0x8b27e8343ac41d7a: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t328;
    *(uint8_t*)0x28ba8cc821d6a615 = t328;

    // 0x8b27e8343ac41d7c: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t329;
    *(uint8_t*)0x28ba8cc821d6a615 = t329;

    // 0x8b27e8343ac41d7e: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t330;
    *(uint8_t*)0x28ba8cc821d6a615 = t330;

    // 0x8b27e8343ac41d80: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t331;
    *(uint8_t*)0x28ba8cc821d6a615 = t331;

    // 0x8b27e8343ac41d82: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t332;
    *(uint8_t*)0x28ba8cc821d6a615 = t332;

    // 0x8b27e8343ac41d84: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t333;
    *(uint8_t*)0x28ba8cc821d6a615 = t333;

    // 0x8b27e8343ac41d86: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t334;
    *(uint8_t*)0x28ba8cc821d6a615 = t334;

    // 0x8b27e8343ac41d88: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t335;
    *(uint8_t*)0x28ba8cc821d6a615 = t335;

    // 0x8b27e8343ac41d8a: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t336;
    *(uint8_t*)0x28ba8cc821d6a615 = t336;

    // 0x8b27e8343ac41d8c: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t337;
    *(uint8_t*)0x28ba8cc821d6a615 = t337;

    // 0x8b27e8343ac41d8e: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t338;
    *(uint8_t*)0x28ba8cc821d6a615 = t338;

    // 0x8b27e8343ac41d90: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t339;
    *(uint8_t*)0x28ba8cc821d6a615 = t339;

    // 0x8b27e8343ac41d92: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t340;
    *(uint8_t*)0x28ba8cc821d6a615 = t340;

    // 0x8b27e8343ac41d94: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t341;
    *(uint8_t*)0x28ba8cc821d6a615 = t341;

    // 0x8b27e8343ac41d96: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t342;
    *(uint8_t*)0x28ba8cc821d6a615 = t342;

    // 0x8b27e8343ac41d98: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t343;
    *(uint8_t*)0x28ba8cc821d6a615 = t343;

    // 0x8b27e8343ac41d9a: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t344;
    *(uint8_t*)0x28ba8cc821d6a615 = t344;

    // 0x8b27e8343ac41d9c: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t345;
    *(uint8_t*)0x28ba8cc821d6a615 = t345;

    // 0x8b27e8343ac41d9e: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t346;
    *(uint8_t*)0x28ba8cc821d6a615 = t346;

    // 0x8b27e8343ac41da0: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t347;
    *(uint8_t*)0x28ba8cc821d6a615 = t347;

    // 0x8b27e8343ac41da2: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t348;
    *(uint8_t*)0x28ba8cc821d6a615 = t348;

    // 0x8b27e8343ac41da4: add byte ptr [rax], al
    *(uint8_t*)0x28ba8cc821d6a615 = t349;
    *(uint8_t*)0x28ba8cc821d6a615 = t349;
```

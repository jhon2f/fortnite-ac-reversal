# Devirtualized pseudocode — chain driver_14044c704

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044c704` |
| seed | `0x5248abdae016432` |
| insns_emulated | `3605` |
| expected_insns | `886` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c7b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 899 |
| raw mem_writes | 6339 |
| stmts after lifting | 2120 |
| constant-only writes before fold | 1307 |
| constant-only writes after fold  | 1307 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 732 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c7d
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3131)
    t2 = zext<?>(v3931)
    t3 = zext<?>(v3940)
    t4 = zext<?>(v3953)
    t5 = (v4227 ^ v4225)
    t6 = (v4229 * v4225)
    t7 = (v4240 >> 0x3c)
    t8 = (v4249 >> 0x20)
    t9 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
   t10 = (v4258 ^ v4236)
   t11 = (v4290 * v4225)
   t12 = (v4303 ^ v4301)
   t13 = (v4305 * v4301)
   t14 = (v4316 >> 0x3c)
   t15 = (v4325 >> 0x20)
   t16 = (v4327 >> (zext<64>(extract<7:0>(v4318)) & 0x3f))
   t17 = (v4334 ^ v4312)
   t18 = (v4341 * v4301)
   t19 = (v4297 ^ v4348)
   t20 = (v4361 ^ v4359)
   t21 = (v4363 * v4359)
   t22 = (v4374 >> 0x3c)
   t23 = (v4383 >> 0x20)
   t24 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t25 = (v4399 + v4352)
   t26 = (v4392 ^ v4370)
   t27 = (v4409 * v4359)
   t28 = (v4416 ^ v4348)
   t29 = (v4429 ^ v4427)
   t30 = (v4431 * v4427)
   t31 = (v4442 >> 0x3c)
   t32 = (v4451 >> 0x20)
   t33 = (v4453 >> (zext<64>(extract<7:0>(v4444)) & 0x3f))
   t34 = (v4467 ^ v4420)
   t35 = (v4460 ^ v4438)
   t36 = (v4476 * v4427)
   t37 = (v4483 ^ v4348)
   t38 = (v4494 ^ v4487)
   t39 = (v4496 | v4469)
   t40 = concat(0x0, ((v4551 == 1) ? 0x1 : 0x0))
   t41 = (v3088 ^ v4555)
   t42 = (v4557 * v4555)
   t43 = (v4568 >> 0x3c)
   t44 = (v4577 >> 0x20)
   t45 = (v4579 >> (zext<64>(extract<7:0>(v4570)) & 0x3f))
   t46 = (v4586 ^ v4564)
   t47 = (v4606 * v4555)
   t48 = (v4613 ^ v4348)
   t49 = concat(0x0, ((v4639 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4696)
   t51 = (v4401 * v4697)
   t52 = (v4901 - v4860)
   t53 = concat(extract<63:8>(v4564), 0x0)
   t54 = (v4911 + v4860)
   t55 = (v5107 - v5099)
   t56 = (v5117 + v5109)
   t57 = (v5348 - v5131)
   t58 = (v5561 - v5131)
   t59 = (v5568 - v5371)
   t60 = (v5626 + v5576)
   t61 = (v5713 + v5131)
   t62 = (v5723 - v5715)
   t63 = (v5997 - v5131)
   t64 = (v6004 - v5371)
   t65 = (v6020 - v5746)
   t66 = (v6036 + v6028)
   t67 = (v5715 + v3027)
   t68 = (v6046 + v5746)
   t69 = (v6062 + v6054)
   t70 = concat(extract<63:8>(v6076), 0x0)
   t71 = concat(extract<63:8>(v6028), 0x46)
   t72 = concat(extract<63:8>(v6076), 0x46)
   t73 = zext<?>(v6108)
   t74 = concat(extract<63:8>(v6109), 0x46)
   t75 = concat(extract<63:8>(v6076), 0x1)
   t76 = (v6263 - v2792)
   t77 = (v6265 - v6256)
   t78 = (v6281 + v6273)
   t79 = (v6316 * v6318)
   t80 = (v6324 + v6320)
   t81 = (v6309 | v6318)
   t82 = (v6320 - v6334)
   t83 = (v6418 + v6410)
   t84 = (v6410 - v6430)
   t85 = (v6453 + v6445)
   t86 = (v6567 - v6528)
   t87 = (v6575 - v6599)
   t88 = (v6661 - v6654)
   t89 = (v6671 + v6663)
   t90 = (v6761 - v6731)
   t91 = (v6769 - v6785)
   t92 = (v6365 | v6480)
   t93 = (v6988 * v6981)
   t94 = (v6994 + v6990)
   t95 = (v6996 * v3118)
   t96 = (v7019 - v6840)
   t97 = (v7021 + v7029)
   t98 = (v7063 - v7051)
   t99 = (v7087 - v7103)
  t100 = (v7175 * v4697)
  t101 = (v7191 + v7183)
  t102 = (v7183 - v7201)
  t103 = (v7213 + v7205)
  t104 = (v7177 + v2792)
  t105 = (v7227 + v6334)
  t106 = (v7243 + v6430)
  t107 = (v7259 + v7201)
  t108 = (v7283 + v7275)
  t109 = (v7285 + v6076)
  t110 = (v7538 * v7536)
  t111 = (v7544 >> 0x20)
  t112 = (v7553 >> 0x3c)
  t113 = (v7546 >> (zext<64>(extract<7:0>(v7555)) & 0x3f))
  t114 = (v7562 ^ v7540)
  t115 = (v7569 * v7536)
  t116 = (v7576 ^ v7530)
  t117 = (v7587 * v7580)
  t118 = (v7593 ^ v7589)
  t119 = (v7595 * v7528)
  t120 = (v7606 * v7580)
  t121 = -(v7608)
  t122 = (v7624 * v7580)
  t123 = -(v7626)
  t124 = (v7642 * v7580)
  t125 = (v7648 ^ v7530)
  t126 = (v7650 ^ v7644)
  t127 = (v7532 * v7580)
  t128 = (v7684 - v7680)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2050)
  t137 = extract<55:48>(v2050)
  t138 = extract<47:40>(v2050)
  t139 = extract<39:32>(v2050)
  t140 = extract<31:24>(v2050)
  t141 = extract<23:16>(v2050)
  t142 = extract<15:8>(v2050)
  t143 = extract<63:56>(v2054)
  t144 = extract<55:48>(v2054)
  t145 = extract<47:40>(v2054)
  t146 = extract<39:32>(v2054)
  t147 = extract<31:24>(v2054)
  t148 = extract<23:16>(v2054)
  t149 = extract<15:8>(v2054)
  t150 = extract<63:56>(v2058)
  t151 = extract<55:48>(v2058)
  t152 = extract<47:40>(v2058)
  t153 = extract<39:32>(v2058)
  t154 = extract<31:24>(v2058)
  t155 = extract<23:16>(v2058)
  t156 = extract<15:8>(v2058)
  t157 = extract<63:56>(v2056)
  t158 = extract<55:48>(v2056)
  t159 = extract<47:40>(v2056)
  t160 = extract<39:32>(v2056)
  t161 = extract<31:24>(v2056)
  t162 = extract<23:16>(v2056)
  t163 = extract<15:8>(v2056)
  t164 = extract<63:56>(v2051)
  t165 = extract<55:48>(v2051)
  t166 = extract<47:40>(v2051)
  t167 = extract<39:32>(v2051)
  t168 = extract<31:24>(v2051)
  t169 = extract<23:16>(v2051)
  t170 = extract<15:8>(v2051)
  t171 = extract<63:56>(v2053)
  t172 = extract<55:48>(v2053)
  t173 = extract<47:40>(v2053)
  t174 = extract<39:32>(v2053)
  t175 = extract<31:24>(v2053)
  t176 = extract<23:16>(v2053)
  t177 = extract<15:8>(v2053)
  t178 = extract<63:56>(v2055)
  t179 = extract<55:48>(v2055)
  t180 = extract<47:40>(v2055)
  t181 = extract<39:32>(v2055)
  t182 = extract<31:24>(v2055)
  t183 = extract<23:16>(v2055)
  t184 = extract<15:8>(v2055)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2403)
  t193 = extract<55:48>(v2403)
  t194 = extract<47:40>(v2403)
  t195 = extract<39:32>(v2403)
  t196 = extract<31:24>(v2403)
  t197 = extract<23:16>(v2403)
  t198 = extract<15:8>(v2403)
  t199 = extract<63:56>(v2059)
  t200 = extract<55:48>(v2059)
  t201 = extract<47:40>(v2059)
  t202 = extract<39:32>(v2059)
  t203 = extract<31:24>(v2059)
  t204 = extract<23:16>(v2059)
  t205 = extract<15:8>(v2059)
  t206 = extract<63:56>(v2049)
  t207 = extract<55:48>(v2049)
  t208 = extract<47:40>(v2049)
  t209 = extract<39:32>(v2049)
  t210 = extract<31:24>(v2049)
  t211 = extract<23:16>(v2049)
  t212 = extract<15:8>(v2049)
  t213 = extract<63:56>(v3058)
  t214 = extract<55:48>(v3058)
  t215 = extract<47:40>(v3058)
  t216 = extract<39:32>(v3058)
  t217 = extract<31:24>(v3058)
  t218 = extract<23:16>(v3058)
  t219 = extract<15:8>(v3058)
  t220 = extract<63:56>(v3075)
  t221 = extract<55:48>(v3075)
  t222 = extract<47:40>(v3075)
  t223 = extract<39:32>(v3075)
  t224 = extract<31:24>(v3075)
  t225 = extract<23:16>(v3075)
  t226 = extract<15:8>(v3075)
  t227 = extract<63:56>(v3092)
  t228 = extract<55:48>(v3092)
  t229 = extract<47:40>(v3092)
  t230 = extract<39:32>(v3092)
  t231 = extract<31:24>(v3092)
  t232 = extract<23:16>(v3092)
  t233 = extract<15:8>(v3092)
  t234 = extract<63:56>(v3118)
  t235 = extract<55:48>(v3118)
  t236 = extract<47:40>(v3118)
  t237 = extract<39:32>(v3118)
  t238 = extract<31:24>(v3118)
  t239 = extract<23:16>(v3118)
  t240 = extract<15:8>(v3118)
  t241 = extract<31:0>(v2059)
  t242 = extract<63:56>(v3152)
  t243 = extract<55:48>(v3152)
  t244 = extract<47:40>(v3152)
  t245 = extract<39:32>(v3152)
  t246 = extract<31:24>(v3152)
  t247 = extract<23:16>(v3152)
  t248 = extract<15:8>(v3152)
  t249 = (0x8083e4ef - v3131)
  t250 = (v3931 + 0x7f7eda31)
  t251 = (v3940 + v3131)
  t252 = (v4617 - v4624)
  t253 = extract<31:24>(v3953)
  t254 = extract<23:16>(v3953)
  t255 = extract<15:8>(v3953)
  t256 = extract<7:0>(v3953)
  t257 = (extract<31:0>(v4643) & extract<31:0>(v4553))
  t258 = extract<63:56>(v4697)
  t259 = extract<55:48>(v4697)
  t260 = extract<47:40>(v4697)
  t261 = extract<39:32>(v4697)
  t262 = extract<31:24>(v4696)
  t263 = extract<23:16>(v4696)
  t264 = extract<15:8>(v4696)
  t265 = extract<63:56>(v6076)
  t266 = extract<55:48>(v6076)
  t267 = extract<47:40>(v6076)
  t268 = extract<39:32>(v6076)
  t269 = extract<31:24>(v6076)
  t270 = extract<23:16>(v6076)
  t271 = extract<15:8>(v6076)
  t272 = extract<31:0>(v6099)
  t273 = extract<63:56>(v6084)
  t274 = extract<55:48>(v6084)
  t275 = extract<47:40>(v6084)
  t276 = extract<39:32>(v6084)
  t277 = extract<31:24>(v6084)
  t278 = extract<23:16>(v6084)
  t279 = extract<15:8>(v6084)
  t280 = extract<63:56>(v6334)
  t281 = extract<55:48>(v6334)
  t282 = extract<47:40>(v6334)
  t283 = extract<39:32>(v6334)
  t284 = extract<31:24>(v6334)
  t285 = extract<23:16>(v6334)
  t286 = extract<15:8>(v6334)
  t287 = extract<63:56>(v6430)
  t288 = extract<55:48>(v6430)
  t289 = extract<47:40>(v6430)
  t290 = extract<39:32>(v6430)
  t291 = extract<31:24>(v6430)
  t292 = extract<23:16>(v6430)
  t293 = extract<15:8>(v6430)
  t294 = extract<63:56>(v7004)
  t295 = extract<55:48>(v7004)
  t296 = extract<47:40>(v7004)
  t297 = extract<39:32>(v7004)
  t298 = extract<31:24>(v7004)
  t299 = extract<23:16>(v7004)
  t300 = extract<15:8>(v7004)
  t301 = extract<63:56>(v7365)
  t302 = extract<55:48>(v7365)
  t303 = extract<47:40>(v7365)
  t304 = extract<39:32>(v7365)
  t305 = extract<31:24>(v7365)
  t306 = extract<23:16>(v7365)
  t307 = extract<15:8>(v7365)
  t308 = extract<63:56>(v7341)
  t309 = extract<55:48>(v7341)
  t310 = extract<47:40>(v7341)
  t311 = extract<39:32>(v7341)
  t312 = extract<31:24>(v7341)
  t313 = extract<23:16>(v7341)
  t314 = extract<15:8>(v7341)
  t315 = extract<63:56>(v7363)
  t316 = extract<55:48>(v7363)
  t317 = extract<47:40>(v7363)
  t318 = extract<39:32>(v7363)
  t319 = extract<31:24>(v7363)
  t320 = extract<23:16>(v7363)
  t321 = extract<15:8>(v7363)
  t322 = extract<63:56>(v7349)
  t323 = extract<55:48>(v7349)
  t324 = extract<47:40>(v7349)
  t325 = extract<39:32>(v7349)
  t326 = extract<31:24>(v7349)
  t327 = extract<23:16>(v7349)
  t328 = extract<15:8>(v7349)
  t329 = extract<63:56>(v7381)
  t330 = extract<55:48>(v7381)
  t331 = extract<47:40>(v7381)
  t332 = extract<39:32>(v7381)
  t333 = extract<31:24>(v7381)
  t334 = extract<23:16>(v7381)
  t335 = extract<15:8>(v7381)
  t336 = extract<63:56>(v7371)
  t337 = extract<55:48>(v7371)
  t338 = extract<47:40>(v7371)
  t339 = extract<39:32>(v7371)
  t340 = extract<31:24>(v7371)
  t341 = extract<23:16>(v7371)
  t342 = extract<15:8>(v7371)
  t343 = extract<63:56>(v7379)
  t344 = extract<55:48>(v7379)
  t345 = extract<47:40>(v7379)
  t346 = extract<39:32>(v7379)
  t347 = extract<31:24>(v7379)
  t348 = extract<23:16>(v7379)
  t349 = extract<15:8>(v7379)
  t350 = extract<7:0>(v7686)
  t351 = (0x2 * extract<7:0>(v7686))
  t352 = (0x3 * extract<7:0>(v7686))
  t353 = (0x4 * extract<7:0>(v7686))
  t354 = (0x5 * extract<7:0>(v7686))
  t355 = (0x6 * extract<7:0>(v7686))
  t356 = (0x7 * extract<7:0>(v7686))
  t357 = (0x8 * extract<7:0>(v7686))
  t358 = (0x9 * extract<7:0>(v7686))
  t359 = (0xa * extract<7:0>(v7686))
  t360 = (0xb * extract<7:0>(v7686))
  t361 = (0xc * extract<7:0>(v7686))
  t362 = (0xd * extract<7:0>(v7686))
  t363 = (0xe * extract<7:0>(v7686))
  t364 = (0xf * extract<7:0>(v7686))
  t365 = (0x10 * extract<7:0>(v7686))
  t366 = (0x11 * extract<7:0>(v7686))
  t367 = (0x12 * extract<7:0>(v7686))
  t368 = (0x13 * extract<7:0>(v7686))
  t369 = (0x14 * extract<7:0>(v7686))
  t370 = (0x15 * extract<7:0>(v7686))
  t371 = (0x16 * extract<7:0>(v7686))
  t372 = (0x17 * extract<7:0>(v7686))
  t373 = (0x18 * extract<7:0>(v7686))
  t374 = (0x19 * extract<7:0>(v7686))
  t375 = (0x1a * extract<7:0>(v7686))
  t376 = (0x1b * extract<7:0>(v7686))
  t377 = (0x1c * extract<7:0>(v7686))
  t378 = (0x1d * extract<7:0>(v7686))
  t379 = (0x1e * extract<7:0>(v7686))
  t380 = (0x1f * extract<7:0>(v7686))
  t381 = (0x20 * extract<7:0>(v7686))
  t382 = (0x21 * extract<7:0>(v7686))
  t383 = (0x22 * extract<7:0>(v7686))
  t384 = (0x23 * extract<7:0>(v7686))
  t385 = (0x24 * extract<7:0>(v7686))
  t386 = (0x25 * extract<7:0>(v7686))
  t387 = (0x26 * extract<7:0>(v7686))
  t388 = (0x27 * extract<7:0>(v7686))
  t389 = (0x28 * extract<7:0>(v7686))
  t390 = (0x29 * extract<7:0>(v7686))
  t391 = (0x2a * extract<7:0>(v7686))
  t392 = (0x2b * extract<7:0>(v7686))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414a25b5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f7bafe: mov rbp, rsp
    rbp = v2770;

    // 0x140f7bb08: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140f7bb14: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140f7bb3f: mov rsi, rcx
    rsi = v2838;

    // 0x140f7bb56: mov rcx, rdx
    rcx = v2792;

    // 0x140f7bb6c: imul rdx, rsi
    rdx = v2873;

    // 0x140f7bb70: mov r9, rsi
    r9 = v2840;

    // 0x140f7bbbc: imul rdi, r15
    rdi = v2949;

    // 0x140f7bbfb: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140f7bc13: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140f7bc1f: imul rdx, r14
    rdx = v3050;

    // 0x140f7bc23: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140f7bc2c: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x140f7bc34: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140f7bc3c: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140f7bc4b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140f7bc57: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140f7bc66: mov edi, dword ptr [r12 + 0x158]
    rdi = t1;

    // 0x140f7bc78: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140f7bcaf: imul rdx, r9
    rdx = v3205;

    // 0x140f7bce9: imul rdi, r15
    rdi = v3244;

    // 0x140f7bd00: imul rdi, r14
    rdi = v3307;

    // 0x140f7bd25: imul rdx, r9
    rdx = v3349;

    // 0x140f7bd29: mov r12, r9
    r12 = v2885;

    // 0x140f7bd63: imul rdi, r15
    rdi = v3390;

    // 0x140f7bd97: mov r8, rsi
    r8 = v3457;

    // 0x140f7bda7: mov r9, rsi
    r9 = v3485;

    // 0x140f7bddc: imul r9, r15
    r9 = v3493;

    // 0x140f7bde0: mov rdi, r11
    rdi = v3536;

    // 0x140f7bde6: imul rdi, r14
    rdi = v3561;

    // 0x140f7be04: imul rdx, r14
    rdx = v3447;

    // 0x140f7be08: mov rsi, r14
    rsi = v3000;

    // 0x140f7be2c: mov r14, r12
    r14 = v3361;

    // 0x140f7be2f: imul rdx, r12
    rdx = v3646;

    // 0x140f7be69: imul rdi, r15
    rdi = v3687;

    // 0x140f7bea1: imul rdx, r14
    rdx = v3788;

    // 0x140f7bedf: imul r8, r15
    r8 = v3838;

    // 0x140f7bf03: mov eax, dword ptr [rbp - 0x10]
    rax = t1;

    // 0x140f7bf06: sub edi, eax
    rdi = t2;

    // 0x140f7bf08: add edi, 0x7f7eda31
    rdi = t3;

    // 0x140f7bf0e: imul edi, esi
    rdi = t3;

    // 0x140f7bf11: add edi, eax
    rdi = t4;

    // 0x140f7bf30: imul r11, r14
    r11 = v3981;

    // 0x140f7bf6e: imul r14, r15
    r14 = v4020;

    // 0x140f7bfb7: imul r11, r15
    r11 = v4152;

    // 0x140f7bff9: mov r13, rbx
    r13 = v3088;

    // 0x140f7bffc: xor r13, r11
    r13 = t5;

    // 0x140f7bfff: imul r13, r11
    r13 = t6;

    // 0x140f7c003: mov rcx, r13
    rcx = v4236;

    // 0x140f7c006: shr rcx, 0x3c
    rcx = t7;

    // 0x140f7c00a: mov r14, r13
    r14 = v4236;

    // 0x140f7c00d: shr r14, 0x20
    r14 = t8;

    // 0x140f7c011: shr r14, cl
    r14 = t9;

    // 0x140f7c014: mov r15, rsi
    r15 = v3614;

    // 0x140f7c017: imul rax, rsi
    rax = v4191;

    // 0x140f7c022: xor r14, r13
    r14 = t10;

    // 0x140f7c025: imul r14, r11
    r14 = t11;

    // 0x140f7c033: mov r13, rbx
    r13 = v3088;

    // 0x140f7c036: xor r13, rax
    r13 = t12;

    // 0x140f7c039: imul r13, rax
    r13 = t13;

    // 0x140f7c03d: mov rcx, r13
    rcx = v4312;

    // 0x140f7c040: shr rcx, 0x3c
    rcx = t14;

    // 0x140f7c044: mov r11, r13
    r11 = v4312;

    // 0x140f7c047: shr r11, 0x20
    r11 = t15;

    // 0x140f7c04b: shr r11, cl
    r11 = t16;

    // 0x140f7c04e: xor r11, r13
    r11 = t17;

    // 0x140f7c051: imul r11, rax
    r11 = t18;

    // 0x140f7c055: xor r14, r11
    r14 = t19;

    // 0x140f7c062: mov rsi, rbx
    rsi = v3088;

    // 0x140f7c065: xor rsi, rdx
    rsi = t20;

    // 0x140f7c068: imul rsi, rdx
    rsi = t21;

    // 0x140f7c06c: mov rcx, rsi
    rcx = v4370;

    // 0x140f7c06f: shr rcx, 0x3c
    rcx = t22;

    // 0x140f7c073: mov rax, rsi
    rax = v4370;

    // 0x140f7c076: shr rax, 0x20
    rax = t23;

    // 0x140f7c07a: shr rax, cl
    rax = t24;

    // 0x140f7c087: add r13, r14
    r13 = t25;

    // 0x140f7c08a: xor rax, rsi
    rax = t26;

    // 0x140f7c08d: imul rax, rdx
    rax = t27;

    // 0x140f7c091: xor rax, r11
    rax = t28;

    // 0x140f7c09e: mov rsi, rbx
    rsi = v3088;

    // 0x140f7c0a1: xor rsi, rdx
    rsi = t29;

    // 0x140f7c0a4: imul rsi, rdx
    rsi = t30;

    // 0x140f7c0a8: mov rcx, rsi
    rcx = v4438;

    // 0x140f7c0ab: shr rcx, 0x3c
    rcx = t31;

    // 0x140f7c0af: mov r14, rsi
    r14 = v4438;

    // 0x140f7c0b2: shr r14, 0x20
    r14 = t32;

    // 0x140f7c0b6: shr r14, cl
    r14 = t33;

    // 0x140f7c0c3: xor rcx, rax
    rcx = t34;

    // 0x140f7c0c6: xor r14, rsi
    r14 = t35;

    // 0x140f7c0c9: imul r14, rdx
    r14 = t36;

    // 0x140f7c0cd: xor r14, r11
    r14 = t37;

    // 0x140f7c0da: xor rax, r14
    rax = t38;

    // 0x140f7c0e4: imul r12, r15
    r12 = v3761;

    // 0x140f7c0e8: imul r8, r15
    r8 = v3912;

    // 0x140f7c0ec: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4105;

    // 0x140f7c0f0: imul rdx, r15
    rdx = v4522;

    // 0x140f7c0fb: or rax, rcx
    rax = t39;

    // 0x140f7c0fe: sete r14b
    r14 = t40;

    // 0x140f7c10c: xor rbx, rax
    rbx = t41;

    // 0x140f7c10f: imul rbx, rax
    rbx = t42;

    // 0x140f7c113: mov rcx, rbx
    rcx = v4564;

    // 0x140f7c116: shr rcx, 0x3c
    rcx = t43;

    // 0x140f7c11a: mov rdx, rbx
    rdx = v4564;

    // 0x140f7c11d: shr rdx, 0x20
    rdx = t44;

    // 0x140f7c121: shr rdx, cl
    rdx = t45;

    // 0x140f7c124: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3732;

    // 0x140f7c12c: xor rdx, rbx
    rdx = t46;

    // 0x140f7c12f: imul rdx, rax
    rdx = t47;

    // 0x140f7c133: xor rdx, r11
    rdx = t48;

    // 0x140f7c145: sete cl
    rcx = t49;

    // 0x140f7c148: mov r9, rcx
    r9 = v4641;

    // 0x140f7c155: mov r12, qword ptr [rbp - 0x20]
    r12 = v3165;

    // 0x140f7c159: mov rdx, r12
    rdx = v4647;

    // 0x140f7c15c: xor rdx, rax
    rdx = v4645;

    // 0x140f7c163: mov rcx, rdx
    rcx = v4658;

    // 0x140f7c16a: mov rsi, rdx
    rsi = v4658;

    // 0x140f7c174: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3883;

    // 0x140f7c17c: and r9d, r14d
    r9 = t50;

    // 0x140f7c194: mov rdi, r12
    rdi = v4647;

    // 0x140f7c197: xor rdi, rdx
    rdi = v4726;

    // 0x140f7c19e: mov rcx, rdi
    rcx = v4737;

    // 0x140f7c1a5: mov rax, rdi
    rax = v4737;

    // 0x140f7c1c3: mov rdi, r12
    rdi = v4647;

    // 0x140f7c1c6: xor rdi, rdx
    rdi = v4784;

    // 0x140f7c1cd: mov rcx, rdi
    rcx = v4795;

    // 0x140f7c1d4: mov r8, rdi
    r8 = v4795;

    // 0x140f7c202: imul r13, r9
    r13 = t51;

    // 0x140f7c206: mov r15, r10
    r15 = v2805;

    // 0x140f7c215: mov r10, qword ptr [rbp - 0x18]
    r10 = v3654;

    // 0x140f7c22a: sub rdx, r13
    rdx = t52;

    // 0x140f7c22d: imul rdx, rdi
    rdx = v4903;

    // 0x140f7c234: sete bl
    rbx = t53;

    // 0x140f7c241: mov rdi, r12
    rdi = v4647;

    // 0x140f7c244: xor rdi, rsi
    rdi = v4924;

    // 0x140f7c24b: mov rcx, rdi
    rcx = v4935;

    // 0x140f7c252: mov r8, rdi
    r8 = v4935;

    // 0x140f7c27c: mov r8, rsi
    r8 = v5006;

    // 0x140f7c289: mov rdi, r12
    rdi = v4647;

    // 0x140f7c28c: xor rdi, rsi
    rdi = v5010;

    // 0x140f7c293: mov rcx, rdi
    rcx = v5021;

    // 0x140f7c29a: mov r11, rdi
    r11 = v5021;

    // 0x140f7c2c0: add rdx, r13
    rdx = t54;

    // 0x140f7c2c3: mov rax, r11
    rax = v5081;

    // 0x140f7c2c6: sub rax, rdx
    rax = t55;

    // 0x140f7c2d3: add r14, rax
    r14 = t56;

    // 0x140f7c2da: add r14, rdx
    r14 = v5099;

    // 0x140f7c2e7: mov r8, r12
    r8 = v4647;

    // 0x140f7c2ea: mov rdi, r12
    rdi = v4647;

    // 0x140f7c2ed: xor rdi, rsi
    rdi = v5139;

    // 0x140f7c2f4: mov rcx, rdi
    rcx = v5152;

    // 0x140f7c2fb: mov rdx, rdi
    rdx = v5152;

    // 0x140f7c30f: mov rbx, r12
    rbx = v4647;

    // 0x140f7c312: xor rbx, r11
    rbx = v5181;

    // 0x140f7c319: mov rcx, rbx
    rcx = v5192;

    // 0x140f7c320: mov rax, rbx
    rax = v5192;

    // 0x140f7c352: mov rdi, r12
    rdi = v4647;

    // 0x140f7c355: xor rdi, rdx
    rdi = v5259;

    // 0x140f7c35c: mov rcx, rdi
    rcx = v5270;

    // 0x140f7c363: mov r11, rdi
    r11 = v5270;

    // 0x140f7c38b: mov r10, qword ptr [rbp - 0x40]
    r10 = v2920;

    // 0x140f7c39c: sub r13, r14
    r13 = t57;

    // 0x140f7c3a9: imul r13, rcx
    r13 = v5350;

    // 0x140f7c3bd: mov rdi, r8
    rdi = v5141;

    // 0x140f7c3c0: xor rdi, rsi
    rdi = v5384;

    // 0x140f7c3c7: mov rcx, rdi
    rcx = v5395;

    // 0x140f7c3ce: mov r11, rdi
    r11 = v5395;

    // 0x140f7c3d8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4076;

    // 0x140f7c3dc: mov r9, qword ptr [rbp - 0x10]
    r9 = v4524;

    // 0x140f7c3e0: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4271;

    // 0x140f7c414: mov r9, rsi
    r9 = v5492;

    // 0x140f7c425: xor r8, rsi
    r8 = v5512;

    // 0x140f7c42c: mov rcx, r8
    rcx = v5521;

    // 0x140f7c433: mov rdx, r8
    rdx = v5521;

    // 0x140f7c447: sub rdx, r14
    rdx = t58;

    // 0x140f7c44a: sub rdx, r13
    rdx = t59;

    // 0x140f7c457: mov r8, qword ptr [rbp - 0x70]
    r8 = v3105;

    // 0x140f7c45b: mov r11, r8
    r11 = v5586;

    // 0x140f7c45e: xor r11, rsi
    r11 = v5584;

    // 0x140f7c465: mov rcx, r11
    rcx = v5597;

    // 0x140f7c46c: mov rdi, r11
    rdi = v5597;

    // 0x140f7c480: add r10, rdx
    r10 = t60;

    // 0x140f7c494: mov rsi, r8
    rsi = v5586;

    // 0x140f7c497: xor rsi, rdx
    rsi = v5647;

    // 0x140f7c49e: mov rcx, rsi
    rcx = v5658;

    // 0x140f7c4a5: mov r11, rsi
    r11 = v5658;

    // 0x140f7c4ba: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4265;

    // 0x140f7c4c6: lea rsi, [r10 + r13]
    rsi = v5371;

    // 0x140f7c4ca: add rsi, r14
    rsi = t61;

    // 0x140f7c4d7: sub r15, rsi
    r15 = t62;

    // 0x140f7c4e1: imul r15, rax
    r15 = v5725;

    // 0x140f7c506: mov rax, r8
    rax = v5586;

    // 0x140f7c509: xor rax, r11
    rax = v5776;

    // 0x140f7c510: mov rcx, rax
    rcx = v5787;

    // 0x140f7c517: mov rbx, rax
    rbx = v5787;

    // 0x140f7c54a: mov rax, r8
    rax = v5586;

    // 0x140f7c54d: xor rax, r11
    rax = v5860;

    // 0x140f7c554: mov rcx, rax
    rcx = v5871;

    // 0x140f7c55b: mov rbx, rax
    rbx = v5871;

    // 0x140f7c586: mov r11, rax
    r11 = v5932;

    // 0x140f7c593: xor r8, rax
    r8 = v5941;

    // 0x140f7c59a: mov rcx, r8
    rcx = v5950;

    // 0x140f7c5a1: mov rbx, r8
    rbx = v5950;

    // 0x140f7c5b8: sub rbx, r14
    rbx = t63;

    // 0x140f7c5bb: sub rbx, r13
    rbx = t64;

    // 0x140f7c5be: sub rbx, r10
    rbx = v6012;

    // 0x140f7c5c1: sub rbx, r15
    rbx = t65;

    // 0x140f7c5ce: add rax, rbx
    rax = t66;

    // 0x140f7c5d1: add rsi, qword ptr [rbp - 0x78]
    rsi = t67;

    // 0x140f7c5d5: add rsi, r15
    rsi = t68;

    // 0x140f7c5e2: add rcx, rsi
    rcx = t69;

    // 0x140f7c5e9: add rcx, rax
    rcx = v6064;

    // 0x140f7c5ec: mov rdi, rcx
    rdi = v6076;

    // 0x140f7c5f3: mov cl, byte ptr [rbp - 2]
    rcx = t70;

    // 0x140f7c5f6: mov bl, byte ptr [rbp - 1]
    rbx = t71;

    // 0x140f7c5f9: or cl, bl
    rcx = t72;

    // 0x140f7c5fb: mov eax, ebx
    rax = t73;

    // 0x140f7c600: or al, dl
    rax = t74;

    // 0x140f7c602: and al, cl
    rax = t74;

    // 0x140f7c604: or bl, byte ptr [rbp - 0x68]
    rbx = t71;

    // 0x140f7c607: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3058;

    // 0x140f7c60e: mov r9, qword ptr [rbp - 0x20]
    r9 = v3165;

    // 0x140f7c612: sub rsi, r9
    rsi = v6134;

    // 0x140f7c61b: mov r8, qword ptr [rbp - 0x18]
    r8 = v5052;

    // 0x140f7c61f: or rbx, r8
    rbx = v6155;

    // 0x140f7c626: setne cl
    rcx = t75;

    // 0x140f7c629: or cl, dl
    rcx = t75;

    // 0x140f7c62b: and cl, al
    rcx = t70;

    // 0x140f7c637: mov r12, r11
    r12 = v5979;

    // 0x140f7c63e: add rcx, r9
    rcx = v6136;

    // 0x140f7c641: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x140f7c65a: mov r14, qword ptr [rbp - 0x80]
    r14 = v4864;

    // 0x140f7c661: mov rax, qword ptr [rbp - 0x58]
    rax = v3075;

    // 0x140f7c665: sub rax, qword ptr [rbp - 0x30]
    rax = t76;

    // 0x140f7c669: sub rax, rsi
    rax = t77;

    // 0x140f7c676: add rdi, rax
    rdi = t78;

    // 0x140f7c68a: mov r10, rax
    r10 = v6293;

    // 0x140f7c68d: mov r11, qword ptr [rbp - 0x10]
    r11 = v5733;

    // 0x140f7c691: mov rdx, r11
    rdx = v6303;

    // 0x140f7c694: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4883;

    // 0x140f7c6a5: mov rax, qword ptr [rbp - 0x28]
    rax = v4697;

    // 0x140f7c6a9: imul r15, rax
    r15 = t79;

    // 0x140f7c6b7: add r9, r15
    r9 = t80;

    // 0x140f7c6ba: imul r9, rcx
    r9 = v6326;

    // 0x140f7c6c2: or rdx, rax
    rdx = t81;

    // 0x140f7c6c5: or rdx, r12
    rdx = v6349;

    // 0x140f7c6c8: mov rax, r8
    rax = v6155;

    // 0x140f7c6cb: or rdx, r8
    rdx = v6356;

    // 0x140f7c6d6: sub r15, r9
    r15 = t82;

    // 0x140f7c6e1: sub r15, rax
    r15 = v6387;

    // 0x140f7c6ee: add rcx, r15
    rcx = t83;

    // 0x140f7c6f1: mov rax, qword ptr [rbp - 0x90]
    rax = v5358;

    // 0x140f7c6f8: imul rcx, rax
    rcx = v6420;

    // 0x140f7c700: sub r15, rcx
    r15 = t84;

    // 0x140f7c70d: add rcx, r15
    rcx = t85;

    // 0x140f7c710: mov r9, qword ptr [rbp - 0x48]
    r9 = v5492;

    // 0x140f7c71c: or r9, rax
    r9 = v6428;

    // 0x140f7c71f: mov r8, rbx
    r8 = v6157;

    // 0x140f7c733: add rsi, r8
    rsi = v6256;

    // 0x140f7c746: imul rax, r9
    rax = v6520;

    // 0x140f7c76a: sub rdi, r8
    rdi = v6283;

    // 0x140f7c76d: sub rdi, rax
    rdi = t86;

    // 0x140f7c777: imul rcx, r11
    rcx = v6559;

    // 0x140f7c77b: sub rdi, rcx
    rdi = t87;

    // 0x140f7c792: add rax, rdi
    rax = v6621;

    // 0x140f7c7a6: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3092;

    // 0x140f7c7ad: sub rsi, rax
    rsi = t88;

    // 0x140f7c7ba: add rcx, rsi
    rcx = t89;

    // 0x140f7c7bd: mov rsi, rbx
    rsi = v6157;

    // 0x140f7c7d1: add rax, rsi
    rax = v6654;

    // 0x140f7c7f1: imul r8, r9
    r8 = v6714;

    // 0x140f7c808: sub rcx, rsi
    rcx = v6673;

    // 0x140f7c80b: sub rcx, r8
    rcx = t90;

    // 0x140f7c811: imul r10, r11
    r10 = v6753;

    // 0x140f7c815: sub rcx, r10
    rcx = t91;

    // 0x140f7c82c: add rax, rcx
    rax = v6807;

    // 0x140f7c836: mov r8, qword ptr [rbp - 0x70]
    r8 = v3105;

    // 0x140f7c83a: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3481;

    // 0x140f7c851: mov rcx, rbx
    rcx = v6157;

    // 0x140f7c858: mov rax, qword ptr [rbp - 0xc0]
    rax = v3485;

    // 0x140f7c85f: mov rsi, rax
    rsi = v6866;

    // 0x140f7c862: sub rsi, rcx
    rsi = v6868;

    // 0x140f7c865: imul rsi, r9
    rsi = v6870;

    // 0x140f7c869: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3536;

    // 0x140f7c870: mov rdi, r11
    rdi = v6882;

    // 0x140f7c873: sub rdi, rcx
    rdi = v6884;

    // 0x140f7c879: sub r8, rcx
    r8 = v6852;

    // 0x140f7c87f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3575;

    // 0x140f7c886: add rcx, r10
    rcx = v6918;

    // 0x140f7c88c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5733;

    // 0x140f7c890: imul rdi, rsi
    rdi = v6894;

    // 0x140f7c89e: add rcx, r8
    rcx = v6958;

    // 0x140f7c8a8: or rdx, r9
    rdx = t92;

    // 0x140f7c8b5: imul rcx, rdx
    rcx = t93;

    // 0x140f7c8c3: add rdx, rcx
    rdx = t94;

    // 0x140f7c8c6: imul rdx, qword ptr [rbp - 0xd8]
    rdx = t95;

    // 0x140f7c8d5: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3152;

    // 0x140f7c8dc: sub rcx, r14
    rcx = t96;

    // 0x140f7c8e9: add rcx, rdx
    rcx = t97;

    // 0x140f7c8f0: sub rax, rbx
    rax = v6866;

    // 0x140f7c8f3: imul rax, r9
    rax = v7043;

    // 0x140f7c8f7: sub r11, rbx
    r11 = v6882;

    // 0x140f7c8fa: sub rcx, rbx
    rcx = v7031;

    // 0x140f7c8fd: add rbx, r10
    rbx = v6918;

    // 0x140f7c903: sub rcx, rax
    rcx = t98;

    // 0x140f7c909: imul r11, rsi
    r11 = v7079;

    // 0x140f7c90d: sub rcx, r11
    rcx = t99;

    // 0x140f7c917: add rbx, rcx
    rbx = v7123;

    // 0x140f7c92f: add rax, qword ptr [rbp - 0x60]
    rax = v7148;

    // 0x140f7c944: imul rax, qword ptr [rbp - 0x28]
    rax = t100;

    // 0x140f7c949: mov r8, qword ptr [rbp - 0x58]
    r8 = v6465;

    // 0x140f7c94d: sub r15, r8
    r15 = v6445;

    // 0x140f7c95a: add rcx, r15
    rcx = t101;

    // 0x140f7c95d: imul rcx, rsi
    rcx = v7193;

    // 0x140f7c961: sub r15, rcx
    r15 = t102;

    // 0x140f7c96e: add rdx, r15
    rdx = t103;

    // 0x140f7c975: add rax, qword ptr [rbp - 0x30]
    rax = t104;

    // 0x140f7c979: add rax, qword ptr [rbp - 0x20]
    rax = t105;

    // 0x140f7c97d: add rax, qword ptr [rbp - 0x18]
    rax = v7235;

    // 0x140f7c981: add rax, qword ptr [rbp - 0x68]
    rax = t106;

    // 0x140f7c985: add rax, r8
    rax = v7251;

    // 0x140f7c988: add rax, rcx
    rax = t107;

    // 0x140f7c98b: add rax, rdx
    rax = v7267;

    // 0x140f7c998: add rcx, rax
    rcx = t108;

    // 0x140f7c99b: add rcx, qword ptr [rbp - 0x40]
    rcx = t109;

    // 0x140f7c99f: mov r12, r13
    r12 = v6228;

    // 0x140f7c9a9: pop rbp
    rbp = v2057;

    // 0x1403a02a9: mov rsp, r12
    rsp = v7301;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6220;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6633;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6819;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6962;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7004;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7127;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v7359;

    // 0x1401c07ec: mov rsi, r8
    rsi = v7335;

    // 0x1401c07f4: mov r15, rcx
    r15 = v7329;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t4;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3118;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v7530;

    // 0x1401c0827: imul r8, rdx
    r8 = t110;

    // 0x1401c082b: mov r13, r8
    r13 = v7540;

    // 0x1401c082e: shr r13, 0x20
    r13 = t111;

    // 0x1401c0832: mov rcx, r8
    rcx = v7540;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t112;

    // 0x1401c0839: shr r13, cl
    r13 = t113;

    // 0x1401c083c: xor r13, r8
    r13 = t114;

    // 0x1401c083f: imul r13, rdx
    r13 = t115;

    // 0x1401c0843: xor r13, rbx
    r13 = t116;

    // 0x1401c0850: imul rcx, r13
    rcx = t117;

    // 0x1401c085e: xor r14, rcx
    r14 = t118;

    // 0x1401c0861: imul r14, rax
    r14 = t119;

    // 0x1401c086f: imul rax, r13
    rax = t120;

    // 0x1401c087a: neg rax
    rax = t121;

    // 0x1401c088b: imul rax, r13
    rax = t122;

    // 0x1401c0896: neg rax
    rax = t123;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t124;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t125;

    // 0x1401c08b8: xor rbp, rax
    rbp = t126;

    // 0x1401c08bb: mov r9, rcx
    r9 = v7622;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t127;

    // 0x1401c08d0: sub rax, r12
    rax = t128;

    // 0x1401c08d3: mov r8, rbp
    r8 = v7657;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t129;
    *(uint8_t*)0x7fff001fee4e = t130;
    *(uint8_t*)0x7fff001fee4d = t131;
    *(uint8_t*)0x7fff001fee4c = t132;
    *(uint8_t*)0x7fff001fee4b = t133;
    *(uint8_t*)0x7fff001fee4a = t134;
    *(uint8_t*)0x7fff001fee49 = t135;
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
    *(uint8_t*)0x7fff001fee77 = t136;
    *(uint8_t*)0x7fff001fee76 = t137;
    *(uint8_t*)0x7fff001fee75 = t138;
    *(uint8_t*)0x7fff001fee74 = t139;
    *(uint8_t*)0x7fff001fee73 = t140;
    *(uint8_t*)0x7fff001fee72 = t141;
    *(uint8_t*)0x7fff001fee71 = t142;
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
    *(uint8_t*)0x7fff001fee97 = t143;
    *(uint8_t*)0x7fff001fee96 = t144;
    *(uint8_t*)0x7fff001fee95 = t145;
    *(uint8_t*)0x7fff001fee94 = t146;
    *(uint8_t*)0x7fff001fee93 = t147;
    *(uint8_t*)0x7fff001fee92 = t148;
    *(uint8_t*)0x7fff001fee91 = t149;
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
    *(uint8_t*)0x7fff001feecf = t150;
    *(uint8_t*)0x7fff001feece = t151;
    *(uint8_t*)0x7fff001feecd = t152;
    *(uint8_t*)0x7fff001feecc = t153;
    *(uint8_t*)0x7fff001feecb = t154;
    *(uint8_t*)0x7fff001feeca = t155;
    *(uint8_t*)0x7fff001feec9 = t156;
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
    *(uint8_t*)0x7fff001fee27 = t157;
    *(uint8_t*)0x7fff001fee26 = t158;
    *(uint8_t*)0x7fff001fee25 = t159;
    *(uint8_t*)0x7fff001fee24 = t160;
    *(uint8_t*)0x7fff001fee23 = t161;
    *(uint8_t*)0x7fff001fee22 = t162;
    *(uint8_t*)0x7fff001fee21 = t163;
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
    *(uint8_t*)0x7fff001fef2f = t164;
    *(uint8_t*)0x7fff001fef2e = t165;
    *(uint8_t*)0x7fff001fef2d = t166;
    *(uint8_t*)0x7fff001fef2c = t167;
    *(uint8_t*)0x7fff001fef2b = t168;
    *(uint8_t*)0x7fff001fef2a = t169;
    *(uint8_t*)0x7fff001fef29 = t170;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t171;
    *(uint8_t*)0x7fff001fef3e = t172;
    *(uint8_t*)0x7fff001fef3d = t173;
    *(uint8_t*)0x7fff001fef3c = t174;
    *(uint8_t*)0x7fff001fef3b = t175;
    *(uint8_t*)0x7fff001fef3a = t176;
    *(uint8_t*)0x7fff001fef39 = t177;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t178;
    *(uint8_t*)0x7fff001fef46 = t179;
    *(uint8_t*)0x7fff001fef45 = t180;
    *(uint8_t*)0x7fff001fef44 = t181;
    *(uint8_t*)0x7fff001fef43 = t182;
    *(uint8_t*)0x7fff001fef42 = t183;
    *(uint8_t*)0x7fff001fef41 = t184;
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
    *(uint8_t*)0x7fff001fef67 = t185;
    *(uint8_t*)0x7fff001fef66 = t186;
    *(uint8_t*)0x7fff001fef65 = t187;
    *(uint8_t*)0x7fff001fef64 = t188;
    *(uint8_t*)0x7fff001fef63 = t189;
    *(uint8_t*)0x7fff001fef62 = t190;
    *(uint8_t*)0x7fff001fef61 = t191;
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
    *(uint8_t*)0x7fff001fef97 = t192;
    *(uint8_t*)0x7fff001fef96 = t193;
    *(uint8_t*)0x7fff001fef95 = t194;
    *(uint8_t*)0x7fff001fef94 = t195;
    *(uint8_t*)0x7fff001fef93 = t196;
    *(uint8_t*)0x7fff001fef92 = t197;
    *(uint8_t*)0x7fff001fef91 = t198;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t199;
    *(uint8_t*)0x7fff001fef9e = t200;
    *(uint8_t*)0x7fff001fef9d = t201;
    *(uint8_t*)0x7fff001fef9c = t202;
    *(uint8_t*)0x7fff001fef9b = t203;
    *(uint8_t*)0x7fff001fef9a = t204;
    *(uint8_t*)0x7fff001fef99 = t205;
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
    *(uint8_t*)0x7fff001fefb7 = t206;
    *(uint8_t*)0x7fff001fefb6 = t207;
    *(uint8_t*)0x7fff001fefb5 = t208;
    *(uint8_t*)0x7fff001fefb4 = t209;
    *(uint8_t*)0x7fff001fefb3 = t210;
    *(uint8_t*)0x7fff001fefb2 = t211;
    *(uint8_t*)0x7fff001fefb1 = t212;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14044c71b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414a25c6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414a25d7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f7bafd: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f7bb10: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x140f7bb26: cmp r10, rax
    *(bytes<0>*)<sym> = 0x77d49cbb96207d07;

    // 0x140f7bb39: cmp r10, rax
    *(bytes<0>*)<sym> = 0x77d49cbb96207d08;

    // 0x140f7bb81: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x4307e7f5cc06dc01;

    // 0x140f7bb95: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x4307e7f5cc06dc02;

    // 0x140f7bbcd: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x1114f737c794ba5f;

    // 0x140f7bbd0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140f7bbe1: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x1114f737c794ba60;

    // 0x140f7bbff: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x1f;
    *(uint8_t*)0x7fff001fedbe = 0x58;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x1f;
    *(uint8_t*)0x7fff001fedbb = 0x5a;
    *(uint8_t*)0x7fff001fedba = 0x67;
    *(uint8_t*)0x7fff001fedb9 = 0x98;
    *(uint64_t*)0x7fff001fedb8 = v3027;

    // 0x140f7bc18: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t213;
    *(uint8_t*)0x7fff001fed96 = t214;
    *(uint8_t*)0x7fff001fed95 = t215;
    *(uint8_t*)0x7fff001fed94 = t216;
    *(uint8_t*)0x7fff001fed93 = t217;
    *(uint8_t*)0x7fff001fed92 = t218;
    *(uint8_t*)0x7fff001fed91 = t219;
    *(uint64_t*)0x7fff001fed90 = v3058;

    // 0x140f7bc28: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t220;
    *(uint8_t*)0x7fff001fedde = t221;
    *(uint8_t*)0x7fff001feddd = t222;
    *(uint8_t*)0x7fff001feddc = t223;
    *(uint8_t*)0x7fff001feddb = t224;
    *(uint8_t*)0x7fff001fedda = t225;
    *(uint8_t*)0x7fff001fedd9 = t226;
    *(uint64_t*)0x7fff001fedd8 = v3075;

    // 0x140f7bc44: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t227;
    *(uint8_t*)0x7fff001fed66 = t228;
    *(uint8_t*)0x7fff001fed65 = t229;
    *(uint8_t*)0x7fff001fed64 = t230;
    *(uint8_t*)0x7fff001fed63 = t231;
    *(uint8_t*)0x7fff001fed62 = t232;
    *(uint8_t*)0x7fff001fed61 = t233;
    *(uint64_t*)0x7fff001fed60 = v3092;

    // 0x140f7bc53: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3105;

    // 0x140f7bc5f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t234;
    *(uint8_t*)0x7fff001fed5e = t235;
    *(uint8_t*)0x7fff001fed5d = t236;
    *(uint8_t*)0x7fff001fed5c = t237;
    *(uint8_t*)0x7fff001fed5b = t238;
    *(uint8_t*)0x7fff001fed5a = t239;
    *(uint8_t*)0x7fff001fed59 = t240;
    *(uint64_t*)0x7fff001fed58 = v3118;

    // 0x140f7bc66: mov edi, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t241;

    // 0x140f7bc6e: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
    *(uint32_t*)0x7fff001fee20 = v3131;

    // 0x140f7bc71: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140f7bc80: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t242;
    *(uint8_t*)0x7fff001fed56 = t243;
    *(uint8_t*)0x7fff001fed55 = t244;
    *(uint8_t*)0x7fff001fed54 = t245;
    *(uint8_t*)0x7fff001fed53 = t246;
    *(uint8_t*)0x7fff001fed52 = t247;
    *(uint8_t*)0x7fff001fed51 = t248;
    *(uint64_t*)0x7fff001fed50 = v3152;

    // 0x140f7bc8b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3165;

    // 0x140f7bd04: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001ff03f = t234;
    *(uint8_t*)0x7fff001ff03e = t235;
    *(uint8_t*)0x7fff001ff03d = t236;
    *(uint8_t*)0x7fff001ff03c = t237;
    *(uint8_t*)0x7fff001ff03b = t238;
    *(uint8_t*)0x7fff001ff03a = t239;
    *(uint8_t*)0x7fff001ff039 = t240;
    *(uint64_t*)0x7fff001ff038 = v3118;

    // 0x140f7bdaa: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x5e;
    *(uint8_t*)0x7fff001fed76 = 0xca;
    *(uint8_t*)0x7fff001fed75 = 0x11;
    *(uint8_t*)0x7fff001fed74 = 0x9b;
    *(uint8_t*)0x7fff001fed73 = 0x71;
    *(uint8_t*)0x7fff001fed72 = 0x9;
    *(uint8_t*)0x7fff001fed71 = 0x68;
    *(uint64_t*)0x7fff001fed70 = v3485;

    // 0x140f7bdbe: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x6;
    *(uint8_t*)0x7fff001fed86 = 0xb7;
    *(uint8_t*)0x7fff001fed85 = 0x4b;
    *(uint8_t*)0x7fff001fed84 = 0x75;
    *(uint8_t*)0x7fff001fed83 = 0x3f;
    *(uint8_t*)0x7fff001fed82 = 0xdf;
    *(uint8_t*)0x7fff001fed81 = 0xe9;
    *(uint64_t*)0x7fff001fed80 = v3481;

    // 0x140f7bdd5: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xaa;
    *(uint8_t*)0x7fff001fed6e = 0x81;
    *(uint8_t*)0x7fff001fed6d = 0xd9;
    *(uint8_t*)0x7fff001fed6c = 0x4a;
    *(uint8_t*)0x7fff001fed6b = 0x5c;
    *(uint8_t*)0x7fff001fed6a = 0x37;
    *(uint8_t*)0x7fff001fed69 = 0xa3;
    *(uint64_t*)0x7fff001fed68 = v3536;

    // 0x140f7bdf7: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x55;
    *(uint8_t*)0x7fff001fed7e = 0x7e;
    *(uint8_t*)0x7fff001fed7d = 0x26;
    *(uint8_t*)0x7fff001fed7c = 0xb5;
    *(uint8_t*)0x7fff001fed7b = 0xa3;
    *(uint8_t*)0x7fff001fed7a = 0xc8;
    *(uint8_t*)0x7fff001fed79 = 0x5c;
    *(uint64_t*)0x7fff001fed78 = v3575;

    // 0x140f7be0b: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3602;

    // 0x140f7be70: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3732;

    // 0x140f7bea5: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3654;

    // 0x140f7bee6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3883;

    // 0x140f7bf06: sub edi, eax
    *(bytes<0>*)<sym> = t249;

    // 0x140f7bf08: add edi, 0x7f7eda31
    *(bytes<0>*)<sym> = t250;

    // 0x140f7bf11: add edi, eax
    *(bytes<0>*)<sym> = t251;

    // 0x140f7bf6a: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2920;

    // 0x140f7bf75: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v4076;

    // 0x140f7bf89: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4105;

    // 0x140f7c01e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4271;

    // 0x140f7c0dd: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4265;

    // 0x140f7c0f4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4524;

    // 0x140f7c128: mov qword ptr [r12 + rcx], r9
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3602;

    // 0x140f7c142: cmp rdx, rax
    *(bytes<0>*)<sym> = t252;

    // 0x140f7c178: mov dword ptr [r8 + rcx], edi
    *(uint8_t*)0x7fff001ff023 = t253;
    *(uint8_t*)0x7fff001ff022 = t254;
    *(uint8_t*)0x7fff001ff021 = t255;
    *(uint8_t*)0x7fff001ff020 = t256;
    *(uint32_t*)0x7fff001ff020 = v3953;

    // 0x140f7c17c: and r9d, r14d
    *(bytes<0>*)<sym> = t257;

    // 0x140f7c17f: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t258;
    *(uint8_t*)0x7fff001fee0e = t259;
    *(uint8_t*)0x7fff001fee0d = t260;
    *(uint8_t*)0x7fff001fee0c = t261;
    *(uint8_t*)0x7fff001fee0b = t262;
    *(uint8_t*)0x7fff001fee0a = t263;
    *(uint8_t*)0x7fff001fee09 = t264;
    *(uint64_t*)0x7fff001fee08 = v4697;

    // 0x140f7c20f: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x46;

    // 0x140f7c21c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4883;

    // 0x140f7c275: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9978eefdbd81c534;

    // 0x140f7c2ab: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5052;

    // 0x140f7c2b9: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0xd4;
    *(uint8_t*)0x7fff001fed9e = 0x6c;
    *(uint8_t*)0x7fff001fed9d = 0x1a;
    *(uint8_t*)0x7fff001fed9c = 0xdc;
    *(uint8_t*)0x7fff001fed9b = 0x66;
    *(uint8_t*)0x7fff001fed9a = 0x9e;
    *(uint8_t*)0x7fff001fed99 = 0x21;
    *(uint64_t*)0x7fff001fed98 = v5081;

    // 0x140f7c384: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0xd8;
    *(uint8_t*)0x7fff001fedb6 = 0xf0;
    *(uint8_t*)0x7fff001fedb5 = 0xda;
    *(uint8_t*)0x7fff001fedb4 = 0x3b;
    *(uint8_t*)0x7fff001fedb3 = 0x2f;
    *(uint8_t*)0x7fff001fedb2 = 0x27;
    *(uint8_t*)0x7fff001fedb1 = 0x17;
    *(uint64_t*)0x7fff001fedb0 = v4864;

    // 0x140f7c3a2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5358;

    // 0x140f7c3e4: mov qword ptr [r9 + rcx], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v5428;

    // 0x140f7c402: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5468;

    // 0x140f7c417: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5492;

    // 0x140f7c4dd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5733;

    // 0x140f7c4f5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6379d8759a7b5210;

    // 0x140f7c53a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x70e593bfe9e634db;

    // 0x140f7c579: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x45b800b5748e81a3;

    // 0x140f7c5ef: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t265;
    *(uint8_t*)0x7fff001fedf6 = t266;
    *(uint8_t*)0x7fff001fedf5 = t267;
    *(uint8_t*)0x7fff001fedf4 = t268;
    *(uint8_t*)0x7fff001fedf3 = t269;
    *(uint8_t*)0x7fff001fedf2 = t270;
    *(uint8_t*)0x7fff001fedf1 = t271;
    *(uint64_t*)0x7fff001fedf0 = v6076;

    // 0x140f7c5fb: mov eax, ebx
    *(bytes<0>*)<sym> = t272;

    // 0x140f7c622: or qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0xfe;
    *(uint8_t*)0x7fff001fedfe = 0xfb;
    *(uint8_t*)0x7fff001fedfd = 0xdf;
    *(uint8_t*)0x7fff001fedfc = 0xfb;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xef;
    *(uint8_t*)0x7fff001fedf9 = 0xfe;
    *(uint64_t*)0x7fff001fedf8 = 0xfefbdffbffeffeef;

    // 0x140f7c648: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t273;
    *(uint8_t*)0x7fff001fee46 = t274;
    *(uint8_t*)0x7fff001fee45 = t275;
    *(uint8_t*)0x7fff001fee44 = t276;
    *(uint8_t*)0x7fff001fee43 = t277;
    *(uint8_t*)0x7fff001fee42 = t278;
    *(uint8_t*)0x7fff001fee41 = t279;
    *(uint64_t*)0x7fff001fee40 = v6084;

    // 0x140f7c64c: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6220;

    // 0x140f7c6be: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t280;
    *(uint8_t*)0x7fff001fee16 = t281;
    *(uint8_t*)0x7fff001fee15 = t282;
    *(uint8_t*)0x7fff001fee14 = t283;
    *(uint8_t*)0x7fff001fee13 = t284;
    *(uint8_t*)0x7fff001fee12 = t285;
    *(uint8_t*)0x7fff001fee11 = t286;
    *(uint64_t*)0x7fff001fee10 = v6334;

    // 0x140f7c6d2: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6372;

    // 0x140f7c6dd: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6395;

    // 0x140f7c6fc: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t287;
    *(uint8_t*)0x7fff001fedce = t288;
    *(uint8_t*)0x7fff001fedcd = t289;
    *(uint8_t*)0x7fff001fedcc = t290;
    *(uint8_t*)0x7fff001fedcb = t291;
    *(uint8_t*)0x7fff001fedca = t292;
    *(uint8_t*)0x7fff001fedc9 = t293;
    *(uint64_t*)0x7fff001fedc8 = v6430;

    // 0x140f7c718: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6465;

    // 0x140f7c795: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x16;
    *(uint8_t*)0x7fff001fee71 = 0xbf;
    *(uint64_t*)0x7fff001fee70 = v6633;

    // 0x140f7c82f: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x60;
    *(uint8_t*)0x7fff001fef2e = 0x80;
    *(uint8_t*)0x7fff001fef2d = 0xb0;
    *(uint8_t*)0x7fff001fef2c = 0x6f;
    *(uint8_t*)0x7fff001fef2b = 0x1d;
    *(uint8_t*)0x7fff001fef2a = 0x56;
    *(uint8_t*)0x7fff001fef29 = 0xd;
    *(uint64_t*)0x7fff001fef28 = v6819;

    // 0x140f7c8a1: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6962;

    // 0x140f7c8ce: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t294;
    *(uint8_t*)0x7fff001fef46 = t295;
    *(uint8_t*)0x7fff001fef45 = t296;
    *(uint8_t*)0x7fff001fef44 = t297;
    *(uint8_t*)0x7fff001fef43 = t298;
    *(uint8_t*)0x7fff001fef42 = t299;
    *(uint8_t*)0x7fff001fef41 = t300;
    *(uint64_t*)0x7fff001fef40 = v7004;

    // 0x140f7c91a: mov qword ptr [r13 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7127;

    // 0x140f7c933: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7156;

    // 0x1403a02ac: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x1403a02b1;

    // 0x1403a02b9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x1403a02bd;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t301;
    *(uint8_t*)0x7fff001feff6 = t302;
    *(uint8_t*)0x7fff001feff5 = t303;
    *(uint8_t*)0x7fff001feff4 = t304;
    *(uint8_t*)0x7fff001feff3 = t305;
    *(uint8_t*)0x7fff001feff2 = t306;
    *(uint8_t*)0x7fff001feff1 = t307;
    *(uint64_t*)0x7fff001feff0 = v7365;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t308;
    *(uint8_t*)0x7fff001fefee = t309;
    *(uint8_t*)0x7fff001fefed = t310;
    *(uint8_t*)0x7fff001fefec = t311;
    *(uint8_t*)0x7fff001fefeb = t312;
    *(uint8_t*)0x7fff001fefea = t313;
    *(uint8_t*)0x7fff001fefe9 = t314;
    *(uint64_t*)0x7fff001fefe8 = v7341;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t315;
    *(uint8_t*)0x7fff001fefe6 = t316;
    *(uint8_t*)0x7fff001fefe5 = t317;
    *(uint8_t*)0x7fff001fefe4 = t318;
    *(uint8_t*)0x7fff001fefe3 = t319;
    *(uint8_t*)0x7fff001fefe2 = t320;
    *(uint8_t*)0x7fff001fefe1 = t321;
    *(uint64_t*)0x7fff001fefe0 = v7363;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7339;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t322;
    *(uint8_t*)0x7fff001fefd6 = t323;
    *(uint8_t*)0x7fff001fefd5 = t324;
    *(uint8_t*)0x7fff001fefd4 = t325;
    *(uint8_t*)0x7fff001fefd3 = t326;
    *(uint8_t*)0x7fff001fefd2 = t327;
    *(uint8_t*)0x7fff001fefd1 = t328;
    *(uint64_t*)0x7fff001fefd0 = v7349;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t329;
    *(uint8_t*)0x7fff001fefce = t330;
    *(uint8_t*)0x7fff001fefcd = t331;
    *(uint8_t*)0x7fff001fefcc = t332;
    *(uint8_t*)0x7fff001fefcb = t333;
    *(uint8_t*)0x7fff001fefca = t334;
    *(uint8_t*)0x7fff001fefc9 = t335;
    *(uint64_t*)0x7fff001fefc8 = v7381;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t336;
    *(uint8_t*)0x7fff001fefc6 = t337;
    *(uint8_t*)0x7fff001fefc5 = t338;
    *(uint8_t*)0x7fff001fefc4 = t339;
    *(uint8_t*)0x7fff001fefc3 = t340;
    *(uint8_t*)0x7fff001fefc2 = t341;
    *(uint8_t*)0x7fff001fefc1 = t342;
    *(uint64_t*)0x7fff001fefc0 = v7371;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t343;
    *(uint8_t*)0x7fff001fefbe = t344;
    *(uint8_t*)0x7fff001fefbd = t345;
    *(uint8_t*)0x7fff001fefbc = t346;
    *(uint8_t*)0x7fff001fefbb = t347;
    *(uint8_t*)0x7fff001fefba = t348;
    *(uint8_t*)0x7fff001fefb9 = t349;
    *(uint64_t*)0x7fff001fefb8 = v7379;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v7385;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t350;
    *(uint8_t*)0xc7ac146427047829 = t350;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t351;
    *(uint8_t*)0xc7ac146427047829 = t351;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t352;
    *(uint8_t*)0xc7ac146427047829 = t352;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t353;
    *(uint8_t*)0xc7ac146427047829 = t353;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t354;
    *(uint8_t*)0xc7ac146427047829 = t354;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t355;
    *(uint8_t*)0xc7ac146427047829 = t355;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t356;
    *(uint8_t*)0xc7ac146427047829 = t356;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t357;
    *(uint8_t*)0xc7ac146427047829 = t357;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t358;
    *(uint8_t*)0xc7ac146427047829 = t358;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t359;
    *(uint8_t*)0xc7ac146427047829 = t359;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t360;
    *(uint8_t*)0xc7ac146427047829 = t360;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t361;
    *(uint8_t*)0xc7ac146427047829 = t361;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t362;
    *(uint8_t*)0xc7ac146427047829 = t362;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t363;
    *(uint8_t*)0xc7ac146427047829 = t363;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t364;
    *(uint8_t*)0xc7ac146427047829 = t364;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t365;
    *(uint8_t*)0xc7ac146427047829 = t365;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t366;
    *(uint8_t*)0xc7ac146427047829 = t366;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t367;
    *(uint8_t*)0xc7ac146427047829 = t367;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t368;
    *(uint8_t*)0xc7ac146427047829 = t368;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t369;
    *(uint8_t*)0xc7ac146427047829 = t369;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t370;
    *(uint8_t*)0xc7ac146427047829 = t370;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t371;
    *(uint8_t*)0xc7ac146427047829 = t371;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t372;
    *(uint8_t*)0xc7ac146427047829 = t372;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t373;
    *(uint8_t*)0xc7ac146427047829 = t373;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t374;
    *(uint8_t*)0xc7ac146427047829 = t374;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t375;
    *(uint8_t*)0xc7ac146427047829 = t375;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t376;
    *(uint8_t*)0xc7ac146427047829 = t376;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t377;
    *(uint8_t*)0xc7ac146427047829 = t377;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t378;
    *(uint8_t*)0xc7ac146427047829 = t378;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t379;
    *(uint8_t*)0xc7ac146427047829 = t379;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t380;
    *(uint8_t*)0xc7ac146427047829 = t380;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t381;
    *(uint8_t*)0xc7ac146427047829 = t381;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t382;
    *(uint8_t*)0xc7ac146427047829 = t382;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t383;
    *(uint8_t*)0xc7ac146427047829 = t383;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t384;
    *(uint8_t*)0xc7ac146427047829 = t384;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t385;
    *(uint8_t*)0xc7ac146427047829 = t385;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t386;
    *(uint8_t*)0xc7ac146427047829 = t386;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t387;
    *(uint8_t*)0xc7ac146427047829 = t387;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t388;
    *(uint8_t*)0xc7ac146427047829 = t388;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t389;
    *(uint8_t*)0xc7ac146427047829 = t389;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t390;
    *(uint8_t*)0xc7ac146427047829 = t390;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t391;
    *(uint8_t*)0xc7ac146427047829 = t391;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t392;
    *(uint8_t*)0xc7ac146427047829 = t392;
```

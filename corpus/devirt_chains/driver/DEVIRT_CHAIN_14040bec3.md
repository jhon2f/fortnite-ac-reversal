# Devirtualized pseudocode — chain driver_14040bec3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040bec3` |
| seed | `0xd91875fb04f30035` |
| insns_emulated | `3557` |
| expected_insns | `864` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a56` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 857 |
| raw mem_writes | 6302 |
| stmts after lifting | 2055 |
| constant-only writes before fold | 1256 |
| constant-only writes after fold  | 1256 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 655 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a58
```

## CSE common sub-expressions

```
    t1 = (v3361 ^ v3359)
    t2 = (v3365 * v3359)
    t3 = (v3376 >> 0x3c)
    t4 = (v3385 >> 0x20)
    t5 = (v3387 >> (zext<64>(extract<7:0>(v3378)) & 0x3f))
    t6 = (v3394 ^ v3372)
    t7 = (v3401 * v3359)
    t8 = (v3416 ^ v3414)
    t9 = (v3418 * v3414)
   t10 = (v3429 >> 0x3c)
   t11 = (v3438 >> 0x20)
   t12 = (v3440 >> (zext<64>(extract<7:0>(v3431)) & 0x3f))
   t13 = (v3447 ^ v3425)
   t14 = (v3454 * v3414)
   t15 = (v3461 ^ v3412)
   t16 = (v3474 ^ v3465)
   t17 = (v3485 ^ v3483)
   t18 = (v3498 * v3483)
   t19 = (v3509 >> 0x3c)
   t20 = (v3518 >> 0x20)
   t21 = (v3520 >> (zext<64>(extract<7:0>(v3511)) & 0x3f))
   t22 = (v3527 ^ v3505)
   t23 = (v3534 * v3483)
   t24 = (v3541 ^ v3472)
   t25 = (v3567 ^ v3565)
   t26 = (v3569 * v3565)
   t27 = (v3580 >> 0x3c)
   t28 = (v3589 >> 0x20)
   t29 = (v3591 >> (zext<64>(extract<7:0>(v3582)) & 0x3f))
   t30 = (v3605 ^ v3545)
   t31 = (v3607 | v3476)
   t32 = (v3598 ^ v3576)
   t33 = (v3621 * v3565)
   t34 = (v3628 ^ v3552)
   t35 = (v3639 ^ v3632)
   t36 = (v3641 | v3614)
   t37 = concat(0x0, ((v3671 == 1) ? 0x1 : 0x0))
   t38 = (v5617 ^ v5613)
   t39 = (v5619 * v5613)
   t40 = (v5630 >> 0x3c)
   t41 = (v5639 >> 0x20)
   t42 = (v5641 >> (zext<64>(extract<7:0>(v5632)) & 0x3f))
   t43 = (v5648 ^ v5626)
   t44 = (v5655 * v5613)
   t45 = (v5662 ^ v3472)
   t46 = (v5758 + v5710)
   t47 = (v5976 * v5615)
   t48 = (v6153 - v6151)
   t49 = (v6214 & v6226)
   t50 = (v6203 >> 0x25)
   t51 = zext<?>(v6258)
   t52 = zext<?>(v6274)
   t53 = zext<?>(v6298)
   t54 = (v6299 << 0x25)
   t55 = (v6321 - v6314)
   t56 = concat(extract<63:8>(v6235), 0x0)
   t57 = (v6524 & 0xffffffffffffff00)
   t58 = (v6533 | v6526)
   t59 = (v6542 * v6535)
   t60 = (v6548 * v6535)
   t61 = (v6550 + v6151)
   t62 = (v6585 + v6544)
   t63 = (v6642 * v6644)
   t64 = (v6773 + v5666)
   t65 = (v6874 + v6866)
   t66 = (v7257 * v7255)
   t67 = (v7263 >> 0x20)
   t68 = (v7272 >> 0x3c)
   t69 = (v7265 >> (zext<64>(extract<7:0>(v7274)) & 0x3f))
   t70 = (v7281 ^ v7259)
   t71 = (v7290 * v7255)
   t72 = (v7297 ^ v7251)
   t73 = (v7322 * v7301)
   t74 = -(v7324)
   t75 = (v7340 * v7301)
   t76 = (v7346 ^ v7251)
   t77 = (v7348 ^ v7342)
   t78 = (v7362 * v7301)
   t79 = (v7368 - v7364)
   t80 = extract<63:56>(v2048)
   t81 = extract<55:48>(v2048)
   t82 = extract<47:40>(v2048)
   t83 = extract<39:32>(v2048)
   t84 = extract<31:24>(v2048)
   t85 = extract<23:16>(v2048)
   t86 = extract<15:8>(v2048)
   t87 = extract<63:56>(v2050)
   t88 = extract<55:48>(v2050)
   t89 = extract<47:40>(v2050)
   t90 = extract<39:32>(v2050)
   t91 = extract<31:24>(v2050)
   t92 = extract<23:16>(v2050)
   t93 = extract<15:8>(v2050)
   t94 = extract<63:56>(v2054)
   t95 = extract<55:48>(v2054)
   t96 = extract<47:40>(v2054)
   t97 = extract<39:32>(v2054)
   t98 = extract<31:24>(v2054)
   t99 = extract<23:16>(v2054)
  t100 = extract<15:8>(v2054)
  t101 = extract<63:56>(v2058)
  t102 = extract<55:48>(v2058)
  t103 = extract<47:40>(v2058)
  t104 = extract<39:32>(v2058)
  t105 = extract<31:24>(v2058)
  t106 = extract<23:16>(v2058)
  t107 = extract<15:8>(v2058)
  t108 = extract<63:56>(v2056)
  t109 = extract<55:48>(v2056)
  t110 = extract<47:40>(v2056)
  t111 = extract<39:32>(v2056)
  t112 = extract<31:24>(v2056)
  t113 = extract<23:16>(v2056)
  t114 = extract<15:8>(v2056)
  t115 = extract<63:56>(v2051)
  t116 = extract<55:48>(v2051)
  t117 = extract<47:40>(v2051)
  t118 = extract<39:32>(v2051)
  t119 = extract<31:24>(v2051)
  t120 = extract<23:16>(v2051)
  t121 = extract<15:8>(v2051)
  t122 = extract<63:56>(v2053)
  t123 = extract<55:48>(v2053)
  t124 = extract<47:40>(v2053)
  t125 = extract<39:32>(v2053)
  t126 = extract<31:24>(v2053)
  t127 = extract<23:16>(v2053)
  t128 = extract<15:8>(v2053)
  t129 = extract<63:56>(v2055)
  t130 = extract<55:48>(v2055)
  t131 = extract<47:40>(v2055)
  t132 = extract<39:32>(v2055)
  t133 = extract<31:24>(v2055)
  t134 = extract<23:16>(v2055)
  t135 = extract<15:8>(v2055)
  t136 = extract<63:56>(v2057)
  t137 = extract<55:48>(v2057)
  t138 = extract<47:40>(v2057)
  t139 = extract<39:32>(v2057)
  t140 = extract<31:24>(v2057)
  t141 = extract<23:16>(v2057)
  t142 = extract<15:8>(v2057)
  t143 = extract<63:56>(v2403)
  t144 = extract<55:48>(v2403)
  t145 = extract<47:40>(v2403)
  t146 = extract<39:32>(v2403)
  t147 = extract<31:24>(v2403)
  t148 = extract<23:16>(v2403)
  t149 = extract<15:8>(v2403)
  t150 = extract<63:56>(v2059)
  t151 = extract<55:48>(v2059)
  t152 = extract<47:40>(v2059)
  t153 = extract<39:32>(v2059)
  t154 = extract<31:24>(v2059)
  t155 = extract<23:16>(v2059)
  t156 = extract<15:8>(v2059)
  t157 = extract<63:56>(v2049)
  t158 = extract<55:48>(v2049)
  t159 = extract<47:40>(v2049)
  t160 = extract<39:32>(v2049)
  t161 = extract<31:24>(v2049)
  t162 = extract<23:16>(v2049)
  t163 = extract<15:8>(v2049)
  t164 = extract<63:56>(v3363)
  t165 = extract<55:48>(v3363)
  t166 = extract<47:40>(v3363)
  t167 = extract<39:32>(v3363)
  t168 = extract<31:24>(v3363)
  t169 = extract<23:16>(v3363)
  t170 = extract<15:8>(v3363)
  t171 = extract<63:56>(v3472)
  t172 = extract<55:48>(v3472)
  t173 = extract<47:40>(v3472)
  t174 = extract<39:32>(v3472)
  t175 = extract<31:24>(v3472)
  t176 = extract<23:16>(v3472)
  t177 = extract<15:8>(v3472)
  t178 = extract<63:56>(v4159)
  t179 = extract<55:48>(v4159)
  t180 = extract<47:40>(v4159)
  t181 = extract<39:32>(v4159)
  t182 = extract<31:24>(v4159)
  t183 = extract<23:16>(v4159)
  t184 = extract<15:8>(v4159)
  t185 = extract<63:56>(v4187)
  t186 = extract<55:48>(v4187)
  t187 = extract<47:40>(v4187)
  t188 = extract<39:32>(v4187)
  t189 = extract<31:24>(v4187)
  t190 = extract<23:16>(v4187)
  t191 = extract<15:8>(v4187)
  t192 = extract<63:56>(v4200)
  t193 = extract<55:48>(v4200)
  t194 = extract<47:40>(v4200)
  t195 = extract<39:32>(v4200)
  t196 = extract<31:24>(v4200)
  t197 = extract<23:16>(v4200)
  t198 = extract<15:8>(v4200)
  t199 = extract<63:56>(v4215)
  t200 = extract<55:48>(v4215)
  t201 = extract<47:40>(v4215)
  t202 = extract<39:32>(v4215)
  t203 = extract<31:24>(v4215)
  t204 = extract<23:16>(v4215)
  t205 = extract<15:8>(v4215)
  t206 = extract<63:56>(v4230)
  t207 = extract<55:48>(v4230)
  t208 = extract<47:40>(v4230)
  t209 = extract<39:32>(v4230)
  t210 = extract<31:24>(v4230)
  t211 = extract<23:16>(v4230)
  t212 = extract<15:8>(v4230)
  t213 = extract<63:56>(v4243)
  t214 = extract<55:48>(v4243)
  t215 = extract<47:40>(v4243)
  t216 = extract<39:32>(v4243)
  t217 = extract<31:24>(v4243)
  t218 = extract<23:16>(v4243)
  t219 = extract<15:8>(v4243)
  t220 = extract<63:56>(v4256)
  t221 = extract<55:48>(v4256)
  t222 = extract<47:40>(v4256)
  t223 = extract<39:32>(v4256)
  t224 = extract<31:24>(v4256)
  t225 = extract<23:16>(v4256)
  t226 = extract<15:8>(v4256)
  t227 = extract<63:56>(v4817)
  t228 = extract<55:48>(v4817)
  t229 = extract<47:40>(v4817)
  t230 = extract<39:32>(v4817)
  t231 = extract<31:24>(v4817)
  t232 = extract<23:16>(v4817)
  t233 = extract<15:8>(v4817)
  t234 = extract<63:56>(v5666)
  t235 = extract<55:48>(v5666)
  t236 = extract<47:40>(v5666)
  t237 = extract<39:32>(v5666)
  t238 = extract<31:24>(v5666)
  t239 = extract<23:16>(v5666)
  t240 = extract<15:8>(v5666)
  t241 = extract<63:56>(v6167)
  t242 = extract<55:48>(v6167)
  t243 = extract<47:40>(v6167)
  t244 = extract<39:32>(v6167)
  t245 = extract<31:24>(v6167)
  t246 = extract<23:16>(v6167)
  t247 = extract<15:8>(v6167)
  t248 = extract<63:56>(v6186)
  t249 = extract<55:48>(v6186)
  t250 = extract<47:40>(v6186)
  t251 = extract<39:32>(v6186)
  t252 = extract<31:24>(v6186)
  t253 = extract<23:16>(v6186)
  t254 = extract<15:8>(v6186)
  t255 = extract<31:0>(v6242)
  t256 = (extract<31:0>(v6242) + zext<?>(v6268))
  t257 = (v6274 - (v6258 + zext<?>(v6292)))
  t258 = extract<63:56>(v6335)
  t259 = extract<55:48>(v6335)
  t260 = extract<47:40>(v6335)
  t261 = extract<39:32>(v6335)
  t262 = extract<31:24>(v6335)
  t263 = extract<23:16>(v6335)
  t264 = extract<15:8>(v6335)
  t265 = extract<63:56>(v6589)
  t266 = extract<55:48>(v6589)
  t267 = extract<47:40>(v6589)
  t268 = extract<39:32>(v6589)
  t269 = extract<31:24>(v6589)
  t270 = extract<23:16>(v6589)
  t271 = extract<15:8>(v6589)
  t272 = extract<63:56>(v7129)
  t273 = extract<55:48>(v7129)
  t274 = extract<47:40>(v7129)
  t275 = extract<39:32>(v7129)
  t276 = extract<31:24>(v7129)
  t277 = extract<23:16>(v7129)
  t278 = extract<15:8>(v7129)
  t279 = extract<63:56>(v7137)
  t280 = extract<55:48>(v7137)
  t281 = extract<47:40>(v7137)
  t282 = extract<39:32>(v7137)
  t283 = extract<31:24>(v7137)
  t284 = extract<23:16>(v7137)
  t285 = extract<15:8>(v7137)
  t286 = extract<63:56>(v7169)
  t287 = extract<55:48>(v7169)
  t288 = extract<47:40>(v7169)
  t289 = extract<39:32>(v7169)
  t290 = extract<31:24>(v7169)
  t291 = extract<23:16>(v7169)
  t292 = extract<15:8>(v7169)
  t293 = extract<63:56>(v7167)
  t294 = extract<55:48>(v7167)
  t295 = extract<47:40>(v7167)
  t296 = extract<39:32>(v7167)
  t297 = extract<31:24>(v7167)
  t298 = extract<23:16>(v7167)
  t299 = extract<15:8>(v7167)
  t300 = extract<7:0>(v7315)
  t301 = (0x2 * extract<7:0>(v7315))
  t302 = (0x3 * extract<7:0>(v7315))
  t303 = (0x4 * extract<7:0>(v7315))
  t304 = (0x5 * extract<7:0>(v7315))
  t305 = (0x6 * extract<7:0>(v7315))
  t306 = (0x7 * extract<7:0>(v7315))
  t307 = (0x8 * extract<7:0>(v7315))
  t308 = (0x9 * extract<7:0>(v7315))
  t309 = (0xa * extract<7:0>(v7315))
  t310 = (0xb * extract<7:0>(v7315))
  t311 = (0xc * extract<7:0>(v7315))
  t312 = (0xd * extract<7:0>(v7315))
  t313 = (0xe * extract<7:0>(v7315))
  t314 = (0xf * extract<7:0>(v7315))
  t315 = (0x10 * extract<7:0>(v7315))
  t316 = (0x11 * extract<7:0>(v7315))
  t317 = (0x12 * extract<7:0>(v7315))
  t318 = (0x13 * extract<7:0>(v7315))
  t319 = (0x14 * extract<7:0>(v7315))
  t320 = (0x15 * extract<7:0>(v7315))
  t321 = (0x16 * extract<7:0>(v7315))
  t322 = (0x17 * extract<7:0>(v7315))
  t323 = (0x18 * extract<7:0>(v7315))
  t324 = (0x19 * extract<7:0>(v7315))
  t325 = (0x1a * extract<7:0>(v7315))
  t326 = (0x1b * extract<7:0>(v7315))
  t327 = (0x1c * extract<7:0>(v7315))
  t328 = (0x1d * extract<7:0>(v7315))
  t329 = (0x1e * extract<7:0>(v7315))
  t330 = (0x1f * extract<7:0>(v7315))
  t331 = (0x20 * extract<7:0>(v7315))
  t332 = (0x21 * extract<7:0>(v7315))
  t333 = (0x22 * extract<7:0>(v7315))
  t334 = (0x23 * extract<7:0>(v7315))
  t335 = (0x24 * extract<7:0>(v7315))
  t336 = (0x25 * extract<7:0>(v7315))
  t337 = (0x26 * extract<7:0>(v7315))
  t338 = (0x27 * extract<7:0>(v7315))
  t339 = (0x28 * extract<7:0>(v7315))
  t340 = (0x29 * extract<7:0>(v7315))
  t341 = (0x2a * extract<7:0>(v7315))
  t342 = (0x2b * extract<7:0>(v7315))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14135d88b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141aa11ea: mov rbp, rsp
    rbp = v2770;

    // 0x141aa11f9: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141aa1205: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141aa1242: mov r9, rcx
    r9 = v2865;

    // 0x141aa126e: add r8, rcx
    r8 = v2923;

    // 0x141aa128b: mov r10, rcx
    r10 = v2978;

    // 0x141aa12b2: mov r8, rsi
    r8 = v2792;

    // 0x141aa12bc: mov rcx, r8
    rcx = v3034;

    // 0x141aa12c3: mov rax, r8
    rax = v3034;

    // 0x141aa12da: mov r9, rsi
    r9 = v2792;

    // 0x141aa12e4: mov rcx, r9
    rcx = v3081;

    // 0x141aa12eb: mov rdx, r9
    rdx = v3081;

    // 0x141aa1324: mov r8, rsi
    r8 = v2792;

    // 0x141aa132e: mov rcx, r8
    rcx = v3172;

    // 0x141aa1335: mov r9, r8
    r9 = v3172;

    // 0x141aa1371: mov r9, rsi
    r9 = v2792;

    // 0x141aa137b: mov rcx, r9
    rcx = v3281;

    // 0x141aa1382: mov r11, r9
    r11 = v3281;

    // 0x141aa13ae: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141aa13bd: mov r11, rcx
    r11 = v3357;

    // 0x141aa13c0: mov rdx, rcx
    rdx = v3357;

    // 0x141aa13c3: xor r11, rax
    r11 = t1;

    // 0x141aa13c6: imul r11, rax
    r11 = t2;

    // 0x141aa13ca: mov rcx, r11
    rcx = v3372;

    // 0x141aa13cd: shr rcx, 0x3c
    rcx = t3;

    // 0x141aa13d1: mov rbx, r11
    rbx = v3372;

    // 0x141aa13d4: shr rbx, 0x20
    rbx = t4;

    // 0x141aa13d8: shr rbx, cl
    rbx = t5;

    // 0x141aa13db: xor rbx, r11
    rbx = t6;

    // 0x141aa13de: imul rbx, rax
    rbx = t7;

    // 0x141aa13e2: mov r14, rbx
    r14 = v3408;

    // 0x141aa13ef: mov r11, rdx
    r11 = v3363;

    // 0x141aa13f2: xor r11, rax
    r11 = t8;

    // 0x141aa13f5: imul r11, rax
    r11 = t9;

    // 0x141aa13f9: mov rcx, r11
    rcx = v3425;

    // 0x141aa13fc: shr rcx, 0x3c
    rcx = t10;

    // 0x141aa1400: mov rbx, r11
    rbx = v3425;

    // 0x141aa1403: shr rbx, 0x20
    rbx = t11;

    // 0x141aa1407: shr rbx, cl
    rbx = t12;

    // 0x141aa140a: xor rbx, r11
    rbx = t13;

    // 0x141aa140d: imul rbx, rax
    rbx = t14;

    // 0x141aa1411: xor rbx, r14
    rbx = t15;

    // 0x141aa1414: mov r15, r14
    r15 = v3412;

    // 0x141aa1421: xor rax, rbx
    rax = t16;

    // 0x141aa142e: mov r14, rdx
    r14 = v3363;

    // 0x141aa1435: xor r14, rbx
    r14 = t17;

    // 0x141aa1438: imul r14, rbx
    r14 = t18;

    // 0x141aa143c: mov rcx, r14
    rcx = v3505;

    // 0x141aa143f: shr rcx, 0x3c
    rcx = t19;

    // 0x141aa1443: mov r11, r14
    r11 = v3505;

    // 0x141aa1446: shr r11, 0x20
    r11 = t20;

    // 0x141aa144a: shr r11, cl
    r11 = t21;

    // 0x141aa144d: xor r11, r14
    r11 = t22;

    // 0x141aa1450: imul r11, rbx
    r11 = t23;

    // 0x141aa1454: xor r11, r15
    r11 = t24;

    // 0x141aa1457: mov r13, r15
    r13 = v3472;

    // 0x141aa1468: mov r14, rdx
    r14 = v3363;

    // 0x141aa146b: xor r14, rbx
    r14 = t25;

    // 0x141aa146e: imul r14, rbx
    r14 = t26;

    // 0x141aa1472: mov rcx, r14
    rcx = v3576;

    // 0x141aa1475: shr rcx, 0x3c
    rcx = t27;

    // 0x141aa1479: mov r15, r14
    r15 = v3576;

    // 0x141aa147c: shr r15, 0x20
    r15 = t28;

    // 0x141aa1480: shr r15, cl
    r15 = t29;

    // 0x141aa148d: xor rcx, r11
    rcx = t30;

    // 0x141aa1490: or rcx, rax
    rcx = t31;

    // 0x141aa1493: xor r15, r14
    r15 = t32;

    // 0x141aa1496: imul r15, rbx
    r15 = t33;

    // 0x141aa149a: xor r15, r13
    r15 = t34;

    // 0x141aa14a7: xor r11, r15
    r11 = t35;

    // 0x141aa14ad: mov r8, qword ptr [rbp - 0x20]
    r8 = v2807;

    // 0x141aa14b6: or r11, rcx
    r11 = t36;

    // 0x141aa14b9: sete dl
    rdx = t37;

    // 0x141aa14c6: mov rbx, rsi
    rbx = v2792;

    // 0x141aa14d0: mov rcx, rbx
    rcx = v3686;

    // 0x141aa14d7: mov r14, rbx
    r14 = v3686;

    // 0x141aa14e8: mov r15, r14
    r15 = v3722;

    // 0x141aa14f5: mov rbx, rsi
    rbx = v2792;

    // 0x141aa14f8: mov r13, rsi
    r13 = v2792;

    // 0x141aa1502: mov rcx, rbx
    rcx = v3741;

    // 0x141aa1509: mov r14, rbx
    r14 = v3741;

    // 0x141aa151a: mov rsi, r15
    rsi = v3726;

    // 0x141aa1537: mov r15, r13
    r15 = v3732;

    // 0x141aa1548: mov rcx, r15
    rcx = v3821;

    // 0x141aa154f: mov rbx, r15
    rbx = v3821;

    // 0x141aa1574: mov r15, r13
    r15 = v3732;

    // 0x141aa157e: mov rcx, r15
    rcx = v3890;

    // 0x141aa1585: mov r10, r12
    r10 = v2673;

    // 0x141aa1588: mov r12, r15
    r12 = v3890;

    // 0x141aa15b9: mov r14, qword ptr [rbp - 0x38]
    r14 = v2978;

    // 0x141aa15c4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3010;

    // 0x141aa15ca: mov r15, r8
    r15 = v3650;

    // 0x141aa15d8: or r9, qword ptr [rbp - 0x18]
    r9 = v3355;

    // 0x141aa15f9: mov rcx, rsi
    rcx = v4045;

    // 0x141aa15fc: or rcx, rax
    rcx = v4058;

    // 0x141aa1606: mov rax, qword ptr [rbp - 0x70]
    rax = v2835;

    // 0x141aa160a: or rax, rdx
    rax = v4091;

    // 0x141aa1611: or rdi, rcx
    rdi = v4020;

    // 0x141aa1614: or rdi, rbx
    rdi = v4111;

    // 0x141aa1617: or rdi, rax
    rdi = v4118;

    // 0x141aa1624: imul rax, rdi
    rax = v4132;

    // 0x141aa163c: imul rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x141aa1648: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x141aa1652: mov rax, qword ptr [r10 + 0x30]
    rax = v2050;

    // 0x141aa165d: mov rax, qword ptr [r10 + 0x88]
    rax = v2058;

    // 0x141aa166b: mov r13, qword ptr [r10 + 0xa8]
    r13 = v2315;

    // 0x141aa1672: mov rax, qword ptr [r10 + 0xe8]
    rax = v2051;

    // 0x141aa1680: mov r8, qword ptr [r10 + 0xf0]
    r8 = v2406;

    // 0x141aa1687: mov rax, qword ptr [r10 + 0x120]
    rax = v2057;

    // 0x141aa1695: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x141aa16a3: mov rax, qword ptr [r10 + 0x170]
    rax = v2049;

    // 0x141aa16bb: mov rcx, qword ptr [rbp - 8]
    rcx = v2931;

    // 0x141aa16d7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2882;

    // 0x141aa16eb: mov r9, qword ptr [rbp - 0x10]
    r9 = v2865;

    // 0x141aa16f7: add rax, rcx
    rax = v4321;

    // 0x141aa1723: mov rcx, rax
    rcx = v4363;

    // 0x141aa173d: add rbx, rsi
    rbx = v4395;

    // 0x141aa1771: sub rax, rdi
    rax = v4451;

    // 0x141aa1788: add rsi, rdi
    rsi = v4481;

    // 0x141aa178b: add rsi, rcx
    rsi = v4489;

    // 0x141aa1793: mov rcx, r8
    rcx = v4228;

    // 0x141aa179d: mov r12, r8
    r12 = v4228;

    // 0x141aa17b1: mov rdx, r9
    rdx = v4543;

    // 0x141aa17bf: mov rax, rdi
    rax = v4556;

    // 0x141aa17d1: add rax, r8
    rax = v4569;

    // 0x141aa17d4: mov r10, rax
    r10 = v4584;

    // 0x141aa17d7: add rax, rdx
    rax = v4549;

    // 0x141aa17f4: mov r14, rax
    r14 = v4594;

    // 0x141aa17fa: mov r15, rax
    r15 = v4594;

    // 0x141aa17fd: add rax, r8
    rax = v4618;

    // 0x141aa1800: add r14, r14
    r14 = v4622;

    // 0x141aa1803: mov r11, rax
    r11 = v4631;

    // 0x141aa1806: sub rax, r14
    rax = v4631;

    // 0x141aa184f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4228;

    // 0x141aa1865: mov r9, rdx
    r9 = v4611;

    // 0x141aa1885: mov r10, qword ptr [rbp - 0x98]
    r10 = v4243;

    // 0x141aa18c6: mov rax, r9
    rax = v4913;

    // 0x141aa18e6: mov r15, qword ptr [rbp - 0x10]
    r15 = v2865;

    // 0x141aa18ee: add rax, rcx
    rax = v4961;

    // 0x141aa1909: mov r9, qword ptr [rbp - 0x20]
    r9 = v2807;

    // 0x141aa194a: mov rax, qword ptr [rbp - 0x30]
    rax = v4339;

    // 0x141aa194e: mov rdi, rax
    rdi = v5055;

    // 0x141aa1951: xor rdi, rsi
    rdi = v5053;

    // 0x141aa1958: mov rcx, rdi
    rcx = v5066;

    // 0x141aa195f: mov rdx, rdi
    rdx = v5066;

    // 0x141aa1973: mov r11, rax
    r11 = v5055;

    // 0x141aa1976: mov r14, rax
    r14 = v5055;

    // 0x141aa1979: xor r11, r8
    r11 = v5095;

    // 0x141aa1980: mov rcx, r11
    rcx = v5108;

    // 0x141aa1987: mov rax, r11
    rax = v5108;

    // 0x141aa19b9: mov rsi, r14
    rsi = v5099;

    // 0x141aa19bc: xor rsi, rdx
    rsi = v5176;

    // 0x141aa19c3: mov rcx, rsi
    rcx = v5187;

    // 0x141aa19ca: mov rdi, rsi
    rdi = v5187;

    // 0x141aa19f5: mov rdi, r14
    rdi = v5099;

    // 0x141aa19f8: xor rdi, rdx
    rdi = v5243;

    // 0x141aa19ff: mov rcx, rdi
    rcx = v5254;

    // 0x141aa1a06: mov r11, rdi
    r11 = v5254;

    // 0x141aa1a39: mov rdi, r14
    rdi = v5099;

    // 0x141aa1a3c: xor rdi, rsi
    rdi = v5326;

    // 0x141aa1a43: mov rcx, rdi
    rcx = v5337;

    // 0x141aa1a4a: mov r11, rdi
    r11 = v5337;

    // 0x141aa1a79: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3239;

    // 0x141aa1a85: mov rax, r9
    rax = v4998;

    // 0x141aa1a95: mov rdi, r15
    rdi = v4969;

    // 0x141aa1aa2: sub rax, r8
    rax = v5455;

    // 0x141aa1aa9: mov r14, rdx
    r14 = v5446;

    // 0x141aa1ab5: mov rsi, rdx
    rsi = v5485;

    // 0x141aa1ac2: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3732;

    // 0x141aa1ac9: mov rdx, r15
    rdx = v5491;

    // 0x141aa1ad3: mov rcx, rdx
    rcx = v5502;

    // 0x141aa1ada: mov r13, rdx
    r13 = v5502;

    // 0x141aa1afc: add rax, r8
    rax = v5425;

    // 0x141aa1aff: mov rcx, r13
    rcx = v5566;

    // 0x141aa1b02: sub rcx, rax
    rcx = v5581;

    // 0x141aa1b16: add rdx, rax
    rdx = v5573;

    // 0x141aa1b23: mov r12, qword ptr [rbp - 0x60]
    r12 = v3363;

    // 0x141aa1b27: mov rdi, r12
    rdi = v5615;

    // 0x141aa1b2a: xor rdi, rax
    rdi = t38;

    // 0x141aa1b2d: imul rdi, rax
    rdi = t39;

    // 0x141aa1b31: mov rcx, rdi
    rcx = v5626;

    // 0x141aa1b34: shr rcx, 0x3c
    rcx = t40;

    // 0x141aa1b38: mov rsi, rdi
    rsi = v5626;

    // 0x141aa1b3b: shr rsi, 0x20
    rsi = t41;

    // 0x141aa1b3f: shr rsi, cl
    rsi = t42;

    // 0x141aa1b42: xor rsi, rdi
    rsi = t43;

    // 0x141aa1b45: imul rsi, rax
    rsi = t44;

    // 0x141aa1b49: xor rsi, qword ptr [rbp - 0x58]
    rsi = t45;

    // 0x141aa1b5b: sub rax, rdx
    rax = v5684;

    // 0x141aa1b5e: mov r11, qword ptr [rbp - 0x18]
    r11 = v4045;

    // 0x141aa1b66: mov rdi, rsi
    rdi = v5666;

    // 0x141aa1b69: sub rdi, rdx
    rdi = v5700;

    // 0x141aa1b6c: sub rdi, rax
    rdi = v5702;

    // 0x141aa1b79: mov rbx, r15
    rbx = v5491;

    // 0x141aa1b83: mov rcx, rbx
    rcx = v5729;

    // 0x141aa1b8a: mov r10, rbx
    r10 = v5729;

    // 0x141aa1b9e: add rcx, rdi
    rcx = t46;

    // 0x141aa1baf: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3966;

    // 0x141aa1bbb: add rdi, rdx
    rdi = v5605;

    // 0x141aa1bbe: sub r10, rdx
    r10 = v5779;

    // 0x141aa1bc1: sub r10, rax
    r10 = v5802;

    // 0x141aa1bc4: sub r10, rcx
    r10 = v5810;

    // 0x141aa1bd1: sub rax, rdi
    rax = v5826;

    // 0x141aa1bd4: mov r15, qword ptr [rbp - 0x88]
    r15 = v4058;

    // 0x141aa1bdf: sub r10, rax
    r10 = v5818;

    // 0x141aa1bef: add rdi, qword ptr [rbp - 0xa0]
    rdi = v4174;

    // 0x141aa1bf6: add rdi, rax
    rdi = v5860;

    // 0x141aa1c06: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4027;

    // 0x141aa1c11: add r10, rcx
    r10 = v5878;

    // 0x141aa1c18: mov rax, qword ptr [rbp - 0x20]
    rax = v2807;

    // 0x141aa1c24: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4273;

    // 0x141aa1c2b: mov rax, rbx
    rax = v5930;

    // 0x141aa1c31: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4230;

    // 0x141aa1c38: sub rcx, rax
    rcx = v5941;

    // 0x141aa1c3b: mov rdx, r14
    rdx = v5469;

    // 0x141aa1c46: add rcx, rax
    rcx = v5934;

    // 0x141aa1c53: mov rax, r12
    rax = v5615;

    // 0x141aa1c56: imul rdi, r12
    rdi = t47;

    // 0x141aa1c5a: sub rax, rcx
    rax = v5978;

    // 0x141aa1c5d: mov r14, rsi
    r14 = v5786;

    // 0x141aa1c60: or r14, r11
    r14 = v5694;

    // 0x141aa1c67: mov r11, qword ptr [rbp - 0x10]
    r11 = v5537;

    // 0x141aa1c6b: or r14, r11
    r14 = v6012;

    // 0x141aa1c6e: mov r8, rax
    r8 = v5984;

    // 0x141aa1c75: sub rdi, rcx
    rdi = v5980;

    // 0x141aa1c78: add rcx, r8
    rcx = v6023;

    // 0x141aa1c7b: sub rdi, r8
    rdi = v6027;

    // 0x141aa1c7e: sub rax, r8
    rax = v5984;

    // 0x141aa1c85: add rcx, rdi
    rcx = v6059;

    // 0x141aa1c88: sub rax, rdi
    rax = v6051;

    // 0x141aa1c8f: add rax, rcx
    rax = v6063;

    // 0x141aa1c92: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3903;

    // 0x141aa1ca2: mov rax, qword ptr [rbp - 0xe8]
    rax = v4073;

    // 0x141aa1ca9: or rax, rdx
    rax = v5951;

    // 0x141aa1cac: or rax, rsi
    rax = v5786;

    // 0x141aa1caf: mov rdx, r9
    rdx = v5886;

    // 0x141aa1cb2: mov r10, r9
    r10 = v5886;

    // 0x141aa1cb5: or rdx, r11
    rdx = v6012;

    // 0x141aa1cb8: mov r9, r11
    r9 = v6012;

    // 0x141aa1cbb: or rdx, rax
    rdx = v6124;

    // 0x141aa1cbe: mov r15, qword ptr [rbp - 0x98]
    r15 = v4243;

    // 0x141aa1cc5: mov rax, qword ptr [rbp - 0xe0]
    rax = v4187;

    // 0x141aa1ccc: sub rax, r15
    rax = t48;

    // 0x141aa1cd3: add rax, r15
    rax = v6151;

    // 0x141aa1cdb: mov rax, qword ptr [rbp - 0xf0]
    rax = v4159;

    // 0x141aa1ce7: mov rax, rbx
    rax = v5930;

    // 0x141aa1cea: mov rdi, rbx
    rdi = v5930;

    // 0x141aa1ced: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4200;

    // 0x141aa1cf4: or rdi, r11
    rdi = v6203;

    // 0x141aa1cf7: lea r8, [rbx + r11]
    r8 = v6203;

    // 0x141aa1cfb: mov rcx, r8
    rcx = v6212;

    // 0x141aa1d01: mov rdi, rbx
    rdi = v5930;

    // 0x141aa1d11: and rcx, rsi
    rcx = t49;

    // 0x141aa1d14: shr r11, 0x25
    r11 = t50;

    // 0x141aa1d1e: or ebx, r11d
    rbx = t51;

    // 0x141aa1d24: adc eax, r11d
    rax = t52;

    // 0x141aa1d2d: sbb eax, ebx
    rax = t53;

    // 0x141aa1d2f: shl rax, 0x25
    rax = t54;

    // 0x141aa1d33: or rax, r8
    rax = v6307;

    // 0x141aa1d36: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4215;

    // 0x141aa1d3d: sub rdi, rax
    rdi = t55;

    // 0x141aa1d44: add rdi, rax
    rdi = v6314;

    // 0x141aa1d58: or rdi, qword ptr [rbp - 0x18]
    rdi = v4045;

    // 0x141aa1d5c: or rdi, r9
    rdi = v6142;

    // 0x141aa1d5f: or rdi, qword ptr [rbp - 0x70]
    rdi = v4093;

    // 0x141aa1d63: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4228;

    // 0x141aa1d6a: mov r8, rbx
    r8 = v6386;

    // 0x141aa1d6d: mov cl, byte ptr [rbp - 0x40]
    rcx = t56;

    // 0x141aa1d81: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4913;

    // 0x141aa1d88: imul rdi, rbx
    rdi = v6402;

    // 0x141aa1d99: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4058;

    // 0x141aa1da4: add r8, r11
    r8 = v6442;

    // 0x141aa1da7: mov rdi, rbx
    rdi = v6432;

    // 0x141aa1daa: sub rdi, r11
    rdi = v6454;

    // 0x141aa1db1: add rdi, r8
    rdi = v6446;

    // 0x141aa1dc6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x141aa1de2: mov r9, r15
    r9 = v6151;

    // 0x141aa1de5: and r9, 0xffffffffffffff00
    r9 = t57;

    // 0x141aa1df0: or r11, r9
    r11 = t58;

    // 0x141aa1dfd: imul r9, r11
    r9 = t59;

    // 0x141aa1e0b: imul rbx, r11
    rbx = t60;

    // 0x141aa1e0f: add rbx, r15
    rbx = t61;

    // 0x141aa1e1b: or rax, r10
    rax = v6571;

    // 0x141aa1e1e: imul rax, rbx
    rax = v6554;

    // 0x141aa1e22: add rax, r9
    rax = t62;

    // 0x141aa1e2d: mov r9, qword ptr [rbp - 0x30]
    r9 = v4339;

    // 0x141aa1e31: sub rdi, r9
    rdi = v6491;

    // 0x141aa1e41: mov r15, qword ptr [rbp - 0x48]
    r15 = v5469;

    // 0x141aa1e49: add rax, r9
    rax = v6608;

    // 0x141aa1e56: mov r9, qword ptr [rbp - 0x108]
    r9 = v4256;

    // 0x141aa1e5d: imul rdi, r9
    rdi = t63;

    // 0x141aa1e61: sub r9, rax
    r9 = v6644;

    // 0x141aa1e68: sub rdi, rax
    rdi = v6646;

    // 0x141aa1e6b: add rax, r14
    rax = v6658;

    // 0x141aa1e6e: sub rdi, r14
    rdi = v6662;

    // 0x141aa1e71: sub r9, r14
    r9 = v6650;

    // 0x141aa1e78: add rax, rdi
    rax = v6694;

    // 0x141aa1e7b: sub r9, rdi
    r9 = v6686;

    // 0x141aa1e82: mov rbx, r10
    rbx = v6133;

    // 0x141aa1e85: add r9, rax
    r9 = v6698;

    // 0x141aa1e9d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5994;

    // 0x141aa1eaf: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5398;

    // 0x141aa1eb7: mov r8, qword ptr [rbp - 0x78]
    r8 = v2794;

    // 0x141aa1ebb: add rax, r8
    rax = v6763;

    // 0x141aa1ec1: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4174;

    // 0x141aa1ecb: sub r9, rdi
    r9 = v6781;

    // 0x141aa1ee5: add r9, rdi
    r9 = v6809;

    // 0x141aa1eec: mov r11, rsi
    r11 = v6440;

    // 0x141aa1eef: add r9, r10
    r9 = v6811;

    // 0x141aa1f0c: add r8, qword ptr [rbp - 0x58]
    r8 = t64;

    // 0x141aa1f10: sub r8, rdi
    r8 = v6858;

    // 0x141aa1f1d: add r9, r8
    r9 = t65;

    // 0x141aa1f25: add r13, rdi
    r13 = v6783;

    // 0x141aa1f35: add rdi, r9
    rdi = v6898;

    // 0x141aa1f58: add rdi, rsi
    rdi = v6931;

    // 0x141aa1f5f: sub rsi, rdi
    rsi = v6927;

    // 0x141aa1f6c: add r8, rsi
    r8 = v6953;

    // 0x141aa1f74: sub rsi, r8
    rsi = v6945;

    // 0x141aa1f81: add r9, rsi
    r9 = v6975;

    // 0x141aa1f88: sub rsi, r9
    rsi = v6967;

    // 0x141aa1f95: add rcx, rsi
    rcx = v6997;

    // 0x141aa1f9c: sub rsi, rcx
    rsi = v6989;

    // 0x141aa1fa9: add r10, rsi
    r10 = v7019;

    // 0x141aa1fb0: add rax, rdi
    rax = v6765;

    // 0x141aa1fb3: add rax, r8
    rax = v7033;

    // 0x141aa1fb6: add rax, r9
    rax = v7041;

    // 0x141aa1fb9: add rax, rcx
    rax = v7049;

    // 0x141aa1fbc: add rax, r10
    rax = v7057;

    // 0x141aa1fd7: pop rbp
    rbp = v2057;

    // 0x14044fa7d: mov rsp, r12
    rsp = v6091;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6083;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6167;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6186;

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
    r9 = v6335;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6468;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6589;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6720;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7123;

    // 0x14014ff7b: mov rax, rcx
    rax = v7117;

    // 0x14014ff88: mov r10, rsi
    r10 = v7251;

    // 0x14014ff8b: imul r10, r8
    r10 = t66;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7259;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t67;

    // 0x14014ff96: mov rcx, r10
    rcx = v7259;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t68;

    // 0x14014ff9d: shr rbx, cl
    rbx = t69;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7173;

    // 0x14014ffa3: xor rbx, r10
    rbx = t70;

    // 0x14014ffa6: imul rbx, r8
    rbx = t71;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t72;

    // 0x14014ffb1: or rax, r9
    rax = v7147;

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
    rdx = v7315;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t80;
    *(uint8_t*)0x7fff001fee4e = t81;
    *(uint8_t*)0x7fff001fee4d = t82;
    *(uint8_t*)0x7fff001fee4c = t83;
    *(uint8_t*)0x7fff001fee4b = t84;
    *(uint8_t*)0x7fff001fee4a = t85;
    *(uint8_t*)0x7fff001fee49 = t86;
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
    *(uint8_t*)0x7fff001fee77 = t87;
    *(uint8_t*)0x7fff001fee76 = t88;
    *(uint8_t*)0x7fff001fee75 = t89;
    *(uint8_t*)0x7fff001fee74 = t90;
    *(uint8_t*)0x7fff001fee73 = t91;
    *(uint8_t*)0x7fff001fee72 = t92;
    *(uint8_t*)0x7fff001fee71 = t93;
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
    *(uint8_t*)0x7fff001fee97 = t94;
    *(uint8_t*)0x7fff001fee96 = t95;
    *(uint8_t*)0x7fff001fee95 = t96;
    *(uint8_t*)0x7fff001fee94 = t97;
    *(uint8_t*)0x7fff001fee93 = t98;
    *(uint8_t*)0x7fff001fee92 = t99;
    *(uint8_t*)0x7fff001fee91 = t100;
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
    *(uint8_t*)0x7fff001feecf = t101;
    *(uint8_t*)0x7fff001feece = t102;
    *(uint8_t*)0x7fff001feecd = t103;
    *(uint8_t*)0x7fff001feecc = t104;
    *(uint8_t*)0x7fff001feecb = t105;
    *(uint8_t*)0x7fff001feeca = t106;
    *(uint8_t*)0x7fff001feec9 = t107;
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
    *(uint8_t*)0x7fff001fee27 = t108;
    *(uint8_t*)0x7fff001fee26 = t109;
    *(uint8_t*)0x7fff001fee25 = t110;
    *(uint8_t*)0x7fff001fee24 = t111;
    *(uint8_t*)0x7fff001fee23 = t112;
    *(uint8_t*)0x7fff001fee22 = t113;
    *(uint8_t*)0x7fff001fee21 = t114;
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
    *(uint8_t*)0x7fff001fef2f = t115;
    *(uint8_t*)0x7fff001fef2e = t116;
    *(uint8_t*)0x7fff001fef2d = t117;
    *(uint8_t*)0x7fff001fef2c = t118;
    *(uint8_t*)0x7fff001fef2b = t119;
    *(uint8_t*)0x7fff001fef2a = t120;
    *(uint8_t*)0x7fff001fef29 = t121;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t122;
    *(uint8_t*)0x7fff001fef3e = t123;
    *(uint8_t*)0x7fff001fef3d = t124;
    *(uint8_t*)0x7fff001fef3c = t125;
    *(uint8_t*)0x7fff001fef3b = t126;
    *(uint8_t*)0x7fff001fef3a = t127;
    *(uint8_t*)0x7fff001fef39 = t128;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t129;
    *(uint8_t*)0x7fff001fef46 = t130;
    *(uint8_t*)0x7fff001fef45 = t131;
    *(uint8_t*)0x7fff001fef44 = t132;
    *(uint8_t*)0x7fff001fef43 = t133;
    *(uint8_t*)0x7fff001fef42 = t134;
    *(uint8_t*)0x7fff001fef41 = t135;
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
    *(uint8_t*)0x7fff001fef67 = t136;
    *(uint8_t*)0x7fff001fef66 = t137;
    *(uint8_t*)0x7fff001fef65 = t138;
    *(uint8_t*)0x7fff001fef64 = t139;
    *(uint8_t*)0x7fff001fef63 = t140;
    *(uint8_t*)0x7fff001fef62 = t141;
    *(uint8_t*)0x7fff001fef61 = t142;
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
    *(uint8_t*)0x7fff001fef97 = t143;
    *(uint8_t*)0x7fff001fef96 = t144;
    *(uint8_t*)0x7fff001fef95 = t145;
    *(uint8_t*)0x7fff001fef94 = t146;
    *(uint8_t*)0x7fff001fef93 = t147;
    *(uint8_t*)0x7fff001fef92 = t148;
    *(uint8_t*)0x7fff001fef91 = t149;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t150;
    *(uint8_t*)0x7fff001fef9e = t151;
    *(uint8_t*)0x7fff001fef9d = t152;
    *(uint8_t*)0x7fff001fef9c = t153;
    *(uint8_t*)0x7fff001fef9b = t154;
    *(uint8_t*)0x7fff001fef9a = t155;
    *(uint8_t*)0x7fff001fef99 = t156;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t157;
    *(uint8_t*)0x7fff001fefb6 = t158;
    *(uint8_t*)0x7fff001fefb5 = t159;
    *(uint8_t*)0x7fff001fefb4 = t160;
    *(uint8_t*)0x7fff001fefb3 = t161;
    *(uint8_t*)0x7fff001fefb2 = t162;
    *(uint8_t*)0x7fff001fefb1 = t163;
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

    // 0x14040beda: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14135d89c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14135d8ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141aa11e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t136;
    *(uint8_t*)0x7fff001fee36 = t137;
    *(uint8_t*)0x7fff001fee35 = t138;
    *(uint8_t*)0x7fff001fee34 = t139;
    *(uint8_t*)0x7fff001fee33 = t140;
    *(uint8_t*)0x7fff001fee32 = t141;
    *(uint8_t*)0x7fff001fee31 = t142;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141aa1201: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x141aa1226: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x89a878b214856d65;

    // 0x141aa122c: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2835;

    // 0x141aa123c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x89a878b214856d66;

    // 0x141aa1245: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x141aa1253: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2882;

    // 0x141aa1271: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2931;

    // 0x141aa1281: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x2c;
    *(uint8_t*)0x7fff001fee16 = 0x5d;
    *(uint8_t*)0x7fff001fee15 = 0xc7;
    *(uint8_t*)0x7fff001fee14 = 0x6f;
    *(uint8_t*)0x7fff001fee13 = 0xa4;
    *(uint8_t*)0x7fff001fee12 = 0x41;
    *(uint8_t*)0x7fff001fee11 = 0x13;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x141aa1285: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x73e1750e2f5e0320;

    // 0x141aa128e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2978;

    // 0x141aa129e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x502fc66fd09861e6;

    // 0x141aa12a4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3010;

    // 0x141aa1312: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xeb;
    *(uint8_t*)0x7fff001fede6 = 0x60;
    *(uint8_t*)0x7fff001fede5 = 0xda;
    *(uint8_t*)0x7fff001fede4 = 0xa0;
    *(uint8_t*)0x7fff001fede3 = 0x55;
    *(uint8_t*)0x7fff001fede2 = 0xc5;
    *(uint8_t*)0x7fff001fede1 = 0x8b;
    *(uint64_t*)0x7fff001fede0 = v3141;

    // 0x141aa1346: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3121;

    // 0x141aa135c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3239;

    // 0x141aa1363: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3257;

    // 0x141aa13a6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x27;
    *(uint8_t*)0x7fff001fedf6 = 0xc;
    *(uint8_t*)0x7fff001fedf5 = 0x53;
    *(uint8_t*)0x7fff001fedf4 = 0xcd;
    *(uint8_t*)0x7fff001fedf3 = 0xa5;
    *(uint8_t*)0x7fff001fedf2 = 0x9d;
    *(uint8_t*)0x7fff001fedf1 = 0x87;
    *(uint64_t*)0x7fff001fedf0 = v3337;

    // 0x141aa1431: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t164;
    *(uint8_t*)0x7fff001fedd6 = t165;
    *(uint8_t*)0x7fff001fedd5 = t166;
    *(uint8_t*)0x7fff001fedd4 = t167;
    *(uint8_t*)0x7fff001fedd3 = t168;
    *(uint8_t*)0x7fff001fedd2 = t169;
    *(uint8_t*)0x7fff001fedd1 = t170;
    *(uint64_t*)0x7fff001fedd0 = v3363;

    // 0x141aa145a: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t171;
    *(uint8_t*)0x7fff001fedde = t172;
    *(uint8_t*)0x7fff001feddd = t173;
    *(uint8_t*)0x7fff001feddc = t174;
    *(uint8_t*)0x7fff001feddb = t175;
    *(uint8_t*)0x7fff001fedda = t176;
    *(uint8_t*)0x7fff001fedd9 = t177;
    *(uint64_t*)0x7fff001fedd8 = v3472;

    // 0x141aa153a: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3732;

    // 0x141aa1563: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x76;
    *(uint8_t*)0x7fff001fed66 = 0xf8;
    *(uint8_t*)0x7fff001fed65 = 0x57;
    *(uint8_t*)0x7fff001fed64 = 0x2f;
    *(uint8_t*)0x7fff001fed63 = 0xc5;
    *(uint8_t*)0x7fff001fed62 = 0x87;
    *(uint8_t*)0x7fff001fed61 = 0xf4;
    *(uint64_t*)0x7fff001fed60 = v3781;

    // 0x141aa15c0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3966;

    // 0x141aa15e1: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4027;

    // 0x141aa15eb: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4045;

    // 0x141aa15f2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4058;

    // 0x141aa15ff: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4073;

    // 0x141aa160d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4093;

    // 0x141aa1635: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v3903;

    // 0x141aa1641: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t178;
    *(uint8_t*)0x7fff001fed46 = t179;
    *(uint8_t*)0x7fff001fed45 = t180;
    *(uint8_t*)0x7fff001fed44 = t181;
    *(uint8_t*)0x7fff001fed43 = t182;
    *(uint8_t*)0x7fff001fed42 = t183;
    *(uint8_t*)0x7fff001fed41 = t184;
    *(uint64_t*)0x7fff001fed40 = v4159;

    // 0x141aa164b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x89;
    *(uint8_t*)0x7fff001fed96 = 0x87;
    *(uint8_t*)0x7fff001fed95 = 0x12;
    *(uint8_t*)0x7fff001fed94 = 0xa6;
    *(uint8_t*)0x7fff001fed93 = 0xef;
    *(uint8_t*)0x7fff001fed92 = 0xfe;
    *(uint8_t*)0x7fff001fed91 = 0x5;
    *(uint64_t*)0x7fff001fed90 = v4174;

    // 0x141aa1656: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t185;
    *(uint8_t*)0x7fff001fed56 = t186;
    *(uint8_t*)0x7fff001fed55 = t187;
    *(uint8_t*)0x7fff001fed54 = t188;
    *(uint8_t*)0x7fff001fed53 = t189;
    *(uint8_t*)0x7fff001fed52 = t190;
    *(uint8_t*)0x7fff001fed51 = t191;
    *(uint64_t*)0x7fff001fed50 = v4187;

    // 0x141aa1664: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t192;
    *(uint8_t*)0x7fff001fed3e = t193;
    *(uint8_t*)0x7fff001fed3d = t194;
    *(uint8_t*)0x7fff001fed3c = t195;
    *(uint8_t*)0x7fff001fed3b = t196;
    *(uint8_t*)0x7fff001fed3a = t197;
    *(uint8_t*)0x7fff001fed39 = t198;
    *(uint64_t*)0x7fff001fed38 = v4200;

    // 0x141aa1679: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t199;
    *(uint8_t*)0x7fff001fed36 = t200;
    *(uint8_t*)0x7fff001fed35 = t201;
    *(uint8_t*)0x7fff001fed34 = t202;
    *(uint8_t*)0x7fff001fed33 = t203;
    *(uint8_t*)0x7fff001fed32 = t204;
    *(uint8_t*)0x7fff001fed31 = t205;
    *(uint64_t*)0x7fff001fed30 = v4215;

    // 0x141aa168e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t206;
    *(uint8_t*)0x7fff001fed76 = t207;
    *(uint8_t*)0x7fff001fed75 = t208;
    *(uint8_t*)0x7fff001fed74 = t209;
    *(uint8_t*)0x7fff001fed73 = t210;
    *(uint8_t*)0x7fff001fed72 = t211;
    *(uint8_t*)0x7fff001fed71 = t212;
    *(uint64_t*)0x7fff001fed70 = v4230;

    // 0x141aa169c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t213;
    *(uint8_t*)0x7fff001fed9e = t214;
    *(uint8_t*)0x7fff001fed9d = t215;
    *(uint8_t*)0x7fff001fed9c = t216;
    *(uint8_t*)0x7fff001fed9b = t217;
    *(uint8_t*)0x7fff001fed9a = t218;
    *(uint8_t*)0x7fff001fed99 = t219;
    *(uint64_t*)0x7fff001fed98 = v4243;

    // 0x141aa16aa: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t220;
    *(uint8_t*)0x7fff001fed2e = t221;
    *(uint8_t*)0x7fff001fed2d = t222;
    *(uint8_t*)0x7fff001fed2c = t223;
    *(uint8_t*)0x7fff001fed2b = t224;
    *(uint8_t*)0x7fff001fed2a = t225;
    *(uint8_t*)0x7fff001fed29 = t226;
    *(uint64_t*)0x7fff001fed28 = v4256;

    // 0x141aa16c3: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4273;

    // 0x141aa1708: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4339;

    // 0x141aa1796: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4228;

    // 0x141aa17cd: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4569;

    // 0x141aa182d: cmp rax, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aa186e: cmp qword ptr [rbp - 8], r10
    *(bytes<0>*)<sym> = v4569;

    // 0x141aa1876: cmp rdx, r10
    *(bytes<0>*)<sym> = v4611;

    // 0x141aa188c: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001ff03f = t227;
    *(uint8_t*)0x7fff001ff03e = t228;
    *(uint8_t*)0x7fff001ff03d = t229;
    *(uint8_t*)0x7fff001ff03c = t230;
    *(uint8_t*)0x7fff001ff03b = t231;
    *(uint8_t*)0x7fff001ff03a = t232;
    *(uint8_t*)0x7fff001ff039 = t233;
    *(uint64_t*)0x7fff001ff038 = v4817;

    // 0x141aa18a7: cmp r11, r15
    *(bytes<0>*)<sym> = v4675;

    // 0x141aa18be: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x27;
    *(uint8_t*)0x7fff001fedfe = 0x3a;
    *(uint8_t*)0x7fff001fedfd = 0x66;
    *(uint8_t*)0x7fff001fedfc = 0xe6;
    *(uint8_t*)0x7fff001fedfb = 0x2b;
    *(uint8_t*)0x7fff001fedfa = 0x2f;
    *(uint8_t*)0x7fff001fedf9 = 0xa2;
    *(uint64_t*)0x7fff001fedf8 = v4913;

    // 0x141aa18fb: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4975;

    // 0x141aa190d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x502fc66fd09861e5;

    // 0x141aa1a68: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb4874cf4622a9497;

    // 0x141aa1a75: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5398;

    // 0x141aa1aed: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5537;

    // 0x141aa1b4d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t234;
    *(uint8_t*)0x7fff001fedde = t235;
    *(uint8_t*)0x7fff001feddd = t236;
    *(uint8_t*)0x7fff001feddc = t237;
    *(uint8_t*)0x7fff001feddb = t238;
    *(uint8_t*)0x7fff001fedda = t239;
    *(uint8_t*)0x7fff001fedd9 = t240;
    *(uint64_t*)0x7fff001fedd8 = v5666;

    // 0x141aa1c14: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x1f;
    *(uint8_t*)0x7fff001fedce = 0xf6;
    *(uint8_t*)0x7fff001fedcd = 0x3c;
    *(uint8_t*)0x7fff001fedcc = 0xb2;
    *(uint8_t*)0x7fff001fedcb = 0xd9;
    *(uint8_t*)0x7fff001fedca = 0x4b;
    *(uint8_t*)0x7fff001fedc9 = 0xb8;
    *(uint64_t*)0x7fff001fedc8 = v5892;

    // 0x141aa1c3e: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5469;

    // 0x141aa1c63: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5994;

    // 0x141aa1c99: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x1f;
    *(uint8_t*)0x7fff001fee46 = 0xf6;
    *(uint8_t*)0x7fff001fee45 = 0x3c;
    *(uint8_t*)0x7fff001fee44 = 0xb2;
    *(uint8_t*)0x7fff001fee43 = 0xd9;
    *(uint8_t*)0x7fff001fee42 = 0x4b;
    *(uint8_t*)0x7fff001fee41 = 0xb8;
    *(uint64_t*)0x7fff001fee40 = v5892;

    // 0x141aa1c9d: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6083;

    // 0x141aa1cd6: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t241;
    *(uint8_t*)0x7fff001fee76 = t242;
    *(uint8_t*)0x7fff001fee75 = t243;
    *(uint8_t*)0x7fff001fee74 = t244;
    *(uint8_t*)0x7fff001fee73 = t245;
    *(uint8_t*)0x7fff001fee72 = t246;
    *(uint8_t*)0x7fff001fee71 = t247;
    *(uint64_t*)0x7fff001fee70 = v6167;

    // 0x141aa1ce2: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t248;
    *(uint8_t*)0x7fff001fee96 = t249;
    *(uint8_t*)0x7fff001fee95 = t250;
    *(uint8_t*)0x7fff001fee94 = t251;
    *(uint8_t*)0x7fff001fee93 = t252;
    *(uint8_t*)0x7fff001fee92 = t253;
    *(uint8_t*)0x7fff001fee91 = t254;
    *(uint64_t*)0x7fff001fee90 = v6186;

    // 0x141aa1d1e: or ebx, r11d
    *(bytes<0>*)<sym> = t255;

    // 0x141aa1d21: cmp rcx, rdi
    *(bytes<0>*)<sym> = v6235;

    // 0x141aa1d24: adc eax, r11d
    *(bytes<0>*)<sym> = t256;

    // 0x141aa1d2a: cmp rcx, r8
    *(bytes<0>*)<sym> = v6235;

    // 0x141aa1d2d: sbb eax, ebx
    *(bytes<0>*)<sym> = t257;

    // 0x141aa1d47: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t258;
    *(uint8_t*)0x7fff001fef2e = t259;
    *(uint8_t*)0x7fff001fef2d = t260;
    *(uint8_t*)0x7fff001fef2c = t261;
    *(uint8_t*)0x7fff001fef2b = t262;
    *(uint8_t*)0x7fff001fef2a = t263;
    *(uint8_t*)0x7fff001fef29 = t264;
    *(uint64_t*)0x7fff001fef28 = v6335;

    // 0x141aa1db4: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6468;

    // 0x141aa1e25: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
    *(uint64_t*)0x7fff001fef98 = v6589;

    // 0x141aa1e88: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6720;

    // 0x141aa1ef2: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v6825;

    // 0x141aa1f38: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v6906;

    // 0x14044fa80: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x14044fa85;

    // 0x14044fa8d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xfa;
    *(uint64_t*)0x7fff001feff8 = 0x14044fa91;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t272;
    *(uint8_t*)0x7fff001feff6 = t273;
    *(uint8_t*)0x7fff001feff5 = t274;
    *(uint8_t*)0x7fff001feff4 = t275;
    *(uint8_t*)0x7fff001feff3 = t276;
    *(uint8_t*)0x7fff001feff2 = t277;
    *(uint8_t*)0x7fff001feff1 = t278;
    *(uint64_t*)0x7fff001feff0 = v7129;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t279;
    *(uint8_t*)0x7fff001fefee = t280;
    *(uint8_t*)0x7fff001fefed = t281;
    *(uint8_t*)0x7fff001fefec = t282;
    *(uint8_t*)0x7fff001fefeb = t283;
    *(uint8_t*)0x7fff001fefea = t284;
    *(uint8_t*)0x7fff001fefe9 = t285;
    *(uint64_t*)0x7fff001fefe8 = v7137;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t286;
    *(uint8_t*)0x7fff001fefe6 = t287;
    *(uint8_t*)0x7fff001fefe5 = t288;
    *(uint8_t*)0x7fff001fefe4 = t289;
    *(uint8_t*)0x7fff001fefe3 = t290;
    *(uint8_t*)0x7fff001fefe2 = t291;
    *(uint8_t*)0x7fff001fefe1 = t292;
    *(uint64_t*)0x7fff001fefe0 = v7169;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t293;
    *(uint8_t*)0x7fff001fefde = t294;
    *(uint8_t*)0x7fff001fefdd = t295;
    *(uint8_t*)0x7fff001fefdc = t296;
    *(uint8_t*)0x7fff001fefdb = t297;
    *(uint8_t*)0x7fff001fefda = t298;
    *(uint8_t*)0x7fff001fefd9 = t299;
    *(uint64_t*)0x7fff001fefd8 = v7167;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;
```

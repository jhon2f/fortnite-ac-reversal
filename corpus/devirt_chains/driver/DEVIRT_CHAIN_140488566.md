# Devirtualized pseudocode — chain driver_140488566

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140488566` |
| seed | `0xcd2f714528eb7d24` |
| insns_emulated | `3564` |
| expected_insns | `879` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4269004ff2825854` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 865 |
| raw mem_writes | 6280 |
| stmts after lifting | 2037 |
| constant-only writes before fold | 1240 |
| constant-only writes after fold  | 1240 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 618 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x7fd1df0e56f531d4
   rcx = 0xa51c566febc06744
   rdx = 0x4269004ff282440c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x4269004ff2825856
```

## CSE common sub-expressions

```
    t1 = (v5494 - v5552)
    t2 = (v5621 ^ v2999)
    t3 = (v5636 - v5537)
    t4 = (v5560 - v5654)
    t5 = (v5589 - v5537)
    t6 = (v5672 - v5654)
    t7 = (v5696 + v5688)
    t8 = (v5706 + v5654)
    t9 = (v5758 - v5760)
   t10 = (v5762 + v5751)
   t11 = (v5778 - v5760)
   t12 = (v5811 + v5760)
   t13 = (v5770 - v5811)
   t14 = (v5825 + v5817)
   t15 = (v5858 * v5860)
   t16 = (v6164 - v6160)
   t17 = (v6188 + v6180)
   t18 = (v6351 * v6353)
   t19 = (v6402 * v6384)
   t20 = (v6408 - v6398)
   t21 = concat(extract<63:8>(v6384), 0x0)
   t22 = concat(extract<63:8>(v6436), 0x1)
   t23 = concat(extract<63:8>(v6436), 0x0)
   t24 = (v6636 * v6638)
   t25 = (v6680 ^ v2999)
   t26 = (v6699 - v6745)
   t27 = (v6798 - v6741)
   t28 = (v6753 - v6814)
   t29 = (v6788 - v6741)
   t30 = (v6832 - v6814)
   t31 = (v6858 + v6850)
   t32 = (v6872 + v6848)
   t33 = (v7312 * v7310)
   t34 = (v7318 >> 0x20)
   t35 = (v7327 >> 0x3c)
   t36 = (v7320 >> (zext<64>(extract<7:0>(v7329)) & 0x3f))
   t37 = (v7336 ^ v7314)
   t38 = (v7343 * v7310)
   t39 = (v7350 ^ v7308)
   t40 = concat(extract<63:8>(v7248), 0x0)
   t41 = (v7365 * v7354)
   t42 = (v7371 ^ v7308)
   t43 = (v7373 ^ v7367)
   t44 = (v7387 * v7354)
   t45 = (v7393 - v7389)
   t46 = extract<63:56>(v2048)
   t47 = extract<55:48>(v2048)
   t48 = extract<47:40>(v2048)
   t49 = extract<39:32>(v2048)
   t50 = extract<31:24>(v2048)
   t51 = extract<23:16>(v2048)
   t52 = extract<15:8>(v2048)
   t53 = extract<63:56>(v2050)
   t54 = extract<55:48>(v2050)
   t55 = extract<47:40>(v2050)
   t56 = extract<39:32>(v2050)
   t57 = extract<31:24>(v2050)
   t58 = extract<23:16>(v2050)
   t59 = extract<15:8>(v2050)
   t60 = extract<63:56>(v2054)
   t61 = extract<55:48>(v2054)
   t62 = extract<47:40>(v2054)
   t63 = extract<39:32>(v2054)
   t64 = extract<31:24>(v2054)
   t65 = extract<23:16>(v2054)
   t66 = extract<15:8>(v2054)
   t67 = extract<63:56>(v2058)
   t68 = extract<55:48>(v2058)
   t69 = extract<47:40>(v2058)
   t70 = extract<39:32>(v2058)
   t71 = extract<31:24>(v2058)
   t72 = extract<23:16>(v2058)
   t73 = extract<15:8>(v2058)
   t74 = extract<63:56>(v2056)
   t75 = extract<55:48>(v2056)
   t76 = extract<47:40>(v2056)
   t77 = extract<39:32>(v2056)
   t78 = extract<31:24>(v2056)
   t79 = extract<23:16>(v2056)
   t80 = extract<15:8>(v2056)
   t81 = extract<63:56>(v2051)
   t82 = extract<55:48>(v2051)
   t83 = extract<47:40>(v2051)
   t84 = extract<39:32>(v2051)
   t85 = extract<31:24>(v2051)
   t86 = extract<23:16>(v2051)
   t87 = extract<15:8>(v2051)
   t88 = extract<63:56>(v2053)
   t89 = extract<55:48>(v2053)
   t90 = extract<47:40>(v2053)
   t91 = extract<39:32>(v2053)
   t92 = extract<31:24>(v2053)
   t93 = extract<23:16>(v2053)
   t94 = extract<15:8>(v2053)
   t95 = extract<63:56>(v2055)
   t96 = extract<55:48>(v2055)
   t97 = extract<47:40>(v2055)
   t98 = extract<39:32>(v2055)
   t99 = extract<31:24>(v2055)
  t100 = extract<23:16>(v2055)
  t101 = extract<15:8>(v2055)
  t102 = extract<63:56>(v2057)
  t103 = extract<55:48>(v2057)
  t104 = extract<47:40>(v2057)
  t105 = extract<39:32>(v2057)
  t106 = extract<31:24>(v2057)
  t107 = extract<23:16>(v2057)
  t108 = extract<15:8>(v2057)
  t109 = extract<63:56>(v2403)
  t110 = extract<55:48>(v2403)
  t111 = extract<47:40>(v2403)
  t112 = extract<39:32>(v2403)
  t113 = extract<31:24>(v2403)
  t114 = extract<23:16>(v2403)
  t115 = extract<15:8>(v2403)
  t116 = extract<63:56>(v2059)
  t117 = extract<55:48>(v2059)
  t118 = extract<47:40>(v2059)
  t119 = extract<39:32>(v2059)
  t120 = extract<31:24>(v2059)
  t121 = extract<23:16>(v2059)
  t122 = extract<15:8>(v2059)
  t123 = extract<63:56>(v2049)
  t124 = extract<55:48>(v2049)
  t125 = extract<47:40>(v2049)
  t126 = extract<39:32>(v2049)
  t127 = extract<31:24>(v2049)
  t128 = extract<23:16>(v2049)
  t129 = extract<15:8>(v2049)
  t130 = extract<63:56>(v2805)
  t131 = extract<55:48>(v2805)
  t132 = extract<47:40>(v2805)
  t133 = extract<39:32>(v2805)
  t134 = extract<31:24>(v2805)
  t135 = extract<23:16>(v2805)
  t136 = extract<15:8>(v2805)
  t137 = extract<63:56>(v2818)
  t138 = extract<55:48>(v2818)
  t139 = extract<47:40>(v2818)
  t140 = extract<39:32>(v2818)
  t141 = extract<31:24>(v2818)
  t142 = extract<23:16>(v2818)
  t143 = extract<15:8>(v2818)
  t144 = extract<63:56>(v2909)
  t145 = extract<55:48>(v2909)
  t146 = extract<47:40>(v2909)
  t147 = extract<39:32>(v2909)
  t148 = extract<31:24>(v2909)
  t149 = extract<23:16>(v2909)
  t150 = extract<15:8>(v2909)
  t151 = extract<63:56>(v2945)
  t152 = extract<55:48>(v2945)
  t153 = extract<47:40>(v2945)
  t154 = extract<39:32>(v2945)
  t155 = extract<31:24>(v2945)
  t156 = extract<23:16>(v2945)
  t157 = extract<15:8>(v2945)
  t158 = extract<63:56>(v2960)
  t159 = extract<55:48>(v2960)
  t160 = extract<47:40>(v2960)
  t161 = extract<39:32>(v2960)
  t162 = extract<31:24>(v2960)
  t163 = extract<23:16>(v2960)
  t164 = extract<15:8>(v2960)
  t165 = extract<63:56>(v2986)
  t166 = extract<55:48>(v2986)
  t167 = extract<47:40>(v2986)
  t168 = extract<39:32>(v2986)
  t169 = extract<31:24>(v2986)
  t170 = extract<23:16>(v2986)
  t171 = extract<15:8>(v2986)
  t172 = extract<63:56>(v2999)
  t173 = extract<55:48>(v2999)
  t174 = extract<47:40>(v2999)
  t175 = extract<39:32>(v2999)
  t176 = extract<31:24>(v2999)
  t177 = extract<23:16>(v2999)
  t178 = extract<15:8>(v2999)
  t179 = extract<63:56>(v3012)
  t180 = extract<55:48>(v3012)
  t181 = extract<47:40>(v3012)
  t182 = extract<39:32>(v3012)
  t183 = extract<31:24>(v3012)
  t184 = extract<23:16>(v3012)
  t185 = extract<15:8>(v3012)
  t186 = extract<63:56>(v3025)
  t187 = extract<55:48>(v3025)
  t188 = extract<47:40>(v3025)
  t189 = extract<39:32>(v3025)
  t190 = extract<31:24>(v3025)
  t191 = extract<23:16>(v3025)
  t192 = extract<15:8>(v3025)
  t193 = extract<63:56>(v3038)
  t194 = extract<55:48>(v3038)
  t195 = extract<47:40>(v3038)
  t196 = extract<39:32>(v3038)
  t197 = extract<31:24>(v3038)
  t198 = extract<23:16>(v3038)
  t199 = extract<15:8>(v3038)
  t200 = extract<63:56>(v3051)
  t201 = extract<55:48>(v3051)
  t202 = extract<47:40>(v3051)
  t203 = extract<39:32>(v3051)
  t204 = extract<31:24>(v3051)
  t205 = extract<23:16>(v3051)
  t206 = extract<15:8>(v3051)
  t207 = extract<63:56>(v4439)
  t208 = extract<55:48>(v4439)
  t209 = extract<47:40>(v4439)
  t210 = extract<39:32>(v4439)
  t211 = extract<31:24>(v4439)
  t212 = extract<23:16>(v4439)
  t213 = extract<15:8>(v4439)
  t214 = extract<63:56>(v5839)
  t215 = extract<55:48>(v5839)
  t216 = extract<47:40>(v5839)
  t217 = extract<39:32>(v5839)
  t218 = extract<31:24>(v5839)
  t219 = extract<23:16>(v5839)
  t220 = extract<15:8>(v5839)
  t221 = extract<63:56>(v5872)
  t222 = extract<55:48>(v5872)
  t223 = extract<47:40>(v5872)
  t224 = extract<39:32>(v5872)
  t225 = extract<31:24>(v5872)
  t226 = extract<23:16>(v5872)
  t227 = extract<15:8>(v5872)
  t228 = extract<63:56>(v5741)
  t229 = extract<55:48>(v5741)
  t230 = extract<47:40>(v5741)
  t231 = extract<39:32>(v5741)
  t232 = extract<31:24>(v5741)
  t233 = extract<23:16>(v5741)
  t234 = extract<15:8>(v5741)
  t235 = extract<63:56>(v6511)
  t236 = extract<55:48>(v6511)
  t237 = extract<47:40>(v6511)
  t238 = extract<39:32>(v6511)
  t239 = extract<31:24>(v6511)
  t240 = extract<23:16>(v6511)
  t241 = extract<15:8>(v6511)
  t242 = extract<63:56>(v6524)
  t243 = extract<55:48>(v6524)
  t244 = extract<47:40>(v6524)
  t245 = extract<39:32>(v6524)
  t246 = extract<31:24>(v6524)
  t247 = extract<23:16>(v6524)
  t248 = extract<15:8>(v6524)
  t249 = extract<63:56>(v6204)
  t250 = extract<55:48>(v6204)
  t251 = extract<47:40>(v6204)
  t252 = extract<39:32>(v6204)
  t253 = extract<31:24>(v6204)
  t254 = extract<23:16>(v6204)
  t255 = extract<15:8>(v6204)
  t256 = extract<63:56>(v6376)
  t257 = extract<55:48>(v6376)
  t258 = extract<47:40>(v6376)
  t259 = extract<39:32>(v6376)
  t260 = extract<31:24>(v6376)
  t261 = extract<23:16>(v6376)
  t262 = extract<15:8>(v6376)
  t263 = extract<63:56>(v6436)
  t264 = extract<55:48>(v6436)
  t265 = extract<47:40>(v6436)
  t266 = extract<39:32>(v6436)
  t267 = extract<31:24>(v6436)
  t268 = extract<23:16>(v6436)
  t269 = extract<15:8>(v6436)
  t270 = extract<63:56>(v6617)
  t271 = extract<55:48>(v6617)
  t272 = extract<47:40>(v6617)
  t273 = extract<39:32>(v6617)
  t274 = extract<31:24>(v6617)
  t275 = extract<23:16>(v6617)
  t276 = extract<15:8>(v6617)
  t277 = extract<63:56>(v6650)
  t278 = extract<55:48>(v6650)
  t279 = extract<47:40>(v6650)
  t280 = extract<39:32>(v6650)
  t281 = extract<31:24>(v6650)
  t282 = extract<23:16>(v6650)
  t283 = extract<15:8>(v6650)
  t284 = extract<63:56>(v6896)
  t285 = extract<55:48>(v6896)
  t286 = extract<47:40>(v6896)
  t287 = extract<39:32>(v6896)
  t288 = extract<31:24>(v6896)
  t289 = extract<23:16>(v6896)
  t290 = extract<15:8>(v6896)
  t291 = extract<63:56>(v7218)
  t292 = extract<55:48>(v7218)
  t293 = extract<47:40>(v7218)
  t294 = extract<39:32>(v7218)
  t295 = extract<31:24>(v7218)
  t296 = extract<23:16>(v7218)
  t297 = extract<15:8>(v7218)
  t298 = extract<63:56>(v7248)
  t299 = extract<55:48>(v7248)
  t300 = extract<47:40>(v7248)
  t301 = extract<39:32>(v7248)
  t302 = extract<31:24>(v7248)
  t303 = extract<23:16>(v7248)
  t304 = extract<15:8>(v7248)
  t305 = extract<7:0>(v7389)
  t306 = (0x2 * extract<7:0>(v7389))
  t307 = (0x3 * extract<7:0>(v7389))
  t308 = (0x4 * extract<7:0>(v7389))
  t309 = (0x5 * extract<7:0>(v7389))
  t310 = (0x6 * extract<7:0>(v7389))
  t311 = (0x7 * extract<7:0>(v7389))
  t312 = (0x8 * extract<7:0>(v7389))
  t313 = (0x9 * extract<7:0>(v7389))
  t314 = (0xa * extract<7:0>(v7389))
  t315 = (0xb * extract<7:0>(v7389))
  t316 = (0xc * extract<7:0>(v7389))
  t317 = (0xd * extract<7:0>(v7389))
  t318 = (0xe * extract<7:0>(v7389))
  t319 = (0xf * extract<7:0>(v7389))
  t320 = (0x10 * extract<7:0>(v7389))
  t321 = (0x11 * extract<7:0>(v7389))
  t322 = (0x12 * extract<7:0>(v7389))
  t323 = (0x13 * extract<7:0>(v7389))
  t324 = (0x14 * extract<7:0>(v7389))
  t325 = (0x15 * extract<7:0>(v7389))
  t326 = (0x16 * extract<7:0>(v7389))
  t327 = (0x17 * extract<7:0>(v7389))
  t328 = (0x18 * extract<7:0>(v7389))
  t329 = (0x19 * extract<7:0>(v7389))
  t330 = (0x1a * extract<7:0>(v7389))
  t331 = (0x1b * extract<7:0>(v7389))
  t332 = (0x1c * extract<7:0>(v7389))
  t333 = (0x1d * extract<7:0>(v7389))
  t334 = (0x1e * extract<7:0>(v7389))
  t335 = (0x1f * extract<7:0>(v7389))
  t336 = (0x20 * extract<7:0>(v7389))
  t337 = (0x21 * extract<7:0>(v7389))
  t338 = (0x22 * extract<7:0>(v7389))
  t339 = (0x23 * extract<7:0>(v7389))
  t340 = (0x24 * extract<7:0>(v7389))
  t341 = (0x25 * extract<7:0>(v7389))
  t342 = (0x26 * extract<7:0>(v7389))
  t343 = (0x27 * extract<7:0>(v7389))
  t344 = (0x28 * extract<7:0>(v7389))
  t345 = (0x29 * extract<7:0>(v7389))
  t346 = (0x2a * extract<7:0>(v7389))
  t347 = (0x2b * extract<7:0>(v7389))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428b09f8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a3598a: mov rbp, rsp
    rbp = v2770;

    // 0x140a35994: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a3599f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140a359a8: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140a359b6: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140a359be: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140a35a00: mov rcx, r11
    rcx = v2887;

    // 0x140a35a13: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140a35a1f: imul rsi, rbx
    rsi = v2901;

    // 0x140a35a2d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140a35a39: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x140a35a41: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140a35a50: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140a35a5c: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140a35a6b: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140a35a77: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140a35a86: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140a35a95: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140a35aa4: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140a35ad2: mov rcx, r11
    rcx = v2887;

    // 0x140a35ad8: mov rax, rcx
    rax = v3090;

    // 0x140a35aeb: imul rsi, rbx
    rsi = v3110;

    // 0x140a35b12: imul rsi, rbx
    rsi = v3157;

    // 0x140a35b35: mov r14, rax
    r14 = v3213;

    // 0x140a35b45: mov rsi, r8
    rsi = v2833;

    // 0x140a35b48: mov r12, r8
    r12 = v2833;

    // 0x140a35b8c: mov rsi, r14
    rsi = v3215;

    // 0x140a35b93: imul rax, rbx
    rax = v3295;

    // 0x140a35bc9: imul r8, rdx
    r8 = v3359;

    // 0x140a35bff: add rax, r14
    rax = v3425;

    // 0x140a35c13: mov r12, r13
    r12 = v2835;

    // 0x140a35c36: imul rcx, rbx
    rcx = v3497;

    // 0x140a35c5a: imul r14, rdx
    r14 = v3536;

    // 0x140a35c95: add rax, r13
    rax = v3601;

    // 0x140a35ca9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3066;

    // 0x140a35cad: mov r14, rsi
    r14 = v3634;

    // 0x140a35cb0: xor r14, r8
    r14 = v3632;

    // 0x140a35cb7: mov rcx, r14
    rcx = v3645;

    // 0x140a35cbe: mov rax, r14
    rax = v3645;

    // 0x140a35cd2: mov r13, rsi
    r13 = v3634;

    // 0x140a35cd5: mov r15, rsi
    r15 = v3634;

    // 0x140a35cd8: xor r13, rdx
    r13 = v3674;

    // 0x140a35cdf: mov rcx, r13
    rcx = v3687;

    // 0x140a35ce6: mov rsi, r13
    rsi = v3687;

    // 0x140a35d08: mov r14, r15
    r14 = v3678;

    // 0x140a35d0b: xor r14, rdx
    r14 = v3738;

    // 0x140a35d12: mov rcx, r14
    rcx = v3749;

    // 0x140a35d19: mov r8, r14
    r8 = v3749;

    // 0x140a35d20: shr r8, cl
    r8 = v3764;

    // 0x140a35d37: mov r14, r15
    r14 = v3678;

    // 0x140a35d3a: xor r14, rdx
    r14 = v3796;

    // 0x140a35d41: mov rcx, r14
    rcx = v3807;

    // 0x140a35d48: mov r13, r14
    r13 = v3807;

    // 0x140a35da1: mov rax, r15
    rax = v3678;

    // 0x140a35da4: xor rax, rdx
    rax = v3916;

    // 0x140a35dab: mov rcx, rax
    rcx = v3927;

    // 0x140a35db2: mov r13, rax
    r13 = v3927;

    // 0x140a35dff: mov rdi, rcx
    rdi = v4021;

    // 0x140a35e0c: mov rsi, r10
    rsi = v2831;

    // 0x140a35e16: mov rcx, rsi
    rcx = v4036;

    // 0x140a35e1d: mov rax, rsi
    rax = v4036;

    // 0x140a35e2a: mov r13, rdi
    r13 = v4065;

    // 0x140a35e42: mov rsi, r10
    rsi = v2831;

    // 0x140a35e4c: mov rcx, rsi
    rcx = v4107;

    // 0x140a35e53: mov rdi, rsi
    rdi = v4107;

    // 0x140a35e74: mov r9, rcx
    r9 = v4156;

    // 0x140a35e88: mov rsi, r10
    rsi = v2831;

    // 0x140a35e92: mov rcx, rsi
    rcx = v4187;

    // 0x140a35e99: mov r8, rsi
    r8 = v4187;

    // 0x140a35eb7: mov rsi, r10
    rsi = v2831;

    // 0x140a35ec1: mov rcx, rsi
    rcx = v4245;

    // 0x140a35ec8: mov rdi, rsi
    rdi = v4245;

    // 0x140a35edf: mov r15, rcx
    r15 = v4276;

    // 0x140a35f00: mov rsi, rcx
    rsi = v4316;

    // 0x140a35f21: sub r8, r14
    r8 = v4360;

    // 0x140a35f24: imul r8, rcx
    r8 = v4362;

    // 0x140a35f28: mov rcx, r15
    rcx = v4283;

    // 0x140a35f36: mov rdi, rdx
    rdi = v4397;

    // 0x140a35f4a: mov rcx, r10
    rcx = v4410;

    // 0x140a35f51: mov rsi, r10
    rsi = v4410;

    // 0x140a35f5b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2909;

    // 0x140a35f7d: add r8, r14
    r8 = v4370;

    // 0x140a35f94: add r15, r8
    r15 = v4490;

    // 0x140a35fa1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2973;

    // 0x140a35fa5: mov rsi, rdi
    rsi = v4530;

    // 0x140a35fa8: xor rsi, rax
    rsi = v4528;

    // 0x140a35faf: mov rcx, rsi
    rcx = v4541;

    // 0x140a35fb6: mov rdx, rsi
    rdx = v4541;

    // 0x140a35fc3: mov rsi, rdi
    rsi = v4530;

    // 0x140a35fc6: mov r14, rdi
    r14 = v4530;

    // 0x140a35fd3: xor rsi, r8
    rsi = v4581;

    // 0x140a35fda: mov rcx, rsi
    rcx = v4590;

    // 0x140a35fe1: mov rdi, rsi
    rdi = v4590;

    // 0x140a35ff9: mov rax, r14
    rax = v4579;

    // 0x140a36006: xor rax, rsi
    rax = v4643;

    // 0x140a3600d: mov rcx, rax
    rcx = v4652;

    // 0x140a36014: mov r8, rax
    r8 = v4652;

    // 0x140a36042: mov r13, r12
    r13 = v3469;

    // 0x140a36048: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3330;

    // 0x140a36063: imul r12, rsi
    r12 = v4732;

    // 0x140a36070: mov rsi, r14
    rsi = v4579;

    // 0x140a3607d: xor rsi, rdi
    rsi = v4775;

    // 0x140a36084: mov rcx, rsi
    rcx = v4784;

    // 0x140a3608b: mov r8, rsi
    r8 = v4784;

    // 0x140a360b2: mov r10, rsi
    r10 = v4848;

    // 0x140a360b5: mov rsi, r14
    rsi = v4579;

    // 0x140a360c2: xor rsi, rdi
    rsi = v4854;

    // 0x140a360c9: mov rcx, rsi
    rcx = v4863;

    // 0x140a360d0: mov r8, rsi
    r8 = v4863;

    // 0x140a360e0: mov rbx, r10
    rbx = v4894;

    // 0x140a360f8: mov rax, r8
    rax = v4925;

    // 0x140a36101: mov rdx, r14
    rdx = v4579;

    // 0x140a3610e: xor rdx, rsi
    rdx = v4963;

    // 0x140a36115: mov rcx, rdx
    rcx = v4972;

    // 0x140a3611c: mov rdi, rdx
    rdi = v4972;

    // 0x140a3613a: mov rax, r14
    rax = v4579;

    // 0x140a36147: xor rax, rdx
    rax = v5024;

    // 0x140a3614e: mov rcx, rax
    rcx = v5033;

    // 0x140a36155: mov rsi, rax
    rsi = v5033;

    // 0x140a3615c: shr rsi, cl
    rsi = v5048;

    // 0x140a36176: mov rax, r14
    rax = v4579;

    // 0x140a36183: xor rax, rdi
    rax = v5091;

    // 0x140a3618a: mov rcx, rax
    rcx = v5100;

    // 0x140a36191: mov r10, rax
    r10 = v5100;

    // 0x140a361b6: mov r8, qword ptr [rbp - 0x20]
    r8 = v3303;

    // 0x140a361c0: lea rdi, [r12 + r11]
    rdi = v4753;

    // 0x140a361e6: mov r10, r14
    r10 = v4579;

    // 0x140a361e9: mov r9, r14
    r9 = v4579;

    // 0x140a361f6: xor r10, rbx
    r10 = v5221;

    // 0x140a361fd: mov rcx, r10
    rcx = v5230;

    // 0x140a36204: mov r14, r10
    r14 = v5230;

    // 0x140a36239: xor r9, rbx
    r9 = v5303;

    // 0x140a36240: mov rcx, r9
    rcx = v5312;

    // 0x140a36247: mov r14, r9
    r14 = v5312;

    // 0x140a36267: sub r14, r11
    r14 = v5376;

    // 0x140a3626a: sub r14, rax
    r14 = v5384;

    // 0x140a36281: add rdi, rax
    rdi = v5410;

    // 0x140a36295: mov rbx, r8
    rbx = v5343;

    // 0x140a3629c: add rax, rcx
    rax = v5428;

    // 0x140a362a6: mov r8, r13
    r8 = v4717;

    // 0x140a362af: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3993;

    // 0x140a362b6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2805;

    // 0x140a362ba: sub rdi, rsi
    rdi = v5492;

    // 0x140a362bd: mov r13, qword ptr [rbp - 0x38]
    r13 = v4065;

    // 0x140a362c1: mov rax, r13
    rax = v5502;

    // 0x140a362c8: mov r10, qword ptr [rbp - 0x60]
    r10 = v4454;

    // 0x140a362cc: or r10, qword ptr [rbp - 0x80]
    r10 = v4342;

    // 0x140a362d0: add rsi, rax
    rsi = v5506;

    // 0x140a362d3: mov r11, qword ptr [rbp - 0x90]
    r11 = v3038;

    // 0x140a362da: sub r11, rsi
    r11 = v5527;

    // 0x140a362dd: imul r11, r10
    r11 = v5529;

    // 0x140a362e5: add rax, r11
    rax = v5537;

    // 0x140a362e8: sub rdi, rax
    rdi = t1;

    // 0x140a362f8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2833;

    // 0x140a362fc: mov rcx, rdx
    rcx = v5577;

    // 0x140a362ff: sub rcx, rsi
    rcx = v5579;

    // 0x140a36312: mov r14, r8
    r14 = v5472;

    // 0x140a36329: xor rax, qword ptr [rbp - 0x40]
    rax = t2;

    // 0x140a3632d: sub rax, rsi
    rax = v5629;

    // 0x140a36330: sub rax, r11
    rax = t3;

    // 0x140a36333: mov r12, qword ptr [rbp - 0x48]
    r12 = v4740;

    // 0x140a36337: imul rax, r12
    rax = v5644;

    // 0x140a3633b: sub rdi, rax
    rdi = t4;

    // 0x140a3633e: mov r9, qword ptr [rbp - 0x10]
    r9 = v4894;

    // 0x140a36346: sub rcx, r11
    rcx = t5;

    // 0x140a36349: sub rcx, rax
    rcx = t6;

    // 0x140a3634c: sub rcx, rdi
    rcx = v5680;

    // 0x140a36359: add r8, rcx
    r8 = t7;

    // 0x140a3635c: add r11, rsi
    r11 = v5537;

    // 0x140a3635f: add r11, rax
    r11 = t8;

    // 0x140a36362: add r11, rdi
    r11 = v5714;

    // 0x140a36365: or rbx, qword ptr [rbp - 0x68]
    rbx = v5191;

    // 0x140a3636d: add r11, r8
    r11 = v5722;

    // 0x140a3637d: mov rcx, rdx
    rcx = v5577;

    // 0x140a36380: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3025;

    // 0x140a36387: sub rcx, rsi
    rcx = t9;

    // 0x140a3638a: add rcx, rax
    rcx = t10;

    // 0x140a3638d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2818;

    // 0x140a36391: sub rdx, rsi
    rdx = t11;

    // 0x140a36394: mov r14, r12
    r14 = v5652;

    // 0x140a36397: or r14, r9
    r14 = v5788;

    // 0x140a3639d: or r14, r13
    r14 = v5797;

    // 0x140a363a0: imul rdx, r14
    rdx = v5780;

    // 0x140a363a4: lea rax, [rdx + rsi]
    rax = t12;

    // 0x140a363a8: sub rcx, rdx
    rcx = t13;

    // 0x140a363b5: add rdx, rcx
    rdx = t14;

    // 0x140a363bc: add rdx, rax
    rdx = v5815;

    // 0x140a363cd: mov rax, qword ptr [rbp - 0x28]
    rax = v2945;

    // 0x140a363d1: imul rcx, rax
    rcx = t15;

    // 0x140a363d9: mov r12, rbx
    r12 = v5730;

    // 0x140a363dc: add rcx, rax
    rcx = v5860;

    // 0x140a363e3: mov rax, qword ptr [rbp - 0x58]
    rax = v3993;

    // 0x140a363e7: mov r9, rax
    r9 = v5891;

    // 0x140a36411: or r8, r10
    r8 = v5931;

    // 0x140a3643d: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3448;

    // 0x140a36444: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3613;

    // 0x140a3648a: or rax, rcx
    rax = v6117;

    // 0x140a36497: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5472;

    // 0x140a364a5: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2960;

    // 0x140a364ac: sub rsi, rax
    rsi = v6150;

    // 0x140a364af: imul rsi, r14
    rsi = v6152;

    // 0x140a364b3: sub rcx, rax
    rcx = v6142;

    // 0x140a364b6: add rax, rsi
    rax = v6160;

    // 0x140a364b9: sub rcx, rsi
    rcx = t16;

    // 0x140a364c6: add r10, rcx
    r10 = t17;

    // 0x140a364c9: mov rsi, r12
    rsi = v5870;

    // 0x140a364d0: add r10, rax
    r10 = v6172;

    // 0x140a364e0: mov r13, qword ptr [rbp - 0x50]
    r13 = v2973;

    // 0x140a364e4: mov rdx, r13
    rdx = v6221;

    // 0x140a364f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v5512;

    // 0x140a364fb: or r9, qword ptr [rbp - 0x38]
    r9 = v6243;

    // 0x140a364ff: imul r9, rax
    r9 = v6235;

    // 0x140a3651c: mov r12, qword ptr [rbp - 0x48]
    r12 = v4740;

    // 0x140a36520: imul rdx, r12
    rdx = v6274;

    // 0x140a36537: mov rdx, rsi
    rdx = v6198;

    // 0x140a3653a: or rdx, qword ptr [rbp - 0x10]
    rdx = v4894;

    // 0x140a36542: add r8, rax
    r8 = v6322;

    // 0x140a3654f: mov rax, qword ptr [rbp - 0x110]
    rax = v2986;

    // 0x140a36556: imul r9, rax
    r9 = t18;

    // 0x140a3655e: mov r15, rsi
    r15 = v6198;

    // 0x140a36568: add r9, rax
    r9 = v6353;

    // 0x140a3656b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2999;

    // 0x140a3656f: mov rcx, rsi
    rcx = v6384;

    // 0x140a36572: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3066;

    // 0x140a36576: sub rcx, rbx
    rcx = v6386;

    // 0x140a36579: imul rcx, r14
    rcx = v6390;

    // 0x140a36587: imul rax, rsi
    rax = t19;

    // 0x140a3658b: sub rax, rbx
    rax = v6404;

    // 0x140a3658e: sub rax, rcx
    rax = t20;

    // 0x140a36595: add rax, rcx
    rax = v6398;

    // 0x140a36598: add rax, rbx
    rax = v6428;

    // 0x140a3659b: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4316;

    // 0x140a365b0: mov r14, qword ptr [rbp - 0x118]
    r14 = v3012;

    // 0x140a365b7: sub r14, rcx
    r14 = v6459;

    // 0x140a365ba: mov sil, byte ptr [rbp - 1]
    rsi = t21;

    // 0x140a365c8: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5453;

    // 0x140a365cf: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2673;

    // 0x140a365de: mov r11, qword ptr [rbp - 0x30]
    r11 = v5839;

    // 0x140a365e6: mov r11, qword ptr [rbp - 0x28]
    r11 = v5872;

    // 0x140a3660d: setne al
    rax = t22;

    // 0x140a36610: or al, sil
    rax = t22;

    // 0x140a36613: and al, bl
    rax = t23;

    // 0x140a36618: or rax, r12
    rax = v6298;

    // 0x140a3661b: or rax, rdx
    rax = v6599;

    // 0x140a3661e: imul rax, r14
    rax = v6461;

    // 0x140a36622: add rax, rcx
    rax = v6613;

    // 0x140a36636: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3038;

    // 0x140a3663d: imul rax, rcx
    rax = t24;

    // 0x140a36641: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6198;

    // 0x140a3664c: add rax, rcx
    rax = v6638;

    // 0x140a36670: xor rax, qword ptr [rbp - 0x40]
    rax = t25;

    // 0x140a36674: mov r9, qword ptr [rbp - 0x128]
    r9 = v3051;

    // 0x140a3667b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4008;

    // 0x140a36682: sub r9, r10
    r9 = v6695;

    // 0x140a3668f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4065;

    // 0x140a366a9: add r10, rsi
    r10 = v6721;

    // 0x140a366ac: sub rax, r10
    rax = v6688;

    // 0x140a366af: imul rax, qword ptr [rbp - 0x18]
    rax = v6733;

    // 0x140a366b4: add rsi, rax
    rsi = v6741;

    // 0x140a366b7: sub r9, rsi
    r9 = t26;

    // 0x140a366c7: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2958;

    // 0x140a366ce: add rcx, rdi
    rcx = v6770;

    // 0x140a366d1: sub rdi, r10
    rdi = v6770;

    // 0x140a366d7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2909;

    // 0x140a366de: sub rsi, r10
    rsi = v6796;

    // 0x140a366e1: sub rsi, rax
    rsi = t27;

    // 0x140a366e4: imul rsi, r12
    rsi = v6806;

    // 0x140a366e8: sub r9, rsi
    r9 = t28;

    // 0x140a366eb: mov r11, qword ptr [rbp - 0x10]
    r11 = v4894;

    // 0x140a366f3: sub rdi, rax
    rdi = t29;

    // 0x140a366f6: sub rdi, rsi
    rdi = t30;

    // 0x140a366f9: mov r8, rsi
    r8 = v6814;

    // 0x140a366fc: sub rdi, r9
    rdi = v6840;

    // 0x140a36709: add rsi, rdi
    rsi = t31;

    // 0x140a36710: add rax, r10
    rax = v6741;

    // 0x140a36713: add rax, r8
    rax = t32;

    // 0x140a36716: add rax, r9
    rax = v6880;

    // 0x140a36719: add rax, rsi
    rax = v6888;

    // 0x140a36723: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3872;

    // 0x140a3672a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4925;

    // 0x140a36748: mov rdi, rsi
    rdi = v6937;

    // 0x140a3675c: add rsi, rax
    rsi = v6949;

    // 0x140a36770: add rax, rdx
    rax = v6980;

    // 0x140a36773: imul rax, qword ptr [rbp - 0x80]
    rax = v6982;

    // 0x140a3678d: sub rdx, rsi
    rdx = v6994;

    // 0x140a3679d: imul rdi, r12
    rdi = v7026;

    // 0x140a367b5: sub rdx, r8
    rdx = v7038;

    // 0x140a367ca: sub rdx, r9
    rdx = v7060;

    // 0x140a367e2: add rcx, rsi
    rcx = v7104;

    // 0x140a367e8: add rcx, r8
    rcx = v7120;

    // 0x140a367eb: add rcx, r9
    rcx = v7128;

    // 0x140a367ee: add rcx, r10
    rcx = v7136;

    // 0x140a36801: mov r12, r13
    r12 = v6487;

    // 0x140a3680b: pop rbp
    rbp = v2057;

    // 0x1403c96c1: mov rsp, r12
    rsp = v7170;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5741;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6511;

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
    rsi = v6524;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6204;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6343;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6376;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6436;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6617;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6650;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6896;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7198;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v7198;

    // 0x140016112: imul r9, r8
    r9 = t33;

    // 0x140016116: mov r10, r9
    r10 = v7314;

    // 0x140016119: shr r10, 0x20
    r10 = t34;

    // 0x14001611d: mov rcx, r9
    rcx = v7314;

    // 0x140016120: shr rcx, 0x3c
    rcx = t35;

    // 0x140016124: shr r10, cl
    r10 = t36;

    // 0x140016127: xor r10, r9
    r10 = t37;

    // 0x14001612a: imul r10, r8
    r10 = t38;

    // 0x14001612e: xor r10, rax
    r10 = t39;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t40;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t41;

    // 0x140016155: xor rcx, rax
    rcx = t42;

    // 0x140016158: xor rcx, rdx
    rcx = t43;

    // 0x140016165: imul rax, r10
    rax = t44;

    // 0x140016170: sub rdx, rax
    rdx = t45;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t46;
    *(uint8_t*)0x7fff001fee4e = t47;
    *(uint8_t*)0x7fff001fee4d = t48;
    *(uint8_t*)0x7fff001fee4c = t49;
    *(uint8_t*)0x7fff001fee4b = t50;
    *(uint8_t*)0x7fff001fee4a = t51;
    *(uint8_t*)0x7fff001fee49 = t52;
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
    *(uint8_t*)0x7fff001fee77 = t53;
    *(uint8_t*)0x7fff001fee76 = t54;
    *(uint8_t*)0x7fff001fee75 = t55;
    *(uint8_t*)0x7fff001fee74 = t56;
    *(uint8_t*)0x7fff001fee73 = t57;
    *(uint8_t*)0x7fff001fee72 = t58;
    *(uint8_t*)0x7fff001fee71 = t59;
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
    *(uint8_t*)0x7fff001fee97 = t60;
    *(uint8_t*)0x7fff001fee96 = t61;
    *(uint8_t*)0x7fff001fee95 = t62;
    *(uint8_t*)0x7fff001fee94 = t63;
    *(uint8_t*)0x7fff001fee93 = t64;
    *(uint8_t*)0x7fff001fee92 = t65;
    *(uint8_t*)0x7fff001fee91 = t66;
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
    *(uint8_t*)0x7fff001feecf = t67;
    *(uint8_t*)0x7fff001feece = t68;
    *(uint8_t*)0x7fff001feecd = t69;
    *(uint8_t*)0x7fff001feecc = t70;
    *(uint8_t*)0x7fff001feecb = t71;
    *(uint8_t*)0x7fff001feeca = t72;
    *(uint8_t*)0x7fff001feec9 = t73;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t74;
    *(uint8_t*)0x7fff001fee26 = t75;
    *(uint8_t*)0x7fff001fee25 = t76;
    *(uint8_t*)0x7fff001fee24 = t77;
    *(uint8_t*)0x7fff001fee23 = t78;
    *(uint8_t*)0x7fff001fee22 = t79;
    *(uint8_t*)0x7fff001fee21 = t80;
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
    *(uint8_t*)0x7fff001fef2f = t81;
    *(uint8_t*)0x7fff001fef2e = t82;
    *(uint8_t*)0x7fff001fef2d = t83;
    *(uint8_t*)0x7fff001fef2c = t84;
    *(uint8_t*)0x7fff001fef2b = t85;
    *(uint8_t*)0x7fff001fef2a = t86;
    *(uint8_t*)0x7fff001fef29 = t87;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t88;
    *(uint8_t*)0x7fff001fef3e = t89;
    *(uint8_t*)0x7fff001fef3d = t90;
    *(uint8_t*)0x7fff001fef3c = t91;
    *(uint8_t*)0x7fff001fef3b = t92;
    *(uint8_t*)0x7fff001fef3a = t93;
    *(uint8_t*)0x7fff001fef39 = t94;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t95;
    *(uint8_t*)0x7fff001fef46 = t96;
    *(uint8_t*)0x7fff001fef45 = t97;
    *(uint8_t*)0x7fff001fef44 = t98;
    *(uint8_t*)0x7fff001fef43 = t99;
    *(uint8_t*)0x7fff001fef42 = t100;
    *(uint8_t*)0x7fff001fef41 = t101;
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
    *(uint8_t*)0x7fff001fef67 = t102;
    *(uint8_t*)0x7fff001fef66 = t103;
    *(uint8_t*)0x7fff001fef65 = t104;
    *(uint8_t*)0x7fff001fef64 = t105;
    *(uint8_t*)0x7fff001fef63 = t106;
    *(uint8_t*)0x7fff001fef62 = t107;
    *(uint8_t*)0x7fff001fef61 = t108;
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
    *(uint8_t*)0x7fff001fef97 = t109;
    *(uint8_t*)0x7fff001fef96 = t110;
    *(uint8_t*)0x7fff001fef95 = t111;
    *(uint8_t*)0x7fff001fef94 = t112;
    *(uint8_t*)0x7fff001fef93 = t113;
    *(uint8_t*)0x7fff001fef92 = t114;
    *(uint8_t*)0x7fff001fef91 = t115;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t116;
    *(uint8_t*)0x7fff001fef9e = t117;
    *(uint8_t*)0x7fff001fef9d = t118;
    *(uint8_t*)0x7fff001fef9c = t119;
    *(uint8_t*)0x7fff001fef9b = t120;
    *(uint8_t*)0x7fff001fef9a = t121;
    *(uint8_t*)0x7fff001fef99 = t122;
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
    *(uint8_t*)0x7fff001fefb7 = t123;
    *(uint8_t*)0x7fff001fefb6 = t124;
    *(uint8_t*)0x7fff001fefb5 = t125;
    *(uint8_t*)0x7fff001fefb4 = t126;
    *(uint8_t*)0x7fff001fefb3 = t127;
    *(uint8_t*)0x7fff001fefb2 = t128;
    *(uint8_t*)0x7fff001fefb1 = t129;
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

    // 0x14048857d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428b0a09: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428b0a1a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a35989: push rbp
    *(uint8_t*)0x7fff001fee37 = t102;
    *(uint8_t*)0x7fff001fee36 = t103;
    *(uint8_t*)0x7fff001fee35 = t104;
    *(uint8_t*)0x7fff001fee34 = t105;
    *(uint8_t*)0x7fff001fee33 = t106;
    *(uint8_t*)0x7fff001fee32 = t107;
    *(uint8_t*)0x7fff001fee31 = t108;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a35998: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x27;
    *(uint8_t*)0x7fff001fed9e = 0xe6;
    *(uint8_t*)0x7fff001fed9d = 0xf5;
    *(uint8_t*)0x7fff001fed9c = 0x46;
    *(uint8_t*)0x7fff001fed9b = 0x65;
    *(uint8_t*)0x7fff001fed9a = 0xd6;
    *(uint8_t*)0x7fff001fed99 = 0xcc;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x140a359a4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t130;
    *(uint8_t*)0x7fff001fee1e = t131;
    *(uint8_t*)0x7fff001fee1d = t132;
    *(uint8_t*)0x7fff001fee1c = t133;
    *(uint8_t*)0x7fff001fee1b = t134;
    *(uint8_t*)0x7fff001fee1a = t135;
    *(uint8_t*)0x7fff001fee19 = t136;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x140a359ad: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t137;
    *(uint8_t*)0x7fff001fee06 = t138;
    *(uint8_t*)0x7fff001fee05 = t139;
    *(uint8_t*)0x7fff001fee04 = t140;
    *(uint8_t*)0x7fff001fee03 = t141;
    *(uint8_t*)0x7fff001fee02 = t142;
    *(uint8_t*)0x7fff001fee01 = t143;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x140a359dd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x54035a9e9c909485;

    // 0x140a359e0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140a359f0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x54035a9e9c909486;

    // 0x140a35a18: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t144;
    *(uint8_t*)0x7fff001fedae = t145;
    *(uint8_t*)0x7fff001fedad = t146;
    *(uint8_t*)0x7fff001fedac = t147;
    *(uint8_t*)0x7fff001fedab = t148;
    *(uint8_t*)0x7fff001fedaa = t149;
    *(uint8_t*)0x7fff001feda9 = t150;
    *(uint64_t*)0x7fff001feda8 = v2909;

    // 0x140a35a26: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140a35a35: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t151;
    *(uint8_t*)0x7fff001fee0e = t152;
    *(uint8_t*)0x7fff001fee0d = t153;
    *(uint8_t*)0x7fff001fee0c = t154;
    *(uint8_t*)0x7fff001fee0b = t155;
    *(uint8_t*)0x7fff001fee0a = t156;
    *(uint8_t*)0x7fff001fee09 = t157;
    *(uint64_t*)0x7fff001fee08 = v2945;

    // 0x140a35a49: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t158;
    *(uint8_t*)0x7fff001fed36 = t159;
    *(uint8_t*)0x7fff001fed35 = t160;
    *(uint8_t*)0x7fff001fed34 = t161;
    *(uint8_t*)0x7fff001fed33 = t162;
    *(uint8_t*)0x7fff001fed32 = t163;
    *(uint8_t*)0x7fff001fed31 = t164;
    *(uint64_t*)0x7fff001fed30 = v2960;

    // 0x140a35a58: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2973;

    // 0x140a35a64: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t165;
    *(uint8_t*)0x7fff001fed26 = t166;
    *(uint8_t*)0x7fff001fed25 = t167;
    *(uint8_t*)0x7fff001fed24 = t168;
    *(uint8_t*)0x7fff001fed23 = t169;
    *(uint8_t*)0x7fff001fed22 = t170;
    *(uint8_t*)0x7fff001fed21 = t171;
    *(uint64_t*)0x7fff001fed20 = v2986;

    // 0x140a35a73: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t172;
    *(uint8_t*)0x7fff001fedf6 = t173;
    *(uint8_t*)0x7fff001fedf5 = t174;
    *(uint8_t*)0x7fff001fedf4 = t175;
    *(uint8_t*)0x7fff001fedf3 = t176;
    *(uint8_t*)0x7fff001fedf2 = t177;
    *(uint8_t*)0x7fff001fedf1 = t178;
    *(uint64_t*)0x7fff001fedf0 = v2999;

    // 0x140a35a7f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t179;
    *(uint8_t*)0x7fff001fed1e = t180;
    *(uint8_t*)0x7fff001fed1d = t181;
    *(uint8_t*)0x7fff001fed1c = t182;
    *(uint8_t*)0x7fff001fed1b = t183;
    *(uint8_t*)0x7fff001fed1a = t184;
    *(uint8_t*)0x7fff001fed19 = t185;
    *(uint64_t*)0x7fff001fed18 = v3012;

    // 0x140a35a8e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t186;
    *(uint8_t*)0x7fff001fed3e = t187;
    *(uint8_t*)0x7fff001fed3d = t188;
    *(uint8_t*)0x7fff001fed3c = t189;
    *(uint8_t*)0x7fff001fed3b = t190;
    *(uint8_t*)0x7fff001fed3a = t191;
    *(uint8_t*)0x7fff001fed39 = t192;
    *(uint64_t*)0x7fff001fed38 = v3025;

    // 0x140a35a9d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t193;
    *(uint8_t*)0x7fff001feda6 = t194;
    *(uint8_t*)0x7fff001feda5 = t195;
    *(uint8_t*)0x7fff001feda4 = t196;
    *(uint8_t*)0x7fff001feda3 = t197;
    *(uint8_t*)0x7fff001feda2 = t198;
    *(uint8_t*)0x7fff001feda1 = t199;
    *(uint64_t*)0x7fff001feda0 = v3038;

    // 0x140a35aac: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t200;
    *(uint8_t*)0x7fff001fed0e = t201;
    *(uint8_t*)0x7fff001fed0d = t202;
    *(uint8_t*)0x7fff001fed0c = t203;
    *(uint8_t*)0x7fff001fed0b = t204;
    *(uint8_t*)0x7fff001fed0a = t205;
    *(uint8_t*)0x7fff001fed09 = t206;
    *(uint64_t*)0x7fff001fed08 = v3051;

    // 0x140a35ac1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3066;

    // 0x140a35b19: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v2958;

    // 0x140a35b2f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xca15a0ec79855240;

    // 0x140a35b4b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2833;

    // 0x140a35ba3: cmp r13, r8
    *(bytes<0>*)<sym> = 0x26d64d2bc29568;

    // 0x140a35bcd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3330;

    // 0x140a35bfb: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3303;

    // 0x140a35c02: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x1f;
    *(uint8_t*)0x7fff001fed4e = 0x2d;
    *(uint8_t*)0x7fff001fed4d = 0x2;
    *(uint8_t*)0x7fff001fed4c = 0x8e;
    *(uint8_t*)0x7fff001fed4b = 0x8;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0x3;
    *(uint64_t*)0x7fff001fed48 = v3448;

    // 0x140a35c98: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x1;
    *(uint8_t*)0x7fff001fed51 = 0x60;
    *(uint64_t*)0x7fff001fed50 = v3613;

    // 0x140a35d79: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x35;
    *(uint8_t*)0x7fff001fed2e = 0x7f;
    *(uint8_t*)0x7fff001fed2d = 0x63;
    *(uint8_t*)0x7fff001fed2c = 0x7f;
    *(uint8_t*)0x7fff001fed2b = 0x28;
    *(uint8_t*)0x7fff001fed2a = 0x13;
    *(uint8_t*)0x7fff001fed29 = 0xc7;
    *(uint64_t*)0x7fff001fed28 = v3872;

    // 0x140a35dd2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe4de30b78fc6053;

    // 0x140a35de3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3993;

    // 0x140a35df5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4008;

    // 0x140a35e2d: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4065;

    // 0x140a35e77: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x86;
    *(uint8_t*)0x7fff001fed76 = 0x41;
    *(uint8_t*)0x7fff001fed75 = 0x2f;
    *(uint8_t*)0x7fff001fed74 = 0x29;
    *(uint8_t*)0x7fff001fed73 = 0xd;
    *(uint8_t*)0x7fff001fed72 = 0xe4;
    *(uint8_t*)0x7fff001fed71 = 0x6c;
    *(uint64_t*)0x7fff001fed70 = v4156;

    // 0x140a35ee2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x43;
    *(uint8_t*)0x7fff001fed6e = 0xe9;
    *(uint8_t*)0x7fff001fed6d = 0x8c;
    *(uint8_t*)0x7fff001fed6c = 0x2a;
    *(uint8_t*)0x7fff001fed6b = 0xfb;
    *(uint8_t*)0x7fff001fed6a = 0x11;
    *(uint8_t*)0x7fff001fed69 = 0x45;
    *(uint64_t*)0x7fff001fed68 = v4276;

    // 0x140a35f03: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xaf;
    *(uint8_t*)0x7fff001fed7e = 0xf2;
    *(uint8_t*)0x7fff001fed7d = 0x59;
    *(uint8_t*)0x7fff001fed7c = 0x5;
    *(uint8_t*)0x7fff001fed7b = 0x30;
    *(uint8_t*)0x7fff001fed7a = 0x5c;
    *(uint8_t*)0x7fff001fed79 = 0x92;
    *(uint64_t*)0x7fff001fed78 = v4316;

    // 0x140a35f13: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4342;

    // 0x140a35f69: mov qword ptr [r11 + r9], rcx
    *(uint8_t*)0x7fff001fed07 = t207;
    *(uint8_t*)0x7fff001fed06 = t208;
    *(uint8_t*)0x7fff001fed05 = t209;
    *(uint8_t*)0x7fff001fed04 = t210;
    *(uint8_t*)0x7fff001fed03 = t211;
    *(uint8_t*)0x7fff001fed02 = t212;
    *(uint8_t*)0x7fff001fed01 = t213;
    *(uint64_t*)0x7fff001fed00 = v4439;

    // 0x140a35f6f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4454;

    // 0x140a3605f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4740;

    // 0x140a360ab: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd725de1544518790;

    // 0x140a360e3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4894;

    // 0x140a360f1: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x4f;
    *(uint8_t*)0x7fff001fed66 = 0x6a;
    *(uint8_t*)0x7fff001fed65 = 0xf4;
    *(uint8_t*)0x7fff001fed64 = 0x8f;
    *(uint8_t*)0x7fff001fed63 = 0x71;
    *(uint8_t*)0x7fff001fed62 = 0xf0;
    *(uint8_t*)0x7fff001fed61 = 0xf9;
    *(uint64_t*)0x7fff001fed60 = v4925;

    // 0x140a361d8: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5191;

    // 0x140a36228: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x925731944af45b45;

    // 0x140a36298: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5343;

    // 0x140a3629f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xd5;
    *(uint8_t*)0x7fff001fed86 = 0x7d;
    *(uint8_t*)0x7fff001fed85 = 0xc;
    *(uint8_t*)0x7fff001fed84 = 0xc9;
    *(uint8_t*)0x7fff001fed83 = 0xae;
    *(uint8_t*)0x7fff001fed82 = 0xab;
    *(uint8_t*)0x7fff001fed81 = 0xfa;
    *(uint64_t*)0x7fff001fed80 = v5453;

    // 0x140a362e1: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5512;

    // 0x140a36315: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x84;
    *(uint8_t*)0x7fff001fed8e = 0x33;
    *(uint8_t*)0x7fff001fed8d = 0xc6;
    *(uint8_t*)0x7fff001fed8c = 0xda;
    *(uint8_t*)0x7fff001fed8b = 0x15;
    *(uint8_t*)0x7fff001fed8a = 0x40;
    *(uint8_t*)0x7fff001fed89 = 0xcc;
    *(uint64_t*)0x7fff001fed88 = v5472;

    // 0x140a363bf: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t214;
    *(uint8_t*)0x7fff001fee06 = t215;
    *(uint8_t*)0x7fff001fee05 = t216;
    *(uint8_t*)0x7fff001fee04 = t217;
    *(uint8_t*)0x7fff001fee03 = t218;
    *(uint8_t*)0x7fff001fee02 = t219;
    *(uint8_t*)0x7fff001fee01 = t220;
    *(uint64_t*)0x7fff001fee00 = v5839;

    // 0x140a363df: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t221;
    *(uint8_t*)0x7fff001fee0e = t222;
    *(uint8_t*)0x7fff001fee0d = t223;
    *(uint8_t*)0x7fff001fee0c = t224;
    *(uint8_t*)0x7fff001fee0b = t225;
    *(uint8_t*)0x7fff001fee0a = t226;
    *(uint8_t*)0x7fff001fee09 = t227;
    *(uint64_t*)0x7fff001fee08 = v5872;

    // 0x140a3642d: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x140a3644b: mov qword ptr [rcx + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6011;

    // 0x140a3645d: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140a36468: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x140a3646f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x140a36561: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6198;

    // 0x140a365d6: mov qword ptr [r13], r15
    *(uint8_t*)0x7fff001fee47 = 0xd5;
    *(uint8_t*)0x7fff001fee46 = 0x7d;
    *(uint8_t*)0x7fff001fee45 = 0xc;
    *(uint8_t*)0x7fff001fee44 = 0xc9;
    *(uint8_t*)0x7fff001fee43 = 0xae;
    *(uint8_t*)0x7fff001fee42 = 0xab;
    *(uint8_t*)0x7fff001fee41 = 0xfa;
    *(uint64_t*)0x7fff001fee40 = v6485;

    // 0x140a365da: mov qword ptr [r13 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
    *(uint64_t*)0x7fff001fee48 = v5741;

    // 0x140a365e2: mov qword ptr [r13 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t235;
    *(uint8_t*)0x7fff001fee76 = t236;
    *(uint8_t*)0x7fff001fee75 = t237;
    *(uint8_t*)0x7fff001fee74 = t238;
    *(uint8_t*)0x7fff001fee73 = t239;
    *(uint8_t*)0x7fff001fee72 = t240;
    *(uint8_t*)0x7fff001fee71 = t241;
    *(uint64_t*)0x7fff001fee70 = v6511;

    // 0x140a365ea: mov qword ptr [r13 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t242;
    *(uint8_t*)0x7fff001feece = t243;
    *(uint8_t*)0x7fff001feecd = t244;
    *(uint8_t*)0x7fff001feecc = t245;
    *(uint8_t*)0x7fff001feecb = t246;
    *(uint8_t*)0x7fff001feeca = t247;
    *(uint8_t*)0x7fff001feec9 = t248;
    *(uint64_t*)0x7fff001feec8 = v6524;

    // 0x140a365f1: mov qword ptr [r13 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t249;
    *(uint8_t*)0x7fff001fef2e = t250;
    *(uint8_t*)0x7fff001fef2d = t251;
    *(uint8_t*)0x7fff001fef2c = t252;
    *(uint8_t*)0x7fff001fef2b = t253;
    *(uint8_t*)0x7fff001fef2a = t254;
    *(uint8_t*)0x7fff001fef29 = t255;
    *(uint64_t*)0x7fff001fef28 = v6204;

    // 0x140a365f8: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0xe8;
    *(uint8_t*)0x7fff001fef36 = 0x34;
    *(uint8_t*)0x7fff001fef35 = 0x94;
    *(uint8_t*)0x7fff001fef34 = 0x30;
    *(uint8_t*)0x7fff001fef33 = 0x2b;
    *(uint8_t*)0x7fff001fef32 = 0x9d;
    *(uint8_t*)0x7fff001fef31 = 0x82;
    *(uint64_t*)0x7fff001fef30 = v6343;

    // 0x140a365ff: mov qword ptr [r13 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t256;
    *(uint8_t*)0x7fff001fef3e = t257;
    *(uint8_t*)0x7fff001fef3d = t258;
    *(uint8_t*)0x7fff001fef3c = t259;
    *(uint8_t*)0x7fff001fef3b = t260;
    *(uint8_t*)0x7fff001fef3a = t261;
    *(uint8_t*)0x7fff001fef39 = t262;
    *(uint64_t*)0x7fff001fef38 = v6376;

    // 0x140a36606: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t263;
    *(uint8_t*)0x7fff001fef46 = t264;
    *(uint8_t*)0x7fff001fef45 = t265;
    *(uint8_t*)0x7fff001fef44 = t266;
    *(uint8_t*)0x7fff001fef43 = t267;
    *(uint8_t*)0x7fff001fef42 = t268;
    *(uint8_t*)0x7fff001fef41 = t269;
    *(uint64_t*)0x7fff001fef40 = v6436;

    // 0x140a36625: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t270;
    *(uint8_t*)0x7fff001fef66 = t271;
    *(uint8_t*)0x7fff001fef65 = t272;
    *(uint8_t*)0x7fff001fef64 = t273;
    *(uint8_t*)0x7fff001fef63 = t274;
    *(uint8_t*)0x7fff001fef62 = t275;
    *(uint8_t*)0x7fff001fef61 = t276;
    *(uint64_t*)0x7fff001fef60 = v6617;

    // 0x140a3664f: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t277;
    *(uint8_t*)0x7fff001fef9e = t278;
    *(uint8_t*)0x7fff001fef9d = t279;
    *(uint8_t*)0x7fff001fef9c = t280;
    *(uint8_t*)0x7fff001fef9b = t281;
    *(uint8_t*)0x7fff001fef9a = t282;
    *(uint8_t*)0x7fff001fef99 = t283;
    *(uint64_t*)0x7fff001fef98 = v6650;

    // 0x140a3671c: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t284;
    *(uint8_t*)0x7fff001fefb6 = t285;
    *(uint8_t*)0x7fff001fefb5 = t286;
    *(uint8_t*)0x7fff001fefb4 = t287;
    *(uint8_t*)0x7fff001fefb3 = t288;
    *(uint8_t*)0x7fff001fefb2 = t289;
    *(uint8_t*)0x7fff001fefb1 = t290;
    *(uint64_t*)0x7fff001fefb0 = v6896;

    // 0x140a3675f: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x7;
    *(uint8_t*)0x7fff001fefde = 0xc3;
    *(uint8_t*)0x7fff001fefdd = 0x58;
    *(uint8_t*)0x7fff001fefdc = 0xea;
    *(uint8_t*)0x7fff001fefdb = 0x97;
    *(uint8_t*)0x7fff001fefda = 0x3c;
    *(uint8_t*)0x7fff001fefd9 = 0x68;
    *(uint64_t*)0x7fff001fefd8 = v6961;

    // 0x1403c96c4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x1403c96c9;

    // 0x1403c96d1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x1403c96d5;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t291;
    *(uint8_t*)0x7fff001feff6 = t292;
    *(uint8_t*)0x7fff001feff5 = t293;
    *(uint8_t*)0x7fff001feff4 = t294;
    *(uint8_t*)0x7fff001feff3 = t295;
    *(uint8_t*)0x7fff001feff2 = t296;
    *(uint8_t*)0x7fff001feff1 = t297;
    *(uint64_t*)0x7fff001feff0 = v7218;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t298;
    *(uint8_t*)0x7fff001fefee = t299;
    *(uint8_t*)0x7fff001fefed = t300;
    *(uint8_t*)0x7fff001fefec = t301;
    *(uint8_t*)0x7fff001fefeb = t302;
    *(uint8_t*)0x7fff001fefea = t303;
    *(uint8_t*)0x7fff001fefe9 = t304;
    *(uint64_t*)0x7fff001fefe8 = v7248;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x4269004ff282440c: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t305;
    *(uint8_t*)0x7fd1df0e56f531d4 = t305;

    // 0x4269004ff282440e: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t306;
    *(uint8_t*)0x7fd1df0e56f531d4 = t306;

    // 0x4269004ff2824410: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t307;
    *(uint8_t*)0x7fd1df0e56f531d4 = t307;

    // 0x4269004ff2824412: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t308;
    *(uint8_t*)0x7fd1df0e56f531d4 = t308;

    // 0x4269004ff2824414: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t309;
    *(uint8_t*)0x7fd1df0e56f531d4 = t309;

    // 0x4269004ff2824416: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t310;
    *(uint8_t*)0x7fd1df0e56f531d4 = t310;

    // 0x4269004ff2824418: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t311;
    *(uint8_t*)0x7fd1df0e56f531d4 = t311;

    // 0x4269004ff282441a: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t312;
    *(uint8_t*)0x7fd1df0e56f531d4 = t312;

    // 0x4269004ff282441c: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t313;
    *(uint8_t*)0x7fd1df0e56f531d4 = t313;

    // 0x4269004ff282441e: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t314;
    *(uint8_t*)0x7fd1df0e56f531d4 = t314;

    // 0x4269004ff2824420: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t315;
    *(uint8_t*)0x7fd1df0e56f531d4 = t315;

    // 0x4269004ff2824422: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t316;
    *(uint8_t*)0x7fd1df0e56f531d4 = t316;

    // 0x4269004ff2824424: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t317;
    *(uint8_t*)0x7fd1df0e56f531d4 = t317;

    // 0x4269004ff2824426: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t318;
    *(uint8_t*)0x7fd1df0e56f531d4 = t318;

    // 0x4269004ff2824428: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t319;
    *(uint8_t*)0x7fd1df0e56f531d4 = t319;

    // 0x4269004ff282442a: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t320;
    *(uint8_t*)0x7fd1df0e56f531d4 = t320;

    // 0x4269004ff282442c: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t321;
    *(uint8_t*)0x7fd1df0e56f531d4 = t321;

    // 0x4269004ff282442e: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t322;
    *(uint8_t*)0x7fd1df0e56f531d4 = t322;

    // 0x4269004ff2824430: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t323;
    *(uint8_t*)0x7fd1df0e56f531d4 = t323;

    // 0x4269004ff2824432: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t324;
    *(uint8_t*)0x7fd1df0e56f531d4 = t324;

    // 0x4269004ff2824434: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t325;
    *(uint8_t*)0x7fd1df0e56f531d4 = t325;

    // 0x4269004ff2824436: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t326;
    *(uint8_t*)0x7fd1df0e56f531d4 = t326;

    // 0x4269004ff2824438: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t327;
    *(uint8_t*)0x7fd1df0e56f531d4 = t327;

    // 0x4269004ff282443a: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t328;
    *(uint8_t*)0x7fd1df0e56f531d4 = t328;

    // 0x4269004ff282443c: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t329;
    *(uint8_t*)0x7fd1df0e56f531d4 = t329;

    // 0x4269004ff282443e: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t330;
    *(uint8_t*)0x7fd1df0e56f531d4 = t330;

    // 0x4269004ff2824440: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t331;
    *(uint8_t*)0x7fd1df0e56f531d4 = t331;

    // 0x4269004ff2824442: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t332;
    *(uint8_t*)0x7fd1df0e56f531d4 = t332;

    // 0x4269004ff2824444: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t333;
    *(uint8_t*)0x7fd1df0e56f531d4 = t333;

    // 0x4269004ff2824446: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t334;
    *(uint8_t*)0x7fd1df0e56f531d4 = t334;

    // 0x4269004ff2824448: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t335;
    *(uint8_t*)0x7fd1df0e56f531d4 = t335;

    // 0x4269004ff282444a: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t336;
    *(uint8_t*)0x7fd1df0e56f531d4 = t336;

    // 0x4269004ff282444c: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t337;
    *(uint8_t*)0x7fd1df0e56f531d4 = t337;

    // 0x4269004ff282444e: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t338;
    *(uint8_t*)0x7fd1df0e56f531d4 = t338;

    // 0x4269004ff2824450: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t339;
    *(uint8_t*)0x7fd1df0e56f531d4 = t339;

    // 0x4269004ff2824452: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t340;
    *(uint8_t*)0x7fd1df0e56f531d4 = t340;

    // 0x4269004ff2824454: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t341;
    *(uint8_t*)0x7fd1df0e56f531d4 = t341;

    // 0x4269004ff2824456: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t342;
    *(uint8_t*)0x7fd1df0e56f531d4 = t342;

    // 0x4269004ff2824458: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t343;
    *(uint8_t*)0x7fd1df0e56f531d4 = t343;

    // 0x4269004ff282445a: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t344;
    *(uint8_t*)0x7fd1df0e56f531d4 = t344;

    // 0x4269004ff282445c: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t345;
    *(uint8_t*)0x7fd1df0e56f531d4 = t345;

    // 0x4269004ff282445e: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t346;
    *(uint8_t*)0x7fd1df0e56f531d4 = t346;

    // 0x4269004ff2824460: add byte ptr [rax], al
    *(uint8_t*)0x7fd1df0e56f531d4 = t347;
    *(uint8_t*)0x7fd1df0e56f531d4 = t347;
```

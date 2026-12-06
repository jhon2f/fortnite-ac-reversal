# Devirtualized pseudocode — chain driver_1403f1bca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f1bca` |
| seed | `0xdf475686b7f73da4` |
| insns_emulated | `3483` |
| expected_insns | `958` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x97499d87200b4a79` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 907 |
| raw mem_writes | 6232 |
| stmts after lifting | 2357 |
| constant-only writes before fold | 1491 |
| constant-only writes after fold  | 1491 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 741 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x97499d87200b3777
   rcx = 0xb347f82b25a6759b
   rdx = 0xd7deece9f8ad13fd
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x97499d87200b4a7b
```

## CSE common sub-expressions

```
    t1 = (v3538 ^ v3536)
    t2 = (v3542 * v3536)
    t3 = (v3553 >> 0x3c)
    t4 = (v3562 >> 0x20)
    t5 = (v3564 >> (zext<64>(extract<7:0>(v3555)) & 0x3f))
    t6 = (v3580 ^ v3578)
    t7 = (v3582 * v3578)
    t8 = (v3593 >> 0x3c)
    t9 = (v3602 >> 0x20)
   t10 = (v3604 >> (zext<64>(extract<7:0>(v3595)) & 0x3f))
   t11 = (v3571 ^ v3549)
   t12 = (v3618 * v3536)
   t13 = (v3611 ^ v3589)
   t14 = (v3629 * v3578)
   t15 = (v3636 ^ v3625)
   t16 = (v3674 ^ v3661)
   t17 = (v3676 * v3661)
   t18 = (v3687 >> 0x3c)
   t19 = (v3696 >> 0x20)
   t20 = (v3698 >> (zext<64>(extract<7:0>(v3689)) & 0x3f))
   t21 = (v3705 ^ v3683)
   t22 = (v3712 * v3661)
   t23 = (v3719 ^ v3625)
   t24 = (v3757 ^ v3755)
   t25 = (v3759 * v3755)
   t26 = (v3770 >> 0x3c)
   t27 = (v3779 >> 0x20)
   t28 = (v3781 >> (zext<64>(extract<7:0>(v3772)) & 0x3f))
   t29 = (v3788 ^ v3766)
   t30 = (v3795 * v3755)
   t31 = (v3802 ^ v3625)
   t32 = concat(0x0, ((v3821 == 1) ? 0x1 : 0x0))
   t33 = concat(extract<63:8>(v3540), 0x0)
   t34 = (v4486 + v4478)
   t35 = (v4478 + v2055)
   t36 = concat(0x0, (((v3821 == 1) ? 0x1 : 0x0) & ((v3749 == 1) ? 0x1 : 0x0)))
   t37 = concat(0x0, ((((v3821 == 1) ? 0x1 : 0x0) & ((v3749 == 1) ? 0x1 : 0x0)) & ((v3655 == 1) ? 0x1 : 0x0)))
   t38 = zext<?>(v4583)
   t39 = (v5547 ^ v5545)
   t40 = (v5549 * v5545)
   t41 = (v5560 >> 0x3c)
   t42 = (v5569 >> 0x20)
   t43 = (v5571 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
   t44 = (v5578 ^ v5556)
   t45 = (v5618 * v5545)
   t46 = (v5625 ^ v3625)
   t47 = concat(0x0, ((v3749 == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, (((v3749 == 1) ? 0x1 : 0x0) & ((v3655 == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, ((((v3749 == 1) ? 0x1 : 0x0) & ((v3655 == 1) ? 0x1 : 0x0)) & ((v3821 == 1) ? 0x1 : 0x0)))
   t50 = zext<?>(v5664)
   t51 = (v5745 + v5737)
   t52 = (v6351 - v6344)
   t53 = (v6628 - v6621)
   t54 = (v6920 - v6344)
   t55 = (v7001 ^ v7009)
   t56 = -(v7051)
   t57 = (v7078 * v7051)
   t58 = (v7200 - v7011)
   t59 = (v7390 + v5629)
   t60 = (v7861 * v7859)
   t61 = (v7867 >> 0x20)
   t62 = (v7876 >> 0x3c)
   t63 = (v7869 >> (zext<64>(extract<7:0>(v7878)) & 0x3f))
   t64 = (v7885 ^ v7863)
   t65 = (v7892 * v7859)
   t66 = (v7899 ^ v7777)
   t67 = (v7923 * v7903)
   t68 = (v7929 ^ v7777)
   t69 = (v7931 ^ v7925)
   t70 = (v7903 * v7857)
   t71 = (v7949 - v7945)
   t72 = extract<63:56>(v2048)
   t73 = extract<55:48>(v2048)
   t74 = extract<47:40>(v2048)
   t75 = extract<39:32>(v2048)
   t76 = extract<31:24>(v2048)
   t77 = extract<23:16>(v2048)
   t78 = extract<15:8>(v2048)
   t79 = extract<63:56>(v2050)
   t80 = extract<55:48>(v2050)
   t81 = extract<47:40>(v2050)
   t82 = extract<39:32>(v2050)
   t83 = extract<31:24>(v2050)
   t84 = extract<23:16>(v2050)
   t85 = extract<15:8>(v2050)
   t86 = extract<63:56>(v2054)
   t87 = extract<55:48>(v2054)
   t88 = extract<47:40>(v2054)
   t89 = extract<39:32>(v2054)
   t90 = extract<31:24>(v2054)
   t91 = extract<23:16>(v2054)
   t92 = extract<15:8>(v2054)
   t93 = extract<63:56>(v2058)
   t94 = extract<55:48>(v2058)
   t95 = extract<47:40>(v2058)
   t96 = extract<39:32>(v2058)
   t97 = extract<31:24>(v2058)
   t98 = extract<23:16>(v2058)
   t99 = extract<15:8>(v2058)
  t100 = extract<63:56>(v2056)
  t101 = extract<55:48>(v2056)
  t102 = extract<47:40>(v2056)
  t103 = extract<39:32>(v2056)
  t104 = extract<31:24>(v2056)
  t105 = extract<23:16>(v2056)
  t106 = extract<15:8>(v2056)
  t107 = extract<63:56>(v2051)
  t108 = extract<55:48>(v2051)
  t109 = extract<47:40>(v2051)
  t110 = extract<39:32>(v2051)
  t111 = extract<31:24>(v2051)
  t112 = extract<23:16>(v2051)
  t113 = extract<15:8>(v2051)
  t114 = extract<63:56>(v2053)
  t115 = extract<55:48>(v2053)
  t116 = extract<47:40>(v2053)
  t117 = extract<39:32>(v2053)
  t118 = extract<31:24>(v2053)
  t119 = extract<23:16>(v2053)
  t120 = extract<15:8>(v2053)
  t121 = extract<63:56>(v2055)
  t122 = extract<55:48>(v2055)
  t123 = extract<47:40>(v2055)
  t124 = extract<39:32>(v2055)
  t125 = extract<31:24>(v2055)
  t126 = extract<23:16>(v2055)
  t127 = extract<15:8>(v2055)
  t128 = extract<63:56>(v2057)
  t129 = extract<55:48>(v2057)
  t130 = extract<47:40>(v2057)
  t131 = extract<39:32>(v2057)
  t132 = extract<31:24>(v2057)
  t133 = extract<23:16>(v2057)
  t134 = extract<15:8>(v2057)
  t135 = extract<63:56>(v2403)
  t136 = extract<55:48>(v2403)
  t137 = extract<47:40>(v2403)
  t138 = extract<39:32>(v2403)
  t139 = extract<31:24>(v2403)
  t140 = extract<23:16>(v2403)
  t141 = extract<15:8>(v2403)
  t142 = extract<63:56>(v2059)
  t143 = extract<55:48>(v2059)
  t144 = extract<47:40>(v2059)
  t145 = extract<39:32>(v2059)
  t146 = extract<31:24>(v2059)
  t147 = extract<23:16>(v2059)
  t148 = extract<15:8>(v2059)
  t149 = extract<63:56>(v2049)
  t150 = extract<55:48>(v2049)
  t151 = extract<47:40>(v2049)
  t152 = extract<39:32>(v2049)
  t153 = extract<31:24>(v2049)
  t154 = extract<23:16>(v2049)
  t155 = extract<15:8>(v2049)
  t156 = (v3640 - v3647)
  t157 = extract<63:56>(v3540)
  t158 = extract<55:48>(v3540)
  t159 = extract<47:40>(v3540)
  t160 = extract<39:32>(v3540)
  t161 = extract<31:24>(v3540)
  t162 = extract<23:16>(v3540)
  t163 = extract<15:8>(v3540)
  t164 = extract<63:56>(v3625)
  t165 = extract<55:48>(v3625)
  t166 = extract<47:40>(v3625)
  t167 = extract<39:32>(v3625)
  t168 = extract<31:24>(v3625)
  t169 = extract<23:16>(v3625)
  t170 = extract<15:8>(v3625)
  t171 = (v3734 - v3741)
  t172 = (v3806 - v3813)
  t173 = ((v3821 == 1) ? 0x1 : 0x0)
  t174 = extract<63:56>(v4488)
  t175 = extract<55:48>(v4488)
  t176 = extract<47:40>(v4488)
  t177 = extract<39:32>(v4488)
  t178 = extract<31:24>(v4488)
  t179 = extract<23:16>(v4488)
  t180 = extract<15:8>(v4488)
  t181 = extract<63:56>(v4507)
  t182 = extract<55:48>(v4507)
  t183 = extract<47:40>(v4507)
  t184 = extract<39:32>(v4507)
  t185 = extract<31:24>(v4507)
  t186 = extract<23:16>(v4507)
  t187 = extract<15:8>(v4507)
  t188 = ((((v3821 == 1) ? 0x1 : 0x0) & ((v3749 == 1) ? 0x1 : 0x0)) & ((v3655 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v4582)
  t190 = extract<63:56>(v4887)
  t191 = extract<55:48>(v4887)
  t192 = extract<47:40>(v4887)
  t193 = extract<39:32>(v4887)
  t194 = extract<31:24>(v4887)
  t195 = extract<23:16>(v4887)
  t196 = extract<15:8>(v4887)
  t197 = extract<63:56>(v4913)
  t198 = extract<55:48>(v4913)
  t199 = extract<47:40>(v4913)
  t200 = extract<39:32>(v4913)
  t201 = extract<31:24>(v4913)
  t202 = extract<23:16>(v4913)
  t203 = extract<15:8>(v4913)
  t204 = extract<63:56>(v4926)
  t205 = extract<55:48>(v4926)
  t206 = extract<47:40>(v4926)
  t207 = extract<39:32>(v4926)
  t208 = extract<31:24>(v4926)
  t209 = extract<23:16>(v4926)
  t210 = extract<15:8>(v4926)
  t211 = extract<63:56>(v4939)
  t212 = extract<55:48>(v4939)
  t213 = extract<47:40>(v4939)
  t214 = extract<39:32>(v4939)
  t215 = extract<31:24>(v4939)
  t216 = extract<23:16>(v4939)
  t217 = extract<15:8>(v4939)
  t218 = extract<63:56>(v4952)
  t219 = extract<55:48>(v4952)
  t220 = extract<47:40>(v4952)
  t221 = extract<39:32>(v4952)
  t222 = extract<31:24>(v4952)
  t223 = extract<23:16>(v4952)
  t224 = extract<15:8>(v4952)
  t225 = extract<63:56>(v4965)
  t226 = extract<55:48>(v4965)
  t227 = extract<47:40>(v4965)
  t228 = extract<39:32>(v4965)
  t229 = extract<31:24>(v4965)
  t230 = extract<23:16>(v4965)
  t231 = extract<15:8>(v4965)
  t232 = extract<63:56>(v4991)
  t233 = extract<55:48>(v4991)
  t234 = extract<47:40>(v4991)
  t235 = extract<39:32>(v4991)
  t236 = extract<31:24>(v4991)
  t237 = extract<23:16>(v4991)
  t238 = extract<15:8>(v4991)
  t239 = extract<63:56>(v5629)
  t240 = extract<55:48>(v5629)
  t241 = extract<47:40>(v5629)
  t242 = extract<39:32>(v5629)
  t243 = extract<31:24>(v5629)
  t244 = extract<23:16>(v5629)
  t245 = extract<15:8>(v5629)
  t246 = ((((v3749 == 1) ? 0x1 : 0x0) & ((v3655 == 1) ? 0x1 : 0x0)) & ((v3821 == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v5663)
  t248 = extract<63:56>(v6806)
  t249 = extract<55:48>(v6806)
  t250 = extract<47:40>(v6806)
  t251 = extract<39:32>(v6806)
  t252 = extract<31:24>(v6806)
  t253 = extract<23:16>(v6806)
  t254 = extract<15:8>(v6806)
  t255 = extract<63:56>(v6841)
  t256 = extract<55:48>(v6841)
  t257 = extract<47:40>(v6841)
  t258 = extract<39:32>(v6841)
  t259 = extract<31:24>(v6841)
  t260 = extract<23:16>(v6841)
  t261 = extract<15:8>(v6841)
  t262 = extract<63:56>(v6969)
  t263 = extract<55:48>(v6969)
  t264 = extract<47:40>(v6969)
  t265 = extract<39:32>(v6969)
  t266 = extract<31:24>(v6969)
  t267 = extract<23:16>(v6969)
  t268 = extract<15:8>(v6969)
  t269 = extract<63:56>(v7032)
  t270 = extract<55:48>(v7032)
  t271 = extract<47:40>(v7032)
  t272 = extract<39:32>(v7032)
  t273 = extract<31:24>(v7032)
  t274 = extract<23:16>(v7032)
  t275 = extract<15:8>(v7032)
  t276 = extract<63:56>(v7128)
  t277 = extract<55:48>(v7128)
  t278 = extract<47:40>(v7128)
  t279 = extract<39:32>(v7128)
  t280 = extract<31:24>(v7128)
  t281 = extract<23:16>(v7128)
  t282 = extract<15:8>(v7128)
  t283 = extract<63:56>(v7214)
  t284 = extract<55:48>(v7214)
  t285 = extract<47:40>(v7214)
  t286 = extract<39:32>(v7214)
  t287 = extract<31:24>(v7214)
  t288 = extract<23:16>(v7214)
  t289 = extract<15:8>(v7214)
  t290 = extract<63:56>(v7733)
  t291 = extract<55:48>(v7733)
  t292 = extract<47:40>(v7733)
  t293 = extract<39:32>(v7733)
  t294 = extract<31:24>(v7733)
  t295 = extract<23:16>(v7733)
  t296 = extract<15:8>(v7733)
  t297 = extract<63:56>(v7741)
  t298 = extract<55:48>(v7741)
  t299 = extract<47:40>(v7741)
  t300 = extract<39:32>(v7741)
  t301 = extract<31:24>(v7741)
  t302 = extract<23:16>(v7741)
  t303 = extract<15:8>(v7741)
  t304 = extract<63:56>(v7773)
  t305 = extract<55:48>(v7773)
  t306 = extract<47:40>(v7773)
  t307 = extract<39:32>(v7773)
  t308 = extract<31:24>(v7773)
  t309 = extract<23:16>(v7773)
  t310 = extract<15:8>(v7773)
  t311 = extract<63:56>(v7771)
  t312 = extract<55:48>(v7771)
  t313 = extract<47:40>(v7771)
  t314 = extract<39:32>(v7771)
  t315 = extract<31:24>(v7771)
  t316 = extract<23:16>(v7771)
  t317 = extract<15:8>(v7771)
  t318 = extract<7:0>(v7951)
  t319 = (0x2 * extract<7:0>(v7951))
  t320 = (0x3 * extract<7:0>(v7951))
  t321 = (0x4 * extract<7:0>(v7951))
  t322 = (0x5 * extract<7:0>(v7951))
  t323 = (0x6 * extract<7:0>(v7951))
  t324 = (0x7 * extract<7:0>(v7951))
  t325 = (0x8 * extract<7:0>(v7951))
  t326 = (0x9 * extract<7:0>(v7951))
  t327 = (0xa * extract<7:0>(v7951))
  t328 = (0xb * extract<7:0>(v7951))
  t329 = (0xc * extract<7:0>(v7951))
  t330 = (0xd * extract<7:0>(v7951))
  t331 = (0xe * extract<7:0>(v7951))
  t332 = (0xf * extract<7:0>(v7951))
  t333 = (0x10 * extract<7:0>(v7951))
  t334 = (0x11 * extract<7:0>(v7951))
  t335 = (0x12 * extract<7:0>(v7951))
  t336 = (0x13 * extract<7:0>(v7951))
  t337 = (0x14 * extract<7:0>(v7951))
  t338 = (0x15 * extract<7:0>(v7951))
  t339 = (0x16 * extract<7:0>(v7951))
  t340 = (0x17 * extract<7:0>(v7951))
  t341 = (0x18 * extract<7:0>(v7951))
  t342 = (0x19 * extract<7:0>(v7951))
  t343 = (0x1a * extract<7:0>(v7951))
  t344 = (0x1b * extract<7:0>(v7951))
  t345 = (0x1c * extract<7:0>(v7951))
  t346 = (0x1d * extract<7:0>(v7951))
  t347 = (0x1e * extract<7:0>(v7951))
  t348 = (0x1f * extract<7:0>(v7951))
  t349 = (0x20 * extract<7:0>(v7951))
  t350 = (0x21 * extract<7:0>(v7951))
  t351 = (0x22 * extract<7:0>(v7951))
  t352 = (0x23 * extract<7:0>(v7951))
  t353 = (0x24 * extract<7:0>(v7951))
  t354 = (0x25 * extract<7:0>(v7951))
  t355 = (0x26 * extract<7:0>(v7951))
  t356 = (0x27 * extract<7:0>(v7951))
  t357 = (0x28 * extract<7:0>(v7951))
  t358 = (0x29 * extract<7:0>(v7951))
  t359 = (0x2a * extract<7:0>(v7951))
  t360 = (0x2b * extract<7:0>(v7951))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400218b8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141382852: mov rbp, rsp
    rbp = v2770;

    // 0x14138285c: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141382864: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1413828da: mov r15, r9
    r15 = v2909;

    // 0x1413828f5: mov rdi, r9
    rdi = v2915;

    // 0x1413828ff: mov r11, r9
    r11 = v2915;

    // 0x141382914: mov rbx, r9
    rbx = v2915;

    // 0x14138292e: sub rdi, rsi
    rdi = v3007;

    // 0x141382954: sub rcx, rsi
    rcx = v2866;

    // 0x141382957: add rsi, rax
    rsi = v2835;

    // 0x14138295a: sub rcx, rdi
    rcx = v3076;

    // 0x14138295d: add rsi, rdi
    rsi = v3084;

    // 0x141382964: add rsi, rcx
    rsi = v3100;

    // 0x141382981: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1413829b7: add rcx, rdx
    rcx = v3187;

    // 0x1413829be: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1413829d0: mov rdx, r13
    rdx = v3218;

    // 0x1413829d3: xor rdx, rax
    rdx = v3220;

    // 0x1413829da: mov rcx, rdx
    rcx = v3231;

    // 0x1413829e1: mov rdi, rdx
    rdi = v3231;

    // 0x1413829e8: shr rdi, cl
    rdi = v3246;

    // 0x1413829ee: mov r9, rdi
    r9 = v3260;

    // 0x1413829fb: mov r8, r13
    r8 = v3218;

    // 0x1413829fe: xor r8, rdi
    r8 = v3269;

    // 0x141382a05: mov rcx, r8
    rcx = v3280;

    // 0x141382a0c: mov rdx, r8
    rdx = v3280;

    // 0x141382a2e: mov rdi, r13
    rdi = v3218;

    // 0x141382a31: xor rdi, rax
    rdi = v3331;

    // 0x141382a38: mov rcx, rdi
    rcx = v3342;

    // 0x141382a3f: mov r8, rdi
    r8 = v3342;

    // 0x141382a82: mov rdx, r13
    rdx = v3218;

    // 0x141382a85: xor rdx, rax
    rdx = v3436;

    // 0x141382a8c: mov rcx, rdx
    rcx = v3447;

    // 0x141382a93: mov rdi, rdx
    rdi = v3447;

    // 0x141382ac1: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141382ad3: mov rdi, rcx
    rdi = v3534;

    // 0x141382ad6: mov r11, rcx
    r11 = v3534;

    // 0x141382ad9: xor rdi, rax
    rdi = t1;

    // 0x141382adc: imul rdi, rax
    rdi = t2;

    // 0x141382ae0: mov rcx, rdi
    rcx = v3549;

    // 0x141382ae3: shr rcx, 0x3c
    rcx = t3;

    // 0x141382ae7: mov rdx, rdi
    rdx = v3549;

    // 0x141382aea: shr rdx, 0x20
    rdx = t4;

    // 0x141382aee: shr rdx, cl
    rdx = t5;

    // 0x141382afb: mov r9, r11
    r9 = v3540;

    // 0x141382afe: xor r9, r8
    r9 = t6;

    // 0x141382b01: imul r9, r8
    r9 = t7;

    // 0x141382b05: mov rcx, r9
    rcx = v3589;

    // 0x141382b08: shr rcx, 0x3c
    rcx = t8;

    // 0x141382b0c: mov r10, r9
    r10 = v3589;

    // 0x141382b0f: shr r10, 0x20
    r10 = t9;

    // 0x141382b13: shr r10, cl
    r10 = t10;

    // 0x141382b16: xor rdx, rdi
    rdx = t11;

    // 0x141382b19: imul rdx, rax
    rdx = t12;

    // 0x141382b1d: xor r10, r9
    r10 = t13;

    // 0x141382b20: imul r10, r8
    r10 = t14;

    // 0x141382b24: xor r10, rdx
    r10 = t15;

    // 0x141382b46: mov rdi, r11
    rdi = v3540;

    // 0x141382b49: xor rdi, rax
    rdi = t16;

    // 0x141382b4c: imul rdi, rax
    rdi = t17;

    // 0x141382b50: mov rcx, rdi
    rcx = v3683;

    // 0x141382b53: shr rcx, 0x3c
    rcx = t18;

    // 0x141382b57: mov r8, rdi
    r8 = v3683;

    // 0x141382b5a: shr r8, 0x20
    r8 = t19;

    // 0x141382b5e: shr r8, cl
    r8 = t20;

    // 0x141382b61: xor r8, rdi
    r8 = t21;

    // 0x141382b64: imul r8, rax
    r8 = t22;

    // 0x141382b6c: xor r8, rdx
    r8 = t23;

    // 0x141382b8a: mov rdi, r11
    rdi = v3540;

    // 0x141382b8d: xor rdi, rax
    rdi = t24;

    // 0x141382b90: imul rdi, rax
    rdi = t25;

    // 0x141382b94: mov rcx, rdi
    rcx = v3766;

    // 0x141382b97: shr rcx, 0x3c
    rcx = t26;

    // 0x141382b9b: mov r8, rdi
    r8 = v3766;

    // 0x141382b9e: shr r8, 0x20
    r8 = t27;

    // 0x141382ba2: shr r8, cl
    r8 = t28;

    // 0x141382ba5: xor r8, rdi
    r8 = t29;

    // 0x141382ba8: imul r8, rax
    r8 = t30;

    // 0x141382bac: xor r8, rdx
    r8 = t31;

    // 0x141382bbc: sete r15b
    r15 = t32;

    // 0x141382bce: mov r8, rbx
    r8 = v2965;

    // 0x141382bd1: mov r9, rbx
    r9 = v2965;

    // 0x141382bdb: mov rcx, r9
    rcx = v3842;

    // 0x141382be2: mov rax, r9
    rax = v3842;

    // 0x141382bfd: mov rcx, rbx
    rcx = v3880;

    // 0x141382c04: mov rdx, rbx
    rdx = v3880;

    // 0x141382c33: sete r11b
    r11 = t33;

    // 0x141382c45: mov r10, r8
    r10 = v3831;

    // 0x141382c4f: mov rdi, r8
    rdi = v3831;

    // 0x141382c59: mov rcx, rdi
    rcx = v3988;

    // 0x141382c60: mov r9, rdi
    r9 = v3988;

    // 0x141382ca1: mov rdi, r10
    rdi = v3966;

    // 0x141382cab: mov rcx, rdi
    rcx = v4083;

    // 0x141382cb2: mov r9, rdi
    r9 = v4083;

    // 0x141382cea: mov rdi, r13
    rdi = v3218;

    // 0x141382ced: xor rdi, rax
    rdi = v4156;

    // 0x141382cf4: mov rcx, rdi
    rcx = v4167;

    // 0x141382cfb: mov rdx, rdi
    rdx = v4167;

    // 0x141382d16: mov rdi, r13
    rdi = v3218;

    // 0x141382d19: xor rdi, rax
    rdi = v4207;

    // 0x141382d20: mov rcx, rdi
    rcx = v4218;

    // 0x141382d27: mov r9, rdi
    r9 = v4218;

    // 0x141382d52: mov r9, r13
    r9 = v3218;

    // 0x141382d5c: xor r9, rdi
    r9 = v4274;

    // 0x141382d63: mov rcx, r9
    rcx = v4296;

    // 0x141382d6a: mov r10, r9
    r10 = v4296;

    // 0x141382da2: xor r13, rdi
    r13 = v4372;

    // 0x141382da9: mov rcx, r13
    rcx = v4381;

    // 0x141382db0: mov r10, r13
    r10 = v4381;

    // 0x141382dc1: mov r13, qword ptr [rbp - 0x40]
    r13 = v3063;

    // 0x141382dfa: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141382dff: add rcx, rax
    rcx = t34;

    // 0x141382e06: add rax, qword ptr [r12 + 0x100]
    rax = t35;

    // 0x141382e15: mov rdi, r14
    rdi = v2794;

    // 0x141382e21: mov r10, qword ptr [rbp - 0x20]
    r10 = v2822;

    // 0x141382e2d: mov r14, qword ptr [rbp - 0x10]
    r14 = v2911;

    // 0x141382e34: and r15b, byte ptr [rbp - 0x18]
    r15 = t36;

    // 0x141382e38: and r15b, byte ptr [rbp - 0x28]
    r15 = t37;

    // 0x141382e3c: movzx r9d, r15b
    r9 = t38;

    // 0x141382e56: mov r8, qword ptr [rbp - 0x48]
    r8 = v3503;

    // 0x141382e62: or rax, rcx
    rax = v4543;

    // 0x141382e65: or rax, rdi
    rax = v4561;

    // 0x141382e68: or rax, r14
    rax = v4634;

    // 0x141382e6b: or rax, rdx
    rax = v4650;

    // 0x141382e6e: or rax, r9
    rax = v4657;

    // 0x141382e71: or rax, r10
    rax = v4664;

    // 0x141382e7e: imul rcx, rax
    rcx = v4678;

    // 0x141382e8c: mul rdx
    rax = v4684;

    // 0x141382e8f: add rdx, rcx
    rdx = v4680;

    // 0x141382ecd: mov r14, qword ptr [rbp - 0x98]
    r14 = v3831;

    // 0x141382ee8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2923;

    // 0x141382eef: mov r8, qword ptr [rbp - 0x78]
    r8 = v2943;

    // 0x141382f0e: mov rdi, r15
    rdi = v4816;

    // 0x141382f18: imul rdi, r11
    rdi = v4820;

    // 0x141382f26: mov r13, rcx
    r13 = v4762;

    // 0x141382f39: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x141382f41: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141382f59: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141382f65: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x141382f74: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x141382f83: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141382f92: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141382fb0: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141382fc9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3199;

    // 0x141382fd8: mov rax, r15
    rax = v4816;

    // 0x141382fde: imul rax, r11
    rax = v5035;

    // 0x141382fe9: mov rdx, r14
    rdx = v4758;

    // 0x141382fef: mov r12, r13
    r12 = v4843;

    // 0x141383003: mov r13, r15
    r13 = v4816;

    // 0x141383009: imul r13, r11
    r13 = v5094;

    // 0x141383030: mov r12, r15
    r12 = v4816;

    // 0x141383036: imul r12, r11
    r12 = v5170;

    // 0x141383065: mov r10, r15
    r10 = v4816;

    // 0x14138306b: imul r10, r11
    r10 = v5238;

    // 0x141383083: mov rbx, rdi
    rbx = v5184;

    // 0x1413830a8: mov rax, r15
    rax = v4816;

    // 0x1413830ae: imul rax, r11
    rax = v5332;

    // 0x1413830c2: mov r14, rdx
    r14 = v5049;

    // 0x1413830cb: mov rax, r8
    rax = v4781;

    // 0x1413830f5: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3218;

    // 0x1413830fc: mov r9, rbx
    r9 = v5434;

    // 0x1413830ff: xor r9, rax
    r9 = v5432;

    // 0x141383106: mov rcx, r9
    rcx = v5445;

    // 0x14138310d: mov rdi, r9
    rdi = v5445;

    // 0x141383114: shr rdi, cl
    rdi = v5460;

    // 0x141383117: imul r15, r11
    r15 = v5424;

    // 0x141383155: mov r8, qword ptr [rbp - 0x58]
    r8 = v3540;

    // 0x141383159: xor r8, r9
    r8 = t39;

    // 0x14138315c: imul r8, r9
    r8 = t40;

    // 0x141383160: mov rcx, r8
    rcx = v5556;

    // 0x141383163: shr rcx, 0x3c
    rcx = t41;

    // 0x141383167: mov r10, r8
    r10 = v5556;

    // 0x14138316a: shr r10, 0x20
    r10 = t42;

    // 0x14138316e: shr r10, cl
    r10 = t43;

    // 0x141383179: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3521;

    // 0x141383183: xor r10, r8
    r10 = t44;

    // 0x141383186: imul r10, r9
    r10 = t45;

    // 0x14138318a: xor r10, qword ptr [rbp - 0x60]
    r10 = t46;

    // 0x141383192: mov al, byte ptr [rbp - 0x18]
    rax = t47;

    // 0x141383195: and al, byte ptr [rbp - 0x28]
    rax = t48;

    // 0x141383198: and al, byte ptr [rbp - 2]
    rax = t49;

    // 0x14138319b: movzx esi, al
    rsi = t50;

    // 0x14138319e: mov rax, qword ptr [rbp - 0x20]
    rax = v2822;

    // 0x1413831ac: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2794;

    // 0x1413831c0: sub rcx, rdx
    rcx = v5700;

    // 0x1413831ce: add rcx, rdx
    rcx = v5687;

    // 0x1413831d1: mov rdx, r10
    rdx = v5629;

    // 0x1413831d4: sub rdx, rcx
    rdx = v5735;

    // 0x1413831e1: add rax, rdx
    rax = t51;

    // 0x1413831e8: add rax, rcx
    rax = v5727;

    // 0x1413831fc: mov rcx, r14
    rcx = v5776;

    // 0x141383203: mov r8, r14
    r8 = v5776;

    // 0x14138321b: mov rsi, r8
    rsi = v5816;

    // 0x14138322e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2911;

    // 0x141383234: mov r11, rdx
    r11 = v5856;

    // 0x141383248: sub rdx, rax
    rdx = v5883;

    // 0x141383256: sub rsi, rax
    rsi = v5823;

    // 0x141383259: sub rsi, rdx
    rsi = v5910;

    // 0x141383266: mov r9, rbx
    r9 = v5434;

    // 0x141383269: xor r9, r8
    r9 = v5926;

    // 0x141383270: mov rcx, r9
    rcx = v5937;

    // 0x141383277: mov rdi, r9
    rdi = v5937;

    // 0x1413832a4: add rsi, rax
    rsi = v5759;

    // 0x1413832a7: sub rdi, rax
    rdi = v5987;

    // 0x1413832aa: sub rdi, rdx
    rdi = v6008;

    // 0x1413832ad: sub rdi, rcx
    rdi = v6016;

    // 0x1413832b0: mov rax, qword ptr [rbp - 0x40]
    rax = v3063;

    // 0x1413832c8: sub rax, rsi
    rax = v6054;

    // 0x1413832cf: sub rdi, rax
    rdi = v6024;

    // 0x1413832df: add rsi, qword ptr [rbp - 0x48]
    rsi = v4874;

    // 0x1413832e3: add rsi, rax
    rsi = v6086;

    // 0x1413832f3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4458;

    // 0x1413832fe: add rax, rcx
    rax = v6104;

    // 0x14138330a: mov r8, rbx
    r8 = v5434;

    // 0x141383310: mov r9, rbx
    r9 = v5434;

    // 0x141383313: mov rsi, rbx
    rsi = v5434;

    // 0x141383324: mov rcx, r10
    rcx = v6166;

    // 0x141383332: mov rax, rdi
    rax = v6179;

    // 0x141383344: add rax, rdx
    rax = v6192;

    // 0x141383347: mov r11, rax
    r11 = v6207;

    // 0x14138334a: add rax, rcx
    rax = v6172;

    // 0x14138335a: add rcx, rcx
    rcx = v6227;

    // 0x141383367: add rbx, rax
    rbx = v6242;

    // 0x14138336a: mov r14, rbx
    r14 = v6244;

    // 0x14138336d: sub rbx, rcx
    rbx = v6244;

    // 0x14138338d: mov rcx, rsi
    rcx = v6150;

    // 0x1413833ac: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4488;

    // 0x1413833b0: sub rcx, r13
    rcx = t52;

    // 0x1413833b3: mov r10, r12
    r10 = v6112;

    // 0x1413833b6: or r10, qword ptr [rbp - 0x10]
    r10 = v6041;

    // 0x1413833ba: mov r8, qword ptr [rbp - 0x30]
    r8 = v5710;

    // 0x1413833be: or r8, qword ptr [rbp - 0x18]
    r8 = v5893;

    // 0x1413833c2: or r8, qword ptr [rbp - 0x50]
    r8 = v5600;

    // 0x1413833c6: or r8, r10
    r8 = v6363;

    // 0x1413833c9: or r8, qword ptr [rbp - 0x28]
    r8 = v5669;

    // 0x1413833cd: or r8, qword ptr [rbp - 0x38]
    r8 = v5856;

    // 0x1413833e9: add rcx, r9
    rcx = v6421;

    // 0x141383400: mov rdi, rax
    rdi = v6217;

    // 0x141383413: mov rcx, rdx
    rcx = v6457;

    // 0x141383448: mov rax, qword ptr [rbp - 0xd0]
    rax = v5218;

    // 0x14138344f: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5246;

    // 0x141383467: mov rax, qword ptr [rbp - 0x100]
    rax = v4887;

    // 0x14138346e: sub rax, rcx
    rax = t53;

    // 0x141383475: add rax, rcx
    rax = v6621;

    // 0x141383478: mov rbx, rax
    rbx = v6642;

    // 0x14138347b: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4132;

    // 0x14138348e: mov r11, qword ptr [rbp - 0x108]
    r11 = v4900;

    // 0x141383495: sub r11, rdx
    r11 = v6665;

    // 0x1413834a6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5312;

    // 0x1413834ad: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5340;

    // 0x1413834b8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5406;

    // 0x1413834bc: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5474;

    // 0x1413834c7: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x1413834ce: mov r14, qword ptr [rbp - 0x20]
    r14 = v6118;

    // 0x1413834d6: mov r14, qword ptr [rbp - 0x80]
    r14 = v6429;

    // 0x1413834ef: or rbx, r10
    rbx = v6758;

    // 0x1413834f2: mov rax, r11
    rax = v6667;

    // 0x1413834f5: imul rax, rbx
    rax = v6767;

    // 0x1413834f9: add rax, rdx
    rax = v6769;

    // 0x141383501: mov rax, qword ptr [rbp - 0x110]
    rax = v4913;

    // 0x141383508: sub rax, rcx
    rax = v6792;

    // 0x14138350b: imul rax, rbx
    rax = v6794;

    // 0x14138350f: add rax, rcx
    rax = v6802;

    // 0x141383517: mov rax, qword ptr [rbp - 0x118]
    rax = v4926;

    // 0x14138351e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5585;

    // 0x141383522: sub rax, rcx
    rax = v6825;

    // 0x141383525: imul rax, rbx
    rax = v6829;

    // 0x141383529: add rax, rcx
    rax = v6837;

    // 0x141383546: imul rax, rbx
    rax = v6862;

    // 0x141383563: imul rax, rbx
    rax = v6889;

    // 0x141383584: mov rax, qword ptr [rbp - 0x150]
    rax = v4507;

    // 0x14138358b: sub rax, r13
    rax = t54;

    // 0x141383592: add rax, r9
    rax = v6421;

    // 0x14138359d: mov rax, qword ptr [rbp - 0x128]
    rax = v4939;

    // 0x1413835a4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5292;

    // 0x1413835ab: sub rax, rcx
    rax = v6953;

    // 0x1413835ae: imul rax, rbx
    rax = v6957;

    // 0x1413835b2: add rax, rcx
    rax = v6965;

    // 0x1413835c7: mov rcx, r15
    rcx = v5691;

    // 0x1413835da: mov rax, qword ptr [rbp - 0x130]
    rax = v4952;

    // 0x1413835e1: xor rsi, rax
    rsi = t55;

    // 0x1413835e4: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5141;

    // 0x1413835e8: sub rax, rdx
    rax = v7009;

    // 0x1413835eb: imul rax, rbx
    rax = v7020;

    // 0x1413835ef: add rax, rdx
    rax = v7028;

    // 0x1413835fa: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4965;

    // 0x141383601: mov r9, qword ptr [rbp - 0x120]
    r9 = v5386;

    // 0x141383608: sub r9, rdx
    r9 = t56;

    // 0x14138360b: mov r14, qword ptr [rbp - 0x18]
    r14 = v5893;

    // 0x14138360f: mov r10, qword ptr [rbp - 0x38]
    r10 = v5856;

    // 0x141383613: or r14, r10
    r14 = v7065;

    // 0x141383624: imul rax, rdx
    rax = t57;

    // 0x141383628: sub rax, r9
    rax = v7080;

    // 0x14138362b: mov r15, qword ptr [rbp - 0x10]
    r15 = v6041;

    // 0x141383633: add rax, r9
    rax = v7074;

    // 0x141383636: add rdx, rax
    rdx = v7051;

    // 0x14138363c: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4458;

    // 0x141383647: add rax, rdx
    rax = v7106;

    // 0x141383652: mov r9, qword ptr [rbp - 0x160]
    r9 = v4722;

    // 0x141383659: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4978;

    // 0x141383664: mov rax, qword ptr [rbp - 0x158]
    rax = v4701;

    // 0x14138366e: add rdx, r9
    rdx = v7151;

    // 0x141383671: add rdx, qword ptr [rbp - 0x168]
    rdx = v4743;

    // 0x141383688: mov rax, qword ptr [rbp - 0x148]
    rax = v4991;

    // 0x14138368f: sub rax, rsi
    rax = t58;

    // 0x141383696: add rax, rsi
    rax = v7011;

    // 0x1413836ae: mov r8, rcx
    r8 = v6990;

    // 0x1413836b1: mov r11, qword ptr [rbp - 0x48]
    r11 = v4874;

    // 0x1413836b5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5500;

    // 0x1413836d0: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5710;

    // 0x1413836d4: mov r9, qword ptr [rbp - 0x28]
    r9 = v5669;

    // 0x1413836d8: or rbx, r9
    rbx = v7270;

    // 0x1413836e2: sub rdi, rax
    rdi = v7283;

    // 0x1413836f6: add rsi, rax
    rsi = v7246;

    // 0x1413836f9: add rsi, rdx
    rsi = v7313;

    // 0x1413836fc: mov rdi, rsi
    rdi = v7321;

    // 0x14138370c: add rax, rcx
    rax = v7248;

    // 0x14138370f: add rax, rdx
    rax = v7341;

    // 0x141383723: add rcx, rsi
    rcx = v7359;

    // 0x141383738: add rax, qword ptr [rbp - 0x68]
    rax = t59;

    // 0x14138374d: mov r9, qword ptr [rbp - 0x188]
    r9 = v3138;

    // 0x141383754: mov rdx, r11
    rdx = v7244;

    // 0x14138375d: mov rsi, rdx
    rsi = v7417;

    // 0x141383760: sub rcx, rax
    rcx = v7425;

    // 0x141383774: add rax, rsi
    rax = v7433;

    // 0x141383777: add rax, rdx
    rax = v7457;

    // 0x1413837aa: add rsi, rax
    rsi = v7516;

    // 0x1413837bf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5600;

    // 0x1413837df: add rcx, rdx
    rcx = v7557;

    // 0x1413837e6: sub rdx, rcx
    rdx = v7553;

    // 0x1413837f3: add rsi, rdx
    rsi = v7579;

    // 0x1413837fa: sub rdx, rsi
    rdx = v7571;

    // 0x141383807: add rdi, rdx
    rdi = v7601;

    // 0x14138380e: sub rdx, rdi
    rdx = v7593;

    // 0x14138381b: add r8, rdx
    r8 = v7623;

    // 0x141383822: add rax, r9
    rax = v7413;

    // 0x141383825: add rax, rcx
    rax = v7637;

    // 0x141383828: add rax, rsi
    rax = v7645;

    // 0x14138382b: add rax, rdi
    rax = v7653;

    // 0x14138382e: add rax, r8
    rax = v7661;

    // 0x141383849: pop rbp
    rbp = v2057;

    // 0x1403aac4f: mov rsp, r12
    rsp = v6703;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6718;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6650;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6773;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6806;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6841;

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
    rax = v6905;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6934;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6969;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7032;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7128;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7214;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025f99: mov rsi, rcx
    rsi = v7721;

    // 0x140025fa6: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140025fb0: mov r10, rdx
    r10 = v7777;

    // 0x140025fb3: imul r10, r9
    r10 = t60;

    // 0x140025fb7: mov rbx, r10
    rbx = v7863;

    // 0x140025fba: shr rbx, 0x20
    rbx = t61;

    // 0x140025fbe: mov rcx, r10
    rcx = v7863;

    // 0x140025fc1: shr rcx, 0x3c
    rcx = t62;

    // 0x140025fc5: shr rbx, cl
    rbx = t63;

    // 0x140025fc8: xor rbx, r10
    rbx = t64;

    // 0x140025fcb: imul rbx, r9
    rbx = t65;

    // 0x140025fcf: xor rbx, rdx
    rbx = t66;

    // 0x140025fd5: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140025fe8: imul rcx, rbx
    rcx = t67;

    // 0x140025ff6: xor rdi, rdx
    rdi = t68;

    // 0x140025ff9: xor rdi, rcx
    rdi = t69;

    // 0x140025ffc: imul rbx, rax
    rbx = t70;

    // 0x140026007: sub rax, rbx
    rax = t71;

    // 0x14002600a: mov rcx, rdi
    rcx = v7938;

    // 0x14002600d: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t72;
    *(uint8_t*)0x7fff001fee4e = t73;
    *(uint8_t*)0x7fff001fee4d = t74;
    *(uint8_t*)0x7fff001fee4c = t75;
    *(uint8_t*)0x7fff001fee4b = t76;
    *(uint8_t*)0x7fff001fee4a = t77;
    *(uint8_t*)0x7fff001fee49 = t78;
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
    *(uint8_t*)0x7fff001fee77 = t79;
    *(uint8_t*)0x7fff001fee76 = t80;
    *(uint8_t*)0x7fff001fee75 = t81;
    *(uint8_t*)0x7fff001fee74 = t82;
    *(uint8_t*)0x7fff001fee73 = t83;
    *(uint8_t*)0x7fff001fee72 = t84;
    *(uint8_t*)0x7fff001fee71 = t85;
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
    *(uint8_t*)0x7fff001fee97 = t86;
    *(uint8_t*)0x7fff001fee96 = t87;
    *(uint8_t*)0x7fff001fee95 = t88;
    *(uint8_t*)0x7fff001fee94 = t89;
    *(uint8_t*)0x7fff001fee93 = t90;
    *(uint8_t*)0x7fff001fee92 = t91;
    *(uint8_t*)0x7fff001fee91 = t92;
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
    *(uint8_t*)0x7fff001feecf = t93;
    *(uint8_t*)0x7fff001feece = t94;
    *(uint8_t*)0x7fff001feecd = t95;
    *(uint8_t*)0x7fff001feecc = t96;
    *(uint8_t*)0x7fff001feecb = t97;
    *(uint8_t*)0x7fff001feeca = t98;
    *(uint8_t*)0x7fff001feec9 = t99;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t100;
    *(uint8_t*)0x7fff001fee26 = t101;
    *(uint8_t*)0x7fff001fee25 = t102;
    *(uint8_t*)0x7fff001fee24 = t103;
    *(uint8_t*)0x7fff001fee23 = t104;
    *(uint8_t*)0x7fff001fee22 = t105;
    *(uint8_t*)0x7fff001fee21 = t106;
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
    *(uint8_t*)0x7fff001fef2f = t107;
    *(uint8_t*)0x7fff001fef2e = t108;
    *(uint8_t*)0x7fff001fef2d = t109;
    *(uint8_t*)0x7fff001fef2c = t110;
    *(uint8_t*)0x7fff001fef2b = t111;
    *(uint8_t*)0x7fff001fef2a = t112;
    *(uint8_t*)0x7fff001fef29 = t113;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t114;
    *(uint8_t*)0x7fff001fef3e = t115;
    *(uint8_t*)0x7fff001fef3d = t116;
    *(uint8_t*)0x7fff001fef3c = t117;
    *(uint8_t*)0x7fff001fef3b = t118;
    *(uint8_t*)0x7fff001fef3a = t119;
    *(uint8_t*)0x7fff001fef39 = t120;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t121;
    *(uint8_t*)0x7fff001fef46 = t122;
    *(uint8_t*)0x7fff001fef45 = t123;
    *(uint8_t*)0x7fff001fef44 = t124;
    *(uint8_t*)0x7fff001fef43 = t125;
    *(uint8_t*)0x7fff001fef42 = t126;
    *(uint8_t*)0x7fff001fef41 = t127;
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
    *(uint8_t*)0x7fff001fef67 = t128;
    *(uint8_t*)0x7fff001fef66 = t129;
    *(uint8_t*)0x7fff001fef65 = t130;
    *(uint8_t*)0x7fff001fef64 = t131;
    *(uint8_t*)0x7fff001fef63 = t132;
    *(uint8_t*)0x7fff001fef62 = t133;
    *(uint8_t*)0x7fff001fef61 = t134;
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
    *(uint8_t*)0x7fff001fef97 = t135;
    *(uint8_t*)0x7fff001fef96 = t136;
    *(uint8_t*)0x7fff001fef95 = t137;
    *(uint8_t*)0x7fff001fef94 = t138;
    *(uint8_t*)0x7fff001fef93 = t139;
    *(uint8_t*)0x7fff001fef92 = t140;
    *(uint8_t*)0x7fff001fef91 = t141;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t142;
    *(uint8_t*)0x7fff001fef9e = t143;
    *(uint8_t*)0x7fff001fef9d = t144;
    *(uint8_t*)0x7fff001fef9c = t145;
    *(uint8_t*)0x7fff001fef9b = t146;
    *(uint8_t*)0x7fff001fef9a = t147;
    *(uint8_t*)0x7fff001fef99 = t148;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t149;
    *(uint8_t*)0x7fff001fefb6 = t150;
    *(uint8_t*)0x7fff001fefb5 = t151;
    *(uint8_t*)0x7fff001fefb4 = t152;
    *(uint8_t*)0x7fff001fefb3 = t153;
    *(uint8_t*)0x7fff001fefb2 = t154;
    *(uint8_t*)0x7fff001fefb1 = t155;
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

    // 0x1403f1be1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400218c9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400218da: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141382851: push rbp
    *(uint8_t*)0x7fff001fee37 = t128;
    *(uint8_t*)0x7fff001fee36 = t129;
    *(uint8_t*)0x7fff001fee35 = t130;
    *(uint8_t*)0x7fff001fee34 = t131;
    *(uint8_t*)0x7fff001fee33 = t132;
    *(uint8_t*)0x7fff001fee32 = t133;
    *(uint8_t*)0x7fff001fee31 = t134;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141382885: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf52bea294e4867f4;

    // 0x14138288c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x141382893: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1413828bf: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xafd7a2b5e7fd61f9;

    // 0x1413828c2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1413828d3: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xafd7a2b5e7fd61fa;

    // 0x1413828fb: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2923;

    // 0x141382906: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v2943;

    // 0x14138291a: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x7b4c9f000;

    // 0x141382934: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2911;

    // 0x141382949: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x3c79313e28bacc4a;

    // 0x141382950: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3063;

    // 0x141382989: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v3138;

    // 0x1413829ba: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3199;

    // 0x141382a60: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3309;

    // 0x141382a74: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3418;

    // 0x141382ab6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3503;

    // 0x141382abd: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3521;

    // 0x141382b31: cmp r10, rax
    *(bytes<0>*)<sym> = t156;

    // 0x141382b42: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t157;
    *(uint8_t*)0x7fff001fedde = t158;
    *(uint8_t*)0x7fff001feddd = t159;
    *(uint8_t*)0x7fff001feddc = t160;
    *(uint8_t*)0x7fff001feddb = t161;
    *(uint8_t*)0x7fff001fedda = t162;
    *(uint8_t*)0x7fff001fedd9 = t163;
    *(uint64_t*)0x7fff001fedd8 = v3540;

    // 0x141382b68: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t164;
    *(uint8_t*)0x7fff001fedd6 = t165;
    *(uint8_t*)0x7fff001fedd5 = t166;
    *(uint8_t*)0x7fff001fedd4 = t167;
    *(uint8_t*)0x7fff001fedd3 = t168;
    *(uint8_t*)0x7fff001fedd2 = t169;
    *(uint8_t*)0x7fff001fedd1 = t170;
    *(uint64_t*)0x7fff001fedd0 = v3625;

    // 0x141382b79: cmp r8, rax
    *(bytes<0>*)<sym> = t171;

    // 0x141382bb9: cmp r8, rax
    *(bytes<0>*)<sym> = t172;

    // 0x141382bc0: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t173;
    *(uint8_t*)0x7fff001fee2e = t173;

    // 0x141382c2c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xdb;
    *(uint8_t*)0x7fff001fecb6 = 0xa6;
    *(uint8_t*)0x7fff001fecb5 = 0xd7;
    *(uint8_t*)0x7fff001fecb4 = 0x42;
    *(uint8_t*)0x7fff001fecb3 = 0x2e;
    *(uint8_t*)0x7fff001fecb2 = 0xaa;
    *(uint8_t*)0x7fff001fecb1 = 0xed;
    *(uint64_t*)0x7fff001fecb0 = v3940;

    // 0x141382c37: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141382c48: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xa8;
    *(uint8_t*)0x7fff001fed9e = 0x72;
    *(uint8_t*)0x7fff001fed9d = 0x5a;
    *(uint8_t*)0x7fff001fed9c = 0x47;
    *(uint8_t*)0x7fff001fed9b = 0xb4;
    *(uint8_t*)0x7fff001fed9a = 0xc9;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3831;

    // 0x141382c74: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x2d;
    *(uint8_t*)0x7fff001fed46 = 0xfe;
    *(uint8_t*)0x7fff001fed45 = 0x2f;
    *(uint8_t*)0x7fff001fed44 = 0xbf;
    *(uint8_t*)0x7fff001fed43 = 0xa9;
    *(uint8_t*)0x7fff001fed42 = 0x14;
    *(uint8_t*)0x7fff001fed41 = 0x79;
    *(uint64_t*)0x7fff001fed40 = v3927;

    // 0x141382c88: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xb4;
    *(uint8_t*)0x7fff001fecbe = 0x66;
    *(uint8_t*)0x7fff001fecbd = 0xa4;
    *(uint8_t*)0x7fff001fecbc = 0xb0;
    *(uint8_t*)0x7fff001fecbb = 0x5b;
    *(uint8_t*)0x7fff001fecba = 0x27;
    *(uint8_t*)0x7fff001fecb9 = 0x9f;
    *(uint64_t*)0x7fff001fecb8 = v4048;

    // 0x141382c93: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141382cd3: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x6b;
    *(uint8_t*)0x7fff001fecc6 = 0x17;
    *(uint8_t*)0x7fff001fecc5 = 0xd2;
    *(uint8_t*)0x7fff001fecc4 = 0x3d;
    *(uint8_t*)0x7fff001fecc3 = 0xa9;
    *(uint8_t*)0x7fff001fecc2 = 0x97;
    *(uint8_t*)0x7fff001fecc1 = 0xac;
    *(uint64_t*)0x7fff001fecc0 = v4132;

    // 0x141382cdd: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141382d55: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3218;

    // 0x141382d7e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xf0;
    *(uint8_t*)0x7fff001fed4e = 0x29;
    *(uint8_t*)0x7fff001fed4d = 0xf9;
    *(uint8_t*)0x7fff001fed4c = 0x97;
    *(uint8_t*)0x7fff001fed4b = 0x55;
    *(uint8_t*)0x7fff001fed4a = 0xaa;
    *(uint8_t*)0x7fff001fed49 = 0xf3;
    *(uint64_t*)0x7fff001fed48 = v4203;

    // 0x141382dd7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbb4c696812be0824;

    // 0x141382de2: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4458;

    // 0x141382e02: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t174;
    *(uint8_t*)0x7fff001fedb6 = t175;
    *(uint8_t*)0x7fff001fedb5 = t176;
    *(uint8_t*)0x7fff001fedb4 = t177;
    *(uint8_t*)0x7fff001fedb3 = t178;
    *(uint8_t*)0x7fff001fedb2 = t179;
    *(uint8_t*)0x7fff001fedb1 = t180;
    *(uint64_t*)0x7fff001fedb0 = v4488;

    // 0x141382e0e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t181;
    *(uint8_t*)0x7fff001fece6 = t182;
    *(uint8_t*)0x7fff001fece5 = t183;
    *(uint8_t*)0x7fff001fece4 = t184;
    *(uint8_t*)0x7fff001fece3 = t185;
    *(uint8_t*)0x7fff001fece2 = t186;
    *(uint8_t*)0x7fff001fece1 = t187;
    *(uint64_t*)0x7fff001fece0 = v4507;

    // 0x141382e18: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x29;
    *(uint8_t*)0x7fff001fed8e = 0x4e;
    *(uint8_t*)0x7fff001fed8d = 0x6a;
    *(uint8_t*)0x7fff001fed8c = 0xfe;
    *(uint8_t*)0x7fff001fed8b = 0xd1;
    *(uint8_t*)0x7fff001fed8a = 0x18;
    *(uint8_t*)0x7fff001fed89 = 0x10;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x141382e3c: movzx r9d, r15b
    *(bytes<0>*)<sym> = t188;
    *(bytes<0>*)<sym> = t189;

    // 0x141382e9f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4701;

    // 0x141382eb3: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4722;

    // 0x141382ec6: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4743;

    // 0x141382eec: cmp rax, rbx
    *(bytes<0>*)<sym> = 0xb0;

    // 0x141382f29: cmp rax, rbx
    *(bytes<0>*)<sym> = 0xb8;

    // 0x141382f32: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x141382f3d: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x4;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x21;
    *(uint8_t*)0x7fff001fedec = 0x55;
    *(uint8_t*)0x7fff001fedeb = 0xe7;
    *(uint8_t*)0x7fff001fedea = 0xbf;
    *(uint8_t*)0x7fff001fede9 = 0xb9;
    *(uint64_t*)0x7fff001fede8 = v4874;

    // 0x141382f46: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t190;
    *(uint8_t*)0x7fff001fed36 = t191;
    *(uint8_t*)0x7fff001fed35 = t192;
    *(uint8_t*)0x7fff001fed34 = t193;
    *(uint8_t*)0x7fff001fed33 = t194;
    *(uint8_t*)0x7fff001fed32 = t195;
    *(uint8_t*)0x7fff001fed31 = t196;
    *(uint64_t*)0x7fff001fed30 = v4887;

    // 0x141382f52: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v4900;

    // 0x141382f5e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t197;
    *(uint8_t*)0x7fff001fed26 = t198;
    *(uint8_t*)0x7fff001fed25 = t199;
    *(uint8_t*)0x7fff001fed24 = t200;
    *(uint8_t*)0x7fff001fed23 = t201;
    *(uint8_t*)0x7fff001fed22 = t202;
    *(uint8_t*)0x7fff001fed21 = t203;
    *(uint64_t*)0x7fff001fed20 = v4913;

    // 0x141382f6d: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t204;
    *(uint8_t*)0x7fff001fed1e = t205;
    *(uint8_t*)0x7fff001fed1d = t206;
    *(uint8_t*)0x7fff001fed1c = t207;
    *(uint8_t*)0x7fff001fed1b = t208;
    *(uint8_t*)0x7fff001fed1a = t209;
    *(uint8_t*)0x7fff001fed19 = t210;
    *(uint64_t*)0x7fff001fed18 = v4926;

    // 0x141382f7c: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t211;
    *(uint8_t*)0x7fff001fed0e = t212;
    *(uint8_t*)0x7fff001fed0d = t213;
    *(uint8_t*)0x7fff001fed0c = t214;
    *(uint8_t*)0x7fff001fed0b = t215;
    *(uint8_t*)0x7fff001fed0a = t216;
    *(uint8_t*)0x7fff001fed09 = t217;
    *(uint64_t*)0x7fff001fed08 = v4939;

    // 0x141382f8b: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t218;
    *(uint8_t*)0x7fff001fed06 = t219;
    *(uint8_t*)0x7fff001fed05 = t220;
    *(uint8_t*)0x7fff001fed04 = t221;
    *(uint8_t*)0x7fff001fed03 = t222;
    *(uint8_t*)0x7fff001fed02 = t223;
    *(uint8_t*)0x7fff001fed01 = t224;
    *(uint64_t*)0x7fff001fed00 = v4952;

    // 0x141382f9a: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t225;
    *(uint8_t*)0x7fff001fecfe = t226;
    *(uint8_t*)0x7fff001fecfd = t227;
    *(uint8_t*)0x7fff001fecfc = t228;
    *(uint8_t*)0x7fff001fecfb = t229;
    *(uint8_t*)0x7fff001fecfa = t230;
    *(uint8_t*)0x7fff001fecf9 = t231;
    *(uint64_t*)0x7fff001fecf8 = v4965;

    // 0x141382fa9: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4978;

    // 0x141382fb8: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t232;
    *(uint8_t*)0x7fff001fecee = t233;
    *(uint8_t*)0x7fff001feced = t234;
    *(uint8_t*)0x7fff001fecec = t235;
    *(uint8_t*)0x7fff001feceb = t236;
    *(uint8_t*)0x7fff001fecea = t237;
    *(uint8_t*)0x7fff001fece9 = t238;
    *(uint64_t*)0x7fff001fece8 = v4991;

    // 0x141382fcd: mov qword ptr [r9 + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v5006;

    // 0x141382ff2: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0xc0;

    // 0x141383018: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x7b4c9f000;

    // 0x141383025: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5141;

    // 0x14138304e: cmp r10, rbx
    *(bytes<0>*)<sym> = 0xd0;

    // 0x14138305e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xa8;
    *(uint8_t*)0x7fff001fed66 = 0x72;
    *(uint8_t*)0x7fff001fed65 = 0x5a;
    *(uint8_t*)0x7fff001fed64 = 0x47;
    *(uint8_t*)0x7fff001fed63 = 0xb4;
    *(uint8_t*)0x7fff001fed62 = 0xc9;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v5218;

    // 0x14138306f: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x57;
    *(uint8_t*)0x7fff001fed6e = 0x8e;
    *(uint8_t*)0x7fff001fed6d = 0x25;
    *(uint8_t*)0x7fff001fed6c = 0xb7;
    *(uint8_t*)0x7fff001fed6b = 0x4b;
    *(uint8_t*)0x7fff001fed6a = 0x55;
    *(uint8_t*)0x7fff001fed69 = 0xfb;
    *(uint64_t*)0x7fff001fed68 = v5246;

    // 0x141383086: cmp r14, r10
    *(bytes<0>*)<sym> = 0x7b4c9f000;

    // 0x141383093: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5292;

    // 0x1413830a1: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xa8;
    *(uint8_t*)0x7fff001fed56 = 0x72;
    *(uint8_t*)0x7fff001fed55 = 0x5a;
    *(uint8_t*)0x7fff001fed54 = 0x47;
    *(uint8_t*)0x7fff001fed53 = 0xb4;
    *(uint8_t*)0x7fff001fed52 = 0xc9;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v5312;

    // 0x1413830b2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x57;
    *(uint8_t*)0x7fff001fed5e = 0x8e;
    *(uint8_t*)0x7fff001fed5d = 0x25;
    *(uint8_t*)0x7fff001fed5c = 0xb7;
    *(uint8_t*)0x7fff001fed5b = 0x4b;
    *(uint8_t*)0x7fff001fed5a = 0x55;
    *(uint8_t*)0x7fff001fed59 = 0xfb;
    *(uint64_t*)0x7fff001fed58 = v5340;

    // 0x1413830c8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x7b4c9f000;

    // 0x1413830d6: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5386;

    // 0x1413830e4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xa8;
    *(uint8_t*)0x7fff001fedbe = 0x72;
    *(uint8_t*)0x7fff001fedbd = 0x5a;
    *(uint8_t*)0x7fff001fedbc = 0x47;
    *(uint8_t*)0x7fff001fedbb = 0xb4;
    *(uint8_t*)0x7fff001fedba = 0xc9;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v5406;

    // 0x14138311b: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x57;
    *(uint8_t*)0x7fff001fed7e = 0x8e;
    *(uint8_t*)0x7fff001fed7d = 0x25;
    *(uint8_t*)0x7fff001fed7c = 0xb7;
    *(uint8_t*)0x7fff001fed7b = 0x4b;
    *(uint8_t*)0x7fff001fed7a = 0x55;
    *(uint8_t*)0x7fff001fed79 = 0xfb;
    *(uint64_t*)0x7fff001fed78 = v5474;

    // 0x14138312d: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xd8;
    *(uint8_t*)0x7fff001fed86 = 0x90;
    *(uint8_t*)0x7fff001fed85 = 0x15;
    *(uint8_t*)0x7fff001fed84 = 0xe9;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x11;
    *(uint8_t*)0x7fff001fed81 = 0xcf;
    *(uint64_t*)0x7fff001fed80 = v5500;

    // 0x141383143: cmp qword ptr [rbp - 0x30], 0
    *(bytes<0>*)<sym> = v3418;

    // 0x141383175: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5585;

    // 0x14138317f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5600;

    // 0x14138318e: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t239;
    *(uint8_t*)0x7fff001fedce = t240;
    *(uint8_t*)0x7fff001fedcd = t241;
    *(uint8_t*)0x7fff001fedcc = t242;
    *(uint8_t*)0x7fff001fedcb = t243;
    *(uint8_t*)0x7fff001fedca = t244;
    *(uint8_t*)0x7fff001fedc9 = t245;
    *(uint64_t*)0x7fff001fedc8 = v5629;

    // 0x14138319b: movzx esi, al
    *(bytes<0>*)<sym> = t246;
    *(bytes<0>*)<sym> = t247;

    // 0x1413831a4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5669;

    // 0x1413831c6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5710;

    // 0x14138321e: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x2b;
    *(uint8_t*)0x7fff001fedd6 = 0xa1;
    *(uint8_t*)0x7fff001fedd5 = 0x42;
    *(uint8_t*)0x7fff001fedd4 = 0x42;
    *(uint8_t*)0x7fff001fedd3 = 0x31;
    *(uint8_t*)0x7fff001fedd2 = 0x4f;
    *(uint8_t*)0x7fff001fedd1 = 0xb8;
    *(uint64_t*)0x7fff001fedd0 = v5816;

    // 0x141383237: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5856;

    // 0x14138324e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5893;

    // 0x1413832ba: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6041;

    // 0x141383301: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x59;
    *(uint8_t*)0x7fff001fee16 = 0x5;
    *(uint8_t*)0x7fff001fee15 = 0xf;
    *(uint8_t*)0x7fff001fee14 = 0x44;
    *(uint8_t*)0x7fff001fee13 = 0x7e;
    *(uint8_t*)0x7fff001fee12 = 0x68;
    *(uint8_t*)0x7fff001fee11 = 0x14;
    *(uint64_t*)0x7fff001fee10 = v6118;

    // 0x141383340: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6192;

    // 0x1413833ec: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v6429;

    // 0x14138341c: cmp qword ptr [rbp - 0x40], r11
    *(bytes<0>*)<sym> = v6192;

    // 0x141383423: cmp rdx, r11
    *(bytes<0>*)<sym> = v6457;

    // 0x14138343b: cmp r14, rdi
    *(bytes<0>*)<sym> = v6475;

    // 0x141383443: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413834d2: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x59;
    *(uint8_t*)0x7fff001fee46 = 0x5;
    *(uint8_t*)0x7fff001fee45 = 0xf;
    *(uint8_t*)0x7fff001fee44 = 0x44;
    *(uint8_t*)0x7fff001fee43 = 0x7e;
    *(uint8_t*)0x7fff001fee42 = 0x68;
    *(uint8_t*)0x7fff001fee41 = 0x14;
    *(uint64_t*)0x7fff001fee40 = v6705;

    // 0x1413834da: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v6718;

    // 0x1413834df: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = 0xb0;
    *(uint8_t*)0x7fff001fee76 = 0x5d;
    *(uint8_t*)0x7fff001fee75 = 0xb5;
    *(uint8_t*)0x7fff001fee74 = 0x58;
    *(uint8_t*)0x7fff001fee73 = 0xbe;
    *(uint8_t*)0x7fff001fee72 = 0x3e;
    *(uint8_t*)0x7fff001fee71 = 0x5a;
    *(uint64_t*)0x7fff001fee70 = v6650;

    // 0x1413834fc: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6773;

    // 0x141383512: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t248;
    *(uint8_t*)0x7fff001fee96 = t249;
    *(uint8_t*)0x7fff001fee95 = t250;
    *(uint8_t*)0x7fff001fee94 = t251;
    *(uint8_t*)0x7fff001fee93 = t252;
    *(uint8_t*)0x7fff001fee92 = t253;
    *(uint8_t*)0x7fff001fee91 = t254;
    *(uint64_t*)0x7fff001fee90 = v6806;

    // 0x14138352c: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t255;
    *(uint8_t*)0x7fff001feece = t256;
    *(uint8_t*)0x7fff001feecd = t257;
    *(uint8_t*)0x7fff001feecc = t258;
    *(uint8_t*)0x7fff001feecb = t259;
    *(uint8_t*)0x7fff001feeca = t260;
    *(uint8_t*)0x7fff001feec9 = t261;
    *(uint64_t*)0x7fff001feec8 = v6841;

    // 0x141383551: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6870;

    // 0x14138357c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6905;

    // 0x141383595: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v6934;

    // 0x1413835b5: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
    *(uint64_t*)0x7fff001fef60 = v6969;

    // 0x1413835f2: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t269;
    *(uint8_t*)0x7fff001fef96 = t270;
    *(uint8_t*)0x7fff001fef95 = t271;
    *(uint8_t*)0x7fff001fef94 = t272;
    *(uint8_t*)0x7fff001fef93 = t273;
    *(uint8_t*)0x7fff001fef92 = t274;
    *(uint8_t*)0x7fff001fef91 = t275;
    *(uint64_t*)0x7fff001fef90 = v7032;

    // 0x14138364a: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t276;
    *(uint8_t*)0x7fff001fef9e = t277;
    *(uint8_t*)0x7fff001fef9d = t278;
    *(uint8_t*)0x7fff001fef9c = t279;
    *(uint8_t*)0x7fff001fef9b = t280;
    *(uint8_t*)0x7fff001fef9a = t281;
    *(uint8_t*)0x7fff001fef99 = t282;
    *(uint64_t*)0x7fff001fef98 = v7128;

    // 0x141383678: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7170;

    // 0x141383680: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7157;

    // 0x141383699: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t283;
    *(uint8_t*)0x7fff001fefb6 = t284;
    *(uint8_t*)0x7fff001fefb5 = t285;
    *(uint8_t*)0x7fff001fefb4 = t286;
    *(uint8_t*)0x7fff001fefb3 = t287;
    *(uint8_t*)0x7fff001fefb2 = t288;
    *(uint8_t*)0x7fff001fefb1 = t289;
    *(uint64_t*)0x7fff001fefb0 = v7214;

    // 0x141383726: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7371;

    // 0x14138378d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7483;

    // 0x1413837ad: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v7524;

    // 0x1403aac52: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x1403aac57;

    // 0x1403aac5f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x1403aac63;

    // 0x140025f90: push r14
    *(uint8_t*)0x7fff001feff7 = t290;
    *(uint8_t*)0x7fff001feff6 = t291;
    *(uint8_t*)0x7fff001feff5 = t292;
    *(uint8_t*)0x7fff001feff4 = t293;
    *(uint8_t*)0x7fff001feff3 = t294;
    *(uint8_t*)0x7fff001feff2 = t295;
    *(uint8_t*)0x7fff001feff1 = t296;
    *(uint64_t*)0x7fff001feff0 = v7733;

    // 0x140025f92: push rsi
    *(uint8_t*)0x7fff001fefef = t297;
    *(uint8_t*)0x7fff001fefee = t298;
    *(uint8_t*)0x7fff001fefed = t299;
    *(uint8_t*)0x7fff001fefec = t300;
    *(uint8_t*)0x7fff001fefeb = t301;
    *(uint8_t*)0x7fff001fefea = t302;
    *(uint8_t*)0x7fff001fefe9 = t303;
    *(uint64_t*)0x7fff001fefe8 = v7741;

    // 0x140025f93: push rdi
    *(uint8_t*)0x7fff001fefe7 = t304;
    *(uint8_t*)0x7fff001fefe6 = t305;
    *(uint8_t*)0x7fff001fefe5 = t306;
    *(uint8_t*)0x7fff001fefe4 = t307;
    *(uint8_t*)0x7fff001fefe3 = t308;
    *(uint8_t*)0x7fff001fefe2 = t309;
    *(uint8_t*)0x7fff001fefe1 = t310;
    *(uint64_t*)0x7fff001fefe0 = v7773;

    // 0x140025f94: push rbx
    *(uint8_t*)0x7fff001fefdf = t311;
    *(uint8_t*)0x7fff001fefde = t312;
    *(uint8_t*)0x7fff001fefdd = t313;
    *(uint8_t*)0x7fff001fefdc = t314;
    *(uint8_t*)0x7fff001fefdb = t315;
    *(uint8_t*)0x7fff001fefda = t316;
    *(uint8_t*)0x7fff001fefd9 = t317;
    *(uint64_t*)0x7fff001fefd8 = v7771;

    // 0x140025fd2: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff047 = 0xb0;
    *(uint8_t*)0x7fff001ff046 = 0x5d;
    *(uint8_t*)0x7fff001ff045 = 0xb5;
    *(uint8_t*)0x7fff001ff044 = 0x58;
    *(uint8_t*)0x7fff001ff043 = 0xbe;
    *(uint8_t*)0x7fff001ff042 = 0x3e;
    *(uint8_t*)0x7fff001ff041 = 0x5a;
    *(uint64_t*)0x7fff001ff040 = v7727;

    // 0x14002600d: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x14002600f;

    // 0x97499d87200b3777: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t318;
    *(uint8_t*)0x97499d87200b3777 = t318;

    // 0x97499d87200b3779: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t319;
    *(uint8_t*)0x97499d87200b3777 = t319;

    // 0x97499d87200b377b: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t320;
    *(uint8_t*)0x97499d87200b3777 = t320;

    // 0x97499d87200b377d: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t321;
    *(uint8_t*)0x97499d87200b3777 = t321;

    // 0x97499d87200b377f: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t322;
    *(uint8_t*)0x97499d87200b3777 = t322;

    // 0x97499d87200b3781: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t323;
    *(uint8_t*)0x97499d87200b3777 = t323;

    // 0x97499d87200b3783: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t324;
    *(uint8_t*)0x97499d87200b3777 = t324;

    // 0x97499d87200b3785: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t325;
    *(uint8_t*)0x97499d87200b3777 = t325;

    // 0x97499d87200b3787: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t326;
    *(uint8_t*)0x97499d87200b3777 = t326;

    // 0x97499d87200b3789: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t327;
    *(uint8_t*)0x97499d87200b3777 = t327;

    // 0x97499d87200b378b: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t328;
    *(uint8_t*)0x97499d87200b3777 = t328;

    // 0x97499d87200b378d: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t329;
    *(uint8_t*)0x97499d87200b3777 = t329;

    // 0x97499d87200b378f: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t330;
    *(uint8_t*)0x97499d87200b3777 = t330;

    // 0x97499d87200b3791: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t331;
    *(uint8_t*)0x97499d87200b3777 = t331;

    // 0x97499d87200b3793: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t332;
    *(uint8_t*)0x97499d87200b3777 = t332;

    // 0x97499d87200b3795: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t333;
    *(uint8_t*)0x97499d87200b3777 = t333;

    // 0x97499d87200b3797: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t334;
    *(uint8_t*)0x97499d87200b3777 = t334;

    // 0x97499d87200b3799: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t335;
    *(uint8_t*)0x97499d87200b3777 = t335;

    // 0x97499d87200b379b: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t336;
    *(uint8_t*)0x97499d87200b3777 = t336;

    // 0x97499d87200b379d: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t337;
    *(uint8_t*)0x97499d87200b3777 = t337;

    // 0x97499d87200b379f: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t338;
    *(uint8_t*)0x97499d87200b3777 = t338;

    // 0x97499d87200b37a1: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t339;
    *(uint8_t*)0x97499d87200b3777 = t339;

    // 0x97499d87200b37a3: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t340;
    *(uint8_t*)0x97499d87200b3777 = t340;

    // 0x97499d87200b37a5: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t341;
    *(uint8_t*)0x97499d87200b3777 = t341;

    // 0x97499d87200b37a7: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t342;
    *(uint8_t*)0x97499d87200b3777 = t342;

    // 0x97499d87200b37a9: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t343;
    *(uint8_t*)0x97499d87200b3777 = t343;

    // 0x97499d87200b37ab: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t344;
    *(uint8_t*)0x97499d87200b3777 = t344;

    // 0x97499d87200b37ad: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t345;
    *(uint8_t*)0x97499d87200b3777 = t345;

    // 0x97499d87200b37af: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t346;
    *(uint8_t*)0x97499d87200b3777 = t346;

    // 0x97499d87200b37b1: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t347;
    *(uint8_t*)0x97499d87200b3777 = t347;

    // 0x97499d87200b37b3: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t348;
    *(uint8_t*)0x97499d87200b3777 = t348;

    // 0x97499d87200b37b5: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t349;
    *(uint8_t*)0x97499d87200b3777 = t349;

    // 0x97499d87200b37b7: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t350;
    *(uint8_t*)0x97499d87200b3777 = t350;

    // 0x97499d87200b37b9: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t351;
    *(uint8_t*)0x97499d87200b3777 = t351;

    // 0x97499d87200b37bb: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t352;
    *(uint8_t*)0x97499d87200b3777 = t352;

    // 0x97499d87200b37bd: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t353;
    *(uint8_t*)0x97499d87200b3777 = t353;

    // 0x97499d87200b37bf: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t354;
    *(uint8_t*)0x97499d87200b3777 = t354;

    // 0x97499d87200b37c1: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t355;
    *(uint8_t*)0x97499d87200b3777 = t355;

    // 0x97499d87200b37c3: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t356;
    *(uint8_t*)0x97499d87200b3777 = t356;

    // 0x97499d87200b37c5: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t357;
    *(uint8_t*)0x97499d87200b3777 = t357;

    // 0x97499d87200b37c7: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t358;
    *(uint8_t*)0x97499d87200b3777 = t358;

    // 0x97499d87200b37c9: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t359;
    *(uint8_t*)0x97499d87200b3777 = t359;

    // 0x97499d87200b37cb: add byte ptr [rax], al
    *(uint8_t*)0x97499d87200b3777 = t360;
    *(uint8_t*)0x97499d87200b3777 = t360;
```

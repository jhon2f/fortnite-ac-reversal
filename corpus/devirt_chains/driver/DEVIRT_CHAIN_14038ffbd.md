# Devirtualized pseudocode — chain driver_14038ffbd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038ffbd` |
| seed | `0x22d4af5ba58e75f4` |
| insns_emulated | `10000` |
| expected_insns | `922` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c90103` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 872 |
| raw mem_writes | 19144 |
| stmts after lifting | 20016 |
| constant-only writes before fold | 19296 |
| constant-only writes after fold  | 19296 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 18620 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.52 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c90105
```

## CSE common sub-expressions

```
    t1 = (v5698 - v5700)
    t2 = (v5720 & v5716)
    t3 = (v5731 & v5716)
    t4 = (v5718 >> 0x24)
    t5 = zext<?>(v5761)
    t6 = (v5762 << 0x24)
    t7 = (v5739 - v5777)
    t8 = (v5779 + v5770)
    t9 = (v5843 * v5696)
   t10 = -(v5777)
   t11 = (v5845 - v5777)
   t12 = (v5980 & v5978)
   t13 = (v5982 + v5982)
   t14 = (v5700 + v5978)
   t15 = (v5997 - v5989)
   t16 = (v5999 & v5716)
   t17 = (v6001 & v5716)
   t18 = (v6023 >> 0x24)
   t19 = (v6032 >> 0x23)
   t20 = zext<?>(v6041)
   t21 = concat(0x0, (((~(v6058) & ~(v6062)) == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v6066)
   t23 = zext<?>(v6082)
   t24 = zext<?>(v6091)
   t25 = zext<?>(v6100)
   t26 = (v6101 << 0x24)
   t27 = (v6109 | v6016)
   t28 = concat(extract<63:8>(v6067), 0xec)
   t29 = zext<?>(v6125)
   t30 = concat(extract<63:8>(v6126), 0xed)
   t31 = (v6151 - v6116)
   t32 = (v6165 - v6116)
   t33 = (v6116 + v6161)
   t34 = (v6167 - v6161)
   t35 = (v6153 - v6161)
   t36 = concat(extract<63:8>(v6161), 0x1)
   t37 = concat(extract<63:8>(v6067), 0xed)
   t38 = zext<?>(v6375)
   t39 = zext<?>(v6383)
   t40 = zext<?>(v6415)
   t41 = (v6373 >> 0x1e)
   t42 = zext<?>(v6455)
   t43 = zext<?>(v6458)
   t44 = concat(0x0, (((~(v6475) & ~(v6479)) == 1) ? 0x1 : 0x0))
   t45 = concat(0x0, (((~(v6492) & ~(v6496)) == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v6500)
   t47 = zext<?>(v6511)
   t48 = zext<?>(v6519)
   t49 = zext<?>(v6528)
   t50 = zext<?>(v6537)
   t51 = (v6529 << 0x1e)
   t52 = (v6566 >> 0x3c)
   t53 = concat(0x0, extract<7:0>(v6568))
   t54 = concat(0x0, (((~(v6586) & ~(v6590)) == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v6594)
   t56 = concat(extract<63:8>(v6595), ((v6608 == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, ((((~(v6475) & ~(v6479)) == 1) ? 0x1 : 0x0) & ((v6608 == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, (((((~(v6475) & ~(v6479)) == 1) ? 0x1 : 0x0) & ((v6608 == 1) ? 0x1 : 0x0)) | (((~(v6586) & ~(v6590)) == 1) ? 0x1 : 0x0)))
   t59 = concat(extract<63:8>(v6595), (((~(v6628) & ~(v6632)) == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v6653)
   t61 = zext<?>(v6662)
   t62 = concat(0xb55babc30d0dab, ((v6676 == 1) ? 0x1 : 0x0))
   t63 = concat(0x0, (extract<7:0>(v6568) + (((((~(v6475) & ~(v6479)) == 1) ? 0x1 : 0x0) & ((v6608 == 1) ? 0x1 : 0x0)) | (((~(v6586) & ~(v6590)) == 1) ? 0x1 : 0x0))))
   t64 = concat(0x0, ((((~(v6492) & ~(v6496)) == 1) ? 0x1 : 0x0) & ((v6676 == 1) ? 0x1 : 0x0)))
   t65 = concat(0x0, (((((~(v6492) & ~(v6496)) == 1) ? 0x1 : 0x0) & ((v6676 == 1) ? 0x1 : 0x0)) | (((~(v6628) & ~(v6632)) == 1) ? 0x1 : 0x0)))
   t66 = concat(0x0, ((((((~(v6492) & ~(v6496)) == 1) ? 0x1 : 0x0) & ((v6676 == 1) ? 0x1 : 0x0)) | (((~(v6628) & ~(v6632)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6568)))
   t67 = concat(0x0, ((extract<7:0>(v6568) + (((((~(v6475) & ~(v6479)) == 1) ? 0x1 : 0x0) & ((v6608 == 1) ? 0x1 : 0x0)) | (((~(v6586) & ~(v6590)) == 1) ? 0x1 : 0x0))) - ((((((~(v6492) & ~(v6496)) == 1) ? 0x1 : 0x0) & ((v6676 == 1) ? 0x1 : 0x0)) | (((~(v6628) & ~(v6632)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6568))))
   t68 = (v6726 & v6552)
   t69 = zext<?>(v6736)
   t70 = (v6737 << 0x3c)
   t71 = (v6728 | v6739)
   t72 = (v6842 - v6746)
   t73 = (v6858 - v6746)
   t74 = (v6854 + v6746)
   t75 = (v6868 + v6746)
   t76 = -(v6901)
   t77 = concat(extract<63:8>(v6890), 0x1)
   t78 = (v7045 * v6901)
   t79 = extract<63:56>(v2048)
   t80 = extract<55:48>(v2048)
   t81 = extract<47:40>(v2048)
   t82 = extract<39:32>(v2048)
   t83 = extract<31:24>(v2048)
   t84 = extract<23:16>(v2048)
   t85 = extract<15:8>(v2048)
   t86 = extract<63:56>(v2050)
   t87 = extract<55:48>(v2050)
   t88 = extract<47:40>(v2050)
   t89 = extract<39:32>(v2050)
   t90 = extract<31:24>(v2050)
   t91 = extract<23:16>(v2050)
   t92 = extract<15:8>(v2050)
   t93 = extract<63:56>(v2054)
   t94 = extract<55:48>(v2054)
   t95 = extract<47:40>(v2054)
   t96 = extract<39:32>(v2054)
   t97 = extract<31:24>(v2054)
   t98 = extract<23:16>(v2054)
   t99 = extract<15:8>(v2054)
  t100 = extract<63:56>(v2058)
  t101 = extract<55:48>(v2058)
  t102 = extract<47:40>(v2058)
  t103 = extract<39:32>(v2058)
  t104 = extract<31:24>(v2058)
  t105 = extract<23:16>(v2058)
  t106 = extract<15:8>(v2058)
  t107 = extract<63:56>(v2056)
  t108 = extract<55:48>(v2056)
  t109 = extract<47:40>(v2056)
  t110 = extract<39:32>(v2056)
  t111 = extract<31:24>(v2056)
  t112 = extract<23:16>(v2056)
  t113 = extract<15:8>(v2056)
  t114 = extract<63:56>(v2051)
  t115 = extract<55:48>(v2051)
  t116 = extract<47:40>(v2051)
  t117 = extract<39:32>(v2051)
  t118 = extract<31:24>(v2051)
  t119 = extract<23:16>(v2051)
  t120 = extract<15:8>(v2051)
  t121 = extract<63:56>(v2053)
  t122 = extract<55:48>(v2053)
  t123 = extract<47:40>(v2053)
  t124 = extract<39:32>(v2053)
  t125 = extract<31:24>(v2053)
  t126 = extract<23:16>(v2053)
  t127 = extract<15:8>(v2053)
  t128 = extract<63:56>(v2055)
  t129 = extract<55:48>(v2055)
  t130 = extract<47:40>(v2055)
  t131 = extract<39:32>(v2055)
  t132 = extract<31:24>(v2055)
  t133 = extract<23:16>(v2055)
  t134 = extract<15:8>(v2055)
  t135 = extract<63:56>(v2057)
  t136 = extract<55:48>(v2057)
  t137 = extract<47:40>(v2057)
  t138 = extract<39:32>(v2057)
  t139 = extract<31:24>(v2057)
  t140 = extract<23:16>(v2057)
  t141 = extract<15:8>(v2057)
  t142 = extract<63:56>(v2403)
  t143 = extract<55:48>(v2403)
  t144 = extract<47:40>(v2403)
  t145 = extract<39:32>(v2403)
  t146 = extract<31:24>(v2403)
  t147 = extract<23:16>(v2403)
  t148 = extract<15:8>(v2403)
  t149 = extract<63:56>(v2059)
  t150 = extract<55:48>(v2059)
  t151 = extract<47:40>(v2059)
  t152 = extract<39:32>(v2059)
  t153 = extract<31:24>(v2059)
  t154 = extract<23:16>(v2059)
  t155 = extract<15:8>(v2059)
  t156 = extract<63:56>(v2049)
  t157 = extract<55:48>(v2049)
  t158 = extract<47:40>(v2049)
  t159 = extract<39:32>(v2049)
  t160 = extract<31:24>(v2049)
  t161 = extract<23:16>(v2049)
  t162 = extract<15:8>(v2049)
  t163 = extract<63:56>(v4053)
  t164 = extract<55:48>(v4053)
  t165 = extract<47:40>(v4053)
  t166 = extract<39:32>(v4053)
  t167 = extract<31:24>(v4053)
  t168 = extract<23:16>(v4053)
  t169 = extract<15:8>(v4053)
  t170 = extract<63:56>(v4066)
  t171 = extract<55:48>(v4066)
  t172 = extract<47:40>(v4066)
  t173 = extract<39:32>(v4066)
  t174 = extract<31:24>(v4066)
  t175 = extract<23:16>(v4066)
  t176 = extract<15:8>(v4066)
  t177 = extract<63:56>(v4079)
  t178 = extract<55:48>(v4079)
  t179 = extract<47:40>(v4079)
  t180 = extract<39:32>(v4079)
  t181 = extract<31:24>(v4079)
  t182 = extract<23:16>(v4079)
  t183 = extract<15:8>(v4079)
  t184 = extract<63:56>(v4092)
  t185 = extract<55:48>(v4092)
  t186 = extract<47:40>(v4092)
  t187 = extract<39:32>(v4092)
  t188 = extract<31:24>(v4092)
  t189 = extract<23:16>(v4092)
  t190 = extract<15:8>(v4092)
  t191 = extract<63:56>(v4105)
  t192 = extract<55:48>(v4105)
  t193 = extract<47:40>(v4105)
  t194 = extract<39:32>(v4105)
  t195 = extract<31:24>(v4105)
  t196 = extract<23:16>(v4105)
  t197 = extract<15:8>(v4105)
  t198 = extract<63:56>(v4118)
  t199 = extract<55:48>(v4118)
  t200 = extract<47:40>(v4118)
  t201 = extract<39:32>(v4118)
  t202 = extract<31:24>(v4118)
  t203 = extract<23:16>(v4118)
  t204 = extract<15:8>(v4118)
  t205 = extract<63:56>(v4131)
  t206 = extract<55:48>(v4131)
  t207 = extract<47:40>(v4131)
  t208 = extract<39:32>(v4131)
  t209 = extract<31:24>(v4131)
  t210 = extract<23:16>(v4131)
  t211 = extract<15:8>(v4131)
  t212 = extract<63:56>(v4144)
  t213 = extract<55:48>(v4144)
  t214 = extract<47:40>(v4144)
  t215 = extract<39:32>(v4144)
  t216 = extract<31:24>(v4144)
  t217 = extract<23:16>(v4144)
  t218 = extract<15:8>(v4144)
  t219 = extract<31:0>(v5746)
  t220 = (extract<31:0>(v6034) & 0x59e518a)
  t221 = (v6016 - v6009)
  t222 = (extract<31:0>(v6064) | v6041)
  t223 = (v6009 - v5978)
  t224 = (extract<31:0>(v6025) + zext<?>(v6076))
  t225 = (v6082 - v6066)
  t226 = (v6091 + 0xacf28c5)
  t227 = extract<31:0>(v6123)
  t228 = extract<63:56>(v6223)
  t229 = extract<55:48>(v6223)
  t230 = extract<47:40>(v6223)
  t231 = extract<39:32>(v6223)
  t232 = extract<31:24>(v6223)
  t233 = extract<23:16>(v6223)
  t234 = extract<15:8>(v6223)
  t235 = extract<63:56>(v6330)
  t236 = extract<55:48>(v6330)
  t237 = extract<47:40>(v6330)
  t238 = extract<39:32>(v6330)
  t239 = extract<31:24>(v6330)
  t240 = extract<23:16>(v6330)
  t241 = extract<15:8>(v6330)
  t242 = extract<31:0>(v6373)
  t243 = (v6383 & 0x3fffffff)
  t244 = extract<31:0>(v6448)
  t245 = -(v6415)
  t246 = (v6455 + extract<31:0>(v6481))
  t247 = (v6500 & 0x3fffffff)
  t248 = (v6500 - v6458)
  t249 = (v6519 - extract<31:0>(v6498))
  t250 = (0x3fffffff & v6528)
  t251 = -(v6511)
  t252 = (extract<31:0>(v6448) + extract<31:0>(v6481))
  t253 = (v6594 & 0x3fffffff)
  t254 = (v6537 - v6511)
  t255 = (v6458 + extract<31:0>(v6498))
  t256 = -(v6653)
  t257 = (v6662 & 0x3fffffff)
  t258 = ((extract<7:0>(v6568) + (((((~(v6475) & ~(v6479)) == 1) ? 0x1 : 0x0) & ((v6608 == 1) ? 0x1 : 0x0)) | (((~(v6586) & ~(v6590)) == 1) ? 0x1 : 0x0))) - ((((((~(v6492) & ~(v6496)) == 1) ? 0x1 : 0x0) & ((v6676 == 1) ? 0x1 : 0x0)) | (((~(v6628) & ~(v6632)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6568)))
  t259 = zext<?>(v6735)
  t260 = extract<63:56>(v5970)
  t261 = extract<55:48>(v5970)
  t262 = extract<47:40>(v5970)
  t263 = extract<39:32>(v5970)
  t264 = extract<31:24>(v5970)
  t265 = extract<23:16>(v5970)
  t266 = extract<15:8>(v5970)
  t267 = extract<63:56>(v6946)
  t268 = extract<55:48>(v6946)
  t269 = extract<47:40>(v6946)
  t270 = extract<39:32>(v6946)
  t271 = extract<31:24>(v6946)
  t272 = extract<23:16>(v6946)
  t273 = extract<15:8>(v6946)
  t274 = extract<63:56>(v6959)
  t275 = extract<55:48>(v6959)
  t276 = extract<47:40>(v6959)
  t277 = extract<39:32>(v6959)
  t278 = extract<31:24>(v6959)
  t279 = extract<23:16>(v6959)
  t280 = extract<15:8>(v6959)
  t281 = extract<63:56>(v6880)
  t282 = extract<55:48>(v6880)
  t283 = extract<47:40>(v6880)
  t284 = extract<39:32>(v6880)
  t285 = extract<31:24>(v6880)
  t286 = extract<23:16>(v6880)
  t287 = extract<15:8>(v6880)
  t288 = extract<63:56>(v6890)
  t289 = extract<55:48>(v6890)
  t290 = extract<47:40>(v6890)
  t291 = extract<39:32>(v6890)
  t292 = extract<31:24>(v6890)
  t293 = extract<23:16>(v6890)
  t294 = extract<15:8>(v6890)
  t295 = extract<63:56>(v7071)
  t296 = extract<55:48>(v7071)
  t297 = extract<47:40>(v7071)
  t298 = extract<39:32>(v7071)
  t299 = extract<31:24>(v7071)
  t300 = extract<23:16>(v7071)
  t301 = extract<15:8>(v7071)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14271b1b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cc5ad0: mov rbp, rsp
    rbp = v2770;

    // 0x141cc5ade: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141cc5ae6: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141cc5aee: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141cc5b0a: mov rax, rcx
    rax = v2818;

    // 0x141cc5b10: mov rdx, rax
    rdx = v2822;

    // 0x141cc5b64: imul rsi, rdx
    rsi = v2842;

    // 0x141cc5b7e: mov r8, rdi
    r8 = v2805;

    // 0x141cc5b81: mov rdi, rcx
    rdi = v2818;

    // 0x141cc5b94: imul r15, rdx
    r15 = v2964;

    // 0x141cc5bcd: mov rsi, rbx
    rsi = v2803;

    // 0x141cc5bea: mov rdi, r8
    rdi = v2950;

    // 0x141cc5bed: mov r13, r8
    r13 = v2950;

    // 0x141cc5c0e: sub rdi, rdx
    rdi = v3097;

    // 0x141cc5c22: add rsi, rdx
    rsi = v3105;

    // 0x141cc5c53: add rdi, rcx
    rdi = v3141;

    // 0x141cc5c7e: sub rax, rdx
    rax = v3229;

    // 0x141cc5c91: add rdi, rdx
    rdi = v3255;

    // 0x141cc5c9c: add rdi, rcx
    rdi = v3263;

    // 0x141cc5ca6: lea rax, [rsi + rbp]
    rax = v2782;

    // 0x141cc5cbb: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x141cc5cbf: mov rax, qword ptr [rax + 0xf0]
    rax = v2406;

    // 0x141cc5cd4: mov rcx, rax
    rcx = v3340;

    // 0x141cc5ceb: mov rdi, rax
    rdi = v3373;

    // 0x141cc5cee: mov r8, rdx
    r8 = v3374;

    // 0x141cc5cfb: mov rax, rcx
    rax = v3357;

    // 0x141cc5d01: add rax, rdi
    rax = v3378;

    // 0x141cc5d11: add r8, r8
    r8 = v3409;

    // 0x141cc5d19: lea rcx, [rax + rdi]
    rcx = v3424;

    // 0x141cc5d1d: mov r14, rcx
    r14 = v3426;

    // 0x141cc5d20: sub rcx, r8
    rcx = v3426;

    // 0x141cc5d26: mov r8, rax
    r8 = v3391;

    // 0x141cc5d7b: mov rax, r13
    rax = v3067;

    // 0x141cc5d9f: sub rdx, rcx
    rdx = v3616;

    // 0x141cc5db3: add rdi, r8
    rdi = v3552;

    // 0x141cc5db6: add rdi, rcx
    rdi = v3650;

    // 0x141cc5dca: mov r12, qword ptr [rbp - 0x58]
    r12 = v3340;

    // 0x141cc5dce: mov rdx, r12
    rdx = v3679;

    // 0x141cc5dd1: xor rdx, rax
    rdx = v3677;

    // 0x141cc5dd8: mov rcx, rdx
    rcx = v3690;

    // 0x141cc5ddf: mov rdi, rdx
    rdi = v3690;

    // 0x141cc5dec: mov r14, rdi
    r14 = v3719;

    // 0x141cc5df9: mov r8, r12
    r8 = v3679;

    // 0x141cc5dfc: mov r13, r12
    r13 = v3679;

    // 0x141cc5dff: xor r8, rdi
    r8 = v3728;

    // 0x141cc5e06: mov rcx, r8
    rcx = v3741;

    // 0x141cc5e0d: mov rdx, r8
    rdx = v3741;

    // 0x141cc5e2c: mov rdi, r12
    rdi = v3679;

    // 0x141cc5e2f: xor rdi, rax
    rdi = v3785;

    // 0x141cc5e36: mov rcx, rdi
    rcx = v3796;

    // 0x141cc5e3d: mov rbx, rdi
    rbx = v3796;

    // 0x141cc5e68: mov rdi, r12
    rdi = v3679;

    // 0x141cc5e6b: xor rdi, rax
    rdi = v3852;

    // 0x141cc5e72: mov rcx, rdi
    rcx = v3863;

    // 0x141cc5e79: mov rbx, rdi
    rbx = v3863;

    // 0x141cc5ec4: mov rbx, r12
    rbx = v3679;

    // 0x141cc5ec7: xor rbx, r8
    rbx = v3963;

    // 0x141cc5ece: mov rcx, rbx
    rcx = v3974;

    // 0x141cc5ed5: mov r14, rbx
    r14 = v3974;

    // 0x141cc5ef8: mov r8, qword ptr [rbp - 0x40]
    r8 = v2673;

    // 0x141cc5efc: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x141cc5f06: mov rcx, qword ptr [r8 + 8]
    rcx = v2048;

    // 0x141cc5f0e: mov rcx, qword ptr [r8 + 0x30]
    rcx = v2050;

    // 0x141cc5f16: mov rcx, qword ptr [r8 + 0x50]
    rcx = v2054;

    // 0x141cc5f1e: mov rcx, qword ptr [r8 + 0x88]
    rcx = v2058;

    // 0x141cc5f29: mov rcx, qword ptr [r8 + 0xe8]
    rcx = v2051;

    // 0x141cc5f37: mov rcx, qword ptr [r8 + 0x150]
    rcx = v2403;

    // 0x141cc5f45: mov rcx, qword ptr [r8 + 0x158]
    rcx = v2059;

    // 0x141cc5f50: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2049;

    // 0x141cc5f88: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3307;

    // 0x141cc5f93: mov r10, rdx
    r10 = v4191;

    // 0x141cc5fa0: mov r8, r14
    r8 = v4189;

    // 0x141cc5fa3: xor r8, rdx
    r8 = v4195;

    // 0x141cc5faa: mov rcx, r8
    rcx = v4206;

    // 0x141cc5fb1: mov rsi, r8
    rsi = v4206;

    // 0x141cc5fd3: mov r8, r14
    r8 = v4189;

    // 0x141cc5fd6: mov r15, r14
    r15 = v4189;

    // 0x141cc5fd9: xor r8, rdi
    r8 = v4264;

    // 0x141cc5fe0: mov rcx, r8
    rcx = v4277;

    // 0x141cc5fe7: mov rdx, r8
    rdx = v4277;

    // 0x141cc6008: mov r14, rcx
    r14 = v4326;

    // 0x141cc601c: mov rdi, r15
    rdi = v4268;

    // 0x141cc601f: xor rdi, rsi
    rdi = v4346;

    // 0x141cc6026: mov rcx, rdi
    rcx = v4357;

    // 0x141cc602d: mov r8, rdi
    r8 = v4357;

    // 0x141cc6059: mov rsi, r9
    rsi = v2807;

    // 0x141cc6066: mov rbx, r9
    rbx = v2807;

    // 0x141cc607a: sub rsi, rax
    rsi = v4465;

    // 0x141cc6081: mov rcx, r14
    rcx = v4333;

    // 0x141cc6095: mov r10, r15
    r10 = v4268;

    // 0x141cc6098: xor r10, r8
    r10 = v4490;

    // 0x141cc609f: mov rcx, r10
    rcx = v4501;

    // 0x141cc60a6: mov r14, r10
    r14 = v4501;

    // 0x141cc60e0: mov r10, rdi
    r10 = v4581;

    // 0x141cc60f1: mov r8, r15
    r8 = v4268;

    // 0x141cc60f4: xor r8, rdi
    r8 = v4601;

    // 0x141cc60fb: mov rcx, r8
    rcx = v4612;

    // 0x141cc6102: mov r11, r8
    r11 = v4612;

    // 0x141cc611d: add rsi, rax
    rsi = v4424;

    // 0x141cc6120: mov rax, r11
    rax = v4652;

    // 0x141cc6123: sub rax, rsi
    rax = v4678;

    // 0x141cc6141: mov r8, r15
    r8 = v4268;

    // 0x141cc6144: xor r8, rdx
    r8 = v4702;

    // 0x141cc614b: mov rcx, r8
    rcx = v4713;

    // 0x141cc6152: mov rax, r8
    rax = v4713;

    // 0x141cc615c: add r9, rsi
    r9 = v4670;

    // 0x141cc6170: mov rsi, r15
    rsi = v4268;

    // 0x141cc6173: xor rsi, rdx
    rsi = v4761;

    // 0x141cc617a: mov rcx, rsi
    rcx = v4772;

    // 0x141cc6181: mov r8, rsi
    r8 = v4772;

    // 0x141cc61a2: mov rdi, rcx
    rdi = v4821;

    // 0x141cc61b6: mov rsi, r15
    rsi = v4268;

    // 0x141cc61b9: xor rsi, rdx
    rsi = v4841;

    // 0x141cc61c0: mov rcx, rsi
    rcx = v4852;

    // 0x141cc61c7: mov r8, rsi
    r8 = v4852;

    // 0x141cc61ce: shr r8, cl
    r8 = v4867;

    // 0x141cc61f1: mov r12, rbx
    r12 = v4445;

    // 0x141cc61fb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2886;

    // 0x141cc620c: sub r8, r9
    r8 = v4943;

    // 0x141cc621a: mov rcx, rdi
    rcx = v4828;

    // 0x141cc6230: mov r10, r15
    r10 = v4268;

    // 0x141cc623a: xor r10, rsi
    r10 = v4988;

    // 0x141cc6241: mov rcx, r10
    rcx = v5010;

    // 0x141cc6248: mov r11, r10
    r11 = v5010;

    // 0x141cc628c: mov r10, r15
    r10 = v4268;

    // 0x141cc628f: xor r10, rdx
    r10 = v5101;

    // 0x141cc6296: mov rcx, r10
    rcx = v5112;

    // 0x141cc629d: mov r11, r10
    r11 = v5112;

    // 0x141cc62b1: sub r11, r9
    r11 = v5152;

    // 0x141cc62b4: sub r11, r8
    r11 = v5159;

    // 0x141cc62ce: mov rbx, r13
    rbx = v3732;

    // 0x141cc62d1: mov r11, r13
    r11 = v3732;

    // 0x141cc62d4: xor r11, r10
    r11 = v5185;

    // 0x141cc62db: mov rcx, r11
    rcx = v5198;

    // 0x141cc62e2: mov rax, r11
    rax = v5198;

    // 0x141cc62f9: mov r14, r13
    r14 = v3732;

    // 0x141cc62fc: xor r14, r11
    r14 = v5234;

    // 0x141cc6303: mov rcx, r14
    rcx = v5245;

    // 0x141cc630a: mov r13, r14
    r13 = v5245;

    // 0x141cc632c: mov r11, rbx
    r11 = v5187;

    // 0x141cc632f: xor r11, r10
    r11 = v5296;

    // 0x141cc6336: mov rcx, r11
    rcx = v5307;

    // 0x141cc633d: mov r14, r11
    r14 = v5307;

    // 0x141cc6372: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2867;

    // 0x141cc637d: add rdi, r9
    rdi = v4742;

    // 0x141cc638a: sub rax, rdi
    rax = v5397;

    // 0x141cc63ad: mov r14, rbx
    r14 = v5187;

    // 0x141cc63b0: xor r14, r11
    r14 = v5440;

    // 0x141cc63b7: mov rcx, r14
    rcx = v5451;

    // 0x141cc63be: mov r15, r14
    r15 = v5451;

    // 0x141cc63f8: mov r11, rbx
    r11 = v5187;

    // 0x141cc63fb: xor r11, r10
    r11 = v5521;

    // 0x141cc6402: mov rcx, r11
    rcx = v5532;

    // 0x141cc6409: mov r14, r11
    r14 = v5532;

    // 0x141cc6410: shr r14, cl
    r14 = v5547;

    // 0x141cc6424: mov rcx, r14
    rcx = v5572;

    // 0x141cc6427: sub rcx, r9
    rcx = v5590;

    // 0x141cc642a: sub rcx, r8
    rcx = v5592;

    // 0x141cc642d: sub rcx, rdx
    rcx = v5600;

    // 0x141cc6430: sub rcx, rax
    rcx = v5608;

    // 0x141cc6440: add rdi, qword ptr [rbp - 0x88]
    rdi = v4040;

    // 0x141cc6447: add rdi, rax
    rdi = v5634;

    // 0x141cc644e: mov r15, rsi
    r15 = v5514;

    // 0x141cc6465: add rdi, rdx
    rdi = v5669;

    // 0x141cc646c: mov r9, qword ptr [rbp - 0x30]
    r9 = v4053;

    // 0x141cc6470: mov rdx, r9
    rdx = v5696;

    // 0x141cc6473: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4092;

    // 0x141cc6477: sub rdx, rsi
    rdx = t1;

    // 0x141cc647a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4235;

    // 0x141cc648c: mov r10, qword ptr [rbp - 0x28]
    r10 = v4079;

    // 0x141cc6490: mov r8, r10
    r8 = v5718;

    // 0x141cc6493: and r8, rdi
    r8 = t2;

    // 0x141cc6498: add rax, r10
    rax = v5718;

    // 0x141cc649b: and rax, rdi
    rax = t3;

    // 0x141cc649e: shr r10, 0x24
    r10 = t4;

    // 0x141cc64a5: adc r10d, 0
    r10 = t5;

    // 0x141cc64a9: shl r10, 0x24
    r10 = t6;

    // 0x141cc64ad: lea r8, [rcx + rsi]
    r8 = v5700;

    // 0x141cc64b1: sub rax, r8
    rax = t7;

    // 0x141cc64b4: add rax, r10
    rax = t8;

    // 0x141cc64bc: add rcx, rax
    rcx = v5795;

    // 0x141cc64bf: sub rdx, rcx
    rdx = v5702;

    // 0x141cc64c2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4445;

    // 0x141cc64cf: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4174;

    // 0x141cc64d6: mov r10, r11
    r10 = v5832;

    // 0x141cc64e6: imul r14, r9
    r14 = t9;

    // 0x141cc64ea: sub r10, r8
    r10 = t10;

    // 0x141cc64ed: sub r14, r8
    r14 = t11;

    // 0x141cc64f0: lea rcx, [r8 + rax]
    rcx = v5777;

    // 0x141cc64f4: sub r10, rax
    r10 = v5849;

    // 0x141cc64f7: sub r14, rax
    r14 = v5857;

    // 0x141cc64fa: mov r9, qword ptr [rbp - 0x60]
    r9 = v4581;

    // 0x141cc6502: add rcx, rdx
    rcx = v5865;

    // 0x141cc6505: sub r10, rdx
    r10 = v5867;

    // 0x141cc6508: sub r14, rdx
    r14 = v5875;

    // 0x141cc650b: mov rax, qword ptr [rbp - 0x20]
    rax = v5083;

    // 0x141cc650f: or rax, qword ptr [rbp - 0x78]
    rax = v4953;

    // 0x141cc6517: mov r13, rax
    r13 = v5915;

    // 0x141cc651e: add rcx, r10
    rcx = v5889;

    // 0x141cc6521: sub r14, r10
    r14 = v5905;

    // 0x141cc6524: mov rax, r15
    rax = v5654;

    // 0x141cc6527: or rax, qword ptr [rbp - 0x68]
    rax = v5407;

    // 0x141cc652f: mov r10, rax
    r10 = v5957;

    // 0x141cc6532: add r14, rcx
    r14 = v5939;

    // 0x141cc653f: mov rax, rsi
    rax = v5700;

    // 0x141cc6542: and rax, rdx
    rax = t12;

    // 0x141cc6545: add rax, rax
    rax = t13;

    // 0x141cc6548: lea rcx, [rsi + rdx]
    rcx = t14;

    // 0x141cc654c: mov r8, rcx
    r8 = v5997;

    // 0x141cc654f: sub rcx, rax
    rcx = t15;

    // 0x141cc6552: and r8, rdi
    r8 = t16;

    // 0x141cc6555: and rcx, rdi
    rcx = t17;

    // 0x141cc6558: mov rax, rsi
    rax = v5700;

    // 0x141cc655b: shr rax, 0x24
    rax = t18;

    // 0x141cc655f: mov rdi, rsi
    rdi = v5700;

    // 0x141cc6562: shr rdi, 0x23
    rdi = t19;

    // 0x141cc6566: and edi, 0x59e518a
    rdi = t20;

    // 0x141cc6571: seta bl
    rbx = t21;

    // 0x141cc6574: or ebx, edi
    rbx = t22;

    // 0x141cc6579: adc eax, 0
    rax = t23;

    // 0x141cc657c: sub eax, ebx
    rax = t24;

    // 0x141cc657e: add eax, 0xacf28c5
    rax = t25;

    // 0x141cc6583: shl rax, 0x24
    rax = t26;

    // 0x141cc6587: or rax, rcx
    rax = t27;

    // 0x141cc658a: mov bl, byte ptr [rbp - 2]
    rbx = t28;

    // 0x141cc658d: mov ecx, ebx
    rcx = t29;

    // 0x141cc658f: or cl, byte ptr [rbp - 1]
    rcx = t30;

    // 0x141cc6598: or rcx, r9
    rcx = v6137;

    // 0x141cc659b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4066;

    // 0x141cc659f: sub rdx, rax
    rdx = t31;

    // 0x141cc65a2: imul rcx, rdx
    rcx = v6153;

    // 0x141cc65a6: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4118;

    // 0x141cc65ad: sub rdi, rax
    rdi = t32;

    // 0x141cc65b0: add rax, rcx
    rax = t33;

    // 0x141cc65b3: sub rdi, rcx
    rdi = t34;

    // 0x141cc65b6: sub rdx, rcx
    rdx = t35;

    // 0x141cc65bd: add rax, rdi
    rax = v6175;

    // 0x141cc65c0: sub rdx, rdi
    rdx = v6191;

    // 0x141cc65c7: add rdx, rax
    rdx = v6203;

    // 0x141cc65ce: mov rax, qword ptr [rbp - 0xa0]
    rax = v5059;

    // 0x141cc65dc: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4159;

    // 0x141cc65e3: sub rsi, rdx
    rsi = v5700;

    // 0x141cc65e6: mov cl, byte ptr [rbp - 0x38]
    rcx = t36;

    // 0x141cc65e9: or bl, cl
    rbx = t37;

    // 0x141cc6600: or rcx, r10
    rcx = v6293;

    // 0x141cc6607: mov rax, rsi
    rax = v6253;

    // 0x141cc660a: imul rax, rcx
    rax = v6324;

    // 0x141cc660e: add rax, rdx
    rax = v6326;

    // 0x141cc661f: mov rax, qword ptr [rbp - 0x120]
    rax = v2803;

    // 0x141cc662e: add r15, rax
    r15 = v6351;

    // 0x141cc6631: mov r9, r11
    r9 = v5832;

    // 0x141cc6637: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4131;

    // 0x141cc663b: or eax, ecx
    rax = t38;

    // 0x141cc663d: add r11d, ecx
    r11 = t39;

    // 0x141cc6640: mov rbx, rcx
    rbx = v6373;

    // 0x141cc6643: mov esi, r11d
    rsi = t39;

    // 0x141cc6653: and esi, edx
    rsi = t40;

    // 0x141cc6658: mov r8, r9
    r8 = v6369;

    // 0x141cc6665: shr rcx, 0x1e
    rcx = t41;

    // 0x141cc6669: lea edi, [r8 + rcx]
    rdi = t42;

    // 0x141cc666d: or r8d, ecx
    r8 = t43;

    // 0x141cc6675: seta r13b
    r13 = t44;

    // 0x141cc667e: seta al
    rax = t45;

    // 0x141cc6681: add edi, r13d
    rdi = t46;

    // 0x141cc6684: mov esi, edi
    rsi = t46;

    // 0x141cc6686: and esi, edx
    rsi = t47;

    // 0x141cc6688: sub edi, r8d
    rdi = t48;

    // 0x141cc668b: sub edi, eax
    rdi = t49;

    // 0x141cc668d: and edx, edi
    rdx = t50;

    // 0x141cc668f: shl rdi, 0x1e
    rdi = t51;

    // 0x141cc6693: or r11, rdi
    r11 = v6545;

    // 0x141cc669a: mov rdi, rbx
    rdi = v6392;

    // 0x141cc669d: shr rdi, 0x3c
    rdi = t52;

    // 0x141cc66a4: or bl, dil
    rbx = t53;

    // 0x141cc66aa: seta r10b
    r10 = t54;

    // 0x141cc66ae: add ecx, r13d
    rcx = t55;

    // 0x141cc66b7: sete cl
    rcx = t56;

    // 0x141cc66ba: and r13b, cl
    r13 = t57;

    // 0x141cc66bd: or r13b, r10b
    r13 = t58;

    // 0x141cc66c2: seta cl
    rcx = t59;

    // 0x141cc66cf: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3286;

    // 0x141cc66d6: mov r10, qword ptr [rbp - 0x110]
    r10 = v3658;

    // 0x141cc66e1: add r8d, eax
    r8 = t60;

    // 0x141cc66e4: neg r8d
    r8 = t61;

    // 0x141cc66ee: sete dl
    rdx = t62;

    // 0x141cc66f1: add r9b, dil
    r9 = t53;

    // 0x141cc66f4: add r9b, r13b
    r9 = t63;

    // 0x141cc66f7: and al, dl
    rax = t64;

    // 0x141cc66f9: or al, cl
    rax = t65;

    // 0x141cc66fb: add al, bl
    rax = t66;

    // 0x141cc66fd: sub r9b, al
    r9 = t67;

    // 0x141cc670a: and rax, r11
    rax = t68;

    // 0x141cc670d: movzx ecx, r9b
    rcx = t69;

    // 0x141cc6711: shl rcx, 0x3c
    rcx = t70;

    // 0x141cc6715: or rax, rcx
    rax = t71;

    // 0x141cc6718: mov r8, qword ptr [rbp - 0x80]
    r8 = v4447;

    // 0x141cc671c: mov rdx, r8
    rdx = v6753;

    // 0x141cc671f: or rdx, qword ptr [rbp - 0x10]
    rdx = v4235;

    // 0x141cc6723: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4581;

    // 0x141cc6727: or rdx, rbx
    rdx = v6764;

    // 0x141cc672a: mov r13, qword ptr [rbp - 0x30]
    r13 = v5915;

    // 0x141cc672e: or rdx, r13
    rdx = v6773;

    // 0x141cc673b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3340;

    // 0x141cc6743: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3552;

    // 0x141cc6754: sub rcx, rsi
    rcx = v6804;

    // 0x141cc6757: mov r9, qword ptr [rbp - 0x28]
    r9 = v5968;

    // 0x141cc675f: add rcx, rsi
    rcx = v6800;

    // 0x141cc6762: add rcx, rdi
    rcx = v6790;

    // 0x141cc6765: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4105;

    // 0x141cc676c: sub rdx, rax
    rdx = t72;

    // 0x141cc676f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6306;

    // 0x141cc6773: imul rdx, rdi
    rdx = v6844;

    // 0x141cc6777: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4131;

    // 0x141cc677b: sub rsi, rax
    rsi = t73;

    // 0x141cc677e: imul rsi, rdi
    rsi = v6860;

    // 0x141cc6782: add rdx, rax
    rdx = t74;

    // 0x141cc6785: mov rdi, rdx
    rdi = v6872;

    // 0x141cc6788: add rsi, rax
    rsi = t75;

    // 0x141cc678b: mov rax, rsi
    rax = v6882;

    // 0x141cc678e: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4557;

    // 0x141cc679c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4144;

    // 0x141cc67a3: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4268;

    // 0x141cc67aa: sub rsi, rdx
    rsi = t76;

    // 0x141cc67b4: mov r10, qword ptr [rbp - 0x40]
    r10 = v2673;

    // 0x141cc67b8: mov r11, qword ptr [rbp - 0x18]
    r11 = v5677;

    // 0x141cc67c3: mov r14, qword ptr [rbp - 0x50]
    r14 = v6223;

    // 0x141cc67cb: mov r11, qword ptr [rbp - 0x48]
    r11 = v6330;

    // 0x141cc67f2: setne al
    rax = t77;

    // 0x141cc67f5: or al, byte ptr [rbp - 1]
    rax = t77;

    // 0x141cc67fe: or rax, r13
    rax = v6773;

    // 0x141cc680f: imul rcx, rdx
    rcx = t78;

    // 0x141cc6813: add rdx, rax
    rdx = v6901;

    // 0x141cc6816: sub rcx, rax
    rcx = v7047;

    // 0x141cc681d: add rcx, rdx
    rcx = v7051;

    // 0x141cc6827: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4040;

    // 0x141cc682e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3919;

    // 0x141cc6849: add rax, rcx
    rax = v7094;

    // 0x141cc686a: add rdx, rcx
    rdx = v7136;

    // 0x141cc687e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4652;

    // 0x141cc688d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5572;

    // 0x141cc6897: sub rcx, rax
    rcx = v7185;

    // 0x141cc689a: mov rdi, rcx
    rdi = v7193;

    // 0x141cc68b5: add rdx, rax
    rdx = v7217;

    // 0x141cc68c5: add rax, rcx
    rax = v7235;

    // 0x141cc68d6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4235;

    // 0x141cc68f6: add rcx, rax
    rcx = v7282;

    // 0x141cc68fd: sub rax, rcx
    rax = v7278;

    // 0x141cc690a: lea rsi, [rax + rdx]
    rsi = v7304;

    // 0x141cc6912: sub rax, rsi
    rax = v7296;

    // 0x141cc691f: add rdi, rax
    rdi = v7320;

    // 0x141cc6927: sub rax, rdi
    rax = v7312;

    // 0x141cc692a: mov r8, qword ptr [rbp - 0x20]
    r8 = v5083;

    // 0x141cc6932: sub rax, r8
    rax = v7334;

    // 0x141cc6935: add rax, rdx
    rax = v7304;

    // 0x141cc693c: add r12, qword ptr [rbp - 0x138]
    r12 = v2950;

    // 0x141cc6943: add r12, rcx
    r12 = v7368;

    // 0x141cc6946: add r12, rsi
    r12 = v7376;

    // 0x141cc6949: add r12, rdi
    r12 = v7384;

    // 0x141cc694c: add r12, r8
    r12 = v7392;

    // 0x141cc694f: add r12, rax
    r12 = v7400;

    // 0x141cc6963: mov r12, r10
    r12 = v6920;

    // 0x141cc696d: pop rbp
    rbp = v2057;

    // 0x140408fe5: mov rsp, r12
    rsp = v7434;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5970;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6946;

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
    rsi = v6959;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6880;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6834;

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
    rdi = v6890;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7071;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140408ff5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t79;
    *(uint8_t*)0x7fff001fee4e = t80;
    *(uint8_t*)0x7fff001fee4d = t81;
    *(uint8_t*)0x7fff001fee4c = t82;
    *(uint8_t*)0x7fff001fee4b = t83;
    *(uint8_t*)0x7fff001fee4a = t84;
    *(uint8_t*)0x7fff001fee49 = t85;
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
    *(uint8_t*)0x7fff001fee77 = t86;
    *(uint8_t*)0x7fff001fee76 = t87;
    *(uint8_t*)0x7fff001fee75 = t88;
    *(uint8_t*)0x7fff001fee74 = t89;
    *(uint8_t*)0x7fff001fee73 = t90;
    *(uint8_t*)0x7fff001fee72 = t91;
    *(uint8_t*)0x7fff001fee71 = t92;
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
    *(uint8_t*)0x7fff001fee97 = t93;
    *(uint8_t*)0x7fff001fee96 = t94;
    *(uint8_t*)0x7fff001fee95 = t95;
    *(uint8_t*)0x7fff001fee94 = t96;
    *(uint8_t*)0x7fff001fee93 = t97;
    *(uint8_t*)0x7fff001fee92 = t98;
    *(uint8_t*)0x7fff001fee91 = t99;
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
    *(uint8_t*)0x7fff001feecf = t100;
    *(uint8_t*)0x7fff001feece = t101;
    *(uint8_t*)0x7fff001feecd = t102;
    *(uint8_t*)0x7fff001feecc = t103;
    *(uint8_t*)0x7fff001feecb = t104;
    *(uint8_t*)0x7fff001feeca = t105;
    *(uint8_t*)0x7fff001feec9 = t106;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t107;
    *(uint8_t*)0x7fff001fee26 = t108;
    *(uint8_t*)0x7fff001fee25 = t109;
    *(uint8_t*)0x7fff001fee24 = t110;
    *(uint8_t*)0x7fff001fee23 = t111;
    *(uint8_t*)0x7fff001fee22 = t112;
    *(uint8_t*)0x7fff001fee21 = t113;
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
    *(uint8_t*)0x7fff001fef2f = t114;
    *(uint8_t*)0x7fff001fef2e = t115;
    *(uint8_t*)0x7fff001fef2d = t116;
    *(uint8_t*)0x7fff001fef2c = t117;
    *(uint8_t*)0x7fff001fef2b = t118;
    *(uint8_t*)0x7fff001fef2a = t119;
    *(uint8_t*)0x7fff001fef29 = t120;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t121;
    *(uint8_t*)0x7fff001fef3e = t122;
    *(uint8_t*)0x7fff001fef3d = t123;
    *(uint8_t*)0x7fff001fef3c = t124;
    *(uint8_t*)0x7fff001fef3b = t125;
    *(uint8_t*)0x7fff001fef3a = t126;
    *(uint8_t*)0x7fff001fef39 = t127;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t128;
    *(uint8_t*)0x7fff001fef46 = t129;
    *(uint8_t*)0x7fff001fef45 = t130;
    *(uint8_t*)0x7fff001fef44 = t131;
    *(uint8_t*)0x7fff001fef43 = t132;
    *(uint8_t*)0x7fff001fef42 = t133;
    *(uint8_t*)0x7fff001fef41 = t134;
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
    *(uint8_t*)0x7fff001fef67 = t135;
    *(uint8_t*)0x7fff001fef66 = t136;
    *(uint8_t*)0x7fff001fef65 = t137;
    *(uint8_t*)0x7fff001fef64 = t138;
    *(uint8_t*)0x7fff001fef63 = t139;
    *(uint8_t*)0x7fff001fef62 = t140;
    *(uint8_t*)0x7fff001fef61 = t141;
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
    *(uint8_t*)0x7fff001fef97 = t142;
    *(uint8_t*)0x7fff001fef96 = t143;
    *(uint8_t*)0x7fff001fef95 = t144;
    *(uint8_t*)0x7fff001fef94 = t145;
    *(uint8_t*)0x7fff001fef93 = t146;
    *(uint8_t*)0x7fff001fef92 = t147;
    *(uint8_t*)0x7fff001fef91 = t148;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t149;
    *(uint8_t*)0x7fff001fef9e = t150;
    *(uint8_t*)0x7fff001fef9d = t151;
    *(uint8_t*)0x7fff001fef9c = t152;
    *(uint8_t*)0x7fff001fef9b = t153;
    *(uint8_t*)0x7fff001fef9a = t154;
    *(uint8_t*)0x7fff001fef99 = t155;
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
    *(uint8_t*)0x7fff001fefb7 = t156;
    *(uint8_t*)0x7fff001fefb6 = t157;
    *(uint8_t*)0x7fff001fefb5 = t158;
    *(uint8_t*)0x7fff001fefb4 = t159;
    *(uint8_t*)0x7fff001fefb3 = t160;
    *(uint8_t*)0x7fff001fefb2 = t161;
    *(uint8_t*)0x7fff001fefb1 = t162;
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

    // 0x14038ffd4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14271b1c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14271b1d5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cc5acf: push rbp
    *(uint8_t*)0x7fff001fee37 = t135;
    *(uint8_t*)0x7fff001fee36 = t136;
    *(uint8_t*)0x7fff001fee35 = t137;
    *(uint8_t*)0x7fff001fee34 = t138;
    *(uint8_t*)0x7fff001fee33 = t139;
    *(uint8_t*)0x7fff001fee32 = t140;
    *(uint8_t*)0x7fff001fee31 = t141;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cc5ada: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x141cc5b30: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x902e27b4d71d7264;

    // 0x141cc5b44: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe891712dbdb1294a;

    // 0x141cc5b55: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe891712dbdb12949;

    // 0x141cc5ba5: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xec16342b19d8837b;

    // 0x141cc5ba8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141cc5bb9: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xec16342b19d8837c;

    // 0x141cc5bd0: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v2803;

    // 0x141cc5bf0: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v2950;

    // 0x141cc5c77: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v2886;

    // 0x141cc5c94: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x141cc5c9f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x4a;
    *(uint8_t*)0x7fff001fed06 = 0xa4;
    *(uint8_t*)0x7fff001fed05 = 0xd4;
    *(uint8_t*)0x7fff001fed04 = 0x3b;
    *(uint8_t*)0x7fff001fed03 = 0xf3;
    *(uint8_t*)0x7fff001fed02 = 0x12;
    *(uint8_t*)0x7fff001fed01 = 0x45;
    *(uint64_t*)0x7fff001fed00 = v3286;

    // 0x141cc5cb0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3307;

    // 0x141cc5cc6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3340;

    // 0x141cc5d41: cmp rcx, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc5d49: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc5d81: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xb4;
    *(uint8_t*)0x7fff001fed0e = 0x73;
    *(uint8_t*)0x7fff001fed0d = 0xee;
    *(uint8_t*)0x7fff001fed0c = 0x7a;
    *(uint8_t*)0x7fff001fed0b = 0xc7;
    *(uint8_t*)0x7fff001fed0a = 0xc8;
    *(uint8_t*)0x7fff001fed09 = 0xba;
    *(uint64_t*)0x7fff001fed08 = v3552;

    // 0x141cc5db9: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0xb4;
    *(uint8_t*)0x7fff001fed26 = 0x73;
    *(uint8_t*)0x7fff001fed25 = 0xee;
    *(uint8_t*)0x7fff001fed24 = 0x7a;
    *(uint8_t*)0x7fff001fed23 = 0xc7;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0xba;
    *(uint64_t*)0x7fff001fed20 = v3658;

    // 0x141cc5e9d: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x15;
    *(uint8_t*)0x7fff001fed1e = 0xc3;
    *(uint8_t*)0x7fff001fed1d = 0x27;
    *(uint8_t*)0x7fff001fed1c = 0xb7;
    *(uint8_t*)0x7fff001fed1b = 0x60;
    *(uint8_t*)0x7fff001fed1a = 0x62;
    *(uint8_t*)0x7fff001fed19 = 0xda;
    *(uint64_t*)0x7fff001fed18 = v3919;

    // 0x141cc5ef5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6d776637f68c47b;

    // 0x141cc5eff: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x80;
    *(uint8_t*)0x7fff001fedae = 0x3d;
    *(uint8_t*)0x7fff001fedad = 0xda;
    *(uint8_t*)0x7fff001fedac = 0xb;
    *(uint8_t*)0x7fff001fedab = 0x74;
    *(uint8_t*)0x7fff001fedaa = 0x71;
    *(uint8_t*)0x7fff001feda9 = 0xba;
    *(uint64_t*)0x7fff001feda8 = v4040;

    // 0x141cc5f0a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t163;
    *(uint8_t*)0x7fff001fee06 = t164;
    *(uint8_t*)0x7fff001fee05 = t165;
    *(uint8_t*)0x7fff001fee04 = t166;
    *(uint8_t*)0x7fff001fee03 = t167;
    *(uint8_t*)0x7fff001fee02 = t168;
    *(uint8_t*)0x7fff001fee01 = t169;
    *(uint64_t*)0x7fff001fee00 = v4053;

    // 0x141cc5f12: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t170;
    *(uint8_t*)0x7fff001fede6 = t171;
    *(uint8_t*)0x7fff001fede5 = t172;
    *(uint8_t*)0x7fff001fede4 = t173;
    *(uint8_t*)0x7fff001fede3 = t174;
    *(uint8_t*)0x7fff001fede2 = t175;
    *(uint8_t*)0x7fff001fede1 = t176;
    *(uint64_t*)0x7fff001fede0 = v4066;

    // 0x141cc5f1a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t177;
    *(uint8_t*)0x7fff001fee0e = t178;
    *(uint8_t*)0x7fff001fee0d = t179;
    *(uint8_t*)0x7fff001fee0c = t180;
    *(uint8_t*)0x7fff001fee0b = t181;
    *(uint8_t*)0x7fff001fee0a = t182;
    *(uint8_t*)0x7fff001fee09 = t183;
    *(uint64_t*)0x7fff001fee08 = v4079;

    // 0x141cc5f25: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t184;
    *(uint8_t*)0x7fff001fedee = t185;
    *(uint8_t*)0x7fff001feded = t186;
    *(uint8_t*)0x7fff001fedec = t187;
    *(uint8_t*)0x7fff001fedeb = t188;
    *(uint8_t*)0x7fff001fedea = t189;
    *(uint8_t*)0x7fff001fede9 = t190;
    *(uint64_t*)0x7fff001fede8 = v4092;

    // 0x141cc5f30: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t191;
    *(uint8_t*)0x7fff001fed36 = t192;
    *(uint8_t*)0x7fff001fed35 = t193;
    *(uint8_t*)0x7fff001fed34 = t194;
    *(uint8_t*)0x7fff001fed33 = t195;
    *(uint8_t*)0x7fff001fed32 = t196;
    *(uint8_t*)0x7fff001fed31 = t197;
    *(uint64_t*)0x7fff001fed30 = v4105;

    // 0x141cc5f3e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t198;
    *(uint8_t*)0x7fff001fed66 = t199;
    *(uint8_t*)0x7fff001fed65 = t200;
    *(uint8_t*)0x7fff001fed64 = t201;
    *(uint8_t*)0x7fff001fed63 = t202;
    *(uint8_t*)0x7fff001fed62 = t203;
    *(uint8_t*)0x7fff001fed61 = t204;
    *(uint64_t*)0x7fff001fed60 = v4118;

    // 0x141cc5f4c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t205;
    *(uint8_t*)0x7fff001fedc6 = t206;
    *(uint8_t*)0x7fff001fedc5 = t207;
    *(uint8_t*)0x7fff001fedc4 = t208;
    *(uint8_t*)0x7fff001fedc3 = t209;
    *(uint8_t*)0x7fff001fedc2 = t210;
    *(uint8_t*)0x7fff001fedc1 = t211;
    *(uint64_t*)0x7fff001fedc0 = v4131;

    // 0x141cc5f57: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t212;
    *(uint8_t*)0x7fff001fed2e = t213;
    *(uint8_t*)0x7fff001fed2d = t214;
    *(uint8_t*)0x7fff001fed2c = t215;
    *(uint8_t*)0x7fff001fed2b = t216;
    *(uint8_t*)0x7fff001fed2a = t217;
    *(uint8_t*)0x7fff001fed29 = t218;
    *(uint64_t*)0x7fff001fed28 = v4144;

    // 0x141cc5f6c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4159;

    // 0x141cc5f81: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4174;

    // 0x141cc5fbe: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4235;

    // 0x141cc600b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x22;
    *(uint8_t*)0x7fff001fed46 = 0x4;
    *(uint8_t*)0x7fff001fed45 = 0x8b;
    *(uint8_t*)0x7fff001fed44 = 0x2a;
    *(uint8_t*)0x7fff001fed43 = 0x10;
    *(uint8_t*)0x7fff001fed42 = 0x53;
    *(uint8_t*)0x7fff001fed41 = 0x5a;
    *(uint64_t*)0x7fff001fed40 = v4326;

    // 0x141cc604e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x2f;
    *(uint8_t*)0x7fff001fed3e = 0xed;
    *(uint8_t*)0x7fff001fed3d = 0xf0;
    *(uint8_t*)0x7fff001fed3c = 0x2;
    *(uint8_t*)0x7fff001fed3b = 0x9c;
    *(uint8_t*)0x7fff001fed3a = 0xed;
    *(uint8_t*)0x7fff001fed39 = 0x1a;
    *(uint64_t*)0x7fff001fed38 = v4406;

    // 0x141cc6061: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xec;

    // 0x141cc606c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4447;

    // 0x141cc60ca: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xac;
    *(uint8_t*)0x7fff001fed56 = 0x8e;
    *(uint8_t*)0x7fff001fed55 = 0x2b;
    *(uint8_t*)0x7fff001fed54 = 0x82;
    *(uint8_t*)0x7fff001fed53 = 0xac;
    *(uint8_t*)0x7fff001fed52 = 0xa;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v4557;

    // 0x141cc60e3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4581;

    // 0x141cc6116: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x6f;
    *(uint8_t*)0x7fff001fed4e = 0x7c;
    *(uint8_t*)0x7fff001fed4d = 0xf9;
    *(uint8_t*)0x7fff001fed4c = 0xc2;
    *(uint8_t*)0x7fff001fed4b = 0x93;
    *(uint8_t*)0x7fff001fed4a = 0x42;
    *(uint8_t*)0x7fff001fed49 = 0xc7;
    *(uint64_t*)0x7fff001fed48 = v4652;

    // 0x141cc61a5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xe7;
    *(uint8_t*)0x7fff001fed8e = 0xe3;
    *(uint8_t*)0x7fff001fed8d = 0xb4;
    *(uint8_t*)0x7fff001fed8c = 0xc4;
    *(uint8_t*)0x7fff001fed8b = 0x66;
    *(uint8_t*)0x7fff001fed8a = 0x9e;
    *(uint8_t*)0x7fff001fed89 = 0x56;
    *(uint64_t*)0x7fff001fed88 = v4821;

    // 0x141cc61e8: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xae;
    *(uint8_t*)0x7fff001fed86 = 0x66;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xe8;
    *(uint8_t*)0x7fff001fed83 = 0xb3;
    *(uint8_t*)0x7fff001fed82 = 0xc1;
    *(uint8_t*)0x7fff001fed81 = 0xf1;
    *(uint64_t*)0x7fff001fed80 = v4901;

    // 0x141cc61f4: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x25;
    *(uint8_t*)0x7fff001feda6 = 0x4c;
    *(uint8_t*)0x7fff001feda5 = 0xec;
    *(uint8_t*)0x7fff001feda4 = 0xf3;
    *(uint8_t*)0x7fff001feda3 = 0xc7;
    *(uint8_t*)0x7fff001feda2 = 0xf6;
    *(uint8_t*)0x7fff001feda1 = 0x62;
    *(uint64_t*)0x7fff001feda0 = v4445;

    // 0x141cc6212: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4953;

    // 0x141cc6233: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4268;

    // 0x141cc6269: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xad;
    *(uint8_t*)0x7fff001fed96 = 0x95;
    *(uint8_t*)0x7fff001fed95 = 0x44;
    *(uint8_t*)0x7fff001fed94 = 0x6;
    *(uint8_t*)0x7fff001fed93 = 0x8;
    *(uint8_t*)0x7fff001fed92 = 0xc0;
    *(uint8_t*)0x7fff001fed91 = 0xe7;
    *(uint64_t*)0x7fff001fed90 = v5059;

    // 0x141cc627e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5083;

    // 0x141cc6391: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5407;

    // 0x141cc63dc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3ccacbb7aa9b4ca5;

    // 0x141cc641d: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x5e;
    *(uint8_t*)0x7fff001fed7e = 0xe9;
    *(uint8_t*)0x7fff001fed7d = 0x44;
    *(uint8_t*)0x7fff001fed7c = 0x57;
    *(uint8_t*)0x7fff001fed7b = 0xba;
    *(uint8_t*)0x7fff001fed7a = 0x8e;
    *(uint8_t*)0x7fff001fed79 = 0x61;
    *(uint64_t*)0x7fff001fed78 = v5572;

    // 0x141cc6451: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5514;

    // 0x141cc6468: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x2d;
    *(uint8_t*)0x7fff001fee1e = 0x9b;
    *(uint8_t*)0x7fff001fee1d = 0x50;
    *(uint8_t*)0x7fff001fee1c = 0x8a;
    *(uint8_t*)0x7fff001fee1b = 0x29;
    *(uint8_t*)0x7fff001fee1a = 0x86;
    *(uint8_t*)0x7fff001fee19 = 0x5f;
    *(uint64_t*)0x7fff001fee18 = v5677;

    // 0x141cc64a2: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cc64a5: adc r10d, 0
    *(bytes<0>*)<sym> = t219;

    // 0x141cc651a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5915;

    // 0x141cc6566: and edi, 0x59e518a
    *(bytes<0>*)<sym> = t220;

    // 0x141cc656e: cmp rcx, r8
    *(bytes<0>*)<sym> = t221;

    // 0x141cc6574: or ebx, edi
    *(bytes<0>*)<sym> = t222;

    // 0x141cc6576: cmp r8, rdx
    *(bytes<0>*)<sym> = t223;

    // 0x141cc6579: adc eax, 0
    *(bytes<0>*)<sym> = t224;

    // 0x141cc657c: sub eax, ebx
    *(bytes<0>*)<sym> = t225;

    // 0x141cc657e: add eax, 0xacf28c5
    *(bytes<0>*)<sym> = t226;

    // 0x141cc658d: mov ecx, ebx
    *(bytes<0>*)<sym> = t227;

    // 0x141cc65ca: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t228;
    *(uint8_t*)0x7fff001fede6 = t229;
    *(uint8_t*)0x7fff001fede5 = t230;
    *(uint8_t*)0x7fff001fede4 = t231;
    *(uint8_t*)0x7fff001fede3 = t232;
    *(uint8_t*)0x7fff001fede2 = t233;
    *(uint8_t*)0x7fff001fede1 = t234;
    *(uint64_t*)0x7fff001fede0 = v6223;

    // 0x141cc65fc: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5968;

    // 0x141cc6603: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6306;

    // 0x141cc6611: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t235;
    *(uint8_t*)0x7fff001fedee = t236;
    *(uint8_t*)0x7fff001feded = t237;
    *(uint8_t*)0x7fff001fedec = t238;
    *(uint8_t*)0x7fff001fedeb = t239;
    *(uint8_t*)0x7fff001fedea = t240;
    *(uint8_t*)0x7fff001fede9 = t241;
    *(uint64_t*)0x7fff001fede8 = v6330;

    // 0x141cc663b: or eax, ecx
    *(bytes<0>*)<sym> = t242;

    // 0x141cc663d: add r11d, ecx
    *(bytes<0>*)<sym> = t242;

    // 0x141cc6653: and esi, edx
    *(bytes<0>*)<sym> = t243;

    // 0x141cc6669: lea edi, [r8 + rcx]
    *(bytes<0>*)<sym> = t244;

    // 0x141cc666d: or r8d, ecx
    *(bytes<0>*)<sym> = t244;

    // 0x141cc6673: cmp eax, esi
    *(bytes<0>*)<sym> = t245;

    // 0x141cc667b: cmp r11d, esi
    *(bytes<0>*)<sym> = t245;

    // 0x141cc6681: add edi, r13d
    *(bytes<0>*)<sym> = t246;

    // 0x141cc6686: and esi, edx
    *(bytes<0>*)<sym> = t247;

    // 0x141cc6688: sub edi, r8d
    *(bytes<0>*)<sym> = t248;

    // 0x141cc668b: sub edi, eax
    *(bytes<0>*)<sym> = t249;

    // 0x141cc668d: and edx, edi
    *(bytes<0>*)<sym> = t250;

    // 0x141cc66a7: cmp r10d, esi
    *(bytes<0>*)<sym> = t251;

    // 0x141cc66ae: add ecx, r13d
    *(bytes<0>*)<sym> = t252;

    // 0x141cc66b1: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t253;

    // 0x141cc66c0: cmp edx, esi
    *(bytes<0>*)<sym> = t254;

    // 0x141cc66dd: mov qword ptr [rdx + rsi], r10
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6640;

    // 0x141cc66e1: add r8d, eax
    *(bytes<0>*)<sym> = t255;

    // 0x141cc66e4: neg r8d
    *(bytes<0>*)<sym> = t256;

    // 0x141cc66e7: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t257;

    // 0x141cc670d: movzx ecx, r9b
    *(bytes<0>*)<sym> = t258;
    *(bytes<0>*)<sym> = t259;

    // 0x141cc67bc: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = 0x2d;
    *(uint8_t*)0x7fff001fee46 = 0x9b;
    *(uint8_t*)0x7fff001fee45 = 0x50;
    *(uint8_t*)0x7fff001fee44 = 0x8a;
    *(uint8_t*)0x7fff001fee43 = 0x29;
    *(uint8_t*)0x7fff001fee42 = 0x86;
    *(uint8_t*)0x7fff001fee41 = 0x5f;
    *(uint64_t*)0x7fff001fee40 = v6922;

    // 0x141cc67bf: mov qword ptr [r10 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t260;
    *(uint8_t*)0x7fff001fee4e = t261;
    *(uint8_t*)0x7fff001fee4d = t262;
    *(uint8_t*)0x7fff001fee4c = t263;
    *(uint8_t*)0x7fff001fee4b = t264;
    *(uint8_t*)0x7fff001fee4a = t265;
    *(uint8_t*)0x7fff001fee49 = t266;
    *(uint64_t*)0x7fff001fee48 = v5970;

    // 0x141cc67c7: mov qword ptr [r10 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t267;
    *(uint8_t*)0x7fff001fee76 = t268;
    *(uint8_t*)0x7fff001fee75 = t269;
    *(uint8_t*)0x7fff001fee74 = t270;
    *(uint8_t*)0x7fff001fee73 = t271;
    *(uint8_t*)0x7fff001fee72 = t272;
    *(uint8_t*)0x7fff001fee71 = t273;
    *(uint64_t*)0x7fff001fee70 = v6946;

    // 0x141cc67cf: mov qword ptr [r10 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t274;
    *(uint8_t*)0x7fff001feece = t275;
    *(uint8_t*)0x7fff001feecd = t276;
    *(uint8_t*)0x7fff001feecc = t277;
    *(uint8_t*)0x7fff001feecb = t278;
    *(uint8_t*)0x7fff001feeca = t279;
    *(uint8_t*)0x7fff001feec9 = t280;
    *(uint64_t*)0x7fff001feec8 = v6959;

    // 0x141cc67d6: mov qword ptr [r10 + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6361;

    // 0x141cc67dd: mov qword ptr [r10 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v6880;

    // 0x141cc67e4: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v6834;

    // 0x141cc67eb: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t288;
    *(uint8_t*)0x7fff001fef9e = t289;
    *(uint8_t*)0x7fff001fef9d = t290;
    *(uint8_t*)0x7fff001fef9c = t291;
    *(uint8_t*)0x7fff001fef9b = t292;
    *(uint8_t*)0x7fff001fef9a = t293;
    *(uint8_t*)0x7fff001fef99 = t294;
    *(uint64_t*)0x7fff001fef98 = v6890;

    // 0x141cc6820: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t295;
    *(uint8_t*)0x7fff001fefb6 = t296;
    *(uint8_t*)0x7fff001fefb5 = t297;
    *(uint8_t*)0x7fff001fefb4 = t298;
    *(uint8_t*)0x7fff001fefb3 = t299;
    *(uint8_t*)0x7fff001fefb2 = t300;
    *(uint8_t*)0x7fff001fefb1 = t301;
    *(uint64_t*)0x7fff001fefb0 = v7071;

    // 0x141cc686d: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x80;
    *(uint8_t*)0x7fff001fefde = 0x1e;
    *(uint8_t*)0x7fff001fefdd = 0xf;
    *(uint8_t*)0x7fff001fefdc = 0xfc;
    *(uint8_t*)0x7fff001fefdb = 0xec;
    *(uint8_t*)0x7fff001fefda = 0x15;
    *(uint8_t*)0x7fff001fefd9 = 0x90;
    *(uint64_t*)0x7fff001fefd8 = v7148;

    // 0x141cc68c8: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x3d;
    *(uint8_t*)0x7fff001fefe6 = 0x35;
    *(uint8_t*)0x7fff001fefe5 = 0xcb;
    *(uint8_t*)0x7fff001fefe4 = 0x5f;
    *(uint8_t*)0x7fff001fefe3 = 0xe6;
    *(uint8_t*)0x7fff001fefe2 = 0xa9;
    *(uint8_t*)0x7fff001fefe1 = 0xda;
    *(uint64_t*)0x7fff001fefe0 = v7243;

    // 0x140408fe8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x8f;
    *(uint64_t*)0x7fff001fee38 = 0x140408fed;

    // 0x140408ff5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x8f;
    *(uint64_t*)0x7fff001feff8 = 0x140408ff9;

    // 0xb473ee7ac7c90103: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xbb;
```

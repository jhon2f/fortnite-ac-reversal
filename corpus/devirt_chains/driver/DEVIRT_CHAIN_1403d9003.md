# Devirtualized pseudocode — chain driver_1403d9003

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d9003` |
| seed | `0x880d2528dba3e4a5` |
| insns_emulated | `4000` |
| expected_insns | `1011` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25ca6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 991 |
| raw mem_writes | 7008 |
| stmts after lifting | 7999 |
| constant-only writes before fold | 7217 |
| constant-only writes after fold  | 7217 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 6567 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25ca8
```

## CSE common sub-expressions

```
    t1 = (v4882 ^ v4878)
    t2 = (v4884 * v4878)
    t3 = (v4895 >> 0x3c)
    t4 = (v4904 >> 0x20)
    t5 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
    t6 = (v4913 ^ v4891)
    t7 = (v4932 * v4878)
    t8 = (v4945 ^ v4943)
    t9 = (v4947 * v4943)
   t10 = (v4958 >> 0x3c)
   t11 = (v4967 >> 0x20)
   t12 = (v4969 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
   t13 = (v4976 ^ v4954)
   t14 = (v4983 * v4943)
   t15 = (v4939 ^ v4990)
   t16 = (v5003 ^ v5001)
   t17 = (v5005 * v5001)
   t18 = (v5016 >> 0x3c)
   t19 = (v5025 >> 0x20)
   t20 = (v5027 >> (zext<64>(extract<7:0>(v5018)) & 0x3f))
   t21 = (v5041 ^ v4994)
   t22 = (v5034 ^ v5012)
   t23 = (v5063 * v5001)
   t24 = (v5070 ^ v4990)
   t25 = (v5083 ^ v5081)
   t26 = (v5085 * v5081)
   t27 = (v5096 >> 0x3c)
   t28 = (v5105 >> 0x20)
   t29 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t30 = (v5121 ^ v5074)
   t31 = (v5114 ^ v5092)
   t32 = (v5143 * v5081)
   t33 = (v5150 ^ v4990)
   t34 = (v5161 ^ v5154)
   t35 = (v5230 | v5050)
   t36 = (v5232 | v5170)
   t37 = concat(0x0, ((v5251 == 1) ? 0x1 : 0x0))
   t38 = (v5259 ^ v5257)
   t39 = (v5261 * v5257)
   t40 = (v5272 >> 0x3c)
   t41 = (v5281 >> 0x20)
   t42 = (v5283 >> (zext<64>(extract<7:0>(v5274)) & 0x3f))
   t43 = (v5290 ^ v5268)
   t44 = (v5332 * v5257)
   t45 = (v5339 ^ v4990)
   t46 = (v5343 - v4924)
   t47 = (v5406 + v5358)
   t48 = (v6159 * v6073)
   t49 = (v6262 * v6264)
   t50 = (v6351 - v6358)
   t51 = (v6368 + v6360)
   t52 = (v6498 - v6510)
   t53 = (v6528 + v6518)
   t54 = (v6858 | v5123)
   t55 = (v6871 - v6873)
   t56 = (v6860 | v5043)
   t57 = concat(extract<63:8>(v6892), ((v6897 == 0) ? 0x1 : 0x0))
   t58 = concat(extract<63:8>(v6892), (((v6897 == 0) ? 0x1 : 0x0) | 0x1))
   t59 = concat(extract<63:8>(v6892), ((((v6897 == 0) ? 0x1 : 0x0) | 0x1) & 0x63))
   t60 = zext<?>(v6916)
   t61 = (v6919 * v6875)
   t62 = (v6926 + v6873)
   t63 = (v7549 * v3432)
   t64 = extract<63:56>(v2048)
   t65 = extract<55:48>(v2048)
   t66 = extract<47:40>(v2048)
   t67 = extract<39:32>(v2048)
   t68 = extract<31:24>(v2048)
   t69 = extract<23:16>(v2048)
   t70 = extract<15:8>(v2048)
   t71 = extract<63:56>(v2050)
   t72 = extract<55:48>(v2050)
   t73 = extract<47:40>(v2050)
   t74 = extract<39:32>(v2050)
   t75 = extract<31:24>(v2050)
   t76 = extract<23:16>(v2050)
   t77 = extract<15:8>(v2050)
   t78 = extract<63:56>(v2054)
   t79 = extract<55:48>(v2054)
   t80 = extract<47:40>(v2054)
   t81 = extract<39:32>(v2054)
   t82 = extract<31:24>(v2054)
   t83 = extract<23:16>(v2054)
   t84 = extract<15:8>(v2054)
   t85 = extract<63:56>(v2058)
   t86 = extract<55:48>(v2058)
   t87 = extract<47:40>(v2058)
   t88 = extract<39:32>(v2058)
   t89 = extract<31:24>(v2058)
   t90 = extract<23:16>(v2058)
   t91 = extract<15:8>(v2058)
   t92 = extract<63:56>(v2056)
   t93 = extract<55:48>(v2056)
   t94 = extract<47:40>(v2056)
   t95 = extract<39:32>(v2056)
   t96 = extract<31:24>(v2056)
   t97 = extract<23:16>(v2056)
   t98 = extract<15:8>(v2056)
   t99 = extract<63:56>(v2051)
  t100 = extract<55:48>(v2051)
  t101 = extract<47:40>(v2051)
  t102 = extract<39:32>(v2051)
  t103 = extract<31:24>(v2051)
  t104 = extract<23:16>(v2051)
  t105 = extract<15:8>(v2051)
  t106 = extract<63:56>(v2053)
  t107 = extract<55:48>(v2053)
  t108 = extract<47:40>(v2053)
  t109 = extract<39:32>(v2053)
  t110 = extract<31:24>(v2053)
  t111 = extract<23:16>(v2053)
  t112 = extract<15:8>(v2053)
  t113 = extract<63:56>(v2055)
  t114 = extract<55:48>(v2055)
  t115 = extract<47:40>(v2055)
  t116 = extract<39:32>(v2055)
  t117 = extract<31:24>(v2055)
  t118 = extract<23:16>(v2055)
  t119 = extract<15:8>(v2055)
  t120 = extract<63:56>(v2057)
  t121 = extract<55:48>(v2057)
  t122 = extract<47:40>(v2057)
  t123 = extract<39:32>(v2057)
  t124 = extract<31:24>(v2057)
  t125 = extract<23:16>(v2057)
  t126 = extract<15:8>(v2057)
  t127 = extract<63:56>(v2403)
  t128 = extract<55:48>(v2403)
  t129 = extract<47:40>(v2403)
  t130 = extract<39:32>(v2403)
  t131 = extract<31:24>(v2403)
  t132 = extract<23:16>(v2403)
  t133 = extract<15:8>(v2403)
  t134 = extract<63:56>(v2059)
  t135 = extract<55:48>(v2059)
  t136 = extract<47:40>(v2059)
  t137 = extract<39:32>(v2059)
  t138 = extract<31:24>(v2059)
  t139 = extract<23:16>(v2059)
  t140 = extract<15:8>(v2059)
  t141 = extract<63:56>(v2049)
  t142 = extract<55:48>(v2049)
  t143 = extract<47:40>(v2049)
  t144 = extract<39:32>(v2049)
  t145 = extract<31:24>(v2049)
  t146 = extract<23:16>(v2049)
  t147 = extract<15:8>(v2049)
  t148 = extract<63:56>(v3302)
  t149 = extract<55:48>(v3302)
  t150 = extract<47:40>(v3302)
  t151 = extract<39:32>(v3302)
  t152 = extract<31:24>(v3302)
  t153 = extract<23:16>(v3302)
  t154 = extract<15:8>(v3302)
  t155 = extract<63:56>(v3315)
  t156 = extract<55:48>(v3315)
  t157 = extract<47:40>(v3315)
  t158 = extract<39:32>(v3315)
  t159 = extract<31:24>(v3315)
  t160 = extract<23:16>(v3315)
  t161 = extract<15:8>(v3315)
  t162 = extract<63:56>(v3341)
  t163 = extract<55:48>(v3341)
  t164 = extract<47:40>(v3341)
  t165 = extract<39:32>(v3341)
  t166 = extract<31:24>(v3341)
  t167 = extract<23:16>(v3341)
  t168 = extract<15:8>(v3341)
  t169 = extract<63:56>(v3354)
  t170 = extract<55:48>(v3354)
  t171 = extract<47:40>(v3354)
  t172 = extract<39:32>(v3354)
  t173 = extract<31:24>(v3354)
  t174 = extract<23:16>(v3354)
  t175 = extract<15:8>(v3354)
  t176 = extract<63:56>(v3380)
  t177 = extract<55:48>(v3380)
  t178 = extract<47:40>(v3380)
  t179 = extract<39:32>(v3380)
  t180 = extract<31:24>(v3380)
  t181 = extract<23:16>(v3380)
  t182 = extract<15:8>(v3380)
  t183 = extract<63:56>(v3393)
  t184 = extract<55:48>(v3393)
  t185 = extract<47:40>(v3393)
  t186 = extract<39:32>(v3393)
  t187 = extract<31:24>(v3393)
  t188 = extract<23:16>(v3393)
  t189 = extract<15:8>(v3393)
  t190 = extract<63:56>(v3406)
  t191 = extract<55:48>(v3406)
  t192 = extract<47:40>(v3406)
  t193 = extract<39:32>(v3406)
  t194 = extract<31:24>(v3406)
  t195 = extract<23:16>(v3406)
  t196 = extract<15:8>(v3406)
  t197 = extract<63:56>(v3419)
  t198 = extract<55:48>(v3419)
  t199 = extract<47:40>(v3419)
  t200 = extract<39:32>(v3419)
  t201 = extract<31:24>(v3419)
  t202 = extract<23:16>(v3419)
  t203 = extract<15:8>(v3419)
  t204 = extract<63:56>(v3432)
  t205 = extract<55:48>(v3432)
  t206 = extract<47:40>(v3432)
  t207 = extract<39:32>(v3432)
  t208 = extract<31:24>(v3432)
  t209 = extract<23:16>(v3432)
  t210 = extract<15:8>(v3432)
  t211 = extract<63:56>(v5043)
  t212 = extract<55:48>(v5043)
  t213 = extract<47:40>(v5043)
  t214 = extract<39:32>(v5043)
  t215 = extract<31:24>(v5043)
  t216 = extract<23:16>(v5043)
  t217 = extract<15:8>(v5043)
  t218 = extract<63:56>(v5123)
  t219 = extract<55:48>(v5123)
  t220 = extract<47:40>(v5123)
  t221 = extract<39:32>(v5123)
  t222 = extract<31:24>(v5123)
  t223 = extract<23:16>(v5123)
  t224 = extract<15:8>(v5123)
  t225 = extract<63:56>(v5163)
  t226 = extract<55:48>(v5163)
  t227 = extract<47:40>(v5163)
  t228 = extract<39:32>(v5163)
  t229 = extract<31:24>(v5163)
  t230 = extract<23:16>(v5163)
  t231 = extract<15:8>(v5163)
  t232 = extract<63:56>(v6570)
  t233 = extract<55:48>(v6570)
  t234 = extract<47:40>(v6570)
  t235 = extract<39:32>(v6570)
  t236 = extract<31:24>(v6570)
  t237 = extract<23:16>(v6570)
  t238 = extract<15:8>(v6570)
  t239 = ((((v6897 == 0) ? 0x1 : 0x0) | 0x1) & 0x63)
  t240 = zext<?>(v6915)
  t241 = extract<63:56>(v6977)
  t242 = extract<55:48>(v6977)
  t243 = extract<47:40>(v6977)
  t244 = extract<39:32>(v6977)
  t245 = extract<31:24>(v6977)
  t246 = extract<23:16>(v6977)
  t247 = extract<15:8>(v6977)
  t248 = extract<63:56>(v7379)
  t249 = extract<55:48>(v7379)
  t250 = extract<47:40>(v7379)
  t251 = extract<39:32>(v7379)
  t252 = extract<31:24>(v7379)
  t253 = extract<23:16>(v7379)
  t254 = extract<15:8>(v7379)
  t255 = extract<63:56>(v6930)
  t256 = extract<55:48>(v6930)
  t257 = extract<47:40>(v6930)
  t258 = extract<39:32>(v6930)
  t259 = extract<31:24>(v6930)
  t260 = extract<23:16>(v6930)
  t261 = extract<15:8>(v6930)
  t262 = extract<63:56>(v7427)
  t263 = extract<55:48>(v7427)
  t264 = extract<47:40>(v7427)
  t265 = extract<39:32>(v7427)
  t266 = extract<31:24>(v7427)
  t267 = extract<23:16>(v7427)
  t268 = extract<15:8>(v7427)
  t269 = extract<63:56>(v7042)
  t270 = extract<55:48>(v7042)
  t271 = extract<47:40>(v7042)
  t272 = extract<39:32>(v7042)
  t273 = extract<31:24>(v7042)
  t274 = extract<23:16>(v7042)
  t275 = extract<15:8>(v7042)
  t276 = extract<63:56>(v7897)
  t277 = extract<55:48>(v7897)
  t278 = extract<47:40>(v7897)
  t279 = extract<39:32>(v7897)
  t280 = extract<31:24>(v7897)
  t281 = extract<23:16>(v7897)
  t282 = extract<15:8>(v7897)
  t283 = extract<63:56>(v7905)
  t284 = extract<55:48>(v7905)
  t285 = extract<47:40>(v7905)
  t286 = extract<39:32>(v7905)
  t287 = extract<31:24>(v7905)
  t288 = extract<23:16>(v7905)
  t289 = extract<15:8>(v7905)
  t290 = extract<63:56>(v7937)
  t291 = extract<55:48>(v7937)
  t292 = extract<47:40>(v7937)
  t293 = extract<39:32>(v7937)
  t294 = extract<31:24>(v7937)
  t295 = extract<23:16>(v7937)
  t296 = extract<15:8>(v7937)
  t297 = extract<63:56>(v7935)
  t298 = extract<55:48>(v7935)
  t299 = extract<47:40>(v7935)
  t300 = extract<39:32>(v7935)
  t301 = extract<31:24>(v7935)
  t302 = extract<23:16>(v7935)
  t303 = extract<15:8>(v7935)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016d892: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406c4f96: mov rbp, rsp
    rbp = v2783;

    // 0x1406c4fa0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1406c4fa8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1406c4fb4: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1406c4fd0: mov r11, r12
    r11 = v2673;

    // 0x1406c4fd3: mov rsi, rax
    rsi = v2805;

    // 0x1406c4fdc: mov r12, rsi
    r12 = v2837;

    // 0x1406c4ff9: mov rdi, rcx
    rdi = v2865;

    // 0x1406c4ffc: mov r8, rcx
    r8 = v2865;

    // 0x1406c4fff: xor rdi, rsi
    rdi = v2867;

    // 0x1406c5006: mov rcx, rdi
    rcx = v2880;

    // 0x1406c500d: mov rdx, rdi
    rdx = v2880;

    // 0x1406c5021: mov r14, r8
    r14 = v2871;

    // 0x1406c5024: xor r14, rbx
    r14 = v2909;

    // 0x1406c502b: mov rcx, r14
    rcx = v2920;

    // 0x1406c5032: mov r13, r14
    r13 = v2920;

    // 0x1406c5068: mov rdi, r8
    rdi = v2871;

    // 0x1406c506b: xor rdi, rdx
    rdi = v2987;

    // 0x1406c5072: mov rcx, rdi
    rcx = v3009;

    // 0x1406c5079: mov rbx, rdi
    rbx = v3009;

    // 0x1406c50a0: or rcx, rsi
    rcx = v2980;

    // 0x1406c50b7: mov rdi, r8
    rdi = v2871;

    // 0x1406c50ba: xor rdi, rsi
    rdi = v3103;

    // 0x1406c50c1: mov rcx, rdi
    rcx = v3114;

    // 0x1406c50c8: mov rbx, rdi
    rbx = v3114;

    // 0x1406c50f7: imul r9, rcx
    r9 = v2857;

    // 0x1406c50fb: mov rbx, rcx
    rbx = v3185;

    // 0x1406c5146: mov rcx, r8
    rcx = v3252;

    // 0x1406c5150: mov r13, r10
    r13 = v2831;

    // 0x1406c515e: mov r9, qword ptr [r11]
    r9 = v2710;

    // 0x1406c5168: mov r9, qword ptr [r11 + 8]
    r9 = v2048;

    // 0x1406c5173: mov r9, qword ptr [r11 + 0x30]
    r9 = v2050;

    // 0x1406c5186: mov r9, qword ptr [r11 + 0x50]
    r9 = v2054;

    // 0x1406c518e: mov r9, qword ptr [r11 + 0x88]
    r9 = v2058;

    // 0x1406c519c: mov r9, qword ptr [r11 + 0xc0]
    r9 = v2390;

    // 0x1406c51aa: mov r10, qword ptr [r11 + 0xe8]
    r10 = v2051;

    // 0x1406c51b8: mov r10, qword ptr [r11 + 0x100]
    r10 = v2055;

    // 0x1406c51c6: mov r10, qword ptr [r11 + 0x120]
    r10 = v2057;

    // 0x1406c51d4: mov r10, qword ptr [r11 + 0x158]
    r10 = v2059;

    // 0x1406c51e2: mov r14, qword ptr [r11 + 0x170]
    r14 = v2049;

    // 0x1406c51f0: mov r10, qword ptr [r11 + 0x198]
    r10 = v2729;

    // 0x1406c5202: mov rcx, r9
    rcx = v3367;

    // 0x1406c5225: imul rdi, rbx
    rdi = v3498;

    // 0x1406c5229: mov rdx, r8
    rdx = v3252;

    // 0x1406c5232: mov r11, r13
    r11 = v3272;

    // 0x1406c526b: mov r13, r12
    r13 = v2853;

    // 0x1406c527e: mov r12, rbx
    r12 = v3196;

    // 0x1406c5281: imul rcx, rbx
    rcx = v3566;

    // 0x1406c5285: mov r9, r8
    r9 = v3252;

    // 0x1406c528e: mov r10, rsi
    r10 = v3229;

    // 0x1406c5295: imul rdx, rbx
    rdx = v3595;

    // 0x1406c52a0: mov rbx, r8
    rbx = v3252;

    // 0x1406c52b2: add rdi, rbx
    rdi = v3673;

    // 0x1406c5309: sub rcx, rbx
    rcx = v3784;

    // 0x1406c5364: mov r13, rsi
    r13 = v3814;

    // 0x1406c5367: xor r13, r9
    r13 = v3884;

    // 0x1406c536e: mov rcx, r13
    rcx = v3895;

    // 0x1406c5375: mov r11, r13
    r11 = v3895;

    // 0x1406c539d: mov r9, rsi
    r9 = v3814;

    // 0x1406c53a0: xor r9, rax
    r9 = v3945;

    // 0x1406c53a7: mov rcx, r9
    rcx = v3956;

    // 0x1406c53ae: mov r13, r9
    r13 = v3956;

    // 0x1406c53bf: imul rbx, r12
    rbx = v3835;

    // 0x1406c53d4: add rax, r8
    rax = v4002;

    // 0x1406c5401: mov rax, rsi
    rax = v3814;

    // 0x1406c5408: xor rax, r9
    rax = v4077;

    // 0x1406c540f: mov rcx, rax
    rcx = v4099;

    // 0x1406c5416: mov r13, rax
    r13 = v4099;

    // 0x1406c5446: or rax, rdx
    rax = v4057;

    // 0x1406c5457: xor rsi, rax
    rsi = v4191;

    // 0x1406c545e: mov rcx, rsi
    rcx = v4200;

    // 0x1406c5465: mov r13, rsi
    r13 = v4200;

    // 0x1406c54a8: sub r14, r8
    r14 = v4307;

    // 0x1406c54b8: imul rdi, rax
    rdi = v3926;

    // 0x1406c54bf: mov rsi, rcx
    rsi = v4337;

    // 0x1406c54dc: mov r13, r15
    r13 = v2820;

    // 0x1406c5503: mov r10, qword ptr [rbp - 0x18]
    r10 = v3730;

    // 0x1406c550b: add rdi, rdx
    rdi = v4395;

    // 0x1406c5518: mov r8, qword ptr [rbp - 0x98]
    r8 = v3743;

    // 0x1406c551f: mov r9, r8
    r9 = v4419;

    // 0x1406c5522: xor r9, rdx
    r9 = v4417;

    // 0x1406c5529: mov rcx, r9
    rcx = v4430;

    // 0x1406c5530: mov rax, r9
    rax = v4430;

    // 0x1406c5547: mov r14, r8
    r14 = v4419;

    // 0x1406c554a: xor r14, rbx
    r14 = v4466;

    // 0x1406c5551: mov rcx, r14
    rcx = v4477;

    // 0x1406c5558: mov r9, r14
    r9 = v4477;

    // 0x1406c557a: mov r14, r8
    r14 = v4419;

    // 0x1406c557d: xor r14, rdx
    r14 = v4528;

    // 0x1406c5584: mov rcx, r14
    rcx = v4539;

    // 0x1406c558b: mov r12, r14
    r12 = v4539;

    // 0x1406c5592: shr r12, cl
    r12 = v4554;

    // 0x1406c55c3: mov r14, r8
    r14 = v4419;

    // 0x1406c55c6: xor r14, r9
    r14 = v4605;

    // 0x1406c55cd: mov rcx, r14
    rcx = v4616;

    // 0x1406c55d4: mov r12, r14
    r12 = v4616;

    // 0x1406c5611: mov r14, r8
    r14 = v4419;

    // 0x1406c5614: xor r14, rdx
    r14 = v4703;

    // 0x1406c561b: mov rcx, r14
    rcx = v4714;

    // 0x1406c5622: mov r12, r14
    r12 = v4714;

    // 0x1406c5654: mov r14, qword ptr [rbp - 0x50]
    r14 = v2871;

    // 0x1406c5658: xor r14, rax
    r14 = v4780;

    // 0x1406c565f: mov rcx, r14
    rcx = v4791;

    // 0x1406c5666: mov rdx, r14
    rdx = v4791;

    // 0x1406c5686: sub rdx, rbx
    rdx = v4849;

    // 0x1406c56a0: mov r12, qword ptr [rbp - 0x28]
    r12 = v3341;

    // 0x1406c56a4: mov r9, r12
    r9 = v4880;

    // 0x1406c56a7: xor r9, rdx
    r9 = t1;

    // 0x1406c56aa: imul r9, rdx
    r9 = t2;

    // 0x1406c56ae: mov rcx, r9
    rcx = v4891;

    // 0x1406c56b1: shr rcx, 0x3c
    rcx = t3;

    // 0x1406c56b5: mov r8, r9
    r8 = v4891;

    // 0x1406c56b8: shr r8, 0x20
    r8 = t4;

    // 0x1406c56bc: shr r8, cl
    r8 = t5;

    // 0x1406c56bf: imul rsi, qword ptr [rbp - 0x90]
    rsi = v4870;

    // 0x1406c56c7: add rsi, rbx
    rsi = v4920;

    // 0x1406c56ca: xor r8, r9
    r8 = t6;

    // 0x1406c56cd: imul r8, rdx
    r8 = t7;

    // 0x1406c56db: mov r9, r12
    r9 = v4880;

    // 0x1406c56de: xor r9, rdx
    r9 = t8;

    // 0x1406c56e1: imul r9, rdx
    r9 = t9;

    // 0x1406c56e5: mov rcx, r9
    rcx = v4954;

    // 0x1406c56e8: shr rcx, 0x3c
    rcx = t10;

    // 0x1406c56ec: mov r10, r9
    r10 = v4954;

    // 0x1406c56ef: shr r10, 0x20
    r10 = t11;

    // 0x1406c56f3: shr r10, cl
    r10 = t12;

    // 0x1406c56f6: xor r10, r9
    r10 = t13;

    // 0x1406c56f9: imul r10, rdx
    r10 = t14;

    // 0x1406c56fd: xor r8, r10
    r8 = t15;

    // 0x1406c570a: mov rbx, r12
    rbx = v4880;

    // 0x1406c570d: xor rbx, r9
    rbx = t16;

    // 0x1406c5710: imul rbx, r9
    rbx = t17;

    // 0x1406c5714: mov rcx, rbx
    rcx = v5012;

    // 0x1406c5717: shr rcx, 0x3c
    rcx = t18;

    // 0x1406c571b: mov rdx, rbx
    rdx = v5012;

    // 0x1406c571e: shr rdx, 0x20
    rdx = t19;

    // 0x1406c5722: shr rdx, cl
    rdx = t20;

    // 0x1406c572f: xor rcx, r8
    rcx = t21;

    // 0x1406c5732: mov r15, rcx
    r15 = v5043;

    // 0x1406c5739: xor rdx, rbx
    rdx = t22;

    // 0x1406c573c: imul rdx, r9
    rdx = t23;

    // 0x1406c5740: xor rdx, r10
    rdx = t24;

    // 0x1406c574d: mov r9, r12
    r9 = v4880;

    // 0x1406c5750: xor r9, r8
    r9 = t25;

    // 0x1406c5753: imul r9, r8
    r9 = t26;

    // 0x1406c5757: mov rcx, r9
    rcx = v5092;

    // 0x1406c575a: shr rcx, 0x3c
    rcx = t27;

    // 0x1406c575e: mov rbx, r9
    rbx = v5092;

    // 0x1406c5761: shr rbx, 0x20
    rbx = t28;

    // 0x1406c5765: shr rbx, cl
    rbx = t29;

    // 0x1406c5772: xor rcx, rdx
    rcx = t30;

    // 0x1406c5775: mov rdx, rcx
    rdx = v5123;

    // 0x1406c577f: xor rbx, r9
    rbx = t31;

    // 0x1406c5782: imul rbx, r8
    rbx = t32;

    // 0x1406c5786: xor rbx, r10
    rbx = t33;

    // 0x1406c5793: xor rcx, rbx
    rcx = t34;

    // 0x1406c5796: mov r9, rcx
    r9 = v5163;

    // 0x1406c57a7: mov rax, qword ptr [rbp - 0x10]
    rax = v3229;

    // 0x1406c57c5: mov rcx, rdx
    rcx = v5130;

    // 0x1406c57c8: or rcx, r15
    rcx = t35;

    // 0x1406c57cd: or rcx, r9
    rcx = t36;

    // 0x1406c57d0: sete dl
    rdx = t37;

    // 0x1406c57d3: mov r15, rdx
    r15 = v5253;

    // 0x1406c57e0: mov rbx, r12
    rbx = v4880;

    // 0x1406c57e3: xor rbx, rdx
    rbx = t38;

    // 0x1406c57e6: imul rbx, rdx
    rbx = t39;

    // 0x1406c57ea: mov rcx, rbx
    rcx = v5268;

    // 0x1406c57ed: shr rcx, 0x3c
    rcx = t40;

    // 0x1406c57f1: mov r9, rbx
    r9 = v5268;

    // 0x1406c57f4: shr r9, 0x20
    r9 = t41;

    // 0x1406c57f8: shr r9, cl
    r9 = t42;

    // 0x1406c57fb: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4022;

    // 0x1406c57ff: mov r8, qword ptr [rbp - 0x60]
    r8 = v4672;

    // 0x1406c580a: mov rax, r15
    rax = v5312;

    // 0x1406c5811: xor r9, rbx
    r9 = t43;

    // 0x1406c5814: imul r9, rdx
    r9 = t44;

    // 0x1406c5818: xor r9, r10
    r9 = t45;

    // 0x1406c581b: sub r9, rsi
    r9 = t46;

    // 0x1406c581e: sub r9, r14
    r9 = v5350;

    // 0x1406c582b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3814;

    // 0x1406c582f: xor rbx, rdi
    rbx = v5366;

    // 0x1406c5836: mov rcx, rbx
    rcx = v5377;

    // 0x1406c583d: mov r15, rbx
    r15 = v5377;

    // 0x1406c5851: add r10, r9
    r10 = t47;

    // 0x1406c5860: lea rcx, [rax + rsi]
    rcx = v4924;

    // 0x1406c587f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3730;

    // 0x1406c5893: mov rcx, r15
    rcx = v5456;

    // 0x1406c5899: sub rcx, r14
    rcx = v5504;

    // 0x1406c589c: sub rcx, r10
    rcx = v5512;

    // 0x1406c589f: sub rcx, rax
    rcx = v5520;

    // 0x1406c58b9: mov r8, qword ptr [rbp - 0x48]
    r8 = v2807;

    // 0x1406c58bd: mov r12, r8
    r12 = v5548;

    // 0x1406c58c0: xor r12, r9
    r12 = v5546;

    // 0x1406c58c7: mov rcx, r12
    rcx = v5559;

    // 0x1406c58ce: mov r15, r12
    r15 = v5559;

    // 0x1406c58e2: mov r13, r8
    r13 = v5548;

    // 0x1406c58e5: xor r13, rdi
    r13 = v5588;

    // 0x1406c58ec: mov rcx, r13
    rcx = v5599;

    // 0x1406c58f3: mov rbx, r13
    rbx = v5599;

    // 0x1406c590b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4281;

    // 0x1406c593d: mov r15, r8
    r15 = v5548;

    // 0x1406c5940: xor r15, rdi
    r15 = v5707;

    // 0x1406c5947: mov rcx, r15
    rcx = v5718;

    // 0x1406c594e: mov r12, r15
    r12 = v5718;

    // 0x1406c5980: mov r12, r8
    r12 = v5548;

    // 0x1406c5983: xor r12, rdi
    r12 = v5784;

    // 0x1406c598a: mov rcx, r12
    rcx = v5795;

    // 0x1406c5991: mov r13, r12
    r13 = v5795;

    // 0x1406c59c0: mov r12, rcx
    r12 = v5863;

    // 0x1406c59cd: xor r8, rdi
    r8 = v5872;

    // 0x1406c59d4: mov rcx, r8
    rcx = v5881;

    // 0x1406c59db: mov r15, r8
    r15 = v5881;

    // 0x1406c59f2: sub r15, r14
    r15 = v5928;

    // 0x1406c59f5: sub r15, r10
    r15 = v5936;

    // 0x1406c59f8: sub r15, rax
    r15 = v5944;

    // 0x1406c59fb: sub r15, r11
    r15 = v5952;

    // 0x1406c5a12: add rsi, qword ptr [rbp - 0x10]
    rsi = v5978;

    // 0x1406c5a16: add rsi, rax
    rsi = v5986;

    // 0x1406c5a19: add rsi, r11
    rsi = v5994;

    // 0x1406c5a29: mov rax, rcx
    rax = v6012;

    // 0x1406c5a2c: mov r10, qword ptr [rbp - 0x20]
    r10 = v4365;

    // 0x1406c5a39: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3534;

    // 0x1406c5a44: add rax, rdi
    rax = v6020;

    // 0x1406c5a4b: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3302;

    // 0x1406c5a52: mov rax, rsi
    rax = v6073;

    // 0x1406c5a55: sub rax, rdx
    rax = v6075;

    // 0x1406c5a58: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5312;

    // 0x1406c5a5c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5198;

    // 0x1406c5a63: or rdi, r8
    rdi = v6087;

    // 0x1406c5a6d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3163;

    // 0x1406c5a71: or rcx, qword ptr [rbp - 0x88]
    rcx = v3083;

    // 0x1406c5a7c: mov rcx, r11
    rcx = v6123;

    // 0x1406c5a7f: or rcx, rdi
    rcx = v6089;

    // 0x1406c5a86: mov r9, rcx
    r9 = v6127;

    // 0x1406c5a8d: add rax, rdx
    rax = v6043;

    // 0x1406c5a9a: imul rcx, rsi
    rcx = t48;

    // 0x1406c5a9e: mov r15, qword ptr [rbp - 0x38]
    r15 = v3814;

    // 0x1406c5aa2: mov rdx, r15
    rdx = v6165;

    // 0x1406c5aa5: sub rdx, rax
    rdx = v6167;

    // 0x1406c5aa8: mov rdi, rdx
    rdi = v6169;

    // 0x1406c5aab: mov r13, qword ptr [rbp - 0x28]
    r13 = v5485;

    // 0x1406c5ab3: sub rcx, rax
    rcx = v6161;

    // 0x1406c5ab6: sub rcx, rdi
    rcx = v6185;

    // 0x1406c5ab9: sub rdx, rdi
    rdx = v6169;

    // 0x1406c5abc: add rdi, rax
    rdi = v6151;

    // 0x1406c5abf: mov rax, qword ptr [rbp - 0x58]
    rax = v5652;

    // 0x1406c5ac7: sub rdx, rcx
    rdx = v6201;

    // 0x1406c5aca: add rdi, rcx
    rdi = v6219;

    // 0x1406c5ad1: add rdi, rdx
    rdi = v6239;

    // 0x1406c5ae5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3315;

    // 0x1406c5ae9: imul rdx, rcx
    rdx = t49;

    // 0x1406c5aed: sub rcx, r15
    rcx = v6264;

    // 0x1406c5af4: mov r14, rax
    r14 = v6217;

    // 0x1406c5af7: mov r9, rax
    r9 = v6217;

    // 0x1406c5afa: or r14, r12
    r14 = v5870;

    // 0x1406c5afd: mov rbx, r14
    rbx = v6286;

    // 0x1406c5b00: or rbx, r13
    rbx = v6179;

    // 0x1406c5b03: sub rdx, r15
    rdx = v6266;

    // 0x1406c5b06: sub rdx, rcx
    rdx = v6302;

    // 0x1406c5b09: add rcx, r15
    rcx = v6165;

    // 0x1406c5b10: add rdx, rcx
    rdx = v6318;

    // 0x1406c5b24: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3354;

    // 0x1406c5b2b: sub rcx, r10
    rcx = t50;

    // 0x1406c5b38: add rax, rcx
    rax = t51;

    // 0x1406c5b45: mov rsi, r15
    rsi = v6165;

    // 0x1406c5b48: xor rsi, rdx
    rsi = v6378;

    // 0x1406c5b4f: mov rcx, rsi
    rcx = v6389;

    // 0x1406c5b56: mov rdi, rsi
    rdi = v6389;

    // 0x1406c5b71: mov rsi, r15
    rsi = v6165;

    // 0x1406c5b74: xor rsi, rdx
    rsi = v6429;

    // 0x1406c5b7b: mov rcx, rsi
    rcx = v6440;

    // 0x1406c5b7e: mov r15, rsi
    r15 = v6440;

    // 0x1406c5bb1: mov rcx, r13
    rcx = v6179;

    // 0x1406c5bb8: mov rsi, r10
    rsi = v6358;

    // 0x1406c5bbb: add rsi, rcx
    rsi = v6508;

    // 0x1406c5bbe: sub rdx, rsi
    rdx = t52;

    // 0x1406c5bc1: mov rdi, rsi
    rdi = v6510;

    // 0x1406c5bce: add rsi, rdx
    rsi = t53;

    // 0x1406c5bd1: sub rax, rcx
    rax = v6370;

    // 0x1406c5bd8: add rdi, rsi
    rdi = v6526;

    // 0x1406c5bdb: sub rax, rsi
    rax = v6538;

    // 0x1406c5be2: add rax, rdi
    rax = v6550;

    // 0x1406c5bf3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3534;

    // 0x1406c5c0f: or rcx, rdx
    rcx = v6634;

    // 0x1406c5c12: mov rax, r8
    rax = v6087;

    // 0x1406c5c15: or rax, r13
    rax = v6179;

    // 0x1406c5c18: or rax, qword ptr [rbp - 0x30]
    rax = v5312;

    // 0x1406c5c1c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3380;

    // 0x1406c5c23: sub rdx, rcx
    rdx = v6664;

    // 0x1406c5c26: or r11, rax
    r11 = v6657;

    // 0x1406c5c29: mov r13, r11
    r13 = v6674;

    // 0x1406c5c2c: or r13, r12
    r13 = v5870;

    // 0x1406c5c2f: mov r8, r9
    r8 = v6284;

    // 0x1406c5c32: or r13, r9
    r13 = v6284;

    // 0x1406c5c39: add r13, rcx
    r13 = v6641;

    // 0x1406c5c46: mov r9, qword ptr [rbp - 0x20]
    r9 = v4365;

    // 0x1406c5c57: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2807;

    // 0x1406c5c73: sub rsi, r11
    rsi = v6726;

    // 0x1406c5c7c: sub rdx, r11
    rdx = v6740;

    // 0x1406c5c7f: add r11, rcx
    r11 = v6715;

    // 0x1406c5c86: sub rdx, rsi
    rdx = v6776;

    // 0x1406c5c89: add r11, rsi
    r11 = v6784;

    // 0x1406c5c99: mov r8, r12
    r8 = v5870;

    // 0x1406c5ca4: add rcx, rdx
    rcx = v6814;

    // 0x1406c5cab: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5163;

    // 0x1406c5cb2: or rdx, qword ptr [rbp - 0xd0]
    rdx = t54;

    // 0x1406c5cbe: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3393;

    // 0x1406c5cc5: mov r9, qword ptr [rbp - 0x110]
    r9 = v3445;

    // 0x1406c5ccc: sub rdi, r9
    rdi = t55;

    // 0x1406c5cd6: or rdx, qword ptr [rbp - 0x68]
    rdx = t56;

    // 0x1406c5cda: setne dl
    rdx = t57;

    // 0x1406c5cdd: or dl, sil
    rdx = t58;

    // 0x1406c5ce0: and dl, cl
    rdx = t59;

    // 0x1406c5ce2: movzx r12d, dl
    r12 = t60;

    // 0x1406c5ce6: or r12, rbx
    r12 = v6917;

    // 0x1406c5ce9: imul r12, rdi
    r12 = t61;

    // 0x1406c5ced: add r12, r9
    r12 = t62;

    // 0x1406c5cf0: or rax, qword ptr [rbp - 0x90]
    rax = v3196;

    // 0x1406c5cf7: or rax, qword ptr [rbp - 0x50]
    rax = v6938;

    // 0x1406c5cfb: or rax, r14
    rax = v6945;

    // 0x1406c5cfe: mov rcx, rax
    rcx = v6952;

    // 0x1406c5d0b: imul rax, rcx
    rax = v6961;

    // 0x1406c5d1c: imul rcx, qword ptr [rbp - 0x120]
    rcx = v3406;

    // 0x1406c5d28: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4162;

    // 0x1406c5d2f: or rcx, qword ptr [rbp - 0xf8]
    rcx = v4064;

    // 0x1406c5d36: mov rax, qword ptr [rbp - 0x108]
    rax = v3700;

    // 0x1406c5d3d: or rax, r8
    rax = v7001;

    // 0x1406c5d40: or rax, qword ptr [rbp - 0xe0]
    rax = v7003;

    // 0x1406c5d47: or rax, rcx
    rax = v7010;

    // 0x1406c5d4a: mov rcx, rax
    rcx = v7017;

    // 0x1406c5d57: imul rax, rcx
    rax = v7026;

    // 0x1406c5d68: imul r15, qword ptr [rbp - 0x128]
    r15 = v3419;

    // 0x1406c5d70: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3432;

    // 0x1406c5d77: mov rax, qword ptr [rbp - 0x98]
    rax = v3743;

    // 0x1406c5d7e: sub r8, rax
    r8 = v7046;

    // 0x1406c5d86: add r8, rax
    r8 = v7048;

    // 0x1406c5d8e: mov r11, qword ptr [rbp - 0x130]
    r11 = v3328;

    // 0x1406c5db9: mov rax, r11
    rax = v7072;

    // 0x1406c5dc0: mov rdi, r11
    rdi = v7072;

    // 0x1406c5dfe: mov r10, r11
    r10 = v7072;

    // 0x1406c5e0d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4365;

    // 0x1406c5e36: mov rax, qword ptr [rbp - 0x138]
    rax = v2833;

    // 0x1406c5e3d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6054;

    // 0x1406c5e44: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6243;

    // 0x1406c5e4f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6330;

    // 0x1406c5e57: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6570;

    // 0x1406c5e69: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6839;

    // 0x1406c5e7b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6977;

    // 0x1406c5e8d: mov r12, rax
    r12 = v7338;

    // 0x1406c5eaf: mov rax, qword ptr [rbp - 0x20]
    rax = v7276;

    // 0x1406c5ec1: sub rsi, r8
    rsi = v7495;

    // 0x1406c5ed1: imul rax, qword ptr [rbp - 0xa0]
    rax = t63;

    // 0x1406c5ed9: mov rcx, rsi
    rcx = v7541;

    // 0x1406c5edc: mov r9, qword ptr [rbp - 0x28]
    r9 = v5485;

    // 0x1406c5ee4: sub rax, r8
    rax = v7551;

    // 0x1406c5ee7: add r8, rcx
    r8 = v7559;

    // 0x1406c5eea: sub rax, rcx
    rax = v7563;

    // 0x1406c5eed: sub rsi, rcx
    rsi = v7541;

    // 0x1406c5ef0: mov r10, qword ptr [rbp - 0x58]
    r10 = v5652;

    // 0x1406c5ef8: add r8, rax
    r8 = v7597;

    // 0x1406c5efb: sub rsi, rax
    rsi = v7587;

    // 0x1406c5efe: mov r11, qword ptr [rbp - 0x60]
    r11 = v5870;

    // 0x1406c5f06: add rsi, r8
    rsi = v7601;

    // 0x1406c5f34: add rcx, rax
    rcx = v7658;

    // 0x1406c5f49: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4820;

    // 0x1406c5f69: add rdx, rcx
    rdx = v7699;

    // 0x1406c5f6c: imul rdx, qword ptr [rbp - 0x90]
    rdx = v7701;

    // 0x1406c5f89: sub rcx, rsi
    rcx = v7713;

    // 0x1406c5f9e: sub rcx, r8
    rcx = v7735;

    // 0x1406c5fb2: sub rcx, r9
    rcx = v7751;

    // 0x1406c5fbc: add rax, qword ptr [rbp - 0xb0]
    rax = v3367;

    // 0x1406c5fc6: add rax, rsi
    rax = v7801;

    // 0x1406c5fc9: add rax, r8
    rax = v7809;

    // 0x1406c5fcc: add rax, r9
    rax = v7817;

    // 0x1406c5fcf: add rax, rcx
    rax = v7825;

    // 0x1406c5fea: pop rbp
    rbp = v2057;

    // 0x140424704: mov rsp, r12
    rsp = v7451;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7353;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7366;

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
    rsi = v7379;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6703;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7403;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6930;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7427;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7042;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7623;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7891;

    // 0x14014ff7b: mov rax, rcx
    rax = v7885;

    // 0x14014ff88: mov r10, rsi
    r10 = v8019;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8027;

    // 0x14014ff96: mov rcx, r10
    rcx = v8027;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7941;

    // 0x14014ffa3: xor rbx, r10
    rbx = v8049;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v8065;

    // 0x14014ffb1: or rax, r9
    rax = v7915;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v8114;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v8116;

    // 0x140150003: sub r9, rdx
    r9 = v8136;

    // 0x140150006: mov rdx, rax
    rdx = v8083;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t64;
    *(uint8_t*)0x7fff001fee4e = t65;
    *(uint8_t*)0x7fff001fee4d = t66;
    *(uint8_t*)0x7fff001fee4c = t67;
    *(uint8_t*)0x7fff001fee4b = t68;
    *(uint8_t*)0x7fff001fee4a = t69;
    *(uint8_t*)0x7fff001fee49 = t70;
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
    *(uint8_t*)0x7fff001fee77 = t71;
    *(uint8_t*)0x7fff001fee76 = t72;
    *(uint8_t*)0x7fff001fee75 = t73;
    *(uint8_t*)0x7fff001fee74 = t74;
    *(uint8_t*)0x7fff001fee73 = t75;
    *(uint8_t*)0x7fff001fee72 = t76;
    *(uint8_t*)0x7fff001fee71 = t77;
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
    *(uint8_t*)0x7fff001fee97 = t78;
    *(uint8_t*)0x7fff001fee96 = t79;
    *(uint8_t*)0x7fff001fee95 = t80;
    *(uint8_t*)0x7fff001fee94 = t81;
    *(uint8_t*)0x7fff001fee93 = t82;
    *(uint8_t*)0x7fff001fee92 = t83;
    *(uint8_t*)0x7fff001fee91 = t84;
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
    *(uint8_t*)0x7fff001feecf = t85;
    *(uint8_t*)0x7fff001feece = t86;
    *(uint8_t*)0x7fff001feecd = t87;
    *(uint8_t*)0x7fff001feecc = t88;
    *(uint8_t*)0x7fff001feecb = t89;
    *(uint8_t*)0x7fff001feeca = t90;
    *(uint8_t*)0x7fff001feec9 = t91;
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
    *(uint8_t*)0x7fff001fee27 = t92;
    *(uint8_t*)0x7fff001fee26 = t93;
    *(uint8_t*)0x7fff001fee25 = t94;
    *(uint8_t*)0x7fff001fee24 = t95;
    *(uint8_t*)0x7fff001fee23 = t96;
    *(uint8_t*)0x7fff001fee22 = t97;
    *(uint8_t*)0x7fff001fee21 = t98;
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
    *(uint8_t*)0x7fff001fef2f = t99;
    *(uint8_t*)0x7fff001fef2e = t100;
    *(uint8_t*)0x7fff001fef2d = t101;
    *(uint8_t*)0x7fff001fef2c = t102;
    *(uint8_t*)0x7fff001fef2b = t103;
    *(uint8_t*)0x7fff001fef2a = t104;
    *(uint8_t*)0x7fff001fef29 = t105;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t106;
    *(uint8_t*)0x7fff001fef3e = t107;
    *(uint8_t*)0x7fff001fef3d = t108;
    *(uint8_t*)0x7fff001fef3c = t109;
    *(uint8_t*)0x7fff001fef3b = t110;
    *(uint8_t*)0x7fff001fef3a = t111;
    *(uint8_t*)0x7fff001fef39 = t112;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t113;
    *(uint8_t*)0x7fff001fef46 = t114;
    *(uint8_t*)0x7fff001fef45 = t115;
    *(uint8_t*)0x7fff001fef44 = t116;
    *(uint8_t*)0x7fff001fef43 = t117;
    *(uint8_t*)0x7fff001fef42 = t118;
    *(uint8_t*)0x7fff001fef41 = t119;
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
    *(uint8_t*)0x7fff001fef67 = t120;
    *(uint8_t*)0x7fff001fef66 = t121;
    *(uint8_t*)0x7fff001fef65 = t122;
    *(uint8_t*)0x7fff001fef64 = t123;
    *(uint8_t*)0x7fff001fef63 = t124;
    *(uint8_t*)0x7fff001fef62 = t125;
    *(uint8_t*)0x7fff001fef61 = t126;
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
    *(uint8_t*)0x7fff001fef97 = t127;
    *(uint8_t*)0x7fff001fef96 = t128;
    *(uint8_t*)0x7fff001fef95 = t129;
    *(uint8_t*)0x7fff001fef94 = t130;
    *(uint8_t*)0x7fff001fef93 = t131;
    *(uint8_t*)0x7fff001fef92 = t132;
    *(uint8_t*)0x7fff001fef91 = t133;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t134;
    *(uint8_t*)0x7fff001fef9e = t135;
    *(uint8_t*)0x7fff001fef9d = t136;
    *(uint8_t*)0x7fff001fef9c = t137;
    *(uint8_t*)0x7fff001fef9b = t138;
    *(uint8_t*)0x7fff001fef9a = t139;
    *(uint8_t*)0x7fff001fef99 = t140;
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
    *(uint8_t*)0x7fff001fefb7 = t141;
    *(uint8_t*)0x7fff001fefb6 = t142;
    *(uint8_t*)0x7fff001fefb5 = t143;
    *(uint8_t*)0x7fff001fefb4 = t144;
    *(uint8_t*)0x7fff001fefb3 = t145;
    *(uint8_t*)0x7fff001fefb2 = t146;
    *(uint8_t*)0x7fff001fefb1 = t147;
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

    // 0x1403d901a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016d8a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016d8b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14016d8c6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1406c4f95: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406c4fb0: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1406c5064: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2871;

    // 0x1406c508d: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2967;

    // 0x1406c50a3: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3083;

    // 0x1406c50e9: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3163;

    // 0x1406c5108: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x979bc2f01576a18f;

    // 0x1406c510b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1406c511b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x979bc2f01576a190;

    // 0x1406c5157: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2833;

    // 0x1406c5161: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xf8;
    *(uint8_t*)0x7fff001fed8e = 0x7f;
    *(uint8_t*)0x7fff001fed8d = 0x45;
    *(uint8_t*)0x7fff001fed8c = 0x6f;
    *(uint8_t*)0x7fff001fed8b = 0x2d;
    *(uint8_t*)0x7fff001fed8a = 0x65;
    *(uint8_t*)0x7fff001fed89 = 0xaf;
    *(uint64_t*)0x7fff001fed88 = v3289;

    // 0x1406c516c: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t148;
    *(uint8_t*)0x7fff001fed5e = t149;
    *(uint8_t*)0x7fff001fed5d = t150;
    *(uint8_t*)0x7fff001fed5c = t151;
    *(uint8_t*)0x7fff001fed5b = t152;
    *(uint8_t*)0x7fff001fed5a = t153;
    *(uint8_t*)0x7fff001fed59 = t154;
    *(uint64_t*)0x7fff001fed58 = v3302;

    // 0x1406c5177: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t155;
    *(uint8_t*)0x7fff001fedb6 = t156;
    *(uint8_t*)0x7fff001fedb5 = t157;
    *(uint8_t*)0x7fff001fedb4 = t158;
    *(uint8_t*)0x7fff001fedb3 = t159;
    *(uint8_t*)0x7fff001fedb2 = t160;
    *(uint8_t*)0x7fff001fedb1 = t161;
    *(uint64_t*)0x7fff001fedb0 = v3315;

    // 0x1406c517f: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3328;

    // 0x1406c518a: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t162;
    *(uint8_t*)0x7fff001fee0e = t163;
    *(uint8_t*)0x7fff001fee0d = t164;
    *(uint8_t*)0x7fff001fee0c = t165;
    *(uint8_t*)0x7fff001fee0b = t166;
    *(uint8_t*)0x7fff001fee0a = t167;
    *(uint8_t*)0x7fff001fee09 = t168;
    *(uint64_t*)0x7fff001fee08 = v3341;

    // 0x1406c5195: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t169;
    *(uint8_t*)0x7fff001fed4e = t170;
    *(uint8_t*)0x7fff001fed4d = t171;
    *(uint8_t*)0x7fff001fed4c = t172;
    *(uint8_t*)0x7fff001fed4b = t173;
    *(uint8_t*)0x7fff001fed4a = t174;
    *(uint8_t*)0x7fff001fed49 = t175;
    *(uint64_t*)0x7fff001fed48 = v3354;

    // 0x1406c51a3: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3367;

    // 0x1406c51b1: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t176;
    *(uint8_t*)0x7fff001fed36 = t177;
    *(uint8_t*)0x7fff001fed35 = t178;
    *(uint8_t*)0x7fff001fed34 = t179;
    *(uint8_t*)0x7fff001fed33 = t180;
    *(uint8_t*)0x7fff001fed32 = t181;
    *(uint8_t*)0x7fff001fed31 = t182;
    *(uint64_t*)0x7fff001fed30 = v3380;

    // 0x1406c51bf: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t183;
    *(uint8_t*)0x7fff001fed1e = t184;
    *(uint8_t*)0x7fff001fed1d = t185;
    *(uint8_t*)0x7fff001fed1c = t186;
    *(uint8_t*)0x7fff001fed1b = t187;
    *(uint8_t*)0x7fff001fed1a = t188;
    *(uint8_t*)0x7fff001fed19 = t189;
    *(uint64_t*)0x7fff001fed18 = v3393;

    // 0x1406c51cd: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t190;
    *(uint8_t*)0x7fff001fed16 = t191;
    *(uint8_t*)0x7fff001fed15 = t192;
    *(uint8_t*)0x7fff001fed14 = t193;
    *(uint8_t*)0x7fff001fed13 = t194;
    *(uint8_t*)0x7fff001fed12 = t195;
    *(uint8_t*)0x7fff001fed11 = t196;
    *(uint64_t*)0x7fff001fed10 = v3406;

    // 0x1406c51db: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t197;
    *(uint8_t*)0x7fff001fed0e = t198;
    *(uint8_t*)0x7fff001fed0d = t199;
    *(uint8_t*)0x7fff001fed0c = t200;
    *(uint8_t*)0x7fff001fed0b = t201;
    *(uint8_t*)0x7fff001fed0a = t202;
    *(uint8_t*)0x7fff001fed09 = t203;
    *(uint64_t*)0x7fff001fed08 = v3419;

    // 0x1406c51e9: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t204;
    *(uint8_t*)0x7fff001fed96 = t205;
    *(uint8_t*)0x7fff001fed95 = t206;
    *(uint8_t*)0x7fff001fed94 = t207;
    *(uint8_t*)0x7fff001fed93 = t208;
    *(uint8_t*)0x7fff001fed92 = t209;
    *(uint8_t*)0x7fff001fed91 = t210;
    *(uint64_t*)0x7fff001fed90 = v3432;

    // 0x1406c51f7: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x2e;
    *(uint8_t*)0x7fff001fed26 = 0x25;
    *(uint8_t*)0x7fff001fed25 = 0x9c;
    *(uint8_t*)0x7fff001fed24 = 0x22;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0x71;
    *(uint8_t*)0x7fff001fed21 = 0x4f;
    *(uint64_t*)0x7fff001fed20 = v3445;

    // 0x1406c51fe: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001ff077 = 0xff;
    *(uint8_t*)0x7fff001ff076 = 0xff;
    *(uint8_t*)0x7fff001ff075 = 0xff;
    *(uint8_t*)0x7fff001ff074 = 0xff;
    *(uint8_t*)0x7fff001ff073 = 0xff;
    *(uint8_t*)0x7fff001ff072 = 0x67;
    *(uint8_t*)0x7fff001ff071 = 0x69;
    *(uint64_t*)0x7fff001ff070 = v3242;

    // 0x1406c523d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3534;

    // 0x1406c5299: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3196;

    // 0x1406c52aa: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3229;

    // 0x1406c52c2: cmp r15, r14
    *(bytes<0>*)<sym> = 0x6ed6f15918772981;

    // 0x1406c52c9: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3700;

    // 0x1406c52dc: cmp r15, r14
    *(bytes<0>*)<sym> = 0x6ed6f15918772982;

    // 0x1406c52e3: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3730;

    // 0x1406c52eb: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3743;

    // 0x1406c52ff: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v3583;

    // 0x1406c53d7: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4022;

    // 0x1406c53f0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4064;

    // 0x1406c5404: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3814;

    // 0x1406c543c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4162;

    // 0x1406c5485: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406c548b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4264;

    // 0x1406c549d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4281;

    // 0x1406c55f9: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4672;

    // 0x1406c5643: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe066892d8508edd1;

    // 0x1406c5673: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4820;

    // 0x1406c5735: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t211;
    *(uint8_t*)0x7fff001fedce = t212;
    *(uint8_t*)0x7fff001fedcd = t213;
    *(uint8_t*)0x7fff001fedcc = t214;
    *(uint8_t*)0x7fff001fedcb = t215;
    *(uint8_t*)0x7fff001fedca = t216;
    *(uint8_t*)0x7fff001fedc9 = t217;
    *(uint64_t*)0x7fff001fedc8 = v5043;

    // 0x1406c5778: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t218;
    *(uint8_t*)0x7fff001fed66 = t219;
    *(uint8_t*)0x7fff001fed65 = t220;
    *(uint8_t*)0x7fff001fed64 = t221;
    *(uint8_t*)0x7fff001fed63 = t222;
    *(uint8_t*)0x7fff001fed62 = t223;
    *(uint8_t*)0x7fff001fed61 = t224;
    *(uint64_t*)0x7fff001fed60 = v5123;

    // 0x1406c5799: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t225;
    *(uint8_t*)0x7fff001fed6e = t226;
    *(uint8_t*)0x7fff001fed6d = t227;
    *(uint8_t*)0x7fff001fed6c = t228;
    *(uint8_t*)0x7fff001fed6b = t229;
    *(uint8_t*)0x7fff001fed6a = t230;
    *(uint8_t*)0x7fff001fed69 = t231;
    *(uint64_t*)0x7fff001fed68 = v5163;

    // 0x1406c57a0: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4365;

    // 0x1406c57ad: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5198;

    // 0x1406c5803: mov qword ptr [r8 + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4409;

    // 0x1406c580d: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5312;

    // 0x1406c585c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5420;

    // 0x1406c587b: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xb6;
    *(uint8_t*)0x7fff001fedc6 = 0x4c;
    *(uint8_t*)0x7fff001fedc5 = 0x15;
    *(uint8_t*)0x7fff001fedc4 = 0x56;
    *(uint8_t*)0x7fff001fedc3 = 0x7b;
    *(uint8_t*)0x7fff001fedc2 = 0x81;
    *(uint8_t*)0x7fff001fedc1 = 0x46;
    *(uint64_t*)0x7fff001fedc0 = v5456;

    // 0x1406c588b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5485;

    // 0x1406c5911: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5652;

    // 0x1406c5929: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xff8e2be7819d33a5;

    // 0x1406c596f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x199237c7189d4923;

    // 0x1406c59af: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeec30ced624a55c7;

    // 0x1406c5a47: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xb5;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x6;
    *(uint8_t*)0x7fff001fee1c = 0xca;
    *(uint8_t*)0x7fff001fee1b = 0x37;
    *(uint8_t*)0x7fff001fee1a = 0xd;
    *(uint8_t*)0x7fff001fee19 = 0xac;
    *(uint64_t*)0x7fff001fee18 = v6054;

    // 0x1406c5a66: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6089;

    // 0x1406c5a89: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6127;

    // 0x1406c5ad4: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6243;

    // 0x1406c5b13: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6330;

    // 0x1406c5be5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t232;
    *(uint8_t*)0x7fff001fedfe = t233;
    *(uint8_t*)0x7fff001fedfd = t234;
    *(uint8_t*)0x7fff001fedfc = t235;
    *(uint8_t*)0x7fff001fedfb = t236;
    *(uint8_t*)0x7fff001fedfa = t237;
    *(uint8_t*)0x7fff001fedf9 = t238;
    *(uint64_t*)0x7fff001fedf8 = v6570;

    // 0x1406c5c9c: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5870;

    // 0x1406c5ca7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v6839;

    // 0x1406c5ce2: movzx r12d, dl
    *(bytes<0>*)<sym> = t239;
    *(bytes<0>*)<sym> = t240;

    // 0x1406c5d24: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t241;
    *(uint8_t*)0x7fff001fedf6 = t242;
    *(uint8_t*)0x7fff001fedf5 = t243;
    *(uint8_t*)0x7fff001fedf4 = t244;
    *(uint8_t*)0x7fff001fedf3 = t245;
    *(uint8_t*)0x7fff001fedf2 = t246;
    *(uint8_t*)0x7fff001fedf1 = t247;
    *(uint64_t*)0x7fff001fedf0 = v6977;

    // 0x1406c5dcf: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x400;

    // 0x1406c5dd7: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406c5e17: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x48;
    *(uint8_t*)0x7fff001fee16 = 0x1b;
    *(uint8_t*)0x7fff001fee15 = 0xa8;
    *(uint8_t*)0x7fff001fee14 = 0x6b;
    *(uint8_t*)0x7fff001fee13 = 0xcb;
    *(uint8_t*)0x7fff001fee12 = 0x17;
    *(uint8_t*)0x7fff001fee11 = 0x5;
    *(uint64_t*)0x7fff001fee10 = v7276;

    // 0x1406c5e1b: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1406c5e2b: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x60000;

    // 0x1406c5e33: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xfff40000;

    // 0x1406c5e41: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = 0xb5;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x6;
    *(uint8_t*)0x7fff001fee44 = 0xca;
    *(uint8_t*)0x7fff001fee43 = 0x37;
    *(uint8_t*)0x7fff001fee42 = 0xd;
    *(uint8_t*)0x7fff001fee41 = 0xac;
    *(uint64_t*)0x7fff001fee40 = v7340;

    // 0x1406c5e4b: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7353;

    // 0x1406c5e53: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7366;

    // 0x1406c5e5b: mov qword ptr [rax + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
    *(uint64_t*)0x7fff001feec8 = v7379;

    // 0x1406c5e62: mov qword ptr [rax + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6703;

    // 0x1406c5e6d: mov qword ptr [rax + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7403;

    // 0x1406c5e74: mov qword ptr [rax + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t255;
    *(uint8_t*)0x7fff001fef46 = t256;
    *(uint8_t*)0x7fff001fef45 = t257;
    *(uint8_t*)0x7fff001fef44 = t258;
    *(uint8_t*)0x7fff001fef43 = t259;
    *(uint8_t*)0x7fff001fef42 = t260;
    *(uint8_t*)0x7fff001fef41 = t261;
    *(uint64_t*)0x7fff001fef40 = v6930;

    // 0x1406c5e7f: mov qword ptr [rax + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t262;
    *(uint8_t*)0x7fff001fef66 = t263;
    *(uint8_t*)0x7fff001fef65 = t264;
    *(uint8_t*)0x7fff001fef64 = t265;
    *(uint8_t*)0x7fff001fef63 = t266;
    *(uint8_t*)0x7fff001fef62 = t267;
    *(uint8_t*)0x7fff001fef61 = t268;
    *(uint64_t*)0x7fff001fef60 = v7427;

    // 0x1406c5e86: mov qword ptr [rax + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t269;
    *(uint8_t*)0x7fff001fef9e = t270;
    *(uint8_t*)0x7fff001fef9d = t271;
    *(uint8_t*)0x7fff001fef9c = t272;
    *(uint8_t*)0x7fff001fef9b = t273;
    *(uint8_t*)0x7fff001fef9a = t274;
    *(uint8_t*)0x7fff001fef99 = t275;
    *(uint64_t*)0x7fff001fef98 = v7042;

    // 0x1406c5f09: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7623;

    // 0x1406c5f37: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7666;

    // 0x140424707: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x14042470c;

    // 0x140424714: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x140424718;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t276;
    *(uint8_t*)0x7fff001feff6 = t277;
    *(uint8_t*)0x7fff001feff5 = t278;
    *(uint8_t*)0x7fff001feff4 = t279;
    *(uint8_t*)0x7fff001feff3 = t280;
    *(uint8_t*)0x7fff001feff2 = t281;
    *(uint8_t*)0x7fff001feff1 = t282;
    *(uint64_t*)0x7fff001feff0 = v7897;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t283;
    *(uint8_t*)0x7fff001fefee = t284;
    *(uint8_t*)0x7fff001fefed = t285;
    *(uint8_t*)0x7fff001fefec = t286;
    *(uint8_t*)0x7fff001fefeb = t287;
    *(uint8_t*)0x7fff001fefea = t288;
    *(uint8_t*)0x7fff001fefe9 = t289;
    *(uint64_t*)0x7fff001fefe8 = v7905;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t290;
    *(uint8_t*)0x7fff001fefe6 = t291;
    *(uint8_t*)0x7fff001fefe5 = t292;
    *(uint8_t*)0x7fff001fefe4 = t293;
    *(uint8_t*)0x7fff001fefe3 = t294;
    *(uint8_t*)0x7fff001fefe2 = t295;
    *(uint8_t*)0x7fff001fefe1 = t296;
    *(uint64_t*)0x7fff001fefe0 = v7937;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t297;
    *(uint8_t*)0x7fff001fefde = t298;
    *(uint8_t*)0x7fff001fefdd = t299;
    *(uint8_t*)0x7fff001fefdc = t300;
    *(uint8_t*)0x7fff001fefdb = t301;
    *(uint8_t*)0x7fff001fefda = t302;
    *(uint8_t*)0x7fff001fefd9 = t303;
    *(uint64_t*)0x7fff001fefd8 = v7935;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25ca6: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

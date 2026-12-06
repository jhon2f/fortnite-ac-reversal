# Devirtualized pseudocode — chain driver_1403ac622

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ac622` |
| seed | `0x1adf026201b2ea2d` |
| insns_emulated | `3368` |
| expected_insns | `934` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcdc2228cdd300cb2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 899 |
| raw mem_writes | 5836 |
| stmts after lifting | 2129 |
| constant-only writes before fold | 1443 |
| constant-only writes after fold  | 1443 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 787 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.94 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xba7583c8601ed650
   rdx = 0xcdc2228cdd2ffa60
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xcdc2228cdd300cb4
```

## CSE common sub-expressions

```
    t1 = (v2848 - v2907)
    t2 = (v2909 + v2900)
    t3 = (v2925 + v2917)
    t4 = (v3231 * v3244)
    t5 = (v5720 + v5722)
    t6 = (v5780 + v5782)
    t7 = (v5784 + v5773)
    t8 = (v5802 + v5782)
    t9 = (v5804 + v5814)
   t10 = zext<?>(v5903)
   t11 = (v5800 >> 0x20)
   t12 = zext<?>(v5932)
   t13 = zext<?>(v5958)
   t14 = zext<?>(v5967)
   t15 = zext<?>(v5989)
   t16 = zext<?>(v5998)
   t17 = zext<?>(v6025)
   t18 = zext<?>(v6028)
   t19 = (v5821 >> 0x20)
   t20 = zext<?>(v6065)
   t21 = zext<?>(v6081)
   t22 = zext<?>(v6101)
   t23 = zext<?>(v6110)
   t24 = zext<?>(v6141)
   t25 = zext<?>(v6150)
   t26 = (v6321 * v6323)
   t27 = (v6331 * v6323)
   t28 = (v6325 + v5765)
   t29 = (v6338 - v5765)
   t30 = (v6358 - v5765)
   t31 = (v6342 + v6368)
   t32 = (v6360 - v6368)
   t33 = (v6350 - v6368)
   t34 = (v6372 + v6398)
   t35 = (v6388 - v6398)
   t36 = (v6618 - v6616)
   t37 = zext<?>(v6653)
   t38 = zext<?>(v6662)
   t39 = zext<?>(v6671)
   t40 = zext<?>(v6728)
   t41 = zext<?>(v6751)
   t42 = zext<?>(v6760)
   t43 = zext<?>(v6769)
   t44 = zext<?>(v6818)
   t45 = (v7446 * v7444)
   t46 = (v7452 >> 0x20)
   t47 = (v7461 >> 0x3c)
   t48 = (v7454 >> (zext<64>(extract<7:0>(v7463)) & 0x3f))
   t49 = (v7470 ^ v7448)
   t50 = (v7477 * v7444)
   t51 = (v7484 ^ v7442)
   t52 = concat(extract<63:8>(v7382), 0x0)
   t53 = (v7499 * v7488)
   t54 = (v7505 ^ v7442)
   t55 = (v7507 ^ v7501)
   t56 = (v7521 * v7488)
   t57 = (v7527 - v7523)
   t58 = extract<63:56>(v2048)
   t59 = extract<55:48>(v2048)
   t60 = extract<47:40>(v2048)
   t61 = extract<39:32>(v2048)
   t62 = extract<31:24>(v2048)
   t63 = extract<23:16>(v2048)
   t64 = extract<15:8>(v2048)
   t65 = extract<63:56>(v2050)
   t66 = extract<55:48>(v2050)
   t67 = extract<47:40>(v2050)
   t68 = extract<39:32>(v2050)
   t69 = extract<31:24>(v2050)
   t70 = extract<23:16>(v2050)
   t71 = extract<15:8>(v2050)
   t72 = extract<63:56>(v2054)
   t73 = extract<55:48>(v2054)
   t74 = extract<47:40>(v2054)
   t75 = extract<39:32>(v2054)
   t76 = extract<31:24>(v2054)
   t77 = extract<23:16>(v2054)
   t78 = extract<15:8>(v2054)
   t79 = extract<63:56>(v2058)
   t80 = extract<55:48>(v2058)
   t81 = extract<47:40>(v2058)
   t82 = extract<39:32>(v2058)
   t83 = extract<31:24>(v2058)
   t84 = extract<23:16>(v2058)
   t85 = extract<15:8>(v2058)
   t86 = extract<63:56>(v2056)
   t87 = extract<55:48>(v2056)
   t88 = extract<47:40>(v2056)
   t89 = extract<39:32>(v2056)
   t90 = extract<31:24>(v2056)
   t91 = extract<23:16>(v2056)
   t92 = extract<15:8>(v2056)
   t93 = extract<63:56>(v2051)
   t94 = extract<55:48>(v2051)
   t95 = extract<47:40>(v2051)
   t96 = extract<39:32>(v2051)
   t97 = extract<31:24>(v2051)
   t98 = extract<23:16>(v2051)
   t99 = extract<15:8>(v2051)
  t100 = extract<63:56>(v2053)
  t101 = extract<55:48>(v2053)
  t102 = extract<47:40>(v2053)
  t103 = extract<39:32>(v2053)
  t104 = extract<31:24>(v2053)
  t105 = extract<23:16>(v2053)
  t106 = extract<15:8>(v2053)
  t107 = extract<63:56>(v2055)
  t108 = extract<55:48>(v2055)
  t109 = extract<47:40>(v2055)
  t110 = extract<39:32>(v2055)
  t111 = extract<31:24>(v2055)
  t112 = extract<23:16>(v2055)
  t113 = extract<15:8>(v2055)
  t114 = extract<63:56>(v2057)
  t115 = extract<55:48>(v2057)
  t116 = extract<47:40>(v2057)
  t117 = extract<39:32>(v2057)
  t118 = extract<31:24>(v2057)
  t119 = extract<23:16>(v2057)
  t120 = extract<15:8>(v2057)
  t121 = extract<63:56>(v2403)
  t122 = extract<55:48>(v2403)
  t123 = extract<47:40>(v2403)
  t124 = extract<39:32>(v2403)
  t125 = extract<31:24>(v2403)
  t126 = extract<23:16>(v2403)
  t127 = extract<15:8>(v2403)
  t128 = extract<63:56>(v2059)
  t129 = extract<55:48>(v2059)
  t130 = extract<47:40>(v2059)
  t131 = extract<39:32>(v2059)
  t132 = extract<31:24>(v2059)
  t133 = extract<23:16>(v2059)
  t134 = extract<15:8>(v2059)
  t135 = extract<63:56>(v2049)
  t136 = extract<55:48>(v2049)
  t137 = extract<47:40>(v2049)
  t138 = extract<39:32>(v2049)
  t139 = extract<31:24>(v2049)
  t140 = extract<23:16>(v2049)
  t141 = extract<15:8>(v2049)
  t142 = extract<63:56>(v2848)
  t143 = extract<55:48>(v2848)
  t144 = extract<47:40>(v2848)
  t145 = extract<39:32>(v2848)
  t146 = extract<31:24>(v2848)
  t147 = extract<23:16>(v2848)
  t148 = extract<15:8>(v2848)
  t149 = extract<63:56>(v3231)
  t150 = extract<55:48>(v3231)
  t151 = extract<47:40>(v3231)
  t152 = extract<39:32>(v3231)
  t153 = extract<31:24>(v3231)
  t154 = extract<23:16>(v3231)
  t155 = extract<15:8>(v3231)
  t156 = extract<63:56>(v3246)
  t157 = extract<55:48>(v3246)
  t158 = extract<47:40>(v3246)
  t159 = extract<39:32>(v3246)
  t160 = extract<31:24>(v3246)
  t161 = extract<23:16>(v3246)
  t162 = extract<15:8>(v3246)
  t163 = extract<63:56>(v3278)
  t164 = extract<55:48>(v3278)
  t165 = extract<47:40>(v3278)
  t166 = extract<39:32>(v3278)
  t167 = extract<31:24>(v3278)
  t168 = extract<23:16>(v3278)
  t169 = extract<15:8>(v3278)
  t170 = extract<63:56>(v3304)
  t171 = extract<55:48>(v3304)
  t172 = extract<47:40>(v3304)
  t173 = extract<39:32>(v3304)
  t174 = extract<31:24>(v3304)
  t175 = extract<23:16>(v3304)
  t176 = extract<15:8>(v3304)
  t177 = extract<63:56>(v3317)
  t178 = extract<55:48>(v3317)
  t179 = extract<47:40>(v3317)
  t180 = extract<39:32>(v3317)
  t181 = extract<31:24>(v3317)
  t182 = extract<23:16>(v3317)
  t183 = extract<15:8>(v3317)
  t184 = extract<63:56>(v3347)
  t185 = extract<55:48>(v3347)
  t186 = extract<47:40>(v3347)
  t187 = extract<39:32>(v3347)
  t188 = extract<31:24>(v3347)
  t189 = extract<23:16>(v3347)
  t190 = extract<15:8>(v3347)
  t191 = (0xd9820fa5 + extract<31:0>(v5800))
  t192 = extract<31:24>(v5903)
  t193 = extract<23:16>(v5903)
  t194 = extract<15:8>(v5903)
  t195 = extract<7:0>(v5903)
  t196 = (extract<31:0>(v5923) + 0x69f2646e)
  t197 = extract<63:56>(v5941)
  t198 = extract<55:48>(v5941)
  t199 = extract<47:40>(v5941)
  t200 = extract<39:32>(v5941)
  t201 = extract<31:24>(v5932)
  t202 = extract<23:16>(v5932)
  t203 = extract<15:8>(v5932)
  t204 = (0xd9820fa5 - v5903)
  t205 = extract<31:0>((v5959 + v5821))
  t206 = extract<63:56>(v5959)
  t207 = extract<55:48>(v5959)
  t208 = extract<47:40>(v5959)
  t209 = extract<39:32>(v5959)
  t210 = extract<31:24>(v5958)
  t211 = extract<23:16>(v5958)
  t212 = extract<15:8>(v5958)
  t213 = (0xc4dce9e + v5958)
  t214 = (v5989 - v5967)
  t215 = extract<31:0>((v5866 + v5959))
  t216 = (v6025 - v5967)
  t217 = (0x69f2646e - v5932)
  t218 = extract<31:24>(v6065)
  t219 = extract<23:16>(v6065)
  t220 = extract<15:8>(v6065)
  t221 = (extract<31:0>(v6058) + v6065)
  t222 = (0x3b623612 + v6065)
  t223 = (v6101 - v6081)
  t224 = (0x3e5c9033 + v6065)
  t225 = (v6141 - v6081)
  t226 = extract<63:56>(v6424)
  t227 = extract<55:48>(v6424)
  t228 = extract<47:40>(v6424)
  t229 = extract<39:32>(v6424)
  t230 = extract<31:24>(v6424)
  t231 = extract<23:16>(v6424)
  t232 = extract<15:8>(v6424)
  t233 = extract<63:56>(v6632)
  t234 = extract<55:48>(v6632)
  t235 = extract<47:40>(v6632)
  t236 = extract<39:32>(v6632)
  t237 = extract<31:24>(v6632)
  t238 = extract<23:16>(v6632)
  t239 = extract<15:8>(v6632)
  t240 = (v5958 + 0x5cc1dcb4)
  t241 = (v6653 - v5967)
  t242 = (v5967 + v5903)
  t243 = (v6671 + 0x267df05b)
  t244 = extract<31:24>(v6728)
  t245 = extract<23:16>(v6728)
  t246 = extract<15:8>(v6728)
  t247 = (0x55c5bf9 + v6065)
  t248 = (v6751 - v6081)
  t249 = (v6081 + v5932)
  t250 = (v6769 + 0x960d9b92)
  t251 = extract<31:24>(v6818)
  t252 = extract<23:16>(v6818)
  t253 = extract<15:8>(v6818)
  t254 = extract<7:0>(v6818)
  t255 = extract<63:56>(v7382)
  t256 = extract<55:48>(v7382)
  t257 = extract<47:40>(v7382)
  t258 = extract<31:24>(v7382)
  t259 = extract<23:16>(v7382)
  t260 = extract<15:8>(v7382)
  t261 = extract<7:0>(v7523)
  t262 = (0x2 * extract<7:0>(v7523))
  t263 = (0x3 * extract<7:0>(v7523))
  t264 = (0x4 * extract<7:0>(v7523))
  t265 = (0x5 * extract<7:0>(v7523))
  t266 = (0x6 * extract<7:0>(v7523))
  t267 = (0x7 * extract<7:0>(v7523))
  t268 = (0x8 * extract<7:0>(v7523))
  t269 = (0x9 * extract<7:0>(v7523))
  t270 = (0xa * extract<7:0>(v7523))
  t271 = (0xb * extract<7:0>(v7523))
  t272 = (0xc * extract<7:0>(v7523))
  t273 = (0xd * extract<7:0>(v7523))
  t274 = (0xe * extract<7:0>(v7523))
  t275 = (0xf * extract<7:0>(v7523))
  t276 = (0x10 * extract<7:0>(v7523))
  t277 = (0x11 * extract<7:0>(v7523))
  t278 = (0x12 * extract<7:0>(v7523))
  t279 = (0x13 * extract<7:0>(v7523))
  t280 = (0x14 * extract<7:0>(v7523))
  t281 = (0x15 * extract<7:0>(v7523))
  t282 = (0x16 * extract<7:0>(v7523))
  t283 = (0x17 * extract<7:0>(v7523))
  t284 = (0x18 * extract<7:0>(v7523))
  t285 = (0x19 * extract<7:0>(v7523))
  t286 = (0x1a * extract<7:0>(v7523))
  t287 = (0x1b * extract<7:0>(v7523))
  t288 = (0x1c * extract<7:0>(v7523))
  t289 = (0x1d * extract<7:0>(v7523))
  t290 = (0x1e * extract<7:0>(v7523))
  t291 = (0x1f * extract<7:0>(v7523))
  t292 = (0x20 * extract<7:0>(v7523))
  t293 = (0x21 * extract<7:0>(v7523))
  t294 = (0x22 * extract<7:0>(v7523))
  t295 = (0x23 * extract<7:0>(v7523))
  t296 = (0x24 * extract<7:0>(v7523))
  t297 = (0x25 * extract<7:0>(v7523))
  t298 = (0x26 * extract<7:0>(v7523))
  t299 = (0x27 * extract<7:0>(v7523))
  t300 = (0x28 * extract<7:0>(v7523))
  t301 = (0x29 * extract<7:0>(v7523))
  t302 = (0x2a * extract<7:0>(v7523))
  t303 = (0x2b * extract<7:0>(v7523))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14191bd34: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416b0582: mov rbp, rsp
    rbp = v2809;

    // 0x1416b058c: mov r13, r12
    r13 = v2673;

    // 0x1416b058f: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1416b0597: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1416b05a6: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1416b05b2: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2755;

    // 0x1416b05ba: mov r10, qword ptr [r12 + 0x1b0]
    r10 = v2770;

    // 0x1416b05fb: sub rdx, r9
    rdx = t1;

    // 0x1416b05fe: add rdx, rcx
    rdx = t2;

    // 0x1416b060b: add r8, rdx
    r8 = t3;

    // 0x1416b065d: mov r9, rsi
    r9 = v2861;

    // 0x1416b0667: mov rdx, r9
    rdx = v3030;

    // 0x1416b0675: mov r12, r9
    r12 = v3030;

    // 0x1416b0693: mov r10, rsi
    r10 = v2861;

    // 0x1416b069d: mov rdx, r10
    rdx = v3102;

    // 0x1416b06a4: mov r9, r10
    r9 = v3102;

    // 0x1416b06be: mov rbx, rsi
    rbx = v2861;

    // 0x1416b06c8: mov rdx, rbx
    rdx = v3153;

    // 0x1416b06cf: mov r11, rbx
    r11 = v3153;

    // 0x1416b06eb: imul r8, r14
    r8 = v2927;

    // 0x1416b06ef: imul r15, r14
    r15 = v2962;

    // 0x1416b06f7: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x1416b070c: imul rcx, rdx
    rcx = t4;

    // 0x1416b0710: mov rdx, rcx
    rdx = v3246;

    // 0x1416b0717: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1416b0726: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x1416b0734: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x1416b0742: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x1416b0750: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x1416b075e: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x1416b0774: add rcx, rdx
    rcx = v3250;

    // 0x1416b07b3: mov rbx, rsi
    rbx = v2861;

    // 0x1416b07bd: mov rdx, rbx
    rdx = v3425;

    // 0x1416b07c4: mov r14, rbx
    r14 = v3425;

    // 0x1416b07ce: shr r14, cl
    r14 = v3442;

    // 0x1416b07fd: mov rdx, rsi
    rdx = v3498;

    // 0x1416b0804: mov r14, rsi
    r14 = v3498;

    // 0x1416b083b: mov rbx, rdx
    rbx = v3588;

    // 0x1416b084f: mov r10, rdi
    r10 = v3276;

    // 0x1416b0859: mov rdx, r10
    rdx = v3619;

    // 0x1416b0860: mov rsi, r10
    rsi = v3619;

    // 0x1416b086d: xor rsi, r10
    rsi = v3619;

    // 0x1416b087a: mov r11, rdi
    r11 = v3276;

    // 0x1416b0884: mov rdx, r11
    rdx = v3670;

    // 0x1416b088b: mov r14, r11
    r14 = v3670;

    // 0x1416b08c6: mov r10, rdi
    r10 = v3276;

    // 0x1416b08d0: mov rdx, r10
    rdx = v3759;

    // 0x1416b08d7: mov r11, r10
    r11 = v3759;

    // 0x1416b090c: mov r11, rdi
    r11 = v3276;

    // 0x1416b0916: mov rdx, r11
    rdx = v3840;

    // 0x1416b091d: mov r14, r11
    r14 = v3840;

    // 0x1416b092d: xor r14, r11
    r14 = v3840;

    // 0x1416b094e: mov rbx, rcx
    rbx = v3912;

    // 0x1416b0962: mov r10, rdi
    r10 = v3276;

    // 0x1416b096c: mov rdx, r10
    rdx = v3943;

    // 0x1416b0973: mov r11, r10
    r11 = v3943;

    // 0x1416b0991: mov rax, r11
    rax = v3987;

    // 0x1416b0994: sub rax, r8
    rax = v4005;

    // 0x1416b09a8: mov r12, rcx
    r12 = v4025;

    // 0x1416b09b5: mov r15, qword ptr [rbp - 0x30]
    r15 = v2863;

    // 0x1416b09d4: add r12, r8
    r12 = v3718;

    // 0x1416b09e1: mov r8, rdi
    r8 = v3276;

    // 0x1416b09eb: mov rdx, r8
    rdx = v4087;

    // 0x1416b09f9: mov r9, r8
    r9 = v4087;

    // 0x1416b0a13: mov rbx, rdi
    rbx = v3276;

    // 0x1416b0a1d: mov rdx, rbx
    rdx = v4155;

    // 0x1416b0a24: mov r8, rbx
    r8 = v4155;

    // 0x1416b0a52: sub rdx, r12
    rdx = v4230;

    // 0x1416b0a55: imul rdx, rcx
    rdx = v4232;

    // 0x1416b0a59: mov r14, rdx
    r14 = v4240;

    // 0x1416b0a84: mov r10, rdi
    r10 = v3276;

    // 0x1416b0a8e: mov rdx, r10
    rdx = v4303;

    // 0x1416b0a95: mov r11, r10
    r11 = v4303;

    // 0x1416b0acf: mov r10, rdi
    r10 = v3276;

    // 0x1416b0ad9: mov rdx, r10
    rdx = v4400;

    // 0x1416b0ae0: mov r11, r10
    r11 = v4400;

    // 0x1416b0b15: mov r15, rcx
    r15 = v4481;

    // 0x1416b0b29: mov r10, rdi
    r10 = v3276;

    // 0x1416b0b33: mov rdx, r10
    rdx = v4512;

    // 0x1416b0b3a: mov rsi, r10
    rsi = v4512;

    // 0x1416b0b58: mov r9, rsi
    r9 = v4556;

    // 0x1416b0b5b: sub r9, r12
    r9 = v4574;

    // 0x1416b0b6b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3330;

    // 0x1416b0b6f: mov rbx, rsi
    rbx = v4594;

    // 0x1416b0b79: mov rdx, rbx
    rdx = v4605;

    // 0x1416b0b80: mov r8, rbx
    r8 = v4605;

    // 0x1416b0b9a: mov r10, rcx
    r10 = v4640;

    // 0x1416b0bae: mov r11, rsi
    r11 = v4594;

    // 0x1416b0bb8: mov rdx, r11
    rdx = v4672;

    // 0x1416b0bbf: mov r14, r11
    r14 = v4672;

    // 0x1416b0bfa: mov r11, rsi
    r11 = v4594;

    // 0x1416b0c04: mov rdx, r11
    rdx = v4761;

    // 0x1416b0c0b: mov r14, r11
    r14 = v4761;

    // 0x1416b0c47: mov r14, rsi
    r14 = v4594;

    // 0x1416b0c51: mov rdx, r14
    rdx = v4853;

    // 0x1416b0c58: mov r15, r14
    r15 = v4853;

    // 0x1416b0c8d: mov r9, rcx
    r9 = v4929;

    // 0x1416b0ca1: mov rbx, rsi
    rbx = v4594;

    // 0x1416b0cab: mov rdx, rbx
    rdx = v4960;

    // 0x1416b0cb2: mov rsi, rbx
    rsi = v4960;

    // 0x1416b0cd0: mov rax, rsi
    rax = v5004;

    // 0x1416b0cda: sub rax, r12
    rax = v5022;

    // 0x1416b0cdd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4240;

    // 0x1416b0ceb: sub rax, r10
    rax = v5045;

    // 0x1416b0cff: lea rax, [rcx + r10]
    rax = v5043;

    // 0x1416b0d0a: lea r14, [rax + r12]
    r14 = v5086;

    // 0x1416b0d0e: add r14, r8
    r14 = v5099;

    // 0x1416b0d22: mov r12, rdi
    r12 = v3276;

    // 0x1416b0d2c: mov rdx, r12
    rdx = v5131;

    // 0x1416b0d33: mov r9, qword ptr [rbp - 0x30]
    r9 = v2863;

    // 0x1416b0d3e: mov r11, r12
    r11 = v5131;

    // 0x1416b0d58: mov rbx, rcx
    rbx = v5185;

    // 0x1416b0d65: mov rdx, rdi
    rdx = v3276;

    // 0x1416b0d6f: mov r15, rdx
    r15 = v5206;

    // 0x1416b0d76: mov r14, rdx
    r14 = v5206;

    // 0x1416b0d92: mov r10, qword ptr [rbp - 0x50]
    r10 = v2896;

    // 0x1416b0da6: imul rbx, rcx
    rbx = v5193;

    // 0x1416b0dcb: mov r11, rdi
    r11 = v3276;

    // 0x1416b0dd5: mov rdx, r11
    rdx = v5326;

    // 0x1416b0ddc: mov r12, r11
    r12 = v5326;

    // 0x1416b0e14: mov r12, rdi
    r12 = v3276;

    // 0x1416b0e1e: mov rdx, r12
    rdx = v5414;

    // 0x1416b0e25: mov r13, r12
    r13 = v5414;

    // 0x1416b0e39: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3000;

    // 0x1416b0e3d: mov r10, qword ptr [rbp - 0x58]
    r10 = v3216;

    // 0x1416b0e67: mov r10, rcx
    r10 = v5496;

    // 0x1416b0e7b: mov rdx, rdi
    rdx = v5514;

    // 0x1416b0e82: mov r11, rdi
    r11 = v5514;

    // 0x1416b0eaa: mov r12, qword ptr [rbp - 0x90]
    r12 = v3263;

    // 0x1416b0eb7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4068;

    // 0x1416b0ebe: sub r11, rdx
    r11 = v5576;

    // 0x1416b0ec5: sub r11, qword ptr [rbp - 0xb8]
    r11 = v5613;

    // 0x1416b0ecc: sub r11, r8
    r11 = v5621;

    // 0x1416b0edf: add rdx, r12
    rdx = v5585;

    // 0x1416b0ee9: add rdx, r8
    rdx = v5663;

    // 0x1416b0f00: add rcx, rax
    rcx = v5689;

    // 0x1416b0f07: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3246;

    // 0x1416b0f0b: mov r9, qword ptr [rbp - 0x38]
    r9 = v3330;

    // 0x1416b0f0f: add rdx, r9
    rdx = t5;

    // 0x1416b0f2b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3912;

    // 0x1416b0f32: or r15, rcx
    r15 = v5754;

    // 0x1416b0f35: imul r15, rdx
    r15 = v5724;

    // 0x1416b0f43: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2863;

    // 0x1416b0f54: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2848;

    // 0x1416b0f58: add rsi, rdx
    rsi = t6;

    // 0x1416b0f5b: add rsi, rax
    rsi = t7;

    // 0x1416b0f5e: mov rbx, rsi
    rbx = v5792;

    // 0x1416b0f6b: add rsi, rdx
    rsi = t8;

    // 0x1416b0f7b: add rsi, rax
    rsi = t9;

    // 0x1416b0fb0: mov r11, rcx
    r11 = v5756;

    // 0x1416b0fb8: add ecx, ebx
    rcx = t10;

    // 0x1416b0fba: imul ecx, eax
    rcx = t10;

    // 0x1416b0fc0: shr rbx, 0x20
    rbx = t11;

    // 0x1416b0fca: add ebx, r8d
    rbx = t12;

    // 0x1416b0fcd: imul ebx, eax
    rbx = t12;

    // 0x1416b0fd9: sub edx, ecx
    rdx = t13;

    // 0x1416b0fdb: lea r12d, [rdx + rsi]
    r12 = t14;

    // 0x1416b0fe3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4205;

    // 0x1416b0fe7: imul r12d, ecx
    r12 = t14;

    // 0x1416b0feb: mov rax, r9
    rax = v5722;

    // 0x1416b0fee: add r9d, edx
    r9 = t15;

    // 0x1416b0ff1: sub r9d, r12d
    r9 = t16;

    // 0x1416b0fff: lea r14d, [r10 + rdx]
    r14 = t17;

    // 0x1416b1003: sub r14d, r12d
    r14 = t18;

    // 0x1416b1006: sub r14d, r9d
    r14 = t18;

    // 0x1416b1009: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4929;

    // 0x1416b1018: shr rsi, 0x20
    rsi = t19;

    // 0x1416b101c: sub r8d, ebx
    r8 = t20;

    // 0x1416b1023: add esi, r8d
    rsi = t21;

    // 0x1416b1026: imul esi, ecx
    rsi = t21;

    // 0x1416b102d: add eax, r8d
    rax = t22;

    // 0x1416b1030: sub eax, esi
    rax = t23;

    // 0x1416b103d: add r10d, r8d
    r10 = t24;

    // 0x1416b1040: sub r10d, esi
    r10 = t25;

    // 0x1416b1043: sub r10d, eax
    r10 = t25;

    // 0x1416b104a: mov rax, rdx
    rax = v6045;

    // 0x1416b1069: add rdx, r8
    rdx = v6179;

    // 0x1416b1074: sub r8, rdx
    r8 = v6175;

    // 0x1416b1081: add rdi, r8
    rdi = v6212;

    // 0x1416b1084: mov rdx, rcx
    rdx = v5981;

    // 0x1416b1087: imul rdi, rcx
    rdi = v6214;

    // 0x1416b109f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4481;

    // 0x1416b10ae: sub r8, rdi
    r8 = v6239;

    // 0x1416b10c6: or rax, rdx
    rax = v6222;

    // 0x1416b10c9: or rax, rcx
    rax = v6307;

    // 0x1416b10d6: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3231;

    // 0x1416b10dd: imul rcx, rdi
    rcx = t26;

    // 0x1416b10ee: imul rdx, rdi
    rdx = t27;

    // 0x1416b10f2: add rcx, r15
    rcx = t28;

    // 0x1416b10f5: sub rdx, r15
    rdx = t29;

    // 0x1416b10f8: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3347;

    // 0x1416b10ff: sub rdi, r15
    rdi = t30;

    // 0x1416b1102: imul rax, rdx
    rax = v6350;

    // 0x1416b1106: add rcx, rax
    rcx = t31;

    // 0x1416b1109: sub rdi, rax
    rdi = t32;

    // 0x1416b110c: sub rdx, rax
    rdx = t33;

    // 0x1416b110f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5272;

    // 0x1416b1116: imul rdi, r9
    rdi = v6380;

    // 0x1416b111a: add rcx, rdi
    rcx = t34;

    // 0x1416b111d: sub rdx, rdi
    rdx = t35;

    // 0x1416b1120: mov r11, qword ptr [rbp - 0x28]
    r11 = v5547;

    // 0x1416b1128: add rdx, rcx
    rdx = v6402;

    // 0x1416b112b: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2831;

    // 0x1416b1132: mov rax, qword ptr [rbp - 0x20]
    rax = v5701;

    // 0x1416b113d: mov rax, qword ptr [rbp - 0x30]
    rax = v2863;

    // 0x1416b1146: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3291;

    // 0x1416b114f: mov r15, qword ptr [rbp - 0x118]
    r15 = v3278;

    // 0x1416b1156: sub r15, rcx
    r15 = v6473;

    // 0x1416b115f: or rdx, r11
    rdx = v6418;

    // 0x1416b1166: add r15, rcx
    r15 = v6471;

    // 0x1416b1170: sub r8, rbx
    r8 = v6274;

    // 0x1416b1180: imul r15, r9
    r15 = v6532;

    // 0x1416b1198: or rcx, r11
    rcx = v6576;

    // 0x1416b11a5: imul rax, rcx
    rax = v6585;

    // 0x1416b11c1: mov rax, qword ptr [rbp - 0x128]
    rax = v3304;

    // 0x1416b11c8: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3317;

    // 0x1416b11cf: sub rcx, rax
    rcx = t36;

    // 0x1416b11d6: add rcx, rax
    rcx = v6616;

    // 0x1416b11e0: mov rax, qword ptr [rbp - 0x68]
    rax = v5959;

    // 0x1416b11e4: add eax, r13d
    rax = t37;

    // 0x1416b11e7: sub eax, r12d
    rax = t38;

    // 0x1416b11ea: add r12d, dword ptr [rbp - 0xc]
    r12 = t39;

    // 0x1416b11f1: sub eax, ecx
    rax = t38;

    // 0x1416b11f3: add r12d, ecx
    r12 = t39;

    // 0x1416b11f9: sub eax, ecx
    rax = t38;

    // 0x1416b11fb: add r12d, ecx
    r12 = t39;

    // 0x1416b1202: add eax, r12d
    rax = t39;

    // 0x1416b1205: add eax, 0x267df05b
    rax = t40;

    // 0x1416b1215: add r13d, dword ptr [rbp - 0x10]
    r13 = t41;

    // 0x1416b1219: sub r13d, esi
    r13 = t42;

    // 0x1416b121c: add esi, dword ptr [rbp - 0x48]
    rsi = t43;

    // 0x1416b121f: mov rax, qword ptr [rbp - 0x38]
    rax = v6119;

    // 0x1416b1223: sub r13d, eax
    r13 = t42;

    // 0x1416b1226: add esi, eax
    rsi = t43;

    // 0x1416b1228: sub r13d, r10d
    r13 = t42;

    // 0x1416b122b: add esi, r10d
    rsi = t43;

    // 0x1416b1232: lea eax, [rsi + r13]
    rax = t43;

    // 0x1416b1236: add eax, 0x960d9b92
    rax = t44;

    // 0x1416b1242: mov rax, qword ptr [rbp - 0xa0]
    rax = v2835;

    // 0x1416b1249: mov r12, qword ptr [rbp - 0x90]
    r12 = v3263;

    // 0x1416b129b: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3588;

    // 0x1416b12ad: mov r13, qword ptr [rbp - 0x88]
    r13 = v3912;

    // 0x1416b12cd: mov r9, qword ptr [rbp - 0x80]
    r9 = v4205;

    // 0x1416b12f8: mov r11, rbx
    r11 = v6906;

    // 0x1416b137b: add rax, qword ptr [rbp - 0xa0]
    rax = v2835;

    // 0x1416b1382: add rax, qword ptr [rbp - 0x60]
    rax = v7230;

    // 0x1416b138a: add rax, qword ptr [rbp - 0x50]
    rax = v7246;

    // 0x1416b138e: add rax, qword ptr [rbp - 0x40]
    rax = v7254;

    // 0x1416b1395: add rax, rcx
    rax = v7270;

    // 0x1416b13a9: mov r12, r14
    r12 = v6432;

    // 0x1416b13b3: pop rbp
    rbp = v2057;

    // 0x1403ea990: mov rsp, r12
    rsp = v7304;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6424;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v6503;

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
    rax = v6601;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6632;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400558f4: mov rax, rcx
    rax = v7332;

    // 0x1400558f7: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140055901: mov r9, rcx
    r9 = v7332;

    // 0x140055904: imul r9, r8
    r9 = t45;

    // 0x140055908: mov r10, r9
    r10 = v7448;

    // 0x14005590b: shr r10, 0x20
    r10 = t46;

    // 0x14005590f: mov rcx, r9
    rcx = v7448;

    // 0x140055912: shr rcx, 0x3c
    rcx = t47;

    // 0x140055916: shr r10, cl
    r10 = t48;

    // 0x140055919: xor r10, r9
    r10 = t49;

    // 0x14005591c: imul r10, r8
    r10 = t50;

    // 0x140055920: xor r10, rax
    r10 = t51;

    // 0x140055923: mov bl, byte ptr [rdx + 8]
    rbx = t52;

    // 0x140055926: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140055939: imul rdx, r10
    rdx = t53;

    // 0x140055947: xor rcx, rax
    rcx = t54;

    // 0x14005594a: xor rcx, rdx
    rcx = t55;

    // 0x140055957: imul rax, r10
    rax = t56;

    // 0x140055962: sub rdx, rax
    rdx = t57;

    // 0x140055965: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t58;
    *(uint8_t*)0x7fff001fee4e = t59;
    *(uint8_t*)0x7fff001fee4d = t60;
    *(uint8_t*)0x7fff001fee4c = t61;
    *(uint8_t*)0x7fff001fee4b = t62;
    *(uint8_t*)0x7fff001fee4a = t63;
    *(uint8_t*)0x7fff001fee49 = t64;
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
    *(uint8_t*)0x7fff001fee77 = t65;
    *(uint8_t*)0x7fff001fee76 = t66;
    *(uint8_t*)0x7fff001fee75 = t67;
    *(uint8_t*)0x7fff001fee74 = t68;
    *(uint8_t*)0x7fff001fee73 = t69;
    *(uint8_t*)0x7fff001fee72 = t70;
    *(uint8_t*)0x7fff001fee71 = t71;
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
    *(uint8_t*)0x7fff001fee97 = t72;
    *(uint8_t*)0x7fff001fee96 = t73;
    *(uint8_t*)0x7fff001fee95 = t74;
    *(uint8_t*)0x7fff001fee94 = t75;
    *(uint8_t*)0x7fff001fee93 = t76;
    *(uint8_t*)0x7fff001fee92 = t77;
    *(uint8_t*)0x7fff001fee91 = t78;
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
    *(uint8_t*)0x7fff001feecf = t79;
    *(uint8_t*)0x7fff001feece = t80;
    *(uint8_t*)0x7fff001feecd = t81;
    *(uint8_t*)0x7fff001feecc = t82;
    *(uint8_t*)0x7fff001feecb = t83;
    *(uint8_t*)0x7fff001feeca = t84;
    *(uint8_t*)0x7fff001feec9 = t85;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t86;
    *(uint8_t*)0x7fff001fee26 = t87;
    *(uint8_t*)0x7fff001fee25 = t88;
    *(uint8_t*)0x7fff001fee24 = t89;
    *(uint8_t*)0x7fff001fee23 = t90;
    *(uint8_t*)0x7fff001fee22 = t91;
    *(uint8_t*)0x7fff001fee21 = t92;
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
    *(uint8_t*)0x7fff001fef2f = t93;
    *(uint8_t*)0x7fff001fef2e = t94;
    *(uint8_t*)0x7fff001fef2d = t95;
    *(uint8_t*)0x7fff001fef2c = t96;
    *(uint8_t*)0x7fff001fef2b = t97;
    *(uint8_t*)0x7fff001fef2a = t98;
    *(uint8_t*)0x7fff001fef29 = t99;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t100;
    *(uint8_t*)0x7fff001fef3e = t101;
    *(uint8_t*)0x7fff001fef3d = t102;
    *(uint8_t*)0x7fff001fef3c = t103;
    *(uint8_t*)0x7fff001fef3b = t104;
    *(uint8_t*)0x7fff001fef3a = t105;
    *(uint8_t*)0x7fff001fef39 = t106;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t107;
    *(uint8_t*)0x7fff001fef46 = t108;
    *(uint8_t*)0x7fff001fef45 = t109;
    *(uint8_t*)0x7fff001fef44 = t110;
    *(uint8_t*)0x7fff001fef43 = t111;
    *(uint8_t*)0x7fff001fef42 = t112;
    *(uint8_t*)0x7fff001fef41 = t113;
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
    *(uint8_t*)0x7fff001fef67 = t114;
    *(uint8_t*)0x7fff001fef66 = t115;
    *(uint8_t*)0x7fff001fef65 = t116;
    *(uint8_t*)0x7fff001fef64 = t117;
    *(uint8_t*)0x7fff001fef63 = t118;
    *(uint8_t*)0x7fff001fef62 = t119;
    *(uint8_t*)0x7fff001fef61 = t120;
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
    *(uint8_t*)0x7fff001fef97 = t121;
    *(uint8_t*)0x7fff001fef96 = t122;
    *(uint8_t*)0x7fff001fef95 = t123;
    *(uint8_t*)0x7fff001fef94 = t124;
    *(uint8_t*)0x7fff001fef93 = t125;
    *(uint8_t*)0x7fff001fef92 = t126;
    *(uint8_t*)0x7fff001fef91 = t127;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t128;
    *(uint8_t*)0x7fff001fef9e = t129;
    *(uint8_t*)0x7fff001fef9d = t130;
    *(uint8_t*)0x7fff001fef9c = t131;
    *(uint8_t*)0x7fff001fef9b = t132;
    *(uint8_t*)0x7fff001fef9a = t133;
    *(uint8_t*)0x7fff001fef99 = t134;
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
    *(uint8_t*)0x7fff001fefb7 = t135;
    *(uint8_t*)0x7fff001fefb6 = t136;
    *(uint8_t*)0x7fff001fefb5 = t137;
    *(uint8_t*)0x7fff001fefb4 = t138;
    *(uint8_t*)0x7fff001fefb3 = t139;
    *(uint8_t*)0x7fff001fefb2 = t140;
    *(uint8_t*)0x7fff001fefb1 = t141;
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

    // 0x1403ac639: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14191bd45: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14191bd53: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14191bd65: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14191bd77: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14191bd8c: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1416b0581: push rbp
    *(uint8_t*)0x7fff001fee37 = t114;
    *(uint8_t*)0x7fff001fee36 = t115;
    *(uint8_t*)0x7fff001fee35 = t116;
    *(uint8_t*)0x7fff001fee34 = t117;
    *(uint8_t*)0x7fff001fee33 = t118;
    *(uint8_t*)0x7fff001fee32 = t119;
    *(uint8_t*)0x7fff001fee31 = t120;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416b059f: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2835;

    // 0x1416b05ae: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t142;
    *(uint8_t*)0x7fff001fedbe = t143;
    *(uint8_t*)0x7fff001fedbd = t144;
    *(uint8_t*)0x7fff001fedbc = t145;
    *(uint8_t*)0x7fff001fedbb = t146;
    *(uint8_t*)0x7fff001fedba = t147;
    *(uint8_t*)0x7fff001fedb9 = t148;
    *(uint64_t*)0x7fff001fedb8 = v2848;

    // 0x1416b05cc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x13371d680b832707;

    // 0x1416b05cf: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1416b05e0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x13371d680b832708;

    // 0x1416b063b: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0xde;
    *(uint8_t*)0x7fff001fee06 = 0x1f;
    *(uint8_t*)0x7fff001fee05 = 0x66;
    *(uint8_t*)0x7fff001fee04 = 0x2e;
    *(uint8_t*)0x7fff001fee03 = 0xa0;
    *(uint8_t*)0x7fff001fee02 = 0xf4;
    *(uint8_t*)0x7fff001fee01 = 0x24;
    *(uint64_t*)0x7fff001fee00 = v2863;

    // 0x1416b064f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3000;

    // 0x1416b06e7: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2896;

    // 0x1416b06f3: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3216;

    // 0x1416b06fb: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t149;
    *(uint8_t*)0x7fff001fed2e = t150;
    *(uint8_t*)0x7fff001fed2d = t151;
    *(uint8_t*)0x7fff001fed2c = t152;
    *(uint8_t*)0x7fff001fed2b = t153;
    *(uint8_t*)0x7fff001fed2a = t154;
    *(uint8_t*)0x7fff001fed29 = t155;
    *(uint64_t*)0x7fff001fed28 = v3231;

    // 0x1416b0713: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t156;
    *(uint8_t*)0x7fff001fedc6 = t157;
    *(uint8_t*)0x7fff001fedc5 = t158;
    *(uint8_t*)0x7fff001fedc4 = t159;
    *(uint8_t*)0x7fff001fedc3 = t160;
    *(uint8_t*)0x7fff001fedc2 = t161;
    *(uint8_t*)0x7fff001fedc1 = t162;
    *(uint64_t*)0x7fff001fedc0 = v3246;

    // 0x1416b071b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x86;
    *(uint8_t*)0x7fff001feda6 = 0xf2;
    *(uint8_t*)0x7fff001feda5 = 0x1e;
    *(uint8_t*)0x7fff001feda4 = 0xdb;
    *(uint8_t*)0x7fff001feda3 = 0x7b;
    *(uint8_t*)0x7fff001feda2 = 0x90;
    *(uint8_t*)0x7fff001feda1 = 0xb8;
    *(uint64_t*)0x7fff001feda0 = v3263;

    // 0x1416b072d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t163;
    *(uint8_t*)0x7fff001fed1e = t164;
    *(uint8_t*)0x7fff001fed1d = t165;
    *(uint8_t*)0x7fff001fed1c = t166;
    *(uint8_t*)0x7fff001fed1b = t167;
    *(uint8_t*)0x7fff001fed1a = t168;
    *(uint8_t*)0x7fff001fed19 = t169;
    *(uint64_t*)0x7fff001fed18 = v3278;

    // 0x1416b073b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3291;

    // 0x1416b0749: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t170;
    *(uint8_t*)0x7fff001fed0e = t171;
    *(uint8_t*)0x7fff001fed0d = t172;
    *(uint8_t*)0x7fff001fed0c = t173;
    *(uint8_t*)0x7fff001fed0b = t174;
    *(uint8_t*)0x7fff001fed0a = t175;
    *(uint8_t*)0x7fff001fed09 = t176;
    *(uint64_t*)0x7fff001fed08 = v3304;

    // 0x1416b0757: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t177;
    *(uint8_t*)0x7fff001fed16 = t178;
    *(uint8_t*)0x7fff001fed15 = t179;
    *(uint8_t*)0x7fff001fed14 = t180;
    *(uint8_t*)0x7fff001fed13 = t181;
    *(uint8_t*)0x7fff001fed12 = t182;
    *(uint8_t*)0x7fff001fed11 = t183;
    *(uint64_t*)0x7fff001fed10 = v3317;

    // 0x1416b0765: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3330;

    // 0x1416b0777: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t184;
    *(uint8_t*)0x7fff001fed36 = t185;
    *(uint8_t*)0x7fff001fed35 = t186;
    *(uint8_t*)0x7fff001fed34 = t187;
    *(uint8_t*)0x7fff001fed33 = t188;
    *(uint8_t*)0x7fff001fed32 = t189;
    *(uint8_t*)0x7fff001fed31 = t190;
    *(uint64_t*)0x7fff001fed30 = v3347;

    // 0x1416b0781: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0xa6;
    *(uint8_t*)0x7fff001fed06 = 0x9b;
    *(uint8_t*)0x7fff001fed05 = 0xc;
    *(uint8_t*)0x7fff001fed04 = 0x54;
    *(uint8_t*)0x7fff001fed03 = 0x41;
    *(uint8_t*)0x7fff001fed02 = 0xdd;
    *(uint8_t*)0x7fff001fed01 = 0x7c;
    *(uint64_t*)0x7fff001fed00 = v3366;

    // 0x1416b0827: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x85adcfd5549e9fc4;

    // 0x1416b083e: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3588;

    // 0x1416b08b6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xefffec2f82ee57a3;

    // 0x1416b08fb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x63ee7dddafc7b715;

    // 0x1416b0941: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe1edd5d0a5b4b887;

    // 0x1416b0951: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3912;

    // 0x1416b098a: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xa1;
    *(uint8_t*)0x7fff001fed3e = 0xe7;
    *(uint8_t*)0x7fff001fed3d = 0xb9;
    *(uint8_t*)0x7fff001fed3c = 0x1f;
    *(uint8_t*)0x7fff001fed3b = 0x2b;
    *(uint8_t*)0x7fff001fed3a = 0x66;
    *(uint8_t*)0x7fff001fed39 = 0x2b;
    *(uint64_t*)0x7fff001fed38 = v3987;

    // 0x1416b09b9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x36e24ee8b72d00d5;

    // 0x1416b09bc: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1416b09cc: cmp r15, rax
    *(bytes<0>*)<sym> = 0x36e24ee8b72d00d6;

    // 0x1416b0a41: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4205;

    // 0x1416b0a5c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4240;

    // 0x1416b0a6f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x49c862fc7d2060ad;

    // 0x1416b0aba: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc1ac776c67080e20;

    // 0x1416b0ac2: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1416b0b01: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x49e833933dd3290f;

    // 0x1416b0b0c: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1416b0b18: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4481;

    // 0x1416b0b51: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xbc;
    *(uint8_t*)0x7fff001fed46 = 0x69;
    *(uint8_t*)0x7fff001fed45 = 0xb5;
    *(uint8_t*)0x7fff001fed44 = 0x68;
    *(uint8_t*)0x7fff001fed43 = 0x82;
    *(uint8_t*)0x7fff001fed42 = 0x6c;
    *(uint8_t*)0x7fff001fed41 = 0xa9;
    *(uint64_t*)0x7fff001fed40 = v4556;

    // 0x1416b0be6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7c96f62cea099201;

    // 0x1416b0bec: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1416b0c32: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x885a738572e9f106;

    // 0x1416b0c39: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1416b0c79: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xedc298c346bd9e65;

    // 0x1416b0c84: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1416b0c90: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4929;

    // 0x1416b0cc9: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x4e;
    *(uint8_t*)0x7fff001fed6e = 0xdb;
    *(uint8_t*)0x7fff001fed6d = 0x87;
    *(uint8_t*)0x7fff001fed6c = 0xd1;
    *(uint8_t*)0x7fff001fed6b = 0x91;
    *(uint8_t*)0x7fff001fed6a = 0xb5;
    *(uint8_t*)0x7fff001fed69 = 0xea;
    *(uint64_t*)0x7fff001fed68 = v5004;

    // 0x1416b0cd3: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4068;

    // 0x1416b0ce4: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4716;

    // 0x1416b0d03: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x5;
    *(uint8_t*)0x7fff001fed76 = 0xb5;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xa5;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x17;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v5086;

    // 0x1416b0d1b: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x1416b0d9f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5272;

    // 0x1416b0dba: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbe9667ff3273fd68;

    // 0x1416b0e03: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x62aad4e859141870;

    // 0x1416b0e41: mov qword ptr [r10 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x58;
    *(uint64_t*)0x7fff001ff008 = v5449;

    // 0x1416b0e59: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeea4a033363d35d9;

    // 0x1416b0e92: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5547;

    // 0x1416b0f03: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x7c;
    *(uint8_t*)0x7fff001fee16 = 0x85;
    *(uint8_t*)0x7fff001fee15 = 0x57;
    *(uint8_t*)0x7fff001fee14 = 0x67;
    *(uint8_t*)0x7fff001fee13 = 0xd8;
    *(uint8_t*)0x7fff001fee12 = 0xed;
    *(uint8_t*)0x7fff001fee11 = 0x92;
    *(uint64_t*)0x7fff001fee10 = v5701;

    // 0x1416b0fb8: add ecx, ebx
    *(bytes<0>*)<sym> = t191;

    // 0x1416b0fbd: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint32_t*)0x7fff001fee24 = v5903;

    // 0x1416b0fca: add ebx, r8d
    *(bytes<0>*)<sym> = t196;

    // 0x1416b0fd0: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t197;
    *(uint8_t*)0x7fff001fedee = t198;
    *(uint8_t*)0x7fff001feded = t199;
    *(uint8_t*)0x7fff001fedec = t200;
    *(uint8_t*)0x7fff001fedeb = t201;
    *(uint8_t*)0x7fff001fedea = t202;
    *(uint8_t*)0x7fff001fede9 = t203;
    *(uint64_t*)0x7fff001fede8 = v5941;

    // 0x1416b0fd9: sub edx, ecx
    *(bytes<0>*)<sym> = t204;

    // 0x1416b0fdb: lea r12d, [rdx + rsi]
    *(bytes<0>*)<sym> = t205;

    // 0x1416b0fdf: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t206;
    *(uint8_t*)0x7fff001fedce = t207;
    *(uint8_t*)0x7fff001fedcd = t208;
    *(uint8_t*)0x7fff001fedcc = t209;
    *(uint8_t*)0x7fff001fedcb = t210;
    *(uint8_t*)0x7fff001fedca = t211;
    *(uint8_t*)0x7fff001fedc9 = t212;
    *(uint64_t*)0x7fff001fedc8 = v5959;

    // 0x1416b0fee: add r9d, edx
    *(bytes<0>*)<sym> = t213;

    // 0x1416b0ff1: sub r9d, r12d
    *(bytes<0>*)<sym> = t214;

    // 0x1416b0ff4: mov dword ptr [rbp - 0x14], edi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1416b0ffb: mov dword ptr [rbp - 0x70], r9d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1416b0fff: lea r14d, [r10 + rdx]
    *(bytes<0>*)<sym> = t215;

    // 0x1416b1003: sub r14d, r12d
    *(bytes<0>*)<sym> = t216;

    // 0x1416b1014: mov dword ptr [rbp - 0x78], r14d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1416b101c: sub r8d, ebx
    *(bytes<0>*)<sym> = t217;

    // 0x1416b101f: mov dword ptr [rbp - 0x10], r8d
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
    *(uint32_t*)0x7fff001fee20 = v6065;

    // 0x1416b1023: add esi, r8d
    *(bytes<0>*)<sym> = t221;

    // 0x1416b102d: add eax, r8d
    *(bytes<0>*)<sym> = t222;

    // 0x1416b1030: sub eax, esi
    *(bytes<0>*)<sym> = t223;

    // 0x1416b1035: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6119;

    // 0x1416b103d: add r10d, r8d
    *(bytes<0>*)<sym> = t224;

    // 0x1416b1040: sub r10d, esi
    *(bytes<0>*)<sym> = t225;

    // 0x1416b1070: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6189;

    // 0x1416b108b: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xfa;
    *(uint8_t*)0x7fff001fedde = 0x4a;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x5a;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xec;
    *(uint8_t*)0x7fff001fedd9 = 0xc0;
    *(uint64_t*)0x7fff001fedd8 = v6224;

    // 0x1416b10aa: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6259;

    // 0x1416b10c2: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6292;

    // 0x1416b1136: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = 0x7c;
    *(uint8_t*)0x7fff001fee46 = 0x85;
    *(uint8_t*)0x7fff001fee45 = 0x57;
    *(uint8_t*)0x7fff001fee44 = 0x67;
    *(uint8_t*)0x7fff001fee43 = 0xd8;
    *(uint8_t*)0x7fff001fee42 = 0xed;
    *(uint8_t*)0x7fff001fee41 = 0x92;
    *(uint64_t*)0x7fff001fee40 = v6434;

    // 0x1416b1139: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
    *(uint64_t*)0x7fff001fee48 = v6424;

    // 0x1416b1169: mov qword ptr [r14 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6503;

    // 0x1416b11ba: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6601;

    // 0x1416b11d9: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t233;
    *(uint8_t*)0x7fff001fefb6 = t234;
    *(uint8_t*)0x7fff001fefb5 = t235;
    *(uint8_t*)0x7fff001fefb4 = t236;
    *(uint8_t*)0x7fff001fefb3 = t237;
    *(uint8_t*)0x7fff001fefb2 = t238;
    *(uint8_t*)0x7fff001fefb1 = t239;
    *(uint64_t*)0x7fff001fefb0 = v6632;

    // 0x1416b11e4: add eax, r13d
    *(bytes<0>*)<sym> = t240;

    // 0x1416b11e7: sub eax, r12d
    *(bytes<0>*)<sym> = t241;

    // 0x1416b11ea: add r12d, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t242;

    // 0x1416b1205: add eax, 0x267df05b
    *(bytes<0>*)<sym> = t243;

    // 0x1416b120a: mov dword ptr [r14 + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t244;
    *(uint8_t*)0x7fff001fefda = t245;
    *(uint8_t*)0x7fff001fefd9 = t246;
    *(uint32_t*)0x7fff001fefd8 = v6728;

    // 0x1416b1215: add r13d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t247;

    // 0x1416b1219: sub r13d, esi
    *(bytes<0>*)<sym> = t248;

    // 0x1416b121c: add esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t249;

    // 0x1416b1236: add eax, 0x960d9b92
    *(bytes<0>*)<sym> = t250;

    // 0x1416b123b: mov dword ptr [r14 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t251;
    *(uint8_t*)0x7fff001fefde = t252;
    *(uint8_t*)0x7fff001fefdd = t253;
    *(uint8_t*)0x7fff001fefdc = t254;
    *(uint32_t*)0x7fff001fefdc = v6818;

    // 0x1416b12e6: mov dword ptr [r14 + 0x1a0], r11d
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x46;
    *(uint8_t*)0x7fff001fefe1 = 0x45;
    *(uint32_t*)0x7fff001fefe0 = 0x404645b9;

    // 0x1416b132b: mov dword ptr [r14 + 0x1a4], edx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint32_t*)0x7fff001fefe4 = 0x1;

    // 0x1416b1346: mov dword ptr [r14 + 0x1a8], 0xa552ce1d
    *(uint32_t*)0x7fff001fefe8 = 0xa552ce1d;

    // 0x1416b1351: mov qword ptr [r14 + 0x1ac], rax
    *(uint64_t*)0x7fff001fefec = v7176;

    // 0x1403ea993: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xa9;
    *(uint64_t*)0x7fff001fee38 = 0x1403ea998;

    // 0x1403ea9a0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xa9;
    *(uint64_t*)0x7fff001feff8 = 0x1403ea9a4;

    // 0x1400558ee: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v7352;

    // 0x1400558ef: push rbx
    *(uint8_t*)0x7fff001fefef = t255;
    *(uint8_t*)0x7fff001fefee = t256;
    *(uint8_t*)0x7fff001fefed = t257;
    *(uint8_t*)0x7fff001fefeb = t258;
    *(uint8_t*)0x7fff001fefea = t259;
    *(uint8_t*)0x7fff001fefe9 = t260;
    *(uint64_t*)0x7fff001fefe8 = v7382;

    // 0x140055965: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x5;
    *(uint8_t*)0x7fff001fefb9 = 0x59;
    *(uint64_t*)0x7fff001fefb8 = 0x140055967;

    // 0xcdc2228cdd2ffa60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t261;
    *(uint8_t*)0x0 = t261;

    // 0xcdc2228cdd2ffa62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t262;
    *(uint8_t*)0x0 = t262;

    // 0xcdc2228cdd2ffa64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t263;
    *(uint8_t*)0x0 = t263;

    // 0xcdc2228cdd2ffa66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t264;
    *(uint8_t*)0x0 = t264;

    // 0xcdc2228cdd2ffa68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0xcdc2228cdd2ffa6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;

    // 0xcdc2228cdd2ffa6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0xcdc2228cdd2ffa6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0xcdc2228cdd2ffa70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0xcdc2228cdd2ffa72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0xcdc2228cdd2ffa74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0xcdc2228cdd2ffa76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0xcdc2228cdd2ffa78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0xcdc2228cdd2ffa7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0xcdc2228cdd2ffa7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0xcdc2228cdd2ffa7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0xcdc2228cdd2ffa80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0xcdc2228cdd2ffa82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0xcdc2228cdd2ffa84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0xcdc2228cdd2ffa86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0xcdc2228cdd2ffa88: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0xcdc2228cdd2ffa8a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0xcdc2228cdd2ffa8c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0xcdc2228cdd2ffa8e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0xcdc2228cdd2ffa90: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0xcdc2228cdd2ffa92: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0xcdc2228cdd2ffa94: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0xcdc2228cdd2ffa96: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0xcdc2228cdd2ffa98: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0xcdc2228cdd2ffa9a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0xcdc2228cdd2ffa9c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0xcdc2228cdd2ffa9e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0xcdc2228cdd2ffaa0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0xcdc2228cdd2ffaa2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0xcdc2228cdd2ffaa4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0xcdc2228cdd2ffaa6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0xcdc2228cdd2ffaa8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0xcdc2228cdd2ffaaa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0xcdc2228cdd2ffaac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0xcdc2228cdd2ffaae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0xcdc2228cdd2ffab0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0xcdc2228cdd2ffab2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0xcdc2228cdd2ffab4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;
```

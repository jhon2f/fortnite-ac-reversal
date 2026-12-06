# Devirtualized pseudocode — chain bdll_1803f65c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f65c2` |
| seed | `0xb5d8e92569b96895` |
| insns_emulated | `4000` |
| expected_insns | `1216` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4b66c9805d297028` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1157 |
| raw mem_writes | 7001 |
| stmts after lifting | 8158 |
| constant-only writes before fold | 7213 |
| constant-only writes after fold  | 7213 |
| byte-stores coalesced | 169 |
| stmts killed by DCE | 6350 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x9283dc57e9cb96c6
   rcx = 0xc8b03c3dccc85504
   rdx = 0x200000
   r12 = 0x978c01ffb0df666e
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x4b66c9805d29702a
```

## CSE common sub-expressions

```
    t1 = (v3628 - v3354)
    t2 = (v3638 - v3621)
    t3 = (v3648 + v3640)
    t4 = (v3621 + v3354)
    t5 = (v3700 - v3693)
    t6 = (v3710 + v3702)
    t7 = (v3722 + v3354)
    t8 = (v3845 - v3838)
    t9 = (v3855 + v3847)
   t10 = (v3838 + v3354)
   t11 = (v3926 - v3919)
   t12 = (v3936 + v3928)
   t13 = (v3919 + v3354)
   t14 = (v3630 - v4011)
   t15 = (v4026 + v4018)
   t16 = (v4011 + v3354)
   t17 = -(v4809)
   t18 = -(v6834)
   t19 = (v6891 * v6893)
   t20 = (v7217 - v7219)
   t21 = (v7235 - v7219)
   t22 = (v7269 + v7279)
   t23 = (v7261 - v7279)
   t24 = (v7347 * v7349)
   t25 = (v7357 - v7393)
   t26 = (v7425 - v7389)
   t27 = -(v7684)
   t28 = (v7706 * v7708)
   t29 = (v7708 - v7714)
   t30 = (v7730 - v7714)
   t31 = (v7716 - v7754)
   t32 = (v7710 - v7752)
   t33 = (v7752 + v7748)
   t34 = (v7770 - v7748)
   t35 = -(v7714)
   t36 = -(v7984)
   t37 = -(v8602)
   t38 = (v9255 << 0x11)
   t39 = extract<63:56>(v2059)
   t40 = extract<55:48>(v2059)
   t41 = extract<47:40>(v2059)
   t42 = extract<39:32>(v2059)
   t43 = extract<31:24>(v2059)
   t44 = extract<23:16>(v2059)
   t45 = extract<15:8>(v2059)
   t46 = extract<63:56>(v2050)
   t47 = extract<55:48>(v2050)
   t48 = extract<47:40>(v2050)
   t49 = extract<39:32>(v2050)
   t50 = extract<31:24>(v2050)
   t51 = extract<23:16>(v2050)
   t52 = extract<15:8>(v2050)
   t53 = extract<63:56>(v2056)
   t54 = extract<55:48>(v2056)
   t55 = extract<47:40>(v2056)
   t56 = extract<39:32>(v2056)
   t57 = extract<31:24>(v2056)
   t58 = extract<23:16>(v2056)
   t59 = extract<15:8>(v2056)
   t60 = extract<63:56>(v2048)
   t61 = extract<55:48>(v2048)
   t62 = extract<47:40>(v2048)
   t63 = extract<39:32>(v2048)
   t64 = extract<31:24>(v2048)
   t65 = extract<23:16>(v2048)
   t66 = extract<15:8>(v2048)
   t67 = extract<63:56>(v2049)
   t68 = extract<55:48>(v2049)
   t69 = extract<47:40>(v2049)
   t70 = extract<39:32>(v2049)
   t71 = extract<31:24>(v2049)
   t72 = extract<23:16>(v2049)
   t73 = extract<15:8>(v2049)
   t74 = extract<63:56>(v2055)
   t75 = extract<55:48>(v2055)
   t76 = extract<47:40>(v2055)
   t77 = extract<39:32>(v2055)
   t78 = extract<31:24>(v2055)
   t79 = extract<23:16>(v2055)
   t80 = extract<15:8>(v2055)
   t81 = extract<63:56>(v2054)
   t82 = extract<55:48>(v2054)
   t83 = extract<47:40>(v2054)
   t84 = extract<39:32>(v2054)
   t85 = extract<31:24>(v2054)
   t86 = extract<23:16>(v2054)
   t87 = extract<15:8>(v2054)
   t88 = extract<63:56>(v2051)
   t89 = extract<55:48>(v2051)
   t90 = extract<47:40>(v2051)
   t91 = extract<39:32>(v2051)
   t92 = extract<31:24>(v2051)
   t93 = extract<23:16>(v2051)
   t94 = extract<15:8>(v2051)
   t95 = extract<63:56>(v2247)
   t96 = extract<55:48>(v2247)
   t97 = extract<47:40>(v2247)
   t98 = extract<39:32>(v2247)
   t99 = extract<31:24>(v2247)
  t100 = extract<23:16>(v2247)
  t101 = extract<15:8>(v2247)
  t102 = extract<63:56>(v2058)
  t103 = extract<55:48>(v2058)
  t104 = extract<47:40>(v2058)
  t105 = extract<39:32>(v2058)
  t106 = extract<31:24>(v2058)
  t107 = extract<23:16>(v2058)
  t108 = extract<15:8>(v2058)
  t109 = extract<63:56>(v2053)
  t110 = extract<55:48>(v2053)
  t111 = extract<47:40>(v2053)
  t112 = extract<39:32>(v2053)
  t113 = extract<31:24>(v2053)
  t114 = extract<23:16>(v2053)
  t115 = extract<15:8>(v2053)
  t116 = extract<63:56>(v2057)
  t117 = extract<55:48>(v2057)
  t118 = extract<47:40>(v2057)
  t119 = extract<39:32>(v2057)
  t120 = extract<31:24>(v2057)
  t121 = extract<23:16>(v2057)
  t122 = extract<15:8>(v2057)
  t123 = extract<63:56>(v3211)
  t124 = extract<55:48>(v3211)
  t125 = extract<47:40>(v3211)
  t126 = extract<39:32>(v3211)
  t127 = extract<31:24>(v3211)
  t128 = extract<23:16>(v3211)
  t129 = extract<15:8>(v3211)
  t130 = extract<63:56>(v3224)
  t131 = extract<55:48>(v3224)
  t132 = extract<47:40>(v3224)
  t133 = extract<39:32>(v3224)
  t134 = extract<31:24>(v3224)
  t135 = extract<23:16>(v3224)
  t136 = extract<15:8>(v3224)
  t137 = extract<63:56>(v3276)
  t138 = extract<55:48>(v3276)
  t139 = extract<47:40>(v3276)
  t140 = extract<39:32>(v3276)
  t141 = extract<31:24>(v3276)
  t142 = extract<23:16>(v3276)
  t143 = extract<15:8>(v3276)
  t144 = extract<63:56>(v3289)
  t145 = extract<55:48>(v3289)
  t146 = extract<47:40>(v3289)
  t147 = extract<39:32>(v3289)
  t148 = extract<31:24>(v3289)
  t149 = extract<23:16>(v3289)
  t150 = extract<15:8>(v3289)
  t151 = extract<63:56>(v3315)
  t152 = extract<55:48>(v3315)
  t153 = extract<47:40>(v3315)
  t154 = extract<39:32>(v3315)
  t155 = extract<31:24>(v3315)
  t156 = extract<23:16>(v3315)
  t157 = extract<15:8>(v3315)
  t158 = extract<63:56>(v3328)
  t159 = extract<55:48>(v3328)
  t160 = extract<47:40>(v3328)
  t161 = extract<39:32>(v3328)
  t162 = extract<31:24>(v3328)
  t163 = extract<23:16>(v3328)
  t164 = extract<15:8>(v3328)
  t165 = extract<63:56>(v3341)
  t166 = extract<55:48>(v3341)
  t167 = extract<47:40>(v3341)
  t168 = extract<39:32>(v3341)
  t169 = extract<31:24>(v3341)
  t170 = extract<23:16>(v3341)
  t171 = extract<15:8>(v3341)
  t172 = extract<63:56>(v3369)
  t173 = extract<55:48>(v3369)
  t174 = extract<47:40>(v3369)
  t175 = extract<39:32>(v3369)
  t176 = extract<31:24>(v3369)
  t177 = extract<23:16>(v3369)
  t178 = extract<15:8>(v3369)
  t179 = extract<63:56>(v3382)
  t180 = extract<55:48>(v3382)
  t181 = extract<47:40>(v3382)
  t182 = extract<39:32>(v3382)
  t183 = extract<31:24>(v3382)
  t184 = extract<23:16>(v3382)
  t185 = extract<15:8>(v3382)
  t186 = extract<63:56>(v3397)
  t187 = extract<55:48>(v3397)
  t188 = extract<47:40>(v3397)
  t189 = extract<39:32>(v3397)
  t190 = extract<31:24>(v3397)
  t191 = extract<23:16>(v3397)
  t192 = extract<15:8>(v3397)
  t193 = extract<63:56>(v3354)
  t194 = extract<55:48>(v3354)
  t195 = extract<47:40>(v3354)
  t196 = extract<39:32>(v3354)
  t197 = extract<31:24>(v3354)
  t198 = extract<23:16>(v3354)
  t199 = extract<15:8>(v3354)
  t200 = extract<63:56>(v4840)
  t201 = extract<55:48>(v4840)
  t202 = extract<47:40>(v4840)
  t203 = extract<39:32>(v4840)
  t204 = extract<31:24>(v4840)
  t205 = extract<23:16>(v4840)
  t206 = extract<15:8>(v4840)
  t207 = extract<63:56>(v6872)
  t208 = extract<55:48>(v6872)
  t209 = extract<47:40>(v6872)
  t210 = extract<39:32>(v6872)
  t211 = extract<31:24>(v6872)
  t212 = extract<23:16>(v6872)
  t213 = extract<15:8>(v6872)
  t214 = extract<63:56>(v7328)
  t215 = extract<55:48>(v7328)
  t216 = extract<47:40>(v7328)
  t217 = extract<39:32>(v7328)
  t218 = extract<31:24>(v7328)
  t219 = extract<23:16>(v7328)
  t220 = extract<15:8>(v7328)
  t221 = extract<63:56>(v7659)
  t222 = extract<55:48>(v7659)
  t223 = extract<47:40>(v7659)
  t224 = extract<39:32>(v7659)
  t225 = extract<31:24>(v7659)
  t226 = extract<23:16>(v7659)
  t227 = extract<15:8>(v7659)
  t228 = extract<63:56>(v7869)
  t229 = extract<55:48>(v7869)
  t230 = extract<47:40>(v7869)
  t231 = extract<39:32>(v7869)
  t232 = extract<31:24>(v7869)
  t233 = extract<23:16>(v7869)
  t234 = extract<15:8>(v7869)
  t235 = extract<63:56>(v7965)
  t236 = extract<55:48>(v7965)
  t237 = extract<47:40>(v7965)
  t238 = extract<39:32>(v7965)
  t239 = extract<31:24>(v7965)
  t240 = extract<23:16>(v7965)
  t241 = extract<15:8>(v7965)
  t242 = extract<63:56>(v8274)
  t243 = extract<55:48>(v8274)
  t244 = extract<47:40>(v8274)
  t245 = extract<39:32>(v8274)
  t246 = extract<31:24>(v8274)
  t247 = extract<23:16>(v8274)
  t248 = extract<15:8>(v8274)
  t249 = extract<63:56>(v8326)
  t250 = extract<55:48>(v8326)
  t251 = extract<47:40>(v8326)
  t252 = extract<39:32>(v8326)
  t253 = extract<31:24>(v8326)
  t254 = extract<23:16>(v8326)
  t255 = extract<15:8>(v8326)
  t256 = extract<63:56>(v8363)
  t257 = extract<55:48>(v8363)
  t258 = extract<47:40>(v8363)
  t259 = extract<39:32>(v8363)
  t260 = extract<31:24>(v8363)
  t261 = extract<23:16>(v8363)
  t262 = extract<15:8>(v8363)
  t263 = extract<63:56>(v7698)
  t264 = extract<55:48>(v7698)
  t265 = extract<47:40>(v7698)
  t266 = extract<39:32>(v7698)
  t267 = extract<31:24>(v7698)
  t268 = extract<23:16>(v7698)
  t269 = extract<15:8>(v7698)
  t270 = extract<63:56>(v7855)
  t271 = extract<55:48>(v7855)
  t272 = extract<47:40>(v7855)
  t273 = extract<39:32>(v7855)
  t274 = extract<31:24>(v7855)
  t275 = extract<23:16>(v7855)
  t276 = extract<15:8>(v7855)
  t277 = extract<63:56>(v8398)
  t278 = extract<55:48>(v8398)
  t279 = extract<47:40>(v8398)
  t280 = extract<39:32>(v8398)
  t281 = extract<31:24>(v8398)
  t282 = extract<23:16>(v8398)
  t283 = extract<15:8>(v8398)
  t284 = extract<63:56>(v8424)
  t285 = extract<55:48>(v8424)
  t286 = extract<47:40>(v8424)
  t287 = extract<39:32>(v8424)
  t288 = extract<31:24>(v8424)
  t289 = extract<23:16>(v8424)
  t290 = extract<15:8>(v8424)
  t291 = extract<63:56>(v7998)
  t292 = extract<55:48>(v7998)
  t293 = extract<47:40>(v7998)
  t294 = extract<39:32>(v7998)
  t295 = extract<31:24>(v7998)
  t296 = extract<23:16>(v7998)
  t297 = extract<15:8>(v7998)
  t298 = extract<63:56>(v8618)
  t299 = extract<55:48>(v8618)
  t300 = extract<47:40>(v8618)
  t301 = extract<39:32>(v8618)
  t302 = extract<31:24>(v8618)
  t303 = extract<23:16>(v8618)
  t304 = extract<15:8>(v8618)
  t305 = extract<63:56>(v9119)
  t306 = extract<55:48>(v9119)
  t307 = extract<47:40>(v9119)
  t308 = extract<39:32>(v9119)
  t309 = extract<31:24>(v9119)
  t310 = extract<23:16>(v9119)
  t311 = extract<15:8>(v9119)
  t312 = extract<63:56>(v9123)
  t313 = extract<55:48>(v9123)
  t314 = extract<47:40>(v9123)
  t315 = extract<39:32>(v9123)
  t316 = extract<31:24>(v9123)
  t317 = extract<23:16>(v9123)
  t318 = extract<15:8>(v9123)
  t319 = extract<63:56>(v9139)
  t320 = extract<55:48>(v9139)
  t321 = extract<47:40>(v9139)
  t322 = extract<39:32>(v9139)
  t323 = extract<31:24>(v9139)
  t324 = extract<23:16>(v9139)
  t325 = extract<15:8>(v9139)
  t326 = extract<63:56>(v9097)
  t327 = extract<55:48>(v9097)
  t328 = extract<47:40>(v9097)
  t329 = extract<39:32>(v9097)
  t330 = extract<31:24>(v9097)
  t331 = extract<23:16>(v9097)
  t332 = extract<15:8>(v9097)
  t333 = extract<63:56>(v9131)
  t334 = extract<55:48>(v9131)
  t335 = extract<47:40>(v9131)
  t336 = extract<39:32>(v9131)
  t337 = extract<31:24>(v9131)
  t338 = extract<23:16>(v9131)
  t339 = extract<15:8>(v9131)
  t340 = -(v9255)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18178430c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812b7824: mov rbp, rsp
    rbp = v2770;

    // 0x1812b782e: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1812b7836: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1812b785e: mov rax, rdi
    rax = v2822;

    // 0x1812b7877: mov r10, r12
    r10 = v2673;

    // 0x1812b787a: mov r12, rsi
    r12 = v2794;

    // 0x1812b7881: mov r8, rdi
    r8 = v2858;

    // 0x1812b788f: mov rcx, r14
    rcx = v2873;

    // 0x1812b7895: mov rdi, rcx
    rdi = v2877;

    // 0x1812b78a8: mov rdi, rsi
    rdi = v2897;

    // 0x1812b78ab: imul rdi, r8
    rdi = v2905;

    // 0x1812b78de: mov rbx, r9
    rbx = v2958;

    // 0x1812b792a: sub rsi, r9
    rsi = v3042;

    // 0x1812b7931: add rdx, r9
    rdx = v3058;

    // 0x1812b7934: add rdx, rsi
    rdx = v3078;

    // 0x1812b797a: add r9, r8
    r9 = v3105;

    // 0x1812b7995: mov rdi, qword ptr [r10]
    rdi = v2710;

    // 0x1812b799f: mov rdi, qword ptr [r10 + 8]
    rdi = v2059;

    // 0x1812b79aa: mov rdi, qword ptr [r10 + 0x38]
    rdi = v2050;

    // 0x1812b79b2: mov rdi, qword ptr [r10 + 0x50]
    rdi = v2234;

    // 0x1812b79d0: mov rdi, qword ptr [r10 + 0x78]
    rdi = v2048;

    // 0x1812b79db: mov rdi, qword ptr [r10 + 0x80]
    rdi = v2049;

    // 0x1812b79f4: mov rdi, qword ptr [r10 + 0xa0]
    rdi = v2055;

    // 0x1812b7a02: mov rdi, qword ptr [r10 + 0xb8]
    rdi = v2054;

    // 0x1812b7a10: mov rdi, qword ptr [r10 + 0xc8]
    rdi = v2051;

    // 0x1812b7a1e: mov r15, qword ptr [r10 + 0xf0]
    r15 = v2247;

    // 0x1812b7a33: mov r11, qword ptr [r10 + 0x120]
    r11 = v2058;

    // 0x1812b7a41: mov rdi, qword ptr [r10 + 0x138]
    rdi = v2053;

    // 0x1812b7a4f: mov r9, qword ptr [r10 + 0x170]
    r9 = v2411;

    // 0x1812b7a56: mov rdi, qword ptr [r10 + 0x178]
    rdi = v2057;

    // 0x1812b7a79: mov rdi, r14
    rdi = v2873;

    // 0x1812b7a7c: sub rdi, r9
    rdi = v3425;

    // 0x1812b7a7f: mov rdx, rax
    rdx = v2824;

    // 0x1812b7a82: or rdx, rbx
    rdx = v2960;

    // 0x1812b7a97: mov r8, r9
    r8 = v3395;

    // 0x1812b7a9a: mov rax, r9
    rax = v3395;

    // 0x1812b7aac: mov r9, r8
    r9 = v3496;

    // 0x1812b7ab3: or rdi, r9
    rdi = v3461;

    // 0x1812b7ab6: mov r9, rax
    r9 = v3470;

    // 0x1812b7ae2: or r8, r10
    r8 = v3562;

    // 0x1812b7ae5: mov rdi, r14
    rdi = v2873;

    // 0x1812b7b04: mov rdi, r14
    rdi = v2873;

    // 0x1812b7b07: sub rdi, r15
    rdi = t1;

    // 0x1812b7b0a: mov r9, rdi
    r9 = v3630;

    // 0x1812b7b0d: sub r9, r8
    r9 = t2;

    // 0x1812b7b1a: add r10, r9
    r10 = t3;

    // 0x1812b7b21: add r8, r15
    r8 = t4;

    // 0x1812b7b24: add r8, r10
    r8 = v3662;

    // 0x1812b7b42: mov r9, rdi
    r9 = v3630;

    // 0x1812b7b45: sub r9, r8
    r9 = t5;

    // 0x1812b7b52: add r10, r9
    r10 = t6;

    // 0x1812b7b6d: lea r8, [rax + r15]
    r8 = t7;

    // 0x1812b7b75: mov r8, rdx
    r8 = v3437;

    // 0x1812b7bbe: mov r8, rdi
    r8 = v3630;

    // 0x1812b7bc1: sub r8, rsi
    r8 = t8;

    // 0x1812b7bce: add r9, r8
    r9 = t9;

    // 0x1812b7bd5: add rsi, r15
    rsi = t10;

    // 0x1812b7bd8: add rsi, r9
    rsi = v3869;

    // 0x1812b7c10: mov r8, rdi
    r8 = v3630;

    // 0x1812b7c13: sub r8, rsi
    r8 = t11;

    // 0x1812b7c20: add r9, r8
    r9 = t12;

    // 0x1812b7c27: add rsi, r15
    rsi = t13;

    // 0x1812b7c2e: add rsi, r9
    rsi = v3950;

    // 0x1812b7c66: sub rdi, rsi
    rdi = t14;

    // 0x1812b7c73: add r8, rdi
    r8 = t15;

    // 0x1812b7c7a: add rsi, r15
    rsi = t16;

    // 0x1812b7c7d: add rsi, r8
    rsi = v4040;

    // 0x1812b7cce: sub rcx, rdi
    rcx = v4122;

    // 0x1812b7ce1: add rsi, rdi
    rsi = v4148;

    // 0x1812b7ce4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3029;

    // 0x1812b7cec: add rsi, rdx
    rsi = v4156;

    // 0x1812b7d24: mov r8, r12
    r8 = v2856;

    // 0x1812b7d3b: add rdx, rax
    rdx = v4197;

    // 0x1812b7d7a: mov rax, r8
    rax = v4224;

    // 0x1812b7dcb: mov rax, qword ptr [rbp - 0x30]
    rax = v3302;

    // 0x1812b7dcf: mov rbx, rax
    rbx = v4401;

    // 0x1812b7dd2: xor rbx, r11
    rbx = v4399;

    // 0x1812b7dd9: mov rcx, rbx
    rcx = v4412;

    // 0x1812b7de0: mov r10, rbx
    r10 = v4412;

    // 0x1812b7e08: mov r14, rax
    r14 = v4401;

    // 0x1812b7e0b: xor r14, rbx
    r14 = v4462;

    // 0x1812b7e12: mov rcx, r14
    rcx = v4473;

    // 0x1812b7e19: mov rdi, r14
    rdi = v4473;

    // 0x1812b7e2d: mov r13, rax
    r13 = v4401;

    // 0x1812b7e30: xor r13, r15
    r13 = v4502;

    // 0x1812b7e37: mov rcx, r13
    rcx = v4513;

    // 0x1812b7e3e: mov rsi, r13
    rsi = v4513;

    // 0x1812b7e60: mov r14, rax
    r14 = v4401;

    // 0x1812b7e63: xor r14, rbx
    r14 = v4564;

    // 0x1812b7e6a: mov rcx, r14
    rcx = v4575;

    // 0x1812b7e71: mov r15, r14
    r15 = v4575;

    // 0x1812b7e82: mov rax, qword ptr [rbp - 0x10]
    rax = v3029;

    // 0x1812b7f13: mov rax, qword ptr [rbp - 0x60]
    rax = v2960;

    // 0x1812b7f1d: mov rsi, rcx
    rsi = v4789;

    // 0x1812b7f20: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3354;

    // 0x1812b7f3d: sub rdx, rcx
    rdx = t17;

    // 0x1812b7f40: add rdx, qword ptr [r8 + rdi]
    rdx = v4832;

    // 0x1812b7f55: mov r12, qword ptr [rbp - 0x38]
    r12 = v4224;

    // 0x1812b7f5c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4278;

    // 0x1812b7fc7: mov rdi, rdx
    rdi = v4963;

    // 0x1812b7fd4: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3470;

    // 0x1812b7fd8: mov rdx, rbx
    rdx = v4975;

    // 0x1812b7fdb: xor rdx, r8
    rdx = v4973;

    // 0x1812b7fe2: mov rcx, rdx
    rcx = v4986;

    // 0x1812b7fe9: mov rsi, rdx
    rsi = v4986;

    // 0x1812b7ff0: shr rsi, cl
    rsi = v5001;

    // 0x1812b8000: mov r10, rbx
    r10 = v4975;

    // 0x1812b8003: xor r10, r9
    r10 = v5022;

    // 0x1812b800a: mov rcx, r10
    rcx = v5033;

    // 0x1812b8011: mov r11, r10
    r11 = v5033;

    // 0x1812b8026: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3029;

    // 0x1812b806c: mov r9, rbx
    r9 = v4975;

    // 0x1812b806f: mov r8, rbx
    r8 = v4975;

    // 0x1812b8072: xor r9, rsi
    r9 = v5153;

    // 0x1812b8079: mov rcx, r9
    rcx = v5166;

    // 0x1812b8080: mov r10, r9
    r10 = v5166;

    // 0x1812b80b7: mov r10, rbx
    r10 = v4975;

    // 0x1812b80ba: xor r10, rsi
    r10 = v5242;

    // 0x1812b80c1: mov rcx, r10
    rcx = v5253;

    // 0x1812b80c8: mov rbx, r10
    rbx = v5253;

    // 0x1812b80f2: mov rbx, rsi
    rbx = v5324;

    // 0x1812b810f: mov rcx, rax
    rcx = v5350;

    // 0x1812b8112: or rcx, qword ptr [rbp - 0xe8]
    rcx = v2822;

    // 0x1812b8120: or rcx, rdi
    rcx = v5140;

    // 0x1812b8126: or rcx, rdx
    rcx = v5390;

    // 0x1812b8129: or rcx, qword ptr [rbp - 0x58]
    rcx = v5397;

    // 0x1812b812d: mov rax, qword ptr [rbp - 0xa0]
    rax = v3356;

    // 0x1812b8134: imul rcx, rax
    rcx = v5411;

    // 0x1812b8138: mov rdx, rcx
    rdx = v5413;

    // 0x1812b814c: mov rcx, rax
    rcx = v5411;

    // 0x1812b816b: mov rax, qword ptr [rbp - 0x20]
    rax = v4629;

    // 0x1812b818d: add rdx, qword ptr [r13 + rcx]
    rdx = v5444;

    // 0x1812b81a6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4278;

    // 0x1812b81ba: mov r13, rax
    r13 = v5535;

    // 0x1812b81d7: mov rdx, r8
    rdx = v5157;

    // 0x1812b81da: mov rdi, r8
    rdi = v5157;

    // 0x1812b81dd: xor rdi, rax
    rdi = v5562;

    // 0x1812b81e4: mov rcx, rdi
    rcx = v5575;

    // 0x1812b81eb: mov r10, rdi
    r10 = v5575;

    // 0x1812b8209: mov r15, r10
    r15 = v5621;

    // 0x1812b8216: mov rdi, rdx
    rdi = v5564;

    // 0x1812b8219: xor rdi, rsi
    rdi = v5627;

    // 0x1812b8220: mov rcx, rdi
    rcx = v5638;

    // 0x1812b8227: mov rax, rdi
    rax = v5638;

    // 0x1812b823e: mov r14, rdx
    r14 = v5564;

    // 0x1812b8241: xor r14, r10
    r14 = v5674;

    // 0x1812b8248: mov rcx, r14
    rcx = v5685;

    // 0x1812b824f: mov rdi, r14
    rdi = v5685;

    // 0x1812b8271: mov r10, rdx
    r10 = v5564;

    // 0x1812b8274: xor r10, rsi
    r10 = v5736;

    // 0x1812b827b: mov rcx, r10
    rcx = v5747;

    // 0x1812b8282: mov r14, r10
    r14 = v5747;

    // 0x1812b82b0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3029;

    // 0x1812b82f4: mov r14, rdx
    r14 = v5564;

    // 0x1812b82f7: mov r8, rdx
    r8 = v5564;

    // 0x1812b82fa: xor r14, r10
    r14 = v5888;

    // 0x1812b8301: mov rcx, r14
    rcx = v5901;

    // 0x1812b8308: mov r15, r14
    r15 = v5901;

    // 0x1812b833b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2858;

    // 0x1812b834e: sub rax, rdi
    rax = v5995;

    // 0x1812b835b: imul rax, rcx
    rax = v5997;

    // 0x1812b837b: xor r8, rsi
    r8 = v6058;

    // 0x1812b8382: mov rcx, r8
    rcx = v6067;

    // 0x1812b8389: mov rdx, r8
    rdx = v6067;

    // 0x1812b83a4: add rax, rdi
    rax = v6018;

    // 0x1812b83a7: mov rcx, rdx
    rcx = v6107;

    // 0x1812b83c8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3302;

    // 0x1812b83cc: xor rdi, rdx
    rdi = v6157;

    // 0x1812b83d3: mov rcx, rdi
    rcx = v6168;

    // 0x1812b83da: mov r8, rdi
    r8 = v6168;

    // 0x1812b83e4: add rsi, rax
    rsi = v6125;

    // 0x1812b83f6: mov rax, rsi
    rax = v6197;

    // 0x1812b8411: mov r11, rax
    r11 = v6236;

    // 0x1812b8414: sub r11, r14
    r11 = v6258;

    // 0x1812b842c: add r14, r15
    r14 = v6286;

    // 0x1812b842f: sub rax, r14
    rax = v6236;

    // 0x1812b8449: mov r9, qword ptr [rbp - 0x20]
    r9 = v5482;

    // 0x1812b844d: mov rdi, r9
    rdi = v6318;

    // 0x1812b8450: xor rdi, rax
    rdi = v6316;

    // 0x1812b8457: mov rcx, rdi
    rcx = v6329;

    // 0x1812b845e: mov rdx, rdi
    rdx = v6329;

    // 0x1812b8475: mov r10, r9
    r10 = v6318;

    // 0x1812b8478: xor r10, rdi
    r10 = v6365;

    // 0x1812b847f: mov rcx, r10
    rcx = v6376;

    // 0x1812b8486: mov r13, r10
    r13 = v6376;

    // 0x1812b849b: mov rax, qword ptr [rbp - 0x38]
    rax = v4224;

    // 0x1812b84a1: mov r8, qword ptr [rbp - 0x10]
    r8 = v3029;

    // 0x1812b84c8: mov r10, rax
    r10 = v6474;

    // 0x1812b84d9: mov rdi, r9
    rdi = v6318;

    // 0x1812b84dc: xor rdi, rax
    rdi = v6489;

    // 0x1812b84e3: mov rcx, rdi
    rcx = v6500;

    // 0x1812b84ea: mov r13, rdi
    r13 = v6500;

    // 0x1812b851b: mov rdi, r9
    rdi = v6318;

    // 0x1812b851e: xor rdi, rbx
    rdi = v6563;

    // 0x1812b8525: mov rcx, rdi
    rcx = v6574;

    // 0x1812b852c: mov r13, rdi
    r13 = v6574;

    // 0x1812b8566: xor r9, r10
    r9 = v6656;

    // 0x1812b856d: mov rcx, r9
    rcx = v6665;

    // 0x1812b8574: mov r13, r9
    r13 = v6665;

    // 0x1812b857b: shr r13, cl
    r13 = v6680;

    // 0x1812b8592: sub r11, r15
    r11 = v6723;

    // 0x1812b8595: sub r11, r12
    r11 = v6731;

    // 0x1812b85ac: add rsi, r14
    rsi = v6757;

    // 0x1812b85af: add rsi, r12
    rsi = v6765;

    // 0x1812b85d0: add rcx, rax
    rcx = v6783;

    // 0x1812b85da: mov rax, qword ptr [rbp - 0x180]
    rax = v3211;

    // 0x1812b85e1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5469;

    // 0x1812b85e8: sub rcx, rax
    rcx = t18;

    // 0x1812b85eb: mov r10, qword ptr [rbp - 0x18]
    r10 = v6433;

    // 0x1812b85ef: or r10, rdx
    r10 = v6793;

    // 0x1812b85f6: mov rdi, r10
    rdi = v6848;

    // 0x1812b85fd: add rcx, rax
    rcx = v6834;

    // 0x1812b8611: mov r14, qword ptr [rbp - 0x70]
    r14 = v3224;

    // 0x1812b8615: imul rax, r14
    rax = t19;

    // 0x1812b8619: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3412;

    // 0x1812b8620: sub r14, rsi
    r14 = v6893;

    // 0x1812b8623: mov r11, qword ptr [rbp - 0x80]
    r11 = v5962;

    // 0x1812b8627: mov rcx, r11
    rcx = v6909;

    // 0x1812b862e: mov r15, qword ptr [rbp - 0x40]
    r15 = v6040;

    // 0x1812b8632: mov rdx, r15
    rdx = v6917;

    // 0x1812b8635: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6005;

    // 0x1812b863c: or rdx, r13
    rdx = v6921;

    // 0x1812b863f: add rsi, rcx
    rsi = v6913;

    // 0x1812b8642: mov r9, qword ptr [rbp - 0x50]
    r9 = v3470;

    // 0x1812b8646: sub r9, rsi
    r9 = v6938;

    // 0x1812b864d: add rcx, r9
    rcx = v6948;

    // 0x1812b8650: sub r14, rcx
    r14 = v6901;

    // 0x1812b8653: sub rax, rsi
    rax = v6895;

    // 0x1812b865a: sub rax, r9
    rax = v6968;

    // 0x1812b865d: mov rdx, r14
    rdx = v6960;

    // 0x1812b8660: mov r10, qword ptr [rbp - 0x88]
    r10 = v5350;

    // 0x1812b866b: add rcx, rdx
    rcx = v6990;

    // 0x1812b866e: sub rax, rdx
    rax = v6978;

    // 0x1812b8671: sub r14, rdx
    r14 = v6960;

    // 0x1812b8674: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4789;

    // 0x1812b867c: add rcx, rax
    rcx = v7020;

    // 0x1812b867f: sub r14, rax
    r14 = v7010;

    // 0x1812b8686: add r14, rcx
    r14 = v7024;

    // 0x1812b8697: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3263;

    // 0x1812b869e: sub r9, rdi
    r9 = v7065;

    // 0x1812b86a6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3250;

    // 0x1812b86aa: sbb rcx, rdx
    rcx = v7077;

    // 0x1812b86b1: mov r12, qword ptr [rbp - 0x10]
    r12 = v3029;

    // 0x1812b86bc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6474;

    // 0x1812b86c5: mov r12, qword ptr [rbp - 0x38]
    r12 = v4224;

    // 0x1812b86d2: mov rax, qword ptr [rbp - 0x60]
    rax = v2960;

    // 0x1812b86e5: add r9, rdi
    r9 = v7067;

    // 0x1812b8705: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3276;

    // 0x1812b870c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3328;

    // 0x1812b8713: sub rdx, rdi
    rdx = t20;

    // 0x1812b8716: mov rax, r11
    rax = v6909;

    // 0x1812b871d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3354;

    // 0x1812b8721: add r14, rcx
    r14 = v7235;

    // 0x1812b8724: sub rcx, rdi
    rcx = t21;

    // 0x1812b8727: sub rcx, rax
    rcx = v7245;

    // 0x1812b872a: sub rdx, rax
    rdx = v7221;

    // 0x1812b872d: add rax, rdi
    rax = v7219;

    // 0x1812b8730: mov r12, r13
    r12 = v6921;

    // 0x1812b8733: imul rcx, r13
    rcx = v7253;

    // 0x1812b8737: add rax, rcx
    rax = t22;

    // 0x1812b873a: sub rdx, rcx
    rdx = t23;

    // 0x1812b873d: mov rcx, r10
    rcx = v6988;

    // 0x1812b8740: or rcx, rbx
    rcx = v7018;

    // 0x1812b8743: or rcx, r15
    rcx = v6917;

    // 0x1812b8746: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6848;

    // 0x1812b874a: or rcx, rdi
    rcx = v7315;

    // 0x1812b8751: add rdx, rax
    rdx = v7283;

    // 0x1812b8765: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3289;

    // 0x1812b876c: imul rcx, rax
    rcx = t24;

    // 0x1812b8770: mov r8, qword ptr [rbp - 0x50]
    r8 = v3470;

    // 0x1812b8774: sub rax, r8
    rax = v7349;

    // 0x1812b8777: mov rdx, r11
    rdx = v6909;

    // 0x1812b8788: mov r11, qword ptr [rbp - 0x190]
    r11 = v4197;

    // 0x1812b8797: sub r11, r9
    r11 = v7373;

    // 0x1812b879a: imul r11, r13
    r11 = v7381;

    // 0x1812b879e: add rdx, r11
    rdx = v7389;

    // 0x1812b87a1: sub rax, rdx
    rax = t25;

    // 0x1812b87a4: sub rsi, r9
    rsi = v7375;

    // 0x1812b87aa: sub rcx, r9
    rcx = v7351;

    // 0x1812b87ad: sub rcx, r11
    rcx = t26;

    // 0x1812b87b0: add r11, r9
    r11 = v7389;

    // 0x1812b87b7: sub rax, rsi
    rax = v7401;

    // 0x1812b87ba: sub rcx, rsi
    rcx = v7433;

    // 0x1812b87bd: add r11, rsi
    r11 = v7441;

    // 0x1812b87c0: mov rdx, rax
    rdx = v7453;

    // 0x1812b87c7: sub rcx, rdx
    rcx = v7461;

    // 0x1812b87ca: sub rax, rdx
    rax = v7453;

    // 0x1812b87cd: add r11, rdx
    r11 = v7469;

    // 0x1812b87d4: sub rax, rcx
    rax = v7491;

    // 0x1812b87d7: add r11, rcx
    r11 = v7499;

    // 0x1812b87de: add r11, rax
    r11 = v7519;

    // 0x1812b87e1: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4750;

    // 0x1812b87ef: mov rax, qword ptr [rbp - 0x170]
    rax = v4692;

    // 0x1812b87f9: or rax, qword ptr [rbp - 0x1d0]
    rax = v7550;

    // 0x1812b8800: or rax, rdi
    rax = v7557;

    // 0x1812b8803: mov rcx, rax
    rcx = v7564;

    // 0x1812b8810: imul rax, rcx
    rax = v7573;

    // 0x1812b882a: mov rax, qword ptr [rbp - 0x128]
    rax = v5365;

    // 0x1812b8831: or rax, rbx
    rax = v7018;

    // 0x1812b8834: or rax, qword ptr [rbp - 0xd0]
    rax = v5140;

    // 0x1812b8842: or rax, qword ptr [rbp - 0xc8]
    rax = v7620;

    // 0x1812b8849: or rax, rdi
    rax = v7627;

    // 0x1812b884c: mov rcx, rax
    rcx = v7634;

    // 0x1812b8859: imul rax, rcx
    rax = v7643;

    // 0x1812b886a: imul rcx, qword ptr [rbp - 0x1b8]
    rcx = v3315;

    // 0x1812b887d: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5091;

    // 0x1812b8888: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5814;

    // 0x1812b8893: mov rax, qword ptr [rbp - 0xe0]
    rax = v3328;

    // 0x1812b889a: sub r8, rax
    r8 = t27;

    // 0x1812b88a1: add r8, rax
    r8 = v7684;

    // 0x1812b88ae: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3341;

    // 0x1812b88b5: imul r9, rdx
    r9 = t28;

    // 0x1812b88b9: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3369;

    // 0x1812b88c0: sub rdx, rcx
    rdx = t29;

    // 0x1812b88c3: mov r13, qword ptr [rbp - 0x80]
    r13 = v5962;

    // 0x1812b88cb: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3722;

    // 0x1812b88d2: sub rsi, rcx
    rsi = t30;

    // 0x1812b88d5: sub rsi, r13
    rsi = v7732;

    // 0x1812b88d8: imul rsi, r12
    rsi = v7740;

    // 0x1812b88dc: lea rax, [rcx + r13]
    rax = v7714;

    // 0x1812b88e0: add r13, rsi
    r13 = v7748;

    // 0x1812b88e3: sub rdx, r13
    rdx = t31;

    // 0x1812b88e6: sub r9, rax
    r9 = t32;

    // 0x1812b88e9: add rax, rsi
    rax = t33;

    // 0x1812b88ec: sub r9, rsi
    r9 = t34;

    // 0x1812b88ef: or r15, r10
    r15 = v6988;

    // 0x1812b88f6: add rax, r15
    rax = v7778;

    // 0x1812b88f9: sub r9, r15
    r9 = v7786;

    // 0x1812b88fc: sub rdx, r15
    rdx = v7762;

    // 0x1812b88ff: mov r10, qword ptr [rbp - 0x58]
    r10 = v4789;

    // 0x1812b8907: add rax, r9
    rax = v7805;

    // 0x1812b890a: sub rdx, r9
    rdx = v7821;

    // 0x1812b8911: add rdx, rax
    rdx = v7835;

    // 0x1812b8914: mov rax, qword ptr [rbp - 0xa8]
    rax = v4840;

    // 0x1812b891f: add rax, r14
    rax = v7237;

    // 0x1812b893e: mov rsi, rax
    rsi = v7897;

    // 0x1812b8959: mov rsi, rax
    rsi = v7916;

    // 0x1812b895c: mov rax, qword ptr [rbp - 0x98]
    rax = v5495;

    // 0x1812b8967: add rax, rsi
    rax = v7924;

    // 0x1812b8971: mov rax, qword ptr [rbp - 0x20]
    rax = v5482;

    // 0x1812b8975: sub rax, rcx
    rax = t35;

    // 0x1812b897c: add rax, rcx
    rax = v7714;

    // 0x1812b8983: mov rax, qword ptr [rbp - 0x1d8]
    rax = v3382;

    // 0x1812b898a: sub rbx, rax
    rbx = t36;

    // 0x1812b8991: add rbx, rax
    rbx = v7984;

    // 0x1812b8994: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5328;

    // 0x1812b89a2: mov rax, qword ptr [rbp - 0x38]
    rax = v4224;

    // 0x1812b89a8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2822;

    // 0x1812b89b1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5229;

    // 0x1812b89c1: mov rax, qword ptr [rbp - 0x60]
    rax = v7147;

    // 0x1812b89c8: mov r14, r10
    r14 = v7829;

    // 0x1812b89cf: or r9, rax
    r9 = v8053;

    // 0x1812b89d2: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v3179;

    // 0x1812b89ea: add rax, qword ptr [rbp - 0x1f0]
    rax = v3105;

    // 0x1812b8a02: sub rax, r9
    rax = v8083;

    // 0x1812b8a05: sbb rdi, r12
    rdi = v8095;

    // 0x1812b8a08: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7127;

    // 0x1812b8a14: add r9, qword ptr [rbp - 0x1b0]
    r9 = v3773;

    // 0x1812b8a22: add r9, rax
    r9 = v8125;

    // 0x1812b8a2d: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3412;

    // 0x1812b8a3f: mov r13, rsi
    r13 = v8163;

    // 0x1812b8a59: or r15, r13
    r15 = v8176;

    // 0x1812b8a62: mov rax, qword ptr [rbp - 0x138]
    rax = v5829;

    // 0x1812b8a74: mov r10, qword ptr [rbp - 0x200]
    r10 = v2854;

    // 0x1812b8a7b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6815;

    // 0x1812b8a85: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6872;

    // 0x1812b8a90: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7044;

    // 0x1812b8a98: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7173;

    // 0x1812b8aa0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7192;

    // 0x1812b8aa8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7328;

    // 0x1812b8aba: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7589;

    // 0x1812b8ac5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7659;

    // 0x1812b8ade: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7869;

    // 0x1812b8aec: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7932;

    // 0x1812b8afa: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7965;

    // 0x1812b8b33: or rax, rcx
    rax = v8480;

    // 0x1812b8b40: imul rcx, rax
    rcx = v8503;

    // 0x1812b8b4e: imul rdx, rax
    rdx = v8509;

    // 0x1812b8b52: mov rax, qword ptr [rbp - 0x50]
    rax = v3470;

    // 0x1812b8b56: sub rcx, rax
    rcx = v8505;

    // 0x1812b8b59: mov r8, qword ptr [rbp - 0x88]
    r8 = v5350;

    // 0x1812b8b64: sub rdx, rax
    rdx = v8511;

    // 0x1812b8b67: sub rdx, rcx
    rdx = v8531;

    // 0x1812b8b6a: mov rbx, r14
    rbx = v8060;

    // 0x1812b8b71: add rdx, rcx
    rdx = v8527;

    // 0x1812b8b74: add rax, rdx
    rax = v8553;

    // 0x1812b8b7a: mov r14, qword ptr [rbp - 0x18]
    r14 = v6848;

    // 0x1812b8b82: add rdx, rax
    rdx = v8561;

    // 0x1812b8b8c: mov rax, qword ptr [rbp - 0x208]
    rax = v3397;

    // 0x1812b8b93: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5456;

    // 0x1812b8b9a: sub rcx, rax
    rcx = t37;

    // 0x1812b8ba1: add rcx, rax
    rcx = v8602;

    // 0x1812b8bab: mov rax, qword ptr [rbp - 0x150]
    rax = v5844;

    // 0x1812b8bb2: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6107;

    // 0x1812b8bc9: mov r9, qword ptr [rbp - 0x40]
    r9 = v6040;

    // 0x1812b8bd1: add rcx, rax
    rcx = v8637;

    // 0x1812b8be5: add rax, rcx
    rax = v8665;

    // 0x1812b8be8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6216;

    // 0x1812b8c03: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3198;

    // 0x1812b8c0a: sub rdi, rcx
    rdi = v8719;

    // 0x1812b8c20: add rax, rcx
    rax = v8755;

    // 0x1812b8c34: add rcx, rdx
    rcx = v8773;

    // 0x1812b8c79: mov r11, qword ptr [rbp - 0x210]
    r11 = v3237;

    // 0x1812b8c90: add rcx, rax
    rcx = v8860;

    // 0x1812b8ca4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5962;

    // 0x1812b8cc4: add rcx, rdx
    rcx = v8901;

    // 0x1812b8cc7: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v8903;

    // 0x1812b8ce3: sub rdx, rsi
    rdx = v8915;

    // 0x1812b8cf7: sub rdx, rdi
    rdx = v8937;

    // 0x1812b8d0b: sub rdx, r8
    rdx = v8959;

    // 0x1812b8d1f: add rax, r11
    rax = v8848;

    // 0x1812b8d25: add rax, rsi
    rax = v9011;

    // 0x1812b8d28: add rax, rdi
    rax = v9019;

    // 0x1812b8d2b: add rax, r8
    rax = v9027;

    // 0x1812b8d2e: add rax, r9
    rax = v9035;

    // 0x1812b8d41: mov r12, r10
    r12 = v8259;

    // 0x1812b8d4b: pop rbp
    rbp = v2057;

    // 0x1803fb4a5: mov rsp, r12
    rsp = v9069;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8274;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8287;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8326;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7531;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8350;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8363;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7698;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7855;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8398;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8411;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8424;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7998;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8583;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8618;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800e0ae1: mov rdi, r9
    rdi = v9125;

    // 0x1800e0ae4: mov rsi, r8
    rsi = v9103;

    // 0x1800e0ae7: mov r14, rdx
    r14 = v9113;

    // 0x1800e0aea: mov rbx, rcx
    rbx = v9111;

    // 0x1800e0afb: mov r12, rdx
    r12 = v9265;

    // 0x1800e0b02: mov rcx, rdx
    rcx = v9265;

    // 0x1800e0b13: xor r12, r14
    r12 = 0x978c01ffb0df666e;

    // 0x1800e0b1d: mov r8, rdx
    r8 = v9314;

    // 0x1800e0b20: sub r8, rax
    r8 = v9316;

    // 0x1800e0b2d: imul r9, r12
    r9 = 0xca0374674064a2ac;

    // 0x1800e0b4a: shl rdi, cl
    rdi = t38;

    // 0x1800e0b68: xor rcx, rax
    rcx = 0xc8b03c3dccc85504;

    // 0x1800e0b75: imul rax, r12
    rax = 0x9283dc57e9cb96c6;

    // 0x1800e0b80: sub r8, rax
    r8 = 0x4b66c9805d295b3c;

    // 0x1800e0b83: mov rdx, rdi
    rdx = v9357;

    // 0x1800e0b86: call r8
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t39;
    *(uint8_t*)0x7fff001fee4e = t40;
    *(uint8_t*)0x7fff001fee4d = t41;
    *(uint8_t*)0x7fff001fee4c = t42;
    *(uint8_t*)0x7fff001fee4b = t43;
    *(uint8_t*)0x7fff001fee4a = t44;
    *(uint8_t*)0x7fff001fee49 = t45;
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
    *(uint8_t*)0x7fff001fee7f = t46;
    *(uint8_t*)0x7fff001fee7e = t47;
    *(uint8_t*)0x7fff001fee7d = t48;
    *(uint8_t*)0x7fff001fee7c = t49;
    *(uint8_t*)0x7fff001fee7b = t50;
    *(uint8_t*)0x7fff001fee7a = t51;
    *(uint8_t*)0x7fff001fee79 = t52;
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
    *(uint8_t*)0x7fff001fee27 = t53;
    *(uint8_t*)0x7fff001fee26 = t54;
    *(uint8_t*)0x7fff001fee25 = t55;
    *(uint8_t*)0x7fff001fee24 = t56;
    *(uint8_t*)0x7fff001fee23 = t57;
    *(uint8_t*)0x7fff001fee22 = t58;
    *(uint8_t*)0x7fff001fee21 = t59;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t60;
    *(uint8_t*)0x7fff001feebe = t61;
    *(uint8_t*)0x7fff001feebd = t62;
    *(uint8_t*)0x7fff001feebc = t63;
    *(uint8_t*)0x7fff001feebb = t64;
    *(uint8_t*)0x7fff001feeba = t65;
    *(uint8_t*)0x7fff001feeb9 = t66;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t67;
    *(uint8_t*)0x7fff001feec6 = t68;
    *(uint8_t*)0x7fff001feec5 = t69;
    *(uint8_t*)0x7fff001feec4 = t70;
    *(uint8_t*)0x7fff001feec3 = t71;
    *(uint8_t*)0x7fff001feec2 = t72;
    *(uint8_t*)0x7fff001feec1 = t73;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t74;
    *(uint8_t*)0x7fff001feee6 = t75;
    *(uint8_t*)0x7fff001feee5 = t76;
    *(uint8_t*)0x7fff001feee4 = t77;
    *(uint8_t*)0x7fff001feee3 = t78;
    *(uint8_t*)0x7fff001feee2 = t79;
    *(uint8_t*)0x7fff001feee1 = t80;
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
    *(uint8_t*)0x7fff001feeff = t81;
    *(uint8_t*)0x7fff001feefe = t82;
    *(uint8_t*)0x7fff001feefd = t83;
    *(uint8_t*)0x7fff001feefc = t84;
    *(uint8_t*)0x7fff001feefb = t85;
    *(uint8_t*)0x7fff001feefa = t86;
    *(uint8_t*)0x7fff001feef9 = t87;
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
    *(uint8_t*)0x7fff001fef0f = t88;
    *(uint8_t*)0x7fff001fef0e = t89;
    *(uint8_t*)0x7fff001fef0d = t90;
    *(uint8_t*)0x7fff001fef0c = t91;
    *(uint8_t*)0x7fff001fef0b = t92;
    *(uint8_t*)0x7fff001fef0a = t93;
    *(uint8_t*)0x7fff001fef09 = t94;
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
    *(uint8_t*)0x7fff001fef37 = t95;
    *(uint8_t*)0x7fff001fef36 = t96;
    *(uint8_t*)0x7fff001fef35 = t97;
    *(uint8_t*)0x7fff001fef34 = t98;
    *(uint8_t*)0x7fff001fef33 = t99;
    *(uint8_t*)0x7fff001fef32 = t100;
    *(uint8_t*)0x7fff001fef31 = t101;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t102;
    *(uint8_t*)0x7fff001fef66 = t103;
    *(uint8_t*)0x7fff001fef65 = t104;
    *(uint8_t*)0x7fff001fef64 = t105;
    *(uint8_t*)0x7fff001fef63 = t106;
    *(uint8_t*)0x7fff001fef62 = t107;
    *(uint8_t*)0x7fff001fef61 = t108;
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
    *(uint8_t*)0x7fff001fef7f = t109;
    *(uint8_t*)0x7fff001fef7e = t110;
    *(uint8_t*)0x7fff001fef7d = t111;
    *(uint8_t*)0x7fff001fef7c = t112;
    *(uint8_t*)0x7fff001fef7b = t113;
    *(uint8_t*)0x7fff001fef7a = t114;
    *(uint8_t*)0x7fff001fef79 = t115;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t116;
    *(uint8_t*)0x7fff001fefbe = t117;
    *(uint8_t*)0x7fff001fefbd = t118;
    *(uint8_t*)0x7fff001fefbc = t119;
    *(uint8_t*)0x7fff001fefbb = t120;
    *(uint8_t*)0x7fff001fefba = t121;
    *(uint8_t*)0x7fff001fefb9 = t122;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f65d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18178431d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18178432e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812b7823: push rbp
    *(uint8_t*)0x7fff001fee37 = t116;
    *(uint8_t*)0x7fff001fee36 = t117;
    *(uint8_t*)0x7fff001fee35 = t118;
    *(uint8_t*)0x7fff001fee34 = t119;
    *(uint8_t*)0x7fff001fee33 = t120;
    *(uint8_t*)0x7fff001fee32 = t121;
    *(uint8_t*)0x7fff001fee31 = t122;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812b7857: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1711c34902e57643;

    // 0x1812b7861: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2822;

    // 0x1812b7874: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1711c34902e57644;

    // 0x1812b7884: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2858;

    // 0x1812b78bc: cmp r12, r8
    *(bytes<0>*)<sym> = 0xe6abe28029c4437b;

    // 0x1812b78c3: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v2928;

    // 0x1812b78d7: cmp r12, r8
    *(bytes<0>*)<sym> = 0xe6abe28029c4437c;

    // 0x1812b7905: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2960;

    // 0x1812b7916: cmp r12, r8
    *(bytes<0>*)<sym> = 0xa4d81c26489671d0;

    // 0x1812b791d: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3029;

    // 0x1812b7951: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3105;

    // 0x1812b7965: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3126;

    // 0x1812b796c: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x7f;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x1f;
    *(uint8_t*)0x7fff001fec31 = 0xee;
    *(uint64_t*)0x7fff001fec30 = v2854;

    // 0x1812b797d: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3158;

    // 0x1812b798e: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3179;

    // 0x1812b7998: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xc;
    *(uint8_t*)0x7fff001fed46 = 0xbc;
    *(uint8_t*)0x7fff001fed45 = 0x54;
    *(uint8_t*)0x7fff001fed44 = 0x85;
    *(uint8_t*)0x7fff001fed43 = 0xdc;
    *(uint8_t*)0x7fff001fed42 = 0xc4;
    *(uint8_t*)0x7fff001fed41 = 0x1f;
    *(uint64_t*)0x7fff001fed40 = v3198;

    // 0x1812b79a3: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t123;
    *(uint8_t*)0x7fff001fecb6 = t124;
    *(uint8_t*)0x7fff001fecb5 = t125;
    *(uint8_t*)0x7fff001fecb4 = t126;
    *(uint8_t*)0x7fff001fecb3 = t127;
    *(uint8_t*)0x7fff001fecb2 = t128;
    *(uint8_t*)0x7fff001fecb1 = t129;
    *(uint64_t*)0x7fff001fecb0 = v3211;

    // 0x1812b79ae: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t130;
    *(uint8_t*)0x7fff001fedc6 = t131;
    *(uint8_t*)0x7fff001fedc5 = t132;
    *(uint8_t*)0x7fff001fedc4 = t133;
    *(uint8_t*)0x7fff001fedc3 = t134;
    *(uint8_t*)0x7fff001fedc2 = t135;
    *(uint8_t*)0x7fff001fedc1 = t136;
    *(uint64_t*)0x7fff001fedc0 = v3224;

    // 0x1812b79b6: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint8_t*)0x7fff001fec23 = 0x7f;
    *(uint8_t*)0x7fff001fec22 = 0xff;
    *(uint8_t*)0x7fff001fec21 = 0xb6;
    *(uint64_t*)0x7fff001fec20 = v3237;

    // 0x1812b79c1: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3250;

    // 0x1812b79c9: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3263;

    // 0x1812b79d4: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t137;
    *(uint8_t*)0x7fff001fed86 = t138;
    *(uint8_t*)0x7fff001fed85 = t139;
    *(uint8_t*)0x7fff001fed84 = t140;
    *(uint8_t*)0x7fff001fed83 = t141;
    *(uint8_t*)0x7fff001fed82 = t142;
    *(uint8_t*)0x7fff001fed81 = t143;
    *(uint64_t*)0x7fff001fed80 = v3276;

    // 0x1812b79e2: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t144;
    *(uint8_t*)0x7fff001fec8e = t145;
    *(uint8_t*)0x7fff001fec8d = t146;
    *(uint8_t*)0x7fff001fec8c = t147;
    *(uint8_t*)0x7fff001fec8b = t148;
    *(uint8_t*)0x7fff001fec8a = t149;
    *(uint8_t*)0x7fff001fec89 = t150;
    *(uint64_t*)0x7fff001fec88 = v3289;

    // 0x1812b79f0: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3302;

    // 0x1812b79fb: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = t151;
    *(uint8_t*)0x7fff001fec7e = t152;
    *(uint8_t*)0x7fff001fec7d = t153;
    *(uint8_t*)0x7fff001fec7c = t154;
    *(uint8_t*)0x7fff001fec7b = t155;
    *(uint8_t*)0x7fff001fec7a = t156;
    *(uint8_t*)0x7fff001fec79 = t157;
    *(uint64_t*)0x7fff001fec78 = v3315;

    // 0x1812b7a09: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t158;
    *(uint8_t*)0x7fff001fed56 = t159;
    *(uint8_t*)0x7fff001fed55 = t160;
    *(uint8_t*)0x7fff001fed54 = t161;
    *(uint8_t*)0x7fff001fed53 = t162;
    *(uint8_t*)0x7fff001fed52 = t163;
    *(uint8_t*)0x7fff001fed51 = t164;
    *(uint64_t*)0x7fff001fed50 = v3328;

    // 0x1812b7a17: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t165;
    *(uint8_t*)0x7fff001fec6e = t166;
    *(uint8_t*)0x7fff001fec6d = t167;
    *(uint8_t*)0x7fff001fec6c = t168;
    *(uint8_t*)0x7fff001fec6b = t169;
    *(uint8_t*)0x7fff001fec6a = t170;
    *(uint8_t*)0x7fff001fec69 = t171;
    *(uint64_t*)0x7fff001fec68 = v3341;

    // 0x1812b7a2c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3356;

    // 0x1812b7a3a: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = t172;
    *(uint8_t*)0x7fff001fec9e = t173;
    *(uint8_t*)0x7fff001fec9d = t174;
    *(uint8_t*)0x7fff001fec9c = t175;
    *(uint8_t*)0x7fff001fec9b = t176;
    *(uint8_t*)0x7fff001fec9a = t177;
    *(uint8_t*)0x7fff001fec99 = t178;
    *(uint64_t*)0x7fff001fec98 = v3369;

    // 0x1812b7a48: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = t179;
    *(uint8_t*)0x7fff001fec5e = t180;
    *(uint8_t*)0x7fff001fec5d = t181;
    *(uint8_t*)0x7fff001fec5c = t182;
    *(uint8_t*)0x7fff001fec5b = t183;
    *(uint8_t*)0x7fff001fec5a = t184;
    *(uint8_t*)0x7fff001fec59 = t185;
    *(uint64_t*)0x7fff001fec58 = v3382;

    // 0x1812b7a5d: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t186;
    *(uint8_t*)0x7fff001fec2e = t187;
    *(uint8_t*)0x7fff001fec2d = t188;
    *(uint8_t*)0x7fff001fec2c = t189;
    *(uint8_t*)0x7fff001fec2b = t190;
    *(uint8_t*)0x7fff001fec2a = t191;
    *(uint8_t*)0x7fff001fec29 = t192;
    *(uint64_t*)0x7fff001fec28 = v3397;

    // 0x1812b7a72: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3412;

    // 0x1812b7a89: mov qword ptr [rdi + r9], r9
    *(uint64_t*)0x0 = v3395;

    // 0x1812b7aa3: cmp edi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b7ac0: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b7aef: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3470;

    // 0x1812b7af3: mov qword ptr [rdi + r8], rax
    *(uint64_t*)0x8 = v3470;

    // 0x1812b7b31: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0xfffffffffffffff7 = 0x0;
    *(uint8_t*)0xfffffffffffffff6 = 0x0;
    *(uint8_t*)0xfffffffffffffff5 = 0x0;
    *(uint8_t*)0xfffffffffffffff4 = 0x0;
    *(uint8_t*)0xfffffffffffffff3 = 0x0;
    *(uint8_t*)0xfffffffffffffff2 = 0x0;
    *(uint8_t*)0xfffffffffffffff1 = 0x0;
    *(uint64_t*)0xfffffffffffffff0 = v3470;

    // 0x1812b7b62: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3722;

    // 0x1812b7b71: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x17 = t172;
    *(uint8_t*)0x16 = t173;
    *(uint8_t*)0x15 = t174;
    *(uint8_t*)0x14 = t175;
    *(uint8_t*)0x13 = t176;
    *(uint8_t*)0x12 = t177;
    *(uint8_t*)0x11 = t178;
    *(uint64_t*)0x10 = v3369;

    // 0x1812b7b8b: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3773;

    // 0x1812b7b96: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3792;

    // 0x1812b7bab: movdqu xmmword ptr [r8 + r15], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1812b7bff: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint64_t*)0x18 = v3896;

    // 0x1812b7c2a: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t193;
    *(uint8_t*)0x7fff001fedee = t194;
    *(uint8_t*)0x7fff001feded = t195;
    *(uint8_t*)0x7fff001fedec = t196;
    *(uint8_t*)0x7fff001fedeb = t197;
    *(uint8_t*)0x7fff001fedea = t198;
    *(uint8_t*)0x7fff001fede9 = t199;
    *(uint64_t*)0x7fff001fede8 = v3354;

    // 0x1812b7c55: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v3988;

    // 0x1812b7c99: mov dword ptr [r8 + rsi], edi
    *(uint8_t*)0xffffffffffffffeb = 0x3f;
    *(uint8_t*)0xffffffffffffffea = 0x80;
    *(uint8_t*)0xffffffffffffffe9 = 0x0;
    *(uint8_t*)0xffffffffffffffe8 = 0x0;
    *(uint32_t*)0xffffffffffffffe8 = 0x3f800000;

    // 0x1812b7d10: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0xe;
    *(uint8_t*)0x7fff001feca6 = 0x44;
    *(uint8_t*)0x7fff001feca5 = 0x9f;
    *(uint8_t*)0x7fff001feca4 = 0x10;
    *(uint8_t*)0x7fff001feca3 = 0xb2;
    *(uint8_t*)0x7fff001feca2 = 0x1c;
    *(uint8_t*)0x7fff001feca1 = 0x28;
    *(uint64_t*)0x7fff001feca0 = v4197;

    // 0x1812b7d48: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff177 = 0xe;
    *(uint8_t*)0x7fff001ff176 = 0x44;
    *(uint8_t*)0x7fff001ff175 = 0x9f;
    *(uint8_t*)0x7fff001ff174 = 0x10;
    *(uint8_t*)0x7fff001ff173 = 0xb2;
    *(uint8_t*)0x7fff001ff172 = 0x1c;
    *(uint8_t*)0x7fff001ff171 = 0x28;
    *(uint64_t*)0x7fff001ff170 = v4248;

    // 0x1812b7d5f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4278;

    // 0x1812b7d7d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x69;
    *(uint8_t*)0x7fff001fedfe = 0x63;
    *(uint8_t*)0x7fff001fedfd = 0xa5;
    *(uint8_t*)0x7fff001fedfc = 0xa8;
    *(uint8_t*)0x7fff001fedfb = 0x73;
    *(uint8_t*)0x7fff001fedfa = 0x27;
    *(uint8_t*)0x7fff001fedf9 = 0xbe;
    *(uint64_t*)0x7fff001fedf8 = v4224;

    // 0x1812b7e96: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4629;

    // 0x1812b7e9a: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v4549;

    // 0x1812b7eb9: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4692;

    // 0x1812b7ed2: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4721;

    // 0x1812b7eeb: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4750;

    // 0x1812b7f19: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4789;

    // 0x1812b7f28: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4811;

    // 0x1812b7f44: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t200;
    *(uint8_t*)0x7fff001fed8e = t201;
    *(uint8_t*)0x7fff001fed8d = t202;
    *(uint8_t*)0x7fff001fed8c = t203;
    *(uint8_t*)0x7fff001fed8b = t204;
    *(uint8_t*)0x7fff001fed8a = t205;
    *(uint8_t*)0x7fff001fed89 = t206;
    *(uint64_t*)0x7fff001fed88 = v4840;

    // 0x1812b803a: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5091;

    // 0x1812b8053: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5122;

    // 0x1812b805b: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5140;

    // 0x1812b80a6: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5229;

    // 0x1812b80eb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1501fb98cc9e784f;

    // 0x1812b80f9: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5328;

    // 0x1812b8108: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5350;

    // 0x1812b8119: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5365;

    // 0x1812b813b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v5413;

    // 0x1812b8173: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5456;

    // 0x1812b817e: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5469;

    // 0x1812b8189: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5482;

    // 0x1812b8192: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5495;

    // 0x1812b82b8: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5814;

    // 0x1812b82c3: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5829;

    // 0x1812b82cd: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0xbc;
    *(uint8_t*)0x7fff001fece6 = 0xd7;
    *(uint8_t*)0x7fff001fece5 = 0x67;
    *(uint8_t*)0x7fff001fece4 = 0x3b;
    *(uint8_t*)0x7fff001fece3 = 0x56;
    *(uint8_t*)0x7fff001fece2 = 0x7c;
    *(uint8_t*)0x7fff001fece1 = 0x70;
    *(uint64_t*)0x7fff001fece0 = v5844;

    // 0x1812b8326: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2d6c98e8ee879c96;

    // 0x1812b8333: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5962;

    // 0x1812b8354: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6005;

    // 0x1812b836d: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6040;

    // 0x1812b839d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x3d;
    *(uint8_t*)0x7fff001fed06 = 0xbf;
    *(uint8_t*)0x7fff001fed05 = 0x98;
    *(uint8_t*)0x7fff001fed04 = 0x1f;
    *(uint8_t*)0x7fff001fed03 = 0xd4;
    *(uint8_t*)0x7fff001fed02 = 0x85;
    *(uint8_t*)0x7fff001fed01 = 0xde;
    *(uint64_t*)0x7fff001fed00 = v6107;

    // 0x1812b83f2: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xbd;
    *(uint8_t*)0x7fff001fedce = 0xe0;
    *(uint8_t*)0x7fff001fedcd = 0xb1;
    *(uint8_t*)0x7fff001fedcc = 0x1d;
    *(uint8_t*)0x7fff001fedcb = 0x7a;
    *(uint8_t*)0x7fff001fedca = 0x6;
    *(uint8_t*)0x7fff001fedc9 = 0xeb;
    *(uint64_t*)0x7fff001fedc8 = v6216;

    // 0x1812b84ab: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6433;

    // 0x1812b84c2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x164ce155f5c3291;

    // 0x1812b84cb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6474;

    // 0x1812b8508: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x53809a778aa4352c;

    // 0x1812b850e: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1812b8555: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x28e83514496db873;

    // 0x1812b8588: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0xba;
    *(uint8_t*)0x7fff001fed1e = 0x29;
    *(uint8_t*)0x7fff001fed1d = 0xb5;
    *(uint8_t*)0x7fff001fed1c = 0x69;
    *(uint8_t*)0x7fff001fed1b = 0x13;
    *(uint8_t*)0x7fff001fed1a = 0x86;
    *(uint8_t*)0x7fff001fed19 = 0x82;
    *(uint64_t*)0x7fff001fed18 = v6705;

    // 0x1812b85c5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6793;

    // 0x1812b85d3: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x1d;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xed;
    *(uint8_t*)0x7fff001fed2c = 0xdf;
    *(uint8_t*)0x7fff001fed2b = 0x24;
    *(uint8_t*)0x7fff001fed2a = 0x7c;
    *(uint8_t*)0x7fff001fed29 = 0xd6;
    *(uint64_t*)0x7fff001fed28 = v6815;

    // 0x1812b85f9: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6848;

    // 0x1812b8600: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t207;
    *(uint8_t*)0x7fff001feda6 = t208;
    *(uint8_t*)0x7fff001feda5 = t209;
    *(uint8_t*)0x7fff001feda4 = t210;
    *(uint8_t*)0x7fff001feda3 = t211;
    *(uint8_t*)0x7fff001feda2 = t212;
    *(uint8_t*)0x7fff001feda1 = t213;
    *(uint64_t*)0x7fff001feda0 = v6872;

    // 0x1812b8689: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7044;

    // 0x1812b86ce: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7127;

    // 0x1812b86d9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7147;

    // 0x1812b86e8: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7173;

    // 0x1812b86ef: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7192;

    // 0x1812b8754: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t214;
    *(uint8_t*)0x7fff001fed86 = t215;
    *(uint8_t*)0x7fff001fed85 = t216;
    *(uint8_t*)0x7fff001fed84 = t217;
    *(uint8_t*)0x7fff001fed83 = t218;
    *(uint8_t*)0x7fff001fed82 = t219;
    *(uint8_t*)0x7fff001fed81 = t220;
    *(uint64_t*)0x7fff001fed80 = v7328;

    // 0x1812b8826: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7589;

    // 0x1812b8872: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t221;
    *(uint8_t*)0x7fff001fedee = t222;
    *(uint8_t*)0x7fff001feded = t223;
    *(uint8_t*)0x7fff001fedec = t224;
    *(uint8_t*)0x7fff001fedeb = t225;
    *(uint8_t*)0x7fff001fedea = t226;
    *(uint8_t*)0x7fff001fede9 = t227;
    *(uint64_t*)0x7fff001fede8 = v7659;

    // 0x1812b8922: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t228;
    *(uint8_t*)0x7fff001fed8e = t229;
    *(uint8_t*)0x7fff001fed8d = t230;
    *(uint8_t*)0x7fff001fed8c = t231;
    *(uint8_t*)0x7fff001fed8b = t232;
    *(uint8_t*)0x7fff001fed8a = t233;
    *(uint8_t*)0x7fff001fed89 = t234;
    *(uint64_t*)0x7fff001fed88 = v7869;

    // 0x1812b896a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v7932;

    // 0x1812b897f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t235;
    *(uint8_t*)0x7fff001fee16 = t236;
    *(uint8_t*)0x7fff001fee15 = t237;
    *(uint8_t*)0x7fff001fee14 = t238;
    *(uint8_t*)0x7fff001fee13 = t239;
    *(uint8_t*)0x7fff001fee12 = t240;
    *(uint8_t*)0x7fff001fee11 = t241;
    *(uint64_t*)0x7fff001fee10 = v7965;

    // 0x1812b8a4b: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1812b8a60: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b8a82: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = 0x1d;
    *(uint8_t*)0x7fff001fee46 = 0xff;
    *(uint8_t*)0x7fff001fee45 = 0xed;
    *(uint8_t*)0x7fff001fee44 = 0xdf;
    *(uint8_t*)0x7fff001fee43 = 0x24;
    *(uint8_t*)0x7fff001fee42 = 0x7c;
    *(uint8_t*)0x7fff001fee41 = 0xd6;
    *(uint64_t*)0x7fff001fee40 = v8261;

    // 0x1812b8a8c: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t242;
    *(uint8_t*)0x7fff001fee4e = t243;
    *(uint8_t*)0x7fff001fee4d = t244;
    *(uint8_t*)0x7fff001fee4c = t245;
    *(uint8_t*)0x7fff001fee4b = t246;
    *(uint8_t*)0x7fff001fee4a = t247;
    *(uint8_t*)0x7fff001fee49 = t248;
    *(uint64_t*)0x7fff001fee48 = v8274;

    // 0x1812b8a94: mov qword ptr [r10 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8287;

    // 0x1812b8a9c: mov qword ptr [r10 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8300;

    // 0x1812b8aa4: mov qword ptr [r10 + 0x70], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v8313;

    // 0x1812b8aaf: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t249;
    *(uint8_t*)0x7fff001feebe = t250;
    *(uint8_t*)0x7fff001feebd = t251;
    *(uint8_t*)0x7fff001feebc = t252;
    *(uint8_t*)0x7fff001feebb = t253;
    *(uint8_t*)0x7fff001feeba = t254;
    *(uint8_t*)0x7fff001feeb9 = t255;
    *(uint64_t*)0x7fff001feeb8 = v8326;

    // 0x1812b8ab3: mov qword ptr [r10 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0xe;
    *(uint8_t*)0x7fff001feec6 = 0x44;
    *(uint8_t*)0x7fff001feec5 = 0x9f;
    *(uint8_t*)0x7fff001feec4 = 0x10;
    *(uint8_t*)0x7fff001feec3 = 0xb2;
    *(uint8_t*)0x7fff001feec2 = 0x1c;
    *(uint8_t*)0x7fff001feec1 = 0x28;
    *(uint64_t*)0x7fff001feec0 = v7531;

    // 0x1812b8abe: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8350;

    // 0x1812b8ac9: mov qword ptr [r10 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t256;
    *(uint8_t*)0x7fff001feee6 = t257;
    *(uint8_t*)0x7fff001feee5 = t258;
    *(uint8_t*)0x7fff001feee4 = t259;
    *(uint8_t*)0x7fff001feee3 = t260;
    *(uint8_t*)0x7fff001feee2 = t261;
    *(uint8_t*)0x7fff001feee1 = t262;
    *(uint64_t*)0x7fff001feee0 = v8363;

    // 0x1812b8ad0: mov qword ptr [r10 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t263;
    *(uint8_t*)0x7fff001feefe = t264;
    *(uint8_t*)0x7fff001feefd = t265;
    *(uint8_t*)0x7fff001feefc = t266;
    *(uint8_t*)0x7fff001feefb = t267;
    *(uint8_t*)0x7fff001feefa = t268;
    *(uint8_t*)0x7fff001feef9 = t269;
    *(uint64_t*)0x7fff001feef8 = v7698;

    // 0x1812b8ad7: mov qword ptr [r10 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t270;
    *(uint8_t*)0x7fff001fef0e = t271;
    *(uint8_t*)0x7fff001fef0d = t272;
    *(uint8_t*)0x7fff001fef0c = t273;
    *(uint8_t*)0x7fff001fef0b = t274;
    *(uint8_t*)0x7fff001fef0a = t275;
    *(uint8_t*)0x7fff001fef09 = t276;
    *(uint64_t*)0x7fff001fef08 = v7855;

    // 0x1812b8ae5: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t277;
    *(uint8_t*)0x7fff001fef36 = t278;
    *(uint8_t*)0x7fff001fef35 = t279;
    *(uint8_t*)0x7fff001fef34 = t280;
    *(uint8_t*)0x7fff001fef33 = t281;
    *(uint8_t*)0x7fff001fef32 = t282;
    *(uint8_t*)0x7fff001fef31 = t283;
    *(uint64_t*)0x7fff001fef30 = v8398;

    // 0x1812b8af3: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8411;

    // 0x1812b8afe: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t284;
    *(uint8_t*)0x7fff001fef66 = t285;
    *(uint8_t*)0x7fff001fef65 = t286;
    *(uint8_t*)0x7fff001fef64 = t287;
    *(uint8_t*)0x7fff001fef63 = t288;
    *(uint8_t*)0x7fff001fef62 = t289;
    *(uint8_t*)0x7fff001fef61 = t290;
    *(uint64_t*)0x7fff001fef60 = v8424;

    // 0x1812b8b05: mov qword ptr [r10 + 0x138], rbx
    *(uint8_t*)0x7fff001fef7f = t291;
    *(uint8_t*)0x7fff001fef7e = t292;
    *(uint8_t*)0x7fff001fef7d = t293;
    *(uint8_t*)0x7fff001fef7c = t294;
    *(uint8_t*)0x7fff001fef7b = t295;
    *(uint8_t*)0x7fff001fef7a = t296;
    *(uint8_t*)0x7fff001fef79 = t297;
    *(uint64_t*)0x7fff001fef78 = v7998;

    // 0x1812b8b0c: mov qword ptr [r10 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8145;

    // 0x1812b8b13: mov qword ptr [r10 + 0x158], r12
    *(uint64_t*)0x7fff001fef98 = v8153;

    // 0x1812b8b85: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8583;

    // 0x1812b8ba4: mov qword ptr [r10 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t298;
    *(uint8_t*)0x7fff001fefbe = t299;
    *(uint8_t*)0x7fff001fefbd = t300;
    *(uint8_t*)0x7fff001fefbc = t301;
    *(uint8_t*)0x7fff001fefbb = t302;
    *(uint8_t*)0x7fff001fefba = t303;
    *(uint8_t*)0x7fff001fefb9 = t304;
    *(uint64_t*)0x7fff001fefb8 = v8618;

    // 0x1812b8c37: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8785;

    // 0x1812b8c59: mov qword ptr [r10 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8815;

    // 0x1812b8c93: mov qword ptr [r10 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8868;

    // 0x1803fb4a8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x1803fb4ad;

    // 0x1803fb4b5: call 0x1800e0ad4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x1803fb4ba;

    // 0x1800e0ad4: push r15
    *(uint8_t*)0x7fff001feff7 = t305;
    *(uint8_t*)0x7fff001feff6 = t306;
    *(uint8_t*)0x7fff001feff5 = t307;
    *(uint8_t*)0x7fff001feff4 = t308;
    *(uint8_t*)0x7fff001feff3 = t309;
    *(uint8_t*)0x7fff001feff2 = t310;
    *(uint8_t*)0x7fff001feff1 = t311;
    *(uint64_t*)0x7fff001feff0 = v9119;

    // 0x1800e0ad6: push r14
    *(uint8_t*)0x7fff001fefef = t312;
    *(uint8_t*)0x7fff001fefee = t313;
    *(uint8_t*)0x7fff001fefed = t314;
    *(uint8_t*)0x7fff001fefec = t315;
    *(uint8_t*)0x7fff001fefeb = t316;
    *(uint8_t*)0x7fff001fefea = t317;
    *(uint8_t*)0x7fff001fefe9 = t318;
    *(uint64_t*)0x7fff001fefe8 = v9123;

    // 0x1800e0ad8: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9133;

    // 0x1800e0ada: push rsi
    *(uint8_t*)0x7fff001fefdf = t319;
    *(uint8_t*)0x7fff001fefde = t320;
    *(uint8_t*)0x7fff001fefdd = t321;
    *(uint8_t*)0x7fff001fefdc = t322;
    *(uint8_t*)0x7fff001fefdb = t323;
    *(uint8_t*)0x7fff001fefda = t324;
    *(uint8_t*)0x7fff001fefd9 = t325;
    *(uint64_t*)0x7fff001fefd8 = v9139;

    // 0x1800e0adb: push rdi
    *(uint8_t*)0x7fff001fefd7 = t326;
    *(uint8_t*)0x7fff001fefd6 = t327;
    *(uint8_t*)0x7fff001fefd5 = t328;
    *(uint8_t*)0x7fff001fefd4 = t329;
    *(uint8_t*)0x7fff001fefd3 = t330;
    *(uint8_t*)0x7fff001fefd2 = t331;
    *(uint8_t*)0x7fff001fefd1 = t332;
    *(uint64_t*)0x7fff001fefd0 = v9097;

    // 0x1800e0adc: push rbx
    *(uint8_t*)0x7fff001fefcf = t333;
    *(uint8_t*)0x7fff001fefce = t334;
    *(uint8_t*)0x7fff001fefcd = t335;
    *(uint8_t*)0x7fff001fefcc = t336;
    *(uint8_t*)0x7fff001fefcb = t337;
    *(uint8_t*)0x7fff001fefca = t338;
    *(uint8_t*)0x7fff001fefc9 = t339;
    *(uint64_t*)0x7fff001fefc8 = v9131;

    // 0x1800e0b41: cmp r8, rdi
    *(bytes<0>*)<sym> = t340;

    // 0x1800e0b86: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0xe;
    *(uint8_t*)0x7fff001fef99 = 0xb;
    *(uint64_t*)0x7fff001fef98 = 0x1800e0b89;

    // 0x4b66c9805d297028: add byte ptr [rax], al
    *(uint8_t*)0x9283dc57e9cb96c6 = 0xa;
```

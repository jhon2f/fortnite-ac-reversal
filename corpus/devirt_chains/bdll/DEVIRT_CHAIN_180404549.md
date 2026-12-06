# Devirtualized pseudocode — chain bdll_180404549

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180404549` |
| seed | `0xb672553619a35678` |
| insns_emulated | `3552` |
| expected_insns | `814` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b35` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 803 |
| raw mem_writes | 6611 |
| stmts after lifting | 2288 |
| constant-only writes before fold | 1488 |
| constant-only writes after fold  | 1488 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 825 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x20
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b37
```

## CSE common sub-expressions

```
    t1 = (v2831 - v2846)
    t2 = (v3071 * v3065)
    t3 = (v3073 + v3067)
    t4 = (v3394 + v3077)
    t5 = (v4888 - v4890)
    t6 = (v4907 + v4890)
    t7 = -(v4934)
    t8 = (v4944 + v4934)
    t9 = (v4967 + v2846)
   t10 = (v4977 + v2831)
   t11 = (v4989 * v4969)
   t12 = (v5045 * v5000)
   t13 = (v5053 - v5041)
   t14 = (v5061 + v5041)
   t15 = (v5077 + v5096)
   t16 = (v5119 - v5121)
   t17 = (v5131 + v5121)
   t18 = (v7172 * v7170)
   t19 = (v7178 >> 0x20)
   t20 = (v7187 >> 0x3c)
   t21 = (v7180 >> (zext<64>(extract<7:0>(v7189)) & 0x3f))
   t22 = (v7174 ^ v7196)
   t23 = (v7234 * v7170)
   t24 = (v7241 ^ v7008)
   t25 = (v7296 * v7245)
   t26 = (v7302 ^ v7298)
   t27 = zext<?>(v7324)
   t28 = (v7334 * v7245)
   t29 = (v7340 ^ v7336)
   t30 = (((~(v7389) & ~(v7393)) == 1) ? v7342 : v7385)
   t31 = (v7397 * v7245)
   t32 = (v7403 ^ v7008)
   t33 = (v7416 ^ v7399)
   t34 = (v7430 * v7245)
   t35 = (v7436 - v7432)
   t36 = extract<63:56>(v2059)
   t37 = extract<55:48>(v2059)
   t38 = extract<47:40>(v2059)
   t39 = extract<39:32>(v2059)
   t40 = extract<31:24>(v2059)
   t41 = extract<23:16>(v2059)
   t42 = extract<15:8>(v2059)
   t43 = extract<63:56>(v2050)
   t44 = extract<55:48>(v2050)
   t45 = extract<47:40>(v2050)
   t46 = extract<39:32>(v2050)
   t47 = extract<31:24>(v2050)
   t48 = extract<23:16>(v2050)
   t49 = extract<15:8>(v2050)
   t50 = extract<63:56>(v2056)
   t51 = extract<55:48>(v2056)
   t52 = extract<47:40>(v2056)
   t53 = extract<39:32>(v2056)
   t54 = extract<31:24>(v2056)
   t55 = extract<23:16>(v2056)
   t56 = extract<15:8>(v2056)
   t57 = extract<63:56>(v2048)
   t58 = extract<55:48>(v2048)
   t59 = extract<47:40>(v2048)
   t60 = extract<39:32>(v2048)
   t61 = extract<31:24>(v2048)
   t62 = extract<23:16>(v2048)
   t63 = extract<15:8>(v2048)
   t64 = extract<63:56>(v2049)
   t65 = extract<55:48>(v2049)
   t66 = extract<47:40>(v2049)
   t67 = extract<39:32>(v2049)
   t68 = extract<31:24>(v2049)
   t69 = extract<23:16>(v2049)
   t70 = extract<15:8>(v2049)
   t71 = extract<63:56>(v2055)
   t72 = extract<55:48>(v2055)
   t73 = extract<47:40>(v2055)
   t74 = extract<39:32>(v2055)
   t75 = extract<31:24>(v2055)
   t76 = extract<23:16>(v2055)
   t77 = extract<15:8>(v2055)
   t78 = extract<63:56>(v2054)
   t79 = extract<55:48>(v2054)
   t80 = extract<47:40>(v2054)
   t81 = extract<39:32>(v2054)
   t82 = extract<31:24>(v2054)
   t83 = extract<23:16>(v2054)
   t84 = extract<15:8>(v2054)
   t85 = extract<63:56>(v2051)
   t86 = extract<55:48>(v2051)
   t87 = extract<47:40>(v2051)
   t88 = extract<39:32>(v2051)
   t89 = extract<31:24>(v2051)
   t90 = extract<23:16>(v2051)
   t91 = extract<15:8>(v2051)
   t92 = extract<63:56>(v2247)
   t93 = extract<55:48>(v2247)
   t94 = extract<47:40>(v2247)
   t95 = extract<39:32>(v2247)
   t96 = extract<31:24>(v2247)
   t97 = extract<23:16>(v2247)
   t98 = extract<15:8>(v2247)
   t99 = extract<63:56>(v2058)
  t100 = extract<55:48>(v2058)
  t101 = extract<47:40>(v2058)
  t102 = extract<39:32>(v2058)
  t103 = extract<31:24>(v2058)
  t104 = extract<23:16>(v2058)
  t105 = extract<15:8>(v2058)
  t106 = extract<63:56>(v2053)
  t107 = extract<55:48>(v2053)
  t108 = extract<47:40>(v2053)
  t109 = extract<39:32>(v2053)
  t110 = extract<31:24>(v2053)
  t111 = extract<23:16>(v2053)
  t112 = extract<15:8>(v2053)
  t113 = extract<63:56>(v2057)
  t114 = extract<55:48>(v2057)
  t115 = extract<47:40>(v2057)
  t116 = extract<39:32>(v2057)
  t117 = extract<31:24>(v2057)
  t118 = extract<23:16>(v2057)
  t119 = extract<15:8>(v2057)
  t120 = extract<63:56>(v2831)
  t121 = extract<55:48>(v2831)
  t122 = extract<47:40>(v2831)
  t123 = extract<39:32>(v2831)
  t124 = extract<31:24>(v2831)
  t125 = extract<23:16>(v2831)
  t126 = extract<15:8>(v2831)
  t127 = extract<63:56>(v3050)
  t128 = extract<55:48>(v3050)
  t129 = extract<47:40>(v3050)
  t130 = extract<39:32>(v3050)
  t131 = extract<31:24>(v3050)
  t132 = extract<23:16>(v3050)
  t133 = extract<15:8>(v3050)
  t134 = extract<63:56>(v3077)
  t135 = extract<55:48>(v3077)
  t136 = extract<47:40>(v3077)
  t137 = extract<39:32>(v3077)
  t138 = extract<31:24>(v3077)
  t139 = extract<23:16>(v3077)
  t140 = extract<15:8>(v3077)
  t141 = extract<63:56>(v3396)
  t142 = extract<55:48>(v3396)
  t143 = extract<47:40>(v3396)
  t144 = extract<39:32>(v3396)
  t145 = extract<31:24>(v3396)
  t146 = extract<23:16>(v3396)
  t147 = extract<15:8>(v3396)
  t148 = extract<63:56>(v3565)
  t149 = extract<55:48>(v3565)
  t150 = extract<47:40>(v3565)
  t151 = extract<39:32>(v3565)
  t152 = extract<31:24>(v3565)
  t153 = extract<23:16>(v3565)
  t154 = extract<15:8>(v3565)
  t155 = extract<63:56>(v3591)
  t156 = extract<55:48>(v3591)
  t157 = extract<47:40>(v3591)
  t158 = extract<39:32>(v3591)
  t159 = extract<31:24>(v3591)
  t160 = extract<23:16>(v3591)
  t161 = extract<15:8>(v3591)
  t162 = extract<63:56>(v3604)
  t163 = extract<55:48>(v3604)
  t164 = extract<47:40>(v3604)
  t165 = extract<39:32>(v3604)
  t166 = extract<31:24>(v3604)
  t167 = extract<23:16>(v3604)
  t168 = extract<15:8>(v3604)
  t169 = extract<63:56>(v3617)
  t170 = extract<55:48>(v3617)
  t171 = extract<47:40>(v3617)
  t172 = extract<39:32>(v3617)
  t173 = extract<31:24>(v3617)
  t174 = extract<23:16>(v3617)
  t175 = extract<15:8>(v3617)
  t176 = extract<63:56>(v3630)
  t177 = extract<55:48>(v3630)
  t178 = extract<47:40>(v3630)
  t179 = extract<39:32>(v3630)
  t180 = extract<31:24>(v3630)
  t181 = extract<23:16>(v3630)
  t182 = extract<15:8>(v3630)
  t183 = extract<63:56>(v4913)
  t184 = extract<55:48>(v4913)
  t185 = extract<47:40>(v4913)
  t186 = extract<39:32>(v4913)
  t187 = extract<31:24>(v4913)
  t188 = extract<23:16>(v4913)
  t189 = extract<15:8>(v4913)
  t190 = extract<63:56>(v4948)
  t191 = extract<55:48>(v4948)
  t192 = extract<47:40>(v4948)
  t193 = extract<39:32>(v4948)
  t194 = extract<31:24>(v4948)
  t195 = extract<23:16>(v4948)
  t196 = extract<15:8>(v4948)
  t197 = extract<63:56>(v5100)
  t198 = extract<55:48>(v5100)
  t199 = extract<47:40>(v5100)
  t200 = extract<39:32>(v5100)
  t201 = extract<31:24>(v5100)
  t202 = extract<23:16>(v5100)
  t203 = extract<15:8>(v5100)
  t204 = extract<63:56>(v5135)
  t205 = extract<55:48>(v5135)
  t206 = extract<47:40>(v5135)
  t207 = extract<39:32>(v5135)
  t208 = extract<31:24>(v5135)
  t209 = extract<23:16>(v5135)
  t210 = extract<15:8>(v5135)
  t211 = extract<63:56>(v6293)
  t212 = extract<55:48>(v6293)
  t213 = extract<47:40>(v6293)
  t214 = extract<39:32>(v6293)
  t215 = extract<31:24>(v6293)
  t216 = extract<23:16>(v6293)
  t217 = extract<15:8>(v6293)
  t218 = extract<63:56>(v6306)
  t219 = extract<55:48>(v6306)
  t220 = extract<47:40>(v6306)
  t221 = extract<39:32>(v6306)
  t222 = extract<31:24>(v6306)
  t223 = extract<23:16>(v6306)
  t224 = extract<15:8>(v6306)
  t225 = extract<63:56>(v6319)
  t226 = extract<55:48>(v6319)
  t227 = extract<47:40>(v6319)
  t228 = extract<39:32>(v6319)
  t229 = extract<31:24>(v6319)
  t230 = extract<23:16>(v6319)
  t231 = extract<15:8>(v6319)
  t232 = extract<63:56>(v6332)
  t233 = extract<55:48>(v6332)
  t234 = extract<47:40>(v6332)
  t235 = extract<39:32>(v6332)
  t236 = extract<31:24>(v6332)
  t237 = extract<23:16>(v6332)
  t238 = extract<15:8>(v6332)
  t239 = extract<63:56>(v7002)
  t240 = extract<55:48>(v7002)
  t241 = extract<47:40>(v7002)
  t242 = extract<39:32>(v7002)
  t243 = extract<31:24>(v7002)
  t244 = extract<23:16>(v7002)
  t245 = extract<15:8>(v7002)
  t246 = extract<63:56>(v7006)
  t247 = extract<55:48>(v7006)
  t248 = extract<47:40>(v7006)
  t249 = extract<39:32>(v7006)
  t250 = extract<31:24>(v7006)
  t251 = extract<23:16>(v7006)
  t252 = extract<15:8>(v7006)
  t253 = extract<63:56>(v7026)
  t254 = extract<55:48>(v7026)
  t255 = extract<47:40>(v7026)
  t256 = extract<39:32>(v7026)
  t257 = extract<31:24>(v7026)
  t258 = extract<23:16>(v7026)
  t259 = extract<15:8>(v7026)
  t260 = extract<63:56>(v7022)
  t261 = extract<55:48>(v7022)
  t262 = extract<47:40>(v7022)
  t263 = extract<39:32>(v7022)
  t264 = extract<31:24>(v7022)
  t265 = extract<23:16>(v7022)
  t266 = extract<15:8>(v7022)
  t267 = extract<63:56>(v6980)
  t268 = extract<55:48>(v6980)
  t269 = extract<47:40>(v6980)
  t270 = extract<39:32>(v6980)
  t271 = extract<31:24>(v6980)
  t272 = extract<23:16>(v6980)
  t273 = extract<15:8>(v6980)
  t274 = extract<63:56>(v7036)
  t275 = extract<55:48>(v7036)
  t276 = extract<47:40>(v7036)
  t277 = extract<39:32>(v7036)
  t278 = extract<31:24>(v7036)
  t279 = extract<23:16>(v7036)
  t280 = extract<15:8>(v7036)
  t281 = extract<63:56>(v7014)
  t282 = extract<55:48>(v7014)
  t283 = extract<47:40>(v7014)
  t284 = extract<39:32>(v7014)
  t285 = extract<31:24>(v7014)
  t286 = extract<23:16>(v7014)
  t287 = extract<15:8>(v7014)
  t288 = extract<63:56>(v7162)
  t289 = extract<55:48>(v7162)
  t290 = extract<47:40>(v7162)
  t291 = extract<39:32>(v7162)
  t292 = extract<31:24>(v7162)
  t293 = extract<23:16>(v7162)
  t294 = extract<15:8>(v7162)
  t295 = extract<63:56>(v7164)
  t296 = extract<55:48>(v7164)
  t297 = extract<47:40>(v7164)
  t298 = extract<39:32>(v7164)
  t299 = extract<31:24>(v7164)
  t300 = extract<23:16>(v7164)
  t301 = extract<15:8>(v7164)
  t302 = extract<31:0>(v7304)
  t303 = -(v7351)
  t304 = extract<63:56>(v7008)
  t305 = extract<55:48>(v7008)
  t306 = extract<47:40>(v7008)
  t307 = extract<39:32>(v7008)
  t308 = extract<31:24>(v7008)
  t309 = extract<23:16>(v7008)
  t310 = extract<15:8>(v7008)
  t311 = extract<7:0>(v7432)
  t312 = (0x2 * extract<7:0>(v7432))
  t313 = (0x3 * extract<7:0>(v7432))
  t314 = (0x4 * extract<7:0>(v7432))
  t315 = (0x5 * extract<7:0>(v7432))
  t316 = (0x6 * extract<7:0>(v7432))
  t317 = (0x7 * extract<7:0>(v7432))
  t318 = (0x8 * extract<7:0>(v7432))
  t319 = (0x9 * extract<7:0>(v7432))
  t320 = (0xa * extract<7:0>(v7432))
  t321 = (0xb * extract<7:0>(v7432))
  t322 = (0xc * extract<7:0>(v7432))
  t323 = (0xd * extract<7:0>(v7432))
  t324 = (0xe * extract<7:0>(v7432))
  t325 = (0xf * extract<7:0>(v7432))
  t326 = (0x10 * extract<7:0>(v7432))
  t327 = (0x11 * extract<7:0>(v7432))
  t328 = (0x12 * extract<7:0>(v7432))
  t329 = (0x13 * extract<7:0>(v7432))
  t330 = (0x14 * extract<7:0>(v7432))
  t331 = (0x15 * extract<7:0>(v7432))
  t332 = (0x16 * extract<7:0>(v7432))
  t333 = (0x17 * extract<7:0>(v7432))
  t334 = (0x18 * extract<7:0>(v7432))
  t335 = (0x19 * extract<7:0>(v7432))
  t336 = (0x1a * extract<7:0>(v7432))
  t337 = (0x1b * extract<7:0>(v7432))
  t338 = (0x1c * extract<7:0>(v7432))
  t339 = (0x1d * extract<7:0>(v7432))
  t340 = (0x1e * extract<7:0>(v7432))
  t341 = (0x1f * extract<7:0>(v7432))
  t342 = (0x20 * extract<7:0>(v7432))
  t343 = (0x21 * extract<7:0>(v7432))
  t344 = (0x22 * extract<7:0>(v7432))
  t345 = (0x23 * extract<7:0>(v7432))
  t346 = (0x24 * extract<7:0>(v7432))
  t347 = (0x25 * extract<7:0>(v7432))
  t348 = (0x26 * extract<7:0>(v7432))
  t349 = (0x27 * extract<7:0>(v7432))
  t350 = (0x28 * extract<7:0>(v7432))
  t351 = (0x29 * extract<7:0>(v7432))
  t352 = (0x2a * extract<7:0>(v7432))
  t353 = (0x2b * extract<7:0>(v7432))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d82215: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18087b211: mov rbp, rsp
    rbp = v2809;

    // 0x18087b21b: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x18087b227: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x18087b22f: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2742;

    // 0x18087b237: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v2770;

    // 0x18087b262: mov rsi, rcx
    rsi = v2881;

    // 0x18087b290: imul r14, rsi
    r14 = v2925;

    // 0x18087b2e1: mov rcx, r9
    rcx = v2846;

    // 0x18087b2e8: sub r8, r9
    r8 = t1;

    // 0x18087b2eb: imul r8, rdx
    r8 = v3042;

    // 0x18087b301: mov rax, r8
    rax = v3050;

    // 0x18087b304: imul rax, rdx
    rax = t2;

    // 0x18087b308: add rax, rcx
    rax = t3;

    // 0x18087b329: mov r13, rdx
    r13 = v3107;

    // 0x18087b333: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x18087b345: mov r8, rax
    r8 = v3128;

    // 0x18087b34f: mov rcx, r8
    rcx = v3141;

    // 0x18087b356: mov rdx, r8
    rdx = v3141;

    // 0x18087b36d: mov r9, rax
    r9 = v3128;

    // 0x18087b377: mov rcx, r9
    rcx = v3188;

    // 0x18087b37e: mov r10, r9
    r10 = v3188;

    // 0x18087b393: mov r11, r10
    r11 = v3228;

    // 0x18087b3a0: mov r8, rax
    r8 = v3128;

    // 0x18087b3aa: mov rcx, r8
    rcx = v3245;

    // 0x18087b3b1: mov r9, r8
    r9 = v3245;

    // 0x18087b3dc: mov r9, rax
    r9 = v3128;

    // 0x18087b3ea: mov rcx, r9
    rcx = v3323;

    // 0x18087b3f1: mov r10, r9
    r10 = v3323;

    // 0x18087b416: imul rsi, r15
    rsi = v2996;

    // 0x18087b41a: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x18087b41f: add rdi, qword ptr [rbp - 0x28]
    rdi = t4;

    // 0x18087b42a: imul rbx, r15
    rbx = v3415;

    // 0x18087b465: mov rcx, rax
    rcx = v3491;

    // 0x18087b46c: mov r10, rax
    r10 = v3491;

    // 0x18087b498: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18087b4a3: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18087b4af: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18087b4bb: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18087b4c4: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18087b4d3: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18087b4df: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18087b506: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x18087b54f: sub r10, rdi
    r10 = v3725;

    // 0x18087b552: imul r10, qword ptr [rbp - 0xb8]
    r10 = v3727;

    // 0x18087b55a: add r10, rdi
    r10 = v3735;

    // 0x18087b567: mov rax, r9
    rax = v3697;

    // 0x18087b56a: xor rax, rsi
    rax = v3747;

    // 0x18087b571: mov rcx, rax
    rcx = v3758;

    // 0x18087b578: mov rdx, rax
    rdx = v3758;

    // 0x18087b58f: mov r8, r9
    r8 = v3697;

    // 0x18087b592: mov r11, r9
    r11 = v3697;

    // 0x18087b595: xor r8, rdi
    r8 = v3794;

    // 0x18087b59c: mov rcx, r8
    rcx = v3807;

    // 0x18087b5a3: mov rax, r8
    rax = v3807;

    // 0x18087b5b8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2848;

    // 0x18087b5bc: mov r9, qword ptr [rbp - 0x20]
    r9 = v2881;

    // 0x18087b5d7: imul r15, rcx
    r15 = v3875;

    // 0x18087b602: mov rsi, r11
    rsi = v3798;

    // 0x18087b605: xor rsi, rdx
    rsi = v3920;

    // 0x18087b60c: mov rcx, rsi
    rcx = v3931;

    // 0x18087b613: mov rdi, rsi
    rdi = v3931;

    // 0x18087b64d: mov rsi, r11
    rsi = v3798;

    // 0x18087b650: xor rsi, rdx
    rsi = v4004;

    // 0x18087b657: mov rcx, rsi
    rcx = v4015;

    // 0x18087b65e: mov rdi, rsi
    rdi = v4015;

    // 0x18087b677: mov rbx, r9
    rbx = v3853;

    // 0x18087b6aa: mov rdi, r11
    rdi = v3798;

    // 0x18087b6b4: xor rdi, rsi
    rdi = v4118;

    // 0x18087b6bb: mov rcx, rdi
    rcx = v4140;

    // 0x18087b6c2: mov r9, rdi
    r9 = v4140;

    // 0x18087b6dd: mov rax, r9
    rax = v4180;

    // 0x18087b704: mov rcx, r11
    rcx = v3798;

    // 0x18087b71b: lea rax, [r15 + r9]
    rax = v3883;

    // 0x18087b737: add rax, rsi
    rax = v4301;

    // 0x18087b751: mov rdx, r14
    rdx = v3669;

    // 0x18087b754: xor r14, r11
    r14 = v4341;

    // 0x18087b75b: mov rcx, r14
    rcx = v4352;

    // 0x18087b762: mov rax, r14
    rax = v4352;

    // 0x18087b77d: mov r13, rdx
    r13 = v4343;

    // 0x18087b780: xor r13, r12
    r13 = v4392;

    // 0x18087b787: mov rcx, r13
    rcx = v4403;

    // 0x18087b78e: mov rbx, r13
    rbx = v4403;

    // 0x18087b7a6: mov r13, qword ptr [rbp - 0x18]
    r13 = v2954;

    // 0x18087b7ba: imul r8, rcx
    r8 = v4333;

    // 0x18087b7e0: mov r11, rdx
    r11 = v4343;

    // 0x18087b7e3: xor r11, rax
    r11 = v4505;

    // 0x18087b7ea: mov rcx, r11
    rcx = v4516;

    // 0x18087b7f1: mov r14, r11
    r14 = v4516;

    // 0x18087b7f8: shr r14, cl
    r14 = v4531;

    // 0x18087b817: mov rax, rcx
    rax = v4580;

    // 0x18087b82b: mov r11, rdx
    r11 = v4343;

    // 0x18087b832: xor r11, r14
    r11 = v4595;

    // 0x18087b839: mov rcx, r11
    rcx = v4617;

    // 0x18087b840: mov r12, r11
    r12 = v4617;

    // 0x18087b876: xor rdx, r11
    rdx = v4697;

    // 0x18087b87d: mov rcx, rdx
    rcx = v4706;

    // 0x18087b884: mov r13, rdx
    r13 = v4706;

    // 0x18087b89e: sub r13, r9
    r13 = v4761;

    // 0x18087b8a1: sub r13, rsi
    r13 = v4769;

    // 0x18087b8bf: add r10, rsi
    r10 = v4811;

    // 0x18087b8e0: add rdx, rcx
    rdx = v4837;

    // 0x18087b8ea: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3630;

    // 0x18087b8f1: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3565;

    // 0x18087b8f8: sub rcx, rdx
    rcx = t5;

    // 0x18087b8fb: or rsi, qword ptr [rbp - 0xd8]
    rsi = v4465;

    // 0x18087b902: imul rcx, rsi
    rcx = v4892;

    // 0x18087b906: mov r14, rsi
    r14 = v4900;

    // 0x18087b909: add rcx, rdx
    rcx = t6;

    // 0x18087b913: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3798;

    // 0x18087b91a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3591;

    // 0x18087b91e: sub rcx, rdx
    rcx = t7;

    // 0x18087b921: imul rcx, rsi
    rcx = v4936;

    // 0x18087b925: add rcx, rdx
    rcx = t8;

    // 0x18087b92c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3050;

    // 0x18087b930: add rcx, qword ptr [rbp - 0x60]
    rcx = t9;

    // 0x18087b934: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3077;

    // 0x18087b938: add rsi, qword ptr [rbp - 0x70]
    rsi = t10;

    // 0x18087b949: imul rdx, rcx
    rdx = t11;

    // 0x18087b94d: mov r10, rcx
    r10 = v4969;

    // 0x18087b950: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3703;

    // 0x18087b95b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3855;

    // 0x18087b962: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3011;

    // 0x18087b969: or rcx, r13
    rcx = v5008;

    // 0x18087b96c: or rcx, qword ptr [rbp - 0xd0]
    rcx = v5012;

    // 0x18087b973: or rcx, qword ptr [rbp - 0x98]
    rcx = v5019;

    // 0x18087b97a: sub rsi, rdx
    rsi = v4979;

    // 0x18087b97d: imul rsi, rcx
    rsi = v5033;

    // 0x18087b98b: imul r15, r10
    r15 = t12;

    // 0x18087b98f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3396;

    // 0x18087b993: sub rcx, rdx
    rcx = v5051;

    // 0x18087b996: add r15, rdx
    r15 = v5047;

    // 0x18087b999: sub rcx, rsi
    rcx = t13;

    // 0x18087b99c: add r15, rsi
    r15 = t14;

    // 0x18087b9a6: imul rcx, r14
    rcx = v5069;

    // 0x18087b9aa: add r15, rcx
    r15 = t15;

    // 0x18087b9b1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3604;

    // 0x18087b9b8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3617;

    // 0x18087b9bc: sub rcx, rdx
    rcx = t16;

    // 0x18087b9bf: imul rcx, r14
    rcx = v5123;

    // 0x18087b9c3: add rcx, rdx
    rcx = t17;

    // 0x18087b9d7: mov r10, qword ptr [rbp - 0x10]
    r10 = v2848;

    // 0x18087b9de: mov r12, qword ptr [rbp - 0x40]
    r12 = v3656;

    // 0x18087b9ef: mov r14, qword ptr [rbp - 0x48]
    r14 = v3643;

    // 0x18087ba09: mov r12, qword ptr [rbp - 0x18]
    r12 = v2954;

    // 0x18087ba13: mov r15, qword ptr [rbp - 0x88]
    r15 = v4580;

    // 0x18087ba26: mov r12, r15
    r12 = v5241;

    // 0x18087ba47: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4252;

    // 0x18087ba74: imul r14, rax
    r14 = v5197;

    // 0x18087ba78: mul rdx
    rax = v5189;

    // 0x18087ba7b: add rdx, r14
    rdx = v5349;

    // 0x18087baa6: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4343;

    // 0x18087baaa: mov rax, rbx
    rax = v5424;

    // 0x18087baad: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3128;

    // 0x18087bab4: imul rax, r13
    rax = v5430;

    // 0x18087bad6: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3798;

    // 0x18087bb03: mov rdx, rax
    rdx = v5532;

    // 0x18087bb28: sub rax, r11
    rax = v5574;

    // 0x18087bb33: sub r12, r11
    r12 = v5456;

    // 0x18087bb36: sub r12, rax
    r12 = v5601;

    // 0x18087bb49: sub r12, rax
    r12 = v5609;

    // 0x18087bb4c: add rbx, r12
    rbx = v5634;

    // 0x18087bb77: mov r11, r15
    r11 = v5464;

    // 0x18087bbbb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5708;

    // 0x18087bbd1: or rcx, rax
    rcx = v5882;

    // 0x18087bbd8: mov r14, r15
    r14 = v5464;

    // 0x18087bc2a: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3107;

    // 0x18087bc31: mov r8, qword ptr [rbp - 0x130]
    r8 = v3423;

    // 0x18087bc6d: add rax, r12
    rax = v5634;

    // 0x18087bc78: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5661;

    // 0x18087bc7c: sub rax, rsi
    rax = v6134;

    // 0x18087bc7f: add rax, rcx
    rax = v6144;

    // 0x18087bc82: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4270;

    // 0x18087bc8d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5642;

    // 0x18087bc91: sub rcx, rsi
    rcx = v6175;

    // 0x18087bc94: sub rcx, rax
    rcx = v6177;

    // 0x18087bc9f: mov rdx, rcx
    rdx = v6193;

    // 0x18087bcb1: add rcx, qword ptr [rbp - 0x48]
    rcx = v5557;

    // 0x18087bcb5: add rcx, qword ptr [rbp - 0x68]
    rcx = v5586;

    // 0x18087bcb9: add rcx, qword ptr [rbp - 0x50]
    rcx = v5619;

    // 0x18087bcbd: add rcx, rsi
    rcx = v6151;

    // 0x18087bcc0: add rcx, rax
    rcx = v6171;

    // 0x18087bcc3: add rcx, rdx
    rcx = v6197;

    // 0x18087bcc6: mov rax, qword ptr [rbp - 0x118]
    rax = v4089;

    // 0x18087bce1: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x18087bce8: mov r14, qword ptr [rbp - 0x108]
    r14 = v4869;

    // 0x18087bcf3: mov rax, qword ptr [rbp - 0xa8]
    rax = v4913;

    // 0x18087bcff: mov rax, qword ptr [rbp - 0x30]
    rax = v4948;

    // 0x18087bd08: mov rax, qword ptr [rbp - 0x28]
    rax = v5100;

    // 0x18087bd14: mov rax, qword ptr [rbp - 0xb0]
    rax = v5135;

    // 0x18087bd23: mov rax, qword ptr [rbp - 0x70]
    rax = v5384;

    // 0x18087bd2f: mov rax, qword ptr [rbp - 0x60]
    rax = v5405;

    // 0x18087bd4e: or rax, qword ptr [rbp - 0x88]
    rax = v5241;

    // 0x18087bd5f: imul rcx, rax
    rcx = v6407;

    // 0x18087bd6d: mul rdx
    rax = v6413;

    // 0x18087bd70: or rdx, rcx
    rdx = v6409;

    // 0x18087bd8d: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3684;

    // 0x18087bd98: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3671;

    // 0x18087bda6: add rdx, rsi
    rdx = v6455;

    // 0x18087bda9: add rdx, rcx
    rdx = v6449;

    // 0x18087bdc6: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3552;

    // 0x18087bdd0: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3703;

    // 0x18087bde5: sub rax, rcx
    rax = v6520;

    // 0x18087bde8: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3011;

    // 0x18087bdef: imul rax, r15
    rax = v6522;

    // 0x18087bdf3: add rax, rcx
    rax = v6532;

    // 0x18087be04: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3578;

    // 0x18087be0b: add rcx, rdx
    rcx = v6550;

    // 0x18087be1e: mov rdx, rsi
    rdx = v6570;

    // 0x18087be21: mov r10, qword ptr [rbp - 0x90]
    r10 = v3855;

    // 0x18087be28: imul rdx, r10
    rdx = v6578;

    // 0x18087be2c: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4180;

    // 0x18087be39: mov r11, rdi
    r11 = v6596;

    // 0x18087be52: mov r11, qword ptr [rbp - 0x98]
    r11 = v4228;

    // 0x18087be5d: sub rsi, rdi
    rsi = v6616;

    // 0x18087be60: add rax, rdi
    rax = v6632;

    // 0x18087be7b: add rdx, rsi
    rdx = v6664;

    // 0x18087bede: add rdx, rax
    rdx = v6764;

    // 0x18087bee1: imul rdx, r15
    rdx = v6766;

    // 0x18087bef5: imul rsi, r10
    rsi = v6788;

    // 0x18087bf0d: sub rax, rdi
    rax = v6800;

    // 0x18087bf21: sub rax, r8
    rax = v6822;

    // 0x18087bf31: imul r9, qword ptr [rbp - 0xd8]
    r9 = v6854;

    // 0x18087bf54: add rcx, rdi
    rcx = v6896;

    // 0x18087bf57: add rcx, r8
    rcx = v6904;

    // 0x18087bf5d: add rcx, r10
    rcx = v6920;

    // 0x18087bf77: pop rbp
    rbp = v2057;

    // 0x1803e505a: mov rsp, r12
    rsp = v6278;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6293;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6306;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6319;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6332;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6245;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v6986;

    // 0x180019c53: mov rbp, rdx
    rbp = v6996;

    // 0x180019c56: mov rsi, rcx
    rsi = v6994;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v6053;

    // 0x180019c6b: mov rdi, r9
    rdi = v7008;

    // 0x180019c6e: imul rdi, rdx
    rdi = t18;

    // 0x180019c72: mov r8, rdi
    r8 = v7174;

    // 0x180019c75: shr r8, 0x20
    r8 = t19;

    // 0x180019c79: mov rcx, rdi
    rcx = v7174;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t20;

    // 0x180019c80: shr r8, cl
    r8 = t21;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7213;

    // 0x180019c97: sub rcx, r12
    rcx = v7215;

    // 0x180019ca3: xor rdi, r8
    rdi = t22;

    // 0x180019ca6: imul rdi, rdx
    rdi = t23;

    // 0x180019caa: xor rdi, r9
    rdi = t24;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7211;

    // 0x180019cb8: sub rcx, r13
    rcx = v7265;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7168;

    // 0x180019cc4: sub rax, r13
    rax = v7213;

    // 0x180019cd1: imul rcx, rdi
    rcx = t25;

    // 0x180019cdf: xor r15, rcx
    r15 = t26;

    // 0x180019ce7: mov rbp, rax
    rbp = v7288;

    // 0x180019cea: mov ecx, r15d
    rcx = t27;

    // 0x180019cfa: imul rcx, rdi
    rcx = t28;

    // 0x180019d08: xor rdx, rcx
    rdx = t29;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7342;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7349;

    // 0x180019d11: add rbp, rax
    rbp = v7288;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7286;

    // 0x180019d23: cmova rbp, rdx
    rbp = t30;

    // 0x180019d31: imul rax, rdi
    rax = t31;

    // 0x180019d44: xor rcx, r9
    rcx = t32;

    // 0x180019d47: xor rcx, rax
    rcx = t33;

    // 0x180019d54: imul rax, rdi
    rax = t34;

    // 0x180019d5f: sub r8, rax
    r8 = t35;

    // 0x180019d62: mov rdx, rbp
    rdx = v7395;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t36;
    *(uint8_t*)0x7fff001fee4e = t37;
    *(uint8_t*)0x7fff001fee4d = t38;
    *(uint8_t*)0x7fff001fee4c = t39;
    *(uint8_t*)0x7fff001fee4b = t40;
    *(uint8_t*)0x7fff001fee4a = t41;
    *(uint8_t*)0x7fff001fee49 = t42;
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
    *(uint8_t*)0x7fff001fee7f = t43;
    *(uint8_t*)0x7fff001fee7e = t44;
    *(uint8_t*)0x7fff001fee7d = t45;
    *(uint8_t*)0x7fff001fee7c = t46;
    *(uint8_t*)0x7fff001fee7b = t47;
    *(uint8_t*)0x7fff001fee7a = t48;
    *(uint8_t*)0x7fff001fee79 = t49;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t50;
    *(uint8_t*)0x7fff001fee26 = t51;
    *(uint8_t*)0x7fff001fee25 = t52;
    *(uint8_t*)0x7fff001fee24 = t53;
    *(uint8_t*)0x7fff001fee23 = t54;
    *(uint8_t*)0x7fff001fee22 = t55;
    *(uint8_t*)0x7fff001fee21 = t56;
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t57;
    *(uint8_t*)0x7fff001feebe = t58;
    *(uint8_t*)0x7fff001feebd = t59;
    *(uint8_t*)0x7fff001feebc = t60;
    *(uint8_t*)0x7fff001feebb = t61;
    *(uint8_t*)0x7fff001feeba = t62;
    *(uint8_t*)0x7fff001feeb9 = t63;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t64;
    *(uint8_t*)0x7fff001feec6 = t65;
    *(uint8_t*)0x7fff001feec5 = t66;
    *(uint8_t*)0x7fff001feec4 = t67;
    *(uint8_t*)0x7fff001feec3 = t68;
    *(uint8_t*)0x7fff001feec2 = t69;
    *(uint8_t*)0x7fff001feec1 = t70;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t71;
    *(uint8_t*)0x7fff001feee6 = t72;
    *(uint8_t*)0x7fff001feee5 = t73;
    *(uint8_t*)0x7fff001feee4 = t74;
    *(uint8_t*)0x7fff001feee3 = t75;
    *(uint8_t*)0x7fff001feee2 = t76;
    *(uint8_t*)0x7fff001feee1 = t77;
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
    *(uint8_t*)0x7fff001feeff = t78;
    *(uint8_t*)0x7fff001feefe = t79;
    *(uint8_t*)0x7fff001feefd = t80;
    *(uint8_t*)0x7fff001feefc = t81;
    *(uint8_t*)0x7fff001feefb = t82;
    *(uint8_t*)0x7fff001feefa = t83;
    *(uint8_t*)0x7fff001feef9 = t84;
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
    *(uint8_t*)0x7fff001fef0f = t85;
    *(uint8_t*)0x7fff001fef0e = t86;
    *(uint8_t*)0x7fff001fef0d = t87;
    *(uint8_t*)0x7fff001fef0c = t88;
    *(uint8_t*)0x7fff001fef0b = t89;
    *(uint8_t*)0x7fff001fef0a = t90;
    *(uint8_t*)0x7fff001fef09 = t91;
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
    *(uint8_t*)0x7fff001fef37 = t92;
    *(uint8_t*)0x7fff001fef36 = t93;
    *(uint8_t*)0x7fff001fef35 = t94;
    *(uint8_t*)0x7fff001fef34 = t95;
    *(uint8_t*)0x7fff001fef33 = t96;
    *(uint8_t*)0x7fff001fef32 = t97;
    *(uint8_t*)0x7fff001fef31 = t98;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t99;
    *(uint8_t*)0x7fff001fef66 = t100;
    *(uint8_t*)0x7fff001fef65 = t101;
    *(uint8_t*)0x7fff001fef64 = t102;
    *(uint8_t*)0x7fff001fef63 = t103;
    *(uint8_t*)0x7fff001fef62 = t104;
    *(uint8_t*)0x7fff001fef61 = t105;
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
    *(uint8_t*)0x7fff001fef7f = t106;
    *(uint8_t*)0x7fff001fef7e = t107;
    *(uint8_t*)0x7fff001fef7d = t108;
    *(uint8_t*)0x7fff001fef7c = t109;
    *(uint8_t*)0x7fff001fef7b = t110;
    *(uint8_t*)0x7fff001fef7a = t111;
    *(uint8_t*)0x7fff001fef79 = t112;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t113;
    *(uint8_t*)0x7fff001fefbe = t114;
    *(uint8_t*)0x7fff001fefbd = t115;
    *(uint8_t*)0x7fff001fefbc = t116;
    *(uint8_t*)0x7fff001fefbb = t117;
    *(uint8_t*)0x7fff001fefba = t118;
    *(uint8_t*)0x7fff001fefb9 = t119;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180404560: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d82226: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d82234: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180d82246: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180d82258: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180d8226d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18087b210: push rbp
    *(uint8_t*)0x7fff001fee37 = t113;
    *(uint8_t*)0x7fff001fee36 = t114;
    *(uint8_t*)0x7fff001fee35 = t115;
    *(uint8_t*)0x7fff001fee34 = t116;
    *(uint8_t*)0x7fff001fee33 = t117;
    *(uint8_t*)0x7fff001fee32 = t118;
    *(uint8_t*)0x7fff001fee31 = t119;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18087b223: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t120;
    *(uint8_t*)0x7fff001fedc6 = t121;
    *(uint8_t*)0x7fff001fedc5 = t122;
    *(uint8_t*)0x7fff001fedc4 = t123;
    *(uint8_t*)0x7fff001fedc3 = t124;
    *(uint8_t*)0x7fff001fedc2 = t125;
    *(uint8_t*)0x7fff001fedc1 = t126;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x18087b249: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xae83c272e57250eb;

    // 0x18087b24c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18087b25c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xae83c272e57250ec;

    // 0x18087b265: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2881;

    // 0x18087b2a1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x22faf19d0208c86c;

    // 0x18087b2bd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2848;

    // 0x18087b2da: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3011;

    // 0x18087b2e4: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2846;

    // 0x18087b2ef: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t127;
    *(uint8_t*)0x7fff001fedde = t128;
    *(uint8_t*)0x7fff001feddd = t129;
    *(uint8_t*)0x7fff001feddc = t130;
    *(uint8_t*)0x7fff001feddb = t131;
    *(uint8_t*)0x7fff001fedda = t132;
    *(uint8_t*)0x7fff001fedd9 = t133;
    *(uint64_t*)0x7fff001fedd8 = v3050;

    // 0x18087b30b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t134;
    *(uint8_t*)0x7fff001fee0e = t135;
    *(uint8_t*)0x7fff001fee0d = t136;
    *(uint8_t*)0x7fff001fee0c = t137;
    *(uint8_t*)0x7fff001fee0b = t138;
    *(uint8_t*)0x7fff001fee0a = t139;
    *(uint8_t*)0x7fff001fee09 = t140;
    *(uint64_t*)0x7fff001fee08 = v3077;

    // 0x18087b32c: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3107;

    // 0x18087b3df: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3128;

    // 0x18087b412: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2954;

    // 0x18087b423: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t141;
    *(uint8_t*)0x7fff001fede6 = t142;
    *(uint8_t*)0x7fff001fede5 = t143;
    *(uint8_t*)0x7fff001fede4 = t144;
    *(uint8_t*)0x7fff001fede3 = t145;
    *(uint8_t*)0x7fff001fede2 = t146;
    *(uint8_t*)0x7fff001fede1 = t147;
    *(uint64_t*)0x7fff001fede0 = v3396;

    // 0x18087b42e: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x2;
    *(uint64_t*)0x7fff001fed00 = v3423;

    // 0x18087b438: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0xf5;
    *(uint8_t*)0x7fff001fecd6 = 0xe8;
    *(uint8_t*)0x7fff001fecd5 = 0x72;
    *(uint8_t*)0x7fff001fecd4 = 0x62;
    *(uint8_t*)0x7fff001fecd3 = 0x26;
    *(uint8_t*)0x7fff001fecd2 = 0xee;
    *(uint8_t*)0x7fff001fecd1 = 0x1c;
    *(uint64_t*)0x7fff001fecd0 = v3438;

    // 0x18087b48a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd65feb9d40b89d7c;

    // 0x18087b49c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xa1;
    *(uint8_t*)0x7fff001fed56 = 0xad;
    *(uint8_t*)0x7fff001fed55 = 0xf3;
    *(uint8_t*)0x7fff001fed54 = 0x32;
    *(uint8_t*)0x7fff001fed53 = 0xcd;
    *(uint8_t*)0x7fff001fed52 = 0x5a;
    *(uint8_t*)0x7fff001fed51 = 0x43;
    *(uint64_t*)0x7fff001fed50 = v3552;

    // 0x18087b4a8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t148;
    *(uint8_t*)0x7fff001fed36 = t149;
    *(uint8_t*)0x7fff001fed35 = t150;
    *(uint8_t*)0x7fff001fed34 = t151;
    *(uint8_t*)0x7fff001fed33 = t152;
    *(uint8_t*)0x7fff001fed32 = t153;
    *(uint8_t*)0x7fff001fed31 = t154;
    *(uint64_t*)0x7fff001fed30 = v3565;

    // 0x18087b4b4: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v3578;

    // 0x18087b4c0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t155;
    *(uint8_t*)0x7fff001fee06 = t156;
    *(uint8_t*)0x7fff001fee05 = t157;
    *(uint8_t*)0x7fff001fee04 = t158;
    *(uint8_t*)0x7fff001fee03 = t159;
    *(uint8_t*)0x7fff001fee02 = t160;
    *(uint8_t*)0x7fff001fee01 = t161;
    *(uint64_t*)0x7fff001fee00 = v3591;

    // 0x18087b4cc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t162;
    *(uint8_t*)0x7fff001fed86 = t163;
    *(uint8_t*)0x7fff001fed85 = t164;
    *(uint8_t*)0x7fff001fed84 = t165;
    *(uint8_t*)0x7fff001fed83 = t166;
    *(uint8_t*)0x7fff001fed82 = t167;
    *(uint8_t*)0x7fff001fed81 = t168;
    *(uint64_t*)0x7fff001fed80 = v3604;

    // 0x18087b4db: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t169;
    *(uint8_t*)0x7fff001fedfe = t170;
    *(uint8_t*)0x7fff001fedfd = t171;
    *(uint8_t*)0x7fff001fedfc = t172;
    *(uint8_t*)0x7fff001fedfb = t173;
    *(uint8_t*)0x7fff001fedfa = t174;
    *(uint8_t*)0x7fff001fedf9 = t175;
    *(uint64_t*)0x7fff001fedf8 = v3617;

    // 0x18087b4e7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t176;
    *(uint8_t*)0x7fff001fed8e = t177;
    *(uint8_t*)0x7fff001fed8d = t178;
    *(uint8_t*)0x7fff001fed8c = t179;
    *(uint8_t*)0x7fff001fed8b = t180;
    *(uint8_t*)0x7fff001fed8a = t181;
    *(uint8_t*)0x7fff001fed89 = t182;
    *(uint64_t*)0x7fff001fed88 = v3630;

    // 0x18087b4f6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3643;

    // 0x18087b502: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3656;

    // 0x18087b516: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3671;

    // 0x18087b525: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3684;

    // 0x18087b53a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3703;

    // 0x18087b5c3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3855;

    // 0x18087b5eb: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x3;
    *(uint8_t*)0x7fff001fed0e = 0xd9;
    *(uint8_t*)0x7fff001fed0d = 0x85;
    *(uint8_t*)0x7fff001fed0c = 0x6;
    *(uint8_t*)0x7fff001fed0b = 0x15;
    *(uint8_t*)0x7fff001fed0a = 0x7c;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3896;

    // 0x18087b5f5: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x18087b634: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x2c;
    *(uint8_t*)0x7fff001fed16 = 0x67;
    *(uint8_t*)0x7fff001fed15 = 0x78;
    *(uint8_t*)0x7fff001fed14 = 0x71;
    *(uint8_t*)0x7fff001fed13 = 0x14;
    *(uint8_t*)0x7fff001fed12 = 0x12;
    *(uint8_t*)0x7fff001fed11 = 0xbe;
    *(uint64_t*)0x7fff001fed10 = v3980;

    // 0x18087b63f: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18087b68c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x8b;
    *(uint8_t*)0x7fff001fed1e = 0x98;
    *(uint8_t*)0x7fff001fed1d = 0x64;
    *(uint8_t*)0x7fff001fed1c = 0x3e;
    *(uint8_t*)0x7fff001fed1b = 0x95;
    *(uint8_t*)0x7fff001fed1a = 0x42;
    *(uint8_t*)0x7fff001fed19 = 0xeb;
    *(uint64_t*)0x7fff001fed18 = v4089;

    // 0x18087b69a: mov dword ptr [rbp - 0xbc], esi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x18087b6ad: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3798;

    // 0x18087b6d6: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x2d;
    *(uint8_t*)0x7fff001fecf6 = 0x38;
    *(uint8_t*)0x7fff001fecf5 = 0xef;
    *(uint8_t*)0x7fff001fecf4 = 0x28;
    *(uint8_t*)0x7fff001fecf3 = 0x1f;
    *(uint8_t*)0x7fff001fecf2 = 0xa1;
    *(uint8_t*)0x7fff001fecf1 = 0x27;
    *(uint64_t*)0x7fff001fecf0 = v4180;

    // 0x18087b6f9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4228;

    // 0x18087b70b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4252;

    // 0x18087b714: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4270;

    // 0x18087b71f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4288;

    // 0x18087b76c: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x18087b7b3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4465;

    // 0x18087b7cb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf5ac986204a37bd8;

    // 0x18087b7d2: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18087b811: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5d8d9e07271d48c4;

    // 0x18087b81a: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4580;

    // 0x18087b82e: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4343;

    // 0x18087b866: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x47db1c126ae50d0d;

    // 0x18087b8d8: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4847;

    // 0x18087b8e3: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xb2;
    *(uint8_t*)0x7fff001fed2e = 0x2d;
    *(uint8_t*)0x7fff001fed2d = 0x33;
    *(uint8_t*)0x7fff001fed2c = 0x5b;
    *(uint8_t*)0x7fff001fed2b = 0xd4;
    *(uint8_t*)0x7fff001fed2a = 0xeb;
    *(uint8_t*)0x7fff001fed29 = 0xaa;
    *(uint64_t*)0x7fff001fed28 = v4869;

    // 0x18087b90c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t183;
    *(uint8_t*)0x7fff001fed8e = t184;
    *(uint8_t*)0x7fff001fed8d = t185;
    *(uint8_t*)0x7fff001fed8c = t186;
    *(uint8_t*)0x7fff001fed8b = t187;
    *(uint8_t*)0x7fff001fed8a = t188;
    *(uint8_t*)0x7fff001fed89 = t189;
    *(uint64_t*)0x7fff001fed88 = v4913;

    // 0x18087b928: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t190;
    *(uint8_t*)0x7fff001fee06 = t191;
    *(uint8_t*)0x7fff001fee05 = t192;
    *(uint8_t*)0x7fff001fee04 = t193;
    *(uint8_t*)0x7fff001fee03 = t194;
    *(uint8_t*)0x7fff001fee02 = t195;
    *(uint8_t*)0x7fff001fee01 = t196;
    *(uint64_t*)0x7fff001fee00 = v4948;

    // 0x18087b99f: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4911;

    // 0x18087b9ad: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t197;
    *(uint8_t*)0x7fff001fee0e = t198;
    *(uint8_t*)0x7fff001fee0d = t199;
    *(uint8_t*)0x7fff001fee0c = t200;
    *(uint8_t*)0x7fff001fee0b = t201;
    *(uint8_t*)0x7fff001fee0a = t202;
    *(uint8_t*)0x7fff001fee09 = t203;
    *(uint64_t*)0x7fff001fee08 = v5100;

    // 0x18087b9c6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t204;
    *(uint8_t*)0x7fff001fed86 = t205;
    *(uint8_t*)0x7fff001fed85 = t206;
    *(uint8_t*)0x7fff001fed84 = t207;
    *(uint8_t*)0x7fff001fed83 = t208;
    *(uint8_t*)0x7fff001fed82 = t209;
    *(uint8_t*)0x7fff001fed81 = t210;
    *(uint64_t*)0x7fff001fed80 = v5135;

    // 0x18087ba29: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5241;

    // 0x18087ba66: mov dword ptr [rbp - 0x18], r9d
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x18087ba91: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5384;

    // 0x18087baa2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5405;

    // 0x18087bb06: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5442;

    // 0x18087bb16: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5557;

    // 0x18087bb2f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5586;

    // 0x18087bb45: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5619;

    // 0x18087bb4f: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5642;

    // 0x18087bb5b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5661;

    // 0x18087bb73: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5708;

    // 0x18087bb81: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18087bb8b: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087bb94: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18087bbb0: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18087bbbf: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087bbd4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5889;

    // 0x18087bbe9: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087bbf2: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087bc03: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087bc17: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087bc24: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087bc3f: mov qword ptr [r8 + r9], rdi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6053;

    // 0x18087bc43: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087bcef: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0xb2;
    *(uint8_t*)0x7fff001fee46 = 0x2d;
    *(uint8_t*)0x7fff001fee45 = 0x33;
    *(uint8_t*)0x7fff001fee44 = 0x5b;
    *(uint8_t*)0x7fff001fee43 = 0xd4;
    *(uint8_t*)0x7fff001fee42 = 0xeb;
    *(uint8_t*)0x7fff001fee41 = 0xaa;
    *(uint64_t*)0x7fff001fee40 = v6280;

    // 0x18087bcfa: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t211;
    *(uint8_t*)0x7fff001fee7e = t212;
    *(uint8_t*)0x7fff001fee7d = t213;
    *(uint8_t*)0x7fff001fee7c = t214;
    *(uint8_t*)0x7fff001fee7b = t215;
    *(uint8_t*)0x7fff001fee7a = t216;
    *(uint8_t*)0x7fff001fee79 = t217;
    *(uint64_t*)0x7fff001fee78 = v6293;

    // 0x18087bd03: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t218;
    *(uint8_t*)0x7fff001feebe = t219;
    *(uint8_t*)0x7fff001feebd = t220;
    *(uint8_t*)0x7fff001feebc = t221;
    *(uint8_t*)0x7fff001feebb = t222;
    *(uint8_t*)0x7fff001feeba = t223;
    *(uint8_t*)0x7fff001feeb9 = t224;
    *(uint64_t*)0x7fff001feeb8 = v6306;

    // 0x18087bd0c: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t225;
    *(uint8_t*)0x7fff001feec6 = t226;
    *(uint8_t*)0x7fff001feec5 = t227;
    *(uint8_t*)0x7fff001feec4 = t228;
    *(uint8_t*)0x7fff001feec3 = t229;
    *(uint8_t*)0x7fff001feec2 = t230;
    *(uint8_t*)0x7fff001feec1 = t231;
    *(uint64_t*)0x7fff001feec0 = v6319;

    // 0x18087bd1b: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t232;
    *(uint8_t*)0x7fff001fef0e = t233;
    *(uint8_t*)0x7fff001fef0d = t234;
    *(uint8_t*)0x7fff001fef0c = t235;
    *(uint8_t*)0x7fff001fef0b = t236;
    *(uint8_t*)0x7fff001fef0a = t237;
    *(uint8_t*)0x7fff001fef09 = t238;
    *(uint64_t*)0x7fff001fef08 = v6332;

    // 0x18087bd27: mov qword ptr [r12 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v6345;

    // 0x18087bd33: mov qword ptr [r12 + 0x148], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v6358;

    // 0x18087bd3b: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v6245;

    // 0x18087bdac: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v6459;

    // 0x18087bdb4: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v6472;

    // 0x18087be7e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6684;

    // 0x18087be90: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6703;

    // 0x18087bea2: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6716;

    // 0x18087bebe: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6739;

    // 0x1803e505d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x1803e5062;

    // 0x1803e506a: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x1803e506f;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t239;
    *(uint8_t*)0x7fff001feff6 = t240;
    *(uint8_t*)0x7fff001feff5 = t241;
    *(uint8_t*)0x7fff001feff4 = t242;
    *(uint8_t*)0x7fff001feff3 = t243;
    *(uint8_t*)0x7fff001feff2 = t244;
    *(uint8_t*)0x7fff001feff1 = t245;
    *(uint64_t*)0x7fff001feff0 = v7002;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t246;
    *(uint8_t*)0x7fff001fefee = t247;
    *(uint8_t*)0x7fff001fefed = t248;
    *(uint8_t*)0x7fff001fefec = t249;
    *(uint8_t*)0x7fff001fefeb = t250;
    *(uint8_t*)0x7fff001fefea = t251;
    *(uint8_t*)0x7fff001fefe9 = t252;
    *(uint64_t*)0x7fff001fefe8 = v7006;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t253;
    *(uint8_t*)0x7fff001fefe6 = t254;
    *(uint8_t*)0x7fff001fefe5 = t255;
    *(uint8_t*)0x7fff001fefe4 = t256;
    *(uint8_t*)0x7fff001fefe3 = t257;
    *(uint8_t*)0x7fff001fefe2 = t258;
    *(uint8_t*)0x7fff001fefe1 = t259;
    *(uint64_t*)0x7fff001fefe0 = v7026;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7016;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t260;
    *(uint8_t*)0x7fff001fefd6 = t261;
    *(uint8_t*)0x7fff001fefd5 = t262;
    *(uint8_t*)0x7fff001fefd4 = t263;
    *(uint8_t*)0x7fff001fefd3 = t264;
    *(uint8_t*)0x7fff001fefd2 = t265;
    *(uint8_t*)0x7fff001fefd1 = t266;
    *(uint64_t*)0x7fff001fefd0 = v7022;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t267;
    *(uint8_t*)0x7fff001fefce = t268;
    *(uint8_t*)0x7fff001fefcd = t269;
    *(uint8_t*)0x7fff001fefcc = t270;
    *(uint8_t*)0x7fff001fefcb = t271;
    *(uint8_t*)0x7fff001fefca = t272;
    *(uint8_t*)0x7fff001fefc9 = t273;
    *(uint64_t*)0x7fff001fefc8 = v6980;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t274;
    *(uint8_t*)0x7fff001fefc6 = t275;
    *(uint8_t*)0x7fff001fefc5 = t276;
    *(uint8_t*)0x7fff001fefc4 = t277;
    *(uint8_t*)0x7fff001fefc3 = t278;
    *(uint8_t*)0x7fff001fefc2 = t279;
    *(uint8_t*)0x7fff001fefc1 = t280;
    *(uint64_t*)0x7fff001fefc0 = v7036;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t281;
    *(uint8_t*)0x7fff001fefbe = t282;
    *(uint8_t*)0x7fff001fefbd = t283;
    *(uint8_t*)0x7fff001fefbc = t284;
    *(uint8_t*)0x7fff001fefbb = t285;
    *(uint8_t*)0x7fff001fefba = t286;
    *(uint8_t*)0x7fff001fefb9 = t287;
    *(uint64_t*)0x7fff001fefb8 = v7014;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7168;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7168;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t288;
    *(uint8_t*)0x7fff001fefb6 = t289;
    *(uint8_t*)0x7fff001fefb5 = t290;
    *(uint8_t*)0x7fff001fefb4 = t291;
    *(uint8_t*)0x7fff001fefb3 = t292;
    *(uint8_t*)0x7fff001fefb2 = t293;
    *(uint8_t*)0x7fff001fefb1 = t294;
    *(uint64_t*)0x7fff001fefb0 = v7162;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7267;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t295;
    *(uint8_t*)0x7fff001fef86 = t296;
    *(uint8_t*)0x7fff001fef85 = t297;
    *(uint8_t*)0x7fff001fef84 = t298;
    *(uint8_t*)0x7fff001fef83 = t299;
    *(uint8_t*)0x7fff001fef82 = t300;
    *(uint8_t*)0x7fff001fef81 = t301;
    *(uint64_t*)0x7fff001fef80 = v7164;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t302;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7286;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t303;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t304;
    *(uint8_t*)0x7fff001fefa6 = t305;
    *(uint8_t*)0x7fff001fefa5 = t306;
    *(uint8_t*)0x7fff001fefa4 = t307;
    *(uint8_t*)0x7fff001fefa3 = t308;
    *(uint8_t*)0x7fff001fefa2 = t309;
    *(uint8_t*)0x7fff001fefa1 = t310;
    *(uint64_t*)0x7fff001fefa0 = v7008;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t350;
    *(uint8_t*)0x0 = t350;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t351;
    *(uint8_t*)0x0 = t351;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t352;
    *(uint8_t*)0x0 = t352;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t353;
    *(uint8_t*)0x0 = t353;
```

# Devirtualized pseudocode — chain bdll_180396136

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180396136` |
| seed | `0xcdaa10749a6dbbbe` |
| insns_emulated | `3186` |
| expected_insns | `715` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x53a4eff2cd5b20a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 720 |
| raw mem_writes | 5833 |
| stmts after lifting | 1907 |
| constant-only writes before fold | 1201 |
| constant-only writes after fold  | 1201 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 615 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x53a4eff2cd5b20a2
```

## CSE common sub-expressions

```
    t1 = (v3417 ^ v3365)
    t2 = -(v5189)
    t3 = (v5205 - v5201)
    t4 = (v5189 + v5225)
    t5 = -(v5225)
    t6 = (v5305 + v5233)
    t7 = -(v3391)
    t8 = (v3313 - v5326)
    t9 = (v5627 - v5629)
   t10 = (v5803 - v5606)
   t11 = -(v5838)
   t12 = (v5842 - v5850)
   t13 = (v5838 + v5864)
   t14 = -(v5864)
   t15 = (v5888 + v5872)
   t16 = (v6477 * v6475)
   t17 = (v6483 >> 0x20)
   t18 = (v6492 >> 0x3c)
   t19 = (v6485 >> (zext<64>(extract<7:0>(v6494)) & 0x3f))
   t20 = (v6501 ^ v6479)
   t21 = (v6510 * v6475)
   t22 = (v6517 ^ v6473)
   t23 = (v6528 * v6521)
   t24 = -(v6530)
   t25 = (v6546 * v6521)
   t26 = -(v6548)
   t27 = (v6564 * v6521)
   t28 = -(v6566)
   t29 = (v6582 * v6521)
   t30 = (v6588 ^ v6473)
   t31 = (v6590 ^ v6584)
   t32 = (v6604 * v6521)
   t33 = (v6610 - v6606)
   t34 = extract<63:56>(v2059)
   t35 = extract<55:48>(v2059)
   t36 = extract<47:40>(v2059)
   t37 = extract<39:32>(v2059)
   t38 = extract<31:24>(v2059)
   t39 = extract<23:16>(v2059)
   t40 = extract<15:8>(v2059)
   t41 = extract<63:56>(v2050)
   t42 = extract<55:48>(v2050)
   t43 = extract<47:40>(v2050)
   t44 = extract<39:32>(v2050)
   t45 = extract<31:24>(v2050)
   t46 = extract<23:16>(v2050)
   t47 = extract<15:8>(v2050)
   t48 = extract<63:56>(v2056)
   t49 = extract<55:48>(v2056)
   t50 = extract<47:40>(v2056)
   t51 = extract<39:32>(v2056)
   t52 = extract<31:24>(v2056)
   t53 = extract<23:16>(v2056)
   t54 = extract<15:8>(v2056)
   t55 = extract<63:56>(v2048)
   t56 = extract<55:48>(v2048)
   t57 = extract<47:40>(v2048)
   t58 = extract<39:32>(v2048)
   t59 = extract<31:24>(v2048)
   t60 = extract<23:16>(v2048)
   t61 = extract<15:8>(v2048)
   t62 = extract<63:56>(v2049)
   t63 = extract<55:48>(v2049)
   t64 = extract<47:40>(v2049)
   t65 = extract<39:32>(v2049)
   t66 = extract<31:24>(v2049)
   t67 = extract<23:16>(v2049)
   t68 = extract<15:8>(v2049)
   t69 = extract<63:56>(v2055)
   t70 = extract<55:48>(v2055)
   t71 = extract<47:40>(v2055)
   t72 = extract<39:32>(v2055)
   t73 = extract<31:24>(v2055)
   t74 = extract<23:16>(v2055)
   t75 = extract<15:8>(v2055)
   t76 = extract<63:56>(v2054)
   t77 = extract<55:48>(v2054)
   t78 = extract<47:40>(v2054)
   t79 = extract<39:32>(v2054)
   t80 = extract<31:24>(v2054)
   t81 = extract<23:16>(v2054)
   t82 = extract<15:8>(v2054)
   t83 = extract<63:56>(v2051)
   t84 = extract<55:48>(v2051)
   t85 = extract<47:40>(v2051)
   t86 = extract<39:32>(v2051)
   t87 = extract<31:24>(v2051)
   t88 = extract<23:16>(v2051)
   t89 = extract<15:8>(v2051)
   t90 = extract<63:56>(v2247)
   t91 = extract<55:48>(v2247)
   t92 = extract<47:40>(v2247)
   t93 = extract<39:32>(v2247)
   t94 = extract<31:24>(v2247)
   t95 = extract<23:16>(v2247)
   t96 = extract<15:8>(v2247)
   t97 = extract<63:56>(v2058)
   t98 = extract<55:48>(v2058)
   t99 = extract<47:40>(v2058)
  t100 = extract<39:32>(v2058)
  t101 = extract<31:24>(v2058)
  t102 = extract<23:16>(v2058)
  t103 = extract<15:8>(v2058)
  t104 = extract<63:56>(v2053)
  t105 = extract<55:48>(v2053)
  t106 = extract<47:40>(v2053)
  t107 = extract<39:32>(v2053)
  t108 = extract<31:24>(v2053)
  t109 = extract<23:16>(v2053)
  t110 = extract<15:8>(v2053)
  t111 = extract<63:56>(v2057)
  t112 = extract<55:48>(v2057)
  t113 = extract<47:40>(v2057)
  t114 = extract<39:32>(v2057)
  t115 = extract<31:24>(v2057)
  t116 = extract<23:16>(v2057)
  t117 = extract<15:8>(v2057)
  t118 = extract<63:56>(v3300)
  t119 = extract<55:48>(v3300)
  t120 = extract<47:40>(v3300)
  t121 = extract<39:32>(v3300)
  t122 = extract<31:24>(v3300)
  t123 = extract<23:16>(v3300)
  t124 = extract<15:8>(v3300)
  t125 = extract<63:56>(v3313)
  t126 = extract<55:48>(v3313)
  t127 = extract<47:40>(v3313)
  t128 = extract<39:32>(v3313)
  t129 = extract<31:24>(v3313)
  t130 = extract<23:16>(v3313)
  t131 = extract<15:8>(v3313)
  t132 = extract<63:56>(v3326)
  t133 = extract<55:48>(v3326)
  t134 = extract<47:40>(v3326)
  t135 = extract<39:32>(v3326)
  t136 = extract<31:24>(v3326)
  t137 = extract<23:16>(v3326)
  t138 = extract<15:8>(v3326)
  t139 = extract<63:56>(v3352)
  t140 = extract<55:48>(v3352)
  t141 = extract<47:40>(v3352)
  t142 = extract<39:32>(v3352)
  t143 = extract<31:24>(v3352)
  t144 = extract<23:16>(v3352)
  t145 = extract<15:8>(v3352)
  t146 = extract<63:56>(v3365)
  t147 = extract<55:48>(v3365)
  t148 = extract<47:40>(v3365)
  t149 = extract<39:32>(v3365)
  t150 = extract<31:24>(v3365)
  t151 = extract<23:16>(v3365)
  t152 = extract<15:8>(v3365)
  t153 = extract<63:56>(v3378)
  t154 = extract<55:48>(v3378)
  t155 = extract<47:40>(v3378)
  t156 = extract<39:32>(v3378)
  t157 = extract<31:24>(v3378)
  t158 = extract<23:16>(v3378)
  t159 = extract<15:8>(v3378)
  t160 = extract<63:56>(v3391)
  t161 = extract<55:48>(v3391)
  t162 = extract<47:40>(v3391)
  t163 = extract<39:32>(v3391)
  t164 = extract<31:24>(v3391)
  t165 = extract<23:16>(v3391)
  t166 = extract<15:8>(v3391)
  t167 = extract<63:56>(v3855)
  t168 = extract<55:48>(v3855)
  t169 = extract<47:40>(v3855)
  t170 = extract<39:32>(v3855)
  t171 = extract<31:24>(v3855)
  t172 = extract<23:16>(v3855)
  t173 = extract<15:8>(v3855)
  t174 = extract<63:56>((v3313 - v5326))
  t175 = extract<55:48>((v3313 - v5326))
  t176 = extract<47:40>((v3313 - v5326))
  t177 = extract<39:32>((v3313 - v5326))
  t178 = extract<31:24>((v3313 - v5326))
  t179 = extract<23:16>((v3313 - v5326))
  t180 = extract<15:8>((v3313 - v5326))
  t181 = extract<63:56>(v5309)
  t182 = extract<55:48>(v5309)
  t183 = extract<47:40>(v5309)
  t184 = extract<39:32>(v5309)
  t185 = extract<31:24>(v5309)
  t186 = extract<23:16>(v5309)
  t187 = extract<15:8>(v5309)
  t188 = extract<63:56>(v5463)
  t189 = extract<55:48>(v5463)
  t190 = extract<47:40>(v5463)
  t191 = extract<39:32>(v5463)
  t192 = extract<31:24>(v5463)
  t193 = extract<23:16>(v5463)
  t194 = extract<15:8>(v5463)
  t195 = extract<63:56>(v5608)
  t196 = extract<55:48>(v5608)
  t197 = extract<47:40>(v5608)
  t198 = extract<39:32>(v5608)
  t199 = extract<31:24>(v5608)
  t200 = extract<23:16>(v5608)
  t201 = extract<15:8>(v5608)
  t202 = extract<63:56>(v5643)
  t203 = extract<55:48>(v5643)
  t204 = extract<47:40>(v5643)
  t205 = extract<39:32>(v5643)
  t206 = extract<31:24>(v5643)
  t207 = extract<23:16>(v5643)
  t208 = extract<15:8>(v5643)
  t209 = extract<63:56>(v5788)
  t210 = extract<55:48>(v5788)
  t211 = extract<47:40>(v5788)
  t212 = extract<39:32>(v5788)
  t213 = extract<31:24>(v5788)
  t214 = extract<23:16>(v5788)
  t215 = extract<15:8>(v5788)
  t216 = extract<63:56>(v5817)
  t217 = extract<55:48>(v5817)
  t218 = extract<47:40>(v5817)
  t219 = extract<39:32>(v5817)
  t220 = extract<31:24>(v5817)
  t221 = extract<23:16>(v5817)
  t222 = extract<15:8>(v5817)
  t223 = extract<63:56>(v5892)
  t224 = extract<55:48>(v5892)
  t225 = extract<47:40>(v5892)
  t226 = extract<39:32>(v5892)
  t227 = extract<31:24>(v5892)
  t228 = extract<23:16>(v5892)
  t229 = extract<15:8>(v5892)
  t230 = extract<63:56>(v6349)
  t231 = extract<55:48>(v6349)
  t232 = extract<47:40>(v6349)
  t233 = extract<39:32>(v6349)
  t234 = extract<31:24>(v6349)
  t235 = extract<23:16>(v6349)
  t236 = extract<15:8>(v6349)
  t237 = extract<63:56>(v6353)
  t238 = extract<55:48>(v6353)
  t239 = extract<47:40>(v6353)
  t240 = extract<39:32>(v6353)
  t241 = extract<31:24>(v6353)
  t242 = extract<23:16>(v6353)
  t243 = extract<15:8>(v6353)
  t244 = extract<63:56>(v6369)
  t245 = extract<55:48>(v6369)
  t246 = extract<47:40>(v6369)
  t247 = extract<39:32>(v6369)
  t248 = extract<31:24>(v6369)
  t249 = extract<23:16>(v6369)
  t250 = extract<15:8>(v6369)
  t251 = extract<63:56>(v6327)
  t252 = extract<55:48>(v6327)
  t253 = extract<47:40>(v6327)
  t254 = extract<39:32>(v6327)
  t255 = extract<31:24>(v6327)
  t256 = extract<23:16>(v6327)
  t257 = extract<15:8>(v6327)
  t258 = extract<63:56>(v6361)
  t259 = extract<55:48>(v6361)
  t260 = extract<47:40>(v6361)
  t261 = extract<39:32>(v6361)
  t262 = extract<31:24>(v6361)
  t263 = extract<23:16>(v6361)
  t264 = extract<15:8>(v6361)
  t265 = extract<7:0>(v6606)
  t266 = (0x2 * extract<7:0>(v6606))
  t267 = (0x3 * extract<7:0>(v6606))
  t268 = (0x4 * extract<7:0>(v6606))
  t269 = (0x5 * extract<7:0>(v6606))
  t270 = (0x6 * extract<7:0>(v6606))
  t271 = (0x7 * extract<7:0>(v6606))
  t272 = (0x8 * extract<7:0>(v6606))
  t273 = (0x9 * extract<7:0>(v6606))
  t274 = (0xa * extract<7:0>(v6606))
  t275 = (0xb * extract<7:0>(v6606))
  t276 = (0xc * extract<7:0>(v6606))
  t277 = (0xd * extract<7:0>(v6606))
  t278 = (0xe * extract<7:0>(v6606))
  t279 = (0xf * extract<7:0>(v6606))
  t280 = (0x10 * extract<7:0>(v6606))
  t281 = (0x11 * extract<7:0>(v6606))
  t282 = (0x12 * extract<7:0>(v6606))
  t283 = (0x13 * extract<7:0>(v6606))
  t284 = (0x14 * extract<7:0>(v6606))
  t285 = (0x15 * extract<7:0>(v6606))
  t286 = (0x16 * extract<7:0>(v6606))
  t287 = (0x17 * extract<7:0>(v6606))
  t288 = (0x18 * extract<7:0>(v6606))
  t289 = (0x19 * extract<7:0>(v6606))
  t290 = (0x1a * extract<7:0>(v6606))
  t291 = (0x1b * extract<7:0>(v6606))
  t292 = (0x1c * extract<7:0>(v6606))
  t293 = (0x1d * extract<7:0>(v6606))
  t294 = (0x1e * extract<7:0>(v6606))
  t295 = (0x1f * extract<7:0>(v6606))
  t296 = (0x20 * extract<7:0>(v6606))
  t297 = (0x21 * extract<7:0>(v6606))
  t298 = (0x22 * extract<7:0>(v6606))
  t299 = (0x23 * extract<7:0>(v6606))
  t300 = (0x24 * extract<7:0>(v6606))
  t301 = (0x25 * extract<7:0>(v6606))
  t302 = (0x26 * extract<7:0>(v6606))
  t303 = (0x27 * extract<7:0>(v6606))
  t304 = (0x28 * extract<7:0>(v6606))
  t305 = (0x29 * extract<7:0>(v6606))
  t306 = (0x2a * extract<7:0>(v6606))
  t307 = (0x2b * extract<7:0>(v6606))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181430588: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810cb25a: mov rbp, rsp
    rbp = v2770;

    // 0x1810cb264: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1810cb26c: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1810cb28b: mov rsi, rbx
    rsi = v2807;

    // 0x1810cb2c2: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x1810cb303: imul rcx, r9
    rcx = v2827;

    // 0x1810cb317: mov rdx, r11
    rdx = v2865;

    // 0x1810cb31a: mov r15, r11
    r15 = v2865;

    // 0x1810cb31d: xor r15, r10
    r15 = v2954;

    // 0x1810cb324: mov rcx, r15
    rcx = v2967;

    // 0x1810cb32b: mov rdi, r15
    rdi = v2967;

    // 0x1810cb335: mov rsi, r12
    rsi = v2673;

    // 0x1810cb342: mov r13, r11
    r13 = v2865;

    // 0x1810cb345: xor r13, r12
    r13 = v2998;

    // 0x1810cb34c: mov rcx, r13
    rcx = v3009;

    // 0x1810cb353: mov r11, r13
    r11 = v3009;

    // 0x1810cb385: mov r13, rdx
    r13 = v2956;

    // 0x1810cb388: mov r11, rdx
    r11 = v2956;

    // 0x1810cb38b: xor r11, r10
    r11 = v3076;

    // 0x1810cb392: mov rcx, r11
    rcx = v3089;

    // 0x1810cb399: mov r12, r11
    r12 = v3089;

    // 0x1810cb3ce: mov r15, rdx
    r15 = v2956;

    // 0x1810cb3d1: xor r15, r11
    r15 = v3161;

    // 0x1810cb3d8: mov rcx, r15
    rcx = v3172;

    // 0x1810cb3df: mov r12, r15
    r12 = v3172;

    // 0x1810cb429: add rcx, qword ptr [rsi + 0x50]
    rcx = v2234;

    // 0x1810cb434: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x1810cb43b: mov rcx, qword ptr [rsi + 0x38]
    rcx = v2050;

    // 0x1810cb443: mov rcx, qword ptr [rsi + 0x78]
    rcx = v2048;

    // 0x1810cb44b: mov rcx, qword ptr [rsi + 0x80]
    rcx = v2049;

    // 0x1810cb467: mov rcx, qword ptr [rsi + 0xa0]
    rcx = v2055;

    // 0x1810cb475: mov r15, qword ptr [rsi + 0x120]
    r15 = v2058;

    // 0x1810cb483: mov rcx, qword ptr [rsi + 0x138]
    rcx = v2053;

    // 0x1810cb491: mov rcx, qword ptr [rsi + 0x178]
    rcx = v2057;

    // 0x1810cb4ad: mov r10, qword ptr [rsi + 8]
    r10 = v2059;

    // 0x1810cb4cc: mov rax, rbx
    rax = v2807;

    // 0x1810cb4df: imul rcx, r9
    rcx = v3444;

    // 0x1810cb4fa: mov rax, rbx
    rax = v2807;

    // 0x1810cb50d: imul rcx, r9
    rcx = v3504;

    // 0x1810cb538: imul rax, r9
    rax = v3562;

    // 0x1810cb546: mov r11, r13
    r11 = v3078;

    // 0x1810cb549: xor r11, r9
    r11 = v3574;

    // 0x1810cb550: mov rcx, r11
    rcx = v3585;

    // 0x1810cb557: mov rbx, r11
    rbx = v3585;

    // 0x1810cb57c: mov r9, rsi
    r9 = v3421;

    // 0x1810cb57f: xor r9, rax
    r9 = v3652;

    // 0x1810cb586: mov rcx, r9
    rcx = v3663;

    // 0x1810cb58d: mov rdx, r9
    rdx = v3663;

    // 0x1810cb5af: mov r9, rsi
    r9 = v3421;

    // 0x1810cb5b2: xor r9, rdi
    r9 = v3721;

    // 0x1810cb5b9: mov rcx, r9
    rcx = v3732;

    // 0x1810cb5c0: mov rax, r9
    rax = v3732;

    // 0x1810cb5eb: mov rdi, rsi
    rdi = v3421;

    // 0x1810cb5ee: xor rdi, rdx
    rdi = v3788;

    // 0x1810cb5f5: mov rcx, rdi
    rcx = v3799;

    // 0x1810cb5fc: mov r11, rdi
    r11 = v3799;

    // 0x1810cb61d: xor r10, r15
    r10 = t1;

    // 0x1810cb650: sub rdx, rdi
    rdx = v3909;

    // 0x1810cb653: imul rdx, r10
    rdx = v3911;

    // 0x1810cb667: mov r11, rsi
    r11 = v3421;

    // 0x1810cb66e: xor r11, r9
    r11 = v3932;

    // 0x1810cb675: mov rcx, r11
    rcx = v3954;

    // 0x1810cb67c: mov r15, r11
    r15 = v3954;

    // 0x1810cb6a7: mov rbx, r9
    rbx = v4025;

    // 0x1810cb6b4: mov r11, rsi
    r11 = v3421;

    // 0x1810cb6b7: xor r11, r9
    r11 = v4029;

    // 0x1810cb6be: mov rcx, r11
    rcx = v4040;

    // 0x1810cb6c5: mov rsi, r11
    rsi = v4040;

    // 0x1810cb6ea: add rdx, rdi
    rdx = v3919;

    // 0x1810cb6ed: mov rax, rsi
    rax = v4100;

    // 0x1810cb704: add r10, rdx
    r10 = v4118;

    // 0x1810cb711: mov rdi, r13
    rdi = v3078;

    // 0x1810cb714: xor rdi, rdx
    rdi = v4158;

    // 0x1810cb71b: mov rcx, rdi
    rcx = v4169;

    // 0x1810cb722: mov rax, rdi
    rax = v4169;

    // 0x1810cb736: mov r11, r13
    r11 = v3078;

    // 0x1810cb739: xor r11, r9
    r11 = v4198;

    // 0x1810cb740: mov rcx, r11
    rcx = v4209;

    // 0x1810cb747: mov r14, r11
    r14 = v4209;

    // 0x1810cb76f: mov r11, rcx
    r11 = v4269;

    // 0x1810cb783: mov rdi, r13
    rdi = v3078;

    // 0x1810cb786: xor rdi, rdx
    rdi = v4289;

    // 0x1810cb78d: mov rcx, rdi
    rcx = v4300;

    // 0x1810cb794: mov r9, rdi
    r9 = v4300;

    // 0x1810cb7b5: mov rdx, rcx
    rdx = v4349;

    // 0x1810cb7cf: mov r14, r10
    r14 = v4150;

    // 0x1810cb7dc: mov rdi, r14
    rdi = v4395;

    // 0x1810cb7df: imul rdi, rcx
    rdi = v4416;

    // 0x1810cb7e3: mov rcx, r11
    rcx = v4276;

    // 0x1810cb7f6: mov r11, r13
    r11 = v3078;

    // 0x1810cb7f9: xor r11, r9
    r11 = v4433;

    // 0x1810cb800: mov rcx, r11
    rcx = v4444;

    // 0x1810cb807: mov r15, r11
    r15 = v4444;

    // 0x1810cb80e: shr r15, cl
    r15 = v4459;

    // 0x1810cb840: mov r11, rsi
    r11 = v4524;

    // 0x1810cb851: mov rsi, r13
    rsi = v3078;

    // 0x1810cb854: xor rsi, rdx
    rsi = v4544;

    // 0x1810cb85b: mov rcx, rsi
    rcx = v4555;

    // 0x1810cb862: mov r9, rsi
    r9 = v4555;

    // 0x1810cb89e: lea rax, [rdi + rdx]
    rax = v4418;

    // 0x1810cb8b3: add rax, r14
    rax = v4665;

    // 0x1810cb8c0: mov rbx, r13
    rbx = v3078;

    // 0x1810cb8c3: mov r11, r13
    r11 = v3078;

    // 0x1810cb8c6: xor r11, rsi
    r11 = v4675;

    // 0x1810cb8cd: mov rcx, r11
    rcx = v4688;

    // 0x1810cb8d4: mov r15, r11
    r15 = v4688;

    // 0x1810cb8eb: xor r13, r11
    r13 = v4724;

    // 0x1810cb8f2: mov rcx, r13
    rcx = v4733;

    // 0x1810cb8f9: mov r14, r13
    r14 = v4733;

    // 0x1810cb91b: mov r11, rbx
    r11 = v4677;

    // 0x1810cb91e: xor r11, rsi
    r11 = v4784;

    // 0x1810cb925: mov rcx, r11
    rcx = v4795;

    // 0x1810cb92c: mov r13, r11
    r13 = v4795;

    // 0x1810cb97d: mov r8, rbx
    r8 = v4677;

    // 0x1810cb980: xor r8, rsi
    r8 = v4893;

    // 0x1810cb987: mov rcx, r8
    rcx = v4904;

    // 0x1810cb98e: mov r11, r8
    r11 = v4904;

    // 0x1810cb9bf: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3464;

    // 0x1810cb9d1: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3524;

    // 0x1810cb9e7: mov r11, rbx
    r11 = v4677;

    // 0x1810cb9ea: xor r11, rsi
    r11 = v4989;

    // 0x1810cb9f1: mov rcx, r11
    rcx = v5000;

    // 0x1810cb9f8: mov rbx, r11
    rbx = v5000;

    // 0x1810cba17: mov rcx, rbx
    rcx = v5049;

    // 0x1810cba20: sub rcx, rdx
    rcx = v5077;

    // 0x1810cba23: sub rcx, rax
    rcx = v5085;

    // 0x1810cba33: mov r11, qword ptr [rbp - 0x60]
    r11 = v3287;

    // 0x1810cba3e: add r10, rax
    r10 = v5121;

    // 0x1810cba59: add rax, rdx
    rax = v5139;

    // 0x1810cba5c: mov r14, rax
    r14 = v5162;

    // 0x1810cba71: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3300;

    // 0x1810cba75: sub rax, rcx
    rax = t2;

    // 0x1810cba78: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3891;

    // 0x1810cba7f: imul rax, r10
    rax = v5191;

    // 0x1810cba83: sub r8, rcx
    r8 = t2;

    // 0x1810cba86: sub r8, rax
    r8 = t3;

    // 0x1810cba8e: add r8, rax
    r8 = v5201;

    // 0x1810cba91: add rcx, r8
    rcx = t4;

    // 0x1810cba94: or r13, r12
    r13 = v4867;

    // 0x1810cba9e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4403;

    // 0x1810cbaa2: or rdx, qword ptr [rbp - 8]
    rdx = v5259;

    // 0x1810cbaaa: or r13, rdx
    r13 = v5261;

    // 0x1810cbab1: neg r8
    r8 = t5;

    // 0x1810cbab4: imul r8, r13
    r8 = v5297;

    // 0x1810cbab8: add r8, rcx
    r8 = t6;

    // 0x1810cbabb: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4500;

    // 0x1810cbac9: mov rax, qword ptr [rbp - 0x70]
    rax = v3855;

    // 0x1810cbaed: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3622;

    // 0x1810cbaf5: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2996;

    // 0x1810cbb1b: sub rax, qword ptr [rbp - 0x88]
    rax = v5420;

    // 0x1810cbb22: mov rcx, r10
    rcx = v5199;

    // 0x1810cbb3c: sub rax, qword ptr [rbp - 0x90]
    rax = t7;

    // 0x1810cbb43: imul rax, r10
    rax = v5455;

    // 0x1810cbb59: sub rax, qword ptr [rbp - 0x98]
    rax = v5480;

    // 0x1810cbb68: mov rax, qword ptr [rbp - 0x78]
    rax = v3692;

    // 0x1810cbb80: imul r14, r10
    r14 = v5530;

    // 0x1810cbb8e: mov rax, qword ptr [rbp - 0xd8]
    rax = v3233;

    // 0x1810cbba3: add r10, r11
    r10 = v5550;

    // 0x1810cbba6: imul r10, rcx
    r10 = v5552;

    // 0x1810cbbb0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4071;

    // 0x1810cbbbe: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5241;

    // 0x1810cbbc5: or r15, r12
    r15 = v5591;

    // 0x1810cbbc8: mov rax, qword ptr [rbp - 0x80]
    rax = t8;

    // 0x1810cbbd0: mov r13, qword ptr [rbp - 0x70]
    r13 = v3855;

    // 0x1810cbbd4: add rax, r13
    rax = v5606;

    // 0x1810cbbdb: mov rax, qword ptr [rbp - 0xf8]
    rax = v3326;

    // 0x1810cbbe2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3378;

    // 0x1810cbbe9: sub rax, rcx
    rax = t9;

    // 0x1810cbbf0: add rax, rcx
    rax = v5629;

    // 0x1810cbbfa: mov rax, qword ptr [rbp - 0x88]
    rax = v3339;

    // 0x1810cbc01: sub r9, rax
    r9 = v4979;

    // 0x1810cbc04: mov r8, qword ptr [rbp - 0x50]
    r8 = v5434;

    // 0x1810cbc08: sub r9, r8
    r9 = v5664;

    // 0x1810cbc0f: add r9, r8
    r9 = v5672;

    // 0x1810cbc12: add rax, r9
    rax = v5686;

    // 0x1810cbc18: mov r8, qword ptr [rbp - 0x18]
    r8 = v5279;

    // 0x1810cbc20: add r9, rax
    r9 = v5694;

    // 0x1810cbc2a: or rdi, qword ptr [rbp - 0x110]
    rdi = v2910;

    // 0x1810cbc31: or rdi, qword ptr [rbp - 0x58]
    rdi = v4403;

    // 0x1810cbc35: or rdi, qword ptr [rbp - 8]
    rdi = v5742;

    // 0x1810cbc39: or rdi, r12
    rdi = v5749;

    // 0x1810cbc3c: or rdi, rdx
    rdi = v5756;

    // 0x1810cbc3f: mov rax, rdx
    rax = v5573;

    // 0x1810cbc4c: imul r9, rdi
    r9 = v5772;

    // 0x1810cbc5d: imul rdi, qword ptr [rbp - 0x100]
    rdi = v3352;

    // 0x1810cbc6c: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3365;

    // 0x1810cbc73: sub rdi, r13
    rdi = t10;

    // 0x1810cbc7a: add rdi, r13
    rdi = v5606;

    // 0x1810cbc7d: mov rdx, rsi
    rdx = v5378;

    // 0x1810cbc87: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3391;

    // 0x1810cbc8e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3421;

    // 0x1810cbc92: sub r9, rdi
    r9 = t11;

    // 0x1810cbc95: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5463;

    // 0x1810cbc99: sub r9, rcx
    r9 = t12;

    // 0x1810cbca0: add r9, rcx
    r9 = v5850;

    // 0x1810cbca3: add rdi, r9
    rdi = t13;

    // 0x1810cbca6: neg r9
    r9 = t14;

    // 0x1810cbca9: imul r9, r8
    r9 = v5880;

    // 0x1810cbcad: add r9, rdi
    r9 = t15;

    // 0x1810cbcb7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3404;

    // 0x1810cbcbe: sub rbx, rdi
    rbx = v5376;

    // 0x1810cbcc1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5492;

    // 0x1810cbcc5: sub rbx, rsi
    rbx = v5913;

    // 0x1810cbccc: add rbx, rsi
    rbx = v5921;

    // 0x1810cbccf: add rdi, rbx
    rdi = v5935;

    // 0x1810cbcd9: add rbx, rdi
    rbx = v5943;

    // 0x1810cbce3: mov r9, rdx
    r9 = v5825;

    // 0x1810cbce6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5509;

    // 0x1810cbcfe: mov rbx, rcx
    rbx = v5986;

    // 0x1810cbd12: sub r8, rsi
    r8 = v6020;

    // 0x1810cbd1d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5049;

    // 0x1810cbd24: sub rcx, rsi
    rcx = v6042;

    // 0x1810cbd27: sub rcx, r8
    rcx = v6050;

    // 0x1810cbd3f: add rsi, rbx
    rsi = v6012;

    // 0x1810cbd42: add rsi, r8
    rsi = v6080;

    // 0x1810cbd52: add rdi, rdx
    rdi = v6098;

    // 0x1810cbd66: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3287;

    // 0x1810cbd82: add rsi, rdx
    rsi = v6149;

    // 0x1810cbdb4: sub r11, rdx
    r11 = v6191;

    // 0x1810cbdb7: mov rax, qword ptr [rbp - 0x48]
    rax = v5261;

    // 0x1810cbdbb: imul rax, r11
    rax = v6213;

    // 0x1810cbdcc: add rsi, r11
    rsi = v6235;

    // 0x1810cbdda: add r10, rdx
    r10 = v6249;

    // 0x1810cbde0: add r10, rsi
    r10 = v6265;

    // 0x1810cbdf4: mov r12, r9
    r12 = v5982;

    // 0x1810cbdfe: pop rbp
    rbp = v2057;

    // 0x1803a3616: mov rsp, r12
    rsp = v6299;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5309;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5608;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5643;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v5716;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5788;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5817;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5892;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5963;

    // 0x180198963: mov rdi, rcx
    rdi = v6341;

    // 0x180198970: mov r8, rcx
    r8 = v6341;

    // 0x180198973: imul r8, rax
    r8 = t16;

    // 0x180198977: mov r14, r8
    r14 = v6479;

    // 0x18019897a: shr r14, 0x20
    r14 = t17;

    // 0x18019897e: mov rcx, r8
    rcx = v6479;

    // 0x180198981: shr rcx, 0x3c
    rcx = t18;

    // 0x180198985: shr r14, cl
    r14 = t19;

    // 0x180198988: mov rsi, rdx
    rsi = v6343;

    // 0x18019898b: xor r14, r8
    r14 = t20;

    // 0x18019898e: imul r14, rax
    r14 = t21;

    // 0x180198992: xor r14, rdi
    r14 = t22;

    // 0x18019899f: imul rax, r14
    rax = t23;

    // 0x1801989aa: neg rax
    rax = t24;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t25;

    // 0x1801989c6: neg rax
    rax = t26;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t27;

    // 0x1801989e2: neg rax
    rax = t28;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t29;

    // 0x180198a01: xor r8, rdi
    r8 = t30;

    // 0x180198a04: xor r8, rax
    r8 = t31;

    // 0x180198a11: imul rax, r14
    rax = t32;

    // 0x180198a1c: sub r9, rax
    r9 = t33;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t34;
    *(uint8_t*)0x7fff001fee4e = t35;
    *(uint8_t*)0x7fff001fee4d = t36;
    *(uint8_t*)0x7fff001fee4c = t37;
    *(uint8_t*)0x7fff001fee4b = t38;
    *(uint8_t*)0x7fff001fee4a = t39;
    *(uint8_t*)0x7fff001fee49 = t40;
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
    *(uint8_t*)0x7fff001fee7f = t41;
    *(uint8_t*)0x7fff001fee7e = t42;
    *(uint8_t*)0x7fff001fee7d = t43;
    *(uint8_t*)0x7fff001fee7c = t44;
    *(uint8_t*)0x7fff001fee7b = t45;
    *(uint8_t*)0x7fff001fee7a = t46;
    *(uint8_t*)0x7fff001fee79 = t47;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t48;
    *(uint8_t*)0x7fff001fee26 = t49;
    *(uint8_t*)0x7fff001fee25 = t50;
    *(uint8_t*)0x7fff001fee24 = t51;
    *(uint8_t*)0x7fff001fee23 = t52;
    *(uint8_t*)0x7fff001fee22 = t53;
    *(uint8_t*)0x7fff001fee21 = t54;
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
    *(uint8_t*)0x7fff001feebf = t55;
    *(uint8_t*)0x7fff001feebe = t56;
    *(uint8_t*)0x7fff001feebd = t57;
    *(uint8_t*)0x7fff001feebc = t58;
    *(uint8_t*)0x7fff001feebb = t59;
    *(uint8_t*)0x7fff001feeba = t60;
    *(uint8_t*)0x7fff001feeb9 = t61;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t62;
    *(uint8_t*)0x7fff001feec6 = t63;
    *(uint8_t*)0x7fff001feec5 = t64;
    *(uint8_t*)0x7fff001feec4 = t65;
    *(uint8_t*)0x7fff001feec3 = t66;
    *(uint8_t*)0x7fff001feec2 = t67;
    *(uint8_t*)0x7fff001feec1 = t68;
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
    *(uint8_t*)0x7fff001feee7 = t69;
    *(uint8_t*)0x7fff001feee6 = t70;
    *(uint8_t*)0x7fff001feee5 = t71;
    *(uint8_t*)0x7fff001feee4 = t72;
    *(uint8_t*)0x7fff001feee3 = t73;
    *(uint8_t*)0x7fff001feee2 = t74;
    *(uint8_t*)0x7fff001feee1 = t75;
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
    *(uint8_t*)0x7fff001feeff = t76;
    *(uint8_t*)0x7fff001feefe = t77;
    *(uint8_t*)0x7fff001feefd = t78;
    *(uint8_t*)0x7fff001feefc = t79;
    *(uint8_t*)0x7fff001feefb = t80;
    *(uint8_t*)0x7fff001feefa = t81;
    *(uint8_t*)0x7fff001feef9 = t82;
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
    *(uint8_t*)0x7fff001fef0f = t83;
    *(uint8_t*)0x7fff001fef0e = t84;
    *(uint8_t*)0x7fff001fef0d = t85;
    *(uint8_t*)0x7fff001fef0c = t86;
    *(uint8_t*)0x7fff001fef0b = t87;
    *(uint8_t*)0x7fff001fef0a = t88;
    *(uint8_t*)0x7fff001fef09 = t89;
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
    *(uint8_t*)0x7fff001fef37 = t90;
    *(uint8_t*)0x7fff001fef36 = t91;
    *(uint8_t*)0x7fff001fef35 = t92;
    *(uint8_t*)0x7fff001fef34 = t93;
    *(uint8_t*)0x7fff001fef33 = t94;
    *(uint8_t*)0x7fff001fef32 = t95;
    *(uint8_t*)0x7fff001fef31 = t96;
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
    *(uint8_t*)0x7fff001fef67 = t97;
    *(uint8_t*)0x7fff001fef66 = t98;
    *(uint8_t*)0x7fff001fef65 = t99;
    *(uint8_t*)0x7fff001fef64 = t100;
    *(uint8_t*)0x7fff001fef63 = t101;
    *(uint8_t*)0x7fff001fef62 = t102;
    *(uint8_t*)0x7fff001fef61 = t103;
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
    *(uint8_t*)0x7fff001fef7f = t104;
    *(uint8_t*)0x7fff001fef7e = t105;
    *(uint8_t*)0x7fff001fef7d = t106;
    *(uint8_t*)0x7fff001fef7c = t107;
    *(uint8_t*)0x7fff001fef7b = t108;
    *(uint8_t*)0x7fff001fef7a = t109;
    *(uint8_t*)0x7fff001fef79 = t110;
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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t111;
    *(uint8_t*)0x7fff001fefbe = t112;
    *(uint8_t*)0x7fff001fefbd = t113;
    *(uint8_t*)0x7fff001fefbc = t114;
    *(uint8_t*)0x7fff001fefbb = t115;
    *(uint8_t*)0x7fff001fefba = t116;
    *(uint8_t*)0x7fff001fefb9 = t117;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039614d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181430599: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814305aa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810cb259: push rbp
    *(uint8_t*)0x7fff001fee37 = t111;
    *(uint8_t*)0x7fff001fee36 = t112;
    *(uint8_t*)0x7fff001fee35 = t113;
    *(uint8_t*)0x7fff001fee34 = t114;
    *(uint8_t*)0x7fff001fee33 = t115;
    *(uint8_t*)0x7fff001fee32 = t116;
    *(uint8_t*)0x7fff001fee31 = t117;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810cb2a8: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x3a92ed18d87bd1ed;

    // 0x1810cb2b9: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x3a92ed18d87bd1ee;

    // 0x1810cb2d6: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x5c250a97ebb6924c;

    // 0x1810cb2dd: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x1810cb2ec: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x5c250a97ebb6924b;

    // 0x1810cb2f3: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2910;

    // 0x1810cb3fd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3c4690e45ea9e497;

    // 0x1810cb41b: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3233;

    // 0x1810cb422: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2996;

    // 0x1810cb42d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v3268;

    // 0x1810cb437: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xc0;
    *(uint8_t*)0x7fff001fedd6 = 0x8b;
    *(uint8_t*)0x7fff001fedd5 = 0xb3;
    *(uint8_t*)0x7fff001fedd4 = 0x79;
    *(uint8_t*)0x7fff001fedd3 = 0x7e;
    *(uint8_t*)0x7fff001fedd2 = 0x92;
    *(uint8_t*)0x7fff001fedd1 = 0xf1;
    *(uint64_t*)0x7fff001fedd0 = v3287;

    // 0x1810cb43f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t118;
    *(uint8_t*)0x7fff001fedee = t119;
    *(uint8_t*)0x7fff001feded = t120;
    *(uint8_t*)0x7fff001fedec = t121;
    *(uint8_t*)0x7fff001fedeb = t122;
    *(uint8_t*)0x7fff001fedea = t123;
    *(uint8_t*)0x7fff001fede9 = t124;
    *(uint64_t*)0x7fff001fede8 = v3300;

    // 0x1810cb447: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t125;
    *(uint8_t*)0x7fff001fedb6 = t126;
    *(uint8_t*)0x7fff001fedb5 = t127;
    *(uint8_t*)0x7fff001fedb4 = t128;
    *(uint8_t*)0x7fff001fedb3 = t129;
    *(uint8_t*)0x7fff001fedb2 = t130;
    *(uint8_t*)0x7fff001fedb1 = t131;
    *(uint64_t*)0x7fff001fedb0 = v3313;

    // 0x1810cb452: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t132;
    *(uint8_t*)0x7fff001fed3e = t133;
    *(uint8_t*)0x7fff001fed3d = t134;
    *(uint8_t*)0x7fff001fed3c = t135;
    *(uint8_t*)0x7fff001fed3b = t136;
    *(uint8_t*)0x7fff001fed3a = t137;
    *(uint8_t*)0x7fff001fed39 = t138;
    *(uint64_t*)0x7fff001fed38 = v3326;

    // 0x1810cb460: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3339;

    // 0x1810cb46e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t139;
    *(uint8_t*)0x7fff001fed36 = t140;
    *(uint8_t*)0x7fff001fed35 = t141;
    *(uint8_t*)0x7fff001fed34 = t142;
    *(uint8_t*)0x7fff001fed33 = t143;
    *(uint8_t*)0x7fff001fed32 = t144;
    *(uint8_t*)0x7fff001fed31 = t145;
    *(uint64_t*)0x7fff001fed30 = v3352;

    // 0x1810cb47c: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t146;
    *(uint8_t*)0x7fff001fed4e = t147;
    *(uint8_t*)0x7fff001fed4d = t148;
    *(uint8_t*)0x7fff001fed4c = t149;
    *(uint8_t*)0x7fff001fed4b = t150;
    *(uint8_t*)0x7fff001fed4a = t151;
    *(uint8_t*)0x7fff001fed49 = t152;
    *(uint64_t*)0x7fff001fed48 = v3365;

    // 0x1810cb48a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t153;
    *(uint8_t*)0x7fff001fed46 = t154;
    *(uint8_t*)0x7fff001fed45 = t155;
    *(uint8_t*)0x7fff001fed44 = t156;
    *(uint8_t*)0x7fff001fed43 = t157;
    *(uint8_t*)0x7fff001fed42 = t158;
    *(uint8_t*)0x7fff001fed41 = t159;
    *(uint64_t*)0x7fff001fed40 = v3378;

    // 0x1810cb498: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t160;
    *(uint8_t*)0x7fff001feda6 = t161;
    *(uint8_t*)0x7fff001feda5 = t162;
    *(uint8_t*)0x7fff001feda4 = t163;
    *(uint8_t*)0x7fff001feda3 = t164;
    *(uint8_t*)0x7fff001feda2 = t165;
    *(uint8_t*)0x7fff001feda1 = t166;
    *(uint64_t*)0x7fff001feda0 = v3391;

    // 0x1810cb4a6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3404;

    // 0x1810cb4e9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3464;

    // 0x1810cb517: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3524;

    // 0x1810cb567: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3622;

    // 0x1810cb59a: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0xd4;
    *(uint8_t*)0x7fff001fedbe = 0xf8;
    *(uint8_t*)0x7fff001fedbd = 0x6f;
    *(uint8_t*)0x7fff001fedbc = 0x1b;
    *(uint8_t*)0x7fff001fedbb = 0xa4;
    *(uint8_t*)0x7fff001fedba = 0xe1;
    *(uint8_t*)0x7fff001fedb9 = 0x42;
    *(uint64_t*)0x7fff001fedb8 = v3692;

    // 0x1810cb620: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t167;
    *(uint8_t*)0x7fff001fedc6 = t168;
    *(uint8_t*)0x7fff001fedc5 = t169;
    *(uint8_t*)0x7fff001fedc4 = t170;
    *(uint8_t*)0x7fff001fedc3 = t171;
    *(uint8_t*)0x7fff001fedc2 = t172;
    *(uint8_t*)0x7fff001fedc1 = t173;
    *(uint64_t*)0x7fff001fedc0 = v3855;

    // 0x1810cb63f: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3891;

    // 0x1810cb66a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3421;

    // 0x1810cb6a0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x17bc144538d1141e;

    // 0x1810cb6d5: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4071;

    // 0x1810cb6e3: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xbf;
    *(uint8_t*)0x7fff001fed56 = 0x34;
    *(uint8_t*)0x7fff001fed55 = 0xea;
    *(uint8_t*)0x7fff001fed54 = 0xbf;
    *(uint8_t*)0x7fff001fed53 = 0x84;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0xd7;
    *(uint64_t*)0x7fff001fed50 = v4100;

    // 0x1810cb772: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x2d;
    *(uint8_t*)0x7fff001fed86 = 0x3b;
    *(uint8_t*)0x7fff001fed85 = 0x93;
    *(uint8_t*)0x7fff001fed84 = 0x73;
    *(uint8_t*)0x7fff001fed83 = 0x4f;
    *(uint8_t*)0x7fff001fed82 = 0xdf;
    *(uint8_t*)0x7fff001fed81 = 0xa4;
    *(uint64_t*)0x7fff001fed80 = v4269;

    // 0x1810cb7b8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4349;

    // 0x1810cb7d8: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4403;

    // 0x1810cb82b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xde;
    *(uint8_t*)0x7fff001fed8e = 0x82;
    *(uint8_t*)0x7fff001fed8d = 0x67;
    *(uint8_t*)0x7fff001fed8c = 0x5f;
    *(uint8_t*)0x7fff001fed8b = 0x11;
    *(uint8_t*)0x7fff001fed8a = 0xb0;
    *(uint8_t*)0x7fff001fed89 = 0xc;
    *(uint64_t*)0x7fff001fed88 = v4500;

    // 0x1810cb843: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4524;

    // 0x1810cb897: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf140327cf2cfede2;

    // 0x1810cb8a2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4644;

    // 0x1810cb965: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4867;

    // 0x1810cb9b2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x93b3b5824f2e38ae;

    // 0x1810cba13: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x27;
    *(uint8_t*)0x7fff001fedfe = 0xa9;
    *(uint8_t*)0x7fff001fedfd = 0xf7;
    *(uint8_t*)0x7fff001fedfc = 0x96;
    *(uint8_t*)0x7fff001fedfb = 0xe1;
    *(uint8_t*)0x7fff001fedfa = 0x32;
    *(uint8_t*)0x7fff001fedf9 = 0x16;
    *(uint64_t*)0x7fff001fedf8 = v5049;

    // 0x1810cba4e: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5031;

    // 0x1810cba5f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x78;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0xa;
    *(uint8_t*)0x7fff001fee04 = 0x9b;
    *(uint8_t*)0x7fff001fee03 = 0x13;
    *(uint8_t*)0x7fff001fee02 = 0x7;
    *(uint8_t*)0x7fff001fee01 = 0xf;
    *(uint64_t*)0x7fff001fee00 = v5162;

    // 0x1810cba97: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5241;

    // 0x1810cbaa6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5261;

    // 0x1810cbaad: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5279;

    // 0x1810cbacd: sub qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t174;
    *(uint8_t*)0x7fff001fedb6 = t175;
    *(uint8_t*)0x7fff001fedb5 = t176;
    *(uint8_t*)0x7fff001fedb4 = t177;
    *(uint8_t*)0x7fff001fedb3 = t178;
    *(uint8_t*)0x7fff001fedb2 = t179;
    *(uint8_t*)0x7fff001fedb1 = t180;
    *(uint64_t*)0x7fff001fedb0 = t8;

    // 0x1810cbafc: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fee47 = 0x78;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0xa;
    *(uint8_t*)0x7fff001fee44 = 0x9b;
    *(uint8_t*)0x7fff001fee43 = 0x13;
    *(uint8_t*)0x7fff001fee42 = 0x7;
    *(uint8_t*)0x7fff001fee41 = 0xf;
    *(uint64_t*)0x7fff001fee40 = v5170;

    // 0x1810cbaff: mov qword ptr [rsi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t181;
    *(uint8_t*)0x7fff001fee7e = t182;
    *(uint8_t*)0x7fff001fee7d = t183;
    *(uint8_t*)0x7fff001fee7c = t184;
    *(uint8_t*)0x7fff001fee7b = t185;
    *(uint8_t*)0x7fff001fee7a = t186;
    *(uint8_t*)0x7fff001fee79 = t187;
    *(uint64_t*)0x7fff001fee78 = v5309;

    // 0x1810cbb29: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5434;

    // 0x1810cbb47: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t188;
    *(uint8_t*)0x7fff001fedf6 = t189;
    *(uint8_t*)0x7fff001fedf5 = t190;
    *(uint8_t*)0x7fff001fedf4 = t191;
    *(uint8_t*)0x7fff001fedf3 = t192;
    *(uint8_t*)0x7fff001fedf2 = t193;
    *(uint8_t*)0x7fff001fedf1 = t194;
    *(uint64_t*)0x7fff001fedf0 = v5463;

    // 0x1810cbb64: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5492;

    // 0x1810cbb6f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x95;
    *(uint8_t*)0x7fff001fee16 = 0x84;
    *(uint8_t*)0x7fff001fee15 = 0x22;
    *(uint8_t*)0x7fff001fee14 = 0x95;
    *(uint8_t*)0x7fff001fee13 = 0x23;
    *(uint8_t*)0x7fff001fee12 = 0x74;
    *(uint8_t*)0x7fff001fee11 = 0x34;
    *(uint64_t*)0x7fff001fee10 = v5509;

    // 0x1810cbbd7: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t195;
    *(uint8_t*)0x7fff001feebe = t196;
    *(uint8_t*)0x7fff001feebd = t197;
    *(uint8_t*)0x7fff001feebc = t198;
    *(uint8_t*)0x7fff001feebb = t199;
    *(uint8_t*)0x7fff001feeba = t200;
    *(uint8_t*)0x7fff001feeb9 = t201;
    *(uint64_t*)0x7fff001feeb8 = v5608;

    // 0x1810cbbf3: mov qword ptr [rsi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t202;
    *(uint8_t*)0x7fff001feec6 = t203;
    *(uint8_t*)0x7fff001feec5 = t204;
    *(uint8_t*)0x7fff001feec4 = t205;
    *(uint8_t*)0x7fff001feec3 = t206;
    *(uint8_t*)0x7fff001feec2 = t207;
    *(uint8_t*)0x7fff001feec1 = t208;
    *(uint64_t*)0x7fff001feec0 = v5643;

    // 0x1810cbc23: mov qword ptr [rsi + 0x88], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5716;

    // 0x1810cbc65: mov qword ptr [rsi + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t209;
    *(uint8_t*)0x7fff001feee6 = t210;
    *(uint8_t*)0x7fff001feee5 = t211;
    *(uint8_t*)0x7fff001feee4 = t212;
    *(uint8_t*)0x7fff001feee3 = t213;
    *(uint8_t*)0x7fff001feee2 = t214;
    *(uint8_t*)0x7fff001feee1 = t215;
    *(uint64_t*)0x7fff001feee0 = v5788;

    // 0x1810cbc80: mov qword ptr [rsi + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t216;
    *(uint8_t*)0x7fff001fef66 = t217;
    *(uint8_t*)0x7fff001fef65 = t218;
    *(uint8_t*)0x7fff001fef64 = t219;
    *(uint8_t*)0x7fff001fef63 = t220;
    *(uint8_t*)0x7fff001fef62 = t221;
    *(uint8_t*)0x7fff001fef61 = t222;
    *(uint64_t*)0x7fff001fef60 = v5817;

    // 0x1810cbcb0: mov qword ptr [rsi + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t223;
    *(uint8_t*)0x7fff001fefbe = t224;
    *(uint8_t*)0x7fff001fefbd = t225;
    *(uint8_t*)0x7fff001fefbc = t226;
    *(uint8_t*)0x7fff001fefbb = t227;
    *(uint8_t*)0x7fff001fefba = t228;
    *(uint8_t*)0x7fff001fefb9 = t229;
    *(uint64_t*)0x7fff001fefb8 = v5892;

    // 0x1810cbcdc: mov qword ptr [rdx + 0x190], rbx
    *(uint64_t*)0x7fff001fefd0 = v5963;

    // 0x1810cbd55: mov qword ptr [r9 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6106;

    // 0x1810cbd85: mov qword ptr [r9 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6151;

    // 0x1810cbd99: mov qword ptr [r9 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v6172;

    // 0x1803a3619: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1803a361e;

    // 0x1803a3626: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1803a362b;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t230;
    *(uint8_t*)0x7fff001feff6 = t231;
    *(uint8_t*)0x7fff001feff5 = t232;
    *(uint8_t*)0x7fff001feff4 = t233;
    *(uint8_t*)0x7fff001feff3 = t234;
    *(uint8_t*)0x7fff001feff2 = t235;
    *(uint8_t*)0x7fff001feff1 = t236;
    *(uint64_t*)0x7fff001feff0 = v6349;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t237;
    *(uint8_t*)0x7fff001fefee = t238;
    *(uint8_t*)0x7fff001fefed = t239;
    *(uint8_t*)0x7fff001fefec = t240;
    *(uint8_t*)0x7fff001fefeb = t241;
    *(uint8_t*)0x7fff001fefea = t242;
    *(uint8_t*)0x7fff001fefe9 = t243;
    *(uint64_t*)0x7fff001fefe8 = v6353;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t244;
    *(uint8_t*)0x7fff001fefe6 = t245;
    *(uint8_t*)0x7fff001fefe5 = t246;
    *(uint8_t*)0x7fff001fefe4 = t247;
    *(uint8_t*)0x7fff001fefe3 = t248;
    *(uint8_t*)0x7fff001fefe2 = t249;
    *(uint8_t*)0x7fff001fefe1 = t250;
    *(uint64_t*)0x7fff001fefe0 = v6369;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t251;
    *(uint8_t*)0x7fff001fefde = t252;
    *(uint8_t*)0x7fff001fefdd = t253;
    *(uint8_t*)0x7fff001fefdc = t254;
    *(uint8_t*)0x7fff001fefdb = t255;
    *(uint8_t*)0x7fff001fefda = t256;
    *(uint8_t*)0x7fff001fefd9 = t257;
    *(uint64_t*)0x7fff001fefd8 = v6327;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t258;
    *(uint8_t*)0x7fff001fefd6 = t259;
    *(uint8_t*)0x7fff001fefd5 = t260;
    *(uint8_t*)0x7fff001fefd4 = t261;
    *(uint8_t*)0x7fff001fefd3 = t262;
    *(uint8_t*)0x7fff001fefd2 = t263;
    *(uint8_t*)0x7fff001fefd1 = t264;
    *(uint64_t*)0x7fff001fefd0 = v6361;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x53a4eff2cd5b0e26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t265;
    *(uint8_t*)0x0 = t265;

    // 0x53a4eff2cd5b0e28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t266;
    *(uint8_t*)0x0 = t266;

    // 0x53a4eff2cd5b0e2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t267;
    *(uint8_t*)0x0 = t267;

    // 0x53a4eff2cd5b0e2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t268;
    *(uint8_t*)0x0 = t268;

    // 0x53a4eff2cd5b0e2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t269;
    *(uint8_t*)0x0 = t269;

    // 0x53a4eff2cd5b0e30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t270;
    *(uint8_t*)0x0 = t270;

    // 0x53a4eff2cd5b0e32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t271;
    *(uint8_t*)0x0 = t271;

    // 0x53a4eff2cd5b0e34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t272;
    *(uint8_t*)0x0 = t272;

    // 0x53a4eff2cd5b0e36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t273;
    *(uint8_t*)0x0 = t273;

    // 0x53a4eff2cd5b0e38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t274;
    *(uint8_t*)0x0 = t274;

    // 0x53a4eff2cd5b0e3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t275;
    *(uint8_t*)0x0 = t275;

    // 0x53a4eff2cd5b0e3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t276;
    *(uint8_t*)0x0 = t276;

    // 0x53a4eff2cd5b0e3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t277;
    *(uint8_t*)0x0 = t277;

    // 0x53a4eff2cd5b0e40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t278;
    *(uint8_t*)0x0 = t278;

    // 0x53a4eff2cd5b0e42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t279;
    *(uint8_t*)0x0 = t279;

    // 0x53a4eff2cd5b0e44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t280;
    *(uint8_t*)0x0 = t280;

    // 0x53a4eff2cd5b0e46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t281;
    *(uint8_t*)0x0 = t281;

    // 0x53a4eff2cd5b0e48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t282;
    *(uint8_t*)0x0 = t282;

    // 0x53a4eff2cd5b0e4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t283;
    *(uint8_t*)0x0 = t283;

    // 0x53a4eff2cd5b0e4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t284;
    *(uint8_t*)0x0 = t284;

    // 0x53a4eff2cd5b0e4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t285;
    *(uint8_t*)0x0 = t285;

    // 0x53a4eff2cd5b0e50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t286;
    *(uint8_t*)0x0 = t286;

    // 0x53a4eff2cd5b0e52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t287;
    *(uint8_t*)0x0 = t287;

    // 0x53a4eff2cd5b0e54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t288;
    *(uint8_t*)0x0 = t288;

    // 0x53a4eff2cd5b0e56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t289;
    *(uint8_t*)0x0 = t289;

    // 0x53a4eff2cd5b0e58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t290;
    *(uint8_t*)0x0 = t290;

    // 0x53a4eff2cd5b0e5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0x53a4eff2cd5b0e5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0x53a4eff2cd5b0e5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0x53a4eff2cd5b0e60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0x53a4eff2cd5b0e62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0x53a4eff2cd5b0e64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0x53a4eff2cd5b0e66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0x53a4eff2cd5b0e68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0x53a4eff2cd5b0e6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0x53a4eff2cd5b0e6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0x53a4eff2cd5b0e6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0x53a4eff2cd5b0e70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0x53a4eff2cd5b0e72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x53a4eff2cd5b0e74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x53a4eff2cd5b0e76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0x53a4eff2cd5b0e78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0x53a4eff2cd5b0e7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;
```

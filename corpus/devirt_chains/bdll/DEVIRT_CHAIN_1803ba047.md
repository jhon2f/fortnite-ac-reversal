# Devirtualized pseudocode — chain bdll_1803ba047

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ba047` |
| seed | `0x9d0fbb1aca8af229` |
| insns_emulated | `1046` |
| expected_insns | `954` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 946 |
| raw mem_writes | 1060 |
| stmts after lifting | 2006 |
| constant-only writes before fold | 1267 |
| constant-only writes after fold  | 1267 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 656 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2805)
    t2 = (v3507 - v3509)
    t3 = (v4126 - v4128)
    t4 = (v4130 - v4144)
    t5 = (v4159 + v4151)
    t6 = (v4184 - v4171)
    t7 = (v4200 + v4192)
    t8 = (v4144 + v4210)
    t9 = (v4161 - v4171)
   t10 = (v4214 + v4171)
   t11 = (v4222 - v4238)
   t12 = (v4230 + v4238)
   t13 = (v4250 + v4258)
   t14 = (v6080 - v6082)
   t15 = (v6102 - v6100)
   t16 = (v6124 - v6116)
   t17 = (v6126 - v6082)
   t18 = (v6084 - v6116)
   t19 = -(v6156)
   t20 = (v6176 - v6172)
   t21 = (v6112 + v6100)
   t22 = (v6142 - v6184)
   t23 = (v6202 + v6184)
   t24 = (v6242 - v6260)
   t25 = (v6250 + v6260)
   t26 = (v6405 - v6387)
   t27 = (v6407 - v6318)
   t28 = (v6423 + v6415)
   t29 = (v6433 - v6435)
   t30 = (v6507 + v6397)
   t31 = (v6397 - v6435)
   t32 = (v6435 + v6552)
   t33 = (v6437 - v6552)
   t34 = -(v6590)
   t35 = (v6582 + v6616)
   t36 = (v6598 - v6616)
   t37 = (v6606 - v6616)
   t38 = (v6652 + v6676)
   t39 = (v6668 - v6676)
   t40 = (v6723 - v6725)
   t41 = (v6727 + v6735)
   t42 = (v6737 - v6797)
   t43 = (v6799 - v6863)
   t44 = (v6931 - v6947)
   t45 = (v6992 - v3049)
   t46 = (v6994 - v6751)
   t47 = (v7010 + v7002)
   t48 = (v6759 + v7020)
   t49 = (v7073 - v7075)
   t50 = (v7091 - v7089)
   t51 = (v7113 - v7105)
   t52 = (v7115 - v7075)
   t53 = (v7077 - v7105)
   t54 = -(v7145)
   t55 = (v7167 - v7163)
   t56 = (v7101 + v7089)
   t57 = (v7131 - v7175)
   t58 = (v7191 + v7175)
   t59 = (v7231 - v7249)
   t60 = (v7239 + v7249)
   t61 = (v7757 * v7755)
   t62 = (v7763 >> 0x20)
   t63 = (v7772 >> 0x3c)
   t64 = (v7765 >> (zext<64>(extract<7:0>(v7774)) & 0x3f))
   t65 = (v7781 ^ v7759)
   t66 = (v7788 * v7755)
   t67 = (v7795 ^ v7753)
   t68 = (v7806 * v7799)
   t69 = (v7812 ^ v7808)
   t70 = (v7799 * v7829)
   t71 = (v7835 ^ v7831)
   t72 = extract<63:0>(bvudiv(0x0, zext<?>(v7643)))
   t73 = extract<63:0>(bvurem(0x0, zext<?>(v7643)))
   t74 = extract<63:56>(v2059)
   t75 = extract<55:48>(v2059)
   t76 = extract<47:40>(v2059)
   t77 = extract<39:32>(v2059)
   t78 = extract<31:24>(v2059)
   t79 = extract<23:16>(v2059)
   t80 = extract<15:8>(v2059)
   t81 = extract<63:56>(v2050)
   t82 = extract<55:48>(v2050)
   t83 = extract<47:40>(v2050)
   t84 = extract<39:32>(v2050)
   t85 = extract<31:24>(v2050)
   t86 = extract<23:16>(v2050)
   t87 = extract<15:8>(v2050)
   t88 = extract<63:56>(v2056)
   t89 = extract<55:48>(v2056)
   t90 = extract<47:40>(v2056)
   t91 = extract<39:32>(v2056)
   t92 = extract<31:24>(v2056)
   t93 = extract<23:16>(v2056)
   t94 = extract<15:8>(v2056)
   t95 = extract<63:56>(v2048)
   t96 = extract<55:48>(v2048)
   t97 = extract<47:40>(v2048)
   t98 = extract<39:32>(v2048)
   t99 = extract<31:24>(v2048)
  t100 = extract<23:16>(v2048)
  t101 = extract<15:8>(v2048)
  t102 = extract<63:56>(v2049)
  t103 = extract<55:48>(v2049)
  t104 = extract<47:40>(v2049)
  t105 = extract<39:32>(v2049)
  t106 = extract<31:24>(v2049)
  t107 = extract<23:16>(v2049)
  t108 = extract<15:8>(v2049)
  t109 = extract<63:56>(v2055)
  t110 = extract<55:48>(v2055)
  t111 = extract<47:40>(v2055)
  t112 = extract<39:32>(v2055)
  t113 = extract<31:24>(v2055)
  t114 = extract<23:16>(v2055)
  t115 = extract<15:8>(v2055)
  t116 = extract<63:56>(v2054)
  t117 = extract<55:48>(v2054)
  t118 = extract<47:40>(v2054)
  t119 = extract<39:32>(v2054)
  t120 = extract<31:24>(v2054)
  t121 = extract<23:16>(v2054)
  t122 = extract<15:8>(v2054)
  t123 = extract<63:56>(v2051)
  t124 = extract<55:48>(v2051)
  t125 = extract<47:40>(v2051)
  t126 = extract<39:32>(v2051)
  t127 = extract<31:24>(v2051)
  t128 = extract<23:16>(v2051)
  t129 = extract<15:8>(v2051)
  t130 = extract<63:56>(v2247)
  t131 = extract<55:48>(v2247)
  t132 = extract<47:40>(v2247)
  t133 = extract<39:32>(v2247)
  t134 = extract<31:24>(v2247)
  t135 = extract<23:16>(v2247)
  t136 = extract<15:8>(v2247)
  t137 = extract<63:56>(v2058)
  t138 = extract<55:48>(v2058)
  t139 = extract<47:40>(v2058)
  t140 = extract<39:32>(v2058)
  t141 = extract<31:24>(v2058)
  t142 = extract<23:16>(v2058)
  t143 = extract<15:8>(v2058)
  t144 = extract<63:56>(v2053)
  t145 = extract<55:48>(v2053)
  t146 = extract<47:40>(v2053)
  t147 = extract<39:32>(v2053)
  t148 = extract<31:24>(v2053)
  t149 = extract<23:16>(v2053)
  t150 = extract<15:8>(v2053)
  t151 = extract<63:56>(v2057)
  t152 = extract<55:48>(v2057)
  t153 = extract<47:40>(v2057)
  t154 = extract<39:32>(v2057)
  t155 = extract<31:24>(v2057)
  t156 = extract<23:16>(v2057)
  t157 = extract<15:8>(v2057)
  t158 = extract<63:56>(v2805)
  t159 = extract<55:48>(v2805)
  t160 = extract<47:40>(v2805)
  t161 = extract<39:32>(v2805)
  t162 = extract<31:24>(v2805)
  t163 = extract<23:16>(v2805)
  t164 = extract<15:8>(v2805)
  t165 = extract<63:56>(v2913)
  t166 = extract<55:48>(v2913)
  t167 = extract<47:40>(v2913)
  t168 = extract<39:32>(v2913)
  t169 = extract<31:24>(v2913)
  t170 = extract<23:16>(v2913)
  t171 = extract<15:8>(v2913)
  t172 = extract<63:56>(v2962)
  t173 = extract<55:48>(v2962)
  t174 = extract<47:40>(v2962)
  t175 = extract<39:32>(v2962)
  t176 = extract<31:24>(v2962)
  t177 = extract<23:16>(v2962)
  t178 = extract<15:8>(v2962)
  t179 = extract<63:56>(v2997)
  t180 = extract<55:48>(v2997)
  t181 = extract<47:40>(v2997)
  t182 = extract<39:32>(v2997)
  t183 = extract<31:24>(v2997)
  t184 = extract<23:16>(v2997)
  t185 = extract<15:8>(v2997)
  t186 = extract<63:56>(v3010)
  t187 = extract<55:48>(v3010)
  t188 = extract<47:40>(v3010)
  t189 = extract<39:32>(v3010)
  t190 = extract<31:24>(v3010)
  t191 = extract<23:16>(v3010)
  t192 = extract<15:8>(v3010)
  t193 = extract<63:56>(v3023)
  t194 = extract<55:48>(v3023)
  t195 = extract<47:40>(v3023)
  t196 = extract<39:32>(v3023)
  t197 = extract<31:24>(v3023)
  t198 = extract<23:16>(v3023)
  t199 = extract<15:8>(v3023)
  t200 = extract<63:56>(v3036)
  t201 = extract<55:48>(v3036)
  t202 = extract<47:40>(v3036)
  t203 = extract<39:32>(v3036)
  t204 = extract<31:24>(v3036)
  t205 = extract<23:16>(v3036)
  t206 = extract<15:8>(v3036)
  t207 = extract<63:56>(v3062)
  t208 = extract<55:48>(v3062)
  t209 = extract<47:40>(v3062)
  t210 = extract<39:32>(v3062)
  t211 = extract<31:24>(v3062)
  t212 = extract<23:16>(v3062)
  t213 = extract<15:8>(v3062)
  t214 = extract<63:56>(v3088)
  t215 = extract<55:48>(v3088)
  t216 = extract<47:40>(v3088)
  t217 = extract<39:32>(v3088)
  t218 = extract<31:24>(v3088)
  t219 = extract<23:16>(v3088)
  t220 = extract<15:8>(v3088)
  t221 = extract<63:56>(v3101)
  t222 = extract<55:48>(v3101)
  t223 = extract<47:40>(v3101)
  t224 = extract<39:32>(v3101)
  t225 = extract<31:24>(v3101)
  t226 = extract<23:16>(v3101)
  t227 = extract<15:8>(v3101)
  t228 = extract<63:56>(v3116)
  t229 = extract<55:48>(v3116)
  t230 = extract<47:40>(v3116)
  t231 = extract<39:32>(v3116)
  t232 = extract<31:24>(v3116)
  t233 = extract<23:16>(v3116)
  t234 = extract<15:8>(v3116)
  t235 = extract<63:56>(v6284)
  t236 = extract<55:48>(v6284)
  t237 = extract<47:40>(v6284)
  t238 = extract<39:32>(v6284)
  t239 = extract<31:24>(v6284)
  t240 = extract<23:16>(v6284)
  t241 = extract<15:8>(v6284)
  t242 = extract<63:56>(v6511)
  t243 = extract<55:48>(v6511)
  t244 = extract<47:40>(v6511)
  t245 = extract<39:32>(v6511)
  t246 = extract<31:24>(v6511)
  t247 = extract<23:16>(v6511)
  t248 = extract<15:8>(v6511)
  t249 = extract<63:56>(v6702)
  t250 = extract<55:48>(v6702)
  t251 = extract<47:40>(v6702)
  t252 = extract<39:32>(v6702)
  t253 = extract<31:24>(v6702)
  t254 = extract<23:16>(v6702)
  t255 = extract<15:8>(v6702)
  t256 = extract<63:56>(v7024)
  t257 = extract<55:48>(v7024)
  t258 = extract<47:40>(v7024)
  t259 = extract<39:32>(v7024)
  t260 = extract<31:24>(v7024)
  t261 = extract<23:16>(v7024)
  t262 = extract<15:8>(v7024)
  t263 = extract<63:56>(v7275)
  t264 = extract<55:48>(v7275)
  t265 = extract<47:40>(v7275)
  t266 = extract<39:32>(v7275)
  t267 = extract<31:24>(v7275)
  t268 = extract<23:16>(v7275)
  t269 = extract<15:8>(v7275)
  t270 = extract<63:56>(v7294)
  t271 = extract<55:48>(v7294)
  t272 = extract<47:40>(v7294)
  t273 = extract<39:32>(v7294)
  t274 = extract<31:24>(v7294)
  t275 = extract<23:16>(v7294)
  t276 = extract<15:8>(v7294)
  t277 = extract<63:56>(v7679)
  t278 = extract<55:48>(v7679)
  t279 = extract<47:40>(v7679)
  t280 = extract<39:32>(v7679)
  t281 = extract<31:24>(v7679)
  t282 = extract<23:16>(v7679)
  t283 = extract<15:8>(v7679)
  t284 = extract<63:56>(v7637)
  t285 = extract<55:48>(v7637)
  t286 = extract<47:40>(v7637)
  t287 = extract<39:32>(v7637)
  t288 = extract<31:24>(v7637)
  t289 = extract<23:16>(v7637)
  t290 = extract<15:8>(v7637)
  t291 = extract<63:56>(v7671)
  t292 = extract<55:48>(v7671)
  t293 = extract<47:40>(v7671)
  t294 = extract<39:32>(v7671)
  t295 = extract<31:24>(v7671)
  t296 = extract<23:16>(v7671)
  t297 = extract<15:8>(v7671)
  t298 = (v7665 & v7814)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181283382: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e93e6f: mov rbp, rsp
    rbp = v2770;

    // 0x180e93e79: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180e93e81: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180e93e89: mov rdi, r12
    rdi = v2673;

    // 0x180e93e90: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180e93e9c: mov rsi, r10
    rsi = v2822;

    // 0x180e93e9f: sub rsi, r8
    rsi = t1;

    // 0x180e93ee7: mov rax, qword ptr [rdi + 8]
    rax = v2059;

    // 0x180e93f15: mov rax, qword ptr [rdi + 0x38]
    rax = v2050;

    // 0x180e93f23: or rcx, r9
    rcx = v2862;

    // 0x180e93f26: imul rsi, rcx
    rsi = v2826;

    // 0x180e93f2a: mov rax, qword ptr [rdi + 0x50]
    rax = v2234;

    // 0x180e93f2e: mov rdx, qword ptr [rdi + 0x78]
    rdx = v2048;

    // 0x180e93f36: mov rdx, qword ptr [rdi + 0x80]
    rdx = v2049;

    // 0x180e93f44: mov rdx, qword ptr [rdi + 0xa0]
    rdx = v2055;

    // 0x180e93f4f: mov rdx, qword ptr [rdi + 0xb8]
    rdx = v2054;

    // 0x180e93f5a: mov rdx, qword ptr [rdi + 0xc0]
    rdx = v2398;

    // 0x180e93f65: mov rdx, qword ptr [rdi + 0xc8]
    rdx = v2051;

    // 0x180e93f81: mov rdx, qword ptr [rdi + 0x120]
    rdx = v2058;

    // 0x180e93f8f: mov rdx, qword ptr [rdi + 0x138]
    rdx = v2053;

    // 0x180e93f9d: mov rbx, qword ptr [rdi + 0x170]
    rbx = v2411;

    // 0x180e93fa4: mov rdx, qword ptr [rdi + 0x178]
    rdx = v2057;

    // 0x180e93fbc: mov r8, rsi
    r8 = v3129;

    // 0x180e93fd0: mov r13, r8
    r13 = v3166;

    // 0x180e93fd7: or rdi, r13
    rdi = v3133;

    // 0x180e93fda: mov r13, rsi
    r13 = v3129;

    // 0x180e94007: or r8, rdi
    r8 = v3225;

    // 0x180e9401b: mov rdi, r10
    rdi = v2822;

    // 0x180e94021: mov r13, rdi
    r13 = v3261;

    // 0x180e94024: imul r13, r15
    r13 = v3269;

    // 0x180e94037: or rsi, r11
    rsi = v3252;

    // 0x180e94046: imul rsi, r14
    rsi = v3328;

    // 0x180e9408a: imul r13, r14
    r13 = v3392;

    // 0x180e94091: mov rdx, r9
    rdx = v2862;

    // 0x180e94094: imul rdi, r9
    rdi = v3356;

    // 0x180e940d3: imul r8, r14
    r8 = v3475;

    // 0x180e940da: mov r8, r10
    r8 = v2822;

    // 0x180e940dd: mov rsi, r10
    rsi = v2822;

    // 0x180e940e0: mov r9, qword ptr [rbp - 0x78]
    r9 = v3023;

    // 0x180e940e4: sub rsi, r9
    rsi = t2;

    // 0x180e940e7: imul rsi, rcx
    rsi = v3511;

    // 0x180e9410f: mov r8, rdi
    r8 = v3561;

    // 0x180e94112: imul r8, r15
    r8 = v3569;

    // 0x180e9413f: imul r13, r14
    r13 = v3602;

    // 0x180e94149: mov r13, rdx
    r13 = v3430;

    // 0x180e9414c: imul rdi, rdx
    rdi = v3638;

    // 0x180e9418b: mov rdi, r8
    rdi = v3707;

    // 0x180e9418e: imul rdi, r14
    rdi = v3726;

    // 0x180e941e1: imul rsi, r15
    rsi = v3802;

    // 0x180e94205: imul r8, r14
    r8 = v3841;

    // 0x180e9422c: mov rdx, rax
    rdx = v2995;

    // 0x180e94239: imul r11, r13
    r11 = v3880;

    // 0x180e9424d: mov rdi, rbx
    rdi = v3114;

    // 0x180e94253: mov r9, r8
    r9 = v3931;

    // 0x180e94263: mov rdi, r8
    rdi = v3952;

    // 0x180e94266: mov r10, r8
    r10 = v3952;

    // 0x180e94270: imul rdi, r15
    rdi = v3960;

    // 0x180e9429b: imul r11, r14
    r11 = v4017;

    // 0x180e9429f: mov rax, r14
    rax = v2943;

    // 0x180e942a6: mov r8, r10
    r8 = v3962;

    // 0x180e942c6: add rdi, r11
    rdi = v4025;

    // 0x180e942c9: mov r14, r13
    r14 = v3654;

    // 0x180e942cc: imul r8, r13
    r8 = v4052;

    // 0x180e942e5: mov r8, r10
    r8 = v4124;

    // 0x180e942e8: mov r9, qword ptr [rbp - 8]
    r9 = v3116;

    // 0x180e942ec: sub r8, r9
    r8 = t3;

    // 0x180e942ef: imul rcx, r8
    rcx = v4130;

    // 0x180e94300: sub r8, rdi
    r8 = t4;

    // 0x180e9430d: add rsi, r8
    rsi = t5;

    // 0x180e94310: mov r8, rsi
    r8 = v4161;

    // 0x180e94313: imul r8, r15
    r8 = v4169;

    // 0x180e94327: sub r11, r8
    r11 = t6;

    // 0x180e94334: add r13, r11
    r13 = t7;

    // 0x180e94337: mov r11, r9
    r11 = v4128;

    // 0x180e9433a: mov r9, qword ptr [rcx + r9]
    r9 = v3753;

    // 0x180e9433e: add rdi, r11
    rdi = t8;

    // 0x180e94341: sub rsi, r8
    rsi = t9;

    // 0x180e94344: add rdi, r8
    rdi = t10;

    // 0x180e94347: imul r13, rax
    r13 = v4202;

    // 0x180e9434b: sub rsi, r13
    rsi = t11;

    // 0x180e9434e: add rdi, r13
    rdi = t12;

    // 0x180e94351: imul rsi, r14
    rsi = v4242;

    // 0x180e94359: add rdi, rsi
    rdi = t13;

    // 0x180e94386: mov rsi, r9
    rsi = v4212;

    // 0x180e94390: mov rcx, rsi
    rcx = v4327;

    // 0x180e94397: mov r8, rsi
    r8 = v4327;

    // 0x180e943ae: mov rsi, r9
    rsi = v4212;

    // 0x180e943b8: mov rcx, rsi
    rcx = v4374;

    // 0x180e943bf: mov rdx, rsi
    rdx = v4374;

    // 0x180e943e1: mov rax, r9
    rax = v4212;

    // 0x180e943e4: mov r10, r9
    r10 = v4212;

    // 0x180e943ee: mov rcx, rax
    rcx = v4438;

    // 0x180e943f5: mov r11, rax
    r11 = v4438;

    // 0x180e9442d: mov r8, r10
    r8 = v4429;

    // 0x180e9443e: mov rcx, r8
    rcx = v4526;

    // 0x180e94445: mov r11, r8
    r11 = v4526;

    // 0x180e94466: imul r13, r14
    r13 = v4308;

    // 0x180e9447e: mov rsi, r10
    rsi = v4429;

    // 0x180e94488: mov rcx, rsi
    rcx = v4613;

    // 0x180e9448f: mov r11, rsi
    r11 = v4613;

    // 0x180e944bb: mov r14, rax
    r14 = v4674;

    // 0x180e944cc: mov r11, rbx
    r11 = v3114;

    // 0x180e944cf: xor r11, r8
    r11 = v4694;

    // 0x180e944d6: mov rcx, r11
    rcx = v4705;

    // 0x180e944dd: mov rsi, r11
    rsi = v4705;

    // 0x180e944f1: mov r10, rbx
    r10 = v3114;

    // 0x180e944f4: xor r10, rax
    r10 = v4734;

    // 0x180e944fb: mov rcx, r10
    rcx = v4745;

    // 0x180e94502: mov rdx, r10
    rdx = v4745;

    // 0x180e94534: mov rdx, rbx
    rdx = v3114;

    // 0x180e94537: xor rdx, rax
    rdx = v4812;

    // 0x180e9453e: mov rcx, rdx
    rcx = v4823;

    // 0x180e94545: mov r8, rdx
    r8 = v4823;

    // 0x180e9457e: sub r8, r9
    r8 = v4903;

    // 0x180e94581: imul r8, rcx
    r8 = v4905;

    // 0x180e94595: mov r10, rbx
    r10 = v3114;

    // 0x180e94598: xor r10, rdx
    r10 = v4926;

    // 0x180e9459f: mov rcx, r10
    rcx = v4937;

    // 0x180e945a6: mov r11, r10
    r11 = v4937;

    // 0x180e945d8: mov r11, rcx
    r11 = v5007;

    // 0x180e945e9: mov rdx, rbx
    rdx = v3114;

    // 0x180e945ec: xor rdx, rax
    rdx = v5027;

    // 0x180e945f3: mov rcx, rdx
    rcx = v5038;

    // 0x180e945fa: mov r10, rdx
    r10 = v5038;

    // 0x180e9460e: add r8, r9
    r8 = v4913;

    // 0x180e94625: add rsi, r8
    rsi = v5085;

    // 0x180e94632: mov r11, rbx
    r11 = v3114;

    // 0x180e94635: xor r11, r8
    r11 = v5123;

    // 0x180e9463c: mov rcx, r11
    rcx = v5134;

    // 0x180e94643: mov rdx, r11
    rdx = v5134;

    // 0x180e94657: mov r10, rbx
    r10 = v3114;

    // 0x180e9465a: xor r10, r9
    r10 = v5163;

    // 0x180e94661: mov rcx, r10
    rcx = v5174;

    // 0x180e94668: mov rax, r10
    rax = v5174;

    // 0x180e9469a: mov r8, rbx
    r8 = v3114;

    // 0x180e9469d: xor r8, rdx
    r8 = v5241;

    // 0x180e946a4: mov rcx, r8
    rcx = v5252;

    // 0x180e946ab: mov r9, r8
    r9 = v5252;

    // 0x180e946cf: mov r14, qword ptr [rbp - 0x10]
    r14 = v2943;

    // 0x180e946ea: imul r8, rdx
    r8 = v5321;

    // 0x180e946fe: mov r10, rbx
    r10 = v3114;

    // 0x180e94701: xor r10, r9
    r10 = v5355;

    // 0x180e94708: mov rcx, r10
    rcx = v5366;

    // 0x180e9470f: mov r11, r10
    r11 = v5366;

    // 0x180e94740: mov rcx, qword ptr [rcx + rdi]
    rcx = v3753;

    // 0x180e94758: mov r10, r9
    r10 = v5456;

    // 0x180e94765: xor rbx, rdi
    rbx = v5460;

    // 0x180e9476c: mov rcx, rbx
    rcx = v5469;

    // 0x180e94773: mov r9, rbx
    r9 = v5469;

    // 0x180e94783: mov r11, r10
    r11 = v5500;

    // 0x180e947b1: mov r9, r14
    r9 = v5454;

    // 0x180e947b4: xor r9, rdx
    r9 = v5564;

    // 0x180e947bb: mov rcx, r9
    rcx = v5575;

    // 0x180e947c2: mov rax, r9
    rax = v5575;

    // 0x180e947d6: mov rbx, r14
    rbx = v5454;

    // 0x180e947d9: xor rbx, r10
    rbx = v5604;

    // 0x180e947e0: mov rcx, rbx
    rcx = v5615;

    // 0x180e947e7: mov r15, rbx
    r15 = v5615;

    // 0x180e94819: mov r9, r14
    r9 = v5454;

    // 0x180e9481c: xor r9, rdx
    r9 = v5682;

    // 0x180e94823: mov rcx, r9
    rcx = v5693;

    // 0x180e9482a: mov r10, r9
    r10 = v5693;

    // 0x180e94852: mov r11, qword ptr [rbp - 0x18]
    r11 = v4097;

    // 0x180e94859: lea r9, [r8 + rdi]
    r9 = v5342;

    // 0x180e94875: imul rdx, r10
    rdx = v5776;

    // 0x180e9488c: mov r13, r14
    r13 = v5454;

    // 0x180e9488f: mov r11, r14
    r11 = v5454;

    // 0x180e94899: xor r13, r10
    r13 = v5817;

    // 0x180e948a0: mov rcx, r13
    rcx = v5841;

    // 0x180e948a7: mov r15, r13
    r15 = v5841;

    // 0x180e948cf: mov r13, r10
    r13 = v5905;

    // 0x180e948dc: xor r11, r10
    r11 = v5909;

    // 0x180e948e3: mov rcx, r11
    rcx = v5918;

    // 0x180e948ea: mov r15, r11
    r15 = v5918;

    // 0x180e9490a: sub r15, rdi
    r15 = v5982;

    // 0x180e94935: mov r11, r13
    r11 = v5949;

    // 0x180e9493c: add rcx, rax
    rcx = v6034;

    // 0x180e9493f: mov r10, rcx
    r10 = v6059;

    // 0x180e94946: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2962;

    // 0x180e9494a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5439;

    // 0x180e94951: sub rcx, rsi
    rcx = t14;

    // 0x180e94954: mov r9, qword ptr [rbp - 0x68]
    r9 = v4674;

    // 0x180e94958: mov rdx, r9
    rdx = v6092;

    // 0x180e9495f: lea rax, [rsi + rdx]
    rax = v6082;

    // 0x180e94963: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3088;

    // 0x180e9496a: sub rdi, rax
    rdi = t15;

    // 0x180e9496d: imul rdi, qword ptr [rbp - 0x70]
    rdi = v6104;

    // 0x180e94972: add rdx, rdi
    rdx = v6112;

    // 0x180e94975: mov r8, qword ptr [rbp - 0x30]
    r8 = v3036;

    // 0x180e94979: sub r8, rdx
    r8 = t16;

    // 0x180e9497c: sub r8, rsi
    r8 = t17;

    // 0x180e9497f: sub rcx, rdx
    rcx = t18;

    // 0x180e94982: mov rsi, rcx
    rsi = v6142;

    // 0x180e9498a: add rdx, rsi
    rdx = v6116;

    // 0x180e9498d: neg rdx
    rdx = t19;

    // 0x180e94990: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6164;

    // 0x180e94995: sub r8, rsi
    r8 = v6134;

    // 0x180e94998: add rsi, rdx
    rsi = v6172;

    // 0x180e9499b: sub r8, rdx
    r8 = t20;

    // 0x180e9499e: mov rdx, r8
    rdx = v6192;

    // 0x180e949a1: add rdi, rax
    rdi = t21;

    // 0x180e949a4: sub rcx, rsi
    rcx = t22;

    // 0x180e949a7: add rdi, rsi
    rdi = t23;

    // 0x180e949aa: mov rax, rcx
    rax = v6210;

    // 0x180e949ad: mov r13, qword ptr [rbp - 0x60]
    r13 = v5500;

    // 0x180e949b5: sub rdx, rax
    rdx = v6200;

    // 0x180e949b8: sub rcx, rax
    rcx = v6210;

    // 0x180e949bb: add rdi, rax
    rdi = v6218;

    // 0x180e949be: mov r15, qword ptr [rbp - 0x10]
    r15 = v5784;

    // 0x180e949c2: imul rdx, r15
    rdx = v6234;

    // 0x180e949c6: sub rcx, rdx
    rcx = t24;

    // 0x180e949c9: add rdi, rdx
    rdi = t25;

    // 0x180e949d0: add rdi, rcx
    rdi = v6272;

    // 0x180e949d3: mov rax, qword ptr [rbp - 0x50]
    rax = v2673;

    // 0x180e94a18: or rsi, qword ptr [rbp - 0x48]
    rsi = v2881;

    // 0x180e94a26: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3049;

    // 0x180e94a30: mov rax, qword ptr [rbp - 0xe0]
    rax = v2805;

    // 0x180e94a37: sub rax, rcx
    rax = t26;

    // 0x180e94a3a: sub rax, rdx
    rax = t27;

    // 0x180e94a47: add r10, rax
    r10 = t28;

    // 0x180e94a4a: mov rax, qword ptr [rbp - 0x40]
    rax = v2997;

    // 0x180e94a4e: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3101;

    // 0x180e94a55: sub rax, r11
    rax = t29;

    // 0x180e94a58: mov rbx, r9
    rbx = v6092;

    // 0x180e94a5f: mov r12, r13
    r12 = v6228;

    // 0x180e94a62: mov rdi, r13
    rdi = v6228;

    // 0x180e94a65: or rdi, r15
    rdi = v6258;

    // 0x180e94a6c: mov r14, qword ptr [rbp - 0x20]
    r14 = v5329;

    // 0x180e94a70: or rsi, r14
    rsi = v6473;

    // 0x180e94a73: mov rcx, qword ptr [rbp - 8]
    rcx = v5007;

    // 0x180e94a77: or rsi, rcx
    rsi = v6475;

    // 0x180e94a7d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5949;

    // 0x180e94a81: or rsi, rdi
    rsi = v6491;

    // 0x180e94a84: imul r10, rsi
    r10 = v6425;

    // 0x180e94a88: add r10, r8
    r10 = t30;

    // 0x180e94a8f: sub r8, r11
    r8 = t31;

    // 0x180e94a92: sub r8, r9
    r8 = v6530;

    // 0x180e94a95: mov r13, qword ptr [rbp - 0x70]
    r13 = v4885;

    // 0x180e94a99: imul r8, r13
    r8 = v6538;

    // 0x180e94a9d: add r8, r9
    r8 = v6548;

    // 0x180e94aa0: add r11, r8
    r11 = t32;

    // 0x180e94aa3: sub rax, r8
    rax = t33;

    // 0x180e94aa6: mov r9, rax
    r9 = v6568;

    // 0x180e94aad: add r11, r9
    r11 = v6560;

    // 0x180e94ab0: add r8, r9
    r8 = v6552;

    // 0x180e94ab3: sub rax, r9
    rax = v6568;

    // 0x180e94ab6: neg r8
    r8 = t34;

    // 0x180e94ab9: mov r9, r8
    r9 = v6606;

    // 0x180e94abc: imul r9, r14
    r9 = v6614;

    // 0x180e94ac0: add r11, r9
    r11 = t35;

    // 0x180e94ac3: sub rax, r9
    rax = t36;

    // 0x180e94ac6: sub r8, r9
    r8 = t37;

    // 0x180e94ac9: mov r9, rax
    r9 = v6628;

    // 0x180e94ad0: mov r14, r12
    r14 = v6451;

    // 0x180e94ad3: add r11, r9
    r11 = v6620;

    // 0x180e94ad6: sub r8, r9
    r8 = v6636;

    // 0x180e94ad9: sub rax, r9
    rax = v6628;

    // 0x180e94adc: imul r8, r15
    r8 = v6660;

    // 0x180e94ae0: add r11, r8
    r11 = t38;

    // 0x180e94ae3: sub rax, r8
    rax = t39;

    // 0x180e94ae6: mov r10, rdi
    r10 = v6498;

    // 0x180e94aed: add rax, r11
    rax = v6680;

    // 0x180e94af0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x180e94af8: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3010;

    // 0x180e94aff: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3670;

    // 0x180e94b06: sub r11, rdi
    r11 = t40;

    // 0x180e94b13: add r11, rax
    r11 = t41;

    // 0x180e94b16: mov r9, rbx
    r9 = v6445;

    // 0x180e94b1d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6327;

    // 0x180e94b21: mov rax, qword ptr [rbp - 0x58]
    rax = v3049;

    // 0x180e94b39: sub r12, r9
    r12 = v6767;

    // 0x180e94b49: imul r15, r13
    r15 = v6785;

    // 0x180e94b4d: lea r12, [r9 + r15]
    r12 = v6793;

    // 0x180e94b51: sub r11, r12
    r11 = t42;

    // 0x180e94b54: mov rax, qword ptr [rbp - 0xb0]
    rax = v3707;

    // 0x180e94b61: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5454;

    // 0x180e94b6b: mov r12, r11
    r12 = v6799;

    // 0x180e94b6e: mov rdi, qword ptr [rbp - 8]
    rdi = v5007;

    // 0x180e94b76: sub rax, r12
    rax = v6809;

    // 0x180e94b79: imul rax, qword ptr [rbp - 0x20]
    rax = v6843;

    // 0x180e94b7e: sub rcx, r12
    rcx = v6827;

    // 0x180e94b81: lea rdx, [r12 + rax]
    rdx = v6851;

    // 0x180e94b88: sub r11, rdx
    r11 = t43;

    // 0x180e94b8b: mov r12, r11
    r12 = v6873;

    // 0x180e94b92: mov rax, rcx
    rax = v6865;

    // 0x180e94b95: sub rax, r12
    rax = v6887;

    // 0x180e94ba5: add r9, qword ptr [rbp - 0xc0]
    r9 = v3734;

    // 0x180e94bb2: sub r11, r12
    r11 = v6873;

    // 0x180e94bb5: add r9, r12
    r9 = v6923;

    // 0x180e94bb8: imul rax, qword ptr [rbp - 0x10]
    rax = v6899;

    // 0x180e94bbd: sub r11, rax
    r11 = t44;

    // 0x180e94bc7: add r9, r11
    r9 = v6967;

    // 0x180e94bca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x180e94bd5: mov r9, qword ptr [rbp - 0x78]
    r9 = v3023;

    // 0x180e94bd9: sub r9, qword ptr [rbp - 0x58]
    r9 = t45;

    // 0x180e94bdd: sub r9, rbx
    r9 = t46;

    // 0x180e94bea: add rax, r9
    rax = t47;

    // 0x180e94bed: imul rax, rsi
    rax = v7012;

    // 0x180e94bf1: add r8, rax
    r8 = t48;

    // 0x180e94bfb: mov r8, rdi
    r8 = v6837;

    // 0x180e94bfe: or r8, r13
    r8 = v6546;

    // 0x180e94c01: mov r9, qword ptr [rbp - 0x68]
    r9 = v4674;

    // 0x180e94c05: or r8, r9
    r8 = v7045;

    // 0x180e94c24: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3062;

    // 0x180e94c2b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4429;

    // 0x180e94c32: sub r15, rcx
    r15 = t49;

    // 0x180e94c39: lea r11, [rcx + r9]
    r11 = v7075;

    // 0x180e94c3d: mov r14, qword ptr [rbp - 0x108]
    r14 = v2913;

    // 0x180e94c44: sub r14, r11
    r14 = t50;

    // 0x180e94c47: imul r14, r13
    r14 = v7093;

    // 0x180e94c4b: add r9, r14
    r9 = v7101;

    // 0x180e94c4e: mov r12, qword ptr [rbp - 0x100]
    r12 = v3075;

    // 0x180e94c55: sub r12, r9
    r12 = t51;

    // 0x180e94c58: sub r12, rcx
    r12 = t52;

    // 0x180e94c5b: sub r15, r9
    r15 = t53;

    // 0x180e94c5e: mov rbx, r15
    rbx = v7131;

    // 0x180e94c65: add r9, rbx
    r9 = v7105;

    // 0x180e94c68: neg r9
    r9 = t54;

    // 0x180e94c6b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5329;

    // 0x180e94c6f: imul r9, rdi
    r9 = v7153;

    // 0x180e94c73: sub r12, rbx
    r12 = v7123;

    // 0x180e94c76: add rbx, r9
    rbx = v7163;

    // 0x180e94c79: sub r12, r9
    r12 = t55;

    // 0x180e94c7c: add r14, r11
    r14 = t56;

    // 0x180e94c7f: sub r15, rbx
    r15 = t57;

    // 0x180e94c82: add r14, rbx
    r14 = t58;

    // 0x180e94c85: mov r9, r15
    r9 = v7199;

    // 0x180e94c88: mov r10, qword ptr [rbp - 0x60]
    r10 = v5500;

    // 0x180e94c90: sub r12, r9
    r12 = v7183;

    // 0x180e94c93: sub r15, r9
    r15 = v7199;

    // 0x180e94c96: add r14, r9
    r14 = v7207;

    // 0x180e94c99: mov r11, qword ptr [rbp - 0x10]
    r11 = v5784;

    // 0x180e94c9d: imul r12, r11
    r12 = v7223;

    // 0x180e94ca1: sub r15, r12
    r15 = t59;

    // 0x180e94ca4: add r14, r12
    r14 = t60;

    // 0x180e94ca7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5949;

    // 0x180e94caf: add r14, r15
    r14 = v7261;

    // 0x180e94cb9: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6511;

    // 0x180e94cc4: mov r12, rdx
    r12 = v6979;

    // 0x180e94cc7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6347;

    // 0x180e94cd2: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3952;

    // 0x180e94cd9: imul r8, rcx
    r8 = v7319;

    // 0x180e94ced: imul r9, rdi
    r9 = v7335;

    // 0x180e94cf1: mov r14, rdi
    r14 = v7161;

    // 0x180e94cf4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6455;

    // 0x180e94cf8: or rdx, rbx
    rdx = v7349;

    // 0x180e94d01: imul rcx, rdx
    rcx = v7366;

    // 0x180e94d0c: add r8, r9
    r8 = v7343;

    // 0x180e94d24: add rdx, rsi
    rdx = v7413;

    // 0x180e94d27: imul rdx, r13
    rdx = v7415;

    // 0x180e94d40: sub rsi, rdi
    rsi = v7427;

    // 0x180e94d50: imul r8, r14
    r8 = v7459;

    // 0x180e94d68: sub rsi, r9
    rsi = v7471;

    // 0x180e94d78: imul r10, r11
    r10 = v7503;

    // 0x180e94d90: add rax, qword ptr [rbp - 0xb8]
    rax = v2995;

    // 0x180e94d9a: add rax, rdi
    rax = v7545;

    // 0x180e94da0: add rax, r9
    rax = v7561;

    // 0x180e94da6: add rax, r11
    rax = v7577;

    // 0x180e94dc1: pop rbp
    rbp = v2057;

    // 0x1803d9a6a: mov rsp, r12
    rsp = v7307;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6284;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6702;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6971;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7024;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7275;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7294;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v7394;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7653;

    // 0x18014a178: mov rax, rcx
    rax = v7651;

    // 0x18014a185: mov rsi, rcx
    rsi = v7651;

    // 0x18014a188: imul rsi, r11
    rsi = t61;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7759;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t62;

    // 0x18014a193: mov rcx, rsi
    rcx = v7759;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t63;

    // 0x18014a19a: shr rdx, cl
    rdx = t64;

    // 0x18014a19d: xor rdx, rsi
    rdx = t65;

    // 0x18014a1a0: imul rdx, r11
    rdx = t66;

    // 0x18014a1a4: xor rdx, rax
    rdx = t67;

    // 0x18014a1b1: imul rax, rdx
    rax = t68;

    // 0x18014a1bf: xor rcx, rax
    rcx = t69;

    // 0x18014a1d1: imul rdx, rax
    rdx = t70;

    // 0x18014a1df: xor rsi, rdx
    rsi = t71;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7814;

    // 0x18014a1ea: mov rax, r11
    rax = v7844;

    // 0x18014a1f0: div r8
    rax = t72;
    rdx = t73;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t74;
    *(uint8_t*)0x7fff001fee4e = t75;
    *(uint8_t*)0x7fff001fee4d = t76;
    *(uint8_t*)0x7fff001fee4c = t77;
    *(uint8_t*)0x7fff001fee4b = t78;
    *(uint8_t*)0x7fff001fee4a = t79;
    *(uint8_t*)0x7fff001fee49 = t80;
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
    *(uint8_t*)0x7fff001fee7f = t81;
    *(uint8_t*)0x7fff001fee7e = t82;
    *(uint8_t*)0x7fff001fee7d = t83;
    *(uint8_t*)0x7fff001fee7c = t84;
    *(uint8_t*)0x7fff001fee7b = t85;
    *(uint8_t*)0x7fff001fee7a = t86;
    *(uint8_t*)0x7fff001fee79 = t87;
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
    *(uint8_t*)0x7fff001fee27 = t88;
    *(uint8_t*)0x7fff001fee26 = t89;
    *(uint8_t*)0x7fff001fee25 = t90;
    *(uint8_t*)0x7fff001fee24 = t91;
    *(uint8_t*)0x7fff001fee23 = t92;
    *(uint8_t*)0x7fff001fee22 = t93;
    *(uint8_t*)0x7fff001fee21 = t94;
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
    *(uint8_t*)0x7fff001feebf = t95;
    *(uint8_t*)0x7fff001feebe = t96;
    *(uint8_t*)0x7fff001feebd = t97;
    *(uint8_t*)0x7fff001feebc = t98;
    *(uint8_t*)0x7fff001feebb = t99;
    *(uint8_t*)0x7fff001feeba = t100;
    *(uint8_t*)0x7fff001feeb9 = t101;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t102;
    *(uint8_t*)0x7fff001feec6 = t103;
    *(uint8_t*)0x7fff001feec5 = t104;
    *(uint8_t*)0x7fff001feec4 = t105;
    *(uint8_t*)0x7fff001feec3 = t106;
    *(uint8_t*)0x7fff001feec2 = t107;
    *(uint8_t*)0x7fff001feec1 = t108;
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
    *(uint8_t*)0x7fff001feee7 = t109;
    *(uint8_t*)0x7fff001feee6 = t110;
    *(uint8_t*)0x7fff001feee5 = t111;
    *(uint8_t*)0x7fff001feee4 = t112;
    *(uint8_t*)0x7fff001feee3 = t113;
    *(uint8_t*)0x7fff001feee2 = t114;
    *(uint8_t*)0x7fff001feee1 = t115;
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
    *(uint8_t*)0x7fff001feeff = t116;
    *(uint8_t*)0x7fff001feefe = t117;
    *(uint8_t*)0x7fff001feefd = t118;
    *(uint8_t*)0x7fff001feefc = t119;
    *(uint8_t*)0x7fff001feefb = t120;
    *(uint8_t*)0x7fff001feefa = t121;
    *(uint8_t*)0x7fff001feef9 = t122;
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
    *(uint8_t*)0x7fff001fef0f = t123;
    *(uint8_t*)0x7fff001fef0e = t124;
    *(uint8_t*)0x7fff001fef0d = t125;
    *(uint8_t*)0x7fff001fef0c = t126;
    *(uint8_t*)0x7fff001fef0b = t127;
    *(uint8_t*)0x7fff001fef0a = t128;
    *(uint8_t*)0x7fff001fef09 = t129;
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
    *(uint8_t*)0x7fff001fef37 = t130;
    *(uint8_t*)0x7fff001fef36 = t131;
    *(uint8_t*)0x7fff001fef35 = t132;
    *(uint8_t*)0x7fff001fef34 = t133;
    *(uint8_t*)0x7fff001fef33 = t134;
    *(uint8_t*)0x7fff001fef32 = t135;
    *(uint8_t*)0x7fff001fef31 = t136;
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
    *(uint8_t*)0x7fff001fef67 = t137;
    *(uint8_t*)0x7fff001fef66 = t138;
    *(uint8_t*)0x7fff001fef65 = t139;
    *(uint8_t*)0x7fff001fef64 = t140;
    *(uint8_t*)0x7fff001fef63 = t141;
    *(uint8_t*)0x7fff001fef62 = t142;
    *(uint8_t*)0x7fff001fef61 = t143;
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
    *(uint8_t*)0x7fff001fef7f = t144;
    *(uint8_t*)0x7fff001fef7e = t145;
    *(uint8_t*)0x7fff001fef7d = t146;
    *(uint8_t*)0x7fff001fef7c = t147;
    *(uint8_t*)0x7fff001fef7b = t148;
    *(uint8_t*)0x7fff001fef7a = t149;
    *(uint8_t*)0x7fff001fef79 = t150;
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
    *(uint8_t*)0x7fff001fefbf = t151;
    *(uint8_t*)0x7fff001fefbe = t152;
    *(uint8_t*)0x7fff001fefbd = t153;
    *(uint8_t*)0x7fff001fefbc = t154;
    *(uint8_t*)0x7fff001fefbb = t155;
    *(uint8_t*)0x7fff001fefba = t156;
    *(uint8_t*)0x7fff001fefb9 = t157;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ba05e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181283393: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812833a4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xd5;
    *(uint8_t*)0x7fff001fefde = 0x6;
    *(uint8_t*)0x7fff001fefdd = 0xfd;
    *(uint8_t*)0x7fff001fefdc = 0x87;
    *(uint8_t*)0x7fff001fefdb = 0xa1;
    *(uint8_t*)0x7fff001fefda = 0x57;
    *(uint8_t*)0x7fff001fefd9 = 0xb9;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e93e6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t151;
    *(uint8_t*)0x7fff001fee36 = t152;
    *(uint8_t*)0x7fff001fee35 = t153;
    *(uint8_t*)0x7fff001fee34 = t154;
    *(uint8_t*)0x7fff001fee33 = t155;
    *(uint8_t*)0x7fff001fee32 = t156;
    *(uint8_t*)0x7fff001fee31 = t157;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e93e7d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x180e93e8c: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180e93ea2: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t158;
    *(uint8_t*)0x7fff001fed56 = t159;
    *(uint8_t*)0x7fff001fed55 = t160;
    *(uint8_t*)0x7fff001fed54 = t161;
    *(uint8_t*)0x7fff001fed53 = t162;
    *(uint8_t*)0x7fff001fed52 = t163;
    *(uint8_t*)0x7fff001fed51 = t164;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x180e93eb6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x23a7bc79c6b642e8;

    // 0x180e93ec9: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa9932f3c1de58999;

    // 0x180e93ecf: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2881;

    // 0x180e93ee0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa9932f3c1de5899a;

    // 0x180e93eeb: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t165;
    *(uint8_t*)0x7fff001fed2e = t166;
    *(uint8_t*)0x7fff001fed2d = t167;
    *(uint8_t*)0x7fff001fed2c = t168;
    *(uint8_t*)0x7fff001fed2b = t169;
    *(uint8_t*)0x7fff001fed2a = t170;
    *(uint8_t*)0x7fff001fed29 = t171;
    *(uint64_t*)0x7fff001fed28 = v2913;

    // 0x180e93eff: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8b43852e0be1e584;

    // 0x180e93f12: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x8b43852e0be1e583;

    // 0x180e93f19: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t172;
    *(uint8_t*)0x7fff001fee0e = t173;
    *(uint8_t*)0x7fff001fee0d = t174;
    *(uint8_t*)0x7fff001fee0c = t175;
    *(uint8_t*)0x7fff001fee0b = t176;
    *(uint8_t*)0x7fff001fee0a = t177;
    *(uint8_t*)0x7fff001fee09 = t178;
    *(uint64_t*)0x7fff001fee08 = v2962;

    // 0x180e93f32: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t179;
    *(uint8_t*)0x7fff001fedf6 = t180;
    *(uint8_t*)0x7fff001fedf5 = t181;
    *(uint8_t*)0x7fff001fedf4 = t182;
    *(uint8_t*)0x7fff001fedf3 = t183;
    *(uint8_t*)0x7fff001fedf2 = t184;
    *(uint8_t*)0x7fff001fedf1 = t185;
    *(uint64_t*)0x7fff001fedf0 = v2997;

    // 0x180e93f3d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t186;
    *(uint8_t*)0x7fff001fed46 = t187;
    *(uint8_t*)0x7fff001fed45 = t188;
    *(uint8_t*)0x7fff001fed44 = t189;
    *(uint8_t*)0x7fff001fed43 = t190;
    *(uint8_t*)0x7fff001fed42 = t191;
    *(uint8_t*)0x7fff001fed41 = t192;
    *(uint64_t*)0x7fff001fed40 = v3010;

    // 0x180e93f4b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t193;
    *(uint8_t*)0x7fff001fedbe = t194;
    *(uint8_t*)0x7fff001fedbd = t195;
    *(uint8_t*)0x7fff001fedbc = t196;
    *(uint8_t*)0x7fff001fedbb = t197;
    *(uint8_t*)0x7fff001fedba = t198;
    *(uint8_t*)0x7fff001fedb9 = t199;
    *(uint64_t*)0x7fff001fedb8 = v3023;

    // 0x180e93f56: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t200;
    *(uint8_t*)0x7fff001fee06 = t201;
    *(uint8_t*)0x7fff001fee05 = t202;
    *(uint8_t*)0x7fff001fee04 = t203;
    *(uint8_t*)0x7fff001fee03 = t204;
    *(uint8_t*)0x7fff001fee02 = t205;
    *(uint8_t*)0x7fff001fee01 = t206;
    *(uint64_t*)0x7fff001fee00 = v3036;

    // 0x180e93f61: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v3049;

    // 0x180e93f6c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t207;
    *(uint8_t*)0x7fff001fed3e = t208;
    *(uint8_t*)0x7fff001fed3d = t209;
    *(uint8_t*)0x7fff001fed3c = t210;
    *(uint8_t*)0x7fff001fed3b = t211;
    *(uint8_t*)0x7fff001fed3a = t212;
    *(uint8_t*)0x7fff001fed39 = t213;
    *(uint64_t*)0x7fff001fed38 = v3062;

    // 0x180e93f7a: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v3075;

    // 0x180e93f88: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t214;
    *(uint8_t*)0x7fff001fed96 = t215;
    *(uint8_t*)0x7fff001fed95 = t216;
    *(uint8_t*)0x7fff001fed94 = t217;
    *(uint8_t*)0x7fff001fed93 = t218;
    *(uint8_t*)0x7fff001fed92 = t219;
    *(uint8_t*)0x7fff001fed91 = t220;
    *(uint64_t*)0x7fff001fed90 = v3088;

    // 0x180e93f96: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t221;
    *(uint8_t*)0x7fff001fed4e = t222;
    *(uint8_t*)0x7fff001fed4d = t223;
    *(uint8_t*)0x7fff001fed4c = t224;
    *(uint8_t*)0x7fff001fed4b = t225;
    *(uint8_t*)0x7fff001fed4a = t226;
    *(uint8_t*)0x7fff001fed49 = t227;
    *(uint64_t*)0x7fff001fed48 = v3101;

    // 0x180e93fab: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t228;
    *(uint8_t*)0x7fff001fee2e = t229;
    *(uint8_t*)0x7fff001fee2d = t230;
    *(uint8_t*)0x7fff001fee2c = t231;
    *(uint8_t*)0x7fff001fee2b = t232;
    *(uint8_t*)0x7fff001fee2a = t233;
    *(uint8_t*)0x7fff001fee29 = t234;
    *(uint64_t*)0x7fff001fee28 = v3116;

    // 0x180e93fc6: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e93fe1: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e9402c: cmp r11, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e94098: mov qword ptr [rdi + r8], r11
    *(uint64_t*)0x7fff001fedb0 = v3422;

    // 0x180e940eb: mov qword ptr [rsi + r9], rdi
    *(uint64_t*)0x7fff001fedb0 = v3497;

    // 0x180e94160: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x7e;
    *(uint8_t*)0x7fff001fed8e = 0xac;
    *(uint8_t*)0x7fff001fed8d = 0xd4;
    *(uint8_t*)0x7fff001fed8c = 0x6a;
    *(uint8_t*)0x7fff001fed8b = 0x8b;
    *(uint8_t*)0x7fff001fed8a = 0xa8;
    *(uint8_t*)0x7fff001fed89 = 0x56;
    *(uint64_t*)0x7fff001fed88 = v3670;

    // 0x180e94184: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xcc;
    *(uint8_t*)0x7fff001fed86 = 0x64;
    *(uint8_t*)0x7fff001fed85 = 0x15;
    *(uint8_t*)0x7fff001fed84 = 0xe0;
    *(uint8_t*)0x7fff001fed83 = 0x43;
    *(uint8_t*)0x7fff001fed82 = 0xf5;
    *(uint8_t*)0x7fff001fed81 = 0xe5;
    *(uint64_t*)0x7fff001fed80 = v3707;

    // 0x180e9419f: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xdc;
    *(uint8_t*)0x7fff001fed76 = 0xed;
    *(uint8_t*)0x7fff001fed75 = 0xcc;
    *(uint8_t*)0x7fff001fed74 = 0x99;
    *(uint8_t*)0x7fff001fed73 = 0xb3;
    *(uint8_t*)0x7fff001fed72 = 0x32;
    *(uint8_t*)0x7fff001fed71 = 0x78;
    *(uint64_t*)0x7fff001fed70 = v3734;

    // 0x180e941b3: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xa9;
    *(uint8_t*)0x7fff001fedb6 = 0x51;
    *(uint8_t*)0x7fff001fedb5 = 0xe2;
    *(uint8_t*)0x7fff001fedb4 = 0x79;
    *(uint8_t*)0x7fff001fedb3 = 0xf7;
    *(uint8_t*)0x7fff001fedb2 = 0x28;
    *(uint8_t*)0x7fff001fedb1 = 0x5d;
    *(uint64_t*)0x7fff001fedb0 = v3753;

    // 0x180e9422f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v2995;

    // 0x180e94269: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x36;
    *(uint8_t*)0x7fff001fed5e = 0xf2;
    *(uint8_t*)0x7fff001fed5d = 0xcd;
    *(uint8_t*)0x7fff001fed5c = 0x77;
    *(uint8_t*)0x7fff001fed5b = 0x79;
    *(uint8_t*)0x7fff001fed5a = 0xd3;
    *(uint8_t*)0x7fff001fed59 = 0x58;
    *(uint64_t*)0x7fff001fed58 = v3952;

    // 0x180e94284: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x54;
    *(uint8_t*)0x7fff001fed6e = 0xfc;
    *(uint8_t*)0x7fff001fed6d = 0xab;
    *(uint8_t*)0x7fff001fed6c = 0x65;
    *(uint8_t*)0x7fff001fed6b = 0xc5;
    *(uint8_t*)0x7fff001fed6a = 0xbd;
    *(uint8_t*)0x7fff001fed69 = 0x7e;
    *(uint64_t*)0x7fff001fed68 = v3948;

    // 0x180e942a2: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2943;

    // 0x180e942bc: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0xc9;
    *(uint8_t*)0x7fff001fed66 = 0xd;
    *(uint8_t*)0x7fff001fed65 = 0x32;
    *(uint8_t*)0x7fff001fed64 = 0x88;
    *(uint8_t*)0x7fff001fed63 = 0x86;
    *(uint8_t*)0x7fff001fed62 = 0x2c;
    *(uint8_t*)0x7fff001fed61 = 0xa7;
    *(uint64_t*)0x7fff001fed60 = v4062;

    // 0x180e942dd: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x180320b6f = 0x0;
    *(uint8_t*)0x180320b6e = 0x0;
    *(uint8_t*)0x180320b6d = 0x0;
    *(uint8_t*)0x180320b6c = 0x0;
    *(uint8_t*)0x180320b6b = 0x0;
    *(uint8_t*)0x180320b6a = 0x0;
    *(uint8_t*)0x180320b69 = 0x0;
    *(uint64_t*)0x180320b68 = v4103;

    // 0x180e94355: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4097;

    // 0x180e94430: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0xa9;
    *(uint8_t*)0x7fff001fed9e = 0x51;
    *(uint8_t*)0x7fff001fed9d = 0xe2;
    *(uint8_t*)0x7fff001fed9c = 0x79;
    *(uint8_t*)0x7fff001fed9b = 0xf7;
    *(uint8_t*)0x7fff001fed9a = 0x28;
    *(uint8_t*)0x7fff001fed99 = 0x5d;
    *(uint64_t*)0x7fff001fed98 = v4429;

    // 0x180e944ad: cmp r11, rax
    *(bytes<0>*)<sym> = 0x46ebb138299239c4;

    // 0x180e944be: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4674;

    // 0x180e94570: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4885;

    // 0x180e945c7: cmp r11, rax
    *(bytes<0>*)<sym> = 0xcb2edb808b742c9a;

    // 0x180e945db: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5007;

    // 0x180e946e6: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5329;

    // 0x180e94733: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa53e653aa006c83a;

    // 0x180e94744: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xa9;
    *(uint8_t*)0x7fff001feda6 = 0x51;
    *(uint8_t*)0x7fff001feda5 = 0xe2;
    *(uint8_t*)0x7fff001feda4 = 0x79;
    *(uint8_t*)0x7fff001feda3 = 0xf7;
    *(uint8_t*)0x7fff001feda2 = 0x28;
    *(uint8_t*)0x7fff001feda1 = 0x5d;
    *(uint64_t*)0x7fff001feda0 = v5439;

    // 0x180e94786: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5500;

    // 0x180e94871: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5784;

    // 0x180e94892: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5454;

    // 0x180e948c8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaaad6d573e502890;

    // 0x180e94938: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5949;

    // 0x180e94942: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xdc;
    *(uint8_t*)0x7fff001fedfe = 0x3a;
    *(uint8_t*)0x7fff001fedfd = 0x54;
    *(uint8_t*)0x7fff001fedfc = 0x62;
    *(uint8_t*)0x7fff001fedfb = 0x7c;
    *(uint8_t*)0x7fff001fedfa = 0x9c;
    *(uint8_t*)0x7fff001fedf9 = 0x9;
    *(uint64_t*)0x7fff001fedf8 = v6059;

    // 0x180e949d7: mov qword ptr [rax], r10
    *(uint8_t*)0x7fff001fee47 = 0xdc;
    *(uint8_t*)0x7fff001fee46 = 0x3a;
    *(uint8_t*)0x7fff001fee45 = 0x54;
    *(uint8_t*)0x7fff001fee44 = 0x62;
    *(uint8_t*)0x7fff001fee43 = 0x7c;
    *(uint8_t*)0x7fff001fee42 = 0x9c;
    *(uint8_t*)0x7fff001fee41 = 0x9;
    *(uint64_t*)0x7fff001fee40 = v6067;

    // 0x180e949da: mov qword ptr [rax + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t235;
    *(uint8_t*)0x7fff001fee7e = t236;
    *(uint8_t*)0x7fff001fee7d = t237;
    *(uint8_t*)0x7fff001fee7c = t238;
    *(uint8_t*)0x7fff001fee7b = t239;
    *(uint8_t*)0x7fff001fee7a = t240;
    *(uint8_t*)0x7fff001fee79 = t241;
    *(uint64_t*)0x7fff001fee78 = v6284;

    // 0x180e949f8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0xe6;
    *(uint8_t*)0x7fff001fee05 = 0x51;
    *(uint8_t*)0x7fff001fee04 = 0x52;
    *(uint8_t*)0x7fff001fee03 = 0x4;
    *(uint8_t*)0x7fff001fee02 = 0x5b;
    *(uint8_t*)0x7fff001fee01 = 0x34;
    *(uint64_t*)0x7fff001fee00 = v6327;

    // 0x180e94a09: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x2;
    *(uint8_t*)0x7fff001fee0e = 0x44;
    *(uint8_t*)0x7fff001fee0d = 0x2;
    *(uint8_t*)0x7fff001fee0c = 0x52;
    *(uint8_t*)0x7fff001fee0b = 0x9b;
    *(uint8_t*)0x7fff001fee0a = 0x57;
    *(uint8_t*)0x7fff001fee09 = 0xde;
    *(uint64_t*)0x7fff001fee08 = v6347;

    // 0x180e94a68: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6455;

    // 0x180e94a8b: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t242;
    *(uint8_t*)0x7fff001fedf6 = t243;
    *(uint8_t*)0x7fff001fedf5 = t244;
    *(uint8_t*)0x7fff001fedf4 = t245;
    *(uint8_t*)0x7fff001fedf3 = t246;
    *(uint8_t*)0x7fff001fedf2 = t247;
    *(uint8_t*)0x7fff001fedf1 = t248;
    *(uint64_t*)0x7fff001fedf0 = v6511;

    // 0x180e94af4: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t249;
    *(uint8_t*)0x7fff001feebe = t250;
    *(uint8_t*)0x7fff001feebd = t251;
    *(uint8_t*)0x7fff001feebc = t252;
    *(uint8_t*)0x7fff001feebb = t253;
    *(uint8_t*)0x7fff001feeba = t254;
    *(uint8_t*)0x7fff001feeb9 = t255;
    *(uint64_t*)0x7fff001feeb8 = v6702;

    // 0x180e94bce: mov qword ptr [rdx + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6971;

    // 0x180e94bf4: mov qword ptr [rdx + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t256;
    *(uint8_t*)0x7fff001feee6 = t257;
    *(uint8_t*)0x7fff001feee5 = t258;
    *(uint8_t*)0x7fff001feee4 = t259;
    *(uint8_t*)0x7fff001feee3 = t260;
    *(uint8_t*)0x7fff001feee2 = t261;
    *(uint8_t*)0x7fff001feee1 = t262;
    *(uint64_t*)0x7fff001feee0 = v7024;

    // 0x180e94cb2: mov qword ptr [rdx + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t263;
    *(uint8_t*)0x7fff001fef0e = t264;
    *(uint8_t*)0x7fff001fef0d = t265;
    *(uint8_t*)0x7fff001fef0c = t266;
    *(uint8_t*)0x7fff001fef0b = t267;
    *(uint8_t*)0x7fff001fef0a = t268;
    *(uint8_t*)0x7fff001fef09 = t269;
    *(uint64_t*)0x7fff001fef08 = v7275;

    // 0x180e94cbd: mov qword ptr [rdx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t270;
    *(uint8_t*)0x7fff001fef36 = t271;
    *(uint8_t*)0x7fff001fef35 = t272;
    *(uint8_t*)0x7fff001fef34 = t273;
    *(uint8_t*)0x7fff001fef33 = t274;
    *(uint8_t*)0x7fff001fef32 = t275;
    *(uint8_t*)0x7fff001fef31 = t276;
    *(uint64_t*)0x7fff001fef30 = v7294;

    // 0x180e94d12: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7394;

    // 0x1803d9a6d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1803d9a72;

    // 0x1803d9a7a: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1803d9a7f;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t277;
    *(uint8_t*)0x7fff001feff6 = t278;
    *(uint8_t*)0x7fff001feff5 = t279;
    *(uint8_t*)0x7fff001feff4 = t280;
    *(uint8_t*)0x7fff001feff3 = t281;
    *(uint8_t*)0x7fff001feff2 = t282;
    *(uint8_t*)0x7fff001feff1 = t283;
    *(uint64_t*)0x7fff001feff0 = v7679;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t284;
    *(uint8_t*)0x7fff001fefee = t285;
    *(uint8_t*)0x7fff001fefed = t286;
    *(uint8_t*)0x7fff001fefec = t287;
    *(uint8_t*)0x7fff001fefeb = t288;
    *(uint8_t*)0x7fff001fefea = t289;
    *(uint8_t*)0x7fff001fefe9 = t290;
    *(uint64_t*)0x7fff001fefe8 = v7637;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t291;
    *(uint8_t*)0x7fff001fefe6 = t292;
    *(uint8_t*)0x7fff001fefe5 = t293;
    *(uint8_t*)0x7fff001fefe4 = t294;
    *(uint8_t*)0x7fff001fefe3 = t295;
    *(uint8_t*)0x7fff001fefe2 = t296;
    *(uint8_t*)0x7fff001fefe1 = t297;
    *(uint64_t*)0x7fff001fefe0 = v7671;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7665;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t298;
```

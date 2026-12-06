# Devirtualized pseudocode — chain driver_14048e8ff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048e8ff` |
| seed | `0xe1a16e7b7184cf0e` |
| insns_emulated | `4000` |
| expected_insns | `5548` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142477d8c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3620 |
| raw mem_writes | 2433 |
| stmts after lifting | 6053 |
| constant-only writes before fold | 4574 |
| constant-only writes after fold  | 4574 |
| byte-stores coalesced | 248 |
| stmts killed by DCE | 3270 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0xabd7df72be9c99a0
   rcx = 0x0
   rdx = 0x8
   r12 = 0x7fff001fed60
   r13 = 0x7fff001fed68
   rsp = 0x7fff001febf0
   rip = 0x142477d8f
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2855)
    t2 = zext<?>(v2858)
    t3 = zext<?>(v2890)
    t4 = zext<?>(v2893)
    t5 = (v2903 >> 0x1f)
    t6 = zext<?>(v2925)
    t7 = zext<?>(v2941)
    t8 = zext<?>(v3028)
    t9 = zext<?>(v3044)
   t10 = (v3029 << 0x1f)
   t11 = (v2905 >> 0x3e)
   t12 = concat(extract<63:8>(v2942), (((~(v3101) & ~(v3105)) == 1) ? 0x1 : 0x0))
   t13 = concat(extract<63:8>(v3045), 0x1)
   t14 = concat(0x0, (((~(v3101) & ~(v3105)) == 1) ? 0x1 : 0x0))
   t15 = (v3059 + v2901)
   t16 = zext<?>(v3140)
   t17 = zext<?>(v3144)
   t18 = (v3145 << 0x3e)
   t19 = (v3132 & v3154)
   t20 = (v3156 - v3203)
   t21 = (v3205 + v3147)
   t22 = (v3648 ^ v3557)
   t23 = zext<?>(v4080)
   t24 = zext<?>(v4083)
   t25 = zext<?>(v4093)
   t26 = zext<?>(v4111)
   t27 = (v4112 << 0x1f)
   t28 = (v4094 | v4122)
   t29 = zext<?>(v4136)
   t30 = concat(0x0, (((((~(v3101) & ~(v3105)) == 1) ? 0x1 : 0x0) + extract<7:0>(v3091)) + zext<?>(v4146)))
   t31 = zext<?>(v4161)
   t32 = (v4162 << 0x3e)
   t33 = (v4129 & v4171)
   t34 = (v4173 - v3817)
   t35 = (v4180 + v4164)
   t36 = (v15654 - v15656)
   t37 = (v21848 - v21850)
   t38 = (v22384 - v22380)
   t39 = (v23033 ^ v22380)
   t40 = -(v23057)
   t41 = (v23115 + v23096)
   t42 = extract<63:56>(v2048)
   t43 = extract<55:48>(v2048)
   t44 = extract<47:40>(v2048)
   t45 = extract<39:32>(v2048)
   t46 = extract<31:24>(v2048)
   t47 = extract<23:16>(v2048)
   t48 = extract<15:8>(v2048)
   t49 = extract<63:56>(v2050)
   t50 = extract<55:48>(v2050)
   t51 = extract<47:40>(v2050)
   t52 = extract<39:32>(v2050)
   t53 = extract<31:24>(v2050)
   t54 = extract<23:16>(v2050)
   t55 = extract<15:8>(v2050)
   t56 = extract<63:56>(v2054)
   t57 = extract<55:48>(v2054)
   t58 = extract<47:40>(v2054)
   t59 = extract<39:32>(v2054)
   t60 = extract<31:24>(v2054)
   t61 = extract<23:16>(v2054)
   t62 = extract<15:8>(v2054)
   t63 = extract<63:56>(v2058)
   t64 = extract<55:48>(v2058)
   t65 = extract<47:40>(v2058)
   t66 = extract<39:32>(v2058)
   t67 = extract<31:24>(v2058)
   t68 = extract<23:16>(v2058)
   t69 = extract<15:8>(v2058)
   t70 = extract<63:56>(v2056)
   t71 = extract<55:48>(v2056)
   t72 = extract<47:40>(v2056)
   t73 = extract<39:32>(v2056)
   t74 = extract<31:24>(v2056)
   t75 = extract<23:16>(v2056)
   t76 = extract<15:8>(v2056)
   t77 = extract<63:56>(v2051)
   t78 = extract<55:48>(v2051)
   t79 = extract<47:40>(v2051)
   t80 = extract<39:32>(v2051)
   t81 = extract<31:24>(v2051)
   t82 = extract<23:16>(v2051)
   t83 = extract<15:8>(v2051)
   t84 = extract<63:56>(v2053)
   t85 = extract<55:48>(v2053)
   t86 = extract<47:40>(v2053)
   t87 = extract<39:32>(v2053)
   t88 = extract<31:24>(v2053)
   t89 = extract<23:16>(v2053)
   t90 = extract<15:8>(v2053)
   t91 = extract<63:56>(v2055)
   t92 = extract<55:48>(v2055)
   t93 = extract<47:40>(v2055)
   t94 = extract<39:32>(v2055)
   t95 = extract<31:24>(v2055)
   t96 = extract<23:16>(v2055)
   t97 = extract<15:8>(v2055)
   t98 = extract<63:56>(v2057)
   t99 = extract<55:48>(v2057)
  t100 = extract<47:40>(v2057)
  t101 = extract<39:32>(v2057)
  t102 = extract<31:24>(v2057)
  t103 = extract<23:16>(v2057)
  t104 = extract<15:8>(v2057)
  t105 = extract<63:56>(v2403)
  t106 = extract<55:48>(v2403)
  t107 = extract<47:40>(v2403)
  t108 = extract<39:32>(v2403)
  t109 = extract<31:24>(v2403)
  t110 = extract<23:16>(v2403)
  t111 = extract<15:8>(v2403)
  t112 = extract<63:56>(v2059)
  t113 = extract<55:48>(v2059)
  t114 = extract<47:40>(v2059)
  t115 = extract<39:32>(v2059)
  t116 = extract<31:24>(v2059)
  t117 = extract<23:16>(v2059)
  t118 = extract<15:8>(v2059)
  t119 = extract<63:56>(v2049)
  t120 = extract<55:48>(v2049)
  t121 = extract<47:40>(v2049)
  t122 = extract<39:32>(v2049)
  t123 = extract<31:24>(v2049)
  t124 = extract<23:16>(v2049)
  t125 = extract<15:8>(v2049)
  t126 = extract<31:0>(v2851)
  t127 = (v2855 & 0x7fffffff)
  t128 = (v2890 & 0x7fffffff)
  t129 = extract<63:56>(v2851)
  t130 = extract<55:48>(v2851)
  t131 = extract<47:40>(v2851)
  t132 = extract<39:32>(v2851)
  t133 = extract<31:24>(v2851)
  t134 = extract<23:16>(v2851)
  t135 = extract<15:8>(v2851)
  t136 = extract<31:0>(v2918)
  t137 = extract<63:56>(v2918)
  t138 = extract<55:48>(v2918)
  t139 = extract<47:40>(v2918)
  t140 = extract<39:32>(v2918)
  t141 = extract<31:24>(v2918)
  t142 = extract<23:16>(v2918)
  t143 = extract<15:8>(v2918)
  t144 = (v2925 & 0x7fffffff)
  t145 = extract<63:56>(v2901)
  t146 = extract<55:48>(v2901)
  t147 = extract<47:40>(v2901)
  t148 = extract<39:32>(v2901)
  t149 = extract<31:24>(v2893)
  t150 = extract<23:16>(v2893)
  t151 = extract<15:8>(v2893)
  t152 = extract<31:0>(v2928)
  t153 = (v3028 & 0x7fffffff)
  t154 = extract<31:24>(v3044)
  t155 = extract<23:16>(v3044)
  t156 = extract<15:8>(v3044)
  t157 = (v2941 - v3044)
  t158 = extract<31:0>((v3125 + v3091))
  t159 = extract<7:0>((v3125 + v3091))
  t160 = zext<?>(v3143)
  t161 = extract<63:56>(v3544)
  t162 = extract<55:48>(v3544)
  t163 = extract<47:40>(v3544)
  t164 = extract<39:32>(v3544)
  t165 = extract<31:24>(v3544)
  t166 = extract<23:16>(v3544)
  t167 = extract<15:8>(v3544)
  t168 = extract<63:56>(v3557)
  t169 = extract<55:48>(v3557)
  t170 = extract<47:40>(v3557)
  t171 = extract<39:32>(v3557)
  t172 = extract<31:24>(v3557)
  t173 = extract<23:16>(v3557)
  t174 = extract<15:8>(v3557)
  t175 = extract<63:56>(v3622)
  t176 = extract<55:48>(v3622)
  t177 = extract<47:40>(v3622)
  t178 = extract<39:32>(v3622)
  t179 = extract<31:24>(v3622)
  t180 = extract<23:16>(v3622)
  t181 = extract<15:8>(v3622)
  t182 = extract<63:56>(v3799)
  t183 = extract<55:48>(v3799)
  t184 = extract<47:40>(v3799)
  t185 = extract<39:32>(v3799)
  t186 = extract<31:24>(v3799)
  t187 = extract<23:16>(v3799)
  t188 = extract<15:8>(v3799)
  t189 = extract<31:0>(v4076)
  t190 = (v4080 + 0x1)
  t191 = (v4083 & 0x7fffffff)
  t192 = (v4093 - v2893)
  t193 = (extract<31:0>(v2918) + zext<?>(v4103))
  t194 = (v4111 & 0x7fffffff)
  t195 = (v4136 - v3044)
  t196 = (((((~(v3101) & ~(v3105)) == 1) ? 0x1 : 0x0) + extract<7:0>(v3091)) + zext<?>(v4146))
  t197 = zext<?>(v4160)
  t198 = extract<63:56>(v15681)
  t199 = extract<55:48>(v15681)
  t200 = extract<47:40>(v15681)
  t201 = extract<39:32>(v15681)
  t202 = extract<31:24>(v15681)
  t203 = extract<23:16>(v15681)
  t204 = extract<15:8>(v15681)
  t205 = extract<63:56>(v15757)
  t206 = extract<55:48>(v15757)
  t207 = extract<47:40>(v15757)
  t208 = extract<39:32>(v15757)
  t209 = extract<31:24>(v15757)
  t210 = extract<23:16>(v15757)
  t211 = extract<15:8>(v15757)
  t212 = extract<63:56>(v22105)
  t213 = extract<55:48>(v22105)
  t214 = extract<47:40>(v22105)
  t215 = extract<39:32>(v22105)
  t216 = extract<31:24>(v22105)
  t217 = extract<23:16>(v22105)
  t218 = extract<15:8>(v22105)
  t219 = extract<63:56>(v22118)
  t220 = extract<55:48>(v22118)
  t221 = extract<47:40>(v22118)
  t222 = extract<39:32>(v22118)
  t223 = extract<31:24>(v22118)
  t224 = extract<23:16>(v22118)
  t225 = extract<15:8>(v22118)
  t226 = extract<63:56>(v21866)
  t227 = extract<55:48>(v21866)
  t228 = extract<47:40>(v21866)
  t229 = extract<39:32>(v21866)
  t230 = extract<31:24>(v21866)
  t231 = extract<23:16>(v21866)
  t232 = extract<15:8>(v21866)
  t233 = extract<63:56>(v22353)
  t234 = extract<55:48>(v22353)
  t235 = extract<47:40>(v22353)
  t236 = extract<39:32>(v22353)
  t237 = extract<31:24>(v22353)
  t238 = extract<23:16>(v22353)
  t239 = extract<15:8>(v22353)
  t240 = extract<63:56>(v23033)
  t241 = extract<55:48>(v23033)
  t242 = extract<47:40>(v23033)
  t243 = extract<39:32>(v23033)
  t244 = extract<31:24>(v23033)
  t245 = extract<23:16>(v23033)
  t246 = extract<15:8>(v23033)
  t247 = extract<63:56>(v22380)
  t248 = extract<55:48>(v22380)
  t249 = extract<47:40>(v22380)
  t250 = extract<39:32>(v22380)
  t251 = extract<31:24>(v22380)
  t252 = extract<23:16>(v22380)
  t253 = extract<15:8>(v22380)
  t254 = extract<63:56>(v23057)
  t255 = extract<55:48>(v23057)
  t256 = extract<47:40>(v23057)
  t257 = extract<39:32>(v23057)
  t258 = extract<31:24>(v23057)
  t259 = extract<23:16>(v23057)
  t260 = extract<15:8>(v23057)
  t261 = extract<63:56>(v23096)
  t262 = extract<55:48>(v23096)
  t263 = extract<47:40>(v23096)
  t264 = extract<39:32>(v23096)
  t265 = extract<31:24>(v23096)
  t266 = extract<23:16>(v23096)
  t267 = extract<15:8>(v23096)
  t268 = extract<63:56>(v23117)
  t269 = extract<55:48>(v23117)
  t270 = extract<47:40>(v23117)
  t271 = extract<39:32>(v23117)
  t272 = extract<31:24>(v23117)
  t273 = extract<23:16>(v23117)
  t274 = extract<15:8>(v23117)
  t275 = extract<63:56>(v23390)
  t276 = extract<55:48>(v23390)
  t277 = extract<47:40>(v23390)
  t278 = extract<39:32>(v23390)
  t279 = extract<31:24>(v23390)
  t280 = extract<23:16>(v23390)
  t281 = extract<15:8>(v23390)
  t282 = extract<63:56>(v23442)
  t283 = extract<55:48>(v23442)
  t284 = extract<47:40>(v23442)
  t285 = extract<39:32>(v23442)
  t286 = extract<31:24>(v23442)
  t287 = extract<23:16>(v23442)
  t288 = extract<15:8>(v23442)
  t289 = extract<63:56>(v23481)
  t290 = extract<55:48>(v23481)
  t291 = extract<47:40>(v23481)
  t292 = extract<39:32>(v23481)
  t293 = extract<31:24>(v23481)
  t294 = extract<23:16>(v23481)
  t295 = extract<15:8>(v23481)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428f56a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fe0152: mov rbp, rsp
    rbp = v2770;

    // 0x140fe015c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140fe0164: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x140fe0198: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140fe01a6: mov edi, eax
    rdi = t1;

    // 0x140fe01a8: and edi, r9d
    rdi = t2;

    // 0x140fe01c8: lea ecx, [rax + rsi]
    rcx = t3;

    // 0x140fe01cb: and ecx, r9d
    rcx = t4;

    // 0x140fe01ce: mov r11, rcx
    r11 = v2894;

    // 0x140fe01d1: mov r10, rax
    r10 = v2851;

    // 0x140fe01d4: mov r8, rax
    r8 = v2851;

    // 0x140fe01de: shr r10, 0x1f
    r10 = t5;

    // 0x140fe01e2: mov ecx, r10d
    rcx = t6;

    // 0x140fe01e5: mov r14, r10
    r14 = v2918;

    // 0x140fe01ec: and ecx, r9d
    rcx = t7;

    // 0x140fe01ef: mov r10, rsi
    r10 = v2870;

    // 0x140fe0225: lea r9d, [rdi + r14]
    r9 = t8;

    // 0x140fe022d: mov r10d, r9d
    r10 = t8;

    // 0x140fe0230: and r10d, eax
    r10 = t9;

    // 0x140fe0237: shl r9, 0x1f
    r9 = t10;

    // 0x140fe023b: shr r8, 0x3e
    r8 = t11;

    // 0x140fe024a: add r8b, sil
    r8 = v3066;

    // 0x140fe0250: seta cl
    rcx = t12;

    // 0x140fe0259: sete r10b
    r10 = t13;

    // 0x140fe0260: or bl, cl
    rbx = t14;

    // 0x140fe0262: add r9, r11
    r9 = t15;

    // 0x140fe0265: lea ecx, [rbx + r8]
    rcx = t16;

    // 0x140fe0269: movzx r11d, cl
    r11 = t17;

    // 0x140fe026d: shl r11, 0x3e
    r11 = t18;

    // 0x140fe027b: and r9, rcx
    r9 = t19;

    // 0x140fe0288: mov r15, rdx
    r15 = v2792;

    // 0x140fe028b: xor r15, r14
    r15 = v3163;

    // 0x140fe0292: mov rcx, r15
    rcx = v3174;

    // 0x140fe0299: mov r10, r15
    r10 = v3174;

    // 0x140fe02aa: sub r9, rdi
    r9 = t20;

    // 0x140fe02ad: add r9, r11
    r9 = t21;

    // 0x140fe02c1: mov r14, rdx
    r14 = v2792;

    // 0x140fe02c4: xor r14, r11
    r14 = v3232;

    // 0x140fe02cb: mov rcx, r14
    rcx = v3243;

    // 0x140fe02d2: mov r15, r14
    r15 = v3243;

    // 0x140fe02e6: mov rsi, r12
    rsi = v2673;

    // 0x140fe02f3: mov r13, rdx
    r13 = v2792;

    // 0x140fe02f6: xor r13, r12
    r13 = v3292;

    // 0x140fe02fd: mov rcx, r13
    rcx = v3303;

    // 0x140fe0304: mov r14, r13
    r14 = v3303;

    // 0x140fe032f: mov r12, rdx
    r12 = v2792;

    // 0x140fe0339: xor r12, r15
    r12 = v3360;

    // 0x140fe0340: mov rcx, r12
    rcx = v3382;

    // 0x140fe0347: mov r13, r12
    r13 = v3382;

    // 0x140fe038e: xor rdx, r15
    rdx = v3467;

    // 0x140fe0395: mov rcx, rdx
    rcx = v3476;

    // 0x140fe039c: mov r13, rdx
    r13 = v3476;

    // 0x140fe03c4: mov rdx, rsi
    rdx = v3290;

    // 0x140fe03c7: mov rcx, qword ptr [rsi + 8]
    rcx = v2048;

    // 0x140fe03d2: mov rsi, qword ptr [rsi + 0x88]
    rsi = v2058;

    // 0x140fe03e0: mov rcx, qword ptr [rdx + 0xa8]
    rcx = v2315;

    // 0x140fe03eb: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2390;

    // 0x140fe0415: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x140fe042a: mov r15, qword ptr [rdx]
    r15 = v2710;

    // 0x140fe042d: mov rdx, qword ptr [rdx + 0x120]
    rdx = v2057;

    // 0x140fe0443: mov rax, rcx
    rax = v3650;

    // 0x140fe0446: mov r13, rcx
    r13 = v3650;

    // 0x140fe0449: xor rax, r9
    rax = v3652;

    // 0x140fe0450: mov rcx, rax
    rcx = v3665;

    // 0x140fe0457: mov r10, rax
    r10 = v3665;

    // 0x140fe0476: mov rax, r10
    rax = v3723;

    // 0x140fe0483: mov r10, r13
    r10 = v3656;

    // 0x140fe0486: xor r10, r9
    r10 = v3729;

    // 0x140fe048d: mov rcx, r10
    rcx = v3740;

    // 0x140fe0494: mov r11, r10
    r11 = v3740;

    // 0x140fe04a5: add r15, r12
    r15 = v3646;

    // 0x140fe04af: xor rdx, rsi
    rdx = t22;

    // 0x140fe04c0: mov r9, r10
    r9 = v3817;

    // 0x140fe04f3: mov r14, r13
    r14 = v3656;

    // 0x140fe04f6: xor r14, r11
    r14 = v3866;

    // 0x140fe04fd: mov rcx, r14
    rcx = v3888;

    // 0x140fe0504: mov r15, r14
    r15 = v3888;

    // 0x140fe0547: mov r14, r13
    r14 = v3656;

    // 0x140fe054a: xor r14, r11
    r14 = v3974;

    // 0x140fe0551: mov rcx, r14
    rcx = v3985;

    // 0x140fe0558: mov r15, r14
    r15 = v3985;

    // 0x140fe0593: mov rdx, qword ptr [rbp - 0x218]
    rdx = v2851;

    // 0x140fe059a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2870;

    // 0x140fe05a1: lea r11d, [rdx + rsi]
    r11 = t23;

    // 0x140fe05a5: inc r11d
    r11 = t24;

    // 0x140fe05ad: and r11d, eax
    r11 = t25;

    // 0x140fe05b4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3026;

    // 0x140fe05b8: adc esi, dword ptr [rbp - 0x10]
    rsi = t26;

    // 0x140fe05bb: mov edx, esi
    rdx = t26;

    // 0x140fe05bd: shl rsi, 0x1f
    rsi = t27;

    // 0x140fe05c1: or r11, rsi
    r11 = t28;

    // 0x140fe05c4: and edx, eax
    rdx = t29;

    // 0x140fe05c9: adc bl, r8b
    rbx = t30;

    // 0x140fe05cc: movzx eax, bl
    rax = t31;

    // 0x140fe05cf: shl rax, 0x3e
    rax = t32;

    // 0x140fe05dd: and r11, rdx
    r11 = t33;

    // 0x140fe05e0: sub r11, r10
    r11 = t34;

    // 0x140fe05e3: add r11, rax
    r11 = t35;

    // 0x140fe05ea: add r11, r9
    r11 = v3821;

    // 0x140fe05ed: mov r8, qword ptr [rbp - 0x48]
    r8 = v2838;

    // 0x140fe05f5: mov rsi, rdi
    rsi = v3203;

    // 0x140fe05f8: movdqu xmm0, xmmword ptr [r11 + rdi]
    zmm0 = 0x0;

    // 0x140fe05fe: mov r11, qword ptr [rbp - 0x80]
    r11 = v3570;

    // 0x140fe0602: mov rax, r11
    rax = v4218;

    // 0x140fe0612: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2794;

    // 0x140fe062d: add rdx, r9
    rdx = v3821;

    // 0x140fe0670: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x140fe067a: mov rcx, rdx
    rcx = v4352;

    // 0x140fe068e: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x140fe0693: mov rcx, r13
    rcx = v4363;

    // 0x140fe06a1: mov rcx, rdx
    rcx = v4352;

    // 0x140fe06a4: mov r14, rdx
    r14 = v4352;

    // 0x140fe06b8: mov rdx, r9
    rdx = v4425;

    // 0x140fe06c8: mov rdx, r8
    rdx = v4458;

    // 0x140fe06d1: mov rsi, rcx
    rsi = v4469;

    // 0x140fe06e0: mov rcx, r13
    rcx = v4363;

    // 0x140fe06ee: mov rcx, r9
    rcx = v4425;

    // 0x140fe06f6: mov r10, r8
    r10 = v4458;

    // 0x140fe06fd: mov r8, r9
    r8 = v4425;

    // 0x140fe0756: mov r8, r14
    r8 = v4405;

    // 0x140fe075d: mov rsi, r13
    rsi = v4363;

    // 0x140fe0760: mov rdi, r13
    rdi = v4363;

    // 0x140fe076e: mov rdi, r10
    rdi = v4534;

    // 0x140fe0775: mov r13, qword ptr [rbp - 0x70]
    r13 = v4425;

    // 0x140fe0779: mov r14, r13
    r14 = v4735;

    // 0x140fe078e: mov r10, qword ptr [rbp - 0x18]
    r10 = v4586;

    // 0x140fe07a2: mov r14, r10
    r14 = v4767;

    // 0x140fe07ce: mov r12, r13
    r12 = v4735;

    // 0x140fe07d7: mov r13, rsi
    r13 = v4704;

    // 0x140fe07fc: mov rdi, rax
    rdi = v4940;

    // 0x140fe07ff: xor rdi, rsi
    rdi = v4942;

    // 0x140fe0806: mov rcx, rdi
    rcx = v4953;

    // 0x140fe080d: mov rdx, rdi
    rdx = v4953;

    // 0x140fe0828: mov r8, rax
    r8 = v4940;

    // 0x140fe082b: xor r8, rsi
    r8 = v4993;

    // 0x140fe0832: mov rcx, r8
    rcx = v5004;

    // 0x140fe0839: mov rdi, r8
    rdi = v5004;

    // 0x140fe0840: shr rdi, cl
    rdi = v5019;

    // 0x140fe0857: mov r9, rax
    r9 = v4940;

    // 0x140fe085a: xor r9, r8
    r9 = v5051;

    // 0x140fe0861: mov rcx, r9
    rcx = v5062;

    // 0x140fe0868: mov rsi, r9
    rsi = v5062;

    // 0x140fe0893: xor rax, rdi
    rax = v5118;

    // 0x140fe089a: mov rcx, rax
    rcx = v5127;

    // 0x140fe08a1: mov r8, rax
    r8 = v5127;

    // 0x140fe08b8: or rcx, r11
    rcx = v5093;

    // 0x140fe08d2: or rax, rcx
    rax = v5165;

    // 0x140fe090a: mov r9, r13
    r9 = v4895;

    // 0x140fe0913: mov r13, r12
    r13 = v4883;

    // 0x140fe0960: mov r12, r9
    r12 = v5290;

    // 0x140fe09ce: mov rdx, r13
    rdx = v5301;

    // 0x140fe09da: mov rdi, r12
    rdi = v5431;

    // 0x140fe0a01: mov rsi, r13
    rsi = v5301;

    // 0x140fe0a0d: mov r8, r12
    r8 = v5431;

    // 0x140fe0a5d: mov r9, r13
    r9 = v5301;

    // 0x140fe0a64: mov r11, r12
    r11 = v5431;

    // 0x140fe0ace: mov rcx, r13
    rcx = v5301;

    // 0x140fe0ad5: mov rdx, r12
    rdx = v5431;

    // 0x140fe0ae3: mov rdi, rax
    rdi = v6062;

    // 0x140fe0b00: mov rsi, r13
    rsi = v5301;

    // 0x140fe0b07: mov rcx, r12
    rcx = v5431;

    // 0x140fe0b57: mov r8, r13
    r8 = v5301;

    // 0x140fe0b5e: mov r9, r12
    r9 = v5431;

    // 0x140fe0bc4: mov rax, r13
    rax = v5301;

    // 0x140fe0bd2: mov r8, qword ptr [rbp - 0x30]
    r8 = v4458;

    // 0x140fe0bd6: mov rcx, r8
    rcx = v6471;

    // 0x140fe0bdd: mov r15, r12
    r15 = v5431;

    // 0x140fe0be0: mov rax, r12
    rax = v5431;

    // 0x140fe0bee: mov r11, qword ptr [rbp - 0x28]
    r11 = v4352;

    // 0x140fe0bf2: mov rdx, r11
    rdx = v6504;

    // 0x140fe0c03: mov rcx, rax
    rcx = v6538;

    // 0x140fe0c11: or r10, rcx
    r10 = v6542;

    // 0x140fe0c14: mov rcx, r13
    rcx = v5301;

    // 0x140fe0c17: mov r12, r13
    r12 = v5301;

    // 0x140fe0c25: mov rsi, r8
    rsi = v6471;

    // 0x140fe0c28: mov r14, r8
    r14 = v6471;

    // 0x140fe0c2f: mov rcx, r15
    rcx = v6482;

    // 0x140fe0c44: mov rcx, r11
    rcx = v6504;

    // 0x140fe0c84: mov r9, rax
    r9 = v6723;

    // 0x140fe0c9f: or r10, r9
    r10 = v6745;

    // 0x140fe0ca2: mov rax, r12
    rax = v6569;

    // 0x140fe0cad: mov r9, r14
    r9 = v6591;

    // 0x140fe0cbc: mov r14, r11
    r14 = v6504;

    // 0x140fe0d18: mov rcx, rax
    rcx = v6971;

    // 0x140fe0d33: or r10, rcx
    r10 = v6986;

    // 0x140fe0d41: mov r13, qword ptr [rbp - 0x170]
    r13 = v6482;

    // 0x140fe0d5b: mov rsi, rdx
    rsi = v7072;

    // 0x140fe0d76: or r10, rsi
    r10 = v7076;

    // 0x140fe0d79: mov rsi, r12
    rsi = v6569;

    // 0x140fe0d7c: mov rbx, r12
    rbx = v6569;

    // 0x140fe0d8a: mov r8, r13
    r8 = v7038;

    // 0x140fe0de1: or r10, rax
    r10 = v7232;

    // 0x140fe0de8: mov r14, r13
    r14 = v7038;

    // 0x140fe0e5e: or r10, rax
    r10 = v7431;

    // 0x140fe0e61: mov r8, qword ptr [rbp - 0x28]
    r8 = v4352;

    // 0x140fe0e65: mov rcx, r8
    rcx = v7465;

    // 0x140fe0e6c: mov r9, qword ptr [rbp - 0x30]
    r9 = v4458;

    // 0x140fe0e70: mov rdx, r9
    rdx = v7476;

    // 0x140fe0e7c: mov rcx, rax
    rcx = v7495;

    // 0x140fe0e7f: mov rdi, rax
    rdi = v7495;

    // 0x140fe0e9a: or r10, rcx
    r10 = v7512;

    // 0x140fe0ea2: mov rsi, r8
    rsi = v7465;

    // 0x140fe0ea5: mov r11, r8
    r11 = v7465;

    // 0x140fe0eac: mov rcx, r9
    rcx = v7476;

    // 0x140fe0eeb: or r10, r8
    r10 = v7642;

    // 0x140fe0efb: mov r8, r11
    r8 = v7552;

    // 0x140fe0f09: mov r11, qword ptr [rbp - 0x18]
    r11 = v4586;

    // 0x140fe0f69: or r10, rcx
    r10 = v7852;

    // 0x140fe0f6c: mov r12, qword ptr [rbp - 0x70]
    r12 = v4425;

    // 0x140fe0f7a: mov rcx, r14
    rcx = v7887;

    // 0x140fe0f8e: or r10, rcx
    r10 = v7891;

    // 0x140fe0fe0: or r10, rdi
    r10 = v8021;

    // 0x140fe105b: or r10, rax
    r10 = v8233;

    // 0x140fe1068: mov rdx, r10
    rdx = v8249;

    // 0x140fe106b: xor rdx, rax
    rdx = v8256;

    // 0x140fe1072: mov rcx, rdx
    rcx = v8267;

    // 0x140fe1079: mov rdi, rdx
    rdi = v8267;

    // 0x140fe1094: mov rsi, r10
    rsi = v8249;

    // 0x140fe1097: xor rsi, rax
    rsi = v8307;

    // 0x140fe109e: mov rcx, rsi
    rcx = v8318;

    // 0x140fe10a5: mov rdx, rsi
    rdx = v8318;

    // 0x140fe10d0: mov rdi, r10
    rdi = v8249;

    // 0x140fe10d3: xor rdi, rax
    rdi = v8374;

    // 0x140fe10da: mov rcx, rdi
    rcx = v8385;

    // 0x140fe10e1: mov r8, rdi
    r8 = v8385;

    // 0x140fe110c: xor r10, rdi
    r10 = v8441;

    // 0x140fe1113: mov rcx, r10
    rcx = v8450;

    // 0x140fe111a: mov r8, r10
    r8 = v8450;

    // 0x140fe113e: or rsi, qword ptr [rbp - 0x1e0]
    rsi = v8367;

    // 0x140fe114f: mov r15, qword ptr [rbp - 0x30]
    r15 = v4458;

    // 0x140fe1153: mov rdi, r15
    rdi = v8538;

    // 0x140fe115e: mov r11, qword ptr [rbp - 0x28]
    r11 = v4352;

    // 0x140fe1162: mov rcx, r11
    rcx = v8558;

    // 0x140fe116c: mov r9, rdi
    r9 = v8569;

    // 0x140fe117b: mov rdi, r15
    rdi = v8538;

    // 0x140fe1185: mov r10, rdi
    r10 = v8607;

    // 0x140fe118c: mov rdi, r11
    rdi = v8558;

    // 0x140fe11c9: mov r9, r15
    r9 = v8538;

    // 0x140fe123b: mov r10, qword ptr [rbp - 0x70]
    r10 = v4425;

    // 0x140fe1268: mov r12, r10
    r12 = v8920;

    // 0x140fe1329: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4440;

    // 0x140fe132d: mov rax, qword ptr [rbp - 0x98]
    rax = v4385;

    // 0x140fe134f: mov rax, rsi
    rax = v9309;

    // 0x140fe1356: mov rsi, rax
    rsi = v9369;

    // 0x140fe136f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4549;

    // 0x140fe1379: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4507;

    // 0x140fe1411: mov r11, qword ptr [rbp - 0x30]
    r11 = v4458;

    // 0x140fe141b: mov r15, qword ptr [rbp - 0x28]
    r15 = v4352;

    // 0x140fe142d: mov rdi, rcx
    rdi = v9695;

    // 0x140fe1506: mov r9, r11
    r9 = v9665;

    // 0x140fe1517: mov rax, rsi
    rax = v10097;

    // 0x140fe151e: or rdx, rax
    rdx = v10101;

    // 0x140fe152b: mov r12, r15
    r12 = v9676;

    // 0x140fe152e: mov r11, r15
    r11 = v9676;

    // 0x140fe153b: mov rax, r9
    rax = v10076;

    // 0x140fe1584: or rdx, r9
    rdx = v10237;

    // 0x140fe1596: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4458;

    // 0x140fe15ff: or rdx, rax
    rdx = v10447;

    // 0x140fe1602: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6486;

    // 0x140fe1609: mov rax, qword ptr [rbp - 0x140]
    rax = v6453;

    // 0x140fe1616: mov rax, rcx
    rax = v10482;

    // 0x140fe1619: mov rdi, rcx
    rdi = v10482;

    // 0x140fe1634: or rdx, rax
    rdx = v10499;

    // 0x140fe1637: mov rcx, rsi
    rcx = v10470;

    // 0x140fe1654: mov r9, qword ptr [rbp - 0x138]
    r9 = v6613;

    // 0x140fe165e: mov r10, qword ptr [rbp - 0x148]
    r10 = v6571;

    // 0x140fe1688: or rdx, rsi
    rdx = v10615;

    // 0x140fe169e: mov rdi, r10
    rdi = v10582;

    // 0x140fe16f9: or rdx, rax
    rdx = v10809;

    // 0x140fe16fc: mov r15, qword ptr [rbp - 0x30]
    r15 = v4458;

    // 0x140fe1709: mov r12, r15
    r12 = v10832;

    // 0x140fe170c: mov r15, qword ptr [rbp - 0x28]
    r15 = v4352;

    // 0x140fe1716: mov r10, r15
    r10 = v10847;

    // 0x140fe1723: mov r9, rsi
    r9 = v10876;

    // 0x140fe173e: or rdx, r9
    rdx = v10880;

    // 0x140fe1789: mov r15, r11
    r15 = v11012;

    // 0x140fe17a4: or rdx, r15
    rdx = v11034;

    // 0x140fe1801: mov rcx, rax
    rcx = v11220;

    // 0x140fe181c: or rdx, rcx
    rdx = v11235;

    // 0x140fe1831: mov rax, rdi
    rax = v11295;

    // 0x140fe1845: or rdx, rax
    rdx = v11299;

    // 0x140fe1899: or rdx, rdi
    rdx = v11432;

    // 0x140fe190f: or rdx, rax
    rdx = v11638;

    // 0x140fe191c: mov r11, rdx
    r11 = v11654;

    // 0x140fe191f: xor r11, rax
    r11 = v11661;

    // 0x140fe1926: mov rcx, r11
    rcx = v11672;

    // 0x140fe192d: mov r9, r11
    r9 = v11672;

    // 0x140fe1941: mov r15, rdx
    r15 = v11654;

    // 0x140fe1944: xor r15, rbx
    r15 = v11701;

    // 0x140fe194b: mov rcx, r15
    rcx = v11712;

    // 0x140fe1952: mov rdi, r15
    rdi = v11712;

    // 0x140fe197a: or rax, qword ptr [rbp - 0x128]
    rax = v8520;

    // 0x140fe198b: mov r11, rdx
    r11 = v11654;

    // 0x140fe198e: xor r11, r9
    r11 = v11786;

    // 0x140fe1995: mov rcx, r11
    rcx = v11797;

    // 0x140fe199c: mov rbx, r11
    rbx = v11797;

    // 0x140fe19c7: xor rdx, r11
    rdx = v11853;

    // 0x140fe19ce: mov rcx, rdx
    rcx = v11862;

    // 0x140fe19d5: mov rbx, rdx
    rbx = v11862;

    // 0x140fe19df: or r9, rax
    r9 = v11779;

    // 0x140fe19fb: or rax, r9
    rax = v11891;

    // 0x140fe1a01: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v4331;

    // 0x140fe1a10: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3570;

    // 0x140fe1a2e: mov rsi, rax
    rsi = v11975;

    // 0x140fe1a3b: mov r10, qword ptr [rbp - 0x40]
    r10 = v2794;

    // 0x140fe1a67: mov r15, qword ptr [rbp - 0x88]
    r15 = v2870;

    // 0x140fe1a6e: mov rdx, r15
    rdx = v12027;

    // 0x140fe1a71: xor rdx, rax
    rdx = v12025;

    // 0x140fe1a78: mov rcx, rdx
    rcx = v12038;

    // 0x140fe1a7f: mov rdi, rdx
    rdi = v12038;

    // 0x140fe1a93: mov r11, r15
    r11 = v12027;

    // 0x140fe1a96: xor r11, r9
    r11 = v12067;

    // 0x140fe1a9d: mov rcx, r11
    rcx = v12078;

    // 0x140fe1aa4: mov rbx, r11
    rbx = v12078;

    // 0x140fe1abc: mov rax, qword ptr [rbp - 0x48]
    rax = v2838;

    // 0x140fe1ad4: mov r13, rax
    r13 = v12129;

    // 0x140fe1ae1: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3701;

    // 0x140fe1ae8: sub rax, r10
    rax = v12168;

    // 0x140fe1b18: mov r9, r15
    r9 = v12027;

    // 0x140fe1b1b: xor r9, rdx
    r9 = v12227;

    // 0x140fe1b22: mov rcx, r9
    rcx = v12238;

    // 0x140fe1b29: mov r11, r9
    r11 = v12238;

    // 0x140fe1b69: mov r9, r15
    r9 = v12027;

    // 0x140fe1b6c: xor r9, rdx
    r9 = v12323;

    // 0x140fe1b73: mov rcx, r9
    rcx = v12334;

    // 0x140fe1b7a: mov r11, r9
    r11 = v12334;

    // 0x140fe1bb4: mov r9, r15
    r9 = v12027;

    // 0x140fe1bb7: xor r9, rdx
    r9 = v12417;

    // 0x140fe1bbe: mov rcx, r9
    rcx = v12428;

    // 0x140fe1bc5: mov rsi, r9
    rsi = v12428;

    // 0x140fe1bd9: mov r11, r10
    r11 = v12170;

    // 0x140fe1bdc: sub rsi, r10
    rsi = v12468;

    // 0x140fe1be3: mov rdx, rsi
    rdx = v12477;

    // 0x140fe1be6: sub rdx, rax
    rdx = v12496;

    // 0x140fe1bf3: mov r9, qword ptr [rbp - 0x90]
    r9 = v3656;

    // 0x140fe1bfa: xor r9, rdi
    r9 = v12506;

    // 0x140fe1c01: mov rcx, r9
    rcx = v12517;

    // 0x140fe1c08: mov rsi, r9
    rsi = v12517;

    // 0x140fe1c3b: mov r12, r13
    r12 = v12166;

    // 0x140fe1c50: add r10, rax
    r10 = v12180;

    // 0x140fe1c57: mov rax, rsi
    rax = v12567;

    // 0x140fe1c5a: sub rax, r11
    rax = v12657;

    // 0x140fe1c64: sub rax, r10
    rax = v12659;

    // 0x140fe1c71: mov r9, r15
    r9 = v12027;

    // 0x140fe1c74: xor r9, rdi
    r9 = v12686;

    // 0x140fe1c7b: mov rcx, r9
    rcx = v12697;

    // 0x140fe1c82: mov rdx, r9
    rdx = v12697;

    // 0x140fe1caa: mov r9, r15
    r9 = v12027;

    // 0x140fe1cad: mov r11, r15
    r11 = v12027;

    // 0x140fe1cb0: xor r9, rax
    r9 = v12747;

    // 0x140fe1cb7: mov rcx, r9
    rcx = v12760;

    // 0x140fe1cbe: mov rdi, r9
    rdi = v12760;

    // 0x140fe1d19: mov r9, r11
    r9 = v12751;

    // 0x140fe1d1c: mov rbx, r11
    rbx = v12751;

    // 0x140fe1d1f: xor r9, rdx
    r9 = v12880;

    // 0x140fe1d26: mov rcx, r9
    rcx = v12893;

    // 0x140fe1d2d: mov r11, r9
    r11 = v12893;

    // 0x140fe1d65: mov r9, rbx
    r9 = v12884;

    // 0x140fe1d68: mov rdx, rbx
    rdx = v12884;

    // 0x140fe1d6b: xor r9, rsi
    r9 = v12966;

    // 0x140fe1d72: mov rcx, r9
    rcx = v12979;

    // 0x140fe1d79: mov r11, r9
    r11 = v12979;

    // 0x140fe1dc1: xor rdx, rax
    rdx = v13078;

    // 0x140fe1dc8: mov rcx, rdx
    rcx = v13087;

    // 0x140fe1dcf: mov r11, rdx
    r11 = v13087;

    // 0x140fe1de3: sub r11, qword ptr [rbp - 0xe0]
    r11 = v13127;

    // 0x140fe1df1: mov rcx, r11
    rcx = v13134;

    // 0x140fe1df4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12638;

    // 0x140fe1df8: sub rcx, rdx
    rcx = v13153;

    // 0x140fe1e02: sub rcx, r13
    rcx = v13157;

    // 0x140fe1e12: mov rax, qword ptr [rbp - 0x10]
    rax = v12587;

    // 0x140fe1e23: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2794;

    // 0x140fe1e34: mov r12, qword ptr [rbp - 0x30]
    r12 = v12567;

    // 0x140fe1e58: mov rax, r12
    rax = v13297;

    // 0x140fe1e5b: sub rax, rdx
    rax = v13316;

    // 0x140fe1e5e: sub rax, r13
    rax = v13318;

    // 0x140fe1e61: sub rax, rdi
    rax = v13326;

    // 0x140fe1e80: mov rax, qword ptr [rbp - 0x1c8]
    rax = v8008;

    // 0x140fe1e96: mov rax, qword ptr [rbp - 0x1c0]
    rax = v8220;

    // 0x140fe1f12: add r14, qword ptr [rbp - 0x2e0]
    r14 = v6542;

    // 0x140fe1f26: add r14, qword ptr [rbp - 0x2d8]
    r14 = v6745;

    // 0x140fe1f3a: add r14, qword ptr [rbp - 0x2c8]
    r14 = v6986;

    // 0x140fe1f41: mov rcx, qword ptr [rbp - 0x280]
    rcx = v9695;

    // 0x140fe1f59: or r14, rcx
    r14 = v13598;

    // 0x140fe1f5c: mov rax, qword ptr [rbp - 0xa0]
    rax = v9827;

    // 0x140fe1f74: or r14, rax
    r14 = v13623;

    // 0x140fe1f77: mov rax, qword ptr [rbp - 0x98]
    rax = v10031;

    // 0x140fe1f8f: or r14, rax
    r14 = v13648;

    // 0x140fe1f92: mov rax, qword ptr [rbp - 0x110]
    rax = v5258;

    // 0x140fe1faa: or r14, rax
    r14 = v13673;

    // 0x140fe1fad: mov rax, qword ptr [rbp - 0x1f0]
    rax = v5367;

    // 0x140fe1fc5: or r14, rax
    r14 = v13698;

    // 0x140fe1fc8: mov rax, qword ptr [rbp - 0x1e8]
    rax = v5583;

    // 0x140fe1fe0: or r14, rax
    r14 = v13723;

    // 0x140fe1fe3: mov rax, qword ptr [rbp - 0x108]
    rax = v6062;

    // 0x140fe1ffb: or r14, rax
    r14 = v13748;

    // 0x140fe1ffe: mov rax, qword ptr [rbp - 0x200]
    rax = v6201;

    // 0x140fe2016: or r14, rax
    r14 = v13773;

    // 0x140fe2019: mov rax, qword ptr [rbp - 0x1f8]
    rax = v6413;

    // 0x140fe2031: or r14, rax
    r14 = v13798;

    // 0x140fe203e: mov rdx, r14
    rdx = v13814;

    // 0x140fe2041: xor rdx, rax
    rdx = v13821;

    // 0x140fe2048: mov rcx, rdx
    rcx = v13832;

    // 0x140fe204f: mov rdi, rdx
    rdi = v13832;

    // 0x140fe2066: mov r11, r14
    r11 = v13814;

    // 0x140fe2069: xor r11, rcx
    r11 = v13868;

    // 0x140fe2070: mov rcx, r11
    rcx = v13879;

    // 0x140fe2077: mov r15, r11
    r15 = v13879;

    // 0x140fe2088: mov rax, qword ptr [rbp - 0x230]
    rax = v11419;

    // 0x140fe2098: mov rcx, qword ptr [rbp - 0x228]
    rcx = v11625;

    // 0x140fe20b3: mov rbx, rsi
    rbx = v13959;

    // 0x140fe20b6: xor rbx, r9
    rbx = v13961;

    // 0x140fe20bd: mov rcx, rbx
    rcx = v13972;

    // 0x140fe20c4: mov r11, rbx
    r11 = v13972;

    // 0x140fe20d8: mov r12, rsi
    r12 = v13959;

    // 0x140fe20db: xor r12, rax
    r12 = v14001;

    // 0x140fe20e2: mov rcx, r12
    rcx = v14012;

    // 0x140fe20e9: mov rdx, r12
    rdx = v14012;

    // 0x140fe2101: mov rax, qword ptr [rbp - 0x288]
    rax = v10224;

    // 0x140fe2111: mov rcx, qword ptr [rbp - 0x270]
    rcx = v10434;

    // 0x140fe2140: mov rax, qword ptr [rbp - 0x2d0]
    rax = v7495;

    // 0x140fe215d: mov rax, qword ptr [rbp - 0x1b8]
    rax = v7629;

    // 0x140fe2172: mov rax, qword ptr [rbp - 0x1b0]
    rax = v7839;

    // 0x140fe217f: mov rax, qword ptr [rbp - 0x278]
    rax = v10482;

    // 0x140fe219c: mov rax, qword ptr [rbp - 0xc8]
    rax = v10602;

    // 0x140fe21b1: mov rax, qword ptr [rbp - 0xb8]
    rax = v10796;

    // 0x140fe21be: mov rax, qword ptr [rbp - 0x2a8]
    rax = v9321;

    // 0x140fe21c9: or r8, rax
    r8 = v14305;

    // 0x140fe21d9: mov rax, qword ptr [rbp - 0x70]
    rax = v9441;

    // 0x140fe21e1: or r8, rax
    r8 = v14330;

    // 0x140fe21f1: mov rax, qword ptr [rbp - 0xd8]
    rax = v9629;

    // 0x140fe21fc: or r8, rax
    r8 = v14355;

    // 0x140fe220c: add r8, qword ptr [rbp - 0xf8]
    r8 = v7076;

    // 0x140fe2220: add r8, qword ptr [rbp - 0xf0]
    r8 = v7232;

    // 0x140fe2234: add r8, qword ptr [rbp - 0x2e8]
    r8 = v7431;

    // 0x140fe2248: add r8, qword ptr [rbp - 0x268]
    r8 = v10880;

    // 0x140fe225c: add r8, qword ptr [rbp - 0x260]
    r8 = v11034;

    // 0x140fe2270: add r8, qword ptr [rbp - 0x258]
    r8 = v11235;

    // 0x140fe228f: or r8, rax
    r8 = v14473;

    // 0x140fe22aa: or r8, rax
    r8 = v14507;

    // 0x140fe22c2: or r8, rax
    r8 = v14523;

    // 0x140fe22c8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v13237;

    // 0x140fe22db: mov r10, r8
    r10 = v14539;

    // 0x140fe22de: xor r10, r9
    r10 = v14561;

    // 0x140fe22e5: mov rcx, r10
    rcx = v14572;

    // 0x140fe22ec: mov rax, r10
    rax = v14572;

    // 0x140fe2315: mov r12, r8
    r12 = v14539;

    // 0x140fe2318: xor r12, r9
    r12 = v14618;

    // 0x140fe231f: mov rcx, r12
    rcx = v14629;

    // 0x140fe2326: mov r10, r12
    r10 = v14629;

    // 0x140fe233d: mov r11, qword ptr [rbp - 0x28]
    r11 = v13344;

    // 0x140fe234d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3701;

    // 0x140fe2354: mov r9, qword ptr [rbp - 0x18]
    r9 = v12638;

    // 0x140fe2358: add rcx, r9
    rcx = v14710;

    // 0x140fe235b: mov r13, qword ptr [rbp - 0x220]
    r13 = v12829;

    // 0x140fe2362: add rcx, r13
    rcx = v14720;

    // 0x140fe2365: add rcx, qword ptr [rbp - 0x58]
    rcx = v13282;

    // 0x140fe2369: add rcx, r11
    rcx = v14686;

    // 0x140fe236c: sub rdi, rcx
    rdi = v14701;

    // 0x140fe238b: mov r9, rsi
    r9 = v13959;

    // 0x140fe238e: xor r9, rdi
    r9 = v14770;

    // 0x140fe2395: mov rcx, r9
    rcx = v14781;

    // 0x140fe239c: mov r12, r9
    r12 = v14781;

    // 0x140fe23d5: mov rdi, rsi
    rdi = v13959;

    // 0x140fe23d8: xor rdi, rax
    rdi = v14852;

    // 0x140fe23df: mov rcx, rdi
    rcx = v14863;

    // 0x140fe23e6: mov r9, rdi
    r9 = v14863;

    // 0x140fe241c: xor rsi, rax
    rsi = v14926;

    // 0x140fe2423: mov rcx, rsi
    rcx = v14935;

    // 0x140fe242a: mov rdi, rsi
    rdi = v14935;

    // 0x140fe2461: mov rdx, r14
    rdx = v13814;

    // 0x140fe2464: xor rdx, rax
    rdx = v15005;

    // 0x140fe246b: mov rcx, rdx
    rcx = v15016;

    // 0x140fe2472: mov rsi, rdx
    rsi = v15016;

    // 0x140fe24b8: mov rdx, r14
    rdx = v13814;

    // 0x140fe24bb: xor rdx, rax
    rdx = v15111;

    // 0x140fe24c2: mov rcx, rdx
    rcx = v15122;

    // 0x140fe24c9: mov rsi, rdx
    rsi = v15122;

    // 0x140fe2504: xor r14, rax
    r14 = v15204;

    // 0x140fe250b: mov rcx, r14
    rcx = v15213;

    // 0x140fe2512: mov rdx, r14
    rdx = v15213;

    // 0x140fe2547: mov rdx, r8
    rdx = v14539;

    // 0x140fe254a: xor rdx, rax
    rdx = v15288;

    // 0x140fe2551: mov rcx, rdx
    rcx = v15299;

    // 0x140fe2558: mov r9, rdx
    r9 = v15299;

    // 0x140fe2596: mov rdx, r8
    rdx = v14539;

    // 0x140fe2599: xor rdx, rax
    rdx = v15388;

    // 0x140fe25a0: mov rcx, rdx
    rcx = v15399;

    // 0x140fe25a7: mov rdi, rdx
    rdi = v15399;

    // 0x140fe25d0: mov rdi, rcx
    rdi = v15470;

    // 0x140fe25e4: xor r8, rax
    r8 = v15485;

    // 0x140fe25eb: mov rcx, r8
    rcx = v15494;

    // 0x140fe25f2: mov rdx, r8
    rdx = v15494;

    // 0x140fe2623: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12638;

    // 0x140fe2627: add rcx, qword ptr [rbp - 0x208]
    rcx = v3780;

    // 0x140fe262e: add rcx, r13
    rcx = v15578;

    // 0x140fe2631: add rcx, qword ptr [rbp - 0x58]
    rcx = v15586;

    // 0x140fe2635: add rcx, qword ptr [rbp - 0x28]
    rcx = v15594;

    // 0x140fe2643: mov rdx, rax
    rdx = v15612;

    // 0x140fe2653: add rcx, r11
    rcx = v15627;

    // 0x140fe265a: mov rax, qword ptr [rbp - 0x178]
    rax = v3799;

    // 0x140fe2661: mov rcx, qword ptr [rbp - 0x338]
    rcx = v3544;

    // 0x140fe2668: sub rax, rcx
    rax = t36;

    // 0x140fe2673: add rax, rcx
    rax = v15656;

    // 0x140fe267d: mov rax, qword ptr [rbp - 0x240]
    rax = v13051;

    // 0x140fe269b: or rax, qword ptr [rbp - 0x10]
    rax = v15725;

    // 0x140fe269f: or rax, rdx
    rax = v15727;

    // 0x140fe26ac: imul rcx, rax
    rcx = v15741;

    // 0x140fe26bd: imul rax, qword ptr [rbp - 0x330]
    rax = v3557;

    // 0x140fe26c9: mov r11, qword ptr [rbp - 0x88]
    r11 = v2870;

    // 0x140fe26e5: mov rbx, qword ptr [rbp - 0x158]
    rbx = v2962;

    // 0x140fe26f7: or rcx, rax
    rcx = v15778;

    // 0x140fe270c: mov r12, qword ptr [rbp - 0x150]
    r12 = v3073;

    // 0x140fe272c: or rcx, rax
    rcx = v15865;

    // 0x140fe2739: imul rax, rcx
    rax = v15879;

    // 0x140fe2747: mov rdi, r11
    rdi = v15772;

    // 0x140fe274a: xor rdi, rdx
    rdi = v15885;

    // 0x140fe2751: mov rcx, rdi
    rcx = v15896;

    // 0x140fe2758: mov rsi, rdi
    rsi = v15896;

    // 0x140fe276c: mov r9, r11
    r9 = v15772;

    // 0x140fe276f: xor r9, r8
    r9 = v15925;

    // 0x140fe2776: mov rcx, r9
    rcx = v15936;

    // 0x140fe277d: mov r10, r9
    r10 = v15936;

    // 0x140fe2784: shr r10, cl
    r10 = v15951;

    // 0x140fe27b2: mov r10, qword ptr [rbp - 0x340]
    r10 = v2792;

    // 0x140fe27b9: sub rax, r10
    rax = v15881;

    // 0x140fe27bc: mov rcx, rax
    rcx = v16015;

    // 0x140fe27cb: mov r8, rdx
    r8 = v16005;

    // 0x140fe2833: mov rdi, r10
    rdi = v16013;

    // 0x140fe2848: sub rdx, rsi
    rdx = v16184;

    // 0x140fe284b: mov r8, rdx
    r8 = v16198;

    // 0x140fe2856: add rcx, r8
    rcx = v16208;

    // 0x140fe2859: sub rax, rcx
    rax = v16015;

    // 0x140fe285c: sub rdi, rcx
    rdi = v16194;

    // 0x140fe2867: sub rdx, r8
    rdx = v16198;

    // 0x140fe286a: sub rdx, rax
    rdx = v16240;

    // 0x140fe286d: add r8, rsi
    r8 = v16190;

    // 0x140fe2870: mov rcx, rdi
    rcx = v16228;

    // 0x140fe2873: sub rcx, rax
    rcx = v16264;

    // 0x140fe2876: add r8, rax
    r8 = v16236;

    // 0x140fe2879: mov rax, rcx
    rax = v16266;

    // 0x140fe2884: sub rdx, rax
    rdx = v16248;

    // 0x140fe2887: sub rcx, rax
    rcx = v16266;

    // 0x140fe288a: add r8, rax
    r8 = v16284;

    // 0x140fe2892: sub rcx, rdx
    rcx = v16296;

    // 0x140fe2895: add r8, rdx
    r8 = v16312;

    // 0x140fe289d: add r8, rcx
    r8 = v16332;

    // 0x140fe28b0: mov r10, qword ptr [rbp - 0x48]
    r10 = v2838;

    // 0x140fe28bf: mov rcx, rax
    rcx = v16377;

    // 0x140fe28c2: mov r9, rax
    r9 = v16377;

    // 0x140fe28c9: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v3596;

    // 0x140fe28e8: mov rax, rcx
    rax = v16401;

    // 0x140fe28f2: add rdx, rsi
    rdx = v16416;

    // 0x140fe28f5: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v3609;

    // 0x140fe2904: add r8, rdx
    r8 = v16420;

    // 0x140fe2907: add rax, rbx
    rax = v16399;

    // 0x140fe2941: mov rax, rcx
    rax = v16401;

    // 0x140fe294b: add rdx, rsi
    rdx = v16502;

    // 0x140fe2952: add r9, rdx
    r9 = v16526;

    // 0x140fe295c: sub rax, rbx
    rax = v16510;

    // 0x140fe2966: mov rax, r9
    rax = v16538;

    // 0x140fe2969: sbb rax, r11
    rax = v16576;

    // 0x140fe2973: mov rax, qword ptr [rbp - 0x2b8]
    rax = v11012;

    // 0x140fe2983: mov rcx, qword ptr [rbp - 0x2b0]
    rcx = v11220;

    // 0x140fe299e: mov r9, rax
    r9 = v16637;

    // 0x140fe29a1: xor r9, rdx
    r9 = v16639;

    // 0x140fe29a8: mov rcx, r9
    rcx = v16650;

    // 0x140fe29af: mov r10, r9
    r10 = v16650;

    // 0x140fe29ca: mov r11, rax
    r11 = v16637;

    // 0x140fe29cd: xor r11, r9
    r11 = v16690;

    // 0x140fe29d4: mov rcx, r11
    rcx = v16701;

    // 0x140fe29db: mov rdx, r11
    rdx = v16701;

    // 0x140fe2a06: mov r11, rax
    r11 = v16637;

    // 0x140fe2a09: xor r11, r10
    r11 = v16757;

    // 0x140fe2a10: mov rcx, r11
    rcx = v16768;

    // 0x140fe2a17: mov r14, r11
    r14 = v16768;

    // 0x140fe2a42: xor rax, r11
    rax = v16824;

    // 0x140fe2a49: mov rcx, rax
    rcx = v16833;

    // 0x140fe2a50: mov r14, rax
    r14 = v16833;

    // 0x140fe2a57: shr r14, cl
    r14 = v16848;

    // 0x140fe2a5a: or r10, r9
    r10 = v16750;

    // 0x140fe2a74: or rax, r10
    rax = v16862;

    // 0x140fe2a8b: mov rax, qword ptr [rbp - 0xa0]
    rax = v9827;

    // 0x140fe2a98: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10031;

    // 0x140fe2ab3: mov r11, rax
    r11 = v16972;

    // 0x140fe2ab6: xor r11, r10
    r11 = v16974;

    // 0x140fe2abd: mov rcx, r11
    rcx = v16985;

    // 0x140fe2ac4: mov rdx, r11
    rdx = v16985;

    // 0x140fe2adb: mov r15, rax
    r15 = v16972;

    // 0x140fe2ade: xor r15, r14
    r15 = v17021;

    // 0x140fe2ae5: mov rcx, r15
    rcx = v17032;

    // 0x140fe2aec: mov r11, r15
    r11 = v17032;

    // 0x140fe2b0e: mov r14, rax
    r14 = v16972;

    // 0x140fe2b11: xor r14, r10
    r14 = v17083;

    // 0x140fe2b18: mov rcx, r14
    rcx = v17094;

    // 0x140fe2b1f: mov r15, r14
    r15 = v17094;

    // 0x140fe2b4d: or r10, rcx
    r10 = v17125;

    // 0x140fe2b5a: xor rax, r11
    rax = v17166;

    // 0x140fe2b61: mov rcx, rax
    rcx = v17175;

    // 0x140fe2b68: mov r14, rax
    r14 = v17175;

    // 0x140fe2b6f: shr r14, cl
    r14 = v17190;

    // 0x140fe2b8c: or rax, r10
    rax = v17159;

    // 0x140fe2ba6: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v14103;

    // 0x140fe2bad: mov r10, rsi
    r10 = v17258;

    // 0x140fe2bb0: xor r10, rax
    r10 = v17256;

    // 0x140fe2bb7: mov rcx, r10
    rcx = v17269;

    // 0x140fe2bbe: mov rdx, r10
    rdx = v17269;

    // 0x140fe2be0: mov r11, rsi
    r11 = v17258;

    // 0x140fe2be3: xor r11, r10
    r11 = v17324;

    // 0x140fe2bea: mov rcx, r11
    rcx = v17335;

    // 0x140fe2bf1: mov rax, r11
    rax = v17335;

    // 0x140fe2c0f: mov r11, rsi
    r11 = v17258;

    // 0x140fe2c12: xor r11, r10
    r11 = v17382;

    // 0x140fe2c19: mov rcx, r11
    rcx = v17393;

    // 0x140fe2c20: mov r14, r11
    r14 = v17393;

    // 0x140fe2c41: xor rsi, rdx
    rsi = v17431;

    // 0x140fe2c48: mov rcx, rsi
    rcx = v17440;

    // 0x140fe2c4f: mov r12, rsi
    r12 = v17440;

    // 0x140fe2c70: or rcx, r15
    rcx = v17424;

    // 0x140fe2c8c: or rax, rcx
    rax = v17496;

    // 0x140fe2c9e: mov rax, qword ptr [rbp - 0x1b8]
    rax = v7629;

    // 0x140fe2cab: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v7839;

    // 0x140fe2cc6: mov rdx, rax
    rdx = v17610;

    // 0x140fe2cc9: xor rdx, r11
    rdx = v17612;

    // 0x140fe2cd0: mov rcx, rdx
    rcx = v17623;

    // 0x140fe2cd7: mov r10, rdx
    r10 = v17623;

    // 0x140fe2cee: mov r14, rax
    r14 = v17610;

    // 0x140fe2cf1: xor r14, rbx
    r14 = v17659;

    // 0x140fe2cf8: mov rcx, r14
    rcx = v17670;

    // 0x140fe2cff: mov rdx, r14
    rdx = v17670;

    // 0x140fe2d21: mov rbx, rax
    rbx = v17610;

    // 0x140fe2d24: xor rbx, r11
    rbx = v17721;

    // 0x140fe2d2b: mov rcx, rbx
    rcx = v17732;

    // 0x140fe2d32: mov r14, rbx
    r14 = v17732;

    // 0x140fe2d60: or r10, rcx
    r10 = v17763;

    // 0x140fe2d6d: xor rax, r11
    rax = v17804;

    // 0x140fe2d74: mov rcx, rax
    rcx = v17813;

    // 0x140fe2d7b: mov rbx, rax
    rbx = v17813;

    // 0x140fe2d9e: or rax, r10
    rax = v17797;

    // 0x140fe2dad: mov rax, qword ptr [rbp - 0x320]
    rax = v6723;

    // 0x140fe2dbd: mov rcx, qword ptr [rbp - 0x318]
    rcx = v6971;

    // 0x140fe2dd8: mov rbx, rax
    rbx = v17947;

    // 0x140fe2ddb: xor rbx, r11
    rbx = v17949;

    // 0x140fe2de2: mov rcx, rbx
    rcx = v17960;

    // 0x140fe2de9: mov r10, rbx
    r10 = v17960;

    // 0x140fe2dfd: mov r15, rax
    r15 = v17947;

    // 0x140fe2e00: xor r15, r14
    r15 = v17989;

    // 0x140fe2e07: mov rcx, r15
    rcx = v18000;

    // 0x140fe2e0e: mov rdx, r15
    rdx = v18000;

    // 0x140fe2e40: mov rbx, rax
    rbx = v17947;

    // 0x140fe2e43: xor rbx, r10
    rbx = v18067;

    // 0x140fe2e4a: mov rcx, rbx
    rcx = v18078;

    // 0x140fe2e51: mov r14, rbx
    r14 = v18078;

    // 0x140fe2e72: or r10, r11
    r10 = v18060;

    // 0x140fe2e7f: xor rax, r11
    rax = v18141;

    // 0x140fe2e86: mov rcx, rax
    rcx = v18150;

    // 0x140fe2e8d: mov rbx, rax
    rbx = v18150;

    // 0x140fe2eb0: or rax, r10
    rax = v18134;

    // 0x140fe2ec6: and rdi, r9
    rdi = v18237;

    // 0x140fe2ed6: mov rsi, qword ptr [rbp - 0x2f0]
    rsi = v9026;

    // 0x140fe2edd: mov r10, rsi
    r10 = v18255;

    // 0x140fe2ee0: xor r10, rdx
    r10 = v18253;

    // 0x140fe2ee7: mov rcx, r10
    rcx = v18266;

    // 0x140fe2eee: mov rax, r10
    rax = v18266;

    // 0x140fe2f02: mov rbx, rsi
    rbx = v18255;

    // 0x140fe2f05: xor rbx, r11
    rbx = v18295;

    // 0x140fe2f0c: mov rcx, rbx
    rcx = v18306;

    // 0x140fe2f13: mov r14, rbx
    r14 = v18306;

    // 0x140fe2f45: mov r11, rsi
    r11 = v18255;

    // 0x140fe2f48: xor r11, rdx
    r11 = v18373;

    // 0x140fe2f4f: mov rcx, r11
    rcx = v18384;

    // 0x140fe2f56: mov rbx, r11
    rbx = v18384;

    // 0x140fe2f77: or rdx, r10
    rdx = v18366;

    // 0x140fe2f84: xor rsi, r10
    rsi = v18447;

    // 0x140fe2f8b: mov rcx, rsi
    rcx = v18456;

    // 0x140fe2f92: mov r11, rsi
    r11 = v18456;

    // 0x140fe2fb5: or rax, rdx
    rax = v18440;

    // 0x140fe2fcb: and rdi, rax
    rdi = v18543;

    // 0x140fe2fdf: mov rax, qword ptr [rbp - 0x1c8]
    rax = v8008;

    // 0x140fe2fec: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v8220;

    // 0x140fe300b: mov rbx, rax
    rbx = v18629;

    // 0x140fe300e: xor rbx, r11
    rbx = v18631;

    // 0x140fe3015: mov rcx, rbx
    rcx = v18642;

    // 0x140fe301c: mov rdx, rbx
    rdx = v18642;

    // 0x140fe3030: and rdi, rcx
    rdi = v18671;

    // 0x140fe3047: mov r11, rax
    r11 = v18629;

    // 0x140fe304a: xor r11, r10
    r11 = v18698;

    // 0x140fe3051: mov rcx, r11
    rcx = v18709;

    // 0x140fe3058: mov r15, r11
    r15 = v18709;

    // 0x140fe3076: mov r11, rax
    r11 = v18629;

    // 0x140fe3079: xor r11, r10
    r11 = v18756;

    // 0x140fe3080: mov rcx, r11
    rcx = v18767;

    // 0x140fe3087: mov rbx, r11
    rbx = v18767;

    // 0x140fe30a8: xor rax, r15
    rax = v18805;

    // 0x140fe30af: mov rcx, rax
    rcx = v18814;

    // 0x140fe30b6: mov r12, rax
    r12 = v18814;

    // 0x140fe30d7: or rcx, r14
    rcx = v18798;

    // 0x140fe30f3: or rdx, rcx
    rdx = v18870;

    // 0x140fe30f9: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v5367;

    // 0x140fe3106: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v5583;

    // 0x140fe3122: mov rbx, rdx
    rbx = v18960;

    // 0x140fe3125: xor rbx, r11
    rbx = v18962;

    // 0x140fe312c: mov rcx, rbx
    rcx = v18973;

    // 0x140fe3133: mov r10, rbx
    r10 = v18973;

    // 0x140fe314e: mov r14, rdx
    r14 = v18960;

    // 0x140fe3151: xor r14, r11
    r14 = v19013;

    // 0x140fe3158: mov rcx, r14
    rcx = v19024;

    // 0x140fe315f: mov rbx, r14
    rbx = v19024;

    // 0x140fe317d: mov r15, rdx
    r15 = v18960;

    // 0x140fe3180: xor r15, r14
    r15 = v19071;

    // 0x140fe3187: mov rcx, r15
    rcx = v19082;

    // 0x140fe318e: mov r11, r15
    r11 = v19082;

    // 0x140fe31b9: xor rdx, rbx
    rdx = v19138;

    // 0x140fe31c0: mov rcx, rdx
    rcx = v19147;

    // 0x140fe31c7: mov r14, rdx
    r14 = v19147;

    // 0x140fe31de: or rcx, r12
    rcx = v19113;

    // 0x140fe31fc: or r10, rcx
    r10 = v19185;

    // 0x140fe3237: mov rbx, rax
    rbx = v19300;

    // 0x140fe323a: xor rbx, r10
    rbx = v19302;

    // 0x140fe3241: mov rcx, rbx
    rcx = v19313;

    // 0x140fe3248: mov r11, rbx
    r11 = v19313;

    // 0x140fe3266: mov rbx, rax
    rbx = v19300;

    // 0x140fe3269: xor rbx, r10
    rbx = v19360;

    // 0x140fe3270: mov rcx, rbx
    rcx = v19371;

    // 0x140fe3277: mov rdx, rbx
    rdx = v19371;

    // 0x140fe32a2: mov rbx, rax
    rbx = v19300;

    // 0x140fe32a5: xor rbx, r11
    rbx = v19427;

    // 0x140fe32ac: mov rcx, rbx
    rcx = v19438;

    // 0x140fe32b3: mov r14, rbx
    r14 = v19438;

    // 0x140fe32de: xor rax, rbx
    rax = v19494;

    // 0x140fe32e5: mov rcx, rax
    rcx = v19503;

    // 0x140fe32ec: mov r14, rax
    r14 = v19503;

    // 0x140fe32f6: or r11, r10
    r11 = v19420;

    // 0x140fe3312: or rax, r11
    rax = v19532;

    // 0x140fe3323: mov rax, qword ptr [rbp - 0x350]
    rax = v7212;

    // 0x140fe3333: mov rcx, qword ptr [rbp - 0x348]
    rcx = v7418;

    // 0x140fe334e: mov rdx, rax
    rdx = v19651;

    // 0x140fe3351: xor rdx, r11
    rdx = v19653;

    // 0x140fe3358: mov rcx, rdx
    rcx = v19664;

    // 0x140fe335f: mov r10, rdx
    r10 = v19664;

    // 0x140fe3376: mov r14, rax
    r14 = v19651;

    // 0x140fe3379: xor r14, rbx
    r14 = v19700;

    // 0x140fe3380: mov rcx, r14
    rcx = v19711;

    // 0x140fe3387: mov rdx, r14
    rdx = v19711;

    // 0x140fe33a9: mov rbx, rax
    rbx = v19651;

    // 0x140fe33ac: xor rbx, r11
    rbx = v19762;

    // 0x140fe33b3: mov rcx, rbx
    rcx = v19773;

    // 0x140fe33ba: mov r14, rbx
    r14 = v19773;

    // 0x140fe33e8: or r10, rcx
    r10 = v19804;

    // 0x140fe33f5: xor rax, r11
    rax = v19845;

    // 0x140fe33fc: mov rcx, rax
    rcx = v19854;

    // 0x140fe3403: mov rbx, rax
    rbx = v19854;

    // 0x140fe3426: or rax, r10
    rax = v19838;

    // 0x140fe3434: mov rax, qword ptr [rbp - 0x200]
    rax = v6201;

    // 0x140fe3441: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v6413;

    // 0x140fe3461: mov rbx, rax
    rbx = v19990;

    // 0x140fe3464: xor rbx, r10
    rbx = v19992;

    // 0x140fe346b: mov rcx, rbx
    rcx = v20003;

    // 0x140fe3472: mov r11, rbx
    r11 = v20003;

    // 0x140fe3490: mov rbx, rax
    rbx = v19990;

    // 0x140fe3493: xor rbx, r10
    rbx = v20050;

    // 0x140fe349a: mov rcx, rbx
    rcx = v20061;

    // 0x140fe34a1: mov rdx, rbx
    rdx = v20061;

    // 0x140fe34cc: mov rbx, rax
    rbx = v19990;

    // 0x140fe34cf: xor rbx, r11
    rbx = v20117;

    // 0x140fe34d6: mov rcx, rbx
    rcx = v20128;

    // 0x140fe34dd: mov r14, rbx
    r14 = v20128;

    // 0x140fe3508: xor rax, rbx
    rax = v20184;

    // 0x140fe350f: mov rcx, rax
    rcx = v20193;

    // 0x140fe3516: mov r14, rax
    r14 = v20193;

    // 0x140fe3520: or r11, r10
    r11 = v20110;

    // 0x140fe353c: or rcx, r11
    rcx = v20222;

    // 0x140fe3542: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10602;

    // 0x140fe3552: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10796;

    // 0x140fe3570: mov rbx, rdx
    rbx = v20320;

    // 0x140fe3573: xor rbx, r11
    rbx = v20322;

    // 0x140fe357a: mov rcx, rbx
    rcx = v20333;

    // 0x140fe3581: mov r10, rbx
    r10 = v20333;

    // 0x140fe35a3: mov rbx, rdx
    rbx = v20320;

    // 0x140fe35a6: xor rbx, r11
    rbx = v20387;

    // 0x140fe35ad: mov rcx, rbx
    rcx = v20398;

    // 0x140fe35b4: mov rax, rbx
    rax = v20398;

    // 0x140fe35d2: mov r14, rdx
    r14 = v20320;

    // 0x140fe35d5: xor r14, rbx
    r14 = v20445;

    // 0x140fe35dc: mov rcx, r14
    rcx = v20456;

    // 0x140fe35e3: mov r11, r14
    r11 = v20456;

    // 0x140fe360e: xor rdx, rsi
    rdx = v20512;

    // 0x140fe3615: mov rcx, rdx
    rcx = v20521;

    // 0x140fe361c: mov rbx, rdx
    rbx = v20521;

    // 0x140fe3633: or rcx, r12
    rcx = v20487;

    // 0x140fe3650: or rdx, rcx
    rdx = v20559;

    // 0x140fe3657: and r15, r9
    r15 = v18237;

    // 0x140fe368d: mov rbx, rax
    rbx = v20678;

    // 0x140fe3690: xor rbx, r11
    rbx = v20680;

    // 0x140fe3697: mov rcx, rbx
    rcx = v20691;

    // 0x140fe369e: mov r10, rbx
    r10 = v20691;

    // 0x140fe36b2: mov rdx, rax
    rdx = v20678;

    // 0x140fe36b5: xor rdx, r14
    rdx = v20720;

    // 0x140fe36bc: mov rcx, rdx
    rcx = v20731;

    // 0x140fe36c3: mov r12, rdx
    r12 = v20731;

    // 0x140fe36ca: shr r12, cl
    r12 = v20746;

    // 0x140fe36f5: mov rbx, rax
    rbx = v20678;

    // 0x140fe36f8: xor rbx, r11
    rbx = v20798;

    // 0x140fe36ff: mov rcx, rbx
    rcx = v20809;

    // 0x140fe3706: mov r14, rbx
    r14 = v20809;

    // 0x140fe3727: or rbx, rdx
    rbx = v20791;

    // 0x140fe3734: xor rax, rdx
    rax = v20872;

    // 0x140fe373b: mov rcx, rax
    rcx = v20881;

    // 0x140fe3742: mov r11, rax
    r11 = v20881;

    // 0x140fe3766: or rax, rbx
    rax = v20865;

    // 0x140fe3777: and r15, rax
    r15 = v20953;

    // 0x140fe377a: mov rax, qword ptr [rbp - 0x70]
    rax = v9441;

    // 0x140fe3787: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9629;

    // 0x140fe379f: mov rax, rdx
    rax = v21017;

    // 0x140fe37a2: xor rax, rsi
    rax = v20512;

    // 0x140fe37a9: mov rcx, rax
    rcx = v21028;

    // 0x140fe37b0: mov r10, rax
    r10 = v21028;

    // 0x140fe37ce: mov rsi, rdx
    rsi = v21017;

    // 0x140fe37d1: xor rsi, rax
    rsi = v21075;

    // 0x140fe37d8: mov rcx, rsi
    rcx = v21086;

    // 0x140fe37df: mov r11, rsi
    r11 = v21086;

    // 0x140fe37e6: shr r11, cl
    r11 = v21101;

    // 0x140fe380a: mov r11, rdx
    r11 = v21017;

    // 0x140fe380d: xor r11, rsi
    r11 = v21142;

    // 0x140fe3814: mov rcx, r11
    rcx = v21153;

    // 0x140fe381b: mov rbx, r11
    rbx = v21153;

    // 0x140fe3846: xor rdx, rsi
    rdx = v21209;

    // 0x140fe384d: mov rcx, rdx
    rcx = v21218;

    // 0x140fe3854: mov rbx, rdx
    rbx = v21218;

    // 0x140fe385e: or r11, rax
    r11 = v21135;

    // 0x140fe387a: or rax, r11
    rax = v21247;

    // 0x140fe388a: and r15, rax
    r15 = v21297;

    // 0x140fe38b2: mov rax, rdi
    rax = v18680;

    // 0x140fe38b8: mov r10, rax
    r10 = v21349;

    // 0x140fe38c5: mov r8, qword ptr [rbp - 0x158]
    r8 = v16557;

    // 0x140fe38cc: add r10, r8
    r10 = v21354;

    // 0x140fe38cf: mov r9, qword ptr [rbp - 0x150]
    r9 = v16578;

    // 0x140fe38d6: adc r11, r9
    r11 = v21368;

    // 0x140fe38e1: mov rdi, qword ptr [rbp - 0x160]
    rdi = v16446;

    // 0x140fe38e8: add rdi, r10
    rdi = v21400;

    // 0x140fe38eb: mov r13, qword ptr [rbp - 0x168]
    r13 = v16465;

    // 0x140fe38fc: mov rcx, qword ptr [rbp - 0x128]
    rcx = v12006;

    // 0x140fe3903: mov rdx, qword ptr [rbp - 0x308]
    rdx = v12131;

    // 0x140fe391d: mov r14, qword ptr [rbp - 0x2f8]
    r14 = v12867;

    // 0x140fe3931: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3596;

    // 0x140fe3949: mov rcx, rax
    rcx = v21478;

    // 0x140fe394c: add rdx, rsi
    rdx = v21472;

    // 0x140fe394f: mov rax, qword ptr [rbp - 0x1d8]
    rax = v3609;

    // 0x140fe395a: add rax, rdx
    rax = v21485;

    // 0x140fe395d: add rcx, qword ptr [rbp - 0x60]
    rcx = v16510;

    // 0x140fe3968: sub rcx, r10
    rcx = v21507;

    // 0x140fe396b: sbb rax, r11
    rax = v21515;

    // 0x140fe3976: add rdi, rcx
    rdi = v21543;

    // 0x140fe397c: mov rbx, rax
    rbx = v21539;

    // 0x140fe397f: mov rax, qword ptr [rbp - 0x68]
    rax = v16377;

    // 0x140fe3989: mov r12, qword ptr [rbp - 0x360]
    r12 = v3853;

    // 0x140fe39a1: mov rax, qword ptr [rbp - 0x28]
    rax = v18680;

    // 0x140fe39c0: sub r8, r10
    r8 = v21376;

    // 0x140fe39c3: sbb r9, r11
    r9 = v21386;

    // 0x140fe39c6: add rax, r8
    rax = v21600;

    // 0x140fe39c9: adc r14, r9
    r14 = v21617;

    // 0x140fe39cc: mov r10, r9
    r10 = v21633;

    // 0x140fe39cf: sub rax, rcx
    rax = v21641;

    // 0x140fe39d2: sbb r14, rbx
    r14 = v21649;

    // 0x140fe39dd: add rdi, rax
    rdi = v21679;

    // 0x140fe3a16: mov rsi, qword ptr [rbp - 0x100]
    rsi = v15470;

    // 0x140fe3a25: add r8, qword ptr [rbp - 0x28]
    r8 = v18680;

    // 0x140fe3a29: adc r10, r15
    r10 = v21321;

    // 0x140fe3a2c: sub r8, rcx
    r8 = v21774;

    // 0x140fe3a2f: sbb r10, rbx
    r10 = v21782;

    // 0x140fe3a32: sub r8, rax
    r8 = v21790;

    // 0x140fe3a35: sbb r10, r14
    r10 = v21798;

    // 0x140fe3a40: add r8, rdi
    r8 = v21683;

    // 0x140fe3a43: mov rdi, r8
    rdi = v21830;

    // 0x140fe3a49: mov r9, qword ptr [rbp - 0x218]
    r9 = v2851;

    // 0x140fe3a50: mov rax, qword ptr [rbp - 0x368]
    rax = v3622;

    // 0x140fe3a57: sub r9, rax
    r9 = t37;

    // 0x140fe3a5a: mov r13, qword ptr [rbp - 0x40]
    r13 = v15623;

    // 0x140fe3a62: add r9, rax
    r9 = v21850;

    // 0x140fe3a6f: sub rcx, qword ptr [rbp - 0xe0]
    rcx = v21874;

    // 0x140fe3a76: mov r8, qword ptr [rbp - 0x80]
    r8 = v12148;

    // 0x140fe3a7e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v12477;

    // 0x140fe3a82: sub rdx, rcx
    rdx = v21890;

    // 0x140fe3a9a: add rax, rcx
    rax = v21886;

    // 0x140fe3a9d: mov rdx, qword ptr [rbp - 0x310]
    rdx = v12659;

    // 0x140fe3aa4: sub rdx, rax
    rdx = v21922;

    // 0x140fe3ab4: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v12811;

    // 0x140fe3abf: mov rdx, qword ptr [rbp - 0x300]
    rdx = v13134;

    // 0x140fe3ac6: sub rdx, rax
    rdx = v21948;

    // 0x140fe3ac9: sub rdx, rcx
    rdx = v21950;

    // 0x140fe3acc: mov rsi, rdx
    rsi = v21958;

    // 0x140fe3adc: mov r14, qword ptr [rbp - 0xa8]
    r14 = v13264;

    // 0x140fe3ae7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13297;

    // 0x140fe3aeb: sub rsi, rax
    rsi = v21984;

    // 0x140fe3aee: sub rsi, rcx
    rsi = v21986;

    // 0x140fe3af1: sub rsi, rdx
    rsi = v21994;

    // 0x140fe3af4: mov r11, rsi
    r11 = v22002;

    // 0x140fe3b04: add rax, qword ptr [rbp - 0x208]
    rax = v3780;

    // 0x140fe3b0b: add rax, rcx
    rax = v22022;

    // 0x140fe3b0e: add rax, rdx
    rax = v22030;

    // 0x140fe3b1e: mov r11, qword ptr [rbp - 0x10]
    r11 = v13210;

    // 0x140fe3b26: add rcx, rsi
    rcx = v22048;

    // 0x140fe3b29: mov rax, qword ptr [rbp - 0x140]
    rax = v12294;

    // 0x140fe3b43: mov r15, qword ptr [rbp - 0x18]
    r15 = v15635;

    // 0x140fe3b4b: mov r12, qword ptr [rbp - 0x370]
    r12 = v3542;

    // 0x140fe3b56: mov rdx, qword ptr [rbp - 0x178]
    rdx = v15681;

    // 0x140fe3b62: mov rdx, qword ptr [rbp - 0x58]
    rdx = v15757;

    // 0x140fe3b6e: mov rdx, qword ptr [rbp - 0x88]
    rdx = v16336;

    // 0x140fe3bd4: add rax, rdx
    rax = v22233;

    // 0x140fe3bdb: sub rdx, rax
    rdx = v22229;

    // 0x140fe3bde: mov rcx, r11
    rcx = v22056;

    // 0x140fe3be5: sub rdx, rcx
    rdx = v22247;

    // 0x140fe3be8: mov rsi, rcx
    rsi = v22257;

    // 0x140fe3bf5: add rcx, rdx
    rcx = v22271;

    // 0x140fe3bfc: mov rdx, qword ptr [rbp - 0x210]
    rdx = v3583;

    // 0x140fe3c0d: add rax, rdi
    rax = v22225;

    // 0x140fe3c10: add rax, rsi
    rax = v22269;

    // 0x140fe3c13: add rax, rcx
    rax = v22281;

    // 0x140fe3c20: add rcx, rax
    rcx = v22327;

    // 0x140fe3c2d: pop rbp
    rbp = v2057;

    // 0x142477966: mov rbp, rsp
    rbp = v22358;

    // 0x142477969: sub rsp, 0x240
    rsp = 0x7fff001febf0;

    // 0x142477970: mov r14, qword ptr [r12 + 0x88]
    r14 = v22118;

    // 0x142477978: mov r11, qword ptr [r12 + 0xf0]
    r11 = v22131;

    // 0x142477987: sub rax, r14
    rax = t38;

    // 0x14247798a: mov rsi, qword ptr [r12 + 0x198]
    rsi = v22062;

    // 0x1424779c4: mov r13, rdx
    r13 = v22454;

    // 0x142477a0f: mov rdi, rcx
    rdi = v22513;

    // 0x142477a12: mov r9, rcx
    r9 = v22513;

    // 0x142477a15: xor rdi, rsi
    rdi = v22517;

    // 0x142477a1c: mov rcx, rdi
    rcx = v22530;

    // 0x142477a23: mov r8, rdi
    r8 = v22530;

    // 0x142477a34: mov r15, r8
    r15 = v22566;

    // 0x142477a41: mov rdi, r9
    rdi = v22521;

    // 0x142477a44: mov rbx, r9
    rbx = v22521;

    // 0x142477a47: xor rdi, r8
    rdi = v22572;

    // 0x142477a4e: mov rcx, rdi
    rcx = v22585;

    // 0x142477a55: mov rsi, rdi
    rsi = v22585;

    // 0x142477a6c: mov r10, rbx
    r10 = v22576;

    // 0x142477a76: xor r10, r9
    r10 = v22621;

    // 0x142477a7d: mov rcx, r10
    rcx = v22643;

    // 0x142477a84: mov rdi, r10
    rdi = v22643;

    // 0x142477aa3: mov r9, rbx
    r9 = v22576;

    // 0x142477aa6: xor r9, r8
    r9 = v22687;

    // 0x142477aad: mov rcx, r9
    rcx = v22698;

    // 0x142477ab4: mov r10, r9
    r10 = v22698;

    // 0x142477acf: imul rax, rcx
    rax = v22386;

    // 0x142477ad3: mov r13, rax
    r13 = v22758;

    // 0x142477b06: mov r9, rdx
    r9 = v22833;

    // 0x142477b4d: mov r15, r11
    r15 = v22382;

    // 0x142477b50: mov r8, r11
    r8 = v22382;

    // 0x142477b53: xor r8, rsi
    r8 = v22911;

    // 0x142477b5a: mov rcx, r8
    rcx = v22924;

    // 0x142477b61: mov rdi, r8
    rdi = v22924;

    // 0x142477b86: mov rsi, r11
    rsi = v22382;

    // 0x142477b89: xor rsi, rdx
    rsi = v22982;

    // 0x142477b90: mov rcx, rsi
    rcx = v22993;

    // 0x142477b97: mov rax, rsi
    rax = v22993;

    // 0x142477ba8: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142477bbe: xor rdx, r14
    rdx = t39;

    // 0x142477be1: sub rcx, rdx
    rcx = t40;

    // 0x142477beb: mov rdx, qword ptr [r12 + 8]
    rdx = v22105;

    // 0x142477bf0: add rdx, rcx
    rdx = t41;

    // 0x142477c04: mov r11, qword ptr [rbp - 0xc0]
    r11 = v22394;

    // 0x142477c0b: xor rsi, r11
    rsi = 0x1f6d33264dd4b66a;

    // 0x142477c2d: sete bl
    rbx = 0x1;

    // 0x142477c40: mov r8, r15
    r8 = v22913;

    // 0x142477c43: xor r8, rdi
    r8 = v23190;

    // 0x142477c4a: mov rcx, r8
    rcx = v23201;

    // 0x142477c51: mov r9, r8
    r9 = v23201;

    // 0x142477c7f: mov r10, rdi
    r10 = v23276;

    // 0x142477c93: mov r8, r15
    r8 = v22913;

    // 0x142477c96: xor r8, rdi
    r8 = v23291;

    // 0x142477c99: imul r8, rdi
    r8 = 0xfc3aa8ef26a77a21;

    // 0x142477c9d: mov rcx, r8
    rcx = v23302;

    // 0x142477ca4: mov r9, r8
    r9 = v23302;

    // 0x142477ccf: mov rcx, qword ptr [r12]
    rcx = v22090;

    // 0x142477cda: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142477ce6: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142477cf5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142477d13: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142477d22: mov rcx, qword ptr [r12 + 0x168]
    rcx = v21840;

    // 0x142477d31: mov rcx, qword ptr [r12 + 0x160]
    rcx = v21838;

    // 0x142477d40: mov rcx, qword ptr [r12 + 0x170]
    rcx = v21866;

    // 0x142477d62: and r10d, eax
    r10 = 0x1;

    // 0x142477d65: lea r12, [rbp - 0xd0]
    r12 = 0x7fff001fed60;

    // 0x142477d70: imul rax, r10
    rax = v23525;

    // 0x142477d74: lea rdi, [rbp - 0xc8]
    rdi = 0x7fff001fed68;

    // 0x142477d84: mov r9, qword ptr [rbp - 0x48]
    r9 = v22745;

    // 0x142477d88: imul rdx, r9
    rdx = v23541;

    // 0x142477d8c: add rax, rdx
    rax = 0xabd7df72be9c99a0;

    // 0x14048e907: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x14048e90c;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t42;
    *(uint8_t*)0x7fff001fee4e = t43;
    *(uint8_t*)0x7fff001fee4d = t44;
    *(uint8_t*)0x7fff001fee4c = t45;
    *(uint8_t*)0x7fff001fee4b = t46;
    *(uint8_t*)0x7fff001fee4a = t47;
    *(uint8_t*)0x7fff001fee49 = t48;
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
    *(uint8_t*)0x7fff001fee77 = t49;
    *(uint8_t*)0x7fff001fee76 = t50;
    *(uint8_t*)0x7fff001fee75 = t51;
    *(uint8_t*)0x7fff001fee74 = t52;
    *(uint8_t*)0x7fff001fee73 = t53;
    *(uint8_t*)0x7fff001fee72 = t54;
    *(uint8_t*)0x7fff001fee71 = t55;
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
    *(uint8_t*)0x7fff001fee97 = t56;
    *(uint8_t*)0x7fff001fee96 = t57;
    *(uint8_t*)0x7fff001fee95 = t58;
    *(uint8_t*)0x7fff001fee94 = t59;
    *(uint8_t*)0x7fff001fee93 = t60;
    *(uint8_t*)0x7fff001fee92 = t61;
    *(uint8_t*)0x7fff001fee91 = t62;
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
    *(uint8_t*)0x7fff001feecf = t63;
    *(uint8_t*)0x7fff001feece = t64;
    *(uint8_t*)0x7fff001feecd = t65;
    *(uint8_t*)0x7fff001feecc = t66;
    *(uint8_t*)0x7fff001feecb = t67;
    *(uint8_t*)0x7fff001feeca = t68;
    *(uint8_t*)0x7fff001feec9 = t69;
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
    *(uint8_t*)0x7fff001fee27 = t70;
    *(uint8_t*)0x7fff001fee26 = t71;
    *(uint8_t*)0x7fff001fee25 = t72;
    *(uint8_t*)0x7fff001fee24 = t73;
    *(uint8_t*)0x7fff001fee23 = t74;
    *(uint8_t*)0x7fff001fee22 = t75;
    *(uint8_t*)0x7fff001fee21 = t76;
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
    *(uint8_t*)0x7fff001fef2f = t77;
    *(uint8_t*)0x7fff001fef2e = t78;
    *(uint8_t*)0x7fff001fef2d = t79;
    *(uint8_t*)0x7fff001fef2c = t80;
    *(uint8_t*)0x7fff001fef2b = t81;
    *(uint8_t*)0x7fff001fef2a = t82;
    *(uint8_t*)0x7fff001fef29 = t83;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t84;
    *(uint8_t*)0x7fff001fef3e = t85;
    *(uint8_t*)0x7fff001fef3d = t86;
    *(uint8_t*)0x7fff001fef3c = t87;
    *(uint8_t*)0x7fff001fef3b = t88;
    *(uint8_t*)0x7fff001fef3a = t89;
    *(uint8_t*)0x7fff001fef39 = t90;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t91;
    *(uint8_t*)0x7fff001fef46 = t92;
    *(uint8_t*)0x7fff001fef45 = t93;
    *(uint8_t*)0x7fff001fef44 = t94;
    *(uint8_t*)0x7fff001fef43 = t95;
    *(uint8_t*)0x7fff001fef42 = t96;
    *(uint8_t*)0x7fff001fef41 = t97;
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
    *(uint8_t*)0x7fff001fef67 = t98;
    *(uint8_t*)0x7fff001fef66 = t99;
    *(uint8_t*)0x7fff001fef65 = t100;
    *(uint8_t*)0x7fff001fef64 = t101;
    *(uint8_t*)0x7fff001fef63 = t102;
    *(uint8_t*)0x7fff001fef62 = t103;
    *(uint8_t*)0x7fff001fef61 = t104;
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
    *(uint8_t*)0x7fff001fef97 = t105;
    *(uint8_t*)0x7fff001fef96 = t106;
    *(uint8_t*)0x7fff001fef95 = t107;
    *(uint8_t*)0x7fff001fef94 = t108;
    *(uint8_t*)0x7fff001fef93 = t109;
    *(uint8_t*)0x7fff001fef92 = t110;
    *(uint8_t*)0x7fff001fef91 = t111;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t112;
    *(uint8_t*)0x7fff001fef9e = t113;
    *(uint8_t*)0x7fff001fef9d = t114;
    *(uint8_t*)0x7fff001fef9c = t115;
    *(uint8_t*)0x7fff001fef9b = t116;
    *(uint8_t*)0x7fff001fef9a = t117;
    *(uint8_t*)0x7fff001fef99 = t118;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t119;
    *(uint8_t*)0x7fff001fefb6 = t120;
    *(uint8_t*)0x7fff001fefb5 = t121;
    *(uint8_t*)0x7fff001fefb4 = t122;
    *(uint8_t*)0x7fff001fefb3 = t123;
    *(uint8_t*)0x7fff001fefb2 = t124;
    *(uint8_t*)0x7fff001fefb1 = t125;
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

    // 0x14048e916: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428f56b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428f56c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fe0151: push rbp
    *(uint8_t*)0x7fff001fee37 = t98;
    *(uint8_t*)0x7fff001fee36 = t99;
    *(uint8_t*)0x7fff001fee35 = t100;
    *(uint8_t*)0x7fff001fee34 = t101;
    *(uint8_t*)0x7fff001fee33 = t102;
    *(uint8_t*)0x7fff001fee32 = t103;
    *(uint8_t*)0x7fff001fee31 = t104;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fe016c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x140fe017a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xec1e6f0bc2df010d;

    // 0x140fe017d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140fe018d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xec1e6f0bc2df010e;

    // 0x140fe0194: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2838;

    // 0x140fe01a6: mov edi, eax
    *(bytes<0>*)<sym> = t126;

    // 0x140fe01a8: and edi, r9d
    *(bytes<0>*)<sym> = t127;

    // 0x140fe01c2: mov dword ptr [rbp - 0x168], ecx
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x140fe01c8: lea ecx, [rax + rsi]
    *(bytes<0>*)<sym> = t126;

    // 0x140fe01cb: and ecx, r9d
    *(bytes<0>*)<sym> = t128;

    // 0x140fe01d7: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t129;
    *(uint8_t*)0x7fff001fec1e = t130;
    *(uint8_t*)0x7fff001fec1d = t131;
    *(uint8_t*)0x7fff001fec1c = t132;
    *(uint8_t*)0x7fff001fec1b = t133;
    *(uint8_t*)0x7fff001fec1a = t134;
    *(uint8_t*)0x7fff001fec19 = t135;
    *(uint64_t*)0x7fff001fec18 = v2851;

    // 0x140fe01e2: mov ecx, r10d
    *(bytes<0>*)<sym> = t136;

    // 0x140fe01e8: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t137;
    *(uint8_t*)0x7fff001fee26 = t138;
    *(uint8_t*)0x7fff001fee25 = t139;
    *(uint8_t*)0x7fff001fee24 = t140;
    *(uint8_t*)0x7fff001fee23 = t141;
    *(uint8_t*)0x7fff001fee22 = t142;
    *(uint8_t*)0x7fff001fee21 = t143;
    *(uint64_t*)0x7fff001fee20 = v2918;

    // 0x140fe01ec: and ecx, r9d
    *(bytes<0>*)<sym> = t144;

    // 0x140fe01f2: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2870;

    // 0x140fe0200: mov qword ptr [rbp - 0x158], r10
    *(uint64_t*)0x7fff001fecd8 = v2962;

    // 0x140fe020a: mov dword ptr [rbp - 0x160], eax
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x140fe0217: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe021a: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t145;
    *(uint8_t*)0x7fff001fee06 = t146;
    *(uint8_t*)0x7fff001fee05 = t147;
    *(uint8_t*)0x7fff001fee04 = t148;
    *(uint8_t*)0x7fff001fee03 = t149;
    *(uint8_t*)0x7fff001fee02 = t150;
    *(uint8_t*)0x7fff001fee01 = t151;
    *(uint64_t*)0x7fff001fee00 = v2901;

    // 0x140fe0225: lea r9d, [rdi + r14]
    *(bytes<0>*)<sym> = t152;

    // 0x140fe0229: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3026;

    // 0x140fe0230: and r10d, eax
    *(bytes<0>*)<sym> = t153;

    // 0x140fe0233: mov dword ptr [rbp - 0x18], r10d
    *(uint8_t*)0x7fff001fee1b = t154;
    *(uint8_t*)0x7fff001fee1a = t155;
    *(uint8_t*)0x7fff001fee19 = t156;
    *(uint32_t*)0x7fff001fee18 = v3044;

    // 0x140fe0243: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v3073;

    // 0x140fe024d: cmp ecx, r10d
    *(bytes<0>*)<sym> = t157;

    // 0x140fe0253: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0265: lea ecx, [rbx + r8]
    *(bytes<0>*)<sym> = t158;

    // 0x140fe0269: movzx r11d, cl
    *(bytes<0>*)<sym> = t159;
    *(bytes<0>*)<sym> = t160;

    // 0x140fe0332: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v2792;

    // 0x140fe03bd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf5ef31424675c45c;

    // 0x140fe03cb: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = t161;
    *(uint8_t*)0x7fff001feafe = t162;
    *(uint8_t*)0x7fff001feafd = t163;
    *(uint8_t*)0x7fff001feafc = t164;
    *(uint8_t*)0x7fff001feafb = t165;
    *(uint8_t*)0x7fff001feafa = t166;
    *(uint8_t*)0x7fff001feaf9 = t167;
    *(uint64_t*)0x7fff001feaf8 = v3544;

    // 0x140fe03d9: mov qword ptr [rbp - 0x330], rsi
    *(uint8_t*)0x7fff001feb07 = t168;
    *(uint8_t*)0x7fff001feb06 = t169;
    *(uint8_t*)0x7fff001feb05 = t170;
    *(uint8_t*)0x7fff001feb04 = t171;
    *(uint8_t*)0x7fff001feb03 = t172;
    *(uint8_t*)0x7fff001feb02 = t173;
    *(uint8_t*)0x7fff001feb01 = t174;
    *(uint64_t*)0x7fff001feb00 = v3557;

    // 0x140fe03e7: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3570;

    // 0x140fe03f2: mov qword ptr [rbp - 0x210], rcx
    *(uint64_t*)0x7fff001fec20 = v3583;

    // 0x140fe0400: mov qword ptr [rbp - 0x1d0], rcx
    *(uint64_t*)0x7fff001fec60 = v3596;

    // 0x140fe040e: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v3609;

    // 0x140fe041c: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = t175;
    *(uint8_t*)0x7fff001feace = t176;
    *(uint8_t*)0x7fff001feacd = t177;
    *(uint8_t*)0x7fff001feacc = t178;
    *(uint8_t*)0x7fff001feacb = t179;
    *(uint8_t*)0x7fff001feaca = t180;
    *(uint8_t*)0x7fff001feac9 = t181;
    *(uint64_t*)0x7fff001feac8 = v3622;

    // 0x140fe0423: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x7f;
    *(uint8_t*)0x7fff001feac4 = 0xff;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x1f;
    *(uint8_t*)0x7fff001feac1 = 0xee;
    *(uint64_t*)0x7fff001feac0 = v3542;

    // 0x140fe0468: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3701;

    // 0x140fe04a8: mov qword ptr [rbp - 0x208], r15
    *(uint64_t*)0x7fff001fec28 = v3780;

    // 0x140fe04b2: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t182;
    *(uint8_t*)0x7fff001fecbe = t183;
    *(uint8_t*)0x7fff001fecbd = t184;
    *(uint8_t*)0x7fff001fecbc = t185;
    *(uint8_t*)0x7fff001fecbb = t186;
    *(uint8_t*)0x7fff001fecba = t187;
    *(uint8_t*)0x7fff001fecb9 = t188;
    *(uint64_t*)0x7fff001fecb8 = v3799;

    // 0x140fe04d5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa3f99efb8839208e;

    // 0x140fe04db: mov qword ptr [rbp - 0x360], rdx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v3853;

    // 0x140fe04ec: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3656;

    // 0x140fe0518: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3727;

    // 0x140fe052c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6390e167f7ac428e;

    // 0x140fe0536: mov dword ptr [rbp - 0x1a4], r11d
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x140fe056c: mov dword ptr [rbp - 0xd0], r12d
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140fe0580: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3691b5c5d7cdb829;

    // 0x140fe058b: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x140fe05a1: lea r11d, [rdx + rsi]
    *(bytes<0>*)<sym> = t189;

    // 0x140fe05a5: inc r11d
    *(bytes<0>*)<sym> = t190;

    // 0x140fe05ad: and r11d, eax
    *(bytes<0>*)<sym> = t191;

    // 0x140fe05b0: cmp r11d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t192;

    // 0x140fe05b8: adc esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t193;

    // 0x140fe05c4: and edx, eax
    *(bytes<0>*)<sym> = t194;

    // 0x140fe05c6: cmp edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t195;

    // 0x140fe05cc: movzx eax, bl
    *(bytes<0>*)<sym> = t196;
    *(bytes<0>*)<sym> = t197;

    // 0x140fe0646: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4279;

    // 0x140fe0669: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4331;

    // 0x140fe069a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4385;

    // 0x140fe06a7: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4352;

    // 0x140fe06b4: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4425;

    // 0x140fe06bf: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4440;

    // 0x140fe06d4: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4469;

    // 0x140fe06e7: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4507;

    // 0x140fe06f9: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4458;

    // 0x140fe0704: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v4549;

    // 0x140fe0710: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe071a: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4586;

    // 0x140fe0726: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0738: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4641;

    // 0x140fe0767: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v4708;

    // 0x140fe0780: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v4739;

    // 0x140fe0787: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe07a7: cmp al, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe07b3: cmp bl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe07bf: cmp cl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe08d5: mov qword ptr [rbp - 0x1e0], rax
    *(uint64_t*)0x7fff001fec50 = v5199;

    // 0x140fe08f5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5258;

    // 0x140fe091b: mov byte ptr [rbp - 0x1e], al
    *(uint8_t*)0x7fff001fee12 = 0x0;

    // 0x140fe091e: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0923: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0938: mov qword ptr [rbp - 0x1f0], rax
    *(uint64_t*)0x7fff001fec40 = v5367;

    // 0x140fe0977: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0982: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe098b: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe09a0: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe09b7: mov qword ptr [rbp - 0x1e8], rax
    *(uint64_t*)0x7fff001fec48 = v5583;

    // 0x140fe0a16: mov dword ptr [rbp - 0x1a0], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x140fe0a1c: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0a21: cmp dil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0a3c: mov dword ptr [rbp - 0x19c], r9d
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x140fe0a4b: mov dword ptr [rbp - 0x100], r9d
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x140fe0a6b: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0a88: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0a96: cmp dil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0a9c: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0ab4: mov dword ptr [rbp - 0x198], ecx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x140fe0abd: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x140fe0ae6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6062;

    // 0x140fe0b12: mov byte ptr [rbp - 0x1f], al
    *(uint8_t*)0x7fff001fee11 = 0x0;

    // 0x140fe0b15: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0b1b: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0b1e: mov dword ptr [rbp - 0x78], r15d
    *(uint32_t*)0x7fff001fedb8 = 0x70485200;

    // 0x140fe0b31: mov qword ptr [rbp - 0x200], rax
    *(uint64_t*)0x7fff001fec30 = v6201;

    // 0x140fe0b65: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0b76: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0b84: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0b95: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0bad: mov qword ptr [rbp - 0x1f8], rax
    *(uint64_t*)0x7fff001fec38 = v6413;

    // 0x140fe0bcb: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v6453;

    // 0x140fe0be7: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v6486;

    // 0x140fe0c0a: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v6542;

    // 0x140fe0c1e: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v6571;

    // 0x140fe0c32: mov qword ptr [rbp - 0x170], r15
    *(uint64_t*)0x7fff001fecc0 = v6482;

    // 0x140fe0c3d: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v6613;

    // 0x140fe0c4d: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v6640;

    // 0x140fe0c54: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0c5e: cmp dl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0c7a: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v6723;

    // 0x140fe0c8b: mov qword ptr [rbp - 0x2d8], r9
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v6745;

    // 0x140fe0ca9: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6781;

    // 0x140fe0cb8: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v6808;

    // 0x140fe0cce: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0cd9: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0ce5: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0cfa: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0d11: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v6971;

    // 0x140fe0d1f: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6986;

    // 0x140fe0d62: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7076;

    // 0x140fe0d94: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v7139;

    // 0x140fe0d9b: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0da3: cmp dil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0dbe: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v7212;

    // 0x140fe0dcd: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v7232;

    // 0x140fe0def: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0e0d: cmp r9b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0e1e: cmp dil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0e24: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0e3f: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v7418;

    // 0x140fe0e4a: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v7431;

    // 0x140fe0e82: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v7495;

    // 0x140fe0eb7: mov byte ptr [rbp - 0x1c], al
    *(uint8_t*)0x7fff001fee14 = 0x0;

    // 0x140fe0eba: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0ec0: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0ed3: mov qword ptr [rbp - 0x1b8], r8
    *(uint64_t*)0x7fff001fec78 = v7629;

    // 0x140fe0f14: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0f1f: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0f28: cmp r14b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0f3a: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0f51: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v7839;

    // 0x140fe0faa: mov byte ptr [rbp - 0x1d], al
    *(uint8_t*)0x7fff001fee13 = 0x0;

    // 0x140fe0fad: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0fb3: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe0fc8: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v8008;

    // 0x140fe0ff9: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe100a: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1018: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe102c: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1043: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v8220;

    // 0x140fe1148: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v8520;

    // 0x140fe116f: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v8569;

    // 0x140fe1199: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe119e: cmp cl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe11ad: mov qword ptr [rbp - 0x298], r10
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v8673;

    // 0x140fe11d4: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe11f3: cmp r10b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1204: cmp sil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe120a: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1221: mov byte ptr [rbp - 0x19], r10b
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x140fe1272: mov dword ptr [rbp - 0x194], esi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x140fe1278: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe127f: cmp r9b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1286: mov qword ptr [rbp - 0x2f0], r10
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v9026;

    // 0x140fe12a3: mov dword ptr [rbp - 0x190], r11d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x140fe12b0: mov dword ptr [rbp - 0x184], r11d
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x140fe12cf: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe12e9: cmp bl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe12f4: cmp cl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe12fa: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1311: mov dword ptr [rbp - 0x18c], eax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x140fe131a: mov dword ptr [rbp - 0x180], eax
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x140fe133c: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v9321;

    // 0x140fe1363: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1369: cmp sil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe138e: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9441;

    // 0x140fe13b2: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe13bd: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe13c6: cmp bl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe13dd: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe13fe: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9629;

    // 0x140fe1430: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v9695;

    // 0x140fe145b: mov byte ptr [rbp - 0x1a], al
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x140fe145e: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1464: cmp sil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe147c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9827;

    // 0x140fe14b2: cmp bl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe14ba: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe14c6: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe14d6: cmp r9b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe14ed: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10031;

    // 0x140fe1546: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v10166;

    // 0x140fe154d: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1557: cmp dil, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe156c: mov qword ptr [rbp - 0x288], r9
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v10224;

    // 0x140fe159e: cmp cl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe15ba: cmp r12b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe15c8: cmp r13b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe15d1: cmp al, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe15e7: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v10434;

    // 0x140fe161c: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v10482;

    // 0x140fe1649: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe164e: cmp cl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1670: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v10602;

    // 0x140fe1698: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe16ac: cmp dil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe16ba: cmp sil, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe16c9: cmp bl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe16e1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10796;

    // 0x140fe172a: mov qword ptr [rbp - 0x268], r9
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v10880;

    // 0x140fe1757: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v10941;

    // 0x140fe175e: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1765: cmp dil, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1780: mov qword ptr [rbp - 0x2b8], r11
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v11012;

    // 0x140fe1790: mov qword ptr [rbp - 0x260], r15
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v11034;

    // 0x140fe17b5: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe17cf: cmp bl, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe17da: cmp dil, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe17e0: cmp r9b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe17fa: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v11220;

    // 0x140fe1808: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v11235;

    // 0x140fe1860: mov qword ptr [rbp - 0x238], rdi
    *(uint64_t*)0x7fff001febf8 = v11355;

    // 0x140fe1867: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe186d: cmp sil, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe1881: mov qword ptr [rbp - 0x230], rdi
    *(uint64_t*)0x7fff001fec00 = v11419;

    // 0x140fe18bb: cmp r15b, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe18c6: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe18cf: cmp dil, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe18e0: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe18f7: mov qword ptr [rbp - 0x228], rax
    *(uint64_t*)0x7fff001fec08 = v11625;

    // 0x140fe1a56: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v12006;

    // 0x140fe1ac4: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v12131;

    // 0x140fe1ad0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12148;

    // 0x140fe1b01: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x48;
    *(uint8_t*)0x7fff001fecee = 0xe4;
    *(uint8_t*)0x7fff001feced = 0x61;
    *(uint8_t*)0x7fff001fecec = 0xad;
    *(uint8_t*)0x7fff001feceb = 0x9;
    *(uint8_t*)0x7fff001fecea = 0xb;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v12200;

    // 0x140fe1b0b: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140fe1b4c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x1b;
    *(uint8_t*)0x7fff001fecf6 = 0x1b;
    *(uint8_t*)0x7fff001fecf5 = 0x78;
    *(uint8_t*)0x7fff001fecf4 = 0x64;
    *(uint8_t*)0x7fff001fecf3 = 0xd7;
    *(uint8_t*)0x7fff001fecf2 = 0xf0;
    *(uint8_t*)0x7fff001fecf1 = 0x1d;
    *(uint64_t*)0x7fff001fecf0 = v12294;

    // 0x140fe1b59: mov dword ptr [rbp - 0x17c], edx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x140fe1b9d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x9f;
    *(uint8_t*)0x7fff001fecfe = 0xd9;
    *(uint8_t*)0x7fff001fecfd = 0x36;
    *(uint8_t*)0x7fff001fecfc = 0xa1;
    *(uint8_t*)0x7fff001fecfb = 0x95;
    *(uint8_t*)0x7fff001fecfa = 0x33;
    *(uint8_t*)0x7fff001fecf9 = 0xba;
    *(uint64_t*)0x7fff001fecf8 = v12390;

    // 0x140fe1ba7: mov dword ptr [rbp - 0x60], ebx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140fe1bdf: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xd7;
    *(uint8_t*)0x7fff001fedbe = 0x2b;
    *(uint8_t*)0x7fff001fedbd = 0x47;
    *(uint8_t*)0x7fff001fedbc = 0x50;
    *(uint8_t*)0x7fff001fedbb = 0xba;
    *(uint8_t*)0x7fff001fedba = 0x49;
    *(uint8_t*)0x7fff001fedb9 = 0xaf;
    *(uint64_t*)0x7fff001fedb8 = v12477;

    // 0x140fe1c2d: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v12567;

    // 0x140fe1c37: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v12587;

    // 0x140fe1c45: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v12616;

    // 0x140fe1c53: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v12638;

    // 0x140fe1c5d: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x6d;
    *(uint8_t*)0x7fff001feb26 = 0x5;
    *(uint8_t*)0x7fff001feb25 = 0x27;
    *(uint8_t*)0x7fff001feb24 = 0xb4;
    *(uint8_t*)0x7fff001feb23 = 0xa4;
    *(uint8_t*)0x7fff001feb22 = 0xa4;
    *(uint8_t*)0x7fff001feb21 = 0x7c;
    *(uint64_t*)0x7fff001feb20 = v12659;

    // 0x140fe1cdf: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v12811;

    // 0x140fe1cfd: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x59;
    *(uint8_t*)0x7fff001febe6 = 0x2d;
    *(uint8_t*)0x7fff001febe5 = 0xb4;
    *(uint8_t*)0x7fff001febe4 = 0x14;
    *(uint8_t*)0x7fff001febe3 = 0x1a;
    *(uint8_t*)0x7fff001febe2 = 0x72;
    *(uint8_t*)0x7fff001febe1 = 0x1b;
    *(uint64_t*)0x7fff001febe0 = v12849;

    // 0x140fe1d08: mov qword ptr [rbp - 0x2f8], r10
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v12867;

    // 0x140fe1d4e: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x1d;
    *(uint8_t*)0x7fff001febee = 0x80;
    *(uint8_t*)0x7fff001febed = 0x12;
    *(uint8_t*)0x7fff001febec = 0xe6;
    *(uint8_t*)0x7fff001febeb = 0x56;
    *(uint8_t*)0x7fff001febea = 0x8;
    *(uint8_t*)0x7fff001febe9 = 0xd4;
    *(uint64_t*)0x7fff001febe8 = v12942;

    // 0x140fe1d58: mov byte ptr [rbp - 0x1b], al
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x140fe1da5: mov qword ptr [rbp - 0x240], rcx
    *(uint64_t*)0x7fff001febf0 = v13051;

    // 0x140fe1db0: mov dword ptr [rbp - 0x188], r10d
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x140fe1dea: mov qword ptr [rbp - 0x300], r11
    *(uint8_t*)0x7fff001feb37 = 0xa9;
    *(uint8_t*)0x7fff001feb36 = 0x65;
    *(uint8_t*)0x7fff001feb35 = 0xd7;
    *(uint8_t*)0x7fff001feb34 = 0xf5;
    *(uint8_t*)0x7fff001feb33 = 0xde;
    *(uint8_t*)0x7fff001feb32 = 0xb5;
    *(uint8_t*)0x7fff001feb31 = 0xae;
    *(uint64_t*)0x7fff001feb30 = v13134;

    // 0x140fe1dfb: mov qword ptr [rbp - 0x220], r13
    *(uint64_t*)0x7fff001fec10 = v12829;

    // 0x140fe1e1f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13210;

    // 0x140fe1e30: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13237;

    // 0x140fe1e41: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13264;

    // 0x140fe1e4c: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v13282;

    // 0x140fe1e54: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x38;
    *(uint8_t*)0x7fff001fee06 = 0x5;
    *(uint8_t*)0x7fff001fee05 = 0x51;
    *(uint8_t*)0x7fff001fee04 = 0xa0;
    *(uint8_t*)0x7fff001fee03 = 0x23;
    *(uint8_t*)0x7fff001fee02 = 0x92;
    *(uint8_t*)0x7fff001fee01 = 0xf8;
    *(uint64_t*)0x7fff001fee00 = v13297;

    // 0x140fe1e71: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v13344;

    // 0x140fe2122: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v14103;

    // 0x140fe2346: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v14686;

    // 0x140fe23bd: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe2404: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe244b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe24a3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa69b6bd545967d9;

    // 0x140fe24ab: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140fe24ec: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf68be4c491d0c765;

    // 0x140fe24f4: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x140fe2532: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x89dcab8b46264c2;

    // 0x140fe253a: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x140fe257e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe2586: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x140fe25ca: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe25d3: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v15470;

    // 0x140fe2615: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe261d: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x140fe2656: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x9f;
    *(uint8_t*)0x7fff001fee1e = 0x8d;
    *(uint8_t*)0x7fff001fee1d = 0xd3;
    *(uint8_t*)0x7fff001fee1c = 0x65;
    *(uint8_t*)0x7fff001fee1b = 0x5f;
    *(uint8_t*)0x7fff001fee1a = 0x8e;
    *(uint8_t*)0x7fff001fee19 = 0x6a;
    *(uint64_t*)0x7fff001fee18 = v15635;

    // 0x140fe266f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15623;

    // 0x140fe2676: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t198;
    *(uint8_t*)0x7fff001fecbe = t199;
    *(uint8_t*)0x7fff001fecbd = t200;
    *(uint8_t*)0x7fff001fecbc = t201;
    *(uint8_t*)0x7fff001fecbb = t202;
    *(uint8_t*)0x7fff001fecba = t203;
    *(uint8_t*)0x7fff001fecb9 = t204;
    *(uint64_t*)0x7fff001fecb8 = v15681;

    // 0x140fe26c5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t205;
    *(uint8_t*)0x7fff001fedde = t206;
    *(uint8_t*)0x7fff001feddd = t207;
    *(uint8_t*)0x7fff001feddc = t208;
    *(uint8_t*)0x7fff001feddb = t209;
    *(uint8_t*)0x7fff001fedda = t210;
    *(uint8_t*)0x7fff001fedd9 = t211;
    *(uint64_t*)0x7fff001fedd8 = v15757;

    // 0x140fe26e2: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x1;

    // 0x140fe2709: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe27d4: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xbca631b6;

    // 0x140fe27f2: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0xa31daf58;

    // 0x140fe27f9: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x5ce250a8;

    // 0x140fe28a0: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16336;

    // 0x140fe28c5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16377;

    // 0x140fe290a: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v16446;

    // 0x140fe2914: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fecc8 = v16465;

    // 0x140fe2947: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v16510;

    // 0x140fe2955: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v16538;

    // 0x140fe295f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v16557;

    // 0x140fe296c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v16578;

    // 0x140fe2fd4: cmp qword ptr [rbp - 0x1e0], 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140fe38a0: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xff;
    *(uint64_t*)0x7fff001fee08 = v18680;

    // 0x140fe390a: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001feab7 = 0x5c;
    *(uint8_t*)0x7fff001feab6 = 0x70;
    *(uint8_t*)0x7fff001feab5 = 0x80;
    *(uint8_t*)0x7fff001feab4 = 0x30;
    *(uint8_t*)0x7fff001feab3 = 0x1c;
    *(uint8_t*)0x7fff001feab2 = 0xaa;
    *(uint8_t*)0x7fff001feab1 = 0x16;
    *(uint64_t*)0x7fff001feab0 = v21426;

    // 0x140fe3b52: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x9f;
    *(uint8_t*)0x7fff001fee46 = 0x8d;
    *(uint8_t*)0x7fff001fee45 = 0xd3;
    *(uint8_t*)0x7fff001fee44 = 0x65;
    *(uint8_t*)0x7fff001fee43 = 0x5f;
    *(uint8_t*)0x7fff001fee42 = 0x96;
    *(uint8_t*)0x7fff001fee41 = 0xed;
    *(uint64_t*)0x7fff001fee40 = v22090;

    // 0x140fe3b5d: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
    *(uint64_t*)0x7fff001fee48 = v22105;

    // 0x140fe3b66: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t219;
    *(uint8_t*)0x7fff001feece = t220;
    *(uint8_t*)0x7fff001feecd = t221;
    *(uint8_t*)0x7fff001feecc = t222;
    *(uint8_t*)0x7fff001feecb = t223;
    *(uint8_t*)0x7fff001feeca = t224;
    *(uint8_t*)0x7fff001feec9 = t225;
    *(uint64_t*)0x7fff001feec8 = v22118;

    // 0x140fe3b75: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v22131;

    // 0x140fe3b7d: mov qword ptr [r12 + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v21840;

    // 0x140fe3b85: mov qword ptr [r12 + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v21838;

    // 0x140fe3b8d: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
    *(uint64_t*)0x7fff001fefb0 = v21866;

    // 0x140fe3b9b: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xce;
    *(uint8_t*)0x7fff001fefde = 0x5;
    *(uint8_t*)0x7fff001fefdd = 0xdc;
    *(uint8_t*)0x7fff001fefdc = 0xed;
    *(uint8_t*)0x7fff001fefdb = 0x1b;
    *(uint8_t*)0x7fff001fefda = 0xf6;
    *(uint8_t*)0x7fff001fefd9 = 0x1b;
    *(uint64_t*)0x7fff001fefd8 = v22062;

    // 0x142477965: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v22353;

    // 0x142477992: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xce;
    *(uint8_t*)0x7fff001fed76 = 0x5;
    *(uint8_t*)0x7fff001fed75 = 0xdc;
    *(uint8_t*)0x7fff001fed74 = 0xed;
    *(uint8_t*)0x7fff001fed73 = 0x1b;
    *(uint8_t*)0x7fff001fed72 = 0xf6;
    *(uint8_t*)0x7fff001fed71 = 0x1b;
    *(uint64_t*)0x7fff001fed70 = v22394;

    // 0x1424779a5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe0494154f143f89;

    // 0x1424779ab: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v22424;

    // 0x1424779be: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe0494154f143f8a;

    // 0x1424779c7: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v22454;

    // 0x1424779da: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5706ead40368c8f0;

    // 0x1424779e0: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v22486;

    // 0x1424779f1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5706ead40368c8ef;

    // 0x142477a6f: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v22576;

    // 0x142477acb: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22745;

    // 0x142477ad6: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = 0x1f;
    *(uint8_t*)0x7fff001fec7e = 0x4c;
    *(uint8_t*)0x7fff001fec7d = 0x9;
    *(uint8_t*)0x7fff001fec7c = 0x85;
    *(uint8_t*)0x7fff001fec7b = 0x5d;
    *(uint8_t*)0x7fff001fec7a = 0xf;
    *(uint8_t*)0x7fff001fec79 = 0x3f;
    *(uint64_t*)0x7fff001fec78 = v22570;

    // 0x142477af5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4da0e019d956b55b;

    // 0x142477afc: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v22820;

    // 0x142477b1b: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v22853;

    // 0x142477b34: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v22882;

    // 0x142477b6e: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v22953;

    // 0x142477bb0: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t240;
    *(uint8_t*)0x7fff001fec56 = t241;
    *(uint8_t*)0x7fff001fec55 = t242;
    *(uint8_t*)0x7fff001fec54 = t243;
    *(uint8_t*)0x7fff001fec53 = t244;
    *(uint8_t*)0x7fff001fec52 = t245;
    *(uint8_t*)0x7fff001fec51 = t246;
    *(uint64_t*)0x7fff001fec50 = v23033;

    // 0x142477bb7: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t247;
    *(uint8_t*)0x7fff001fed46 = t248;
    *(uint8_t*)0x7fff001fed45 = t249;
    *(uint8_t*)0x7fff001fed44 = t250;
    *(uint8_t*)0x7fff001fed43 = t251;
    *(uint8_t*)0x7fff001fed42 = t252;
    *(uint8_t*)0x7fff001fed41 = t253;
    *(uint64_t*)0x7fff001fed40 = v22380;

    // 0x142477bc1: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t254;
    *(uint8_t*)0x7fff001fec5e = t255;
    *(uint8_t*)0x7fff001fec5d = t256;
    *(uint8_t*)0x7fff001fec5c = t257;
    *(uint8_t*)0x7fff001fec5b = t258;
    *(uint8_t*)0x7fff001fec5a = t259;
    *(uint8_t*)0x7fff001fec59 = t260;
    *(uint64_t*)0x7fff001fec58 = v23057;

    // 0x142477bcc: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v23075;

    // 0x142477be4: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t261;
    *(uint8_t*)0x7fff001fec46 = t262;
    *(uint8_t*)0x7fff001fec45 = t263;
    *(uint8_t*)0x7fff001fec44 = t264;
    *(uint8_t*)0x7fff001fec43 = t265;
    *(uint8_t*)0x7fff001fec42 = t266;
    *(uint8_t*)0x7fff001fec41 = t267;
    *(uint64_t*)0x7fff001fec40 = v23096;

    // 0x142477bf3: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t268;
    *(uint8_t*)0x7fff001fed0e = t269;
    *(uint8_t*)0x7fff001fed0d = t270;
    *(uint8_t*)0x7fff001fed0c = t271;
    *(uint8_t*)0x7fff001fed0b = t272;
    *(uint8_t*)0x7fff001fed0a = t273;
    *(uint8_t*)0x7fff001fed09 = t274;
    *(uint64_t*)0x7fff001fed08 = v23117;

    // 0x142477c2a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142477c30: mov dword ptr [rbp - 0x15c], ebx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint32_t*)0x7fff001fecd4 = 0x1;

    // 0x142477c65: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x4f;
    *(uint8_t*)0x7fff001fec86 = 0x71;
    *(uint8_t*)0x7fff001fec85 = 0x70;
    *(uint8_t*)0x7fff001fec84 = 0x73;
    *(uint8_t*)0x7fff001fec83 = 0x37;
    *(uint8_t*)0x7fff001fec82 = 0x35;
    *(uint8_t*)0x7fff001fec81 = 0xf2;
    *(uint64_t*)0x7fff001fec80 = v23029;

    // 0x142477c78: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142477c82: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v23276;

    // 0x142477cc5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142477cc8: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xee;
    *(uint64_t*)0x7fff001fec70 = v22092;

    // 0x142477cd3: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x9f;
    *(uint8_t*)0x7fff001fecbe = 0x8d;
    *(uint8_t*)0x7fff001fecbd = 0xd3;
    *(uint8_t*)0x7fff001fecbc = 0x65;
    *(uint8_t*)0x7fff001fecbb = 0x5f;
    *(uint8_t*)0x7fff001fecba = 0x96;
    *(uint8_t*)0x7fff001fecb9 = 0xed;
    *(uint64_t*)0x7fff001fecb8 = v23377;

    // 0x142477cdf: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t275;
    *(uint8_t*)0x7fff001fec4e = t276;
    *(uint8_t*)0x7fff001fec4d = t277;
    *(uint8_t*)0x7fff001fec4c = t278;
    *(uint8_t*)0x7fff001fec4b = t279;
    *(uint8_t*)0x7fff001fec4a = t280;
    *(uint8_t*)0x7fff001fec49 = t281;
    *(uint64_t*)0x7fff001fec48 = v23390;

    // 0x142477cee: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v23403;

    // 0x142477cfd: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v23416;

    // 0x142477d0c: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v23429;

    // 0x142477d1b: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t282;
    *(uint8_t*)0x7fff001febfe = t283;
    *(uint8_t*)0x7fff001febfd = t284;
    *(uint8_t*)0x7fff001febfc = t285;
    *(uint8_t*)0x7fff001febfb = t286;
    *(uint8_t*)0x7fff001febfa = t287;
    *(uint8_t*)0x7fff001febf9 = t288;
    *(uint64_t*)0x7fff001febf8 = v23442;

    // 0x142477d2a: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v23455;

    // 0x142477d39: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v23468;

    // 0x142477d48: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t289;
    *(uint8_t*)0x7fff001febf6 = t290;
    *(uint8_t*)0x7fff001febf5 = t291;
    *(uint8_t*)0x7fff001febf4 = t292;
    *(uint8_t*)0x7fff001febf3 = t293;
    *(uint8_t*)0x7fff001febf2 = t294;
    *(uint8_t*)0x7fff001febf1 = t295;
    *(uint64_t*)0x7fff001febf0 = v23481;

    // 0x142477d4f: mov qword ptr [r13 + r14], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v22913;

    // 0x142477d5c: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x1;
```

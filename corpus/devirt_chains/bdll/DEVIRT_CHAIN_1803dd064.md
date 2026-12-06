# Devirtualized pseudocode — chain bdll_1803dd064

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803dd064` |
| seed | `0x5997dfb0dbb407db` |
| insns_emulated | `988` |
| expected_insns | `896` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 878 |
| raw mem_writes | 1098 |
| stmts after lifting | 1976 |
| constant-only writes before fold | 1293 |
| constant-only writes after fold  | 1293 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 630 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x5c5b081c152fd583
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2853)
    t2 = (v2926 + v2907)
    t3 = (v2947 + v2907)
    t4 = (v3007 + v2988)
    t5 = (v3304 - v2853)
    t6 = (v3110 - v3424)
    t7 = (v3699 + v3672)
    t8 = (v3765 + v3706)
    t9 = (v5688 - v5690)
   t10 = -(v5690)
   t11 = (v5743 + v5769)
   t12 = (v5781 - v5769)
   t13 = (v5895 - v5889)
   t14 = (v5873 - v5903)
   t15 = (v6001 - v5997)
   t16 = (v6054 - v6009)
   t17 = (v6094 - v6110)
   t18 = (v6102 + v6110)
   t19 = (v6186 + v6184)
   t20 = (v6188 - v6236)
   t21 = (v6248 - v6323)
   t22 = (v6405 - v6421)
   t23 = (v6466 + v6468)
   t24 = (v6470 + v6216)
   t25 = (v6478 - v6516)
   t26 = (v6570 - v6588)
   t27 = (v6600 + v6741)
   t28 = (v6766 - v6768)
   t29 = (v6784 - v6768)
   t30 = (v6794 + v6812)
   t31 = (v6804 - v6812)
   t32 = (v6857 + v2805)
   t33 = (v6859 - v6893)
   t34 = (v6949 - v6945)
   t35 = (v6987 + v6965)
   t36 = (v7438 * v7436)
   t37 = (v7444 >> 0x20)
   t38 = (v7453 >> 0x3c)
   t39 = (v7446 >> (zext<64>(extract<7:0>(v7455)) & 0x3f))
   t40 = (v7462 ^ v7440)
   t41 = (v7469 * v7436)
   t42 = (v7476 ^ v7434)
   t43 = (v7487 * v7480)
   t44 = (v7493 ^ v7489)
   t45 = (v7480 * v7510)
   t46 = (v7516 ^ v7512)
   t47 = (v7535 * v7432)
   t48 = extract<127:64>((zext<?>(v7535) * 0xe9333a43))
   t49 = extract<63:0>(bvudiv(concat(v7538, v7537), zext<?>(v7324)))
   t50 = extract<63:0>(bvurem(concat(v7538, v7537), zext<?>(v7324)))
   t51 = extract<63:56>(v2059)
   t52 = extract<55:48>(v2059)
   t53 = extract<47:40>(v2059)
   t54 = extract<39:32>(v2059)
   t55 = extract<31:24>(v2059)
   t56 = extract<23:16>(v2059)
   t57 = extract<15:8>(v2059)
   t58 = extract<63:56>(v2050)
   t59 = extract<55:48>(v2050)
   t60 = extract<47:40>(v2050)
   t61 = extract<39:32>(v2050)
   t62 = extract<31:24>(v2050)
   t63 = extract<23:16>(v2050)
   t64 = extract<15:8>(v2050)
   t65 = extract<63:56>(v2056)
   t66 = extract<55:48>(v2056)
   t67 = extract<47:40>(v2056)
   t68 = extract<39:32>(v2056)
   t69 = extract<31:24>(v2056)
   t70 = extract<23:16>(v2056)
   t71 = extract<15:8>(v2056)
   t72 = extract<63:56>(v2048)
   t73 = extract<55:48>(v2048)
   t74 = extract<47:40>(v2048)
   t75 = extract<39:32>(v2048)
   t76 = extract<31:24>(v2048)
   t77 = extract<23:16>(v2048)
   t78 = extract<15:8>(v2048)
   t79 = extract<63:56>(v2049)
   t80 = extract<55:48>(v2049)
   t81 = extract<47:40>(v2049)
   t82 = extract<39:32>(v2049)
   t83 = extract<31:24>(v2049)
   t84 = extract<23:16>(v2049)
   t85 = extract<15:8>(v2049)
   t86 = extract<63:56>(v2055)
   t87 = extract<55:48>(v2055)
   t88 = extract<47:40>(v2055)
   t89 = extract<39:32>(v2055)
   t90 = extract<31:24>(v2055)
   t91 = extract<23:16>(v2055)
   t92 = extract<15:8>(v2055)
   t93 = extract<63:56>(v2054)
   t94 = extract<55:48>(v2054)
   t95 = extract<47:40>(v2054)
   t96 = extract<39:32>(v2054)
   t97 = extract<31:24>(v2054)
   t98 = extract<23:16>(v2054)
   t99 = extract<15:8>(v2054)
  t100 = extract<63:56>(v2051)
  t101 = extract<55:48>(v2051)
  t102 = extract<47:40>(v2051)
  t103 = extract<39:32>(v2051)
  t104 = extract<31:24>(v2051)
  t105 = extract<23:16>(v2051)
  t106 = extract<15:8>(v2051)
  t107 = extract<63:56>(v2247)
  t108 = extract<55:48>(v2247)
  t109 = extract<47:40>(v2247)
  t110 = extract<39:32>(v2247)
  t111 = extract<31:24>(v2247)
  t112 = extract<23:16>(v2247)
  t113 = extract<15:8>(v2247)
  t114 = extract<63:56>(v2058)
  t115 = extract<55:48>(v2058)
  t116 = extract<47:40>(v2058)
  t117 = extract<39:32>(v2058)
  t118 = extract<31:24>(v2058)
  t119 = extract<23:16>(v2058)
  t120 = extract<15:8>(v2058)
  t121 = extract<63:56>(v2053)
  t122 = extract<55:48>(v2053)
  t123 = extract<47:40>(v2053)
  t124 = extract<39:32>(v2053)
  t125 = extract<31:24>(v2053)
  t126 = extract<23:16>(v2053)
  t127 = extract<15:8>(v2053)
  t128 = extract<63:56>(v2057)
  t129 = extract<55:48>(v2057)
  t130 = extract<47:40>(v2057)
  t131 = extract<39:32>(v2057)
  t132 = extract<31:24>(v2057)
  t133 = extract<23:16>(v2057)
  t134 = extract<15:8>(v2057)
  t135 = extract<63:56>(v2805)
  t136 = extract<55:48>(v2805)
  t137 = extract<47:40>(v2805)
  t138 = extract<39:32>(v2805)
  t139 = extract<31:24>(v2805)
  t140 = extract<23:16>(v2805)
  t141 = extract<15:8>(v2805)
  t142 = extract<63:56>(v2928)
  t143 = extract<55:48>(v2928)
  t144 = extract<47:40>(v2928)
  t145 = extract<39:32>(v2928)
  t146 = extract<31:24>(v2928)
  t147 = extract<23:16>(v2928)
  t148 = extract<15:8>(v2928)
  t149 = extract<63:56>(v2949)
  t150 = extract<55:48>(v2949)
  t151 = extract<47:40>(v2949)
  t152 = extract<39:32>(v2949)
  t153 = extract<31:24>(v2949)
  t154 = extract<23:16>(v2949)
  t155 = extract<15:8>(v2949)
  t156 = extract<63:56>(v3009)
  t157 = extract<55:48>(v3009)
  t158 = extract<47:40>(v3009)
  t159 = extract<39:32>(v3009)
  t160 = extract<31:24>(v3009)
  t161 = extract<23:16>(v3009)
  t162 = extract<15:8>(v3009)
  t163 = extract<63:56>(v3041)
  t164 = extract<55:48>(v3041)
  t165 = extract<47:40>(v3041)
  t166 = extract<39:32>(v3041)
  t167 = extract<31:24>(v3041)
  t168 = extract<23:16>(v3041)
  t169 = extract<15:8>(v3041)
  t170 = extract<63:56>(v3054)
  t171 = extract<55:48>(v3054)
  t172 = extract<47:40>(v3054)
  t173 = extract<39:32>(v3054)
  t174 = extract<31:24>(v3054)
  t175 = extract<23:16>(v3054)
  t176 = extract<15:8>(v3054)
  t177 = extract<63:56>(v3069)
  t178 = extract<55:48>(v3069)
  t179 = extract<47:40>(v3069)
  t180 = extract<39:32>(v3069)
  t181 = extract<31:24>(v3069)
  t182 = extract<23:16>(v3069)
  t183 = extract<15:8>(v3069)
  t184 = extract<63:56>(v3082)
  t185 = extract<55:48>(v3082)
  t186 = extract<47:40>(v3082)
  t187 = extract<39:32>(v3082)
  t188 = extract<31:24>(v3082)
  t189 = extract<23:16>(v3082)
  t190 = extract<15:8>(v3082)
  t191 = extract<63:56>(v3095)
  t192 = extract<55:48>(v3095)
  t193 = extract<47:40>(v3095)
  t194 = extract<39:32>(v3095)
  t195 = extract<31:24>(v3095)
  t196 = extract<23:16>(v3095)
  t197 = extract<15:8>(v3095)
  t198 = extract<63:56>(v3682)
  t199 = extract<55:48>(v3682)
  t200 = extract<47:40>(v3682)
  t201 = extract<39:32>(v3682)
  t202 = extract<31:24>(v3682)
  t203 = extract<23:16>(v3682)
  t204 = extract<15:8>(v3682)
  t205 = extract<63:56>(v3930)
  t206 = extract<55:48>(v3930)
  t207 = extract<47:40>(v3930)
  t208 = extract<39:32>(v3930)
  t209 = extract<31:24>(v3930)
  t210 = extract<23:16>(v3930)
  t211 = extract<15:8>(v3930)
  t212 = extract<63:56>(v5795)
  t213 = extract<55:48>(v5795)
  t214 = extract<47:40>(v5795)
  t215 = extract<39:32>(v5795)
  t216 = extract<31:24>(v5795)
  t217 = extract<23:16>(v5795)
  t218 = extract<15:8>(v5795)
  t219 = extract<63:56>(v6136)
  t220 = extract<55:48>(v6136)
  t221 = extract<47:40>(v6136)
  t222 = extract<39:32>(v6136)
  t223 = extract<31:24>(v6136)
  t224 = extract<23:16>(v6136)
  t225 = extract<15:8>(v6136)
  t226 = extract<63:56>(v6745)
  t227 = extract<55:48>(v6745)
  t228 = extract<47:40>(v6745)
  t229 = extract<39:32>(v6745)
  t230 = extract<31:24>(v6745)
  t231 = extract<23:16>(v6745)
  t232 = extract<15:8>(v6745)
  t233 = extract<63:56>(v6836)
  t234 = extract<55:48>(v6836)
  t235 = extract<47:40>(v6836)
  t236 = extract<39:32>(v6836)
  t237 = extract<31:24>(v6836)
  t238 = extract<23:16>(v6836)
  t239 = extract<15:8>(v6836)
  t240 = extract<63:56>(v6995)
  t241 = extract<55:48>(v6995)
  t242 = extract<47:40>(v6995)
  t243 = extract<39:32>(v6995)
  t244 = extract<31:24>(v6995)
  t245 = extract<23:16>(v6995)
  t246 = extract<15:8>(v6995)
  t247 = extract<63:56>(v7360)
  t248 = extract<55:48>(v7360)
  t249 = extract<47:40>(v7360)
  t250 = extract<39:32>(v7360)
  t251 = extract<31:24>(v7360)
  t252 = extract<23:16>(v7360)
  t253 = extract<15:8>(v7360)
  t254 = extract<63:56>(v7318)
  t255 = extract<55:48>(v7318)
  t256 = extract<47:40>(v7318)
  t257 = extract<39:32>(v7318)
  t258 = extract<31:24>(v7318)
  t259 = extract<23:16>(v7318)
  t260 = extract<15:8>(v7318)
  t261 = extract<63:56>(v7352)
  t262 = extract<55:48>(v7352)
  t263 = extract<47:40>(v7352)
  t264 = extract<39:32>(v7352)
  t265 = extract<31:24>(v7352)
  t266 = extract<23:16>(v7352)
  t267 = extract<15:8>(v7352)
  t268 = (v7346 & v7495)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18011e7af: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e2e000: mov rbp, rsp
    rbp = v2770;

    // 0x180e2e00a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180e2e016: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180e2e025: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180e2e059: sub rcx, r11
    rcx = t1;

    // 0x180e2e05c: imul rcx, r9
    rcx = v2855;

    // 0x180e2e074: mov rax, rsi
    rax = v2887;

    // 0x180e2e08e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180e2e093: add rax, rdx
    rax = t2;

    // 0x180e2e09d: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180e2e0a5: add rax, rdx
    rax = t3;

    // 0x180e2e0ca: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180e2e0d2: add rax, rsi
    rax = t4;

    // 0x180e2e0dc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180e2e0e7: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180e2e0f3: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180e2e0fc: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x180e2e101: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x180e2e110: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180e2e11f: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180e2e12b: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180e2e133: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180e2e148: mov rsi, rdx
    rsi = v3112;

    // 0x180e2e15a: mov r8, rsi
    r8 = v3149;

    // 0x180e2e161: or rcx, r8
    rcx = v3116;

    // 0x180e2e18f: add rdx, r8
    rdx = v3227;

    // 0x180e2e1af: imul rdx, r9
    rdx = v3235;

    // 0x180e2e1d1: mov rcx, r10
    rcx = v3069;

    // 0x180e2e1d4: sub rcx, r11
    rcx = t5;

    // 0x180e2e1d7: imul rcx, r9
    rcx = v3306;

    // 0x180e2e1ec: mov rdx, rbx
    rdx = v3067;

    // 0x180e2e1ef: mov rsi, rbx
    rsi = v3067;

    // 0x180e2e20c: imul rcx, r9
    rcx = v3371;

    // 0x180e2e235: mov rbx, r11
    rbx = v2853;

    // 0x180e2e287: imul rdi, r13
    rdi = v3487;

    // 0x180e2e2d2: imul r8, rdx
    r8 = v3570;

    // 0x180e2e2fc: imul r10, r9
    r10 = v3609;

    // 0x180e2e310: sub rcx, r15
    rcx = v3647;

    // 0x180e2e320: sub rax, rbx
    rax = t6;

    // 0x180e2e323: mov rcx, r9
    rcx = v2851;

    // 0x180e2e326: imul rcx, rax
    rcx = v3672;

    // 0x180e2e33b: add r8, rax
    r8 = t7;

    // 0x180e2e34c: mov r12, r15
    r12 = v3108;

    // 0x180e2e34f: xor r12, rax
    r12 = v3714;

    // 0x180e2e356: mov rcx, r12
    rcx = v3736;

    // 0x180e2e35d: mov rbx, r12
    rbx = v3736;

    // 0x180e2e371: add rcx, r8
    rcx = t8;

    // 0x180e2e374: mov r8, rcx
    r8 = v3767;

    // 0x180e2e388: mov r12, r15
    r12 = v3108;

    // 0x180e2e38b: xor r12, rax
    r12 = v3788;

    // 0x180e2e392: mov rcx, r12
    rcx = v3799;

    // 0x180e2e399: mov rsi, r12
    rsi = v3799;

    // 0x180e2e3b7: mov rdx, r15
    rdx = v3108;

    // 0x180e2e3ba: xor rdx, r12
    rdx = v3846;

    // 0x180e2e3c1: mov rcx, rdx
    rcx = v3857;

    // 0x180e2e3c8: mov rax, rdx
    rax = v3857;

    // 0x180e2e3ea: imul r11, r9
    r11 = v3664;

    // 0x180e2e3ee: add r11, r15
    r11 = v3918;

    // 0x180e2e3f1: imul r8, r9
    r8 = v3775;

    // 0x180e2e418: mov rdx, r15
    rdx = v3108;

    // 0x180e2e41b: xor rdx, rax
    rdx = v3971;

    // 0x180e2e422: mov rcx, rdx
    rcx = v3982;

    // 0x180e2e429: mov r12, rdx
    r12 = v3982;

    // 0x180e2e46a: mov rdx, r15
    rdx = v3108;

    // 0x180e2e46d: xor rdx, rax
    rdx = v4063;

    // 0x180e2e474: mov rcx, rdx
    rcx = v4074;

    // 0x180e2e47b: mov rdi, rdx
    rdi = v4074;

    // 0x180e2e4b8: mov r11, r15
    r11 = v3108;

    // 0x180e2e4bb: xor r11, rdi
    r11 = v4163;

    // 0x180e2e4c2: mov rcx, r11
    rcx = v4174;

    // 0x180e2e4c9: mov rax, r11
    rax = v4174;

    // 0x180e2e4dd: mov rsi, r15
    rsi = v3108;

    // 0x180e2e4e0: xor rsi, rdx
    rsi = v4203;

    // 0x180e2e4e7: mov rcx, rsi
    rcx = v4214;

    // 0x180e2e4ee: mov rbx, rsi
    rbx = v4214;

    // 0x180e2e520: mov rsi, r15
    rsi = v3108;

    // 0x180e2e523: xor rsi, rdx
    rsi = v4281;

    // 0x180e2e52a: mov rcx, rsi
    rcx = v4292;

    // 0x180e2e531: mov rdi, rsi
    rdi = v4292;

    // 0x180e2e581: sub rdi, r10
    rdi = v4416;

    // 0x180e2e584: imul rdi, rdx
    rdi = v4418;

    // 0x180e2e598: mov r11, r15
    r11 = v3108;

    // 0x180e2e59b: xor r11, rsi
    r11 = v4439;

    // 0x180e2e5a2: mov rcx, r11
    rcx = v4450;

    // 0x180e2e5a9: mov rbx, r11
    rbx = v4450;

    // 0x180e2e5d2: mov rbx, rdx
    rbx = v4521;

    // 0x180e2e5df: mov rsi, r15
    rsi = v3108;

    // 0x180e2e5e2: xor rsi, rdx
    rsi = v4525;

    // 0x180e2e5e9: mov rcx, rsi
    rcx = v4536;

    // 0x180e2e5f0: mov r11, rsi
    r11 = v4536;

    // 0x180e2e615: add rdi, r10
    rdi = v4426;

    // 0x180e2e618: mov rax, r11
    rax = v4596;

    // 0x180e2e62f: add r8, rdi
    r8 = v4614;

    // 0x180e2e63c: mov rdi, r15
    rdi = v3108;

    // 0x180e2e63f: xor rdi, rsi
    rdi = v4654;

    // 0x180e2e646: mov rcx, rdi
    rcx = v4665;

    // 0x180e2e64d: mov rax, rdi
    rax = v4665;

    // 0x180e2e661: mov r9, r15
    r9 = v3108;

    // 0x180e2e664: xor r9, rdx
    r9 = v4694;

    // 0x180e2e66b: mov rcx, r9
    rcx = v4705;

    // 0x180e2e672: mov r11, r9
    r11 = v4705;

    // 0x180e2e6a4: mov rdi, r15
    rdi = v3108;

    // 0x180e2e6a7: xor rdi, rdx
    rdi = v4772;

    // 0x180e2e6ae: mov rcx, rdi
    rcx = v4783;

    // 0x180e2e6b5: mov r9, rdi
    r9 = v4783;

    // 0x180e2e6d6: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3530;

    // 0x180e2e6f6: imul r14, rdx
    r14 = v4852;

    // 0x180e2e712: mov r9, r15
    r9 = v3108;

    // 0x180e2e715: xor r9, rdx
    r9 = v4886;

    // 0x180e2e71c: mov rcx, r9
    rcx = v4908;

    // 0x180e2e723: mov r11, r9
    r11 = v4908;

    // 0x180e2e74c: mov rdi, rdx
    rdi = v4979;

    // 0x180e2e759: mov r9, r15
    r9 = v3108;

    // 0x180e2e75c: xor r9, rdx
    r9 = v4983;

    // 0x180e2e763: mov rcx, r9
    rcx = v4994;

    // 0x180e2e76a: mov r11, r9
    r11 = v4994;

    // 0x180e2e77a: mov r15, rdi
    r15 = v5025;

    // 0x180e2e78e: mov rax, r11
    rax = v5045;

    // 0x180e2e7ab: mov rax, qword ptr [rbp - 0x10]
    rax = v3682;

    // 0x180e2e7af: mov rax, qword ptr [rax + r12]
    rax = v3296;

    // 0x180e2e7bd: mov rdx, rax
    rdx = v5095;

    // 0x180e2e7c0: mov rsi, rax
    rsi = v5095;

    // 0x180e2e7ca: mov rcx, rdx
    rcx = v5110;

    // 0x180e2e7d1: mov rax, rdx
    rax = v5110;

    // 0x180e2e7e8: mov r11, rsi
    r11 = v5101;

    // 0x180e2e7f2: mov rcx, r11
    rcx = v5157;

    // 0x180e2e7f9: mov rdx, r11
    rdx = v5157;

    // 0x180e2e81b: mov r10, rsi
    r10 = v5101;

    // 0x180e2e81e: mov r13, rsi
    r13 = v5101;

    // 0x180e2e828: mov rcx, r10
    rcx = v5221;

    // 0x180e2e82f: mov r11, r10
    r11 = v5221;

    // 0x180e2e861: mov rax, qword ptr [rbp - 0x58]
    rax = v2818;

    // 0x180e2e867: mov r11, qword ptr [rbp - 0x30]
    r11 = v2851;

    // 0x180e2e86e: lea r10, [r14 + rdi]
    r10 = v4873;

    // 0x180e2e889: imul rsi, rax
    rsi = v5315;

    // 0x180e2e8a0: mov rax, r13
    rax = v5212;

    // 0x180e2e8b1: mov rcx, rax
    rcx = v5378;

    // 0x180e2e8b8: mov r11, rax
    r11 = v5378;

    // 0x180e2e8db: mov rax, qword ptr [rbp - 0x18]
    rax = v3930;

    // 0x180e2e8e6: mov r12, rcx
    r12 = v5446;

    // 0x180e2e8f3: mov r9, r13
    r9 = v5212;

    // 0x180e2e8fd: mov rcx, r9
    rcx = v5461;

    // 0x180e2e904: mov r13, r9
    r13 = v5461;

    // 0x180e2e922: mov rax, r13
    rax = v5510;

    // 0x180e2e92b: sub rax, rdi
    rax = v5538;

    // 0x180e2e95d: add rax, rcx
    rax = v5590;

    // 0x180e2e960: mov rsi, rax
    rsi = v5613;

    // 0x180e2e980: mov r8, qword ptr [rbp - 0x60]
    r8 = v4567;

    // 0x180e2e98c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3054;

    // 0x180e2e990: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3095;

    // 0x180e2e994: sub rdx, rcx
    rdx = t9;

    // 0x180e2e9a2: mov rax, rdi
    rax = v5711;

    // 0x180e2e9a9: sub r11, rcx
    r11 = t10;

    // 0x180e2e9ac: add rcx, rax
    rcx = v5690;

    // 0x180e2e9af: sub r11, rax
    r11 = v5735;

    // 0x180e2e9b2: sub rdx, rax
    rdx = v5692;

    // 0x180e2e9b5: mov r14, qword ptr [rbp - 0x10]
    r14 = v5323;

    // 0x180e2e9b9: imul r11, r14
    r11 = v5751;

    // 0x180e2e9bd: add rcx, r11
    rcx = t11;

    // 0x180e2e9c0: mov rax, rdx
    rax = v5759;

    // 0x180e2e9c3: sub rax, r11
    rax = t12;

    // 0x180e2e9ca: add rax, rcx
    rax = v5773;

    // 0x180e2e9cd: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x180e2e9e3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2818;

    // 0x180e2e9ea: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2869;

    // 0x180e2ea02: mov r9, qword ptr [rbp - 0x70]
    r9 = v4350;

    // 0x180e2ea06: mov rax, r9
    rax = v5869;

    // 0x180e2ea09: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2928;

    // 0x180e2ea14: sub rcx, rax
    rcx = v5850;

    // 0x180e2ea17: mov r10, qword ptr [rbp - 0x68]
    r10 = v4398;

    // 0x180e2ea1b: imul rcx, r10
    rcx = v5879;

    // 0x180e2ea1f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2949;

    // 0x180e2ea23: sub rdx, rax
    rdx = v5893;

    // 0x180e2ea26: add rax, rcx
    rax = v5889;

    // 0x180e2ea29: sub rdx, rcx
    rdx = t13;

    // 0x180e2ea2c: sub r11, rax
    r11 = t14;

    // 0x180e2ea2f: mov rcx, r11
    rcx = v5919;

    // 0x180e2ea32: mov rbx, r11
    rbx = v5919;

    // 0x180e2ea46: mov r11, rdi
    r11 = v5829;

    // 0x180e2ea50: mov rdi, rsi
    rdi = v5838;

    // 0x180e2ea53: mov rsi, r8
    rsi = v5946;

    // 0x180e2ea59: sub rsi, rcx
    rsi = v5969;

    // 0x180e2ea69: mov r12, qword ptr [rbp - 0x88]
    r12 = v4860;

    // 0x180e2ea70: imul rsi, r12
    rsi = v5987;

    // 0x180e2ea74: sub rdx, rcx
    rdx = v5911;

    // 0x180e2ea77: add rcx, rsi
    rcx = v5997;

    // 0x180e2ea7a: sub rdx, rsi
    rdx = t15;

    // 0x180e2ea92: mov rsi, rbx
    rsi = v5929;

    // 0x180e2ea95: sub rsi, rcx
    rsi = t16;

    // 0x180e2ea9e: mov rcx, rsi
    rcx = v6056;

    // 0x180e2eaa5: sub rdx, rcx
    rdx = v6017;

    // 0x180e2eaa8: sub rsi, rcx
    rsi = v6056;

    // 0x180e2eaab: add rax, rcx
    rax = v6072;

    // 0x180e2eaae: imul rdx, r14
    rdx = v6086;

    // 0x180e2eab2: sub rsi, rdx
    rsi = t17;

    // 0x180e2eab5: add rax, rdx
    rax = t18;

    // 0x180e2eab8: mov r8, qword ptr [rbp - 0x18]
    r8 = v5492;

    // 0x180e2eac0: add rax, rsi
    rax = v6122;

    // 0x180e2ead4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2970;

    // 0x180e2eaf5: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3009;

    // 0x180e2eafc: add r15, rax
    r15 = t19;

    // 0x180e2eaff: mov rax, r9
    rax = v5869;

    // 0x180e2eb06: mov rsi, r13
    rsi = v6176;

    // 0x180e2eb09: sub rsi, rax
    rsi = v6202;

    // 0x180e2eb0c: imul rsi, r10
    rsi = v6204;

    // 0x180e2eb10: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2988;

    // 0x180e2eb17: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3385;

    // 0x180e2eb21: sub rdx, rax
    rdx = v6220;

    // 0x180e2eb24: lea rdi, [rax + rsi]
    rdi = v6212;

    // 0x180e2eb2b: mov r14, rdx
    r14 = v6238;

    // 0x180e2eb2e: sub r15, rdi
    r15 = t20;

    // 0x180e2eb31: mov r9, r15
    r9 = v6248;

    // 0x180e2eb34: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4567;

    // 0x180e2eb4c: mov rdx, rcx
    rdx = v6164;

    // 0x180e2eb4f: mov rbx, rax
    rbx = v6273;

    // 0x180e2eb55: sub rbx, r9
    rbx = v6285;

    // 0x180e2eb65: imul rbx, r12
    rbx = v6303;

    // 0x180e2eb69: sub r14, r9
    r14 = v6246;

    // 0x180e2eb6c: add r9, rbx
    r9 = v6311;

    // 0x180e2eb72: sub r15, r9
    r15 = t21;

    // 0x180e2eb75: mov rbx, r15
    rbx = v6339;

    // 0x180e2eb7d: sub r14, rbx
    r14 = v6331;

    // 0x180e2eba4: sub r15, rbx
    r15 = v6339;

    // 0x180e2eba7: add rdi, rbx
    rdi = v6397;

    // 0x180e2ebaa: imul rcx, qword ptr [rbp - 0x10]
    rcx = v6363;

    // 0x180e2ebaf: sub r15, rcx
    r15 = t22;

    // 0x180e2ebb9: add rdi, r15
    rdi = v6433;

    // 0x180e2ebbc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x180e2ebc7: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3069;

    // 0x180e2ebd8: add r9, rcx
    r9 = t23;

    // 0x180e2ebdb: add r9, r10
    r9 = t24;

    // 0x180e2ebde: mov r10, qword ptr [rbp - 0x70]
    r10 = v4350;

    // 0x180e2ebe2: mov rcx, r10
    rcx = v6486;

    // 0x180e2ebe9: sub r13, rcx
    r13 = v6176;

    // 0x180e2ebec: mov r8, qword ptr [rbp - 0x68]
    r8 = v4398;

    // 0x180e2ebf0: imul r13, r8
    r13 = v6494;

    // 0x180e2ebf4: sub rax, rcx
    rax = v6273;

    // 0x180e2ebf7: add rcx, r13
    rcx = v6504;

    // 0x180e2ebfd: sub r9, rcx
    r9 = t25;

    // 0x180e2ec00: mov rdi, r9
    rdi = v6532;

    // 0x180e2ec07: sub rax, rdi
    rax = v6524;

    // 0x180e2ec10: sub r9, rdi
    r9 = v6532;

    // 0x180e2ec13: add r14, rdi
    r14 = v6562;

    // 0x180e2ec16: mov rcx, r12
    rcx = v5995;

    // 0x180e2ec19: imul rax, r12
    rax = v6554;

    // 0x180e2ec1d: sub r9, rax
    r9 = t26;

    // 0x180e2ec23: mov rax, qword ptr [rbp - 0xb0]
    rax = v5045;

    // 0x180e2ec4c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5032;

    // 0x180e2ec5e: add r12, rdx
    r12 = v6640;

    // 0x180e2ec61: imul r12, r8
    r12 = v6642;

    // 0x180e2ec7e: sub rdx, rax
    rdx = v6654;

    // 0x180e2ec8e: imul r11, rcx
    r11 = v6691;

    // 0x180e2ec9c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5323;

    // 0x180e2eca0: or rbx, rsi
    rbx = v6723;

    // 0x180e2eca3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5492;

    // 0x180e2eca7: or rbx, rdi
    rbx = v6725;

    // 0x180e2ecaa: imul r9, rbx
    r9 = v6592;

    // 0x180e2ecae: add r14, r9
    r14 = t27;

    // 0x180e2ecb1: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x180e2ecbc: mov rax, qword ptr [rbp - 0xf8]
    rax = v3082;

    // 0x180e2ecc3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3041;

    // 0x180e2ecca: sub rax, rcx
    rax = t28;

    // 0x180e2eccd: mov r14, qword ptr [rbp - 0x40]
    r14 = v5711;

    // 0x180e2ecd5: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5212;

    // 0x180e2ecdc: sub r10, rcx
    r10 = t29;

    // 0x180e2ecdf: lea r9, [r14 + rcx]
    r9 = v6768;

    // 0x180e2ece3: sub r10, r14
    r10 = v6786;

    // 0x180e2ece6: sub rax, r14
    rax = v6770;

    // 0x180e2ece9: imul r10, rsi
    r10 = v6796;

    // 0x180e2eced: add r9, r10
    r9 = t30;

    // 0x180e2ecf0: sub rax, r10
    rax = t31;

    // 0x180e2ecf7: add rax, r9
    rax = v6816;

    // 0x180e2ecfa: mov rdi, r8
    rdi = v6753;

    // 0x180e2ed04: mov rax, qword ptr [rbp - 0x108]
    rax = v2907;

    // 0x180e2ed0b: add rax, qword ptr [rbp - 0x110]
    rax = t32;

    // 0x180e2ed1c: mov r9, qword ptr [rbp - 0x70]
    r9 = v4350;

    // 0x180e2ed28: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5850;

    // 0x180e2ed2c: sub rsi, r9
    rsi = v6879;

    // 0x180e2ed2f: imul rsi, qword ptr [rbp - 0x68]
    rsi = v6881;

    // 0x180e2ed34: lea r14, [r9 + rsi]
    r14 = v6889;

    // 0x180e2ed38: sub rax, r14
    rax = t33;

    // 0x180e2ed3b: mov rcx, rax
    rcx = v6895;

    // 0x180e2ed43: mov r8, qword ptr [rbp - 0x50]
    r8 = v5946;

    // 0x180e2ed47: sub r8, r9
    r8 = v6909;

    // 0x180e2ed4d: sub r8, rcx
    r8 = v6919;

    // 0x180e2ed5d: imul r8, qword ptr [rbp - 0x88]
    r8 = v6937;

    // 0x180e2ed65: sub rax, rcx
    rax = v6895;

    // 0x180e2ed68: sub rax, r8
    rax = t34;

    // 0x180e2ed6b: imul rax, rbx
    rax = v6957;

    // 0x180e2ed6f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6035;

    // 0x180e2ed76: add rsi, rcx
    rsi = v6971;

    // 0x180e2ed7c: add rsi, rax
    rsi = t35;

    // 0x180e2ed94: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3108;

    // 0x180e2edb9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5492;

    // 0x180e2edbd: or r9, rcx
    r9 = v7061;

    // 0x180e2edd1: add r8, r9
    r8 = v7076;

    // 0x180e2eddb: add r15, qword ptr [rbp - 0x90]
    r15 = v4596;

    // 0x180e2ede2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5510;

    // 0x180e2ee0e: add r8, rax
    r8 = v7141;

    // 0x180e2ee18: sub rdx, r13
    rdx = v6703;

    // 0x180e2ee28: imul rax, qword ptr [rbp - 0x10]
    rax = v7182;

    // 0x180e2ee41: add r10, qword ptr [rbp - 0xf0]
    r10 = v3067;

    // 0x180e2ee4b: add r10, qword ptr [rbp - 0x28]
    r10 = v7224;

    // 0x180e2ee52: add r10, r13
    r10 = v7240;

    // 0x180e2ee58: add r10, r8
    r10 = v7256;

    // 0x180e2ee6f: mov r12, rdi
    r12 = v6844;

    // 0x180e2ee79: pop rbp
    rbp = v2057;

    // 0x1803ba09b: mov rsp, r12
    rsp = v7290;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5795;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6136;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6445;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6745;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6836;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6995;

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
    rax = v7084;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7334;

    // 0x18014a178: mov rax, rcx
    rax = v7332;

    // 0x18014a185: mov rsi, rcx
    rsi = v7332;

    // 0x18014a188: imul rsi, r11
    rsi = t36;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7440;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t37;

    // 0x18014a193: mov rcx, rsi
    rcx = v7440;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t38;

    // 0x18014a19a: shr rdx, cl
    rdx = t39;

    // 0x18014a19d: xor rdx, rsi
    rdx = t40;

    // 0x18014a1a0: imul rdx, r11
    rdx = t41;

    // 0x18014a1a4: xor rdx, rax
    rdx = t42;

    // 0x18014a1b1: imul rax, rdx
    rax = t43;

    // 0x18014a1bf: xor rcx, rax
    rcx = t44;

    // 0x18014a1d1: imul rdx, rax
    rdx = t45;

    // 0x18014a1df: xor rsi, rdx
    rsi = t46;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7495;

    // 0x18014a1ea: mov rax, r11
    rax = v7525;

    // 0x18014a1ed: mul r10
    rax = t47;
    rdx = t48;

    // 0x18014a1f0: div r8
    rax = t49;
    rdx = t50;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t51;
    *(uint8_t*)0x7fff001fee4e = t52;
    *(uint8_t*)0x7fff001fee4d = t53;
    *(uint8_t*)0x7fff001fee4c = t54;
    *(uint8_t*)0x7fff001fee4b = t55;
    *(uint8_t*)0x7fff001fee4a = t56;
    *(uint8_t*)0x7fff001fee49 = t57;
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
    *(uint8_t*)0x7fff001fee7f = t58;
    *(uint8_t*)0x7fff001fee7e = t59;
    *(uint8_t*)0x7fff001fee7d = t60;
    *(uint8_t*)0x7fff001fee7c = t61;
    *(uint8_t*)0x7fff001fee7b = t62;
    *(uint8_t*)0x7fff001fee7a = t63;
    *(uint8_t*)0x7fff001fee79 = t64;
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
    *(uint8_t*)0x7fff001fee27 = t65;
    *(uint8_t*)0x7fff001fee26 = t66;
    *(uint8_t*)0x7fff001fee25 = t67;
    *(uint8_t*)0x7fff001fee24 = t68;
    *(uint8_t*)0x7fff001fee23 = t69;
    *(uint8_t*)0x7fff001fee22 = t70;
    *(uint8_t*)0x7fff001fee21 = t71;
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
    *(uint8_t*)0x7fff001feebf = t72;
    *(uint8_t*)0x7fff001feebe = t73;
    *(uint8_t*)0x7fff001feebd = t74;
    *(uint8_t*)0x7fff001feebc = t75;
    *(uint8_t*)0x7fff001feebb = t76;
    *(uint8_t*)0x7fff001feeba = t77;
    *(uint8_t*)0x7fff001feeb9 = t78;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t79;
    *(uint8_t*)0x7fff001feec6 = t80;
    *(uint8_t*)0x7fff001feec5 = t81;
    *(uint8_t*)0x7fff001feec4 = t82;
    *(uint8_t*)0x7fff001feec3 = t83;
    *(uint8_t*)0x7fff001feec2 = t84;
    *(uint8_t*)0x7fff001feec1 = t85;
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
    *(uint8_t*)0x7fff001feee7 = t86;
    *(uint8_t*)0x7fff001feee6 = t87;
    *(uint8_t*)0x7fff001feee5 = t88;
    *(uint8_t*)0x7fff001feee4 = t89;
    *(uint8_t*)0x7fff001feee3 = t90;
    *(uint8_t*)0x7fff001feee2 = t91;
    *(uint8_t*)0x7fff001feee1 = t92;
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
    *(uint8_t*)0x7fff001feeff = t93;
    *(uint8_t*)0x7fff001feefe = t94;
    *(uint8_t*)0x7fff001feefd = t95;
    *(uint8_t*)0x7fff001feefc = t96;
    *(uint8_t*)0x7fff001feefb = t97;
    *(uint8_t*)0x7fff001feefa = t98;
    *(uint8_t*)0x7fff001feef9 = t99;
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
    *(uint8_t*)0x7fff001fef0f = t100;
    *(uint8_t*)0x7fff001fef0e = t101;
    *(uint8_t*)0x7fff001fef0d = t102;
    *(uint8_t*)0x7fff001fef0c = t103;
    *(uint8_t*)0x7fff001fef0b = t104;
    *(uint8_t*)0x7fff001fef0a = t105;
    *(uint8_t*)0x7fff001fef09 = t106;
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
    *(uint8_t*)0x7fff001fef37 = t107;
    *(uint8_t*)0x7fff001fef36 = t108;
    *(uint8_t*)0x7fff001fef35 = t109;
    *(uint8_t*)0x7fff001fef34 = t110;
    *(uint8_t*)0x7fff001fef33 = t111;
    *(uint8_t*)0x7fff001fef32 = t112;
    *(uint8_t*)0x7fff001fef31 = t113;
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
    *(uint8_t*)0x7fff001fef67 = t114;
    *(uint8_t*)0x7fff001fef66 = t115;
    *(uint8_t*)0x7fff001fef65 = t116;
    *(uint8_t*)0x7fff001fef64 = t117;
    *(uint8_t*)0x7fff001fef63 = t118;
    *(uint8_t*)0x7fff001fef62 = t119;
    *(uint8_t*)0x7fff001fef61 = t120;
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
    *(uint8_t*)0x7fff001fef7f = t121;
    *(uint8_t*)0x7fff001fef7e = t122;
    *(uint8_t*)0x7fff001fef7d = t123;
    *(uint8_t*)0x7fff001fef7c = t124;
    *(uint8_t*)0x7fff001fef7b = t125;
    *(uint8_t*)0x7fff001fef7a = t126;
    *(uint8_t*)0x7fff001fef79 = t127;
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
    *(uint8_t*)0x7fff001fefbf = t128;
    *(uint8_t*)0x7fff001fefbe = t129;
    *(uint8_t*)0x7fff001fefbd = t130;
    *(uint8_t*)0x7fff001fefbc = t131;
    *(uint8_t*)0x7fff001fefbb = t132;
    *(uint8_t*)0x7fff001fefba = t133;
    *(uint8_t*)0x7fff001fefb9 = t134;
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

    // 0x1803dd07b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18011e7c0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18011e7d1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e2dfff: push rbp
    *(uint8_t*)0x7fff001fee37 = t128;
    *(uint8_t*)0x7fff001fee36 = t129;
    *(uint8_t*)0x7fff001fee35 = t130;
    *(uint8_t*)0x7fff001fee34 = t131;
    *(uint8_t*)0x7fff001fee33 = t132;
    *(uint8_t*)0x7fff001fee32 = t133;
    *(uint8_t*)0x7fff001fee31 = t134;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e2e012: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x180e2e01e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t135;
    *(uint8_t*)0x7fff001fed26 = t136;
    *(uint8_t*)0x7fff001fed25 = t137;
    *(uint8_t*)0x7fff001fed24 = t138;
    *(uint8_t*)0x7fff001fed23 = t139;
    *(uint8_t*)0x7fff001fed22 = t140;
    *(uint8_t*)0x7fff001fed21 = t141;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x180e2e037: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6bfaf0efb171c75;

    // 0x180e2e03a: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180e2e04b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6bfaf0efb171c76;

    // 0x180e2e06d: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2869;

    // 0x180e2e087: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x90;
    *(uint8_t*)0x7fff001fed2e = 0x93;
    *(uint8_t*)0x7fff001fed2d = 0x91;
    *(uint8_t*)0x7fff001fed2c = 0x84;
    *(uint8_t*)0x7fff001fed2b = 0xc2;
    *(uint8_t*)0x7fff001fed2a = 0x84;
    *(uint8_t*)0x7fff001fed29 = 0x83;
    *(uint64_t*)0x7fff001fed28 = v2907;

    // 0x180e2e096: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t142;
    *(uint8_t*)0x7fff001fed76 = t143;
    *(uint8_t*)0x7fff001fed75 = t144;
    *(uint8_t*)0x7fff001fed74 = t145;
    *(uint8_t*)0x7fff001fed73 = t146;
    *(uint8_t*)0x7fff001fed72 = t147;
    *(uint8_t*)0x7fff001fed71 = t148;
    *(uint64_t*)0x7fff001fed70 = v2928;

    // 0x180e2e0a8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t149;
    *(uint8_t*)0x7fff001fede6 = t150;
    *(uint8_t*)0x7fff001fede5 = t151;
    *(uint8_t*)0x7fff001fede4 = t152;
    *(uint8_t*)0x7fff001fede3 = t153;
    *(uint8_t*)0x7fff001fede2 = t154;
    *(uint8_t*)0x7fff001fede1 = t155;
    *(uint64_t*)0x7fff001fede0 = v2949;

    // 0x180e2e0b9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc7;
    *(uint8_t*)0x7fff001fed66 = 0x2f;
    *(uint8_t*)0x7fff001fed65 = 0xad;
    *(uint8_t*)0x7fff001fed64 = 0xd5;
    *(uint8_t*)0x7fff001fed63 = 0x4a;
    *(uint8_t*)0x7fff001fed62 = 0xb2;
    *(uint8_t*)0x7fff001fed61 = 0xac;
    *(uint64_t*)0x7fff001fed60 = v2970;

    // 0x180e2e0c3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x38;
    *(uint8_t*)0x7fff001fed4e = 0xcf;
    *(uint8_t*)0x7fff001fed4d = 0xd2;
    *(uint8_t*)0x7fff001fed4c = 0x2b;
    *(uint8_t*)0x7fff001fed4b = 0xb5;
    *(uint8_t*)0x7fff001fed4a = 0x2d;
    *(uint8_t*)0x7fff001fed49 = 0x63;
    *(uint64_t*)0x7fff001fed48 = v2988;

    // 0x180e2e0d5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t156;
    *(uint8_t*)0x7fff001fed5e = t157;
    *(uint8_t*)0x7fff001fed5d = t158;
    *(uint8_t*)0x7fff001fed5c = t159;
    *(uint8_t*)0x7fff001fed5b = t160;
    *(uint8_t*)0x7fff001fed5a = t161;
    *(uint8_t*)0x7fff001fed59 = t162;
    *(uint64_t*)0x7fff001fed58 = v3009;

    // 0x180e2e0e0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xb1;
    *(uint8_t*)0x7fff001fed9e = 0x67;
    *(uint8_t*)0x7fff001fed9d = 0xf0;
    *(uint8_t*)0x7fff001fed9c = 0xb6;
    *(uint8_t*)0x7fff001fed9b = 0x95;
    *(uint8_t*)0x7fff001fed9a = 0x1c;
    *(uint8_t*)0x7fff001fed99 = 0x3c;
    *(uint64_t*)0x7fff001fed98 = v3028;

    // 0x180e2e0ec: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t163;
    *(uint8_t*)0x7fff001fed36 = t164;
    *(uint8_t*)0x7fff001fed35 = t165;
    *(uint8_t*)0x7fff001fed34 = t166;
    *(uint8_t*)0x7fff001fed33 = t167;
    *(uint8_t*)0x7fff001fed32 = t168;
    *(uint8_t*)0x7fff001fed31 = t169;
    *(uint64_t*)0x7fff001fed30 = v3041;

    // 0x180e2e0f8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t170;
    *(uint8_t*)0x7fff001fedf6 = t171;
    *(uint8_t*)0x7fff001fedf5 = t172;
    *(uint8_t*)0x7fff001fedf4 = t173;
    *(uint8_t*)0x7fff001fedf3 = t174;
    *(uint8_t*)0x7fff001fedf2 = t175;
    *(uint8_t*)0x7fff001fedf1 = t176;
    *(uint64_t*)0x7fff001fedf0 = v3054;

    // 0x180e2e109: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t177;
    *(uint8_t*)0x7fff001fed56 = t178;
    *(uint8_t*)0x7fff001fed55 = t179;
    *(uint8_t*)0x7fff001fed54 = t180;
    *(uint8_t*)0x7fff001fed53 = t181;
    *(uint8_t*)0x7fff001fed52 = t182;
    *(uint8_t*)0x7fff001fed51 = t183;
    *(uint64_t*)0x7fff001fed50 = v3069;

    // 0x180e2e118: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t184;
    *(uint8_t*)0x7fff001fed3e = t185;
    *(uint8_t*)0x7fff001fed3d = t186;
    *(uint8_t*)0x7fff001fed3c = t187;
    *(uint8_t*)0x7fff001fed3b = t188;
    *(uint8_t*)0x7fff001fed3a = t189;
    *(uint8_t*)0x7fff001fed39 = t190;
    *(uint64_t*)0x7fff001fed38 = v3082;

    // 0x180e2e127: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t191;
    *(uint8_t*)0x7fff001fedfe = t192;
    *(uint8_t*)0x7fff001fedfd = t193;
    *(uint8_t*)0x7fff001fedfc = t194;
    *(uint8_t*)0x7fff001fedfb = t195;
    *(uint8_t*)0x7fff001fedfa = t196;
    *(uint8_t*)0x7fff001fedf9 = t197;
    *(uint64_t*)0x7fff001fedf8 = v3095;

    // 0x180e2e151: cmp ecx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e2e16b: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e2e1b3: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x31;
    *(uint8_t*)0x19 = 0xfc;
    *(uint64_t*)0x18 = v3262;

    // 0x180e2e1db: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7 = 0xf6;
    *(uint8_t*)0x6 = 0xd5;
    *(uint8_t*)0x5 = 0xab;
    *(uint8_t*)0x4 = 0xfe;
    *(uint8_t*)0x3 = 0xee;
    *(uint8_t*)0x2 = 0x8a;
    *(uint8_t*)0x1 = 0xf5;
    *(uint64_t*)0x0 = v3296;

    // 0x180e2e1f2: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v3067;

    // 0x180e2e21d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x9f;
    *(uint8_t*)0x7fff001fed6e = 0xc3;
    *(uint8_t*)0x7fff001fed6d = 0xe1;
    *(uint8_t*)0x7fff001fed6c = 0xc;
    *(uint8_t*)0x7fff001fed6b = 0x11;
    *(uint8_t*)0x7fff001fed6a = 0xed;
    *(uint8_t*)0x7fff001fed69 = 0xe9;
    *(uint64_t*)0x7fff001fed68 = v3385;

    // 0x180e2e231: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x180320ccf = 0x0;
    *(uint8_t*)0x180320cce = 0x0;
    *(uint8_t*)0x180320ccd = 0x0;
    *(uint8_t*)0x180320ccc = 0x0;
    *(uint8_t*)0x180320ccb = 0xe9;
    *(uint8_t*)0x180320cca = 0x33;
    *(uint8_t*)0x180320cc9 = 0x3a;
    *(uint64_t*)0x180320cc8 = v3405;

    // 0x180e2e24f: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x56b1793db4b37151;

    // 0x180e2e252: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180e2e263: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x56b1793db4b37152;

    // 0x180e2e295: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x220a310587ffe2eb;

    // 0x180e2e298: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180e2e2a8: cmp r14, r8
    *(bytes<0>*)<sym> = 0x220a310587ffe2ec;

    // 0x180e2e2ae: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3530;

    // 0x180e2e32a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
    *(uint64_t*)0x7fff001fee20 = v3682;

    // 0x180e2e348: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x180e2e3e6: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2851;

    // 0x180e2e3f5: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t205;
    *(uint8_t*)0x7fff001fee1e = t206;
    *(uint8_t*)0x7fff001fee1d = t207;
    *(uint8_t*)0x7fff001fee1c = t208;
    *(uint8_t*)0x7fff001fee1b = t209;
    *(uint8_t*)0x7fff001fee1a = t210;
    *(uint8_t*)0x7fff001fee19 = t211;
    *(uint64_t*)0x7fff001fee18 = v3930;

    // 0x180e2e408: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc1efc33cf2fc7f54;

    // 0x180e2e43d: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x180320cd7 = 0x0;
    *(uint8_t*)0x180320cd6 = 0x0;
    *(uint8_t*)0x180320cd5 = 0x0;
    *(uint8_t*)0x180320cd4 = 0x0;
    *(uint8_t*)0x180320cd3 = 0x39;
    *(uint8_t*)0x180320cd2 = 0xd1;
    *(uint8_t*)0x180320cd1 = 0x89;
    *(uint64_t*)0x180320cd0 = v3922;

    // 0x180e2e457: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc6d5ced8d0976bbe;

    // 0x180e2e488: mov dword ptr [rbp - 0x80], r8d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180e2e4a2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x82fab6a526f65fe5;

    // 0x180e2e4ab: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x180e2e558: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4350;

    // 0x180e2e566: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x82;

    // 0x180e2e56c: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0xcc;
    *(uint8_t*)0x7fff001fedde = 0x23;
    *(uint8_t*)0x7fff001feddd = 0xfc;
    *(uint8_t*)0x7fff001feddc = 0x2f;
    *(uint8_t*)0x7fff001feddb = 0xa3;
    *(uint8_t*)0x7fff001fedda = 0x95;
    *(uint8_t*)0x7fff001fedd9 = 0x89;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x180e2e573: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4398;

    // 0x180e2e5cc: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb448b0ad744ead1e;

    // 0x180e2e600: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4567;

    // 0x180e2e60e: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x8b;
    *(uint8_t*)0x7fff001feda6 = 0x68;
    *(uint8_t*)0x7fff001feda5 = 0x25;
    *(uint8_t*)0x7fff001feda4 = 0xca;
    *(uint8_t*)0x7fff001feda3 = 0x84;
    *(uint8_t*)0x7fff001feda2 = 0x8c;
    *(uint8_t*)0x7fff001feda1 = 0x81;
    *(uint64_t*)0x7fff001feda0 = v4596;

    // 0x180e2e6ef: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4860;

    // 0x180e2e70b: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3108;

    // 0x180e2e746: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2580c01d0b607ba6;

    // 0x180e2e787: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0xc2;
    *(uint8_t*)0x7fff001fed86 = 0x11;
    *(uint8_t*)0x7fff001fed85 = 0x98;
    *(uint8_t*)0x7fff001fed84 = 0x10;
    *(uint8_t*)0x7fff001fed83 = 0x8e;
    *(uint8_t*)0x7fff001fed82 = 0xd;
    *(uint8_t*)0x7fff001fed81 = 0x18;
    *(uint64_t*)0x7fff001fed80 = v5045;

    // 0x180e2e885: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5323;

    // 0x180e2e8a3: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xf6;
    *(uint8_t*)0x7fff001fed96 = 0xd5;
    *(uint8_t*)0x7fff001fed95 = 0xab;
    *(uint8_t*)0x7fff001fed94 = 0xfe;
    *(uint8_t*)0x7fff001fed93 = 0xee;
    *(uint8_t*)0x7fff001fed92 = 0x8a;
    *(uint8_t*)0x7fff001fed91 = 0xf5;
    *(uint64_t*)0x7fff001fed90 = v5212;

    // 0x180e2e8d8: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf49f7955fc1562fb;

    // 0x180e2e91e: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x5a;
    *(uint8_t*)0x7fff001fee06 = 0x2f;
    *(uint8_t*)0x7fff001fee05 = 0xd8;
    *(uint8_t*)0x7fff001fee04 = 0x22;
    *(uint8_t*)0x7fff001fee03 = 0xba;
    *(uint8_t*)0x7fff001fee02 = 0x3b;
    *(uint8_t*)0x7fff001fee01 = 0x58;
    *(uint64_t*)0x7fff001fee00 = v5510;

    // 0x180e2e959: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5492;

    // 0x180e2e963: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x13;
    *(uint8_t*)0x7fff001fed8e = 0x46;
    *(uint8_t*)0x7fff001fed8d = 0x97;
    *(uint8_t*)0x7fff001fed8c = 0x17;
    *(uint8_t*)0x7fff001fed8b = 0xb3;
    *(uint8_t*)0x7fff001fed8a = 0xe3;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v5613;

    // 0x180e2e997: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5032;

    // 0x180e2e99e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5711;

    // 0x180e2e9d1: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = 0x13;
    *(uint8_t*)0x7fff001fee46 = 0x46;
    *(uint8_t*)0x7fff001fee45 = 0x97;
    *(uint8_t*)0x7fff001fee44 = 0x17;
    *(uint8_t*)0x7fff001fee43 = 0xb3;
    *(uint8_t*)0x7fff001fee42 = 0xe3;
    *(uint8_t*)0x7fff001fee41 = 0xff;
    *(uint64_t*)0x7fff001fee40 = v5621;

    // 0x180e2e9d5: mov qword ptr [r13 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t212;
    *(uint8_t*)0x7fff001fee7e = t213;
    *(uint8_t*)0x7fff001fee7d = t214;
    *(uint8_t*)0x7fff001fee7c = t215;
    *(uint8_t*)0x7fff001fee7b = t216;
    *(uint8_t*)0x7fff001fee7a = t217;
    *(uint8_t*)0x7fff001fee79 = t218;
    *(uint64_t*)0x7fff001fee78 = v5795;

    // 0x180e2e9fe: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xe3;
    *(uint8_t*)0x7fff001fedfe = 0xf1;
    *(uint8_t*)0x7fff001fedfd = 0x4c;
    *(uint8_t*)0x7fff001fedfc = 0x2e;
    *(uint8_t*)0x7fff001fedfb = 0x24;
    *(uint8_t*)0x7fff001fedfa = 0xd9;
    *(uint8_t*)0x7fff001fedf9 = 0x3;
    *(uint64_t*)0x7fff001fedf8 = v5850;

    // 0x180e2ea4c: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x30;
    *(uint8_t*)0x7fff001fede5 = 0x27;
    *(uint8_t*)0x7fff001fede4 = 0x6b;
    *(uint8_t*)0x7fff001fede3 = 0xa5;
    *(uint8_t*)0x7fff001fede2 = 0xbc;
    *(uint8_t*)0x7fff001fede1 = 0x44;
    *(uint64_t*)0x7fff001fede0 = v5946;

    // 0x180e2ea8e: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x6f;
    *(uint8_t*)0x7fff001fedee = 0x6c;
    *(uint8_t*)0x7fff001feded = 0x6e;
    *(uint8_t*)0x7fff001fedec = 0x7b;
    *(uint8_t*)0x7fff001fedeb = 0x3d;
    *(uint8_t*)0x7fff001fedea = 0x7b;
    *(uint8_t*)0x7fff001fede9 = 0x7c;
    *(uint64_t*)0x7fff001fede8 = v6035;

    // 0x180e2eac3: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t219;
    *(uint8_t*)0x7fff001feebe = t220;
    *(uint8_t*)0x7fff001feebd = t221;
    *(uint8_t*)0x7fff001feebc = t222;
    *(uint8_t*)0x7fff001feebb = t223;
    *(uint8_t*)0x7fff001feeba = t224;
    *(uint8_t*)0x7fff001feeb9 = t225;
    *(uint64_t*)0x7fff001feeb8 = v6136;

    // 0x180e2ebc0: mov qword ptr [rcx + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0xe9;
    *(uint8_t*)0x7fff001feec2 = 0x33;
    *(uint8_t*)0x7fff001feec1 = 0x3a;
    *(uint64_t*)0x7fff001feec0 = v6445;

    // 0x180e2ec7a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6666;

    // 0x180e2ecb5: mov qword ptr [r8 + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t226;
    *(uint8_t*)0x7fff001feee6 = t227;
    *(uint8_t*)0x7fff001feee5 = t228;
    *(uint8_t*)0x7fff001feee4 = t229;
    *(uint8_t*)0x7fff001feee3 = t230;
    *(uint8_t*)0x7fff001feee2 = t231;
    *(uint8_t*)0x7fff001feee1 = t232;
    *(uint64_t*)0x7fff001feee0 = v6745;

    // 0x180e2ecfd: mov qword ptr [r8 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t233;
    *(uint8_t*)0x7fff001fef0e = t234;
    *(uint8_t*)0x7fff001fef0d = t235;
    *(uint8_t*)0x7fff001fef0c = t236;
    *(uint8_t*)0x7fff001fef0b = t237;
    *(uint8_t*)0x7fff001fef0a = t238;
    *(uint8_t*)0x7fff001fef09 = t239;
    *(uint64_t*)0x7fff001fef08 = v6836;

    // 0x180e2ed7f: mov qword ptr [rdi + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t240;
    *(uint8_t*)0x7fff001fef36 = t241;
    *(uint8_t*)0x7fff001fef35 = t242;
    *(uint8_t*)0x7fff001fef34 = t243;
    *(uint8_t*)0x7fff001fef33 = t244;
    *(uint8_t*)0x7fff001fef32 = t245;
    *(uint8_t*)0x7fff001fef31 = t246;
    *(uint64_t*)0x7fff001fef30 = v6995;

    // 0x180e2edd4: mov qword ptr [rdi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v7084;

    // 0x180e2ee11: mov qword ptr [rdi + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0x9c;
    *(uint8_t*)0x7fff001fefde = 0xd6;
    *(uint8_t*)0x7fff001fefdd = 0xc2;
    *(uint8_t*)0x7fff001fefdc = 0xc;
    *(uint8_t*)0x7fff001fefdb = 0x36;
    *(uint8_t*)0x7fff001fefda = 0x2b;
    *(uint8_t*)0x7fff001fefd9 = 0xcf;
    *(uint64_t*)0x7fff001fefd8 = v7153;

    // 0x1803ba09e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x1803ba0a3;

    // 0x1803ba0ab: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x1803ba0b0;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t247;
    *(uint8_t*)0x7fff001feff6 = t248;
    *(uint8_t*)0x7fff001feff5 = t249;
    *(uint8_t*)0x7fff001feff4 = t250;
    *(uint8_t*)0x7fff001feff3 = t251;
    *(uint8_t*)0x7fff001feff2 = t252;
    *(uint8_t*)0x7fff001feff1 = t253;
    *(uint64_t*)0x7fff001feff0 = v7360;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t254;
    *(uint8_t*)0x7fff001fefee = t255;
    *(uint8_t*)0x7fff001fefed = t256;
    *(uint8_t*)0x7fff001fefec = t257;
    *(uint8_t*)0x7fff001fefeb = t258;
    *(uint8_t*)0x7fff001fefea = t259;
    *(uint8_t*)0x7fff001fefe9 = t260;
    *(uint64_t*)0x7fff001fefe8 = v7318;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t261;
    *(uint8_t*)0x7fff001fefe6 = t262;
    *(uint8_t*)0x7fff001fefe5 = t263;
    *(uint8_t*)0x7fff001fefe4 = t264;
    *(uint8_t*)0x7fff001fefe3 = t265;
    *(uint8_t*)0x7fff001fefe2 = t266;
    *(uint8_t*)0x7fff001fefe1 = t267;
    *(uint64_t*)0x7fff001fefe0 = v7352;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7346;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t268;
```

# Devirtualized pseudocode — chain bdll_180405122

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180405122` |
| seed | `0xb953a5511fd752bf` |
| insns_emulated | `989` |
| expected_insns | `897` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 882 |
| raw mem_writes | 1131 |
| stmts after lifting | 2013 |
| constant-only writes before fold | 1360 |
| constant-only writes after fold  | 1360 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 671 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xbdbfe6dbd3913b90
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2865 - v2878)
    t2 = (v3009 + v2922)
    t3 = (v3011 + v2922)
    t4 = (v3013 + v3106)
    t5 = (v3709 - v2878)
    t6 = (v3007 - v2878)
    t7 = (v4356 + v4346)
    t8 = (v4371 + v4363)
    t9 = (v4387 + v4346)
   t10 = (v4394 - v4381)
   t11 = (v4410 + v4402)
   t12 = (v4428 + v4346)
   t13 = (v2878 + v4381)
   t14 = (v4435 - v4381)
   t15 = (v4456 + v4472)
   t16 = (v4464 - v4472)
   t17 = (v4543 + v4495)
   t18 = (v6271 + v6269)
   t19 = (v6689 - v6691)
   t20 = (v6729 - v6737)
   t21 = (v6839 - v6835)
   t22 = (v6855 + v6835)
   t23 = (v6920 - v6894)
   t24 = (v6922 - v6418)
   t25 = (v6930 - v6468)
   t26 = (v6993 + v6995)
   t27 = (v6997 + v3106)
   t28 = (v7031 + v6912)
   t29 = (v7064 - v7062)
   t30 = (v7078 - v7062)
   t31 = (v7100 + v7096)
   t32 = (v7102 - v7096)
   t33 = (v7149 + v2865)
   t34 = (v7159 + v6809)
   t35 = (v7554 * v7552)
   t36 = (v7560 >> 0x20)
   t37 = (v7569 >> 0x3c)
   t38 = (v7562 >> (zext<64>(extract<7:0>(v7571)) & 0x3f))
   t39 = (v7578 ^ v7556)
   t40 = (v7585 * v7552)
   t41 = (v7592 ^ v7550)
   t42 = (v7603 * v7596)
   t43 = (v7609 ^ v7605)
   t44 = (v7596 * v7626)
   t45 = (v7632 ^ v7628)
   t46 = (v7651 * v7548)
   t47 = extract<127:64>((zext<?>(v7651) * 0x62c4df90))
   t48 = extract<63:0>(bvudiv(concat(v7654, v7653), 0x0))
   t49 = extract<63:0>(bvurem(concat(v7654, v7653), 0x0))
   t50 = extract<63:56>(v2059)
   t51 = extract<55:48>(v2059)
   t52 = extract<47:40>(v2059)
   t53 = extract<39:32>(v2059)
   t54 = extract<31:24>(v2059)
   t55 = extract<23:16>(v2059)
   t56 = extract<15:8>(v2059)
   t57 = extract<63:56>(v2050)
   t58 = extract<55:48>(v2050)
   t59 = extract<47:40>(v2050)
   t60 = extract<39:32>(v2050)
   t61 = extract<31:24>(v2050)
   t62 = extract<23:16>(v2050)
   t63 = extract<15:8>(v2050)
   t64 = extract<63:56>(v2056)
   t65 = extract<55:48>(v2056)
   t66 = extract<47:40>(v2056)
   t67 = extract<39:32>(v2056)
   t68 = extract<31:24>(v2056)
   t69 = extract<23:16>(v2056)
   t70 = extract<15:8>(v2056)
   t71 = extract<63:56>(v2048)
   t72 = extract<55:48>(v2048)
   t73 = extract<47:40>(v2048)
   t74 = extract<39:32>(v2048)
   t75 = extract<31:24>(v2048)
   t76 = extract<23:16>(v2048)
   t77 = extract<15:8>(v2048)
   t78 = extract<63:56>(v2049)
   t79 = extract<55:48>(v2049)
   t80 = extract<47:40>(v2049)
   t81 = extract<39:32>(v2049)
   t82 = extract<31:24>(v2049)
   t83 = extract<23:16>(v2049)
   t84 = extract<15:8>(v2049)
   t85 = extract<63:56>(v2055)
   t86 = extract<55:48>(v2055)
   t87 = extract<47:40>(v2055)
   t88 = extract<39:32>(v2055)
   t89 = extract<31:24>(v2055)
   t90 = extract<23:16>(v2055)
   t91 = extract<15:8>(v2055)
   t92 = extract<63:56>(v2054)
   t93 = extract<55:48>(v2054)
   t94 = extract<47:40>(v2054)
   t95 = extract<39:32>(v2054)
   t96 = extract<31:24>(v2054)
   t97 = extract<23:16>(v2054)
   t98 = extract<15:8>(v2054)
   t99 = extract<63:56>(v2051)
  t100 = extract<55:48>(v2051)
  t101 = extract<47:40>(v2051)
  t102 = extract<39:32>(v2051)
  t103 = extract<31:24>(v2051)
  t104 = extract<23:16>(v2051)
  t105 = extract<15:8>(v2051)
  t106 = extract<63:56>(v2247)
  t107 = extract<55:48>(v2247)
  t108 = extract<47:40>(v2247)
  t109 = extract<39:32>(v2247)
  t110 = extract<31:24>(v2247)
  t111 = extract<23:16>(v2247)
  t112 = extract<15:8>(v2247)
  t113 = extract<63:56>(v2058)
  t114 = extract<55:48>(v2058)
  t115 = extract<47:40>(v2058)
  t116 = extract<39:32>(v2058)
  t117 = extract<31:24>(v2058)
  t118 = extract<23:16>(v2058)
  t119 = extract<15:8>(v2058)
  t120 = extract<63:56>(v2053)
  t121 = extract<55:48>(v2053)
  t122 = extract<47:40>(v2053)
  t123 = extract<39:32>(v2053)
  t124 = extract<31:24>(v2053)
  t125 = extract<23:16>(v2053)
  t126 = extract<15:8>(v2053)
  t127 = extract<63:56>(v2057)
  t128 = extract<55:48>(v2057)
  t129 = extract<47:40>(v2057)
  t130 = extract<39:32>(v2057)
  t131 = extract<31:24>(v2057)
  t132 = extract<23:16>(v2057)
  t133 = extract<15:8>(v2057)
  t134 = extract<63:56>(v2805)
  t135 = extract<55:48>(v2805)
  t136 = extract<47:40>(v2805)
  t137 = extract<39:32>(v2805)
  t138 = extract<31:24>(v2805)
  t139 = extract<23:16>(v2805)
  t140 = extract<15:8>(v2805)
  t141 = extract<63:56>(v2818)
  t142 = extract<55:48>(v2818)
  t143 = extract<47:40>(v2818)
  t144 = extract<39:32>(v2818)
  t145 = extract<31:24>(v2818)
  t146 = extract<23:16>(v2818)
  t147 = extract<15:8>(v2818)
  t148 = extract<63:56>(v2865)
  t149 = extract<55:48>(v2865)
  t150 = extract<47:40>(v2865)
  t151 = extract<39:32>(v2865)
  t152 = extract<31:24>(v2865)
  t153 = extract<23:16>(v2865)
  t154 = extract<15:8>(v2865)
  t155 = extract<63:56>(v2955)
  t156 = extract<55:48>(v2955)
  t157 = extract<47:40>(v2955)
  t158 = extract<39:32>(v2955)
  t159 = extract<31:24>(v2955)
  t160 = extract<23:16>(v2955)
  t161 = extract<15:8>(v2955)
  t162 = extract<63:56>(v2968)
  t163 = extract<55:48>(v2968)
  t164 = extract<47:40>(v2968)
  t165 = extract<39:32>(v2968)
  t166 = extract<31:24>(v2968)
  t167 = extract<23:16>(v2968)
  t168 = extract<15:8>(v2968)
  t169 = extract<63:56>(v3048)
  t170 = extract<55:48>(v3048)
  t171 = extract<47:40>(v3048)
  t172 = extract<39:32>(v3048)
  t173 = extract<31:24>(v3048)
  t174 = extract<23:16>(v3048)
  t175 = extract<15:8>(v3048)
  t176 = extract<63:56>(v3067)
  t177 = extract<55:48>(v3067)
  t178 = extract<47:40>(v3067)
  t179 = extract<39:32>(v3067)
  t180 = extract<31:24>(v3067)
  t181 = extract<23:16>(v3067)
  t182 = extract<15:8>(v3067)
  t183 = extract<63:56>(v3125)
  t184 = extract<55:48>(v3125)
  t185 = extract<47:40>(v3125)
  t186 = extract<39:32>(v3125)
  t187 = extract<31:24>(v3125)
  t188 = extract<23:16>(v3125)
  t189 = extract<15:8>(v3125)
  t190 = extract<63:56>(v4476)
  t191 = extract<55:48>(v4476)
  t192 = extract<47:40>(v4476)
  t193 = extract<39:32>(v4476)
  t194 = extract<31:24>(v4476)
  t195 = extract<23:16>(v4476)
  t196 = extract<15:8>(v4476)
  t197 = extract<63:56>(v4766)
  t198 = extract<55:48>(v4766)
  t199 = extract<47:40>(v4766)
  t200 = extract<39:32>(v4766)
  t201 = extract<31:24>(v4766)
  t202 = extract<23:16>(v4766)
  t203 = extract<15:8>(v4766)
  t204 = extract<63:56>(v6273)
  t205 = extract<55:48>(v6273)
  t206 = extract<47:40>(v6273)
  t207 = extract<39:32>(v6273)
  t208 = extract<31:24>(v6273)
  t209 = extract<23:16>(v6273)
  t210 = extract<15:8>(v6273)
  t211 = extract<63:56>(v6875)
  t212 = extract<55:48>(v6875)
  t213 = extract<47:40>(v6875)
  t214 = extract<39:32>(v6875)
  t215 = extract<31:24>(v6875)
  t216 = extract<23:16>(v6875)
  t217 = extract<15:8>(v6875)
  t218 = extract<63:56>(v7035)
  t219 = extract<55:48>(v7035)
  t220 = extract<47:40>(v7035)
  t221 = extract<39:32>(v7035)
  t222 = extract<31:24>(v7035)
  t223 = extract<23:16>(v7035)
  t224 = extract<15:8>(v7035)
  t225 = extract<63:56>(v7130)
  t226 = extract<55:48>(v7130)
  t227 = extract<47:40>(v7130)
  t228 = extract<39:32>(v7130)
  t229 = extract<31:24>(v7130)
  t230 = extract<23:16>(v7130)
  t231 = extract<15:8>(v7130)
  t232 = extract<63:56>(v7163)
  t233 = extract<55:48>(v7163)
  t234 = extract<47:40>(v7163)
  t235 = extract<39:32>(v7163)
  t236 = extract<31:24>(v7163)
  t237 = extract<23:16>(v7163)
  t238 = extract<15:8>(v7163)
  t239 = extract<63:56>(v7476)
  t240 = extract<55:48>(v7476)
  t241 = extract<47:40>(v7476)
  t242 = extract<39:32>(v7476)
  t243 = extract<31:24>(v7476)
  t244 = extract<23:16>(v7476)
  t245 = extract<15:8>(v7476)
  t246 = extract<63:56>(v7434)
  t247 = extract<55:48>(v7434)
  t248 = extract<47:40>(v7434)
  t249 = extract<39:32>(v7434)
  t250 = extract<31:24>(v7434)
  t251 = extract<23:16>(v7434)
  t252 = extract<15:8>(v7434)
  t253 = extract<63:56>(v7468)
  t254 = extract<55:48>(v7468)
  t255 = extract<47:40>(v7468)
  t256 = extract<39:32>(v7468)
  t257 = extract<31:24>(v7468)
  t258 = extract<23:16>(v7468)
  t259 = extract<15:8>(v7468)
  t260 = (v7462 & v7611)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e01177: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18130fe94: mov rbp, rsp
    rbp = v2770;

    // 0x18130fe9e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18130fea6: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18130feb2: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18130febe: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x18130fecd: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x18130fee8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x18130ff15: mov rcx, r8
    rcx = v2900;

    // 0x18130ff18: mov rbx, r8
    rbx = v2900;

    // 0x18130ff2b: sub rdx, rax
    rdx = t1;

    // 0x18130ff2e: imul rdx, rsi
    rdx = v2930;

    // 0x18130ff32: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18130ff3b: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18130ff47: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18130ff65: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18130ff71: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18130ff79: mov r14, qword ptr [r12 + 0x78]
    r14 = v2048;

    // 0x18130ff7e: mov r15, qword ptr [r12 + 0x138]
    r15 = v2053;

    // 0x18130ff86: mov r13, qword ptr [r12 + 0x80]
    r13 = v2049;

    // 0x18130ff9c: mov r10, rdx
    r10 = v3015;

    // 0x18130ffb0: add r14, r11
    r14 = t2;

    // 0x18130ffba: add r15, r11
    r15 = t3;

    // 0x18130ffdf: add r13, rbx
    r13 = t4;

    // 0x18130ffe6: mov r8, rdx
    r8 = v3015;

    // 0x18130fffb: mov r10, rdi
    r10 = v3030;

    // 0x181310001: add r10, r11
    r10 = v3180;

    // 0x181310004: imul r10, rsi
    r10 = v3188;

    // 0x181310028: mov r14, rdx
    r14 = v3015;

    // 0x181310043: mov r12, r14
    r12 = v3262;

    // 0x18131004a: or rbx, r12
    rbx = v3229;

    // 0x18131004d: mov r12, rdx
    r12 = v3015;

    // 0x18131007c: add r14, r13
    r14 = v3346;

    // 0x1813100a6: add rdi, r8
    rdi = v3408;

    // 0x1813100a9: lea r8, [r10 + r14]
    r8 = v3200;

    // 0x1813100ad: sub rdi, r14
    rdi = v3423;

    // 0x1813100da: imul r14, r11
    r14 = v3469;

    // 0x1813100fe: mov r12, qword ptr [rbp - 0x60]
    r12 = v2942;

    // 0x181310115: imul r15, r13
    r15 = v3508;

    // 0x181310155: imul r10, r11
    r10 = v3610;

    // 0x181310194: imul rbx, r13
    rbx = v3660;

    // 0x18131019e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2955;

    // 0x1813101a2: sub rdi, rax
    rdi = t5;

    // 0x1813101a5: imul rdi, rsi
    rdi = v3711;

    // 0x1813101ba: mov r8, r12
    r8 = v3516;

    // 0x1813101d0: imul r10, rsi
    r10 = v3763;

    // 0x18131020b: imul rbx, r11
    rbx = v3802;

    // 0x181310243: mov r15, r14
    r15 = v3869;

    // 0x181310257: imul rbx, r11
    rbx = v3919;

    // 0x18131028f: imul r14, r13
    r14 = v3969;

    // 0x181310296: imul r8, r13
    r8 = v3859;

    // 0x1813102c8: imul rdi, rsi
    rdi = v4050;

    // 0x1813102ec: imul r10, r11
    r10 = v4089;

    // 0x181310316: imul rbx, r13
    rbx = v4128;

    // 0x18131032a: mov r14, qword ptr [rbp - 0x58]
    r14 = v2994;

    // 0x18131032e: sub r10, r14
    r10 = v4166;

    // 0x181310358: mov r10, r14
    r10 = v4173;

    // 0x18131035b: mov r15, r14
    r15 = v4173;

    // 0x181310368: imul r8, rsi
    r8 = v4185;

    // 0x181310382: add r8, r15
    r8 = v4235;

    // 0x181310385: imul rbx, r11
    rbx = v4247;

    // 0x18131039c: imul r10, r13
    r10 = v4302;

    // 0x1813103b5: sub rcx, rax
    rcx = t6;

    // 0x1813103c5: add rdi, rcx
    rdi = t7;

    // 0x1813103d2: add r8, rdi
    r8 = t8;

    // 0x1813103d5: imul r8, rsi
    r8 = v4373;

    // 0x1813103e6: add rdi, rcx
    rdi = t9;

    // 0x1813103e9: sub rdi, r8
    rdi = t10;

    // 0x1813103f6: add r10, rdi
    r10 = t11;

    // 0x1813103f9: mov rbx, rsi
    rbx = v2863;

    // 0x1813103fc: imul rbx, rcx
    rbx = v4346;

    // 0x18131040d: add rdi, rcx
    rdi = t12;

    // 0x181310410: mov rcx, qword ptr [rbx + rax]
    rcx = v3701;

    // 0x181310418: add rax, r8
    rax = t13;

    // 0x18131041b: sub rdi, r8
    rdi = t14;

    // 0x18131041e: imul r10, r11
    r10 = v4412;

    // 0x181310422: add rax, r10
    rax = t15;

    // 0x181310429: sub rdi, r10
    rdi = t16;

    // 0x181310436: mov rbx, r15
    rbx = v4214;

    // 0x181310439: xor rbx, r8
    rbx = v4503;

    // 0x181310440: mov rcx, rbx
    rcx = v4514;

    // 0x181310447: mov r10, rbx
    r10 = v4514;

    // 0x18131045b: add rax, rdi
    rax = t17;

    // 0x18131046f: mov rbx, r15
    rbx = v4214;

    // 0x181310472: mov r12, r15
    r12 = v4214;

    // 0x181310475: xor rbx, rdi
    rbx = v4564;

    // 0x18131047c: mov rcx, rbx
    rcx = v4577;

    // 0x181310483: mov r8, rbx
    r8 = v4577;

    // 0x1813104a1: xor r15, r14
    r15 = v4624;

    // 0x1813104a8: mov rcx, r15
    rcx = v4633;

    // 0x1813104af: mov rbx, r15
    rbx = v4633;

    // 0x1813104da: mov r14, r12
    r14 = v4568;

    // 0x1813104dd: xor r14, r10
    r14 = v4690;

    // 0x1813104e4: mov rcx, r14
    rcx = v4701;

    // 0x1813104eb: mov r15, r14
    r15 = v4701;

    // 0x181310519: imul rax, r13
    rax = v4545;

    // 0x181310533: mov r14, r12
    r14 = v4568;

    // 0x181310536: xor r14, r10
    r14 = v4797;

    // 0x18131053d: mov rcx, r14
    rcx = v4808;

    // 0x181310544: mov r15, r14
    r15 = v4808;

    // 0x18131056f: mov r12, rcx
    r12 = v4869;

    // 0x181310580: mov r13, qword ptr [rbp - 0x48]
    r13 = v4443;

    // 0x181310584: mov r8, r13
    r8 = v4891;

    // 0x18131058e: mov rcx, r8
    rcx = v4902;

    // 0x181310595: mov r10, r8
    r10 = v4902;

    // 0x18131059c: shr r10, cl
    r10 = v4917;

    // 0x1813105ac: mov r15, r13
    r15 = v4891;

    // 0x1813105b6: mov rcx, r15
    rcx = v4949;

    // 0x1813105bd: mov r8, r15
    r8 = v4949;

    // 0x1813105df: mov r14, r13
    r14 = v4891;

    // 0x1813105e9: mov rcx, r14
    rcx = v5011;

    // 0x1813105f0: mov r15, r14
    r15 = v5011;

    // 0x181310639: sub r10, rdi
    r10 = v5100;

    // 0x18131063c: imul r10, r14
    r10 = v5102;

    // 0x181310650: mov r15, r13
    r15 = v4891;

    // 0x18131065a: mov rcx, r15
    rcx = v5134;

    // 0x181310661: mov r12, r15
    r12 = v5134;

    // 0x18131068a: mov r12, rbx
    r12 = v5205;

    // 0x18131069b: mov r14, r13
    r14 = v4891;

    // 0x1813106a5: mov rcx, r14
    rcx = v5222;

    // 0x1813106ac: mov r15, r14
    r15 = v5222;

    // 0x1813106ca: add r10, rdi
    r10 = v5110;

    // 0x1813106e7: mov rbx, rdx
    rbx = v3015;

    // 0x1813106ea: xor rbx, rdi
    rbx = v5313;

    // 0x1813106f1: mov rcx, rbx
    rcx = v5324;

    // 0x1813106f8: mov rsi, rbx
    rsi = v5324;

    // 0x181310706: add r8, r10
    r8 = v5287;

    // 0x18131071a: mov rbx, rdx
    rbx = v3015;

    // 0x18131071d: xor rbx, r10
    rbx = v5376;

    // 0x181310724: mov rcx, rbx
    rcx = v5387;

    // 0x18131072b: mov rdi, rbx
    rdi = v5387;

    // 0x181310749: mov rbx, rdx
    rbx = v3015;

    // 0x18131074c: xor rbx, r10
    rbx = v5434;

    // 0x181310753: mov rcx, rbx
    rcx = v5445;

    // 0x18131075a: mov r14, rbx
    r14 = v5445;

    // 0x1813107a5: imul r14, rax
    r14 = v5521;

    // 0x1813107bc: mov r10, rdx
    r10 = v3015;

    // 0x1813107bf: xor r10, rdi
    r10 = v5562;

    // 0x1813107c6: mov rcx, r10
    rcx = v5573;

    // 0x1813107cd: mov r11, r10
    r11 = v5573;

    // 0x18131080c: xor rdx, r10
    rdx = v5654;

    // 0x181310813: mov rcx, rdx
    rcx = v5663;

    // 0x18131081a: mov rdi, rdx
    rdi = v5663;

    // 0x18131083e: mov r10, r13
    r10 = v4891;

    // 0x181310848: mov rcx, r10
    rcx = v5737;

    // 0x18131084f: mov rsi, r10
    rsi = v5737;

    // 0x181310877: mov r10, r13
    r10 = v4891;

    // 0x181310881: mov rcx, r10
    rcx = v5798;

    // 0x181310888: mov rdx, r10
    rdx = v5798;

    // 0x1813108a6: mov r10, r13
    r10 = v4891;

    // 0x1813108b0: mov rcx, r10
    rcx = v5856;

    // 0x1813108b7: mov rbx, r10
    rbx = v5856;

    // 0x1813108e9: mov r12, qword ptr [rbp - 0x10]
    r12 = v3390;

    // 0x1813108fb: lea rax, [r14 + r11]
    rax = v5542;

    // 0x18131090f: imul rdi, r9
    rdi = v5959;

    // 0x181310923: mov r10, r13
    r10 = v4891;

    // 0x181310926: mov r9, r13
    r9 = v4891;

    // 0x181310930: mov rcx, r10
    rcx = v5993;

    // 0x181310937: mov r15, r10
    r15 = v5993;

    // 0x18131093e: shr r15, cl
    r15 = v6008;

    // 0x18131095b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4476;

    // 0x18131095f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4766;

    // 0x181310979: mov r10, rsi
    r10 = v6080;

    // 0x18131098d: mov rcx, r9
    rcx = v6098;

    // 0x181310994: mov r13, r9
    r13 = v6098;

    // 0x1813109b2: mov rdx, qword ptr [rbp - 8]
    rdx = v2792;

    // 0x1813109c6: sub r13, r11
    r13 = v6184;

    // 0x1813109ec: mov r11, r10
    r11 = v6087;

    // 0x1813109f3: add rdx, rcx
    rdx = v6236;

    // 0x181310a04: mov rax, qword ptr [rbp - 0x40]
    rax = v3125;

    // 0x181310a08: add rax, rcx
    rax = t18;

    // 0x181310a0f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4869;

    // 0x181310a13: mov r13, rdx
    r13 = v6292;

    // 0x181310a1a: mov rax, qword ptr [rbp - 0x68]
    rax = v3106;

    // 0x181310a1e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3869;

    // 0x181310a25: sub rcx, r13
    rcx = v6304;

    // 0x181310a35: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5251;

    // 0x181310a3c: mov rcx, rdi
    rcx = v6330;

    // 0x181310a3f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5082;

    // 0x181310a46: or rcx, rsi
    rcx = v6334;

    // 0x181310a4d: imul r8, rcx
    r8 = v6322;

    // 0x181310a51: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3878;

    // 0x181310a58: sub rcx, r13
    rcx = v6360;

    // 0x181310a6b: mov r10, qword ptr [rbp - 0x98]
    r10 = v5636;

    // 0x181310a72: mov rcx, r10
    rcx = v6394;

    // 0x181310a75: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5529;

    // 0x181310a7c: or rcx, r9
    rcx = v6398;

    // 0x181310a83: imul r14, rcx
    r14 = v6386;

    // 0x181310a87: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3933;

    // 0x181310a8e: sub rcx, r13
    rcx = v6424;

    // 0x181310aa4: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5934;

    // 0x181310aab: imul r15, r12
    r15 = v6458;

    // 0x181310aaf: mov rax, r11
    rax = v6244;

    // 0x181310ab2: mov rbx, r11
    rbx = v6244;

    // 0x181310ab5: or rax, r12
    rax = v6466;

    // 0x181310ad4: add rax, r11
    rax = v6500;

    // 0x181310ad7: imul rax, rsi
    rax = v6502;

    // 0x181310afa: mov rax, rdi
    rax = v6330;

    // 0x181310afd: sub r11, rcx
    r11 = v6525;

    // 0x181310b0d: imul rdx, r9
    rdx = v6570;

    // 0x181310b30: sub r11, rdi
    r11 = v6593;

    // 0x181310b40: imul rdi, r12
    rdi = v6636;

    // 0x181310b48: mov rdi, r12
    rdi = v6466;

    // 0x181310b51: or rdi, r10
    rdi = v6668;

    // 0x181310b54: or rdi, rax
    rdi = v6675;

    // 0x181310b57: mov rax, qword ptr [rbp - 0x120]
    rax = v2818;

    // 0x181310b5e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2981;

    // 0x181310b65: sub rax, rcx
    rax = t19;

    // 0x181310b68: mov r10, qword ptr [rbp - 0x50]
    r10 = v4869;

    // 0x181310b6c: mov rdx, r10
    rdx = v6701;

    // 0x181310b73: mov r9, qword ptr [rbp - 0x20]
    r9 = v6061;

    // 0x181310b7a: lea rsi, [rdx + rcx]
    rsi = v6691;

    // 0x181310b7e: sub r9, rdx
    r9 = v6711;

    // 0x181310b81: sub rax, rdx
    rax = v6693;

    // 0x181310b84: imul r9, rdi
    r9 = v6721;

    // 0x181310b8b: sub rax, r9
    rax = t20;

    // 0x181310b8e: mov r9, rbx
    r9 = v6474;

    // 0x181310b95: add rax, rsi
    rax = v6741;

    // 0x181310b98: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x181310b9f: mov rcx, qword ptr [rbp - 8]
    rcx = v6250;

    // 0x181310bb6: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2831;

    // 0x181310bc7: mov rsi, r10
    rsi = v6701;

    // 0x181310bca: mov rax, qword ptr [rbp - 0xe8]
    rax = v3048;

    // 0x181310bd5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3067;

    // 0x181310bdc: sub rcx, rsi
    rcx = v6825;

    // 0x181310bdf: imul rcx, rdi
    rcx = v6827;

    // 0x181310be3: sub rax, rsi
    rax = v6819;

    // 0x181310be6: sub rax, rcx
    rax = t21;

    // 0x181310be9: add rsi, rdx
    rsi = v6809;

    // 0x181310bec: add rsi, rcx
    rsi = t22;

    // 0x181310bf3: add rsi, rax
    rsi = v6863;

    // 0x181310bfb: add r8, r13
    r8 = v6354;

    // 0x181310c12: mov rax, qword ptr [rbp - 0x40]
    rax = v6273;

    // 0x181310c16: sub rax, r8
    rax = t23;

    // 0x181310c19: sub rax, r14
    rax = t24;

    // 0x181310c22: sub rax, r15
    rax = t25;

    // 0x181310c2c: add r8, rax
    r8 = v6962;

    // 0x181310c37: mov rax, qword ptr [rbp - 0x70]
    rax = v2955;

    // 0x181310c45: add rax, r8
    rax = t26;

    // 0x181310c48: add rax, qword ptr [rbp - 0x68]
    rax = t27;

    // 0x181310c4c: mov r8, r10
    r8 = v6701;

    // 0x181310c4f: or r10, r9
    r10 = v6757;

    // 0x181310c52: mov r14, r9
    r14 = v6757;

    // 0x181310c55: or r10, rdi
    r10 = v6682;

    // 0x181310c58: imul rax, r10
    rax = v7005;

    // 0x181310c5c: add rax, rsi
    rax = t28;

    // 0x181310c75: mov rsi, r8
    rsi = v7013;

    // 0x181310c78: mov r8, qword ptr [rbp - 0x138]
    r8 = v2805;

    // 0x181310c7f: mov r9, qword ptr [rbp - 0x128]
    r9 = v2968;

    // 0x181310c86: sub r9, r8
    r9 = t29;

    // 0x181310c8d: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4443;

    // 0x181310c91: sub rbx, r8
    rbx = t30;

    // 0x181310c94: sub rbx, rsi
    rbx = v7080;

    // 0x181310c97: imul rbx, rdi
    rbx = v7088;

    // 0x181310c9b: lea rax, [rsi + r8]
    rax = v7062;

    // 0x181310c9f: sub r9, rsi
    r9 = v7066;

    // 0x181310ca2: add rax, rbx
    rax = t31;

    // 0x181310ca5: sub r9, rbx
    r9 = t32;

    // 0x181310cac: add r9, rax
    r9 = v7110;

    // 0x181310cb7: mov rax, qword ptr [rbp - 0x118]
    rax = v2922;

    // 0x181310cbe: add rax, qword ptr [rbp - 0x130]
    rax = t33;

    // 0x181310cc5: imul rax, r10
    rax = v7151;

    // 0x181310cc9: add rax, rdx
    rax = t34;

    // 0x181310cd4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3670;

    // 0x181310cdb: mov r8, qword ptr [rbp - 0x58]
    r8 = v2994;

    // 0x181310cdf: sub rsi, r8
    rsi = v7182;

    // 0x181310ce2: imul rsi, qword ptr [rbp - 0x28]
    rsi = v7186;

    // 0x181310cf8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4216;

    // 0x181310d05: imul rax, qword ptr [rbp - 0x38]
    rax = v7218;

    // 0x181310d14: mov rdi, rdx
    rdi = v7238;

    // 0x181310d24: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7250;

    // 0x181310d29: add rsi, r8
    rsi = v7194;

    // 0x181310d3a: mov rax, qword ptr [rbp - 0x18]
    rax = v6157;

    // 0x181310d46: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6644;

    // 0x181310d5e: add rcx, qword ptr [rbp - 0x60]
    rcx = v2942;

    // 0x181310d66: add rcx, qword ptr [rbp - 0x90]
    rcx = v7342;

    // 0x181310d74: add rcx, qword ptr [rbp - 0x80]
    rcx = v7358;

    // 0x181310d7b: add rcx, rax
    rcx = v7374;

    // 0x181310d96: pop rbp
    rbp = v2057;

    // 0x18040be23: mov rsp, r12
    rsp = v6771;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6763;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6875;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6974;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7035;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7130;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7163;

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
    rax = v7278;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7450;

    // 0x18014a178: mov rax, rcx
    rax = v7448;

    // 0x18014a185: mov rsi, rcx
    rsi = v7448;

    // 0x18014a188: imul rsi, r11
    rsi = t35;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7556;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t36;

    // 0x18014a193: mov rcx, rsi
    rcx = v7556;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t37;

    // 0x18014a19a: shr rdx, cl
    rdx = t38;

    // 0x18014a19d: xor rdx, rsi
    rdx = t39;

    // 0x18014a1a0: imul rdx, r11
    rdx = t40;

    // 0x18014a1a4: xor rdx, rax
    rdx = t41;

    // 0x18014a1b1: imul rax, rdx
    rax = t42;

    // 0x18014a1bf: xor rcx, rax
    rcx = t43;

    // 0x18014a1d1: imul rdx, rax
    rdx = t44;

    // 0x18014a1df: xor rsi, rdx
    rsi = t45;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7611;

    // 0x18014a1ea: mov rax, r11
    rax = v7641;

    // 0x18014a1ed: mul r10
    rax = t46;
    rdx = t47;

    // 0x18014a1f0: div r8
    rax = t48;
    rdx = t49;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t50;
    *(uint8_t*)0x7fff001fee4e = t51;
    *(uint8_t*)0x7fff001fee4d = t52;
    *(uint8_t*)0x7fff001fee4c = t53;
    *(uint8_t*)0x7fff001fee4b = t54;
    *(uint8_t*)0x7fff001fee4a = t55;
    *(uint8_t*)0x7fff001fee49 = t56;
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
    *(uint8_t*)0x7fff001fee7f = t57;
    *(uint8_t*)0x7fff001fee7e = t58;
    *(uint8_t*)0x7fff001fee7d = t59;
    *(uint8_t*)0x7fff001fee7c = t60;
    *(uint8_t*)0x7fff001fee7b = t61;
    *(uint8_t*)0x7fff001fee7a = t62;
    *(uint8_t*)0x7fff001fee79 = t63;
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
    *(uint8_t*)0x7fff001fee27 = t64;
    *(uint8_t*)0x7fff001fee26 = t65;
    *(uint8_t*)0x7fff001fee25 = t66;
    *(uint8_t*)0x7fff001fee24 = t67;
    *(uint8_t*)0x7fff001fee23 = t68;
    *(uint8_t*)0x7fff001fee22 = t69;
    *(uint8_t*)0x7fff001fee21 = t70;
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
    *(uint8_t*)0x7fff001feebf = t71;
    *(uint8_t*)0x7fff001feebe = t72;
    *(uint8_t*)0x7fff001feebd = t73;
    *(uint8_t*)0x7fff001feebc = t74;
    *(uint8_t*)0x7fff001feebb = t75;
    *(uint8_t*)0x7fff001feeba = t76;
    *(uint8_t*)0x7fff001feeb9 = t77;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t78;
    *(uint8_t*)0x7fff001feec6 = t79;
    *(uint8_t*)0x7fff001feec5 = t80;
    *(uint8_t*)0x7fff001feec4 = t81;
    *(uint8_t*)0x7fff001feec3 = t82;
    *(uint8_t*)0x7fff001feec2 = t83;
    *(uint8_t*)0x7fff001feec1 = t84;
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
    *(uint8_t*)0x7fff001feee7 = t85;
    *(uint8_t*)0x7fff001feee6 = t86;
    *(uint8_t*)0x7fff001feee5 = t87;
    *(uint8_t*)0x7fff001feee4 = t88;
    *(uint8_t*)0x7fff001feee3 = t89;
    *(uint8_t*)0x7fff001feee2 = t90;
    *(uint8_t*)0x7fff001feee1 = t91;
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
    *(uint8_t*)0x7fff001feeff = t92;
    *(uint8_t*)0x7fff001feefe = t93;
    *(uint8_t*)0x7fff001feefd = t94;
    *(uint8_t*)0x7fff001feefc = t95;
    *(uint8_t*)0x7fff001feefb = t96;
    *(uint8_t*)0x7fff001feefa = t97;
    *(uint8_t*)0x7fff001feef9 = t98;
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
    *(uint8_t*)0x7fff001fef0f = t99;
    *(uint8_t*)0x7fff001fef0e = t100;
    *(uint8_t*)0x7fff001fef0d = t101;
    *(uint8_t*)0x7fff001fef0c = t102;
    *(uint8_t*)0x7fff001fef0b = t103;
    *(uint8_t*)0x7fff001fef0a = t104;
    *(uint8_t*)0x7fff001fef09 = t105;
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
    *(uint8_t*)0x7fff001fef37 = t106;
    *(uint8_t*)0x7fff001fef36 = t107;
    *(uint8_t*)0x7fff001fef35 = t108;
    *(uint8_t*)0x7fff001fef34 = t109;
    *(uint8_t*)0x7fff001fef33 = t110;
    *(uint8_t*)0x7fff001fef32 = t111;
    *(uint8_t*)0x7fff001fef31 = t112;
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
    *(uint8_t*)0x7fff001fef67 = t113;
    *(uint8_t*)0x7fff001fef66 = t114;
    *(uint8_t*)0x7fff001fef65 = t115;
    *(uint8_t*)0x7fff001fef64 = t116;
    *(uint8_t*)0x7fff001fef63 = t117;
    *(uint8_t*)0x7fff001fef62 = t118;
    *(uint8_t*)0x7fff001fef61 = t119;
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
    *(uint8_t*)0x7fff001fef7f = t120;
    *(uint8_t*)0x7fff001fef7e = t121;
    *(uint8_t*)0x7fff001fef7d = t122;
    *(uint8_t*)0x7fff001fef7c = t123;
    *(uint8_t*)0x7fff001fef7b = t124;
    *(uint8_t*)0x7fff001fef7a = t125;
    *(uint8_t*)0x7fff001fef79 = t126;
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
    *(uint8_t*)0x7fff001fefbf = t127;
    *(uint8_t*)0x7fff001fefbe = t128;
    *(uint8_t*)0x7fff001fefbd = t129;
    *(uint8_t*)0x7fff001fefbc = t130;
    *(uint8_t*)0x7fff001fefbb = t131;
    *(uint8_t*)0x7fff001fefba = t132;
    *(uint8_t*)0x7fff001fefb9 = t133;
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

    // 0x180405139: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e01188: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e01199: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18130fe93: push rbp
    *(uint8_t*)0x7fff001fee37 = t127;
    *(uint8_t*)0x7fff001fee36 = t128;
    *(uint8_t*)0x7fff001fee35 = t129;
    *(uint8_t*)0x7fff001fee34 = t130;
    *(uint8_t*)0x7fff001fee33 = t131;
    *(uint8_t*)0x7fff001fee32 = t132;
    *(uint8_t*)0x7fff001fee31 = t133;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18130fea2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x18130feab: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t134;
    *(uint8_t*)0x7fff001fecfe = t135;
    *(uint8_t*)0x7fff001fecfd = t136;
    *(uint8_t*)0x7fff001fecfc = t137;
    *(uint8_t*)0x7fff001fecfb = t138;
    *(uint8_t*)0x7fff001fecfa = t139;
    *(uint8_t*)0x7fff001fecf9 = t140;
    *(uint64_t*)0x7fff001fecf8 = v2805;

    // 0x18130feb7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t141;
    *(uint8_t*)0x7fff001fed16 = t142;
    *(uint8_t*)0x7fff001fed15 = t143;
    *(uint8_t*)0x7fff001fed14 = t144;
    *(uint8_t*)0x7fff001fed13 = t145;
    *(uint8_t*)0x7fff001fed12 = t146;
    *(uint8_t*)0x7fff001fed11 = t147;
    *(uint64_t*)0x7fff001fed10 = v2818;

    // 0x18130fec6: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x18130fee1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7b611f1973635830;

    // 0x18130fef0: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t148;
    *(uint8_t*)0x7fff001fed06 = t149;
    *(uint8_t*)0x7fff001fed05 = t150;
    *(uint8_t*)0x7fff001fed04 = t151;
    *(uint8_t*)0x7fff001fed03 = t152;
    *(uint8_t*)0x7fff001fed02 = t153;
    *(uint8_t*)0x7fff001fed01 = t154;
    *(uint64_t*)0x7fff001fed00 = v2865;

    // 0x18130ff0b: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x69;
    *(uint8_t*)0x7fff001fed2e = 0x77;
    *(uint8_t*)0x7fff001fed2d = 0x64;
    *(uint8_t*)0x7fff001fed2c = 0xb6;
    *(uint8_t*)0x7fff001fed2b = 0xab;
    *(uint8_t*)0x7fff001fed2a = 0x3;
    *(uint8_t*)0x7fff001fed29 = 0x5c;
    *(uint64_t*)0x7fff001fed28 = v2882;

    // 0x18130ff37: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xb6;
    *(uint64_t*)0x7fff001fedd0 = v2942;

    // 0x18130ff43: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t155;
    *(uint8_t*)0x7fff001fedc6 = t156;
    *(uint8_t*)0x7fff001fedc5 = t157;
    *(uint8_t*)0x7fff001fedc4 = t158;
    *(uint8_t*)0x7fff001fedc3 = t159;
    *(uint8_t*)0x7fff001fedc2 = t160;
    *(uint8_t*)0x7fff001fedc1 = t161;
    *(uint64_t*)0x7fff001fedc0 = v2955;

    // 0x18130ff4f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t162;
    *(uint8_t*)0x7fff001fed0e = t163;
    *(uint8_t*)0x7fff001fed0d = t164;
    *(uint8_t*)0x7fff001fed0c = t165;
    *(uint8_t*)0x7fff001fed0b = t166;
    *(uint8_t*)0x7fff001fed0a = t167;
    *(uint8_t*)0x7fff001fed09 = t168;
    *(uint64_t*)0x7fff001fed08 = v2968;

    // 0x18130ff5e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v2981;

    // 0x18130ff6d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2994;

    // 0x18130ffa9: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x2b;
    *(uint8_t*)0x7fff001fed1e = 0xa6;
    *(uint8_t*)0x7fff001fed1d = 0x3d;
    *(uint8_t*)0x7fff001fed1c = 0xa9;
    *(uint8_t*)0x7fff001fed1b = 0x56;
    *(uint8_t*)0x7fff001fed1a = 0xeb;
    *(uint8_t*)0x7fff001fed19 = 0xbb;
    *(uint64_t*)0x7fff001fed18 = v2922;

    // 0x18130ffb3: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t169;
    *(uint8_t*)0x7fff001fed4e = t170;
    *(uint8_t*)0x7fff001fed4d = t171;
    *(uint8_t*)0x7fff001fed4c = t172;
    *(uint8_t*)0x7fff001fed4b = t173;
    *(uint8_t*)0x7fff001fed4a = t174;
    *(uint8_t*)0x7fff001fed49 = t175;
    *(uint64_t*)0x7fff001fed48 = v3048;

    // 0x18130ffbd: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t176;
    *(uint8_t*)0x7fff001fed46 = t177;
    *(uint8_t*)0x7fff001fed45 = t178;
    *(uint8_t*)0x7fff001fed44 = t179;
    *(uint8_t*)0x7fff001fed43 = t180;
    *(uint8_t*)0x7fff001fed42 = t181;
    *(uint8_t*)0x7fff001fed41 = t182;
    *(uint64_t*)0x7fff001fed40 = v3067;

    // 0x18130ffd1: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0xe6;
    *(uint8_t*)0x7fff001fed36 = 0xc6;
    *(uint8_t*)0x7fff001fed35 = 0xaf;
    *(uint8_t*)0x7fff001fed34 = 0x30;
    *(uint8_t*)0x7fff001fed33 = 0x7d;
    *(uint8_t*)0x7fff001fed32 = 0x47;
    *(uint8_t*)0x7fff001fed31 = 0xc4;
    *(uint64_t*)0x7fff001fed30 = v3088;

    // 0x18130ffdb: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x19;
    *(uint8_t*)0x7fff001fedce = 0x38;
    *(uint8_t*)0x7fff001fedcd = 0xd0;
    *(uint8_t*)0x7fff001fedcc = 0xd0;
    *(uint8_t*)0x7fff001fedcb = 0x82;
    *(uint8_t*)0x7fff001fedca = 0x98;
    *(uint8_t*)0x7fff001fedc9 = 0x4b;
    *(uint64_t*)0x7fff001fedc8 = v3106;

    // 0x18130ffe2: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t183;
    *(uint8_t*)0x7fff001fedf6 = t184;
    *(uint8_t*)0x7fff001fedf5 = t185;
    *(uint8_t*)0x7fff001fedf4 = t186;
    *(uint8_t*)0x7fff001fedf3 = t187;
    *(uint8_t*)0x7fff001fedf2 = t188;
    *(uint8_t*)0x7fff001fedf1 = t189;
    *(uint64_t*)0x7fff001fedf0 = v3125;

    // 0x18130ffed: cmp rdi, r10
    *(bytes<0>*)<sym> = v3030;

    // 0x181310018: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x487569346809d8b2;

    // 0x181310032: cmp ebx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18131003c: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x181310057: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181310090: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x9a9177d89e62238;

    // 0x181310097: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x181310120: mov qword ptr [rdi + r8], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xc;
    *(uint64_t*)0x18 = v3548;

    // 0x18131013e: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xc7;
    *(uint8_t*)0x7fff001fed5e = 0xaf;
    *(uint8_t*)0x7fff001fed5d = 0xe0;
    *(uint8_t*)0x7fff001fed5c = 0xc5;
    *(uint8_t*)0x7fff001fed5b = 0xa3;
    *(uint8_t*)0x7fff001fed5a = 0xe4;
    *(uint8_t*)0x7fff001fed59 = 0x6c;
    *(uint64_t*)0x7fff001fed58 = v3582;

    // 0x181310166: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x89;
    *(uint8_t*)0x7fff001fed66 = 0x68;
    *(uint8_t*)0x7fff001fed65 = 0xa;
    *(uint8_t*)0x7fff001fed64 = 0x5;
    *(uint8_t*)0x7fff001fed63 = 0x96;
    *(uint8_t*)0x7fff001fed62 = 0x68;
    *(uint8_t*)0x7fff001fed61 = 0x77;
    *(uint64_t*)0x7fff001fed60 = v3624;

    // 0x18131018d: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xc6;
    *(uint8_t*)0x7fff001fed6e = 0xb2;
    *(uint8_t*)0x7fff001fed6d = 0xa4;
    *(uint8_t*)0x7fff001fed6c = 0xa0;
    *(uint8_t*)0x7fff001fed6b = 0x81;
    *(uint8_t*)0x7fff001fed6a = 0x94;
    *(uint8_t*)0x7fff001fed69 = 0xb3;
    *(uint64_t*)0x7fff001fed68 = v3670;

    // 0x1813101a9: mov qword ptr [rdi + rax], r10
    *(uint8_t*)0x7 = 0xae;
    *(uint8_t*)0x6 = 0xa7;
    *(uint8_t*)0x5 = 0xa0;
    *(uint8_t*)0x4 = 0xb6;
    *(uint8_t*)0x3 = 0x16;
    *(uint8_t*)0x2 = 0x6f;
    *(uint8_t*)0x1 = 0x76;
    *(uint64_t*)0x0 = v3701;

    // 0x18131023c: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3878;

    // 0x181310246: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3869;

    // 0x181310268: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3933;

    // 0x18131029a: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x18031fc7f = 0x0;
    *(uint8_t*)0x18031fc7e = 0x0;
    *(uint8_t*)0x18031fc7d = 0x0;
    *(uint8_t*)0x18031fc7c = 0x0;
    *(uint8_t*)0x18031fc7b = 0x62;
    *(uint8_t*)0x18031fc7a = 0xc4;
    *(uint8_t*)0x18031fc79 = 0xdf;
    *(uint64_t*)0x18031fc78 = v3999;

    // 0x181310361: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4216;

    // 0x1813103a0: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3390;

    // 0x1813103b1: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x18031fc87 = 0x0;
    *(uint8_t*)0x18031fc86 = 0x0;
    *(uint8_t*)0x18031fc85 = 0x0;
    *(uint8_t*)0x18031fc84 = 0x0;
    *(uint8_t*)0x18031fc83 = 0xa;
    *(uint8_t*)0x18031fc82 = 0x38;
    *(uint8_t*)0x18031fc81 = 0x4;
    *(uint64_t*)0x18031fc80 = v4325;

    // 0x181310414: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xae;
    *(uint8_t*)0x7fff001fedee = 0xa7;
    *(uint8_t*)0x7fff001feded = 0xa0;
    *(uint8_t*)0x7fff001fedec = 0xb6;
    *(uint8_t*)0x7fff001fedeb = 0x16;
    *(uint8_t*)0x7fff001fedea = 0x6f;
    *(uint8_t*)0x7fff001fede9 = 0x76;
    *(uint64_t*)0x7fff001fede8 = v4443;

    // 0x181310425: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t190;
    *(uint8_t*)0x7fff001fee16 = t191;
    *(uint8_t*)0x7fff001fee15 = t192;
    *(uint8_t*)0x7fff001fee14 = t193;
    *(uint8_t*)0x7fff001fee13 = t194;
    *(uint8_t*)0x7fff001fee12 = t195;
    *(uint8_t*)0x7fff001fee11 = t196;
    *(uint64_t*)0x7fff001fee10 = v4476;

    // 0x18131051d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t197;
    *(uint8_t*)0x7fff001fee1e = t198;
    *(uint8_t*)0x7fff001fee1d = t199;
    *(uint8_t*)0x7fff001fee1c = t200;
    *(uint8_t*)0x7fff001fee1b = t201;
    *(uint8_t*)0x7fff001fee1a = t202;
    *(uint8_t*)0x7fff001fee19 = t203;
    *(uint64_t*)0x7fff001fee18 = v4766;

    // 0x181310562: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xca6c2e8ae2a4baa1;

    // 0x181310572: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4869;

    // 0x181310628: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5082;

    // 0x181310684: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7a5e70f45d5be1c9;

    // 0x1813106b9: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5251;

    // 0x18131079e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5529;

    // 0x1813107eb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9ebad8913e720b08;

    // 0x1813107fb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5636;

    // 0x1813108f4: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5934;

    // 0x181310958: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x57d8e48665325a51;

    // 0x181310967: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6061;

    // 0x1813109bc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xc8;
    *(uint8_t*)0x7fff001fee1e = 0x51;
    *(uint8_t*)0x7fff001fee1d = 0x18;
    *(uint8_t*)0x7fff001fee1c = 0x3f;
    *(uint8_t*)0x7fff001fee1b = 0x85;
    *(uint8_t*)0x7fff001fee1a = 0x5d;
    *(uint8_t*)0x7fff001fee19 = 0x13;
    *(uint64_t*)0x7fff001fee18 = v6157;

    // 0x1813109f6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0xbb;
    *(uint8_t*)0x7fff001fee2e = 0xca;
    *(uint8_t*)0x7fff001fee2d = 0xb3;
    *(uint8_t*)0x7fff001fee2c = 0x7a;
    *(uint8_t*)0x7fff001fee2b = 0x2d;
    *(uint8_t*)0x7fff001fee2a = 0x95;
    *(uint8_t*)0x7fff001fee29 = 0xb;
    *(uint64_t*)0x7fff001fee28 = v6250;

    // 0x181310a0b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t204;
    *(uint8_t*)0x7fff001fedf6 = t205;
    *(uint8_t*)0x7fff001fedf5 = t206;
    *(uint8_t*)0x7fff001fedf4 = t207;
    *(uint8_t*)0x7fff001fedf3 = t208;
    *(uint8_t*)0x7fff001fedf2 = t209;
    *(uint8_t*)0x7fff001fedf1 = t210;
    *(uint64_t*)0x7fff001fedf0 = v6273;

    // 0x181310a49: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6336;

    // 0x181310a7f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6400;

    // 0x181310ab8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6476;

    // 0x181310adb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xeb;
    *(uint8_t*)0x7fff001fee06 = 0xc;
    *(uint8_t*)0x7fff001fee05 = 0x16;
    *(uint8_t*)0x7fff001fee04 = 0x27;
    *(uint8_t*)0x7fff001fee03 = 0xd7;
    *(uint8_t*)0x7fff001fee02 = 0x73;
    *(uint8_t*)0x7fff001fee01 = 0xc;
    *(uint64_t*)0x7fff001fee00 = v6510;

    // 0x181310af3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6543;

    // 0x181310b11: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x23;
    *(uint8_t*)0x7fff001fedae = 0x78;
    *(uint8_t*)0x7fff001fedad = 0x38;
    *(uint8_t*)0x7fff001fedac = 0x48;
    *(uint8_t*)0x7fff001fedab = 0x52;
    *(uint8_t*)0x7fff001fedaa = 0x54;
    *(uint8_t*)0x7fff001feda9 = 0xf2;
    *(uint64_t*)0x7fff001feda8 = v6578;

    // 0x181310b2c: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6611;

    // 0x181310b44: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x68;
    *(uint8_t*)0x7fff001fedbe = 0x7e;
    *(uint8_t*)0x7fff001fedbd = 0x67;
    *(uint8_t*)0x7fff001fedbc = 0xf9;
    *(uint8_t*)0x7fff001fedbb = 0x23;
    *(uint8_t*)0x7fff001fedba = 0x80;
    *(uint8_t*)0x7fff001fedb9 = 0x9b;
    *(uint64_t*)0x7fff001fedb8 = v6644;

    // 0x181310ba3: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xbb;
    *(uint8_t*)0x7fff001fee46 = 0xca;
    *(uint8_t*)0x7fff001fee45 = 0xb3;
    *(uint8_t*)0x7fff001fee44 = 0x7a;
    *(uint8_t*)0x7fff001fee43 = 0x2d;
    *(uint8_t*)0x7fff001fee42 = 0x95;
    *(uint8_t*)0x7fff001fee41 = 0xb;
    *(uint64_t*)0x7fff001fee40 = v6773;

    // 0x181310ba7: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6763;

    // 0x181310bf6: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t211;
    *(uint8_t*)0x7fff001feebe = t212;
    *(uint8_t*)0x7fff001feebd = t213;
    *(uint8_t*)0x7fff001feebc = t214;
    *(uint8_t*)0x7fff001feebb = t215;
    *(uint8_t*)0x7fff001feeba = t216;
    *(uint8_t*)0x7fff001feeb9 = t217;
    *(uint64_t*)0x7fff001feeb8 = v6875;

    // 0x181310c2f: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x62;
    *(uint8_t*)0x7fff001feec2 = 0xc4;
    *(uint8_t*)0x7fff001feec1 = 0xdf;
    *(uint64_t*)0x7fff001feec0 = v6974;

    // 0x181310c5f: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t218;
    *(uint8_t*)0x7fff001feee6 = t219;
    *(uint8_t*)0x7fff001feee5 = t220;
    *(uint8_t*)0x7fff001feee4 = t221;
    *(uint8_t*)0x7fff001feee3 = t222;
    *(uint8_t*)0x7fff001feee2 = t223;
    *(uint8_t*)0x7fff001feee1 = t224;
    *(uint64_t*)0x7fff001feee0 = v7035;

    // 0x181310caf: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t225;
    *(uint8_t*)0x7fff001fef0e = t226;
    *(uint8_t*)0x7fff001fef0d = t227;
    *(uint8_t*)0x7fff001fef0c = t228;
    *(uint8_t*)0x7fff001fef0b = t229;
    *(uint8_t*)0x7fff001fef0a = t230;
    *(uint8_t*)0x7fff001fef09 = t231;
    *(uint64_t*)0x7fff001fef08 = v7130;

    // 0x181310ccc: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t232;
    *(uint8_t*)0x7fff001fef36 = t233;
    *(uint8_t*)0x7fff001fef35 = t234;
    *(uint8_t*)0x7fff001fef34 = t235;
    *(uint8_t*)0x7fff001fef33 = t236;
    *(uint8_t*)0x7fff001fef32 = t237;
    *(uint8_t*)0x7fff001fef31 = t238;
    *(uint64_t*)0x7fff001fef30 = v7163;

    // 0x181310d32: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0xae;
    *(uint8_t*)0x7fff001fefb6 = 0xa7;
    *(uint8_t*)0x7fff001fefb5 = 0xa0;
    *(uint8_t*)0x7fff001fefb4 = 0xb6;
    *(uint8_t*)0x7fff001fefb3 = 0x16;
    *(uint8_t*)0x7fff001fefb2 = 0x6f;
    *(uint8_t*)0x7fff001fefb1 = 0x76;
    *(uint64_t*)0x7fff001fefb0 = v7278;

    // 0x181310d3e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xc8;
    *(uint8_t*)0x7fff001fefde = 0x51;
    *(uint8_t*)0x7fff001fefdd = 0x18;
    *(uint8_t*)0x7fff001fefdc = 0x3f;
    *(uint8_t*)0x7fff001fefdb = 0x85;
    *(uint8_t*)0x7fff001fefda = 0x5d;
    *(uint8_t*)0x7fff001fefd9 = 0x13;
    *(uint64_t*)0x7fff001fefd8 = v7297;

    // 0x18040be26: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x18040be2b;

    // 0x18040be33: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xbe;
    *(uint64_t*)0x7fff001feff8 = 0x18040be38;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t239;
    *(uint8_t*)0x7fff001feff6 = t240;
    *(uint8_t*)0x7fff001feff5 = t241;
    *(uint8_t*)0x7fff001feff4 = t242;
    *(uint8_t*)0x7fff001feff3 = t243;
    *(uint8_t*)0x7fff001feff2 = t244;
    *(uint8_t*)0x7fff001feff1 = t245;
    *(uint64_t*)0x7fff001feff0 = v7476;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t246;
    *(uint8_t*)0x7fff001fefee = t247;
    *(uint8_t*)0x7fff001fefed = t248;
    *(uint8_t*)0x7fff001fefec = t249;
    *(uint8_t*)0x7fff001fefeb = t250;
    *(uint8_t*)0x7fff001fefea = t251;
    *(uint8_t*)0x7fff001fefe9 = t252;
    *(uint64_t*)0x7fff001fefe8 = v7434;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t253;
    *(uint8_t*)0x7fff001fefe6 = t254;
    *(uint8_t*)0x7fff001fefe5 = t255;
    *(uint8_t*)0x7fff001fefe4 = t256;
    *(uint8_t*)0x7fff001fefe3 = t257;
    *(uint8_t*)0x7fff001fefe2 = t258;
    *(uint8_t*)0x7fff001fefe1 = t259;
    *(uint64_t*)0x7fff001fefe0 = v7468;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7462;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t260;
```

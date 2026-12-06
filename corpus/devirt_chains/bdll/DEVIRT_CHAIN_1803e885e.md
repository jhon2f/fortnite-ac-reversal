# Devirtualized pseudocode — chain bdll_1803e885e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e885e` |
| seed | `0x15a38dd289396072` |
| insns_emulated | `4000` |
| expected_insns | `692` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x195c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 671 |
| raw mem_writes | 7404 |
| stmts after lifting | 8075 |
| constant-only writes before fold | 7504 |
| constant-only writes after fold  | 7504 |
| byte-stores coalesced | 86 |
| stmts killed by DCE | 6928 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x7fff001ff0a0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x195e
```

## CSE common sub-expressions

```
    t1 = (v4338 ^ v4336)
    t2 = (v4340 * v4336)
    t3 = (v4351 >> 0x3c)
    t4 = (v4360 >> 0x20)
    t5 = (v4362 >> (zext<64>(extract<7:0>(v4353)) & 0x3f))
    t6 = (v4378 ^ v4376)
    t7 = (v4380 * v4376)
    t8 = (v4391 >> 0x3c)
    t9 = (v4400 >> 0x20)
   t10 = (v4402 >> (zext<64>(extract<7:0>(v4393)) & 0x3f))
   t11 = (v4369 ^ v4347)
   t12 = (v4416 * v4336)
   t13 = (v4409 ^ v4387)
   t14 = (v4427 * v4376)
   t15 = (v4434 ^ v4423)
   t16 = (v4445 ^ v4438)
   t17 = (v4456 ^ v4454)
   t18 = (v4458 * v4454)
   t19 = (v4469 >> 0x3c)
   t20 = (v4478 >> 0x20)
   t21 = (v4480 >> (zext<64>(extract<7:0>(v4471)) & 0x3f))
   t22 = (v4487 ^ v4465)
   t23 = (v4494 * v4454)
   t24 = (v4501 ^ v4423)
   t25 = (v4512 ^ v4505)
   t26 = (v4514 | v4447)
   t27 = concat(extract<63:8>(v4447), ((v4556 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v4447), 0x0)
   t29 = (v4569 ^ v4567)
   t30 = (v4571 * v4567)
   t31 = (v4582 >> 0x3c)
   t32 = (v4591 >> 0x20)
   t33 = (v4593 >> (zext<64>(extract<7:0>(v4584)) & 0x3f))
   t34 = (v4600 ^ v4578)
   t35 = (v4607 * v4567)
   t36 = (v4614 ^ v4423)
   t37 = concat(0x0, ((v4640 == 1) ? 0x1 : 0x0))
   t38 = (v3171 ^ v4653)
   t39 = (v4655 * v4653)
   t40 = (v4666 >> 0x3c)
   t41 = (v4675 >> 0x20)
   t42 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
   t43 = (v4684 ^ v4662)
   t44 = (v4691 * v4653)
   t45 = (v4698 ^ v4423)
   t46 = (v4709 - v4020)
   t47 = (v4749 + v4741)
   t48 = (v4845 - v4847)
   t49 = (v4849 + v4826)
   t50 = (v4873 * v4871)
   t51 = (v4875 - v4867)
   t52 = (v4891 + v4847)
   t53 = -(v4891)
   t54 = (v4911 - v4901)
   t55 = (v4934 + v4913)
   t56 = (v5177 - v5157)
   t57 = (v5217 - v5225)
   t58 = (v4837 - v5286)
   t59 = (v5288 + v4826)
   t60 = (v5310 * v5308)
   t61 = (v5314 - v5304)
   t62 = (v5330 + v5286)
   t63 = -(v5330)
   t64 = (v5359 - v5312)
   t65 = (v5371 + v5361)
   t66 = (v5432 - v5430)
   t67 = (v5484 & 0xffffffffffffff00)
   t68 = (v5493 | v5486)
   t69 = (v5502 * v5495)
   t70 = (v5622 | v5486)
   t71 = (v5624 * v5631)
   t72 = (v5482 * v5631)
   t73 = (v5655 - v5643)
   t74 = (v5685 - v5643)
   t75 = (v5595 - v5709)
   t76 = extract<63:56>(v2059)
   t77 = extract<55:48>(v2059)
   t78 = extract<47:40>(v2059)
   t79 = extract<39:32>(v2059)
   t80 = extract<31:24>(v2059)
   t81 = extract<23:16>(v2059)
   t82 = extract<15:8>(v2059)
   t83 = extract<63:56>(v2050)
   t84 = extract<55:48>(v2050)
   t85 = extract<47:40>(v2050)
   t86 = extract<39:32>(v2050)
   t87 = extract<31:24>(v2050)
   t88 = extract<23:16>(v2050)
   t89 = extract<15:8>(v2050)
   t90 = extract<63:56>(v2056)
   t91 = extract<55:48>(v2056)
   t92 = extract<47:40>(v2056)
   t93 = extract<39:32>(v2056)
   t94 = extract<31:24>(v2056)
   t95 = extract<23:16>(v2056)
   t96 = extract<15:8>(v2056)
   t97 = extract<63:56>(v2048)
   t98 = extract<55:48>(v2048)
   t99 = extract<47:40>(v2048)
  t100 = extract<39:32>(v2048)
  t101 = extract<31:24>(v2048)
  t102 = extract<23:16>(v2048)
  t103 = extract<15:8>(v2048)
  t104 = extract<63:56>(v2049)
  t105 = extract<55:48>(v2049)
  t106 = extract<47:40>(v2049)
  t107 = extract<39:32>(v2049)
  t108 = extract<31:24>(v2049)
  t109 = extract<23:16>(v2049)
  t110 = extract<15:8>(v2049)
  t111 = extract<63:56>(v2055)
  t112 = extract<55:48>(v2055)
  t113 = extract<47:40>(v2055)
  t114 = extract<39:32>(v2055)
  t115 = extract<31:24>(v2055)
  t116 = extract<23:16>(v2055)
  t117 = extract<15:8>(v2055)
  t118 = extract<63:56>(v2054)
  t119 = extract<55:48>(v2054)
  t120 = extract<47:40>(v2054)
  t121 = extract<39:32>(v2054)
  t122 = extract<31:24>(v2054)
  t123 = extract<23:16>(v2054)
  t124 = extract<15:8>(v2054)
  t125 = extract<63:56>(v2051)
  t126 = extract<55:48>(v2051)
  t127 = extract<47:40>(v2051)
  t128 = extract<39:32>(v2051)
  t129 = extract<31:24>(v2051)
  t130 = extract<23:16>(v2051)
  t131 = extract<15:8>(v2051)
  t132 = extract<63:56>(v2247)
  t133 = extract<55:48>(v2247)
  t134 = extract<47:40>(v2247)
  t135 = extract<39:32>(v2247)
  t136 = extract<31:24>(v2247)
  t137 = extract<23:16>(v2247)
  t138 = extract<15:8>(v2247)
  t139 = extract<63:56>(v2058)
  t140 = extract<55:48>(v2058)
  t141 = extract<47:40>(v2058)
  t142 = extract<39:32>(v2058)
  t143 = extract<31:24>(v2058)
  t144 = extract<23:16>(v2058)
  t145 = extract<15:8>(v2058)
  t146 = extract<63:56>(v2053)
  t147 = extract<55:48>(v2053)
  t148 = extract<47:40>(v2053)
  t149 = extract<39:32>(v2053)
  t150 = extract<31:24>(v2053)
  t151 = extract<23:16>(v2053)
  t152 = extract<15:8>(v2053)
  t153 = extract<63:56>(v2057)
  t154 = extract<55:48>(v2057)
  t155 = extract<47:40>(v2057)
  t156 = extract<39:32>(v2057)
  t157 = extract<31:24>(v2057)
  t158 = extract<23:16>(v2057)
  t159 = extract<15:8>(v2057)
  t160 = extract<63:56>(v3093)
  t161 = extract<55:48>(v3093)
  t162 = extract<47:40>(v3093)
  t163 = extract<39:32>(v3093)
  t164 = extract<31:24>(v3093)
  t165 = extract<23:16>(v3093)
  t166 = extract<15:8>(v3093)
  t167 = extract<63:56>(v3119)
  t168 = extract<55:48>(v3119)
  t169 = extract<47:40>(v3119)
  t170 = extract<39:32>(v3119)
  t171 = extract<31:24>(v3119)
  t172 = extract<23:16>(v3119)
  t173 = extract<15:8>(v3119)
  t174 = extract<63:56>(v3132)
  t175 = extract<55:48>(v3132)
  t176 = extract<47:40>(v3132)
  t177 = extract<39:32>(v3132)
  t178 = extract<31:24>(v3132)
  t179 = extract<23:16>(v3132)
  t180 = extract<15:8>(v3132)
  t181 = extract<63:56>(v3145)
  t182 = extract<55:48>(v3145)
  t183 = extract<47:40>(v3145)
  t184 = extract<39:32>(v3145)
  t185 = extract<31:24>(v3145)
  t186 = extract<23:16>(v3145)
  t187 = extract<15:8>(v3145)
  t188 = extract<63:56>(v3173)
  t189 = extract<55:48>(v3173)
  t190 = extract<47:40>(v3173)
  t191 = extract<39:32>(v3173)
  t192 = extract<31:24>(v3173)
  t193 = extract<23:16>(v3173)
  t194 = extract<15:8>(v3173)
  t195 = extract<63:56>(v3186)
  t196 = extract<55:48>(v3186)
  t197 = extract<47:40>(v3186)
  t198 = extract<39:32>(v3186)
  t199 = extract<31:24>(v3186)
  t200 = extract<23:16>(v3186)
  t201 = extract<15:8>(v3186)
  t202 = (v4618 - v4625)
  t203 = extract<63:56>(v4983)
  t204 = extract<55:48>(v4983)
  t205 = extract<47:40>(v4983)
  t206 = extract<39:32>(v4983)
  t207 = extract<31:24>(v4983)
  t208 = extract<23:16>(v4983)
  t209 = extract<15:8>(v4983)
  t210 = extract<63:56>(v5411)
  t211 = extract<55:48>(v5411)
  t212 = extract<47:40>(v5411)
  t213 = extract<39:32>(v5411)
  t214 = extract<31:24>(v5411)
  t215 = extract<23:16>(v5411)
  t216 = extract<15:8>(v5411)
  t217 = extract<63:56>(v5446)
  t218 = extract<55:48>(v5446)
  t219 = extract<47:40>(v5446)
  t220 = extract<39:32>(v5446)
  t221 = extract<31:24>(v5446)
  t222 = extract<23:16>(v5446)
  t223 = extract<15:8>(v5446)
  t224 = extract<63:56>(v5767)
  t225 = extract<55:48>(v5767)
  t226 = extract<47:40>(v5767)
  t227 = extract<39:32>(v5767)
  t228 = extract<31:24>(v5767)
  t229 = extract<23:16>(v5767)
  t230 = extract<15:8>(v5767)
  t231 = extract<63:56>(v5811)
  t232 = extract<55:48>(v5811)
  t233 = extract<47:40>(v5811)
  t234 = extract<39:32>(v5811)
  t235 = extract<31:24>(v5811)
  t236 = extract<23:16>(v5811)
  t237 = extract<15:8>(v5811)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815e6943: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18104d762: mov rbp, rsp
    rbp = v2783;

    // 0x18104d76c: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18104d774: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18104d783: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x18104d79b: mov rbx, rax
    rbx = v2831;

    // 0x18104d7a5: mov rax, rcx
    rax = v2840;

    // 0x18104d7fc: mov r9, rax
    r9 = v2844;

    // 0x18104d81d: add r9, r10
    r9 = v2950;

    // 0x18104d820: add rdx, r8
    rdx = v2824;

    // 0x18104d829: imul r9, r11
    r9 = v2976;

    // 0x18104d84e: sub rsi, r8
    rsi = v3017;

    // 0x18104d862: add rdx, rsi
    rdx = v3049;

    // 0x18104d865: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x18104d86d: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x18104d876: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x18104d882: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x18104d88e: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x18104d89d: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18104d8ac: mov rsi, r12
    rsi = v2673;

    // 0x18104d8b3: mov r12, qword ptr [r12 + 0xb8]
    r12 = v2054;

    // 0x18104d8bb: mov r8, qword ptr [rsi + 0xf0]
    r8 = v2247;

    // 0x18104d8c9: mov r8, qword ptr [rsi + 0x120]
    r8 = v2058;

    // 0x18104d8d7: mov r8, qword ptr [rsi + 0x198]
    r8 = v2729;

    // 0x18104d915: sub rcx, r9
    rcx = v2840;

    // 0x18104d91c: mov r8, rsi
    r8 = v3249;

    // 0x18104d926: add r8, r9
    r8 = v3282;

    // 0x18104d929: add r8, rcx
    r8 = v3290;

    // 0x18104d936: sub r8, rax
    r8 = v3298;

    // 0x18104d939: sub rsi, rax
    rsi = v3314;

    // 0x18104d93f: add rdx, rax
    rdx = v3342;

    // 0x18104d942: imul r8, r11
    r8 = v3326;

    // 0x18104d950: add rdx, rsi
    rdx = v3370;

    // 0x18104d96b: mov rsi, rax
    rsi = v3392;

    // 0x18104d96e: mov r10, rax
    r10 = v3392;

    // 0x18104d971: xor rsi, rdx
    rsi = v3394;

    // 0x18104d978: mov rcx, rsi
    rcx = v3407;

    // 0x18104d97f: mov rax, rsi
    rax = v3407;

    // 0x18104d993: mov r8, r10
    r8 = v3398;

    // 0x18104d996: xor r8, rdi
    r8 = v3436;

    // 0x18104d99d: mov rcx, r8
    rcx = v3447;

    // 0x18104d9a4: mov r9, r8
    r9 = v3447;

    // 0x18104d9c6: mov rdi, r10
    rdi = v3398;

    // 0x18104d9c9: xor rdi, rsi
    rdi = v3498;

    // 0x18104d9d0: mov rcx, rdi
    rcx = v3509;

    // 0x18104d9d7: mov rdx, rdi
    rdx = v3509;

    // 0x18104d9f5: mov rdi, r10
    rdi = v3398;

    // 0x18104d9f8: xor rdi, rsi
    rdi = v3556;

    // 0x18104d9ff: mov rcx, rdi
    rcx = v3567;

    // 0x18104da06: mov r8, rdi
    r8 = v3567;

    // 0x18104da5d: mov r8, r10
    r8 = v3398;

    // 0x18104da60: xor r8, rsi
    r8 = v3676;

    // 0x18104da67: mov rcx, r8
    rcx = v3687;

    // 0x18104da6e: mov r9, r8
    r9 = v3687;

    // 0x18104daab: sub r8, rdi
    r8 = v3770;

    // 0x18104dac0: mov rdx, r10
    rdx = v3398;

    // 0x18104dac3: xor rdx, rax
    rdx = v3795;

    // 0x18104daca: mov rcx, rdx
    rcx = v3806;

    // 0x18104dad1: mov rsi, rdx
    rsi = v3806;

    // 0x18104dadb: add r8, rdi
    r8 = v3766;

    // 0x18104daef: mov rdx, r10
    rdx = v3398;

    // 0x18104daf2: xor rdx, rax
    rdx = v3854;

    // 0x18104daf9: mov rcx, rdx
    rcx = v3865;

    // 0x18104db00: mov r9, rdx
    r9 = v3865;

    // 0x18104db2b: mov rdx, r10
    rdx = v3398;

    // 0x18104db2e: mov r15, r10
    r15 = v3398;

    // 0x18104db31: xor rdx, rax
    rdx = v3921;

    // 0x18104db38: mov rcx, rdx
    rcx = v3934;

    // 0x18104db3f: mov r9, rdx
    r9 = v3934;

    // 0x18104db74: sub r9, r8
    r9 = v4010;

    // 0x18104db77: imul r9, rax
    r9 = v4012;

    // 0x18104db80: lea rax, [r8 + r9]
    rax = v4020;

    // 0x18104dbb0: mov r14, r15
    r14 = v3925;

    // 0x18104dbb7: xor r14, rdx
    r14 = v4079;

    // 0x18104dbbe: mov rcx, r14
    rcx = v4101;

    // 0x18104dbc5: mov r13, r14
    r13 = v4101;

    // 0x18104dbee: mov r14, rdx
    r14 = v4172;

    // 0x18104dbfb: mov r11, r15
    r11 = v3925;

    // 0x18104dbfe: xor r11, rdx
    r11 = v4176;

    // 0x18104dc05: mov rcx, r11
    rcx = v4187;

    // 0x18104dc0c: mov rbx, r11
    rbx = v4187;

    // 0x18104dc2f: mov rcx, rbx
    rcx = v4247;

    // 0x18104dc32: sub rcx, r8
    rcx = v4265;

    // 0x18104dc38: sub rcx, r10
    rcx = v4275;

    // 0x18104dc54: sub rax, rcx
    rax = v4045;

    // 0x18104dc6e: mov rdx, r12
    rdx = v3171;

    // 0x18104dc71: xor rdx, r13
    rdx = t1;

    // 0x18104dc74: imul rdx, r13
    rdx = t2;

    // 0x18104dc78: mov rcx, rdx
    rcx = v4347;

    // 0x18104dc7b: shr rcx, 0x3c
    rcx = t3;

    // 0x18104dc7f: mov rax, rdx
    rax = v4347;

    // 0x18104dc82: shr rax, 0x20
    rax = t4;

    // 0x18104dc86: shr rax, cl
    rax = t5;

    // 0x18104dc93: mov r15, r12
    r15 = v3171;

    // 0x18104dc96: xor r15, r11
    r15 = t6;

    // 0x18104dc99: imul r15, r11
    r15 = t7;

    // 0x18104dc9d: mov rcx, r15
    rcx = v4387;

    // 0x18104dca0: shr rcx, 0x3c
    rcx = t8;

    // 0x18104dca4: mov rbx, r15
    rbx = v4387;

    // 0x18104dca7: shr rbx, 0x20
    rbx = t9;

    // 0x18104dcab: shr rbx, cl
    rbx = t10;

    // 0x18104dcae: xor rax, rdx
    rax = t11;

    // 0x18104dcb1: imul rax, r13
    rax = t12;

    // 0x18104dcb5: xor rbx, r15
    rbx = t13;

    // 0x18104dcb8: imul rbx, r11
    rbx = t14;

    // 0x18104dcbc: xor rbx, rax
    rbx = t15;

    // 0x18104dcc9: xor rdx, rbx
    rdx = t16;

    // 0x18104dcd6: mov rbx, r12
    rbx = v3171;

    // 0x18104dcd9: xor rbx, r11
    rbx = t17;

    // 0x18104dcdc: imul rbx, r11
    rbx = t18;

    // 0x18104dce0: mov rcx, rbx
    rcx = v4465;

    // 0x18104dce3: shr rcx, 0x3c
    rcx = t19;

    // 0x18104dce7: mov r15, rbx
    r15 = v4465;

    // 0x18104dcea: shr r15, 0x20
    r15 = t20;

    // 0x18104dcee: shr r15, cl
    r15 = t21;

    // 0x18104dcf1: xor r15, rbx
    r15 = t22;

    // 0x18104dcf4: imul r15, r11
    r15 = t23;

    // 0x18104dcf8: xor r15, rax
    r15 = t24;

    // 0x18104dd05: xor rcx, r15
    rcx = t25;

    // 0x18104dd08: mov r13, qword ptr [rbp - 0x10]
    r13 = v2820;

    // 0x18104dd0f: mov r11, qword ptr [rbp - 8]
    r11 = v3005;

    // 0x18104dd21: or rcx, rdx
    rcx = t26;

    // 0x18104dd24: sete dl
    rdx = t27;

    // 0x18104dd27: and dl, r11b
    rdx = t28;

    // 0x18104dd34: mov rbx, r12
    rbx = v3171;

    // 0x18104dd37: xor rbx, r11
    rbx = t29;

    // 0x18104dd3a: imul rbx, r11
    rbx = t30;

    // 0x18104dd3e: mov rcx, rbx
    rcx = v4578;

    // 0x18104dd41: shr rcx, 0x3c
    rcx = t31;

    // 0x18104dd45: mov r15, rbx
    r15 = v4578;

    // 0x18104dd48: shr r15, 0x20
    r15 = t32;

    // 0x18104dd4c: shr r15, cl
    r15 = t33;

    // 0x18104dd4f: xor r15, rbx
    r15 = t34;

    // 0x18104dd52: imul r15, r11
    r15 = t35;

    // 0x18104dd56: xor r15, rax
    r15 = t36;

    // 0x18104dd69: sete r14b
    r14 = t37;

    // 0x18104dd7d: xor r12, rdx
    r12 = t38;

    // 0x18104dd80: imul r12, rdx
    r12 = t39;

    // 0x18104dd84: mov rcx, r12
    rcx = v4662;

    // 0x18104dd87: shr rcx, 0x3c
    rcx = t40;

    // 0x18104dd8b: mov rbx, r12
    rbx = v4662;

    // 0x18104dd8e: shr rbx, 0x20
    rbx = t41;

    // 0x18104dd92: shr rbx, cl
    rbx = t42;

    // 0x18104dd95: xor rbx, r12
    rbx = t43;

    // 0x18104dd98: imul rbx, rdx
    rbx = t44;

    // 0x18104dd9c: xor rbx, rax
    rbx = t45;

    // 0x18104dd9f: sub rbx, r8
    rbx = v4702;

    // 0x18104dda2: sub rbx, r9
    rbx = t46;

    // 0x18104dda5: sub rbx, r10
    rbx = v4717;

    // 0x18104dda8: sub rbx, rsi
    rbx = v4725;

    // 0x18104ddab: sub rbx, rdi
    rbx = v4733;

    // 0x18104ddb8: add rax, rbx
    rax = t47;

    // 0x18104ddbb: add r8, qword ptr [rbp - 0x48]
    r8 = v3080;

    // 0x18104ddc2: add r8, qword ptr [rbp - 0x58]
    r8 = v4767;

    // 0x18104ddc6: add r8, rdi
    r8 = v4775;

    // 0x18104ddda: add rcx, rax
    rcx = v4793;

    // 0x18104ddf8: mov r10, qword ptr [rbp - 0x38]
    r10 = v2805;

    // 0x18104ddff: mov rdi, rax
    rdi = v4837;

    // 0x18104de02: mov r9, qword ptr [rbp - 0x70]
    r9 = v3093;

    // 0x18104de06: sub rdi, r9
    rdi = t48;

    // 0x18104de09: add rdi, rdx
    rdi = t49;

    // 0x18104de0c: mov r13, qword ptr [rbp - 0x28]
    r13 = v3992;

    // 0x18104de10: imul rdi, r13
    rdi = v4857;

    // 0x18104de1e: mov rsi, r9
    rsi = v4847;

    // 0x18104de21: imul rsi, r8
    rsi = t50;

    // 0x18104de25: sub rsi, rdi
    rsi = t51;

    // 0x18104de2d: add rsi, rdi
    rsi = v4867;

    // 0x18104de30: lea rdi, [rsi + r9]
    rdi = t52;

    // 0x18104de34: mov rbx, r9
    rbx = v4847;

    // 0x18104de37: neg rsi
    rsi = t53;

    // 0x18104de3a: mov r9, rsi
    r9 = v4903;

    // 0x18104de3d: sub r9, rbx
    r9 = t54;

    // 0x18104de54: add r10, r9
    r10 = t55;

    // 0x18104de57: or r14, qword ptr [rbp - 0x50]
    r14 = v4534;

    // 0x18104de5b: mov r11, qword ptr [rbp - 0x20]
    r11 = v4218;

    // 0x18104de63: add rdi, r10
    rdi = v4899;

    // 0x18104de66: sub rsi, r10
    rsi = v4903;

    // 0x18104de6d: add rsi, rdi
    rsi = v4963;

    // 0x18104de70: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3925;

    // 0x18104de88: mov r9, rdi
    r9 = v5010;

    // 0x18104de8b: sub rdi, r8
    rdi = v5010;

    // 0x18104de98: mov r10, rbx
    r10 = v4991;

    // 0x18104dea4: mov r8, rbx
    r8 = v4991;

    // 0x18104dec5: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x18104dee7: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3748;

    // 0x18104deeb: mov rsi, rbx
    rsi = v5164;

    // 0x18104deee: mov r9, qword ptr [rbp - 0x60]
    r9 = v2838;

    // 0x18104def2: or rsi, r9
    rsi = v5168;

    // 0x18104def5: mov r15, qword ptr [rbp - 0x88]
    r15 = v3119;

    // 0x18104defc: sub r15, r8
    r15 = t56;

    // 0x18104df03: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3214;

    // 0x18104df0a: add r8, rsi
    r8 = v5157;

    // 0x18104df0d: sub rdi, rsi
    rdi = v5193;

    // 0x18104df10: sub r15, rsi
    r15 = v5179;

    // 0x18104df13: imul rdi, r13
    rdi = v5209;

    // 0x18104df1a: sub r15, rdi
    r15 = t57;

    // 0x18104df1d: mov rsi, r14
    rsi = v4950;

    // 0x18104df20: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4053;

    // 0x18104df24: or rsi, rcx
    rsi = v5247;

    // 0x18104df27: or rsi, r11
    rsi = v4957;

    // 0x18104df2e: add r15, r8
    r15 = v5229;

    // 0x18104df36: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3132;

    // 0x18104df3d: sub rax, rdi
    rax = t58;

    // 0x18104df40: add rax, rdx
    rax = t59;

    // 0x18104df43: imul rax, r13
    rax = v5296;

    // 0x18104df51: mov rdx, rdi
    rdx = v5286;

    // 0x18104df54: mov r8, rdi
    r8 = v5286;

    // 0x18104df57: imul rdx, rsi
    rdx = t60;

    // 0x18104df5b: sub rdx, rax
    rdx = t61;

    // 0x18104df62: add rdx, rax
    rdx = v5304;

    // 0x18104df6d: lea rax, [rdx + rdi]
    rax = t62;

    // 0x18104df71: neg rdx
    rdx = t63;

    // 0x18104df74: mov rdi, rdx
    rdi = v5351;

    // 0x18104df77: sub rdi, r8
    rdi = t64;

    // 0x18104df87: add r8, rdi
    r8 = t65;

    // 0x18104df8e: add rax, r8
    rax = v5349;

    // 0x18104df91: sub rdx, r8
    rdx = v5351;

    // 0x18104df98: add rdx, rax
    rdx = v5391;

    // 0x18104dfa3: mov rax, qword ptr [rbp - 0xa0]
    rax = v3145;

    // 0x18104dfaa: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3199;

    // 0x18104dfb1: sub rdx, rax
    rdx = t66;

    // 0x18104dfb8: add rdx, rax
    rdx = v5430;

    // 0x18104dfc3: mov rax, qword ptr [rbp - 0x10]
    rax = v2820;

    // 0x18104dfcb: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3173;

    // 0x18104dfd2: mov rdx, r15
    rdx = v5482;

    // 0x18104dfd5: and rdx, 0xffffffffffffff00
    rdx = t67;

    // 0x18104dfdf: or rsi, rdx
    rsi = t68;

    // 0x18104dfec: imul rax, rsi
    rax = t69;

    // 0x18104dff0: mov rsi, r9
    rsi = v5168;

    // 0x18104dff3: mov rdi, r9
    rdi = v5168;

    // 0x18104dff6: or rsi, r13
    rsi = v4865;

    // 0x18104dff9: mov rcx, r13
    rcx = v4865;

    // 0x18104dffc: or rsi, r14
    rsi = v5512;

    // 0x18104dfff: or rsi, rbx
    rsi = v5521;

    // 0x18104e01e: mov r10, rbx
    r10 = v5164;

    // 0x18104e021: mov r9, r15
    r9 = v5482;

    // 0x18104e024: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3214;

    // 0x18104e028: sub r9, rbx
    r9 = v5549;

    // 0x18104e02f: add rbx, r10
    rbx = v5561;

    // 0x18104e032: sub rax, rbx
    rax = v5504;

    // 0x18104e035: mov r13, rbx
    r13 = v5565;

    // 0x18104e03c: add r10, rax
    r10 = v5583;

    // 0x18104e03f: sub r9, r10
    r9 = v5553;

    // 0x18104e042: mov r10, qword ptr [rbp - 0x10]
    r10 = v2820;

    // 0x18104e055: or r10, rdx
    r10 = t70;

    // 0x18104e062: imul r10, rdx
    r10 = t71;

    // 0x18104e066: imul r15, rdx
    r15 = t72;

    // 0x18104e06a: mov rdx, r9
    rdx = v5595;

    // 0x18104e06d: imul rdx, rcx
    rdx = v5641;

    // 0x18104e071: sub r10, r13
    r10 = v5633;

    // 0x18104e074: sub r10, rax
    r10 = v5647;

    // 0x18104e077: sub r10, rdx
    r10 = t73;

    // 0x18104e07a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4053;

    // 0x18104e082: sub r15, r13
    r15 = v5637;

    // 0x18104e085: sub r15, rax
    r15 = v5677;

    // 0x18104e088: sub r15, rdx
    r15 = t74;

    // 0x18104e08b: sub r15, r10
    r15 = v5693;

    // 0x18104e08e: add r10, rdx
    r10 = v5643;

    // 0x18104e091: add rax, r13
    rax = v5581;

    // 0x18104e094: sub r9, r10
    r9 = t75;

    // 0x18104e097: add rax, r10
    rax = v5709;

    // 0x18104e09a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4218;

    // 0x18104e0a2: sub r9, r15
    r9 = v5725;

    // 0x18104e0a5: add rax, r15
    rax = v5733;

    // 0x18104e0ac: add rax, r9
    rax = v5755;

    // 0x18104e0b7: mov rax, qword ptr [rbp - 0xb8]
    rax = v3186;

    // 0x18104e0be: mov r9, qword ptr [rbp - 0x30]
    r9 = v3925;

    // 0x18104e0c2: sub rax, r9
    rax = v5786;

    // 0x18104e0c5: or rsi, rdx
    rsi = v5528;

    // 0x18104e0c8: mov r15, rdx
    r15 = v5741;

    // 0x18104e0cb: imul rsi, rax
    rsi = v5790;

    // 0x18104e0cf: add rsi, r9
    rsi = v5807;

    // 0x18104e0e2: or rax, qword ptr [rbp - 0xc8]
    rax = v2885;

    // 0x18104e0e9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2807;

    // 0x18104e0f0: sub rdx, r9
    rdx = v5848;

    // 0x18104e0f3: or rax, rcx
    rax = v5671;

    // 0x18104e0f6: or rax, r14
    rax = v4950;

    // 0x18104e0f9: or rax, r15
    rax = v5805;

    // 0x18104e100: add rax, r9
    rax = v5788;

    // 0x18104e119: mov r10, qword ptr [rbp - 0x48]
    r10 = v3080;

    // 0x18104e11d: add rax, r10
    rax = v5908;

    // 0x18104e131: mov rbx, rcx
    rbx = v5671;

    // 0x18104e134: sub rax, rdx
    rax = v5910;

    // 0x18104e156: add rdx, rax
    rdx = v5962;

    // 0x18104e163: add rax, rdx
    rax = v5974;

    // 0x18104e16a: add rax, rsi
    rax = v5976;

    // 0x18104e18d: add rdx, rax
    rdx = v6013;

    // 0x18104e1a2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3632;

    // 0x18104e1c0: add rdx, rax
    rdx = v6056;

    // 0x18104e1cb: add r11, qword ptr [rbp - 0xc0]
    r11 = v3106;

    // 0x18104e1dc: add rax, r8
    rax = v6095;

    // 0x18104e1e3: sub r8, rax
    r8 = v5543;

    // 0x18104e1f0: add rdx, r8
    rdx = v6117;

    // 0x18104e1f3: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6119;

    // 0x18104e1f8: or r15, rbx
    r15 = v5932;

    // 0x18104e20f: sub r8, rsi
    r8 = v6138;

    // 0x18104e223: add rax, r11
    rax = v6087;

    // 0x18104e229: add rax, rsi
    rax = v6190;

    // 0x18104e22c: add rax, r9
    rax = v6198;

    // 0x18104e247: pop rbp
    rbp = v2057;

    // 0x1804080d3: mov rsp, r12
    rsp = v5102;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v4983;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5267;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5411;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5446;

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
    rbx = v5767;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5811;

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
    rax = v5883;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1804080e3: call qword ptr [rax + 0x38]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t76;
    *(uint8_t*)0x7fff001fee4e = t77;
    *(uint8_t*)0x7fff001fee4d = t78;
    *(uint8_t*)0x7fff001fee4c = t79;
    *(uint8_t*)0x7fff001fee4b = t80;
    *(uint8_t*)0x7fff001fee4a = t81;
    *(uint8_t*)0x7fff001fee49 = t82;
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
    *(uint8_t*)0x7fff001fee7f = t83;
    *(uint8_t*)0x7fff001fee7e = t84;
    *(uint8_t*)0x7fff001fee7d = t85;
    *(uint8_t*)0x7fff001fee7c = t86;
    *(uint8_t*)0x7fff001fee7b = t87;
    *(uint8_t*)0x7fff001fee7a = t88;
    *(uint8_t*)0x7fff001fee79 = t89;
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
    *(uint8_t*)0x7fff001fee27 = t90;
    *(uint8_t*)0x7fff001fee26 = t91;
    *(uint8_t*)0x7fff001fee25 = t92;
    *(uint8_t*)0x7fff001fee24 = t93;
    *(uint8_t*)0x7fff001fee23 = t94;
    *(uint8_t*)0x7fff001fee22 = t95;
    *(uint8_t*)0x7fff001fee21 = t96;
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
    *(uint8_t*)0x7fff001feebf = t97;
    *(uint8_t*)0x7fff001feebe = t98;
    *(uint8_t*)0x7fff001feebd = t99;
    *(uint8_t*)0x7fff001feebc = t100;
    *(uint8_t*)0x7fff001feebb = t101;
    *(uint8_t*)0x7fff001feeba = t102;
    *(uint8_t*)0x7fff001feeb9 = t103;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t104;
    *(uint8_t*)0x7fff001feec6 = t105;
    *(uint8_t*)0x7fff001feec5 = t106;
    *(uint8_t*)0x7fff001feec4 = t107;
    *(uint8_t*)0x7fff001feec3 = t108;
    *(uint8_t*)0x7fff001feec2 = t109;
    *(uint8_t*)0x7fff001feec1 = t110;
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
    *(uint8_t*)0x7fff001feee7 = t111;
    *(uint8_t*)0x7fff001feee6 = t112;
    *(uint8_t*)0x7fff001feee5 = t113;
    *(uint8_t*)0x7fff001feee4 = t114;
    *(uint8_t*)0x7fff001feee3 = t115;
    *(uint8_t*)0x7fff001feee2 = t116;
    *(uint8_t*)0x7fff001feee1 = t117;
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
    *(uint8_t*)0x7fff001feeff = t118;
    *(uint8_t*)0x7fff001feefe = t119;
    *(uint8_t*)0x7fff001feefd = t120;
    *(uint8_t*)0x7fff001feefc = t121;
    *(uint8_t*)0x7fff001feefb = t122;
    *(uint8_t*)0x7fff001feefa = t123;
    *(uint8_t*)0x7fff001feef9 = t124;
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
    *(uint8_t*)0x7fff001fef0f = t125;
    *(uint8_t*)0x7fff001fef0e = t126;
    *(uint8_t*)0x7fff001fef0d = t127;
    *(uint8_t*)0x7fff001fef0c = t128;
    *(uint8_t*)0x7fff001fef0b = t129;
    *(uint8_t*)0x7fff001fef0a = t130;
    *(uint8_t*)0x7fff001fef09 = t131;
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
    *(uint8_t*)0x7fff001fef37 = t132;
    *(uint8_t*)0x7fff001fef36 = t133;
    *(uint8_t*)0x7fff001fef35 = t134;
    *(uint8_t*)0x7fff001fef34 = t135;
    *(uint8_t*)0x7fff001fef33 = t136;
    *(uint8_t*)0x7fff001fef32 = t137;
    *(uint8_t*)0x7fff001fef31 = t138;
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
    *(uint8_t*)0x7fff001fef67 = t139;
    *(uint8_t*)0x7fff001fef66 = t140;
    *(uint8_t*)0x7fff001fef65 = t141;
    *(uint8_t*)0x7fff001fef64 = t142;
    *(uint8_t*)0x7fff001fef63 = t143;
    *(uint8_t*)0x7fff001fef62 = t144;
    *(uint8_t*)0x7fff001fef61 = t145;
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
    *(uint8_t*)0x7fff001fef7f = t146;
    *(uint8_t*)0x7fff001fef7e = t147;
    *(uint8_t*)0x7fff001fef7d = t148;
    *(uint8_t*)0x7fff001fef7c = t149;
    *(uint8_t*)0x7fff001fef7b = t150;
    *(uint8_t*)0x7fff001fef7a = t151;
    *(uint8_t*)0x7fff001fef79 = t152;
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
    *(uint8_t*)0x7fff001fefbf = t153;
    *(uint8_t*)0x7fff001fefbe = t154;
    *(uint8_t*)0x7fff001fefbd = t155;
    *(uint8_t*)0x7fff001fefbc = t156;
    *(uint8_t*)0x7fff001fefbb = t157;
    *(uint8_t*)0x7fff001fefba = t158;
    *(uint8_t*)0x7fff001fefb9 = t159;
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

    // 0x1803e8875: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815e6954: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815e6962: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1815e6977: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18104d761: push rbp
    *(uint8_t*)0x7fff001fee37 = t153;
    *(uint8_t*)0x7fff001fee36 = t154;
    *(uint8_t*)0x7fff001fee35 = t155;
    *(uint8_t*)0x7fff001fee34 = t156;
    *(uint8_t*)0x7fff001fee33 = t157;
    *(uint8_t*)0x7fff001fee32 = t158;
    *(uint8_t*)0x7fff001fee31 = t159;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18104d77c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2807;

    // 0x18104d7cd: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xd6b1f5721759e17;

    // 0x18104d7d4: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2885;

    // 0x18104d7e8: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xd6b1f5721759e18;

    // 0x18104d83a: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xb88f76653c4cc298;

    // 0x18104d85e: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3005;

    // 0x18104d869: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x4b;
    *(uint8_t*)0x7fff001fedee = 0xe;
    *(uint8_t*)0x7fff001feded = 0x5c;
    *(uint8_t*)0x7fff001fedec = 0xc8;
    *(uint8_t*)0x7fff001fedeb = 0xd6;
    *(uint8_t*)0x7fff001fedea = 0x99;
    *(uint8_t*)0x7fff001fede9 = 0xdc;
    *(uint64_t*)0x7fff001fede8 = v3080;

    // 0x18104d872: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t160;
    *(uint8_t*)0x7fff001fedc6 = t161;
    *(uint8_t*)0x7fff001fedc5 = t162;
    *(uint8_t*)0x7fff001fedc4 = t163;
    *(uint8_t*)0x7fff001fedc3 = t164;
    *(uint8_t*)0x7fff001fedc2 = t165;
    *(uint8_t*)0x7fff001fedc1 = t166;
    *(uint64_t*)0x7fff001fedc0 = v3093;

    // 0x18104d87b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v3106;

    // 0x18104d887: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t167;
    *(uint8_t*)0x7fff001fedae = t168;
    *(uint8_t*)0x7fff001fedad = t169;
    *(uint8_t*)0x7fff001fedac = t170;
    *(uint8_t*)0x7fff001fedab = t171;
    *(uint8_t*)0x7fff001fedaa = t172;
    *(uint8_t*)0x7fff001feda9 = t173;
    *(uint64_t*)0x7fff001feda8 = v3119;

    // 0x18104d896: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t174;
    *(uint8_t*)0x7fff001feda6 = t175;
    *(uint8_t*)0x7fff001feda5 = t176;
    *(uint8_t*)0x7fff001feda4 = t177;
    *(uint8_t*)0x7fff001feda3 = t178;
    *(uint8_t*)0x7fff001feda2 = t179;
    *(uint8_t*)0x7fff001feda1 = t180;
    *(uint64_t*)0x7fff001feda0 = v3132;

    // 0x18104d8a5: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t181;
    *(uint8_t*)0x7fff001fed96 = t182;
    *(uint8_t*)0x7fff001fed95 = t183;
    *(uint8_t*)0x7fff001fed94 = t184;
    *(uint8_t*)0x7fff001fed93 = t185;
    *(uint8_t*)0x7fff001fed92 = t186;
    *(uint8_t*)0x7fff001fed91 = t187;
    *(uint64_t*)0x7fff001fed90 = v3145;

    // 0x18104d8af: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x18104d8c2: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t188;
    *(uint8_t*)0x7fff001fed8e = t189;
    *(uint8_t*)0x7fff001fed8d = t190;
    *(uint8_t*)0x7fff001fed8c = t191;
    *(uint8_t*)0x7fff001fed8b = t192;
    *(uint8_t*)0x7fff001fed8a = t193;
    *(uint8_t*)0x7fff001fed89 = t194;
    *(uint64_t*)0x7fff001fed88 = v3173;

    // 0x18104d8d0: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t195;
    *(uint8_t*)0x7fff001fed7e = t196;
    *(uint8_t*)0x7fff001fed7d = t197;
    *(uint8_t*)0x7fff001fed7c = t198;
    *(uint8_t*)0x7fff001fed7b = t199;
    *(uint8_t*)0x7fff001fed7a = t200;
    *(uint8_t*)0x7fff001fed79 = t201;
    *(uint64_t*)0x7fff001fed78 = v3186;

    // 0x18104d8de: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x3f;
    *(uint8_t*)0x7fff001fed9e = 0xda;
    *(uint8_t*)0x7fff001fed9d = 0xec;
    *(uint8_t*)0x7fff001fed9c = 0xbe;
    *(uint8_t*)0x7fff001fed9b = 0x94;
    *(uint8_t*)0x7fff001fed9a = 0x3f;
    *(uint8_t*)0x7fff001fed99 = 0x88;
    *(uint64_t*)0x7fff001fed98 = v3199;

    // 0x18104d8f3: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3214;

    // 0x18104d904: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x81;
    *(uint8_t*)0x7fff001fee26 = 0xb3;
    *(uint8_t*)0x7fff001fee25 = 0xeb;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0xa4;
    *(uint8_t*)0x7fff001fee22 = 0xa4;
    *(uint8_t*)0x7fff001fee21 = 0x7f;
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x18104d91f: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x18104da37: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xa9;
    *(uint8_t*)0x7fff001fed86 = 0xc4;
    *(uint8_t*)0x7fff001fed85 = 0xd8;
    *(uint8_t*)0x7fff001fed84 = 0x85;
    *(uint8_t*)0x7fff001fed83 = 0x1b;
    *(uint8_t*)0x7fff001fed82 = 0x58;
    *(uint8_t*)0x7fff001fed81 = 0xbf;
    *(uint64_t*)0x7fff001fed80 = v3632;

    // 0x18104da8c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xda7459613d04f939;

    // 0x18104da99: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3748;

    // 0x18104dab2: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2838;

    // 0x18104db66: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3992;

    // 0x18104db97: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4053;

    // 0x18104dbb3: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3925;

    // 0x18104dbe8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc270c6c9209ac69b;

    // 0x18104dc1d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4218;

    // 0x18104dc2b: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x12;
    *(uint8_t*)0x7fff001fedbe = 0xa6;
    *(uint8_t*)0x7fff001fedbd = 0xbc;
    *(uint8_t*)0x7fff001fedbc = 0x38;
    *(uint8_t*)0x7fff001fedbb = 0x8a;
    *(uint8_t*)0x7fff001fedba = 0x9b;
    *(uint8_t*)0x7fff001fedb9 = 0x59;
    *(uint64_t*)0x7fff001fedb8 = v4247;

    // 0x18104dc50: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4305;

    // 0x18104dd19: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4534;

    // 0x18104dd66: cmp r15, rcx
    *(bytes<0>*)<sym> = t202;

    // 0x18104dddd: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x51;
    *(uint8_t*)0x7fff001fee2e = 0xa4;
    *(uint8_t*)0x7fff001fee2d = 0xa4;
    *(uint8_t*)0x7fff001fee2c = 0x78;
    *(uint8_t*)0x7fff001fee2b = 0x80;
    *(uint8_t*)0x7fff001fee2a = 0x3;
    *(uint8_t*)0x7fff001fee29 = 0x57;
    *(uint64_t*)0x7fff001fee28 = v4805;

    // 0x18104deb8: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x18104dec2: cmp r9, r10
    *(bytes<0>*)<sym> = v5033;

    // 0x18104dec9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x51;
    *(uint8_t*)0x7fff001fee46 = 0xa4;
    *(uint8_t*)0x7fff001fee45 = 0xa4;
    *(uint8_t*)0x7fff001fee44 = 0x78;
    *(uint8_t*)0x7fff001fee43 = 0x80;
    *(uint8_t*)0x7fff001fee42 = 0x3;
    *(uint8_t*)0x7fff001fee41 = 0x57;
    *(uint64_t*)0x7fff001fee40 = v4805;

    // 0x18104decd: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
    *(uint64_t*)0x7fff001fee48 = v4983;

    // 0x18104df31: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v5267;

    // 0x18104df9b: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t210;
    *(uint8_t*)0x7fff001feec6 = t211;
    *(uint8_t*)0x7fff001feec5 = t212;
    *(uint8_t*)0x7fff001feec4 = t213;
    *(uint8_t*)0x7fff001feec3 = t214;
    *(uint8_t*)0x7fff001feec2 = t215;
    *(uint8_t*)0x7fff001feec1 = t216;
    *(uint64_t*)0x7fff001feec0 = v5411;

    // 0x18104dfbb: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t217;
    *(uint8_t*)0x7fff001feee6 = t218;
    *(uint8_t*)0x7fff001feee5 = t219;
    *(uint8_t*)0x7fff001feee4 = t220;
    *(uint8_t*)0x7fff001feee3 = t221;
    *(uint8_t*)0x7fff001feee2 = t222;
    *(uint8_t*)0x7fff001feee1 = t223;
    *(uint64_t*)0x7fff001feee0 = v5446;

    // 0x18104e0af: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t224;
    *(uint8_t*)0x7fff001fef36 = t225;
    *(uint8_t*)0x7fff001fef35 = t226;
    *(uint8_t*)0x7fff001fef34 = t227;
    *(uint8_t*)0x7fff001fef33 = t228;
    *(uint8_t*)0x7fff001fef32 = t229;
    *(uint8_t*)0x7fff001fef31 = t230;
    *(uint64_t*)0x7fff001fef30 = v5767;

    // 0x18104e0d2: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t231;
    *(uint8_t*)0x7fff001fef66 = t232;
    *(uint8_t*)0x7fff001fef65 = t233;
    *(uint8_t*)0x7fff001fef64 = t234;
    *(uint8_t*)0x7fff001fef63 = t235;
    *(uint8_t*)0x7fff001fef62 = t236;
    *(uint8_t*)0x7fff001fef61 = t237;
    *(uint64_t*)0x7fff001fef60 = v5811;

    // 0x18104e103: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5883;

    // 0x18104e16d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x71;
    *(uint8_t*)0x7fff001fefde = 0x74;
    *(uint8_t*)0x7fff001fefdd = 0x86;
    *(uint8_t*)0x7fff001fefdc = 0x6a;
    *(uint8_t*)0x7fff001fefdb = 0x35;
    *(uint8_t*)0x7fff001fefda = 0x77;
    *(uint8_t*)0x7fff001fefd9 = 0x7f;
    *(uint64_t*)0x7fff001fefd8 = v5988;

    // 0x18104e190: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xce;
    *(uint8_t*)0x7fff001fefe6 = 0xf6;
    *(uint8_t*)0x7fff001fefe5 = 0x1f;
    *(uint8_t*)0x7fff001fefe4 = 0x2e;
    *(uint8_t*)0x7fff001fefe3 = 0x9b;
    *(uint8_t*)0x7fff001fefe2 = 0xbc;
    *(uint8_t*)0x7fff001fefe1 = 0x6;
    *(uint64_t*)0x7fff001fefe0 = v6015;

    // 0x18104e1c3: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x4f;
    *(uint8_t*)0x7fff001fefee = 0xbb;
    *(uint8_t*)0x7fff001fefed = 0x1a;
    *(uint8_t*)0x7fff001fefec = 0x65;
    *(uint8_t*)0x7fff001fefeb = 0xc6;
    *(uint8_t*)0x7fff001fefea = 0x46;
    *(uint8_t*)0x7fff001fefe9 = 0x1d;
    *(uint64_t*)0x7fff001fefe8 = v6068;

    // 0x1804080d6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x80;
    *(uint64_t*)0x7fff001fee38 = 0x1804080db;

    // 0x1804080e3: call qword ptr [rax + 0x38]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x80;
    *(uint64_t*)0x7fff001feff8 = 0x1804080e6;

    // 0x195c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

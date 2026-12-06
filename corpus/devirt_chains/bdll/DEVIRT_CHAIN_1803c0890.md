# Devirtualized pseudocode — chain bdll_1803c0890

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c0890` |
| seed | `0xacbcad56ba9a953b` |
| insns_emulated | `1056` |
| expected_insns | `964` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 1028 |
| stmts after lifting | 1980 |
| constant-only writes before fold | 1295 |
| constant-only writes after fold  | 1295 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 632 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xfdfd3d7b9d3a9952
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2857 - v2861)
    t2 = (v2976 - v2861)
    t3 = (v4329 - v4331)
    t4 = (v4331 - v4327)
    t5 = (v4369 - v4362)
    t6 = (v4387 + v4379)
    t7 = (v4401 + v4377)
    t8 = (v4944 ^ v4940)
    t9 = (v4946 * v4940)
   t10 = (v4957 >> 0x3c)
   t11 = (v4966 >> 0x20)
   t12 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
   t13 = (v4984 ^ v4982)
   t14 = (v4986 * v4982)
   t15 = (v4997 >> 0x3c)
   t16 = (v5006 >> 0x20)
   t17 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
   t18 = (v4975 ^ v4953)
   t19 = (v5022 * v4940)
   t20 = (v5015 ^ v4993)
   t21 = (v5033 * v4982)
   t22 = (v5040 ^ v5029)
   t23 = (v5051 ^ v5044)
   t24 = (v5062 ^ v5060)
   t25 = (v5064 * v5060)
   t26 = (v5075 >> 0x3c)
   t27 = (v5084 >> 0x20)
   t28 = (v5086 >> (zext<64>(extract<7:0>(v5077)) & 0x3f))
   t29 = (v5093 ^ v5071)
   t30 = (v5100 * v5060)
   t31 = (v5107 ^ v5029)
   t32 = (v5118 ^ v5111)
   t33 = (v5120 | v5053)
   t34 = concat(extract<63:8>(v5202), ((v5207 == 1) ? 0x1 : 0x0))
   t35 = (v5213 ^ v5211)
   t36 = (v5217 * v5211)
   t37 = (v5228 >> 0x3c)
   t38 = (v5237 >> 0x20)
   t39 = (v5239 >> (zext<64>(extract<7:0>(v5230)) & 0x3f))
   t40 = (v5246 ^ v5224)
   t41 = (v5253 * v5211)
   t42 = (v5260 ^ v5029)
   t43 = concat(0x0, ((v5288 == 1) ? 0x1 : 0x0))
   t44 = (v5318 ^ v5316)
   t45 = (v5320 * v5316)
   t46 = (v5331 >> 0x3c)
   t47 = (v5340 >> 0x20)
   t48 = (v5342 >> (zext<64>(extract<7:0>(v5333)) & 0x3f))
   t49 = (v5349 ^ v5327)
   t50 = (v5356 * v5316)
   t51 = (v5363 ^ v5029)
   t52 = (v5390 + v5382)
   t53 = concat(extract<63:8>(v6517), 0x1)
   t54 = concat(extract<63:8>(v6517), 0x9b)
   t55 = (v6662 - v6664)
   t56 = (v6713 - v6715)
   t57 = (v6717 + v6733)
   t58 = (v6973 - v6975)
   t59 = (v7774 * v7772)
   t60 = (v7780 >> 0x20)
   t61 = (v7789 >> 0x3c)
   t62 = (v7782 >> (zext<64>(extract<7:0>(v7791)) & 0x3f))
   t63 = (v7798 ^ v7776)
   t64 = (v7805 * v7772)
   t65 = (v7812 ^ v7770)
   t66 = (v7823 * v7816)
   t67 = (v7829 ^ v7825)
   t68 = (v7816 * v7846)
   t69 = (v7852 ^ v7848)
   t70 = (v7871 * v7768)
   t71 = extract<127:64>((zext<?>(v7871) * 0x6e0005d2))
   t72 = extract<63:0>(bvudiv(concat(v7874, v7873), 0x0))
   t73 = extract<63:0>(bvurem(concat(v7874, v7873), 0x0))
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
  t165 = extract<63:56>(v2831)
  t166 = extract<55:48>(v2831)
  t167 = extract<47:40>(v2831)
  t168 = extract<39:32>(v2831)
  t169 = extract<31:24>(v2831)
  t170 = extract<23:16>(v2831)
  t171 = extract<15:8>(v2831)
  t172 = extract<63:56>(v2844)
  t173 = extract<55:48>(v2844)
  t174 = extract<47:40>(v2844)
  t175 = extract<39:32>(v2844)
  t176 = extract<31:24>(v2844)
  t177 = extract<23:16>(v2844)
  t178 = extract<15:8>(v2844)
  t179 = extract<63:56>(v2978)
  t180 = extract<55:48>(v2978)
  t181 = extract<47:40>(v2978)
  t182 = extract<39:32>(v2978)
  t183 = extract<31:24>(v2978)
  t184 = extract<23:16>(v2978)
  t185 = extract<15:8>(v2978)
  t186 = extract<63:56>(v2991)
  t187 = extract<55:48>(v2991)
  t188 = extract<47:40>(v2991)
  t189 = extract<39:32>(v2991)
  t190 = extract<31:24>(v2991)
  t191 = extract<23:16>(v2991)
  t192 = extract<15:8>(v2991)
  t193 = extract<63:56>(v3017)
  t194 = extract<55:48>(v3017)
  t195 = extract<47:40>(v3017)
  t196 = extract<39:32>(v3017)
  t197 = extract<31:24>(v3017)
  t198 = extract<23:16>(v3017)
  t199 = extract<15:8>(v3017)
  t200 = extract<63:56>(v3043)
  t201 = extract<55:48>(v3043)
  t202 = extract<47:40>(v3043)
  t203 = extract<39:32>(v3043)
  t204 = extract<31:24>(v3043)
  t205 = extract<23:16>(v3043)
  t206 = extract<15:8>(v3043)
  t207 = (v5273 - v5280)
  t208 = extract<63:56>(v6694)
  t209 = extract<55:48>(v6694)
  t210 = extract<47:40>(v6694)
  t211 = extract<39:32>(v6694)
  t212 = extract<31:24>(v6694)
  t213 = extract<23:16>(v6694)
  t214 = extract<15:8>(v6694)
  t215 = extract<63:56>(v7696)
  t216 = extract<55:48>(v7696)
  t217 = extract<47:40>(v7696)
  t218 = extract<39:32>(v7696)
  t219 = extract<31:24>(v7696)
  t220 = extract<23:16>(v7696)
  t221 = extract<15:8>(v7696)
  t222 = extract<63:56>(v7654)
  t223 = extract<55:48>(v7654)
  t224 = extract<47:40>(v7654)
  t225 = extract<39:32>(v7654)
  t226 = extract<31:24>(v7654)
  t227 = extract<23:16>(v7654)
  t228 = extract<15:8>(v7654)
  t229 = extract<63:56>(v7688)
  t230 = extract<55:48>(v7688)
  t231 = extract<47:40>(v7688)
  t232 = extract<39:32>(v7688)
  t233 = extract<31:24>(v7688)
  t234 = extract<23:16>(v7688)
  t235 = extract<15:8>(v7688)
  t236 = (v7682 & v7831)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c1caf8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813c78c1: mov rbp, rsp
    rbp = v2770;

    // 0x1813c78cb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1813c78d3: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1813c78df: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1813c78e8: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1813c78f4: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1813c7903: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x1813c790b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1813c791a: sub r8, rdi
    r8 = t1;

    // 0x1813c7954: mov r14, rdx
    r14 = v2921;

    // 0x1813c7978: imul r8, rax
    r8 = v2863;

    // 0x1813c797c: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1813c7984: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1813c7990: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1813c79ae: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1813c79bd: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1813c79c9: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1813c79e3: mov rdx, r11
    rdx = v3056;

    // 0x1813c79f0: mov r9, r11
    r9 = v3056;

    // 0x1813c7a05: or rax, r8
    rax = v3071;

    // 0x1813c7a08: mov rbx, rdi
    rbx = v2861;

    // 0x1813c7a12: add rbx, rax
    rbx = v3112;

    // 0x1813c7a2c: mov r14, r11
    r14 = v3056;

    // 0x1813c7a47: or rax, r14
    rax = v3165;

    // 0x1813c7a6d: add r15, rax
    r15 = v3261;

    // 0x1813c7aa7: add r8, r9
    r8 = v3337;

    // 0x1813c7aaa: lea r9, [rbx + r15]
    r9 = v3133;

    // 0x1813c7aae: sub r8, r15
    r8 = v3352;

    // 0x1813c7aef: sub rcx, rdx
    rcx = v3419;

    // 0x1813c7aff: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2818;

    // 0x1813c7b06: add rax, rdx
    rax = v3447;

    // 0x1813c7b1a: add rcx, r11
    rcx = v3465;

    // 0x1813c7b63: sub rcx, rdx
    rcx = v3549;

    // 0x1813c7b73: add rdx, rax
    rdx = v3502;

    // 0x1813c7b87: add rax, r8
    rax = v3585;

    // 0x1813c7b8a: mov r15, rdi
    r15 = v2861;

    // 0x1813c7b8d: sub rsi, rdi
    rsi = t2;

    // 0x1813c7b90: mov r12, qword ptr [rbp - 0x20]
    r12 = v2959;

    // 0x1813c7b94: imul rsi, r12
    rsi = v3607;

    // 0x1813c7bac: mov rcx, r15
    rcx = v3641;

    // 0x1813c7bbf: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2921;

    // 0x1813c7bc7: add rsi, rax
    rsi = v3634;

    // 0x1813c7bfb: sub rax, rcx
    rax = v3723;

    // 0x1813c7c0e: add rsi, rcx
    rsi = v3749;

    // 0x1813c7c15: add rsi, rdx
    rsi = v3757;

    // 0x1813c7c35: mov r9, rcx
    r9 = v3779;

    // 0x1813c7c77: mov rax, rcx
    rax = v3818;

    // 0x1813c7c7e: mov rcx, rdx
    rcx = v3856;

    // 0x1813c7c81: sub rcx, rax
    rcx = v3881;

    // 0x1813c7c9c: add rax, rdx
    rax = v3897;

    // 0x1813c7c9f: add rax, rcx
    rax = v3916;

    // 0x1813c7cde: add rsi, rax
    rsi = v3947;

    // 0x1813c7d12: sub rax, rcx
    rax = v4033;

    // 0x1813c7d25: mov r9, rbx
    r9 = v3445;

    // 0x1813c7d28: add rsi, rcx
    rsi = v4059;

    // 0x1813c7d2f: add rsi, rdx
    rsi = v4069;

    // 0x1813c7d3f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3030;

    // 0x1813c7d43: mov rax, rbx
    rax = v4098;

    // 0x1813c7d49: mov rdx, rcx
    rdx = v4091;

    // 0x1813c7d7b: sub rax, r8
    rax = v4157;

    // 0x1813c7db7: mov rax, r11
    rax = v4202;

    // 0x1813c7dba: sub rax, r8
    rax = v4236;

    // 0x1813c7dbd: sub rax, rcx
    rax = v4238;

    // 0x1813c7dd4: add r8, r11
    r8 = v4256;

    // 0x1813c7dd7: add r8, rcx
    r8 = v4275;

    // 0x1813c7de5: add r8, rax
    r8 = v4283;

    // 0x1813c7df6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3043;

    // 0x1813c7dfa: mov rax, rcx
    rax = v4327;

    // 0x1813c7e04: sub rax, rdx
    rax = t3;

    // 0x1813c7e07: mov rsi, r12
    rsi = v3615;

    // 0x1813c7e0a: imul rax, r12
    rax = v4333;

    // 0x1813c7e0e: mov rax, qword ptr [rax + rdx]
    rax = v3597;

    // 0x1813c7e26: sub rdx, rcx
    rdx = t4;

    // 0x1813c7e29: mov r8, rcx
    r8 = v4327;

    // 0x1813c7e2c: sub rdx, rax
    rdx = t5;

    // 0x1813c7e39: add r12, rdx
    r12 = t6;

    // 0x1813c7e40: add r12, rax
    r12 = v4362;

    // 0x1813c7e74: sub rax, rcx
    rax = v4449;

    // 0x1813c7e84: add r12, r8
    r12 = t7;

    // 0x1813c7e87: add r12, rcx
    r12 = v4475;

    // 0x1813c7e8e: add r12, rdx
    r12 = v4483;

    // 0x1813c7eae: imul rax, rsi
    rax = v4522;

    // 0x1813c7ebc: mov r13, rbx
    r13 = v4098;

    // 0x1813c7ebf: mov rdi, rbx
    rdi = v4098;

    // 0x1813c7ec2: xor rdi, rdx
    rdi = v4534;

    // 0x1813c7ec9: mov rcx, rdi
    rcx = v4547;

    // 0x1813c7ed0: mov rsi, rdi
    rsi = v4547;

    // 0x1813c7ef5: mov rdi, rbx
    rdi = v4098;

    // 0x1813c7ef8: xor rdi, rdx
    rdi = v4614;

    // 0x1813c7eff: mov rcx, rdi
    rcx = v4625;

    // 0x1813c7f06: mov rax, rdi
    rax = v4625;

    // 0x1813c7f24: mov r8, rbx
    r8 = v4098;

    // 0x1813c7f27: xor r8, rdi
    r8 = v4672;

    // 0x1813c7f2e: mov rcx, r8
    rcx = v4683;

    // 0x1813c7f35: mov r9, r8
    r9 = v4683;

    // 0x1813c7f74: mov rdi, r13
    rdi = v4536;

    // 0x1813c7f77: xor rdi, rax
    rdi = v4759;

    // 0x1813c7f7e: mov rcx, rdi
    rcx = v4770;

    // 0x1813c7f85: mov r9, rdi
    r9 = v4770;

    // 0x1813c7fb8: mov rdi, r13
    rdi = v4536;

    // 0x1813c7fbb: xor rdi, rax
    rdi = v4838;

    // 0x1813c7fc2: mov rcx, rdi
    rcx = v4849;

    // 0x1813c7fc9: mov r9, rdi
    r9 = v4849;

    // 0x1813c8009: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2978;

    // 0x1813c800d: mov r8, rdx
    r8 = v4942;

    // 0x1813c8010: xor r8, rax
    r8 = t8;

    // 0x1813c8013: imul r8, rax
    r8 = t9;

    // 0x1813c8017: mov rcx, r8
    rcx = v4953;

    // 0x1813c801a: shr rcx, 0x3c
    rcx = t10;

    // 0x1813c801e: mov rsi, r8
    rsi = v4953;

    // 0x1813c8021: shr rsi, 0x20
    rsi = t11;

    // 0x1813c8025: shr rsi, cl
    rsi = t12;

    // 0x1813c8032: mov r9, rdx
    r9 = v4942;

    // 0x1813c8035: xor r9, rdi
    r9 = t13;

    // 0x1813c8038: imul r9, rdi
    r9 = t14;

    // 0x1813c803c: mov rcx, r9
    rcx = v4993;

    // 0x1813c803f: shr rcx, 0x3c
    rcx = t15;

    // 0x1813c8043: mov r11, r9
    r11 = v4993;

    // 0x1813c8046: shr r11, 0x20
    r11 = t16;

    // 0x1813c804a: shr r11, cl
    r11 = t17;

    // 0x1813c804d: xor rsi, r8
    rsi = t18;

    // 0x1813c8050: imul rsi, rax
    rsi = t19;

    // 0x1813c8054: xor r11, r9
    r11 = t20;

    // 0x1813c8057: imul r11, rdi
    r11 = t21;

    // 0x1813c805b: xor r11, rsi
    r11 = t22;

    // 0x1813c8068: xor r9, r11
    r9 = t23;

    // 0x1813c8075: mov rdi, rdx
    rdi = v4942;

    // 0x1813c8078: xor rdi, rax
    rdi = t24;

    // 0x1813c807b: imul rdi, rax
    rdi = t25;

    // 0x1813c807f: mov rcx, rdi
    rcx = v5071;

    // 0x1813c8082: shr rcx, 0x3c
    rcx = t26;

    // 0x1813c8086: mov r8, rdi
    r8 = v5071;

    // 0x1813c8089: shr r8, 0x20
    r8 = t27;

    // 0x1813c808d: shr r8, cl
    r8 = t28;

    // 0x1813c8090: xor r8, rdi
    r8 = t29;

    // 0x1813c8093: imul r8, rax
    r8 = t30;

    // 0x1813c8097: xor r8, rsi
    r8 = t31;

    // 0x1813c80a4: xor rax, r8
    rax = t32;

    // 0x1813c80c1: mov r15, r10
    r15 = v2859;

    // 0x1813c80c4: mov r10, qword ptr [rbp - 0x10]
    r10 = v2921;

    // 0x1813c80d9: sub r8, rbx
    r8 = v5188;

    // 0x1813c80e0: or rax, r9
    rax = t33;

    // 0x1813c80e3: sete al
    rax = t34;

    // 0x1813c80f0: mov r9, rdx
    r9 = v4942;

    // 0x1813c80f3: mov r14, rdx
    r14 = v4942;

    // 0x1813c80f6: xor r9, rdi
    r9 = t35;

    // 0x1813c80f9: imul r9, rdi
    r9 = t36;

    // 0x1813c80fd: mov rcx, r9
    rcx = v5224;

    // 0x1813c8100: shr rcx, 0x3c
    rcx = t37;

    // 0x1813c8104: mov r11, r9
    r11 = v5224;

    // 0x1813c8107: shr r11, 0x20
    r11 = t38;

    // 0x1813c810b: shr r11, cl
    r11 = t39;

    // 0x1813c810e: xor r11, r9
    r11 = t40;

    // 0x1813c8111: imul r11, rdi
    r11 = t41;

    // 0x1813c8115: mov rdi, r10
    rdi = v5168;

    // 0x1813c811b: xor r11, rsi
    r11 = t42;

    // 0x1813c8130: sete cl
    rcx = t43;

    // 0x1813c8139: mov rdx, rcx
    rdx = v5296;

    // 0x1813c814a: mov rdi, r14
    rdi = v5215;

    // 0x1813c814d: xor rdi, rax
    rdi = t44;

    // 0x1813c8150: imul rdi, rax
    rdi = t45;

    // 0x1813c8154: mov rcx, rdi
    rcx = v5327;

    // 0x1813c8157: shr rcx, 0x3c
    rcx = t46;

    // 0x1813c815b: mov r9, rdi
    r9 = v5327;

    // 0x1813c815e: shr r9, 0x20
    r9 = t47;

    // 0x1813c8162: shr r9, cl
    r9 = t48;

    // 0x1813c8165: xor r9, rdi
    r9 = t49;

    // 0x1813c8168: imul r9, rax
    r9 = t50;

    // 0x1813c816c: xor r9, rsi
    r9 = t51;

    // 0x1813c816f: add r8, rbx
    r8 = v5147;

    // 0x1813c8172: sub r9, r8
    r9 = v5367;

    // 0x1813c817f: add r10, r9
    r10 = t52;

    // 0x1813c8186: add r10, r8
    r10 = v5374;

    // 0x1813c8193: mov rdi, r13
    rdi = v4536;

    // 0x1813c8196: xor rdi, rsi
    rdi = v5412;

    // 0x1813c819d: mov rcx, rdi
    rcx = v5423;

    // 0x1813c81a4: mov rdx, rdi
    rdx = v5423;

    // 0x1813c81b8: mov r9, r13
    r9 = v4536;

    // 0x1813c81bb: xor r9, r8
    r9 = v5452;

    // 0x1813c81c2: mov rcx, r9
    rcx = v5463;

    // 0x1813c81c9: mov rax, r9
    rax = v5463;

    // 0x1813c81d0: shr rax, cl
    rax = v5478;

    // 0x1813c81fb: mov rdi, r13
    rdi = v4536;

    // 0x1813c81fe: xor rdi, rdx
    rdi = v5530;

    // 0x1813c8205: mov rcx, rdi
    rcx = v5541;

    // 0x1813c820c: mov r8, rdi
    r8 = v5541;

    // 0x1813c8234: mov r9, qword ptr [rbp - 0x18]
    r9 = v2902;

    // 0x1813c8245: sub r11, r10
    r11 = v5619;

    // 0x1813c8263: mov rdi, r13
    rdi = v4536;

    // 0x1813c8266: xor rdi, rsi
    rdi = v5655;

    // 0x1813c826d: mov rcx, rdi
    rcx = v5666;

    // 0x1813c8274: mov r8, rdi
    r8 = v5666;

    // 0x1813c82a6: mov rbx, rsi
    rbx = v5736;

    // 0x1813c82b7: mov rsi, r13
    rsi = v4536;

    // 0x1813c82ba: xor rsi, rdx
    rsi = v5756;

    // 0x1813c82c1: mov rcx, rsi
    rcx = v5767;

    // 0x1813c82c8: mov rdi, rsi
    rdi = v5767;

    // 0x1813c82e0: mov rax, rdi
    rax = v5807;

    // 0x1813c82e3: sub rax, r10
    rax = v5825;

    // 0x1813c82e6: sub rax, r11
    rax = v5827;

    // 0x1813c8300: mov rdx, r13
    rdx = v4536;

    // 0x1813c8303: xor rdx, rax
    rdx = v5853;

    // 0x1813c830a: mov rcx, rdx
    rcx = v5864;

    // 0x1813c8311: mov rsi, rdx
    rsi = v5864;

    // 0x1813c8328: mov r8, r13
    r8 = v4536;

    // 0x1813c832b: xor r8, rdi
    r8 = v5900;

    // 0x1813c8332: mov rcx, r8
    rcx = v5911;

    // 0x1813c8339: mov rdx, r8
    rdx = v5911;

    // 0x1813c835b: mov rdi, r13
    rdi = v4536;

    // 0x1813c835e: xor rdi, rax
    rdi = v5962;

    // 0x1813c8365: mov rcx, rdi
    rcx = v5973;

    // 0x1813c836c: mov r8, rdi
    r8 = v5973;

    // 0x1813c83a1: mov r15, qword ptr [rbp - 0x88]
    r15 = v3319;

    // 0x1813c83af: add rdi, r10
    rdi = v5404;

    // 0x1813c83bc: sub r8, rdi
    r8 = v6063;

    // 0x1813c83dd: mov r15, r13
    r15 = v4536;

    // 0x1813c83e0: xor r15, rax
    r15 = v6106;

    // 0x1813c83e7: mov rcx, r15
    rcx = v6117;

    // 0x1813c83ee: mov rdx, r15
    rdx = v6117;

    // 0x1813c842a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4584;

    // 0x1813c8445: mov rbx, r13
    rbx = v4536;

    // 0x1813c8448: xor rbx, r12
    rbx = v6202;

    // 0x1813c844f: mov rcx, rbx
    rcx = v6213;

    // 0x1813c8456: mov r13, rbx
    r13 = v6213;

    // 0x1813c846a: mov rcx, r13
    rcx = v6253;

    // 0x1813c846d: sub rcx, r10
    rcx = v6260;

    // 0x1813c8470: sub rcx, r11
    rcx = v6262;

    // 0x1813c8473: sub rcx, r9
    rcx = v6270;

    // 0x1813c8476: sub rcx, r8
    rcx = v6278;

    // 0x1813c8486: add rdi, qword ptr [rbp - 0x60]
    rdi = v2792;

    // 0x1813c848a: add rdi, r8
    rdi = v6304;

    // 0x1813c849e: mov r12, r15
    r12 = v6195;

    // 0x1813c84a1: add r10, rsi
    r10 = v6322;

    // 0x1813c84a8: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2805;

    // 0x1813c84af: sub rdi, rdx
    rdi = v6355;

    // 0x1813c84b2: mov r15, qword ptr [rbp - 0x28]
    r15 = v5129;

    // 0x1813c84b6: mov rsi, r15
    rsi = v6365;

    // 0x1813c84bd: mov r8, qword ptr [rbp - 0x48]
    r8 = v2978;

    // 0x1813c84c1: sub r8, rdx
    r8 = v6373;

    // 0x1813c84c4: sub r8, rsi
    r8 = v6375;

    // 0x1813c84c7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5170;

    // 0x1813c84cf: add r8, rsi
    r8 = v6369;

    // 0x1813c84d2: add rdx, r8
    rdx = v6397;

    // 0x1813c84d5: sub rdi, r8
    rdi = v6357;

    // 0x1813c84d8: mov rsi, rdi
    rsi = v6413;

    // 0x1813c84db: mov r9, qword ptr [rbp - 0x10]
    r9 = v5296;

    // 0x1813c84e3: add rdx, rsi
    rdx = v6425;

    // 0x1813c84e6: add r8, rsi
    r8 = v6425;

    // 0x1813c84e9: sub rdi, rsi
    rdi = v6413;

    // 0x1813c84ef: mov rsi, r8
    rsi = v6453;

    // 0x1813c84f2: mov r11, qword ptr [rbp - 0x40]
    r11 = v5629;

    // 0x1813c84fa: add rdx, rsi
    rdx = v6465;

    // 0x1813c84fd: sub rdi, rsi
    rdi = v6445;

    // 0x1813c8500: sub r8, rsi
    r8 = v6453;

    // 0x1813c8503: mov rsi, rdi
    rsi = v6477;

    // 0x1813c8506: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5736;

    // 0x1813c850e: add rdx, rsi
    rdx = v6497;

    // 0x1813c8511: sub r8, rsi
    r8 = v6485;

    // 0x1813c8514: sub rdi, rsi
    rdi = v6477;

    // 0x1813c8517: mov r14, qword ptr [rbp - 0x68]
    r14 = v6073;

    // 0x1813c851f: add rdx, r8
    rdx = v6527;

    // 0x1813c8522: mov rsi, rdi
    rsi = v6517;

    // 0x1813c8525: sub rsi, r8
    rsi = v6539;

    // 0x1813c8528: mov r8, r12
    r8 = v6334;

    // 0x1813c852f: add rsi, rdx
    rsi = v6531;

    // 0x1813c8532: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x1813c853f: mov dil, byte ptr [rbp - 2]
    rdi = t53;

    // 0x1813c8546: or dil, dl
    rdi = t54;

    // 0x1813c856d: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2831;

    // 0x1813c8574: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3017;

    // 0x1813c857b: sub rsi, rdi
    rsi = t55;

    // 0x1813c8584: mov r10, r8
    r10 = v6549;

    // 0x1813c858b: add rdx, rdi
    rdx = v6664;

    // 0x1813c8593: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2844;

    // 0x1813c859a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3779;

    // 0x1813c85a1: sub rdi, rdx
    rdi = t56;

    // 0x1813c85b1: add rdi, rdx
    rdi = t57;

    // 0x1813c85b4: mov rsi, r15
    rsi = v6365;

    // 0x1813c85bb: sub rax, rsi
    rax = v6725;

    // 0x1813c85c5: add rax, rsi
    rax = v6745;

    // 0x1813c85c8: sub rdi, rax
    rdi = v6735;

    // 0x1813c85cb: mov rdx, rdi
    rdx = v6777;

    // 0x1813c85ce: mov rsi, rdi
    rsi = v6777;

    // 0x1813c85d5: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3818;

    // 0x1813c85dc: sub rdi, rax
    rdi = v6793;

    // 0x1813c85df: sub rdi, rdx
    rdi = v6795;

    // 0x1813c85e6: mov r8, rdi
    r8 = v6811;

    // 0x1813c85e9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3856;

    // 0x1813c85f0: sub rdi, rax
    rdi = v6817;

    // 0x1813c85f3: sub rdi, rdx
    rdi = v6819;

    // 0x1813c85f6: add rdx, r8
    rdx = v6815;

    // 0x1813c85f9: sub rdi, r8
    rdi = v6827;

    // 0x1813c85fc: add rax, qword ptr [rbp - 0xa8]
    rax = v3897;

    // 0x1813c8603: sub rsi, rdx
    rsi = v6787;

    // 0x1813c8606: add rax, rdx
    rax = v6851;

    // 0x1813c8609: mov rdx, rsi
    rdx = v6859;

    // 0x1813c8610: sub rdi, rdx
    rdi = v6843;

    // 0x1813c8613: sub rsi, rdx
    rsi = v6859;

    // 0x1813c8616: add rax, rdx
    rax = v6867;

    // 0x1813c861d: sub rsi, rdi
    rsi = v6889;

    // 0x1813c8620: add rax, rdi
    rax = v6897;

    // 0x1813c8627: mov r9, r10
    r9 = v6688;

    // 0x1813c862a: add rax, rsi
    rax = v6917;

    // 0x1813c8635: mov rdx, rbx
    rdx = v6391;

    // 0x1813c8638: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5129;

    // 0x1813c863c: or rdx, rdi
    rdx = v6952;

    // 0x1813c865b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2991;

    // 0x1813c8662: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4347;

    // 0x1813c8669: sub r8, r11
    r8 = t58;

    // 0x1813c8670: mov r10, qword ptr [rbp - 0x100]
    r10 = v3004;

    // 0x1813c867a: sub r10, rdi
    r10 = v6991;

    // 0x1813c8681: add r10, rdi
    r10 = v6985;

    // 0x1813c8684: add r11, r10
    r11 = v6975;

    // 0x1813c8687: sub r8, r10
    r8 = v6977;

    // 0x1813c868a: mov rdi, r8
    rdi = v7027;

    // 0x1813c868d: mov r12, qword ptr [rbp - 0x10]
    r12 = v5296;

    // 0x1813c8695: add r11, rdi
    r11 = v7019;

    // 0x1813c8698: add r10, rdi
    r10 = v7039;

    // 0x1813c869b: sub r8, rdi
    r8 = v7027;

    // 0x1813c86a1: mov rdi, r10
    rdi = v7067;

    // 0x1813c86a4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5629;

    // 0x1813c86ac: add r11, rdi
    r11 = v7043;

    // 0x1813c86af: sub r8, rdi
    r8 = v7059;

    // 0x1813c86b2: sub r10, rdi
    r10 = v7067;

    // 0x1813c86b5: mov rdi, r8
    rdi = v7091;

    // 0x1813c86b8: mov r15, qword ptr [rbp - 0x18]
    r15 = v5736;

    // 0x1813c86c0: add r11, rdi
    r11 = v7083;

    // 0x1813c86c3: sub r10, rdi
    r10 = v7099;

    // 0x1813c86c6: sub r8, rdi
    r8 = v7091;

    // 0x1813c86c9: mov rbx, r14
    rbx = v6525;

    // 0x1813c86d0: add r11, r10
    r11 = v7115;

    // 0x1813c86d3: sub r8, r10
    r8 = v7131;

    // 0x1813c86da: add r8, r11
    r8 = v7145;

    // 0x1813c86dd: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x1813c86fd: or rdx, r12
    rdx = v7037;

    // 0x1813c8700: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4125;

    // 0x1813c870b: sub rdi, rdx
    rdi = v7195;

    // 0x1813c871f: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4202;

    // 0x1813c8726: sub r11, rdx
    r11 = v7238;

    // 0x1813c8729: add rdx, r8
    rdx = v7234;

    // 0x1813c872c: sub r11, r8
    r11 = v7240;

    // 0x1813c872f: mov rdi, r10
    rdi = v7210;

    // 0x1813c8732: sub rdi, rdx
    rdi = v7264;

    // 0x1813c8735: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4256;

    // 0x1813c873c: add r8, rdx
    r8 = v7274;

    // 0x1813c873f: mov rdx, rdi
    rdx = v7266;

    // 0x1813c8746: sub r11, rdx
    r11 = v7256;

    // 0x1813c8749: sub rdi, rdx
    rdi = v7266;

    // 0x1813c874c: add r8, rdx
    r8 = v7276;

    // 0x1813c8753: sub rdi, r11
    rdi = v7298;

    // 0x1813c8756: add r8, r11
    r8 = v7306;

    // 0x1813c8759: mov r10, r9
    r10 = v6929;

    // 0x1813c8760: add r8, rdi
    r8 = v7326;

    // 0x1813c8763: mov r9, r14
    r9 = v7173;

    // 0x1813c876d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5807;

    // 0x1813c8785: mov r8, rdi
    r8 = v7381;

    // 0x1813c8799: mov r14, r10
    r14 = v7334;

    // 0x1813c879c: add rdi, rdx
    rdi = v7393;

    // 0x1813c87a6: mov r13, r9
    r13 = v7348;

    // 0x1813c87b3: add rdx, rsi
    rdx = v7428;

    // 0x1813c87bb: sub rsi, rdx
    rsi = v6969;

    // 0x1813c87c8: add rdi, rsi
    rdi = v7450;

    // 0x1813c87cf: sub rsi, rdi
    rsi = v7442;

    // 0x1813c87dc: add r8, rsi
    r8 = v7472;

    // 0x1813c87e3: sub rsi, r8
    rsi = v7464;

    // 0x1813c87f0: add r9, rsi
    r9 = v7494;

    // 0x1813c87f7: sub rsi, r9
    rsi = v7486;

    // 0x1813c8804: add r10, rsi
    r10 = v7516;

    // 0x1813c880b: sub rsi, r10
    rsi = v7508;

    // 0x1813c8818: add r11, rsi
    r11 = v7538;

    // 0x1813c881f: add rax, qword ptr [rbp - 0x50]
    rax = v2818;

    // 0x1813c8823: add rax, rdx
    rax = v7552;

    // 0x1813c8826: add rax, rdi
    rax = v7560;

    // 0x1813c8829: add rax, r8
    rax = v7568;

    // 0x1813c882c: add rax, r9
    rax = v7576;

    // 0x1813c882f: add rax, r10
    rax = v7584;

    // 0x1813c8832: add rax, r11
    rax = v7592;

    // 0x1813c8846: mov r12, r13
    r12 = v7426;

    // 0x1813c8850: pop rbp
    rbp = v2057;

    // 0x180390ca6: mov rsp, r12
    rsp = v7626;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6555;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6694;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6931;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7165;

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
    rax = v7340;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7670;

    // 0x18014a178: mov rax, rcx
    rax = v7668;

    // 0x18014a185: mov rsi, rcx
    rsi = v7668;

    // 0x18014a188: imul rsi, r11
    rsi = t59;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7776;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t60;

    // 0x18014a193: mov rcx, rsi
    rcx = v7776;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t61;

    // 0x18014a19a: shr rdx, cl
    rdx = t62;

    // 0x18014a19d: xor rdx, rsi
    rdx = t63;

    // 0x18014a1a0: imul rdx, r11
    rdx = t64;

    // 0x18014a1a4: xor rdx, rax
    rdx = t65;

    // 0x18014a1b1: imul rax, rdx
    rax = t66;

    // 0x18014a1bf: xor rcx, rax
    rcx = t67;

    // 0x18014a1d1: imul rdx, rax
    rdx = t68;

    // 0x18014a1df: xor rsi, rdx
    rsi = t69;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7831;

    // 0x18014a1ea: mov rax, r11
    rax = v7861;

    // 0x18014a1ed: mul r10
    rax = t70;
    rdx = t71;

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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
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

    // 0x1803c08a7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c1cb09: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c1cb1a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813c78c0: push rbp
    *(uint8_t*)0x7fff001fee37 = t151;
    *(uint8_t*)0x7fff001fee36 = t152;
    *(uint8_t*)0x7fff001fee35 = t153;
    *(uint8_t*)0x7fff001fee34 = t154;
    *(uint8_t*)0x7fff001fee33 = t155;
    *(uint8_t*)0x7fff001fee32 = t156;
    *(uint8_t*)0x7fff001fee31 = t157;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813c78cf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x6e;
    *(uint8_t*)0x7fff001fedd6 = 0xe4;
    *(uint8_t*)0x7fff001fedd5 = 0x8a;
    *(uint8_t*)0x7fff001fedd4 = 0x13;
    *(uint8_t*)0x7fff001fedd3 = 0xf7;
    *(uint8_t*)0x7fff001fedd2 = 0x39;
    *(uint8_t*)0x7fff001fedd1 = 0x6e;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1813c78d8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t158;
    *(uint8_t*)0x7fff001fed5e = t159;
    *(uint8_t*)0x7fff001fed5d = t160;
    *(uint8_t*)0x7fff001fed5c = t161;
    *(uint8_t*)0x7fff001fed5b = t162;
    *(uint8_t*)0x7fff001fed5a = t163;
    *(uint8_t*)0x7fff001fed59 = t164;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x1813c78e4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x7f;
    *(uint8_t*)0x7fff001fede2 = 0xff;
    *(uint8_t*)0x7fff001fede1 = 0xb6;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1813c78ed: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t165;
    *(uint8_t*)0x7fff001fed4e = t166;
    *(uint8_t*)0x7fff001fed4d = t167;
    *(uint8_t*)0x7fff001fed4c = t168;
    *(uint8_t*)0x7fff001fed4b = t169;
    *(uint8_t*)0x7fff001fed4a = t170;
    *(uint8_t*)0x7fff001fed49 = t171;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x1813c78fc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t172;
    *(uint8_t*)0x7fff001fed46 = t173;
    *(uint8_t*)0x7fff001fed45 = t174;
    *(uint8_t*)0x7fff001fed44 = t175;
    *(uint8_t*)0x7fff001fed43 = t176;
    *(uint8_t*)0x7fff001fed42 = t177;
    *(uint8_t*)0x7fff001fed41 = t178;
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x1813c7927: cmp r10, rax
    *(bytes<0>*)<sym> = 0xae4f9fccf5eeceeb;

    // 0x1813c792a: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1813c793b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xae4f9fccf5eeceec;

    // 0x1813c794e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf85d4562acb7d0ee;

    // 0x1813c7957: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2921;

    // 0x1813c7965: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf85d4562acb7d0ed;

    // 0x1813c796b: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1813c7974: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2959;

    // 0x1813c798c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t179;
    *(uint8_t*)0x7fff001fedee = t180;
    *(uint8_t*)0x7fff001feded = t181;
    *(uint8_t*)0x7fff001fedec = t182;
    *(uint8_t*)0x7fff001fedeb = t183;
    *(uint8_t*)0x7fff001fedea = t184;
    *(uint8_t*)0x7fff001fede9 = t185;
    *(uint64_t*)0x7fff001fede8 = v2978;

    // 0x1813c7998: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t186;
    *(uint8_t*)0x7fff001fed3e = t187;
    *(uint8_t*)0x7fff001fed3d = t188;
    *(uint8_t*)0x7fff001fed3c = t189;
    *(uint8_t*)0x7fff001fed3b = t190;
    *(uint8_t*)0x7fff001fed3a = t191;
    *(uint8_t*)0x7fff001fed39 = t192;
    *(uint64_t*)0x7fff001fed38 = v2991;

    // 0x1813c79a7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v3004;

    // 0x1813c79b6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t193;
    *(uint8_t*)0x7fff001fed56 = t194;
    *(uint8_t*)0x7fff001fed55 = t195;
    *(uint8_t*)0x7fff001fed54 = t196;
    *(uint8_t*)0x7fff001fed53 = t197;
    *(uint8_t*)0x7fff001fed52 = t198;
    *(uint8_t*)0x7fff001fed51 = t199;
    *(uint64_t*)0x7fff001fed50 = v3017;

    // 0x1813c79c5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3030;

    // 0x1813c79d1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t200;
    *(uint8_t*)0x7fff001fee0e = t201;
    *(uint8_t*)0x7fff001fee0d = t202;
    *(uint8_t*)0x7fff001fee0c = t203;
    *(uint8_t*)0x7fff001fee0b = t204;
    *(uint8_t*)0x7fff001fee0a = t205;
    *(uint8_t*)0x7fff001fee09 = t206;
    *(uint64_t*)0x7fff001fee08 = v3043;

    // 0x1813c79f7: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813c7a1b: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1813c7a39: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1813c7a4e: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813c7a7e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8c39aa4a6d501487;

    // 0x1813c7a81: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1813c7a92: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8c39aa4a6d501488;

    // 0x1813c7a99: cmp r8, rdx
    *(bytes<0>*)<sym> = v3071;

    // 0x1813c7b21: mov qword ptr [r8 + r9], rcx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xc;
    *(uint64_t*)0x18 = v3477;

    // 0x1813c7b98: mov qword ptr [rsi + rdi], rax
    *(uint8_t*)0x7 = 0xb3;
    *(uint8_t*)0x6 = 0xc;
    *(uint8_t*)0x5 = 0x5f;
    *(uint8_t*)0x4 = 0xe3;
    *(uint8_t*)0x3 = 0x75;
    *(uint8_t*)0x2 = 0x83;
    *(uint8_t*)0x1 = 0x5c;
    *(uint64_t*)0x0 = v3597;

    // 0x1813c7c38: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x10;
    *(uint8_t*)0x7fff001feda6 = 0xe2;
    *(uint8_t*)0x7fff001feda5 = 0xe5;
    *(uint8_t*)0x7fff001feda4 = 0xdc;
    *(uint8_t*)0x7fff001feda3 = 0x9d;
    *(uint8_t*)0x7fff001feda2 = 0xcb;
    *(uint8_t*)0x7fff001feda1 = 0xd2;
    *(uint64_t*)0x7fff001feda0 = v3779;

    // 0x1813c7c4c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xa8;
    *(uint8_t*)0x7fff001fed9e = 0xcd;
    *(uint8_t*)0x7fff001fed9d = 0x69;
    *(uint8_t*)0x7fff001fed9c = 0x61;
    *(uint8_t*)0x7fff001fed9b = 0xbf;
    *(uint8_t*)0x7fff001fed9a = 0xdf;
    *(uint8_t*)0x7fff001fed99 = 0xc1;
    *(uint64_t*)0x7fff001fed98 = v3818;

    // 0x1813c7c70: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x4c;
    *(uint8_t*)0x7fff001fed96 = 0xf6;
    *(uint8_t*)0x7fff001fed95 = 0xdf;
    *(uint8_t*)0x7fff001fed94 = 0xed;
    *(uint8_t*)0x7fff001fed93 = 0xf7;
    *(uint8_t*)0x7fff001fed92 = 0x82;
    *(uint8_t*)0x7fff001fed91 = 0x29;
    *(uint64_t*)0x7fff001fed90 = v3856;

    // 0x1813c7c95: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x6e;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x5;
    *(uint64_t*)0x7fff001fed88 = v3897;

    // 0x1813c7cac: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x180320c4f = 0x0;
    *(uint8_t*)0x180320c4e = 0x0;
    *(uint8_t*)0x180320c4d = 0x0;
    *(uint8_t*)0x180320c4c = 0x0;
    *(uint8_t*)0x180320c4b = 0x6e;
    *(uint8_t*)0x180320c4a = 0x0;
    *(uint8_t*)0x180320c49 = 0x5;
    *(uint64_t*)0x180320c48 = v3924;

    // 0x1813c7d4c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x1d;
    *(uint8_t*)0x7fff001fed7e = 0xf6;
    *(uint8_t*)0x7fff001fed7d = 0x32;
    *(uint8_t*)0x7fff001fed7c = 0xc1;
    *(uint8_t*)0x7fff001fed7b = 0xc9;
    *(uint8_t*)0x7fff001fed7a = 0x7f;
    *(uint8_t*)0x7fff001fed79 = 0xc4;
    *(uint64_t*)0x7fff001fed78 = v4091;

    // 0x1813c7d60: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x24;
    *(uint8_t*)0x7fff001fed62 = 0xf0;
    *(uint8_t*)0x7fff001fed61 = 0x4c;
    *(uint64_t*)0x7fff001fed60 = v4125;

    // 0x1813c7da8: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x8c;
    *(uint8_t*)0x7fff001fed6e = 0xf7;
    *(uint8_t*)0x7fff001fed6d = 0x1f;
    *(uint8_t*)0x7fff001fed6c = 0xed;
    *(uint8_t*)0x7fff001fed6b = 0x47;
    *(uint8_t*)0x7fff001fed6a = 0xe5;
    *(uint8_t*)0x7fff001fed69 = 0x18;
    *(uint64_t*)0x7fff001fed68 = v4202;

    // 0x1813c7db3: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2902;

    // 0x1813c7dcd: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0xdb;
    *(uint8_t*)0x7fff001fed72 = 0xf;
    *(uint8_t*)0x7fff001fed71 = 0xb3;
    *(uint64_t*)0x7fff001fed70 = v4256;

    // 0x1813c7dda: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3319;

    // 0x1813c7df2: mov qword ptr [rax + rsi], r8
    *(uint8_t*)0x180320c57 = 0x0;
    *(uint8_t*)0x180320c56 = 0x0;
    *(uint8_t*)0x180320c55 = 0x0;
    *(uint8_t*)0x180320c54 = 0x0;
    *(uint8_t*)0x180320c53 = 0xdb;
    *(uint8_t*)0x180320c52 = 0xf;
    *(uint8_t*)0x180320c51 = 0xb3;
    *(uint64_t*)0x180320c50 = v4306;

    // 0x1813c7e12: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xb3;
    *(uint8_t*)0x7fff001fed86 = 0xc;
    *(uint8_t*)0x7fff001fed85 = 0x5f;
    *(uint8_t*)0x7fff001fed84 = 0xe3;
    *(uint8_t*)0x7fff001fed83 = 0x75;
    *(uint8_t*)0x7fff001fed82 = 0x83;
    *(uint8_t*)0x7fff001fed81 = 0x5c;
    *(uint64_t*)0x7fff001fed80 = v4347;

    // 0x1813c7ee0: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4584;

    // 0x1813c7f63: cmp r9, rax
    *(bytes<0>*)<sym> = 0x97bcb08dd2f5008b;

    // 0x1813c7fa5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5600d141cb27f44c;

    // 0x1813c7fd9: mov dword ptr [rbp - 0x38], r11d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf8 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1813c7ff3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x82687dabc7769731;

    // 0x1813c7ffc: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1813c80ad: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5129;

    // 0x1813c80bb: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x9a;

    // 0x1813c80cb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5170;

    // 0x1813c8128: cmp r11, rax
    *(bytes<0>*)<sym> = t207;

    // 0x1813c813c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5296;

    // 0x1813c8230: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x4d;
    *(uint8_t*)0x7fff001fedb6 = 0xc7;
    *(uint8_t*)0x7fff001fedb5 = 0xc2;
    *(uint8_t*)0x7fff001fedb4 = 0x7b;
    *(uint8_t*)0x7fff001fedb3 = 0xf3;
    *(uint8_t*)0x7fff001fedb2 = 0xf4;
    *(uint8_t*)0x7fff001fedb1 = 0xbd;
    *(uint64_t*)0x7fff001fedb0 = v5166;

    // 0x1813c824b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5629;

    // 0x1813c8295: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2107f72d66dca009;

    // 0x1813c82a9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5736;

    // 0x1813c82dc: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x38;
    *(uint8_t*)0x7fff001fedc6 = 0x4f;
    *(uint8_t*)0x7fff001fedc5 = 0xeb;
    *(uint8_t*)0x7fff001fedc4 = 0xb4;
    *(uint8_t*)0x7fff001fedc3 = 0x1a;
    *(uint8_t*)0x7fff001fedc2 = 0xde;
    *(uint8_t*)0x7fff001fedc1 = 0x26;
    *(uint64_t*)0x7fff001fedc0 = v5807;

    // 0x1813c83c2: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6073;

    // 0x1813c840f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x896552d0c3bf9ddb;

    // 0x1813c84a4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x1f;
    *(uint8_t*)0x7fff001fee06 = 0xc6;
    *(uint8_t*)0x7fff001fee05 = 0xdd;
    *(uint8_t*)0x7fff001fee04 = 0x1d;
    *(uint8_t*)0x7fff001fee03 = 0x98;
    *(uint8_t*)0x7fff001fee02 = 0xf0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v6336;

    // 0x1813c8536: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x1f;
    *(uint8_t*)0x7fff001fee46 = 0xc6;
    *(uint8_t*)0x7fff001fee45 = 0xdd;
    *(uint8_t*)0x7fff001fee44 = 0x1d;
    *(uint8_t*)0x7fff001fee43 = 0x98;
    *(uint8_t*)0x7fff001fee42 = 0xf0;
    *(uint8_t*)0x7fff001fee41 = 0x4;
    *(uint64_t*)0x7fff001fee40 = v6336;

    // 0x1813c853a: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6555;

    // 0x1813c858e: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t208;
    *(uint8_t*)0x7fff001feebe = t209;
    *(uint8_t*)0x7fff001feebd = t210;
    *(uint8_t*)0x7fff001feebc = t211;
    *(uint8_t*)0x7fff001feebb = t212;
    *(uint8_t*)0x7fff001feeba = t213;
    *(uint8_t*)0x7fff001feeb9 = t214;
    *(uint64_t*)0x7fff001feeb8 = v6694;

    // 0x1813c862d: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x6e;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x5;
    *(uint64_t*)0x7fff001feec0 = v6931;

    // 0x1813c86e1: mov qword ptr [r14 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = 0xb3;
    *(uint8_t*)0x7fff001fef0e = 0xc;
    *(uint8_t*)0x7fff001fef0d = 0x5f;
    *(uint8_t*)0x7fff001fef0c = 0xe3;
    *(uint8_t*)0x7fff001fef0b = 0x75;
    *(uint8_t*)0x7fff001fef0a = 0x83;
    *(uint8_t*)0x7fff001fef09 = 0x5c;
    *(uint64_t*)0x7fff001fef08 = v7165;

    // 0x1813c8766: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xdb;
    *(uint8_t*)0x7fff001fefb2 = 0xf;
    *(uint8_t*)0x7fff001fefb1 = 0xb3;
    *(uint64_t*)0x7fff001fefb0 = v7340;

    // 0x1813c879f: mov qword ptr [r9 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x2b;
    *(uint8_t*)0x7fff001fefde = 0xb;
    *(uint8_t*)0x7fff001fefdd = 0xcd;
    *(uint8_t*)0x7fff001fefdc = 0xee;
    *(uint8_t*)0x7fff001fefdb = 0xc;
    *(uint8_t*)0x7fff001fefda = 0x63;
    *(uint8_t*)0x7fff001fefd9 = 0xc2;
    *(uint64_t*)0x7fff001fefd8 = v7407;

    // 0x180390ca9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x180390cae;

    // 0x180390cb6: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc;
    *(uint64_t*)0x7fff001feff8 = 0x180390cbb;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t215;
    *(uint8_t*)0x7fff001feff6 = t216;
    *(uint8_t*)0x7fff001feff5 = t217;
    *(uint8_t*)0x7fff001feff4 = t218;
    *(uint8_t*)0x7fff001feff3 = t219;
    *(uint8_t*)0x7fff001feff2 = t220;
    *(uint8_t*)0x7fff001feff1 = t221;
    *(uint64_t*)0x7fff001feff0 = v7696;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t222;
    *(uint8_t*)0x7fff001fefee = t223;
    *(uint8_t*)0x7fff001fefed = t224;
    *(uint8_t*)0x7fff001fefec = t225;
    *(uint8_t*)0x7fff001fefeb = t226;
    *(uint8_t*)0x7fff001fefea = t227;
    *(uint8_t*)0x7fff001fefe9 = t228;
    *(uint64_t*)0x7fff001fefe8 = v7654;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t229;
    *(uint8_t*)0x7fff001fefe6 = t230;
    *(uint8_t*)0x7fff001fefe5 = t231;
    *(uint8_t*)0x7fff001fefe4 = t232;
    *(uint8_t*)0x7fff001fefe3 = t233;
    *(uint8_t*)0x7fff001fefe2 = t234;
    *(uint8_t*)0x7fff001fefe1 = t235;
    *(uint64_t*)0x7fff001fefe0 = v7688;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7682;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t236;
```

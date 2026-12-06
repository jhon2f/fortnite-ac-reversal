# Devirtualized pseudocode — chain bdll_1803ad1cc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ad1cc` |
| seed | `0x520203971564b0a6` |
| insns_emulated | `955` |
| expected_insns | `863` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 842 |
| raw mem_writes | 1193 |
| stmts after lifting | 2035 |
| constant-only writes before fold | 1334 |
| constant-only writes after fold  | 1334 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 661 |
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
    t1 = (v2798 - v2792)
    t2 = (v2988 + v2969)
    t3 = (v3009 + v2969)
    t4 = (v3090 + v3071)
    t5 = (v3415 - v3152)
    t6 = (v3797 - v3799)
    t7 = (v3801 - v3839)
    t8 = (v3854 + v3846)
    t9 = (v3839 + v3799)
   t10 = (v3868 + v3864)
   t11 = (v6092 - v6094)
   t12 = (v6094 + v6122)
   t13 = (v5623 - v6126)
   t14 = (v6122 + v6142)
   t15 = (v6156 - v6126)
   t16 = (v6158 - v6142)
   t17 = (v6142 + v6126)
   t18 = -(v6148)
   t19 = (v6204 + v6212)
   t20 = (v6299 + v6297)
   t21 = (v6333 - v6327)
   t22 = (v6349 - v6327)
   t23 = (v6341 + v6297)
   t24 = (v6357 - v6391)
   t25 = (v6381 - v6391)
   t26 = (v6373 + v6391)
   t27 = (v6431 + v6439)
   t28 = (v6503 - v6571)
   t29 = (v6609 - v6605)
   t30 = (v6694 + v3152)
   t31 = (v6720 - v6736)
   t32 = (v6760 - v6762)
   t33 = (v6762 + v6772)
   t34 = (v6784 - v6776)
   t35 = (v6752 + v6816)
   t36 = (v6772 + v6798)
   t37 = (v6847 - v6794)
   t38 = (v6849 - v6798)
   t39 = (v6798 + v6794)
   t40 = -(v6839)
   t41 = (v6893 + v6901)
   t42 = (v6924 + v6926)
   t43 = (v6928 + v2969)
   t44 = (v6968 - v6964)
   t45 = (v6996 + v6984)
   t46 = (v7339 * v7337)
   t47 = (v7345 >> 0x20)
   t48 = (v7354 >> 0x3c)
   t49 = (v7347 >> (zext<64>(extract<7:0>(v7356)) & 0x3f))
   t50 = (v7363 ^ v7341)
   t51 = (v7370 * v7337)
   t52 = (v7377 ^ v7335)
   t53 = (v7388 * v7381)
   t54 = (v7394 ^ v7390)
   t55 = (v7381 * v7411)
   t56 = (v7417 ^ v7413)
   t57 = extract<63:0>(bvudiv(0x0, zext<?>(v7225)))
   t58 = extract<63:0>(bvurem(0x0, zext<?>(v7225)))
   t59 = extract<63:56>(v2059)
   t60 = extract<55:48>(v2059)
   t61 = extract<47:40>(v2059)
   t62 = extract<39:32>(v2059)
   t63 = extract<31:24>(v2059)
   t64 = extract<23:16>(v2059)
   t65 = extract<15:8>(v2059)
   t66 = extract<63:56>(v2050)
   t67 = extract<55:48>(v2050)
   t68 = extract<47:40>(v2050)
   t69 = extract<39:32>(v2050)
   t70 = extract<31:24>(v2050)
   t71 = extract<23:16>(v2050)
   t72 = extract<15:8>(v2050)
   t73 = extract<63:56>(v2056)
   t74 = extract<55:48>(v2056)
   t75 = extract<47:40>(v2056)
   t76 = extract<39:32>(v2056)
   t77 = extract<31:24>(v2056)
   t78 = extract<23:16>(v2056)
   t79 = extract<15:8>(v2056)
   t80 = extract<63:56>(v2048)
   t81 = extract<55:48>(v2048)
   t82 = extract<47:40>(v2048)
   t83 = extract<39:32>(v2048)
   t84 = extract<31:24>(v2048)
   t85 = extract<23:16>(v2048)
   t86 = extract<15:8>(v2048)
   t87 = extract<63:56>(v2049)
   t88 = extract<55:48>(v2049)
   t89 = extract<47:40>(v2049)
   t90 = extract<39:32>(v2049)
   t91 = extract<31:24>(v2049)
   t92 = extract<23:16>(v2049)
   t93 = extract<15:8>(v2049)
   t94 = extract<63:56>(v2055)
   t95 = extract<55:48>(v2055)
   t96 = extract<47:40>(v2055)
   t97 = extract<39:32>(v2055)
   t98 = extract<31:24>(v2055)
   t99 = extract<23:16>(v2055)
  t100 = extract<15:8>(v2055)
  t101 = extract<63:56>(v2054)
  t102 = extract<55:48>(v2054)
  t103 = extract<47:40>(v2054)
  t104 = extract<39:32>(v2054)
  t105 = extract<31:24>(v2054)
  t106 = extract<23:16>(v2054)
  t107 = extract<15:8>(v2054)
  t108 = extract<63:56>(v2051)
  t109 = extract<55:48>(v2051)
  t110 = extract<47:40>(v2051)
  t111 = extract<39:32>(v2051)
  t112 = extract<31:24>(v2051)
  t113 = extract<23:16>(v2051)
  t114 = extract<15:8>(v2051)
  t115 = extract<63:56>(v2247)
  t116 = extract<55:48>(v2247)
  t117 = extract<47:40>(v2247)
  t118 = extract<39:32>(v2247)
  t119 = extract<31:24>(v2247)
  t120 = extract<23:16>(v2247)
  t121 = extract<15:8>(v2247)
  t122 = extract<63:56>(v2058)
  t123 = extract<55:48>(v2058)
  t124 = extract<47:40>(v2058)
  t125 = extract<39:32>(v2058)
  t126 = extract<31:24>(v2058)
  t127 = extract<23:16>(v2058)
  t128 = extract<15:8>(v2058)
  t129 = extract<63:56>(v2053)
  t130 = extract<55:48>(v2053)
  t131 = extract<47:40>(v2053)
  t132 = extract<39:32>(v2053)
  t133 = extract<31:24>(v2053)
  t134 = extract<23:16>(v2053)
  t135 = extract<15:8>(v2053)
  t136 = extract<63:56>(v2057)
  t137 = extract<55:48>(v2057)
  t138 = extract<47:40>(v2057)
  t139 = extract<39:32>(v2057)
  t140 = extract<31:24>(v2057)
  t141 = extract<23:16>(v2057)
  t142 = extract<15:8>(v2057)
  t143 = extract<63:56>(v2792)
  t144 = extract<55:48>(v2792)
  t145 = extract<47:40>(v2792)
  t146 = extract<39:32>(v2792)
  t147 = extract<31:24>(v2792)
  t148 = extract<23:16>(v2792)
  t149 = extract<15:8>(v2792)
  t150 = extract<63:56>(v2990)
  t151 = extract<55:48>(v2990)
  t152 = extract<47:40>(v2990)
  t153 = extract<39:32>(v2990)
  t154 = extract<31:24>(v2990)
  t155 = extract<23:16>(v2990)
  t156 = extract<15:8>(v2990)
  t157 = extract<63:56>(v3011)
  t158 = extract<55:48>(v3011)
  t159 = extract<47:40>(v3011)
  t160 = extract<39:32>(v3011)
  t161 = extract<31:24>(v3011)
  t162 = extract<23:16>(v3011)
  t163 = extract<15:8>(v3011)
  t164 = extract<63:56>(v3092)
  t165 = extract<55:48>(v3092)
  t166 = extract<47:40>(v3092)
  t167 = extract<39:32>(v3092)
  t168 = extract<31:24>(v3092)
  t169 = extract<23:16>(v3092)
  t170 = extract<15:8>(v3092)
  t171 = extract<63:56>(v3124)
  t172 = extract<55:48>(v3124)
  t173 = extract<47:40>(v3124)
  t174 = extract<39:32>(v3124)
  t175 = extract<31:24>(v3124)
  t176 = extract<23:16>(v3124)
  t177 = extract<15:8>(v3124)
  t178 = extract<63:56>(v3137)
  t179 = extract<55:48>(v3137)
  t180 = extract<47:40>(v3137)
  t181 = extract<39:32>(v3137)
  t182 = extract<31:24>(v3137)
  t183 = extract<23:16>(v3137)
  t184 = extract<15:8>(v3137)
  t185 = extract<63:56>(v3154)
  t186 = extract<55:48>(v3154)
  t187 = extract<47:40>(v3154)
  t188 = extract<39:32>(v3154)
  t189 = extract<31:24>(v3154)
  t190 = extract<23:16>(v3154)
  t191 = extract<15:8>(v3154)
  t192 = extract<63:56>(v3167)
  t193 = extract<55:48>(v3167)
  t194 = extract<47:40>(v3167)
  t195 = extract<39:32>(v3167)
  t196 = extract<31:24>(v3167)
  t197 = extract<23:16>(v3167)
  t198 = extract<15:8>(v3167)
  t199 = extract<63:56>(v3206)
  t200 = extract<55:48>(v3206)
  t201 = extract<47:40>(v3206)
  t202 = extract<39:32>(v3206)
  t203 = extract<31:24>(v3206)
  t204 = extract<23:16>(v3206)
  t205 = extract<15:8>(v3206)
  t206 = extract<63:56>(v3152)
  t207 = extract<55:48>(v3152)
  t208 = extract<47:40>(v3152)
  t209 = extract<39:32>(v3152)
  t210 = extract<31:24>(v3152)
  t211 = extract<23:16>(v3152)
  t212 = extract<15:8>(v3152)
  t213 = extract<63:56>(v3811)
  t214 = extract<55:48>(v3811)
  t215 = extract<47:40>(v3811)
  t216 = extract<39:32>(v3811)
  t217 = extract<31:24>(v3811)
  t218 = extract<23:16>(v3811)
  t219 = extract<15:8>(v3811)
  t220 = extract<63:56>(v3876)
  t221 = extract<55:48>(v3876)
  t222 = extract<47:40>(v3876)
  t223 = extract<39:32>(v3876)
  t224 = extract<31:24>(v3876)
  t225 = extract<23:16>(v3876)
  t226 = extract<15:8>(v3876)
  t227 = extract<63:56>(v6216)
  t228 = extract<55:48>(v6216)
  t229 = extract<47:40>(v6216)
  t230 = extract<39:32>(v6216)
  t231 = extract<31:24>(v6216)
  t232 = extract<23:16>(v6216)
  t233 = extract<15:8>(v6216)
  t234 = extract<63:56>(v6443)
  t235 = extract<55:48>(v6443)
  t236 = extract<47:40>(v6443)
  t237 = extract<39:32>(v6443)
  t238 = extract<31:24>(v6443)
  t239 = extract<23:16>(v6443)
  t240 = extract<15:8>(v6443)
  t241 = extract<63:56>(v6820)
  t242 = extract<55:48>(v6820)
  t243 = extract<47:40>(v6820)
  t244 = extract<39:32>(v6820)
  t245 = extract<31:24>(v6820)
  t246 = extract<23:16>(v6820)
  t247 = extract<15:8>(v6820)
  t248 = extract<63:56>(v6905)
  t249 = extract<55:48>(v6905)
  t250 = extract<47:40>(v6905)
  t251 = extract<39:32>(v6905)
  t252 = extract<31:24>(v6905)
  t253 = extract<23:16>(v6905)
  t254 = extract<15:8>(v6905)
  t255 = extract<63:56>(v7004)
  t256 = extract<55:48>(v7004)
  t257 = extract<47:40>(v7004)
  t258 = extract<39:32>(v7004)
  t259 = extract<31:24>(v7004)
  t260 = extract<23:16>(v7004)
  t261 = extract<15:8>(v7004)
  t262 = extract<63:56>(v7261)
  t263 = extract<55:48>(v7261)
  t264 = extract<47:40>(v7261)
  t265 = extract<39:32>(v7261)
  t266 = extract<31:24>(v7261)
  t267 = extract<23:16>(v7261)
  t268 = extract<15:8>(v7261)
  t269 = extract<63:56>(v7219)
  t270 = extract<55:48>(v7219)
  t271 = extract<47:40>(v7219)
  t272 = extract<39:32>(v7219)
  t273 = extract<31:24>(v7219)
  t274 = extract<23:16>(v7219)
  t275 = extract<15:8>(v7219)
  t276 = extract<63:56>(v7253)
  t277 = extract<55:48>(v7253)
  t278 = extract<47:40>(v7253)
  t279 = extract<39:32>(v7253)
  t280 = extract<31:24>(v7253)
  t281 = extract<23:16>(v7253)
  t282 = extract<15:8>(v7253)
  t283 = (v7247 & v7396)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181337978: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ffa817: mov rbp, rsp
    rbp = v2770;

    // 0x180ffa821: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180ffa829: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180ffa838: mov rcx, rdx
    rcx = v2796;

    // 0x180ffa83b: mov r13, rdx
    r13 = v2796;

    // 0x180ffa83e: sub rcx, r8
    rcx = t1;

    // 0x180ffa85a: mov r9, rdx
    r9 = v2838;

    // 0x180ffa877: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180ffa8a0: or rdi, r9
    rdi = v2840;

    // 0x180ffa8a3: imul rcx, rdi
    rcx = v2802;

    // 0x180ffa8bb: mov r9, rsi
    r9 = v2883;

    // 0x180ffa8c1: mov rdx, r9
    rdx = v2959;

    // 0x180ffa8ce: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180ffa8d3: add rsi, rdx
    rsi = t2;

    // 0x180ffa8dd: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180ffa8e5: add rsi, rdx
    rsi = t3;

    // 0x180ffa921: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180ffa929: add rsi, rdx
    rsi = t4;

    // 0x180ffa933: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x180ffa93e: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180ffa94a: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180ffa956: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x180ffa95b: mov r15, qword ptr [r12 + 0xa0]
    r15 = v2055;

    // 0x180ffa963: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180ffa972: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180ffa990: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180ffa99c: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180ffa9bc: mov r9, rcx
    r9 = v3219;

    // 0x180ffa9d7: or rsi, r9
    rsi = v3234;

    // 0x180ffa9f9: or r8, rcx
    r8 = v3321;

    // 0x180ffaa19: mov rcx, r13
    rcx = v2800;

    // 0x180ffaa1f: imul rcx, rdi
    rcx = v3373;

    // 0x180ffaa41: mov rcx, r13
    rcx = v2800;

    // 0x180ffaa4b: sub rcx, r15
    rcx = t5;

    // 0x180ffaa4e: imul rcx, rdi
    rcx = v3428;

    // 0x180ffaa66: mov rsi, r13
    rsi = v2800;

    // 0x180ffaa69: mov rbx, r13
    rbx = v2800;

    // 0x180ffaa7c: imul r8, rdi
    r8 = v3482;

    // 0x180ffaaf2: imul r10, rax
    r10 = v3603;

    // 0x180ffab16: imul r8, qword ptr [rbp - 8]
    r8 = v3642;

    // 0x180ffab48: mov r13, qword ptr [rbp - 0x28]
    r13 = v2838;

    // 0x180ffab4c: imul r9, r13
    r9 = v3681;

    // 0x180ffab60: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3193;

    // 0x180ffab64: mov r8, rsi
    r8 = v3739;

    // 0x180ffab8b: mov r9, r8
    r9 = v3774;

    // 0x180ffab95: mov r15, rbx
    r15 = v3470;

    // 0x180ffab98: mov rcx, rbx
    rcx = v3470;

    // 0x180ffab9b: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3206;

    // 0x180ffab9f: sub rcx, rbx
    rcx = t6;

    // 0x180ffaba2: mov rax, rdi
    rax = v2926;

    // 0x180ffaba5: imul rax, rcx
    rax = v3801;

    // 0x180ffabbe: sub rcx, rax
    rcx = t7;

    // 0x180ffabcb: add r8, rcx
    r8 = t8;

    // 0x180ffabce: imul r8, rdi
    r8 = v3856;

    // 0x180ffabd2: add rax, rbx
    rax = t9;

    // 0x180ffabd5: add rax, r8
    rax = t10;

    // 0x180ffabe9: mov r8, r14
    r8 = v3150;

    // 0x180ffabfc: mov r14, rsi
    r14 = v3739;

    // 0x180ffabff: xor r14, rbx
    r14 = v3922;

    // 0x180ffac06: mov rcx, r14
    rcx = v3933;

    // 0x180ffac0d: mov r11, r14
    r11 = v3933;

    // 0x180ffac35: mov rbx, rsi
    rbx = v3739;

    // 0x180ffac38: xor rbx, r8
    rbx = v3983;

    // 0x180ffac3f: mov rcx, rbx
    rcx = v3994;

    // 0x180ffac46: mov r14, rbx
    r14 = v3994;

    // 0x180ffac71: mov r14, rsi
    r14 = v3739;

    // 0x180ffac74: xor r14, rbx
    r14 = v4051;

    // 0x180ffac7b: mov rcx, r14
    rcx = v4062;

    // 0x180ffac82: mov r15, r14
    r15 = v4062;

    // 0x180ffac93: imul rdi, rdx
    rdi = v3753;

    // 0x180ffac9a: imul rax, r13
    rax = v3964;

    // 0x180ffacc5: mov r15, rsi
    r15 = v3739;

    // 0x180ffacc8: xor r15, r14
    r15 = v4165;

    // 0x180ffaccf: mov rcx, r15
    rcx = v4176;

    // 0x180ffacdd: mov r12, r15
    r12 = v4176;

    // 0x180ffad28: mov rbx, rsi
    rbx = v3739;

    // 0x180ffad2b: xor rbx, r10
    rbx = v4292;

    // 0x180ffad32: mov rcx, rbx
    rcx = v4303;

    // 0x180ffad39: mov r14, rbx
    r14 = v4303;

    // 0x180ffad72: mov rbx, rsi
    rbx = v3739;

    // 0x180ffad75: xor rbx, r11
    rbx = v4389;

    // 0x180ffad7c: mov rcx, rbx
    rcx = v4400;

    // 0x180ffad83: mov r10, rbx
    r10 = v4400;

    // 0x180ffada4: mov rbx, rsi
    rbx = v3739;

    // 0x180ffada7: mov r9, rsi
    r9 = v3739;

    // 0x180ffadaa: xor rbx, r11
    rbx = v4458;

    // 0x180ffadb1: mov rcx, rbx
    rcx = v4471;

    // 0x180ffadb8: mov rdi, rbx
    rdi = v4471;

    // 0x180ffade3: mov rbx, rsi
    rbx = v3739;

    // 0x180ffade6: xor rbx, r10
    rbx = v4527;

    // 0x180ffaded: mov rcx, rbx
    rcx = v4538;

    // 0x180ffadf4: mov r14, rbx
    r14 = v4538;

    // 0x180ffae19: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3571;

    // 0x180ffae1f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2794;

    // 0x180ffae2f: sub r10, r8
    r10 = v4611;

    // 0x180ffae39: imul r10, rax
    r10 = v4613;

    // 0x180ffae50: mov r11, r9
    r11 = v4462;

    // 0x180ffae53: xor r11, rsi
    r11 = v4654;

    // 0x180ffae5a: mov rcx, r11
    rcx = v4665;

    // 0x180ffae61: mov r14, r11
    r14 = v4665;

    // 0x180ffae9d: mov r11, r9
    r11 = v4462;

    // 0x180ffaea0: xor r11, rsi
    r11 = v4746;

    // 0x180ffaea7: mov rcx, r11
    rcx = v4757;

    // 0x180ffaeae: mov rbx, r11
    rbx = v4757;

    // 0x180ffaeb5: shr rbx, cl
    rbx = v4772;

    // 0x180ffaec6: add r10, r8
    r10 = v4634;

    // 0x180ffaec9: mov rcx, rbx
    rcx = v4797;

    // 0x180ffaee6: mov r11, r9
    r11 = v4462;

    // 0x180ffaee9: xor r11, rdi
    r11 = v4843;

    // 0x180ffaef0: mov rcx, r11
    rcx = v4854;

    // 0x180ffaef7: mov r8, r11
    r8 = v4854;

    // 0x180ffaf05: add rsi, r10
    rsi = v4815;

    // 0x180ffaf19: mov r11, r9
    r11 = v4462;

    // 0x180ffaf1c: xor r11, r10
    r11 = v4906;

    // 0x180ffaf23: mov rcx, r11
    rcx = v4917;

    // 0x180ffaf2a: mov rdi, r11
    rdi = v4917;

    // 0x180ffaf48: mov r11, r9
    r11 = v4462;

    // 0x180ffaf4b: xor r11, r10
    r11 = v4964;

    // 0x180ffaf52: mov rcx, r11
    rcx = v4975;

    // 0x180ffaf59: mov rbx, r11
    rbx = v4975;

    // 0x180ffaf89: mov r15, rdx
    r15 = v4602;

    // 0x180ffaf8c: mov rdx, qword ptr [rbp - 8]
    rdx = v2870;

    // 0x180ffafa6: imul rdi, rax
    rdi = v5055;

    // 0x180ffafbc: mov r10, r9
    r10 = v4462;

    // 0x180ffafbf: xor r10, rax
    r10 = v5096;

    // 0x180ffafc6: mov rcx, r10
    rcx = v5107;

    // 0x180ffafcd: mov r11, r10
    r11 = v5107;

    // 0x180ffaffb: mov rdx, rcx
    rdx = v5170;

    // 0x180ffb00c: mov r10, r9
    r10 = v4462;

    // 0x180ffb00f: xor r10, rax
    r10 = v5190;

    // 0x180ffb016: mov rcx, r10
    rcx = v5201;

    // 0x180ffb01d: mov r11, r10
    r11 = v5201;

    // 0x180ffb04e: mov r11, r9
    r11 = v4462;

    // 0x180ffb051: xor r11, r8
    r11 = v5274;

    // 0x180ffb058: mov rcx, r11
    rcx = v5285;

    // 0x180ffb05f: mov r10, r11
    r10 = v5285;

    // 0x180ffb076: mov r14, r9
    r14 = v4462;

    // 0x180ffb079: xor r14, rbx
    r14 = v5321;

    // 0x180ffb080: mov rcx, r14
    rcx = v5332;

    // 0x180ffb087: mov r11, r14
    r11 = v5332;

    // 0x180ffb0a9: mov rbx, r9
    rbx = v4462;

    // 0x180ffb0ac: xor rbx, r8
    rbx = v5383;

    // 0x180ffb0b3: mov rcx, rbx
    rcx = v5394;

    // 0x180ffb0ba: mov r14, rbx
    r14 = v5394;

    // 0x180ffb0ef: mov rdx, r13
    rdx = v3716;

    // 0x180ffb0f5: lea r11, [rdi + rax]
    r11 = v5076;

    // 0x180ffb114: imul rbx, r14
    rbx = v5486;

    // 0x180ffb12c: mov r14, r9
    r14 = v4462;

    // 0x180ffb12f: xor r14, r8
    r14 = v5527;

    // 0x180ffb136: mov rcx, r14
    rcx = v5538;

    // 0x180ffb13d: mov r12, r14
    r12 = v5538;

    // 0x180ffb161: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3811;

    // 0x180ffb165: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3206;

    // 0x180ffb169: mov rcx, qword ptr [rcx + rdx]
    rcx = v3524;

    // 0x180ffb17b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3876;

    // 0x180ffb17f: mov r14, qword ptr [rcx + rdx]
    r14 = v3524;

    // 0x180ffb18a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4114;

    // 0x180ffb1aa: xor r9, r13
    r9 = v5653;

    // 0x180ffb1b1: mov rcx, r9
    rcx = v5662;

    // 0x180ffb1b8: mov rdx, r9
    rdx = v5662;

    // 0x180ffb1cc: mov rcx, rdx
    rcx = v5702;

    // 0x180ffb1d5: sub rcx, rax
    rcx = v5719;

    // 0x180ffb203: add rcx, rax
    rcx = v5771;

    // 0x180ffb206: mov r13, rcx
    r13 = v5783;

    // 0x180ffb20d: mov rax, qword ptr [rbp - 0x40]
    rax = v4263;

    // 0x180ffb215: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4152;

    // 0x180ffb226: mov r10, qword ptr [rbp - 0x80]
    r10 = v4429;

    // 0x180ffb238: add r9, rax
    r9 = v5830;

    // 0x180ffb23b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4621;

    // 0x180ffb23f: imul r9, rsi
    r9 = v5832;

    // 0x180ffb257: mov r11, qword ptr [rbp - 0x58]
    r11 = v4728;

    // 0x180ffb263: or r11, rsi
    r11 = v5840;

    // 0x180ffb266: mov rdi, r11
    rdi = v5892;

    // 0x180ffb281: mov r11, rsi
    r11 = v5922;

    // 0x180ffb284: sub rax, r9
    rax = v5857;

    // 0x180ffb294: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5063;

    // 0x180ffb298: imul rdx, rsi
    rdx = v5942;

    // 0x180ffb2b0: mov r9, qword ptr [rbp - 8]
    r9 = v5170;

    // 0x180ffb2bc: sub rax, rdx
    rax = v5967;

    // 0x180ffb2cc: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5494;

    // 0x180ffb2d3: imul rbx, rdx
    rbx = v6012;

    // 0x180ffb2fb: or r15, rdx
    r15 = v6020;

    // 0x180ffb2fe: mov rax, qword ptr [rbp - 0x90]
    rax = v3180;

    // 0x180ffb305: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3137;

    // 0x180ffb30c: sub rax, rdx
    rax = t11;

    // 0x180ffb316: imul rax, rcx
    rax = v6096;

    // 0x180ffb31a: add rdx, rax
    rdx = t12;

    // 0x180ffb31d: sub r14, rdx
    r14 = t13;

    // 0x180ffb320: imul r14, rsi
    r14 = v6134;

    // 0x180ffb324: mov rbx, rsi
    rbx = v5950;

    // 0x180ffb327: add rax, r14
    rax = t14;

    // 0x180ffb32a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3154;

    // 0x180ffb331: sub rcx, rdx
    rcx = t15;

    // 0x180ffb334: sub rcx, r14
    rcx = t16;

    // 0x180ffb337: add r14, rdx
    r14 = t17;

    // 0x180ffb33a: neg rax
    rax = t18;

    // 0x180ffb341: mov rdi, r9
    rdi = v5985;

    // 0x180ffb344: sub rcx, rax
    rcx = v6166;

    // 0x180ffb347: add r14, rax
    r14 = v6174;

    // 0x180ffb34a: imul rcx, r15
    rcx = v6196;

    // 0x180ffb34e: add r14, rcx
    r14 = t19;

    // 0x180ffb351: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x180ffb36b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2794;

    // 0x180ffb372: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2939;

    // 0x180ffb3a7: mov rax, qword ptr [rbp - 0xf8]
    rax = v2990;

    // 0x180ffb3ae: add rax, r14
    rax = t20;

    // 0x180ffb3b1: mov r13, r10
    r13 = v5824;

    // 0x180ffb3b8: mov r8, rsi
    r8 = v6271;

    // 0x180ffb3bb: sub r8, r13
    r8 = v6315;

    // 0x180ffb3be: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5892;

    // 0x180ffb3c5: imul r8, r9
    r8 = v6317;

    // 0x180ffb3c9: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3011;

    // 0x180ffb3d0: sub rcx, r13
    rcx = v6331;

    // 0x180ffb3d3: sub rcx, r8
    rcx = t21;

    // 0x180ffb3d6: sub rax, r13
    rax = v6301;

    // 0x180ffb3d9: sub rax, r8
    rax = t22;

    // 0x180ffb3dc: add r13, r11
    r13 = v6289;

    // 0x180ffb3e2: add rcx, r14
    rcx = t23;

    // 0x180ffb3e5: mov r8, rcx
    r8 = v6381;

    // 0x180ffb3e8: imul r8, rbx
    r8 = v6389;

    // 0x180ffb3ec: sub rax, r8
    rax = t24;

    // 0x180ffb3ef: sub rcx, r8
    rcx = t25;

    // 0x180ffb3f2: add r13, r8
    r13 = t26;

    // 0x180ffb3f9: sub rcx, rax
    rcx = v6403;

    // 0x180ffb3fc: add r13, rax
    r13 = v6411;

    // 0x180ffb3ff: imul rcx, r15
    rcx = v6423;

    // 0x180ffb403: add r13, rcx
    r13 = t27;

    // 0x180ffb418: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3032;

    // 0x180ffb42f: mov rax, qword ptr [rbp - 0xd0]
    rax = v3504;

    // 0x180ffb43d: mov r8, r10
    r8 = v5824;

    // 0x180ffb440: mov r10, qword ptr [rbp - 0x108]
    r10 = v3092;

    // 0x180ffb44b: mov r13, rdx
    r13 = v6483;

    // 0x180ffb44e: sub r13, r8
    r13 = v6509;

    // 0x180ffb451: imul r13, r9
    r13 = v6511;

    // 0x180ffb455: mov r14, r9
    r14 = v6325;

    // 0x180ffb458: sub rax, r8
    rax = v6493;

    // 0x180ffb46b: mov r9, qword ptr [rbp - 0x120]
    r9 = v3071;

    // 0x180ffb472: mov rax, qword ptr [rbp - 0x50]
    rax = v5629;

    // 0x180ffb476: add rax, r9
    rax = v6551;

    // 0x180ffb479: sub rax, r8
    rax = v6555;

    // 0x180ffb47c: add r8, r13
    r8 = v6519;

    // 0x180ffb496: imul rcx, rbx
    rcx = v6543;

    // 0x180ffb49a: sub r10, r8
    r10 = t28;

    // 0x180ffb49d: sub r10, rcx
    r10 = t29;

    // 0x180ffb4a9: mov rdi, qword ptr [rbp - 8]
    rdi = v5170;

    // 0x180ffb4b1: sub rax, r10
    rax = v6625;

    // 0x180ffb4b4: add r8, r10
    r8 = v6641;

    // 0x180ffb4b7: imul rax, r15
    rax = v6655;

    // 0x180ffb4c6: mov r8, r9
    r8 = v6551;

    // 0x180ffb4c9: add r8, qword ptr [rbp - 0xe8]
    r8 = t30;

    // 0x180ffb4d0: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4429;

    // 0x180ffb4d4: mov rax, rbx
    rax = v6704;

    // 0x180ffb4db: sub rdx, rax
    rdx = v6483;

    // 0x180ffb4de: sub r8, rax
    r8 = v6696;

    // 0x180ffb4e1: add rax, r13
    rax = v6597;

    // 0x180ffb4e4: imul rdx, r14
    rdx = v6712;

    // 0x180ffb4e8: mov r9, r14
    r9 = v6523;

    // 0x180ffb4eb: sub r8, rdx
    r8 = t31;

    // 0x180ffb4ee: mov r14, r8
    r14 = v6742;

    // 0x180ffb4f4: mov r8, qword ptr [rbp - 0x130]
    r8 = v3124;

    // 0x180ffb4fb: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3167;

    // 0x180ffb502: sub r8, rcx
    r8 = t32;

    // 0x180ffb505: imul r8, qword ptr [rbp - 0x70]
    r8 = v6764;

    // 0x180ffb50a: add rcx, r8
    rcx = t33;

    // 0x180ffb50d: mov r10, qword ptr [rbp - 0x10]
    r10 = v5606;

    // 0x180ffb511: sub r10, rcx
    r10 = t34;

    // 0x180ffb514: mov r13, rcx
    r13 = v6776;

    // 0x180ffb517: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5063;

    // 0x180ffb51b: imul r10, rcx
    r10 = v6786;

    // 0x180ffb51f: or rcx, rdi
    rcx = v6796;

    // 0x180ffb522: or rcx, r15
    rcx = v6802;

    // 0x180ffb525: imul r14, rcx
    r14 = v6750;

    // 0x180ffb529: add rax, r14
    rax = t35;

    // 0x180ffb534: add r8, r10
    r8 = t36;

    // 0x180ffb537: mov rax, qword ptr [rbp - 0x90]
    rax = v3180;

    // 0x180ffb53e: sub rax, r13
    rax = t37;

    // 0x180ffb541: sub rax, r10
    rax = t38;

    // 0x180ffb544: add r10, r13
    r10 = t39;

    // 0x180ffb547: neg r8
    r8 = t40;

    // 0x180ffb54e: sub rax, r8
    rax = v6857;

    // 0x180ffb551: add r10, r8
    r10 = v6865;

    // 0x180ffb554: imul rax, r15
    rax = v6885;

    // 0x180ffb558: add r10, rax
    r10 = t41;

    // 0x180ffb563: mov r8, qword ptr [rbp - 0x138]
    r8 = v2792;

    // 0x180ffb574: add r8, rax
    r8 = t42;

    // 0x180ffb577: add r8, qword ptr [rbp - 0x140]
    r8 = t43;

    // 0x180ffb588: mov rax, rbx
    rax = v6704;

    // 0x180ffb593: sub rsi, rax
    rsi = v6271;

    // 0x180ffb596: imul rsi, r9
    rsi = v6956;

    // 0x180ffb59a: sub r8, rax
    r8 = v6936;

    // 0x180ffb59d: sub r8, rsi
    r8 = t44;

    // 0x180ffb5a0: imul r8, rcx
    r8 = v6976;

    // 0x180ffb5a4: add rax, r11
    rax = v6289;

    // 0x180ffb5aa: add rax, r8
    rax = t45;

    // 0x180ffb5b5: mov rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x180ffb5c1: or rax, qword ptr [rbp - 0x148]
    rax = v2913;

    // 0x180ffb5c8: or rax, rdi
    rax = v6649;

    // 0x180ffb5cb: or rax, r15
    rax = v6085;

    // 0x180ffb5ce: imul rax, qword ptr [rbp - 0xc0]
    rax = v3753;

    // 0x180ffb5e5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4797;

    // 0x180ffb5fd: add rax, qword ptr [rbp - 0x28]
    rax = v7092;

    // 0x180ffb609: add r14, qword ptr [rbp - 0xc8]
    r14 = v3150;

    // 0x180ffb614: add r14, qword ptr [rbp - 0x40]
    r14 = v7127;

    // 0x180ffb61c: add r14, qword ptr [rbp - 0x58]
    r14 = v7143;

    // 0x180ffb624: add r14, qword ptr [rbp - 0x30]
    r14 = v7159;

    // 0x180ffb640: pop rbp
    rbp = v2057;

    // 0x1803c3227: mov rsp, r12
    rsp = v6224;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6216;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6443;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6675;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6820;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6905;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7004;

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
    rax = v7061;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7235;

    // 0x18014a178: mov rax, rcx
    rax = v7233;

    // 0x18014a185: mov rsi, rcx
    rsi = v7233;

    // 0x18014a188: imul rsi, r11
    rsi = t46;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7341;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t47;

    // 0x18014a193: mov rcx, rsi
    rcx = v7341;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t48;

    // 0x18014a19a: shr rdx, cl
    rdx = t49;

    // 0x18014a19d: xor rdx, rsi
    rdx = t50;

    // 0x18014a1a0: imul rdx, r11
    rdx = t51;

    // 0x18014a1a4: xor rdx, rax
    rdx = t52;

    // 0x18014a1b1: imul rax, rdx
    rax = t53;

    // 0x18014a1bf: xor rcx, rax
    rcx = t54;

    // 0x18014a1d1: imul rdx, rax
    rdx = t55;

    // 0x18014a1df: xor rsi, rdx
    rsi = t56;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7396;

    // 0x18014a1ea: mov rax, r11
    rax = v7426;

    // 0x18014a1f0: div r8
    rax = t57;
    rdx = t58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t59;
    *(uint8_t*)0x7fff001fee4e = t60;
    *(uint8_t*)0x7fff001fee4d = t61;
    *(uint8_t*)0x7fff001fee4c = t62;
    *(uint8_t*)0x7fff001fee4b = t63;
    *(uint8_t*)0x7fff001fee4a = t64;
    *(uint8_t*)0x7fff001fee49 = t65;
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
    *(uint8_t*)0x7fff001fee7f = t66;
    *(uint8_t*)0x7fff001fee7e = t67;
    *(uint8_t*)0x7fff001fee7d = t68;
    *(uint8_t*)0x7fff001fee7c = t69;
    *(uint8_t*)0x7fff001fee7b = t70;
    *(uint8_t*)0x7fff001fee7a = t71;
    *(uint8_t*)0x7fff001fee79 = t72;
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
    *(uint8_t*)0x7fff001fee27 = t73;
    *(uint8_t*)0x7fff001fee26 = t74;
    *(uint8_t*)0x7fff001fee25 = t75;
    *(uint8_t*)0x7fff001fee24 = t76;
    *(uint8_t*)0x7fff001fee23 = t77;
    *(uint8_t*)0x7fff001fee22 = t78;
    *(uint8_t*)0x7fff001fee21 = t79;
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
    *(uint8_t*)0x7fff001feebf = t80;
    *(uint8_t*)0x7fff001feebe = t81;
    *(uint8_t*)0x7fff001feebd = t82;
    *(uint8_t*)0x7fff001feebc = t83;
    *(uint8_t*)0x7fff001feebb = t84;
    *(uint8_t*)0x7fff001feeba = t85;
    *(uint8_t*)0x7fff001feeb9 = t86;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t87;
    *(uint8_t*)0x7fff001feec6 = t88;
    *(uint8_t*)0x7fff001feec5 = t89;
    *(uint8_t*)0x7fff001feec4 = t90;
    *(uint8_t*)0x7fff001feec3 = t91;
    *(uint8_t*)0x7fff001feec2 = t92;
    *(uint8_t*)0x7fff001feec1 = t93;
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
    *(uint8_t*)0x7fff001feee7 = t94;
    *(uint8_t*)0x7fff001feee6 = t95;
    *(uint8_t*)0x7fff001feee5 = t96;
    *(uint8_t*)0x7fff001feee4 = t97;
    *(uint8_t*)0x7fff001feee3 = t98;
    *(uint8_t*)0x7fff001feee2 = t99;
    *(uint8_t*)0x7fff001feee1 = t100;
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
    *(uint8_t*)0x7fff001feeff = t101;
    *(uint8_t*)0x7fff001feefe = t102;
    *(uint8_t*)0x7fff001feefd = t103;
    *(uint8_t*)0x7fff001feefc = t104;
    *(uint8_t*)0x7fff001feefb = t105;
    *(uint8_t*)0x7fff001feefa = t106;
    *(uint8_t*)0x7fff001feef9 = t107;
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
    *(uint8_t*)0x7fff001fef0f = t108;
    *(uint8_t*)0x7fff001fef0e = t109;
    *(uint8_t*)0x7fff001fef0d = t110;
    *(uint8_t*)0x7fff001fef0c = t111;
    *(uint8_t*)0x7fff001fef0b = t112;
    *(uint8_t*)0x7fff001fef0a = t113;
    *(uint8_t*)0x7fff001fef09 = t114;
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
    *(uint8_t*)0x7fff001fef37 = t115;
    *(uint8_t*)0x7fff001fef36 = t116;
    *(uint8_t*)0x7fff001fef35 = t117;
    *(uint8_t*)0x7fff001fef34 = t118;
    *(uint8_t*)0x7fff001fef33 = t119;
    *(uint8_t*)0x7fff001fef32 = t120;
    *(uint8_t*)0x7fff001fef31 = t121;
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
    *(uint8_t*)0x7fff001fef67 = t122;
    *(uint8_t*)0x7fff001fef66 = t123;
    *(uint8_t*)0x7fff001fef65 = t124;
    *(uint8_t*)0x7fff001fef64 = t125;
    *(uint8_t*)0x7fff001fef63 = t126;
    *(uint8_t*)0x7fff001fef62 = t127;
    *(uint8_t*)0x7fff001fef61 = t128;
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
    *(uint8_t*)0x7fff001fef7f = t129;
    *(uint8_t*)0x7fff001fef7e = t130;
    *(uint8_t*)0x7fff001fef7d = t131;
    *(uint8_t*)0x7fff001fef7c = t132;
    *(uint8_t*)0x7fff001fef7b = t133;
    *(uint8_t*)0x7fff001fef7a = t134;
    *(uint8_t*)0x7fff001fef79 = t135;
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
    *(uint8_t*)0x7fff001fefbf = t136;
    *(uint8_t*)0x7fff001fefbe = t137;
    *(uint8_t*)0x7fff001fefbd = t138;
    *(uint8_t*)0x7fff001fefbc = t139;
    *(uint8_t*)0x7fff001fefbb = t140;
    *(uint8_t*)0x7fff001fefba = t141;
    *(uint8_t*)0x7fff001fefb9 = t142;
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

    // 0x1803ad1e3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181337989: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18133799a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ffa816: push rbp
    *(uint8_t*)0x7fff001fee37 = t136;
    *(uint8_t*)0x7fff001fee36 = t137;
    *(uint8_t*)0x7fff001fee35 = t138;
    *(uint8_t*)0x7fff001fee34 = t139;
    *(uint8_t*)0x7fff001fee33 = t140;
    *(uint8_t*)0x7fff001fee32 = t141;
    *(uint8_t*)0x7fff001fee31 = t142;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ffa841: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t143;
    *(uint8_t*)0x7fff001fecfe = t144;
    *(uint8_t*)0x7fff001fecfd = t145;
    *(uint8_t*)0x7fff001fecfc = t146;
    *(uint8_t*)0x7fff001fecfb = t147;
    *(uint8_t*)0x7fff001fecfa = t148;
    *(uint8_t*)0x7fff001fecf9 = t149;
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x180ffa854: cmp r11, rax
    *(bytes<0>*)<sym> = 0x24b0dada85f120ce;

    // 0x180ffa85d: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2838;

    // 0x180ffa86d: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x78d85a2de17543fa;

    // 0x180ffa873: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2870;

    // 0x180ffa87f: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2883;

    // 0x180ffa892: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x78d85a2de17543f9;

    // 0x180ffa899: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2913;

    // 0x180ffa8b4: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xd;
    *(uint8_t*)0x7fff001fed46 = 0x39;
    *(uint8_t*)0x7fff001fed45 = 0x48;
    *(uint8_t*)0x7fff001fed44 = 0xf3;
    *(uint8_t*)0x7fff001fed43 = 0x80;
    *(uint8_t*)0x7fff001fed42 = 0x6b;
    *(uint8_t*)0x7fff001fed41 = 0xf;
    *(uint64_t*)0x7fff001fed40 = v2939;

    // 0x180ffa8c7: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xf2;
    *(uint8_t*)0x7fff001fecf6 = 0xc6;
    *(uint8_t*)0x7fff001fecf5 = 0x37;
    *(uint8_t*)0x7fff001fecf4 = 0xd;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0x75;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2969;

    // 0x180ffa8d6: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t150;
    *(uint8_t*)0x7fff001fed3e = t151;
    *(uint8_t*)0x7fff001fed3d = t152;
    *(uint8_t*)0x7fff001fed3c = t153;
    *(uint8_t*)0x7fff001fed3b = t154;
    *(uint8_t*)0x7fff001fed3a = t155;
    *(uint8_t*)0x7fff001fed39 = t156;
    *(uint64_t*)0x7fff001fed38 = v2990;

    // 0x180ffa8e8: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t157;
    *(uint8_t*)0x7fff001fed36 = t158;
    *(uint8_t*)0x7fff001fed35 = t159;
    *(uint8_t*)0x7fff001fed34 = t160;
    *(uint8_t*)0x7fff001fed33 = t161;
    *(uint8_t*)0x7fff001fed32 = t162;
    *(uint8_t*)0x7fff001fed31 = t163;
    *(uint64_t*)0x7fff001fed30 = v3011;

    // 0x180ffa8fc: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x3;
    *(uint8_t*)0x7fff001fed26 = 0x7d;
    *(uint8_t*)0x7fff001fed25 = 0x7c;
    *(uint8_t*)0x7fff001fed24 = 0xa0;
    *(uint8_t*)0x7fff001fed23 = 0xb7;
    *(uint8_t*)0x7fff001fed22 = 0x88;
    *(uint8_t*)0x7fff001fed21 = 0x76;
    *(uint64_t*)0x7fff001fed20 = v3032;

    // 0x180ffa906: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0xfc;
    *(uint8_t*)0x7fff001fed1e = 0x82;
    *(uint8_t*)0x7fff001fed1d = 0x3;
    *(uint8_t*)0x7fff001fed1c = 0x60;
    *(uint8_t*)0x7fff001fed1b = 0x48;
    *(uint8_t*)0x7fff001fed1a = 0x57;
    *(uint8_t*)0x7fff001fed19 = 0x99;
    *(uint64_t*)0x7fff001fed18 = v3050;

    // 0x180ffa91a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xdd;
    *(uint8_t*)0x7fff001fed16 = 0xd4;
    *(uint8_t*)0x7fff001fed15 = 0x90;
    *(uint8_t*)0x7fff001fed14 = 0x8d;
    *(uint8_t*)0x7fff001fed13 = 0x9e;
    *(uint8_t*)0x7fff001fed12 = 0x1a;
    *(uint8_t*)0x7fff001fed11 = 0x6f;
    *(uint64_t*)0x7fff001fed10 = v3071;

    // 0x180ffa92c: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t164;
    *(uint8_t*)0x7fff001fed2e = t165;
    *(uint8_t*)0x7fff001fed2d = t166;
    *(uint8_t*)0x7fff001fed2c = t167;
    *(uint8_t*)0x7fff001fed2b = t168;
    *(uint8_t*)0x7fff001fed2a = t169;
    *(uint8_t*)0x7fff001fed29 = t170;
    *(uint64_t*)0x7fff001fed28 = v3092;

    // 0x180ffa937: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xe5;
    *(uint8_t*)0x7fff001fed9e = 0x8;
    *(uint8_t*)0x7fff001fed9d = 0xc7;
    *(uint8_t*)0x7fff001fed9c = 0x8b;
    *(uint8_t*)0x7fff001fed9b = 0xd8;
    *(uint8_t*)0x7fff001fed9a = 0x2c;
    *(uint8_t*)0x7fff001fed99 = 0x7d;
    *(uint64_t*)0x7fff001fed98 = v3111;

    // 0x180ffa943: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t171;
    *(uint8_t*)0x7fff001fed06 = t172;
    *(uint8_t*)0x7fff001fed05 = t173;
    *(uint8_t*)0x7fff001fed04 = t174;
    *(uint8_t*)0x7fff001fed03 = t175;
    *(uint8_t*)0x7fff001fed02 = t176;
    *(uint8_t*)0x7fff001fed01 = t177;
    *(uint64_t*)0x7fff001fed00 = v3124;

    // 0x180ffa94f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t178;
    *(uint8_t*)0x7fff001fed5e = t179;
    *(uint8_t*)0x7fff001fed5d = t180;
    *(uint8_t*)0x7fff001fed5c = t181;
    *(uint8_t*)0x7fff001fed5b = t182;
    *(uint8_t*)0x7fff001fed5a = t183;
    *(uint8_t*)0x7fff001fed59 = t184;
    *(uint64_t*)0x7fff001fed58 = v3137;

    // 0x180ffa96b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t185;
    *(uint8_t*)0x7fff001fed56 = t186;
    *(uint8_t*)0x7fff001fed55 = t187;
    *(uint8_t*)0x7fff001fed54 = t188;
    *(uint8_t*)0x7fff001fed53 = t189;
    *(uint8_t*)0x7fff001fed52 = t190;
    *(uint8_t*)0x7fff001fed51 = t191;
    *(uint64_t*)0x7fff001fed50 = v3154;

    // 0x180ffa97a: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t192;
    *(uint8_t*)0x7fff001fed0e = t193;
    *(uint8_t*)0x7fff001fed0d = t194;
    *(uint8_t*)0x7fff001fed0c = t195;
    *(uint8_t*)0x7fff001fed0b = t196;
    *(uint8_t*)0x7fff001fed0a = t197;
    *(uint8_t*)0x7fff001fed09 = t198;
    *(uint64_t*)0x7fff001fed08 = v3167;

    // 0x180ffa989: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v3180;

    // 0x180ffa998: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3193;

    // 0x180ffa9a4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
    *(uint64_t*)0x7fff001fee20 = v3206;

    // 0x180ffa9c9: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180ffa9de: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ffaa23: mov qword ptr [rcx + r8], rsi
    *(uint64_t*)0x7fff001fece0 = v3363;

    // 0x180ffaa44: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t206;
    *(uint8_t*)0x7fff001fed4e = t207;
    *(uint8_t*)0x7fff001fed4d = t208;
    *(uint8_t*)0x7fff001fed4c = t209;
    *(uint8_t*)0x7fff001fed4b = t210;
    *(uint8_t*)0x7fff001fed4a = t211;
    *(uint8_t*)0x7fff001fed49 = t212;
    *(uint64_t*)0x7fff001fed48 = v3152;

    // 0x180ffaa52: mov qword ptr [rcx + r15], rsi
    *(uint64_t*)0x7fff001fece0 = v3407;

    // 0x180ffaa90: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x60;
    *(uint8_t*)0x7fff001fed66 = 0x15;
    *(uint8_t*)0x7fff001fed65 = 0x22;
    *(uint8_t*)0x7fff001fed64 = 0xc8;
    *(uint8_t*)0x7fff001fed63 = 0x3c;
    *(uint8_t*)0x7fff001fed62 = 0xfd;
    *(uint8_t*)0x7fff001fed61 = 0x30;
    *(uint64_t*)0x7fff001fed60 = v3504;

    // 0x180ffaaae: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fece7 = 0x30;
    *(uint8_t*)0x7fff001fece6 = 0x3e;
    *(uint8_t*)0x7fff001fece5 = 0x38;
    *(uint8_t*)0x7fff001fece4 = 0xd;
    *(uint8_t*)0x7fff001fece3 = 0x58;
    *(uint8_t*)0x7fff001fece2 = 0xcc;
    *(uint8_t*)0x7fff001fece1 = 0xb7;
    *(uint64_t*)0x7fff001fece0 = v3524;

    // 0x180ffaacb: cmp r11, r8
    *(bytes<0>*)<sym> = 0xca005cbf748b4b66;

    // 0x180ffaad1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3571;

    // 0x180ffab3b: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v3150;

    // 0x180ffab77: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x39;
    *(uint8_t*)0x7fff001fed76 = 0x3f;
    *(uint8_t*)0x7fff001fed75 = 0xc8;
    *(uint8_t*)0x7fff001fed74 = 0x32;
    *(uint8_t*)0x7fff001fed73 = 0xc4;
    *(uint8_t*)0x7fff001fed72 = 0x79;
    *(uint8_t*)0x7fff001fed71 = 0x24;
    *(uint64_t*)0x7fff001fed70 = v3753;

    // 0x180ffab8e: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xc6;
    *(uint8_t*)0x7fff001fed7e = 0xc0;
    *(uint8_t*)0x7fff001fed7d = 0x37;
    *(uint8_t*)0x7fff001fed7c = 0xcd;
    *(uint8_t*)0x7fff001fed7b = 0x3b;
    *(uint8_t*)0x7fff001fed7a = 0x86;
    *(uint8_t*)0x7fff001fed79 = 0xdb;
    *(uint64_t*)0x7fff001fed78 = v3774;

    // 0x180ffaba9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t213;
    *(uint8_t*)0x7fff001fede6 = t214;
    *(uint8_t*)0x7fff001fede5 = t215;
    *(uint8_t*)0x7fff001fede4 = t216;
    *(uint8_t*)0x7fff001fede3 = t217;
    *(uint8_t*)0x7fff001fede2 = t218;
    *(uint8_t*)0x7fff001fede1 = t219;
    *(uint64_t*)0x7fff001fede0 = v3811;

    // 0x180ffabb7: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xf5;
    *(uint8_t*)0x7fff001fedce = 0x55;
    *(uint8_t*)0x7fff001fedcd = 0x41;
    *(uint8_t*)0x7fff001fedcc = 0xd;
    *(uint8_t*)0x7fff001fedcb = 0x97;
    *(uint8_t*)0x7fff001fedca = 0x20;
    *(uint8_t*)0x7fff001fedc9 = 0x8c;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x180ffabd8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t220;
    *(uint8_t*)0x7fff001fedee = t221;
    *(uint8_t*)0x7fff001feded = t222;
    *(uint8_t*)0x7fff001fedec = t223;
    *(uint8_t*)0x7fff001fedeb = t224;
    *(uint8_t*)0x7fff001fedea = t225;
    *(uint8_t*)0x7fff001fede9 = t226;
    *(uint64_t*)0x7fff001fede8 = v3876;

    // 0x180ffac9e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4114;

    // 0x180ffacb7: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4152;

    // 0x180ffacd6: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x180ffacf1: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x1803209cf = 0x0;
    *(uint8_t*)0x1803209ce = 0x0;
    *(uint8_t*)0x1803209cd = 0x0;
    *(uint8_t*)0x1803209cc = 0x0;
    *(uint8_t*)0x1803209cb = 0x0;
    *(uint8_t*)0x1803209ca = 0x0;
    *(uint8_t*)0x1803209c9 = 0x0;
    *(uint64_t*)0x1803209c8 = v4106;

    // 0x180ffad11: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4263;

    // 0x180ffad5b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdf91fe29edf2e408;

    // 0x180ffad61: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4374;

    // 0x180ffad8f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4429;

    // 0x180ffae35: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4621;

    // 0x180ffae7f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x38c03de8a4ffe390;

    // 0x180ffae8f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4728;

    // 0x180ffaec2: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0xe3;
    *(uint8_t*)0x7fff001fee1e = 0x16;
    *(uint8_t*)0x7fff001fee1d = 0x4;
    *(uint8_t*)0x7fff001fee1c = 0xb6;
    *(uint8_t*)0x7fff001fee1b = 0xda;
    *(uint8_t*)0x7fff001fee1a = 0x66;
    *(uint8_t*)0x7fff001fee19 = 0x6f;
    *(uint64_t*)0x7fff001fee18 = v4797;

    // 0x180ffafa2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5063;

    // 0x180ffafeb: cmp r11, rax
    *(bytes<0>*)<sym> = 0x82c99267b3f0d3ad;

    // 0x180ffaffe: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5170;

    // 0x180ffb10d: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5494;

    // 0x180ffb15e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbc79ae3fbede4039;

    // 0x180ffb16d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x30;
    *(uint8_t*)0x7fff001fee26 = 0x3e;
    *(uint8_t*)0x7fff001fee25 = 0x38;
    *(uint8_t*)0x7fff001fee24 = 0xd;
    *(uint8_t*)0x7fff001fee23 = 0x58;
    *(uint8_t*)0x7fff001fee22 = 0xcc;
    *(uint8_t*)0x7fff001fee21 = 0xb7;
    *(uint64_t*)0x7fff001fee20 = v5606;

    // 0x180ffb191: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5629;

    // 0x180ffb209: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x44;
    *(uint8_t*)0x7fff001fee16 = 0xb2;
    *(uint8_t*)0x7fff001fee15 = 0x23;
    *(uint8_t*)0x7fff001fee14 = 0x81;
    *(uint8_t*)0x7fff001fee13 = 0xe1;
    *(uint8_t*)0x7fff001fee12 = 0x9;
    *(uint8_t*)0x7fff001fee11 = 0x76;
    *(uint64_t*)0x7fff001fee10 = v5783;

    // 0x180ffb243: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xe2;
    *(uint8_t*)0x7fff001fedee = 0xea;
    *(uint8_t*)0x7fff001feded = 0x2d;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x3a;
    *(uint8_t*)0x7fff001fedea = 0xf7;
    *(uint8_t*)0x7fff001fede9 = 0x22;
    *(uint64_t*)0x7fff001fede8 = v5842;

    // 0x180ffb25f: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5877;

    // 0x180ffb269: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5892;

    // 0x180ffb29c: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x8d;
    *(uint8_t*)0x7fff001fedd6 = 0xc1;
    *(uint8_t*)0x7fff001fedd5 = 0xc4;
    *(uint8_t*)0x7fff001fedd4 = 0xd0;
    *(uint8_t*)0x7fff001fedd3 = 0x6d;
    *(uint8_t*)0x7fff001fedd2 = 0x8c;
    *(uint8_t*)0x7fff001fedd1 = 0x6;
    *(uint64_t*)0x7fff001fedd0 = v5952;

    // 0x180ffb2b8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5987;

    // 0x180ffb2d7: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x32;
    *(uint8_t*)0x7fff001fedfe = 0x1c;
    *(uint8_t*)0x7fff001fedfd = 0x67;
    *(uint8_t*)0x7fff001fedfc = 0x15;
    *(uint8_t*)0x7fff001fedfb = 0x24;
    *(uint8_t*)0x7fff001fedfa = 0xfe;
    *(uint8_t*)0x7fff001fedf9 = 0x1f;
    *(uint64_t*)0x7fff001fedf8 = v6022;

    // 0x180ffb2ef: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6055;

    // 0x180ffb2f7: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6070;

    // 0x180ffb312: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6104;

    // 0x180ffb358: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x44;
    *(uint8_t*)0x7fff001fee46 = 0xb2;
    *(uint8_t*)0x7fff001fee45 = 0x23;
    *(uint8_t*)0x7fff001fee44 = 0x81;
    *(uint8_t*)0x7fff001fee43 = 0xe1;
    *(uint8_t*)0x7fff001fee42 = 0x9;
    *(uint8_t*)0x7fff001fee41 = 0x76;
    *(uint64_t*)0x7fff001fee40 = v5791;

    // 0x180ffb35c: mov qword ptr [r12 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t227;
    *(uint8_t*)0x7fff001fee7e = t228;
    *(uint8_t*)0x7fff001fee7d = t229;
    *(uint8_t*)0x7fff001fee7c = t230;
    *(uint8_t*)0x7fff001fee7b = t231;
    *(uint8_t*)0x7fff001fee7a = t232;
    *(uint8_t*)0x7fff001fee79 = t233;
    *(uint64_t*)0x7fff001fee78 = v6216;

    // 0x180ffb406: mov qword ptr [r12 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t234;
    *(uint8_t*)0x7fff001feebe = t235;
    *(uint8_t*)0x7fff001feebd = t236;
    *(uint8_t*)0x7fff001feebc = t237;
    *(uint8_t*)0x7fff001feebb = t238;
    *(uint8_t*)0x7fff001feeba = t239;
    *(uint8_t*)0x7fff001feeb9 = t240;
    *(uint64_t*)0x7fff001feeb8 = v6443;

    // 0x180ffb4be: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6675;

    // 0x180ffb52c: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t241;
    *(uint8_t*)0x7fff001feee6 = t242;
    *(uint8_t*)0x7fff001feee5 = t243;
    *(uint8_t*)0x7fff001feee4 = t244;
    *(uint8_t*)0x7fff001feee3 = t245;
    *(uint8_t*)0x7fff001feee2 = t246;
    *(uint8_t*)0x7fff001feee1 = t247;
    *(uint64_t*)0x7fff001feee0 = v6820;

    // 0x180ffb55b: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t248;
    *(uint8_t*)0x7fff001fef0e = t249;
    *(uint8_t*)0x7fff001fef0d = t250;
    *(uint8_t*)0x7fff001fef0c = t251;
    *(uint8_t*)0x7fff001fef0b = t252;
    *(uint8_t*)0x7fff001fef0a = t253;
    *(uint8_t*)0x7fff001fef09 = t254;
    *(uint64_t*)0x7fff001fef08 = v6905;

    // 0x180ffb5ad: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t255;
    *(uint8_t*)0x7fff001fef36 = t256;
    *(uint8_t*)0x7fff001fef35 = t257;
    *(uint8_t*)0x7fff001fef34 = t258;
    *(uint8_t*)0x7fff001fef33 = t259;
    *(uint8_t*)0x7fff001fef32 = t260;
    *(uint8_t*)0x7fff001fef31 = t261;
    *(uint64_t*)0x7fff001fef30 = v7004;

    // 0x180ffb5dd: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7061;

    // 0x180ffb601: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xce;
    *(uint8_t*)0x7fff001fefde = 0xc7;
    *(uint8_t*)0x7fff001fefdd = 0xca;
    *(uint8_t*)0x7fff001fefdc = 0x78;
    *(uint8_t*)0x7fff001fefdb = 0x63;
    *(uint8_t*)0x7fff001fefda = 0xea;
    *(uint8_t*)0x7fff001fefd9 = 0x6;
    *(uint64_t*)0x7fff001fefd8 = v7100;

    // 0x1803c322a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x1803c322f;

    // 0x1803c3237: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1803c323c;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t262;
    *(uint8_t*)0x7fff001feff6 = t263;
    *(uint8_t*)0x7fff001feff5 = t264;
    *(uint8_t*)0x7fff001feff4 = t265;
    *(uint8_t*)0x7fff001feff3 = t266;
    *(uint8_t*)0x7fff001feff2 = t267;
    *(uint8_t*)0x7fff001feff1 = t268;
    *(uint64_t*)0x7fff001feff0 = v7261;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t269;
    *(uint8_t*)0x7fff001fefee = t270;
    *(uint8_t*)0x7fff001fefed = t271;
    *(uint8_t*)0x7fff001fefec = t272;
    *(uint8_t*)0x7fff001fefeb = t273;
    *(uint8_t*)0x7fff001fefea = t274;
    *(uint8_t*)0x7fff001fefe9 = t275;
    *(uint64_t*)0x7fff001fefe8 = v7219;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t276;
    *(uint8_t*)0x7fff001fefe6 = t277;
    *(uint8_t*)0x7fff001fefe5 = t278;
    *(uint8_t*)0x7fff001fefe4 = t279;
    *(uint8_t*)0x7fff001fefe3 = t280;
    *(uint8_t*)0x7fff001fefe2 = t281;
    *(uint8_t*)0x7fff001fefe1 = t282;
    *(uint64_t*)0x7fff001fefe0 = v7253;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7247;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t283;
```

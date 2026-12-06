# Devirtualized pseudocode — chain driver_1404410fa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404410fa` |
| seed | `0xce82aa68b23972f7` |
| insns_emulated | `4000` |
| expected_insns | `1410` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ceeb2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1377 |
| raw mem_writes | 6299 |
| stmts after lifting | 7676 |
| constant-only writes before fold | 6764 |
| constant-only writes after fold  | 6764 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 5985 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ceeb4
```

## CSE common sub-expressions

```
    t1 = (v5784 ^ v5780)
    t2 = (v5786 * v5780)
    t3 = (v5797 >> 0x3c)
    t4 = (v5806 >> 0x20)
    t5 = (v5808 >> (zext<64>(extract<7:0>(v5799)) & 0x3f))
    t6 = (v5815 ^ v5793)
    t7 = (v5842 * v5780)
    t8 = (v5855 ^ v5853)
    t9 = (v5857 * v5853)
   t10 = (v5868 >> 0x3c)
   t11 = (v5877 >> 0x20)
   t12 = (v5879 >> (zext<64>(extract<7:0>(v5870)) & 0x3f))
   t13 = (v5886 ^ v5864)
   t14 = (v5893 * v5853)
   t15 = (v5900 ^ v5849)
   t16 = (v5911 ^ v5904)
   t17 = (v5922 ^ v5920)
   t18 = (v5924 * v5920)
   t19 = (v5935 >> 0x3c)
   t20 = (v5944 >> 0x20)
   t21 = (v5946 >> (zext<64>(extract<7:0>(v5937)) & 0x3f))
   t22 = (v5953 ^ v5931)
   t23 = (v5960 * v5920)
   t24 = (v5967 ^ v5849)
   t25 = (v5978 ^ v5971)
   t26 = (v5782 ^ v5987)
   t27 = (v5989 * v5987)
   t28 = (v6000 >> 0x3c)
   t29 = (v6009 >> 0x20)
   t30 = (v6011 >> (zext<64>(extract<7:0>(v6002)) & 0x3f))
   t31 = (v5980 | v5913)
   t32 = (v6018 ^ v5996)
   t33 = (v6032 * v5987)
   t34 = (v6039 ^ v5849)
   t35 = (v6050 ^ v6043)
   t36 = (v6052 | v6025)
   t37 = concat(0x0, ((v6080 == 0) ? 0x1 : 0x0))
   t38 = (v6106 * v3005)
   t39 = (v6114 ^ v6112)
   t40 = (v6118 * v6112)
   t41 = (v6129 >> 0x3c)
   t42 = (v6138 >> 0x20)
   t43 = (v6140 >> (zext<64>(extract<7:0>(v6131)) & 0x3f))
   t44 = (v6147 ^ v6125)
   t45 = (v6163 ^ v6161)
   t46 = (v6167 * v6161)
   t47 = (v6178 >> 0x3c)
   t48 = (v6187 >> 0x20)
   t49 = (v6189 >> (zext<64>(extract<7:0>(v6180)) & 0x3f))
   t50 = (v6154 * v6112)
   t51 = (v6196 ^ v6174)
   t52 = (v6207 * v6161)
   t53 = (v6214 ^ v6203)
   t54 = concat(0x0, ((v6280 == 1) ? 0x1 : 0x0))
   t55 = (v6286 ^ v6284)
   t56 = (v6290 * v6284)
   t57 = (v6301 >> 0x3c)
   t58 = (v6310 >> 0x20)
   t59 = (v6312 >> (zext<64>(extract<7:0>(v6303)) & 0x3f))
   t60 = (v6319 ^ v6297)
   t61 = (v6326 * v6284)
   t62 = (v6333 ^ v6203)
   t63 = concat(0x0, ((v6366 == 1) ? 0x1 : 0x0))
   t64 = (v6372 ^ v6370)
   t65 = (v6385 * v6370)
   t66 = (v6396 >> 0x3c)
   t67 = (v6405 >> 0x20)
   t68 = (v6407 >> (zext<64>(extract<7:0>(v6398)) & 0x3f))
   t69 = (v6414 ^ v6392)
   t70 = (v6421 * v6370)
   t71 = (v6428 ^ v6203)
   t72 = concat(0x0, ((v6447 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v6468)
   t74 = (v6480 ^ v6478)
   t75 = (v6482 * v6478)
   t76 = (v6493 >> 0x3c)
   t77 = (v6502 >> 0x20)
   t78 = (v6504 >> (zext<64>(extract<7:0>(v6495)) & 0x3f))
   t79 = (v6511 ^ v6489)
   t80 = (v6536 * v6478)
   t81 = (v6543 ^ v6203)
   t82 = (v6583 + v6575)
   t83 = (v7717 - v7721)
   t84 = (v7723 + v7731)
   t85 = (v7743 - v7721)
   t86 = (v7763 + v7755)
   t87 = (v7787 * v7721)
   t88 = (v7819 + v7731)
   t89 = (v7988 * v7962)
   t90 = (v8022 * v7962)
   t91 = (v7962 * v7974)
   t92 = (v8989 - v8770)
   t93 = (v9085 + v6547)
   t94 = (v9231 - v8821)
   t95 = (v9325 - v9327)
   t96 = extract<63:56>(v2048)
   t97 = extract<55:48>(v2048)
   t98 = extract<47:40>(v2048)
   t99 = extract<39:32>(v2048)
  t100 = extract<31:24>(v2048)
  t101 = extract<23:16>(v2048)
  t102 = extract<15:8>(v2048)
  t103 = extract<63:56>(v2050)
  t104 = extract<55:48>(v2050)
  t105 = extract<47:40>(v2050)
  t106 = extract<39:32>(v2050)
  t107 = extract<31:24>(v2050)
  t108 = extract<23:16>(v2050)
  t109 = extract<15:8>(v2050)
  t110 = extract<63:56>(v2054)
  t111 = extract<55:48>(v2054)
  t112 = extract<47:40>(v2054)
  t113 = extract<39:32>(v2054)
  t114 = extract<31:24>(v2054)
  t115 = extract<23:16>(v2054)
  t116 = extract<15:8>(v2054)
  t117 = extract<63:56>(v2058)
  t118 = extract<55:48>(v2058)
  t119 = extract<47:40>(v2058)
  t120 = extract<39:32>(v2058)
  t121 = extract<31:24>(v2058)
  t122 = extract<23:16>(v2058)
  t123 = extract<15:8>(v2058)
  t124 = extract<63:56>(v2056)
  t125 = extract<55:48>(v2056)
  t126 = extract<47:40>(v2056)
  t127 = extract<39:32>(v2056)
  t128 = extract<31:24>(v2056)
  t129 = extract<23:16>(v2056)
  t130 = extract<15:8>(v2056)
  t131 = extract<63:56>(v2051)
  t132 = extract<55:48>(v2051)
  t133 = extract<47:40>(v2051)
  t134 = extract<39:32>(v2051)
  t135 = extract<31:24>(v2051)
  t136 = extract<23:16>(v2051)
  t137 = extract<15:8>(v2051)
  t138 = extract<63:56>(v2053)
  t139 = extract<55:48>(v2053)
  t140 = extract<47:40>(v2053)
  t141 = extract<39:32>(v2053)
  t142 = extract<31:24>(v2053)
  t143 = extract<23:16>(v2053)
  t144 = extract<15:8>(v2053)
  t145 = extract<63:56>(v2055)
  t146 = extract<55:48>(v2055)
  t147 = extract<47:40>(v2055)
  t148 = extract<39:32>(v2055)
  t149 = extract<31:24>(v2055)
  t150 = extract<23:16>(v2055)
  t151 = extract<15:8>(v2055)
  t152 = extract<63:56>(v2057)
  t153 = extract<55:48>(v2057)
  t154 = extract<47:40>(v2057)
  t155 = extract<39:32>(v2057)
  t156 = extract<31:24>(v2057)
  t157 = extract<23:16>(v2057)
  t158 = extract<15:8>(v2057)
  t159 = extract<63:56>(v2403)
  t160 = extract<55:48>(v2403)
  t161 = extract<47:40>(v2403)
  t162 = extract<39:32>(v2403)
  t163 = extract<31:24>(v2403)
  t164 = extract<23:16>(v2403)
  t165 = extract<15:8>(v2403)
  t166 = extract<63:56>(v2059)
  t167 = extract<55:48>(v2059)
  t168 = extract<47:40>(v2059)
  t169 = extract<39:32>(v2059)
  t170 = extract<31:24>(v2059)
  t171 = extract<23:16>(v2059)
  t172 = extract<15:8>(v2059)
  t173 = extract<63:56>(v2049)
  t174 = extract<55:48>(v2049)
  t175 = extract<47:40>(v2049)
  t176 = extract<39:32>(v2049)
  t177 = extract<31:24>(v2049)
  t178 = extract<23:16>(v2049)
  t179 = extract<15:8>(v2049)
  t180 = extract<63:56>(v2805)
  t181 = extract<55:48>(v2805)
  t182 = extract<47:40>(v2805)
  t183 = extract<39:32>(v2805)
  t184 = extract<31:24>(v2805)
  t185 = extract<23:16>(v2805)
  t186 = extract<15:8>(v2805)
  t187 = extract<63:56>(v2818)
  t188 = extract<55:48>(v2818)
  t189 = extract<47:40>(v2818)
  t190 = extract<39:32>(v2818)
  t191 = extract<31:24>(v2818)
  t192 = extract<23:16>(v2818)
  t193 = extract<15:8>(v2818)
  t194 = extract<63:56>(v2831)
  t195 = extract<55:48>(v2831)
  t196 = extract<47:40>(v2831)
  t197 = extract<39:32>(v2831)
  t198 = extract<31:24>(v2831)
  t199 = extract<23:16>(v2831)
  t200 = extract<15:8>(v2831)
  t201 = extract<63:56>(v2966)
  t202 = extract<55:48>(v2966)
  t203 = extract<47:40>(v2966)
  t204 = extract<39:32>(v2966)
  t205 = extract<31:24>(v2966)
  t206 = extract<23:16>(v2966)
  t207 = extract<15:8>(v2966)
  t208 = extract<63:56>(v2992)
  t209 = extract<55:48>(v2992)
  t210 = extract<47:40>(v2992)
  t211 = extract<39:32>(v2992)
  t212 = extract<31:24>(v2992)
  t213 = extract<23:16>(v2992)
  t214 = extract<15:8>(v2992)
  t215 = extract<63:56>(v3005)
  t216 = extract<55:48>(v3005)
  t217 = extract<47:40>(v3005)
  t218 = extract<39:32>(v3005)
  t219 = extract<31:24>(v3005)
  t220 = extract<23:16>(v3005)
  t221 = extract<15:8>(v3005)
  t222 = (v6258 - v6265)
  t223 = (v6344 - v6351)
  t224 = extract<63:56>(v6165)
  t225 = extract<55:48>(v6165)
  t226 = extract<47:40>(v6165)
  t227 = extract<39:32>(v6165)
  t228 = extract<31:24>(v6165)
  t229 = extract<23:16>(v6165)
  t230 = extract<15:8>(v6165)
  t231 = (v6432 - v6439)
  t232 = (extract<31:0>(v6466) & extract<31:0>(v6368))
  t233 = extract<63:56>(v6547)
  t234 = extract<55:48>(v6547)
  t235 = extract<47:40>(v6547)
  t236 = extract<39:32>(v6547)
  t237 = extract<31:24>(v6547)
  t238 = extract<23:16>(v6547)
  t239 = extract<15:8>(v6547)
  t240 = extract<63:56>(v7939)
  t241 = extract<55:48>(v7939)
  t242 = extract<47:40>(v7939)
  t243 = extract<39:32>(v7939)
  t244 = extract<31:24>(v7939)
  t245 = extract<23:16>(v7939)
  t246 = extract<15:8>(v7939)
  t247 = extract<63:56>(v8164)
  t248 = extract<55:48>(v8164)
  t249 = extract<47:40>(v8164)
  t250 = extract<39:32>(v8164)
  t251 = extract<31:24>(v8164)
  t252 = extract<23:16>(v8164)
  t253 = extract<15:8>(v8164)
  t254 = extract<63:56>(v10042)
  t255 = extract<55:48>(v10042)
  t256 = extract<47:40>(v10042)
  t257 = extract<39:32>(v10042)
  t258 = extract<31:24>(v10042)
  t259 = extract<23:16>(v10042)
  t260 = extract<15:8>(v10042)
  t261 = extract<63:56>(v10072)
  t262 = extract<55:48>(v10072)
  t263 = extract<47:40>(v10072)
  t264 = extract<39:32>(v10072)
  t265 = extract<31:24>(v10072)
  t266 = extract<23:16>(v10072)
  t267 = extract<15:8>(v10072)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14245cbe7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413562f3: mov rbp, rsp
    rbp = v2770;

    // 0x1413562fd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141356308: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141356311: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14135631d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141356326: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14135632e: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141356357: mov r10, r8
    r10 = v2874;

    // 0x141356361: mov rdx, rcx
    rdx = v2878;

    // 0x141356364: mov r9, rcx
    r9 = v2878;

    // 0x14135636a: mov rcx, rdx
    rcx = v2884;

    // 0x14135636d: mov r8, rdx
    r8 = v2884;

    // 0x141356380: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14135639f: add rax, rdx
    rax = v2933;

    // 0x1413563bc: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1413563da: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1413563e9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141356410: mov rcx, r8
    rcx = v2894;

    // 0x14135642a: add rax, rdx
    rax = v3072;

    // 0x141356448: mov rcx, r8
    rcx = v2894;

    // 0x141356462: add rax, rdx
    rax = v3142;

    // 0x141356480: mov rcx, r8
    rcx = v2894;

    // 0x14135649a: add rax, rdx
    rax = v3212;

    // 0x1413564b8: mov rcx, r8
    rcx = v2894;

    // 0x1413564d2: add rax, rdx
    rax = v3282;

    // 0x14135650a: mov rcx, r8
    rcx = v2894;

    // 0x141356524: add rax, rdx
    rax = v3363;

    // 0x141356571: mov rcx, r8
    rcx = v2894;

    // 0x14135658b: add rax, rdx
    rax = v3477;

    // 0x1413565b7: mov rcx, r8
    rcx = v2894;

    // 0x1413565ce: mov r8, r10
    r8 = v2876;

    // 0x1413565d8: add rax, rdx
    rax = v3563;

    // 0x1413565ed: mov rcx, rdi
    rcx = v2844;

    // 0x141356664: mov r11, rsi
    r11 = v3729;

    // 0x141356667: xor r11, r10
    r11 = v3731;

    // 0x14135666e: mov rcx, r11
    rcx = v3742;

    // 0x141356675: mov rdi, r11
    rdi = v3742;

    // 0x14135668c: mov rbx, rsi
    rbx = v3729;

    // 0x14135668f: xor rbx, r11
    rbx = v3778;

    // 0x141356696: mov rcx, rbx
    rcx = v3789;

    // 0x14135669d: mov r14, rbx
    r14 = v3789;

    // 0x1413566d5: mov rbx, rsi
    rbx = v3729;

    // 0x1413566d8: xor rbx, r11
    rbx = v3869;

    // 0x1413566df: mov rcx, rbx
    rcx = v3880;

    // 0x1413566e6: mov r14, rbx
    r14 = v3880;

    // 0x141356723: mov r14, rsi
    r14 = v3729;

    // 0x141356726: xor r14, rbx
    r14 = v3965;

    // 0x14135672d: mov rcx, r14
    rcx = v3976;

    // 0x141356734: mov r15, r14
    r15 = v3976;

    // 0x141356778: mov r11, rsi
    r11 = v3729;

    // 0x14135677b: xor r11, r10
    r11 = v4071;

    // 0x141356782: mov rcx, r11
    rcx = v4082;

    // 0x141356789: mov rdi, r11
    rdi = v4082;

    // 0x14135679d: mov r15, rsi
    r15 = v3729;

    // 0x1413567a0: xor r15, r14
    r15 = v4111;

    // 0x1413567a7: mov rcx, r15
    rcx = v4122;

    // 0x1413567b2: mov r12, r15
    r12 = v4122;

    // 0x1413567ec: mov r14, rsi
    r14 = v3729;

    // 0x1413567ef: xor r14, r10
    r14 = v4207;

    // 0x1413567f6: mov rcx, r14
    rcx = v4218;

    // 0x1413567fd: mov r15, r14
    r15 = v4218;

    // 0x141356830: mov r14, rsi
    r14 = v3729;

    // 0x141356833: xor r14, r10
    r14 = v4288;

    // 0x14135683a: mov rcx, r14
    rcx = v4299;

    // 0x141356841: mov r15, r14
    r15 = v4299;

    // 0x141356848: shr r15, cl
    r15 = v4314;

    // 0x14135687c: or rcx, rbx
    rcx = v4069;

    // 0x14135687f: imul rcx, rdx
    rcx = v3704;

    // 0x141356883: mov r11, qword ptr [rbp - 0x18]
    r11 = v3607;

    // 0x1413568b7: mov rax, qword ptr [rbp - 0x10]
    rax = v3856;

    // 0x1413568d4: mov r9, qword ptr [rbp - 0x28]
    r9 = v2846;

    // 0x1413568fc: mov r13, rsi
    r13 = v3729;

    // 0x1413568ff: xor r13, rdi
    r13 = v4528;

    // 0x141356906: mov rcx, r13
    rcx = v4539;

    // 0x14135690d: mov r15, r13
    r15 = v4539;

    // 0x141356924: mov rdx, rsi
    rdx = v3729;

    // 0x141356927: xor rdx, r13
    rdx = v4575;

    // 0x14135692e: mov rcx, rdx
    rcx = v4586;

    // 0x141356935: mov rax, rdx
    rax = v4586;

    // 0x141356977: mov rax, rsi
    rax = v3729;

    // 0x141356982: mov rdi, rax
    rdi = v4683;

    // 0x1413569e6: mov r14, r9
    r14 = v4490;

    // 0x1413569e9: mov rsi, qword ptr [rbp - 8]
    rsi = v3675;

    // 0x1413569fa: mov rax, qword ptr [rbp - 0x58]
    rax = v3581;

    // 0x1413569fe: mov r11, rax
    r11 = v4869;

    // 0x141356a01: xor r11, rdi
    r11 = v4867;

    // 0x141356a08: mov rcx, r11
    rcx = v4880;

    // 0x141356a0f: mov r10, r11
    r10 = v4880;

    // 0x141356a37: mov rdi, rax
    rdi = v4869;

    // 0x141356a3a: xor rdi, rsi
    rdi = v4930;

    // 0x141356a41: mov rcx, rdi
    rcx = v4941;

    // 0x141356a48: mov r11, rdi
    r11 = v4941;

    // 0x141356a66: mov rdi, rax
    rdi = v4869;

    // 0x141356a69: xor rdi, rsi
    rdi = v4988;

    // 0x141356a70: mov rcx, rdi
    rcx = v4999;

    // 0x141356a77: mov r15, rdi
    r15 = v4999;

    // 0x141356a7e: shr r15, cl
    r15 = v5014;

    // 0x141356aa5: mov r8, qword ptr [rbp - 0x20]
    r8 = v2876;

    // 0x141356aa9: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4509;

    // 0x141356acc: xor rax, rsi
    rax = v5092;

    // 0x141356ad3: mov rcx, rax
    rcx = v5101;

    // 0x141356ada: mov rdi, rax
    rdi = v5101;

    // 0x141356b2b: sub rax, r13
    rax = v5199;

    // 0x141356b3b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2844;

    // 0x141356b42: add rbx, r13
    rbx = v5227;

    // 0x141356b49: add rbx, rcx
    rbx = v5235;

    // 0x141356b74: mov rbx, qword ptr [rbp - 8]
    rbx = v3675;

    // 0x141356b87: sub rcx, rsi
    rcx = v5282;

    // 0x141356b8d: add rdx, rsi
    rdx = v5302;

    // 0x141356b94: add rdx, rcx
    rdx = v5310;

    // 0x141356ba1: mov rsi, r14
    rsi = v4855;

    // 0x141356bc8: mov rcx, rbx
    rcx = v5278;

    // 0x141356be5: mov r13, rax
    r13 = v5257;

    // 0x141356be8: xor r13, r15
    r13 = v5388;

    // 0x141356bef: mov rcx, r13
    rcx = v5399;

    // 0x141356bf6: mov r9, r13
    r9 = v5399;

    // 0x141356c0a: mov r8, rax
    r8 = v5257;

    // 0x141356c0d: xor r8, rsi
    r8 = v5428;

    // 0x141356c14: mov rcx, r8
    rcx = v5439;

    // 0x141356c1b: mov rdi, r8
    rdi = v5439;

    // 0x141356c54: mov r9, rax
    r9 = v5257;

    // 0x141356c57: xor r9, r8
    r9 = v5506;

    // 0x141356c5e: mov rcx, r9
    rcx = v5528;

    // 0x141356c65: mov r15, r9
    r15 = v5528;

    // 0x141356c89: or rcx, rsi
    rcx = v5499;

    // 0x141356c9a: mov r8, rax
    r8 = v5257;

    // 0x141356c9d: xor r8, rsi
    r8 = v5600;

    // 0x141356ca4: mov rcx, r8
    rcx = v5611;

    // 0x141356cab: mov r15, r8
    r15 = v5611;

    // 0x141356cff: mov r8, qword ptr [rbp - 0x58]
    r8 = v3581;

    // 0x141356d03: xor r8, rsi
    r8 = v5715;

    // 0x141356d0a: mov rcx, r8
    rcx = v5726;

    // 0x141356d11: mov r9, r8
    r9 = v5726;

    // 0x141356d1b: imul rbx, r12
    rbx = v5380;

    // 0x141356d29: mov rbx, r9
    rbx = v5774;

    // 0x141356d36: mov rax, qword ptr [rbp - 0x38]
    rax = v2831;

    // 0x141356d3a: mov r9, rax
    r9 = v5782;

    // 0x141356d3d: xor r9, rsi
    r9 = t1;

    // 0x141356d40: imul r9, rsi
    r9 = t2;

    // 0x141356d44: mov rcx, r9
    rcx = v5793;

    // 0x141356d47: shr rcx, 0x3c
    rcx = t3;

    // 0x141356d4b: mov r8, r9
    r8 = v5793;

    // 0x141356d4e: shr r8, 0x20
    r8 = t4;

    // 0x141356d52: shr r8, cl
    r8 = t5;

    // 0x141356d58: mov r14, rbx
    r14 = v5822;

    // 0x141356d62: xor r8, r9
    r8 = t6;

    // 0x141356d65: imul r8, rsi
    r8 = t7;

    // 0x141356d73: mov r9, rax
    r9 = v5782;

    // 0x141356d76: xor r9, rsi
    r9 = t8;

    // 0x141356d79: imul r9, rsi
    r9 = t9;

    // 0x141356d7d: mov rcx, r9
    rcx = v5864;

    // 0x141356d80: shr rcx, 0x3c
    rcx = t10;

    // 0x141356d84: mov r10, r9
    r10 = v5864;

    // 0x141356d87: shr r10, 0x20
    r10 = t11;

    // 0x141356d8b: shr r10, cl
    r10 = t12;

    // 0x141356d8e: xor r10, r9
    r10 = t13;

    // 0x141356d91: imul r10, rsi
    r10 = t14;

    // 0x141356d95: xor r10, r8
    r10 = t15;

    // 0x141356da2: xor r9, r10
    r9 = t16;

    // 0x141356daf: mov r10, rax
    r10 = v5782;

    // 0x141356db2: xor r10, rsi
    r10 = t17;

    // 0x141356db5: imul r10, rsi
    r10 = t18;

    // 0x141356db9: mov rcx, r10
    rcx = v5931;

    // 0x141356dbc: shr rcx, 0x3c
    rcx = t19;

    // 0x141356dc0: mov rbx, r10
    rbx = v5931;

    // 0x141356dc3: shr rbx, 0x20
    rbx = t20;

    // 0x141356dc7: shr rbx, cl
    rbx = t21;

    // 0x141356dca: xor rbx, r10
    rbx = t22;

    // 0x141356dcd: imul rbx, rsi
    rbx = t23;

    // 0x141356dd1: xor rbx, r8
    rbx = t24;

    // 0x141356dde: xor r10, rbx
    r10 = t25;

    // 0x141356deb: xor rax, rsi
    rax = t26;

    // 0x141356dee: imul rax, rsi
    rax = t27;

    // 0x141356df2: mov rcx, rax
    rcx = v5996;

    // 0x141356df5: shr rcx, 0x3c
    rcx = t28;

    // 0x141356df9: mov rbx, rax
    rbx = v5996;

    // 0x141356dfc: shr rbx, 0x20
    rbx = t29;

    // 0x141356e00: shr rbx, cl
    rbx = t30;

    // 0x141356e03: or r10, r9
    r10 = t31;

    // 0x141356e06: xor rbx, rax
    rbx = t32;

    // 0x141356e09: imul rbx, rsi
    rbx = t33;

    // 0x141356e0d: xor rbx, r8
    rbx = t34;

    // 0x141356e1a: xor rcx, rbx
    rcx = t35;

    // 0x141356e1d: mov r13, qword ptr [rbp - 0x20]
    r13 = v2876;

    // 0x141356e32: or rcx, r10
    rcx = t36;

    // 0x141356e3a: setne cl
    rcx = t37;

    // 0x141356e40: mov rax, rcx
    rax = v6086;

    // 0x141356e51: imul rcx, qword ptr [rbp - 0x70]
    rcx = t38;

    // 0x141356e60: mov r10, rcx
    r10 = v6108;

    // 0x141356e63: mov rbx, rcx
    rbx = v6108;

    // 0x141356e66: xor r10, rsi
    r10 = t39;

    // 0x141356e69: imul r10, rsi
    r10 = t40;

    // 0x141356e6d: mov rcx, r10
    rcx = v6125;

    // 0x141356e70: shr rcx, 0x3c
    rcx = t41;

    // 0x141356e74: mov r9, r10
    r9 = v6125;

    // 0x141356e77: shr r9, 0x20
    r9 = t42;

    // 0x141356e7b: shr r9, cl
    r9 = t43;

    // 0x141356e7e: xor r9, r10
    r9 = t44;

    // 0x141356e8b: mov r11, rbx
    r11 = v6116;

    // 0x141356e8e: mov r15, rbx
    r15 = v6116;

    // 0x141356e91: xor r11, r10
    r11 = t45;

    // 0x141356e94: imul r11, r10
    r11 = t46;

    // 0x141356e98: mov rcx, r11
    rcx = v6174;

    // 0x141356e9b: shr rcx, 0x3c
    rcx = t47;

    // 0x141356e9f: mov r14, r11
    r14 = v6174;

    // 0x141356ea2: shr r14, 0x20
    r14 = t48;

    // 0x141356ea6: shr r14, cl
    r14 = t49;

    // 0x141356ea9: imul r9, rsi
    r9 = t50;

    // 0x141356ead: xor r14, r11
    r14 = t51;

    // 0x141356eb0: imul r14, r10
    r14 = t52;

    // 0x141356ec8: sub rsi, r8
    rsi = v6231;

    // 0x141356ed9: xor r14, r9
    r14 = t53;

    // 0x141356eeb: sete bl
    rbx = t54;

    // 0x141356ef8: mov r11, r15
    r11 = v6165;

    // 0x141356efb: mov rax, r15
    rax = v6165;

    // 0x141356efe: xor r11, r10
    r11 = t55;

    // 0x141356f01: imul r11, r10
    r11 = t56;

    // 0x141356f05: mov rcx, r11
    rcx = v6297;

    // 0x141356f08: shr rcx, 0x3c
    rcx = t57;

    // 0x141356f0c: mov r14, r11
    r14 = v6297;

    // 0x141356f0f: shr r14, 0x20
    r14 = t58;

    // 0x141356f13: shr r14, cl
    r14 = t59;

    // 0x141356f16: xor r14, r11
    r14 = t60;

    // 0x141356f19: imul r14, r10
    r14 = t61;

    // 0x141356f20: xor r14, r9
    r14 = t62;

    // 0x141356f33: sete r10b
    r10 = t63;

    // 0x141356f41: mov r14, r15
    r14 = v6165;

    // 0x141356f4b: xor r14, r11
    r14 = t64;

    // 0x141356f4e: imul r14, r11
    r14 = t65;

    // 0x141356f52: mov rcx, r14
    rcx = v6392;

    // 0x141356f55: shr rcx, 0x3c
    rcx = t66;

    // 0x141356f59: mov r15, r14
    r15 = v6392;

    // 0x141356f5c: shr r15, 0x20
    r15 = t67;

    // 0x141356f60: shr r15, cl
    r15 = t68;

    // 0x141356f63: xor r15, r14
    r15 = t69;

    // 0x141356f66: imul r15, r11
    r15 = t70;

    // 0x141356f6a: xor r15, r9
    r15 = t71;

    // 0x141356f90: sete cl
    rcx = t72;

    // 0x141356f93: and ecx, r10d
    rcx = t73;

    // 0x141356f96: mov r11, rcx
    r11 = v6469;

    // 0x141356fa3: mov r10, rax
    r10 = v6288;

    // 0x141356fa6: xor r10, rdx
    r10 = t74;

    // 0x141356fa9: imul r10, rdx
    r10 = t75;

    // 0x141356fad: mov rcx, r10
    rcx = v6489;

    // 0x141356fb0: shr rcx, 0x3c
    rcx = t76;

    // 0x141356fb4: mov rax, r10
    rax = v6489;

    // 0x141356fb7: shr rax, 0x20
    rax = t77;

    // 0x141356fbb: shr rax, cl
    rax = t78;

    // 0x141356fc5: xor rax, r10
    rax = t79;

    // 0x141356fc8: imul rax, rdx
    rax = t80;

    // 0x141356fcc: xor rax, r9
    rax = t81;

    // 0x141356fd3: add rsi, r8
    rsi = v6218;

    // 0x141356fd6: mov rcx, rax
    rcx = v6547;

    // 0x141356fd9: sub rcx, rsi
    rcx = v6573;

    // 0x141356fe6: add r8, rcx
    r8 = t82;

    // 0x141356fe9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2805;

    // 0x141356fed: mov rax, qword ptr [rbp - 0x98]
    rax = v5257;

    // 0x141356ff4: sub rcx, rax
    rcx = v6593;

    // 0x141356ffc: add rcx, rax
    rcx = v6595;

    // 0x14135700d: xor rax, rdx
    rax = v6628;

    // 0x141357014: mov rcx, rax
    rcx = v6637;

    // 0x14135701b: mov r10, rax
    r10 = v6637;

    // 0x14135703a: sub r10, rsi
    r10 = v6677;

    // 0x14135703d: mov rax, r10
    rax = v6699;

    // 0x141357040: sub rax, r8
    rax = v6707;

    // 0x141357043: mov r14, r8
    r14 = v6695;

    // 0x141357053: mov r9, qword ptr [rbp - 0x10]
    r9 = v3856;

    // 0x141357068: mov r11, qword ptr [rbp - 0x80]
    r11 = v4683;

    // 0x14135706c: mov rdx, r11
    rdx = v6740;

    // 0x14135706f: xor rdx, rax
    rdx = v6738;

    // 0x141357076: mov rcx, rdx
    rcx = v6751;

    // 0x14135707d: mov r8, rdx
    r8 = v6751;

    // 0x141357092: mov r15, r12
    r15 = v5690;

    // 0x141357095: mov rcx, r13
    rcx = v6059;

    // 0x14135709f: mov rax, r8
    rax = v6791;

    // 0x1413570a2: mov rbx, r8
    rbx = v6791;

    // 0x1413570ac: sub rax, rsi
    rax = v6813;

    // 0x1413570af: sub rax, r14
    rax = v6828;

    // 0x1413570b2: sub rax, rdi
    rax = v6836;

    // 0x1413570ca: mov r12, r9
    r12 = v6731;

    // 0x1413570db: mov r9, r8
    r9 = v6898;

    // 0x1413570fc: mov rax, rbx
    rax = v6815;

    // 0x14135710c: sub rax, r14
    rax = v6950;

    // 0x14135710f: mov r8, r14
    r8 = v6717;

    // 0x141357112: sub rax, rdi
    rax = v6958;

    // 0x141357115: sub rax, r9
    rax = v6968;

    // 0x141357118: mov r14, r9
    r14 = v6902;

    // 0x141357136: mov rax, r11
    rax = v6740;

    // 0x141357143: xor rax, rbx
    rax = v7004;

    // 0x14135714a: mov rcx, rax
    rcx = v7013;

    // 0x141357151: mov r11, rax
    r11 = v7013;

    // 0x141357166: mov rcx, r12
    rcx = v6891;

    // 0x141357174: mov rcx, r11
    rcx = v7053;

    // 0x141357177: mov rdx, r11
    rdx = v7053;

    // 0x14135717e: sub rcx, rsi
    rcx = v7084;

    // 0x141357181: sub rcx, r8
    rcx = v7099;

    // 0x141357184: sub rcx, rdi
    rcx = v7107;

    // 0x141357187: sub rcx, r14
    rcx = v7115;

    // 0x14135718a: sub rcx, r9
    rcx = v7123;

    // 0x14135719a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2876;

    // 0x14135719e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4376;

    // 0x1413571c9: sub r10, r8
    r10 = v7212;

    // 0x1413571cc: sub r10, rdi
    r10 = v7220;

    // 0x1413571cf: sub r10, r14
    r10 = v7228;

    // 0x1413571d2: sub r10, r9
    r10 = v7236;

    // 0x1413571d5: sub r10, r11
    r10 = v7244;

    // 0x1413571e5: add rsi, qword ptr [rbp - 0xb8]
    rsi = v2792;

    // 0x1413571ec: add rsi, r8
    rsi = v7270;

    // 0x1413571ef: add rsi, rdi
    rsi = v7278;

    // 0x1413571f2: add rsi, r14
    rsi = v7286;

    // 0x1413571f5: add rsi, r9
    rsi = v7294;

    // 0x1413571f8: add rsi, r11
    rsi = v7302;

    // 0x14135720c: add rdx, rcx
    rdx = v7320;

    // 0x14135721d: mov r10, qword ptr [rbp - 0x100]
    r10 = v3716;

    // 0x141357224: mov rsi, r10
    rsi = v7353;

    // 0x14135722b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6609;

    // 0x14135722f: sub rsi, rcx
    rsi = v7357;

    // 0x141357232: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v6241;

    // 0x14135723d: add rsi, rcx
    rsi = v7361;

    // 0x14135724a: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4439;

    // 0x141357255: sub rcx, rsi
    rcx = v7389;

    // 0x14135726b: sub r10, rsi
    r10 = v7407;

    // 0x14135726e: sub r10, rcx
    r10 = v7411;

    // 0x141357275: mov r8, r11
    r8 = v7387;

    // 0x14135727c: sub r8, rsi
    r8 = v7433;

    // 0x14135727f: sub r8, rcx
    r8 = v7437;

    // 0x141357282: sub r8, r10
    r8 = v7445;

    // 0x14135728e: sub r11, rsi
    r11 = v7465;

    // 0x141357291: sub r11, rcx
    r11 = v7469;

    // 0x141357294: sub r11, r10
    r11 = v7477;

    // 0x141357297: sub r11, r8
    r11 = v7485;

    // 0x14135729f: mov r14, r11
    r14 = v7501;

    // 0x1413572a2: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4639;

    // 0x1413572ad: sub rdi, rsi
    rdi = v7509;

    // 0x1413572b0: sub rdi, rcx
    rdi = v7513;

    // 0x1413572b3: sub rdi, r10
    rdi = v7521;

    // 0x1413572b6: mov r11, r10
    r11 = v7427;

    // 0x1413572b9: sub rdi, r8
    rdi = v7529;

    // 0x1413572bc: sub rdi, r14
    rdi = v7539;

    // 0x1413572cc: mov rdi, r15
    rdi = v7507;

    // 0x1413572d3: mov r15, qword ptr [rbp - 0x20]
    r15 = v7153;

    // 0x1413572db: sub rdi, rsi
    rdi = v7567;

    // 0x1413572de: sub rdi, rcx
    rdi = v7577;

    // 0x1413572e1: sub rdi, r11
    rdi = v7585;

    // 0x1413572e4: sub rdi, r8
    rdi = v7593;

    // 0x1413572e7: sub rdi, r14
    rdi = v7601;

    // 0x1413572ea: sub rdi, r10
    rdi = v7609;

    // 0x1413572ed: mov r9, rdi
    r9 = v7617;

    // 0x1413572fd: add rcx, rsi
    rcx = v7377;

    // 0x141357300: add rcx, r11
    rcx = v7537;

    // 0x141357303: add rcx, r8
    rcx = v7461;

    // 0x141357306: add rcx, r14
    rcx = v7505;

    // 0x141357309: add rcx, r10
    rcx = v7573;

    // 0x141357310: add rcx, rdi
    rcx = v7677;

    // 0x141357313: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x141357328: mov rax, qword ptr [rbp - 0x48]
    rax = v2844;

    // 0x141357330: mov r11, qword ptr [rbp - 0x118]
    r11 = v2818;

    // 0x141357337: sub rcx, r11
    rcx = t83;

    // 0x141357344: lea rdi, [rcx + rsi]
    rdi = t84;

    // 0x141357348: mov r14, rbx
    r14 = v7371;

    // 0x14135735d: sub r8, r11
    r8 = t85;

    // 0x141357360: sub r8, rdi
    r8 = v7747;

    // 0x14135736d: add r9, r8
    r9 = t86;

    // 0x141357370: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6518;

    // 0x141357378: add r9, rdi
    r9 = v7737;

    // 0x141357385: imul rdi, r11
    rdi = t87;

    // 0x141357389: lea r8, [r9 + r11]
    r8 = v7721;

    // 0x14135738d: sub rdi, r9
    rdi = v7789;

    // 0x141357390: sub rcx, r9
    rcx = v7723;

    // 0x141357393: mov r10, qword ptr [rbp - 0x40]
    r10 = v6802;

    // 0x141357397: mov r9, r10
    r9 = v7811;

    // 0x14135739e: sub rcx, r9
    rcx = v7803;

    // 0x1413573a1: add rcx, rsi
    rcx = t88;

    // 0x1413573a4: add r8, r9
    r8 = v7793;

    // 0x1413573a7: sub rdi, r9
    rdi = v7795;

    // 0x1413573aa: mov rsi, rcx
    rsi = v7827;

    // 0x1413573ad: mov r11, qword ptr [rbp - 8]
    r11 = v6873;

    // 0x1413573b5: add r8, rsi
    r8 = v7835;

    // 0x1413573b8: sub rdi, rsi
    rdi = v7843;

    // 0x1413573bb: sub rcx, rsi
    rcx = v7827;

    // 0x1413573be: mov rsi, rdi
    rsi = v7867;

    // 0x1413573c1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7062;

    // 0x1413573c9: add r8, rsi
    r8 = v7859;

    // 0x1413573cc: sub rcx, rsi
    rcx = v7875;

    // 0x1413573cf: sub rdi, rsi
    rdi = v7867;

    // 0x1413573d6: add r8, rcx
    r8 = v7891;

    // 0x1413573d9: sub rdi, rcx
    rdi = v7907;

    // 0x1413573e0: add rdi, r8
    rdi = v7919;

    // 0x1413573e3: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x1413573eb: mov rcx, r14
    rcx = v7735;

    // 0x1413573ee: mov r9, qword ptr [rbp - 0x120]
    r9 = v2966;

    // 0x141357415: add rcx, r9
    rcx = v7962;

    // 0x141357422: imul r8, r9
    r8 = t89;

    // 0x141357426: add r8, rsi
    r8 = v7990;

    // 0x14135742d: add rcx, r8
    rcx = v7980;

    // 0x141357430: sub rsi, r8
    rsi = v7970;

    // 0x14135743d: imul r8, r9
    r8 = t90;

    // 0x141357441: imul r9, rdi
    r9 = t91;

    // 0x141357445: add r8, rsi
    r8 = v8024;

    // 0x141357448: add r9, rsi
    r9 = v8028;

    // 0x14135744b: mov rsi, r10
    rsi = v7811;

    // 0x141357452: add rcx, rsi
    rcx = v8006;

    // 0x141357455: sub r9, rsi
    r9 = v8040;

    // 0x141357458: sub r8, rsi
    r8 = v8032;

    // 0x14135745b: mov rsi, r9
    rsi = v8062;

    // 0x141357462: mov rdi, r11
    rdi = v7853;

    // 0x141357465: add rcx, rsi
    rcx = v8054;

    // 0x141357468: sub r8, rsi
    r8 = v8070;

    // 0x14135746b: sub r9, rsi
    r9 = v8062;

    // 0x14135746e: mov rsi, r8
    rsi = v8094;

    // 0x141357475: add rcx, rsi
    rcx = v8086;

    // 0x141357478: sub r9, rsi
    r9 = v8102;

    // 0x14135747b: sub r8, rsi
    r8 = v8094;

    // 0x141357482: add rcx, r9
    rcx = v8116;

    // 0x141357485: sub r8, r9
    r8 = v8132;

    // 0x14135748c: add r8, rcx
    r8 = v8144;

    // 0x141357496: mov r11, qword ptr [rbp - 0x128]
    r11 = v2951;

    // 0x14135749d: mov r8, qword ptr [rbp - 0x108]
    r8 = v3381;

    // 0x1413574b9: add r8, r11
    r8 = v8185;

    // 0x1413574bc: mov rax, qword ptr [rbp - 0xd8]
    rax = v6906;

    // 0x1413574d8: add r8, rcx
    r8 = v8209;

    // 0x1413574ef: sub rax, rcx
    rax = v8219;

    // 0x1413574f2: sub rax, rsi
    rax = v8265;

    // 0x1413574f5: sub r13, rsi
    r13 = v8253;

    // 0x141357500: sub rax, r8
    rax = v8273;

    // 0x141357506: mov r9, rax
    r9 = v8303;

    // 0x14135750d: sub r13, r8
    r13 = v8281;

    // 0x141357510: sub r13, r9
    r13 = v8317;

    // 0x141357516: add r11, qword ptr [rbp - 0x110]
    r11 = v3401;

    // 0x14135751d: add r11, rcx
    r11 = v8341;

    // 0x141357520: add r11, rsi
    r11 = v8349;

    // 0x141357523: add r11, r8
    r11 = v8357;

    // 0x141357526: sub rax, r9
    rax = v8303;

    // 0x141357529: add r11, r9
    r11 = v8365;

    // 0x14135752c: mov rcx, r13
    rcx = v8333;

    // 0x14135752f: mov r9, qword ptr [rbp - 0x10]
    r9 = v7062;

    // 0x141357537: sub rax, rcx
    rax = v8373;

    // 0x14135753a: sub r13, rcx
    r13 = v8333;

    // 0x14135753d: add r11, rcx
    r11 = v8381;

    // 0x141357544: sub r13, rax
    r13 = v8405;

    // 0x141357547: add r11, rax
    r11 = v8413;

    // 0x141357552: add r11, r13
    r11 = v8433;

    // 0x141357555: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2673;

    // 0x141357560: mov rax, r14
    rax = v7735;

    // 0x141357563: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2979;

    // 0x14135758a: add rax, rdi
    rax = v8479;

    // 0x14135759b: add rcx, rdx
    rcx = v8487;

    // 0x14135759e: mov r13, qword ptr [rbp - 0x38]
    r13 = v6518;

    // 0x1413575a6: add rax, rcx
    rax = v8521;

    // 0x1413575a9: sub rdx, rcx
    rdx = v8487;

    // 0x1413575be: add rcx, rdx
    rcx = v8533;

    // 0x1413575c1: add rdi, rdx
    rdi = v8533;

    // 0x1413575c8: add rax, r10
    rax = v8567;

    // 0x1413575cb: sub rdi, r10
    rdi = v8559;

    // 0x1413575ce: sub rcx, r10
    rcx = v8551;

    // 0x1413575d1: mov rdx, rdi
    rdx = v8579;

    // 0x1413575d9: add rax, rdx
    rax = v8597;

    // 0x1413575dc: sub rcx, rdx
    rcx = v8587;

    // 0x1413575df: sub rdi, rdx
    rdi = v8579;

    // 0x1413575e2: mov rdx, rcx
    rdx = v8609;

    // 0x1413575e9: add rax, rdx
    rax = v8627;

    // 0x1413575ec: sub rdi, rdx
    rdi = v8617;

    // 0x1413575ef: sub rcx, rdx
    rcx = v8609;

    // 0x1413575f2: mov rdx, rdi
    rdx = v8639;

    // 0x1413575f9: mov r11, r15
    r11 = v7571;

    // 0x1413575fc: add rax, rdx
    rax = v8657;

    // 0x1413575ff: sub rcx, rdx
    rcx = v8647;

    // 0x141357606: add rcx, rax
    rcx = v8663;

    // 0x141357610: mov r9, qword ptr [rbp - 0x58]
    r9 = v3581;

    // 0x141357654: mov r8, r9
    r8 = v8702;

    // 0x141357657: xor r8, rdi
    r8 = v8779;

    // 0x14135765e: mov rcx, r8
    rcx = v8790;

    // 0x141357665: mov rsi, r8
    rsi = v8790;

    // 0x14135768d: mov r8, r9
    r8 = v8702;

    // 0x141357690: xor r8, rdx
    r8 = v8840;

    // 0x141357697: mov rcx, r8
    rcx = v8851;

    // 0x14135769e: mov rdi, r8
    rdi = v8851;

    // 0x1413576d6: mov r8, qword ptr [rbp - 0x48]
    r8 = v2844;

    // 0x1413576da: mov rsi, r8
    rsi = v8919;

    // 0x14135770a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3005;

    // 0x14135770e: sub rcx, rax
    rcx = t92;

    // 0x141357711: mov r10, qword ptr [rbp - 0x18]
    r10 = v6086;

    // 0x141357719: add rcx, rax
    rcx = v8770;

    // 0x141357726: mov rax, qword ptr [rbp - 0xe8]
    rax = v6451;

    // 0x141357749: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2792;

    // 0x14135776c: sub rsi, rax
    rsi = v9029;

    // 0x14135777c: add rdx, qword ptr [rbp - 0x30]
    rdx = t93;

    // 0x141357787: mov r9, rbx
    r9 = v9112;

    // 0x141357791: sub rdi, r9
    rdi = v9126;

    // 0x141357794: mov rax, r13
    rax = v8519;

    // 0x1413577a9: mov rcx, r10
    rcx = v8999;

    // 0x1413577ba: lea r10, [r8 + r13]
    r10 = v9160;

    // 0x1413577c6: sub r8, r10
    r8 = v9156;

    // 0x1413577d3: add r10, r8
    r10 = v9187;

    // 0x1413577de: or rax, r14
    rax = v7735;

    // 0x1413577e8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2992;

    // 0x1413577ef: sub rcx, r15
    rcx = t94;

    // 0x1413577f2: add r15, r12
    r15 = v8821;

    // 0x1413577f5: sub rcx, r12
    rcx = v9233;

    // 0x1413577f8: mov r12, qword ptr [rbp - 8]
    r12 = v6873;

    // 0x1413577fc: or rax, r12
    rax = v9257;

    // 0x1413577ff: or rax, r11
    rax = v8661;

    // 0x141357802: mov r11, qword ptr [rbp - 0x40]
    r11 = v6802;

    // 0x141357806: or rax, r11
    rax = v9273;

    // 0x141357809: mov r14, qword ptr [rbp - 0x60]
    r14 = v7184;

    // 0x14135780d: or rax, r14
    rax = v9282;

    // 0x141357810: mov r10, qword ptr [rbp - 0x10]
    r10 = v7062;

    // 0x141357814: or rax, r10
    rax = v9291;

    // 0x14135781b: add rcx, r15
    rcx = v9241;

    // 0x14135781e: mov r15, qword ptr [rbp - 0x68]
    r15 = v2673;

    // 0x141357829: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6165;

    // 0x141357830: mov rax, qword ptr [rbp - 0x70]
    rax = v9005;

    // 0x141357834: sub rcx, rax
    rcx = t95;

    // 0x141357837: sub rcx, r9
    rcx = v9329;

    // 0x14135783a: sub rcx, rdi
    rcx = v9337;

    // 0x14135783d: add rdi, r9
    rdi = v9122;

    // 0x141357840: sub rbx, rdi
    rbx = v9112;

    // 0x141357843: add rdi, rax
    rdi = v9327;

    // 0x141357846: mov rax, rcx
    rax = v9345;

    // 0x141357849: mov r9, r11
    r9 = v9273;

    // 0x141357850: sub rbx, rax
    rbx = v9361;

    // 0x141357853: sub rcx, rax
    rcx = v9345;

    // 0x141357856: add rdi, rax
    rdi = v9369;

    // 0x141357859: mov rax, rbx
    rax = v9385;

    // 0x141357860: sub rcx, rax
    rcx = v9393;

    // 0x141357863: sub rbx, rax
    rbx = v9385;

    // 0x141357866: add rdi, rax
    rdi = v9401;

    // 0x141357869: mov rax, rcx
    rax = v9415;

    // 0x141357870: sub rbx, rax
    rbx = v9423;

    // 0x141357873: sub rcx, rax
    rcx = v9415;

    // 0x141357876: add rdi, rax
    rdi = v9431;

    // 0x141357879: mov r12, qword ptr [rbp - 0x20]
    r12 = v7153;

    // 0x141357881: sub rcx, rbx
    rcx = v9453;

    // 0x141357884: add rdi, rbx
    rdi = v9461;

    // 0x14135788b: add rdi, rcx
    rdi = v9483;

    // 0x141357895: mov rbx, r15
    rbx = v9312;

    // 0x141357898: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6677;

    // 0x1413578a2: mov rax, rcx
    rax = v9518;

    // 0x1413578a5: mov r11, rcx
    r11 = v9518;

    // 0x1413578a8: sub rax, rdx
    rax = v9526;

    // 0x1413578d1: sub rsi, rdi
    rsi = v9075;

    // 0x1413578d7: mov r14, qword ptr [rbp - 8]
    r14 = v6873;

    // 0x1413578df: mov r9, qword ptr [rbp - 0x90]
    r9 = v6935;

    // 0x1413578e6: sub r9, rdi
    r9 = v9586;

    // 0x1413578ec: sub r9, rax
    r9 = v9596;

    // 0x1413578ef: mov r10, r9
    r10 = v9604;

    // 0x141357903: mov r15, qword ptr [rbp - 0x10]
    r15 = v7062;

    // 0x14135790b: sub rsi, rax
    rsi = v9624;

    // 0x14135790e: sub rsi, r9
    rsi = v9638;

    // 0x14135791e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7193;

    // 0x141357925: sub rsi, rdi
    rsi = v9664;

    // 0x14135792f: sub rsi, rax
    rsi = v9674;

    // 0x141357932: sub rsi, r9
    rsi = v9686;

    // 0x141357935: sub rsi, r10
    rsi = v9694;

    // 0x141357938: mov rdi, rsi
    rdi = v9702;

    // 0x141357948: add rdx, qword ptr [rbp - 0x50]
    rdx = v9039;

    // 0x14135794c: add rdx, rcx
    rdx = v9558;

    // 0x14135794f: add rdx, rax
    rdx = v9582;

    // 0x141357952: add rdx, r9
    rdx = v9634;

    // 0x141357955: add rdx, r10
    rdx = v9682;

    // 0x141357962: add rax, rdx
    rax = v9762;

    // 0x141357965: mov r10, qword ptr [rbp - 0x60]
    r10 = v7184;

    // 0x14135796d: add rax, rsi
    rax = v9764;

    // 0x141357970: mov r9, rbx
    r9 = v9514;

    // 0x14135797a: mov rax, qword ptr [rbp - 0x58]
    rax = v9056;

    // 0x14135799b: mov rbx, qword ptr [rbp - 0x48]
    rbx = v9197;

    // 0x14135799f: sub r8, rbx
    r8 = v9179;

    // 0x1413579ac: lea rcx, [r8 + rsi]
    rcx = v9836;

    // 0x1413579b5: sub r8, rcx
    r8 = v9828;

    // 0x1413579b8: lea rdx, [r8 + r13]
    rdx = v9160;

    // 0x1413579c0: sub r8, rdx
    r8 = v9844;

    // 0x1413579c3: lea rdi, [r8 + rsi]
    rdi = v9836;

    // 0x1413579cb: sub r8, rdi
    r8 = v9858;

    // 0x1413579ce: add r13, r8
    r13 = v9160;

    // 0x1413579d5: sub r8, r13
    r8 = v9872;

    // 0x1413579d8: add r8, rsi
    r8 = v9836;

    // 0x1413579df: add rax, qword ptr [rbp - 0xc0]
    rax = v2914;

    // 0x1413579e6: add rax, qword ptr [rbp - 0x28]
    rax = v9912;

    // 0x1413579ea: add rax, rbx
    rax = v9920;

    // 0x1413579ed: add rax, rcx
    rax = v9928;

    // 0x1413579f0: add rax, rdx
    rax = v9936;

    // 0x1413579f3: add rax, rdi
    rax = v9944;

    // 0x1413579f6: add rax, r13
    rax = v9952;

    // 0x1413579f9: add rax, r8
    rax = v9960;

    // 0x141357a0d: mov r12, r9
    r12 = v9786;

    // 0x141357a17: pop rbp
    rbp = v2057;

    // 0x1403b58e8: mov rsp, r12
    rsp = v9994;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7681;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7939;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8164;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8456;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8683;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9304;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9495;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10078;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10022;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10022;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10152;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10152;

    // 0x1401b08ad: xor rbx, rdx
    rbx = v10174;

    // 0x1401b08b4: xor rbx, rdi
    rbx = v10188;

    // 0x1401b08cf: xor rcx, rdi
    rcx = v10205;

    // 0x1401b08d2: xor rcx, rax
    rcx = v10207;

    // 0x1401b08ed: xor r8, rax
    r8 = v10227;

    // 0x1401b08fa: imul rax, rbx
    rax = 0x0;

    // 0x1401b0905: sub r9, rax
    r9 = v10242;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t96;
    *(uint8_t*)0x7fff001fee4e = t97;
    *(uint8_t*)0x7fff001fee4d = t98;
    *(uint8_t*)0x7fff001fee4c = t99;
    *(uint8_t*)0x7fff001fee4b = t100;
    *(uint8_t*)0x7fff001fee4a = t101;
    *(uint8_t*)0x7fff001fee49 = t102;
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
    *(uint8_t*)0x7fff001fee77 = t103;
    *(uint8_t*)0x7fff001fee76 = t104;
    *(uint8_t*)0x7fff001fee75 = t105;
    *(uint8_t*)0x7fff001fee74 = t106;
    *(uint8_t*)0x7fff001fee73 = t107;
    *(uint8_t*)0x7fff001fee72 = t108;
    *(uint8_t*)0x7fff001fee71 = t109;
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
    *(uint8_t*)0x7fff001fee97 = t110;
    *(uint8_t*)0x7fff001fee96 = t111;
    *(uint8_t*)0x7fff001fee95 = t112;
    *(uint8_t*)0x7fff001fee94 = t113;
    *(uint8_t*)0x7fff001fee93 = t114;
    *(uint8_t*)0x7fff001fee92 = t115;
    *(uint8_t*)0x7fff001fee91 = t116;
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
    *(uint8_t*)0x7fff001feecf = t117;
    *(uint8_t*)0x7fff001feece = t118;
    *(uint8_t*)0x7fff001feecd = t119;
    *(uint8_t*)0x7fff001feecc = t120;
    *(uint8_t*)0x7fff001feecb = t121;
    *(uint8_t*)0x7fff001feeca = t122;
    *(uint8_t*)0x7fff001feec9 = t123;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t124;
    *(uint8_t*)0x7fff001fee26 = t125;
    *(uint8_t*)0x7fff001fee25 = t126;
    *(uint8_t*)0x7fff001fee24 = t127;
    *(uint8_t*)0x7fff001fee23 = t128;
    *(uint8_t*)0x7fff001fee22 = t129;
    *(uint8_t*)0x7fff001fee21 = t130;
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
    *(uint8_t*)0x7fff001fef2f = t131;
    *(uint8_t*)0x7fff001fef2e = t132;
    *(uint8_t*)0x7fff001fef2d = t133;
    *(uint8_t*)0x7fff001fef2c = t134;
    *(uint8_t*)0x7fff001fef2b = t135;
    *(uint8_t*)0x7fff001fef2a = t136;
    *(uint8_t*)0x7fff001fef29 = t137;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t138;
    *(uint8_t*)0x7fff001fef3e = t139;
    *(uint8_t*)0x7fff001fef3d = t140;
    *(uint8_t*)0x7fff001fef3c = t141;
    *(uint8_t*)0x7fff001fef3b = t142;
    *(uint8_t*)0x7fff001fef3a = t143;
    *(uint8_t*)0x7fff001fef39 = t144;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t145;
    *(uint8_t*)0x7fff001fef46 = t146;
    *(uint8_t*)0x7fff001fef45 = t147;
    *(uint8_t*)0x7fff001fef44 = t148;
    *(uint8_t*)0x7fff001fef43 = t149;
    *(uint8_t*)0x7fff001fef42 = t150;
    *(uint8_t*)0x7fff001fef41 = t151;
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
    *(uint8_t*)0x7fff001fef67 = t152;
    *(uint8_t*)0x7fff001fef66 = t153;
    *(uint8_t*)0x7fff001fef65 = t154;
    *(uint8_t*)0x7fff001fef64 = t155;
    *(uint8_t*)0x7fff001fef63 = t156;
    *(uint8_t*)0x7fff001fef62 = t157;
    *(uint8_t*)0x7fff001fef61 = t158;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t159;
    *(uint8_t*)0x7fff001fef96 = t160;
    *(uint8_t*)0x7fff001fef95 = t161;
    *(uint8_t*)0x7fff001fef94 = t162;
    *(uint8_t*)0x7fff001fef93 = t163;
    *(uint8_t*)0x7fff001fef92 = t164;
    *(uint8_t*)0x7fff001fef91 = t165;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t166;
    *(uint8_t*)0x7fff001fef9e = t167;
    *(uint8_t*)0x7fff001fef9d = t168;
    *(uint8_t*)0x7fff001fef9c = t169;
    *(uint8_t*)0x7fff001fef9b = t170;
    *(uint8_t*)0x7fff001fef9a = t171;
    *(uint8_t*)0x7fff001fef99 = t172;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t173;
    *(uint8_t*)0x7fff001fefb6 = t174;
    *(uint8_t*)0x7fff001fefb5 = t175;
    *(uint8_t*)0x7fff001fefb4 = t176;
    *(uint8_t*)0x7fff001fefb3 = t177;
    *(uint8_t*)0x7fff001fefb2 = t178;
    *(uint8_t*)0x7fff001fefb1 = t179;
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

    // 0x140441111: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14245cbf8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14245cc09: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413562f2: push rbp
    *(uint8_t*)0x7fff001fee37 = t152;
    *(uint8_t*)0x7fff001fee36 = t153;
    *(uint8_t*)0x7fff001fee35 = t154;
    *(uint8_t*)0x7fff001fee34 = t155;
    *(uint8_t*)0x7fff001fee33 = t156;
    *(uint8_t*)0x7fff001fee32 = t157;
    *(uint8_t*)0x7fff001fee31 = t158;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141356301: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xd4;
    *(uint8_t*)0x7fff001fed7e = 0x16;
    *(uint8_t*)0x7fff001fed7d = 0xf0;
    *(uint8_t*)0x7fff001fed7c = 0x4f;
    *(uint8_t*)0x7fff001fed7b = 0x31;
    *(uint8_t*)0x7fff001fed7a = 0xb;
    *(uint8_t*)0x7fff001fed79 = 0xa0;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14135630d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t180;
    *(uint8_t*)0x7fff001fede6 = t181;
    *(uint8_t*)0x7fff001fede5 = t182;
    *(uint8_t*)0x7fff001fede4 = t183;
    *(uint8_t*)0x7fff001fede3 = t184;
    *(uint8_t*)0x7fff001fede2 = t185;
    *(uint8_t*)0x7fff001fede1 = t186;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x141356316: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t187;
    *(uint8_t*)0x7fff001fed1e = t188;
    *(uint8_t*)0x7fff001fed1d = t189;
    *(uint8_t*)0x7fff001fed1c = t190;
    *(uint8_t*)0x7fff001fed1b = t191;
    *(uint8_t*)0x7fff001fed1a = t192;
    *(uint8_t*)0x7fff001fed19 = t193;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x141356322: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t194;
    *(uint8_t*)0x7fff001fedfe = t195;
    *(uint8_t*)0x7fff001fedfd = t196;
    *(uint8_t*)0x7fff001fedfc = t197;
    *(uint8_t*)0x7fff001fedfb = t198;
    *(uint8_t*)0x7fff001fedfa = t199;
    *(uint8_t*)0x7fff001fedf9 = t200;
    *(uint64_t*)0x7fff001fedf8 = v2831;

    // 0x141356350: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc301187ca08f6864;

    // 0x141356388: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2914;

    // 0x1413563b5: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2951;

    // 0x1413563c4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t201;
    *(uint8_t*)0x7fff001fed16 = t202;
    *(uint8_t*)0x7fff001fed15 = t203;
    *(uint8_t*)0x7fff001fed14 = t204;
    *(uint8_t*)0x7fff001fed13 = t205;
    *(uint8_t*)0x7fff001fed12 = t206;
    *(uint8_t*)0x7fff001fed11 = t207;
    *(uint64_t*)0x7fff001fed10 = v2966;

    // 0x1413563d3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2979;

    // 0x1413563e2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t208;
    *(uint8_t*)0x7fff001fecfe = t209;
    *(uint8_t*)0x7fff001fecfd = t210;
    *(uint8_t*)0x7fff001fecfc = t211;
    *(uint8_t*)0x7fff001fecfb = t212;
    *(uint8_t*)0x7fff001fecfa = t213;
    *(uint8_t*)0x7fff001fecf9 = t214;
    *(uint64_t*)0x7fff001fecf8 = v2992;

    // 0x1413563f1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t215;
    *(uint8_t*)0x7fff001fedc6 = t216;
    *(uint8_t*)0x7fff001fedc5 = t217;
    *(uint8_t*)0x7fff001fedc4 = t218;
    *(uint8_t*)0x7fff001fedc3 = t219;
    *(uint8_t*)0x7fff001fedc2 = t220;
    *(uint8_t*)0x7fff001fedc1 = t221;
    *(uint64_t*)0x7fff001fedc0 = v3005;

    // 0x1413563ff: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint8_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint128_t*)0x7fff001ff150 = 0x0;

    // 0x141356437: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint8_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint128_t*)0x7fff001ff140 = 0x0;

    // 0x14135646f: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint8_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint128_t*)0x7fff001ff130 = 0x0;

    // 0x1413564a7: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint8_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint128_t*)0x7fff001ff120 = 0x0;

    // 0x1413564f9: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint64_t*)0x7fff001ff15d = v3309;

    // 0x141356534: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xd;
    *(uint8_t*)0x7fff001fed2e = 0x74;
    *(uint8_t*)0x7fff001fed2d = 0xf4;
    *(uint8_t*)0x7fff001fed2c = 0xee;
    *(uint8_t*)0x7fff001fed2b = 0xd1;
    *(uint8_t*)0x7fff001fed2a = 0xaf;
    *(uint8_t*)0x7fff001fed29 = 0xe7;
    *(uint64_t*)0x7fff001fed28 = v3381;

    // 0x141356548: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x5c;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x3f;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x3f;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3401;

    // 0x141356559: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x5c;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x3f;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x3f;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint64_t*)0x7fff001ff090 = v3401;

    // 0x14135656a: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v2894;

    // 0x1413565a6: mov word ptr [rdx + rax], cx
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint16_t*)0x7fff001ff098 = 0x0;

    // 0x1413565d1: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x1413565e9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3581;

    // 0x1413565f0: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x1413565f7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3607;

    // 0x141356605: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x141356633: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3675;

    // 0x141356650: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3716;

    // 0x1413566c7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3856;

    // 0x1413566fa: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3818;

    // 0x141356713: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14135675f: mov dword ptr [rbp - 0x90], r8d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1413567ae: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1413567d7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbb90b87d22d9b9c1;

    // 0x141356811: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4169;

    // 0x14135681f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4d2a13b6809f47d5;

    // 0x141356868: cmp r15, r14
    *(bytes<0>*)<sym> = 0x950b8d1bdee73861;

    // 0x141356875: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4376;

    // 0x1413568ad: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4439;

    // 0x1413568eb: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4509;

    // 0x14135695a: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xa;
    *(uint8_t*)0x7fff001fed3e = 0xfa;
    *(uint8_t*)0x7fff001fed3d = 0x7d;
    *(uint8_t*)0x7fff001fed3c = 0xe0;
    *(uint8_t*)0x7fff001fed3b = 0x76;
    *(uint8_t*)0x7fff001fed3a = 0x7e;
    *(uint8_t*)0x7fff001fed39 = 0x22;
    *(uint64_t*)0x7fff001fed38 = v4639;

    // 0x141356985: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4683;

    // 0x141356afb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x62c469a9772251cf;

    // 0x141356b0c: mov byte ptr [r12 + rax], dl
    *(uint8_t*)0x7fff001fed60 = 0x0;

    // 0x141356c4d: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5257;

    // 0x141356cbf: mov qword ptr [rcx + rdx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5351;

    // 0x141356cda: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141356d5b: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0xa4;
    *(uint8_t*)0x7fff001fed86 = 0x4d;
    *(uint8_t*)0x7fff001fed85 = 0x5c;
    *(uint8_t*)0x7fff001fed84 = 0x7e;
    *(uint8_t*)0x7fff001fed83 = 0x50;
    *(uint8_t*)0x7fff001fed82 = 0x5c;
    *(uint8_t*)0x7fff001fed81 = 0x6;
    *(uint64_t*)0x7fff001fed80 = v5822;

    // 0x141356e43: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6086;

    // 0x141356ece: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6241;

    // 0x141356ee8: cmp r14, rcx
    *(bytes<0>*)<sym> = t222;

    // 0x141356f30: cmp r14, rcx
    *(bytes<0>*)<sym> = t223;

    // 0x141356f44: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t224;
    *(uint8_t*)0x7fff001fed96 = t225;
    *(uint8_t*)0x7fff001fed95 = t226;
    *(uint8_t*)0x7fff001fed94 = t227;
    *(uint8_t*)0x7fff001fed93 = t228;
    *(uint8_t*)0x7fff001fed92 = t229;
    *(uint8_t*)0x7fff001fed91 = t230;
    *(uint64_t*)0x7fff001fed90 = v6165;

    // 0x141356f77: cmp r15, rcx
    *(bytes<0>*)<sym> = t231;

    // 0x141356f84: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6451;

    // 0x141356f93: and ecx, r10d
    *(bytes<0>*)<sym> = t232;

    // 0x141356fc1: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6518;

    // 0x141356fcf: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t233;
    *(uint8_t*)0x7fff001fee06 = t234;
    *(uint8_t*)0x7fff001fee05 = t235;
    *(uint8_t*)0x7fff001fee04 = t236;
    *(uint8_t*)0x7fff001fee03 = t237;
    *(uint8_t*)0x7fff001fee02 = t238;
    *(uint8_t*)0x7fff001fee01 = t239;
    *(uint64_t*)0x7fff001fee00 = v6547;

    // 0x141356fff: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6609;

    // 0x14135702f: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0xf0;
    *(uint8_t*)0x7fff001fed9e = 0x41;
    *(uint8_t*)0x7fff001fed9d = 0xe0;
    *(uint8_t*)0x7fff001fed9c = 0x40;
    *(uint8_t*)0x7fff001fed9b = 0xaf;
    *(uint8_t*)0x7fff001fed9a = 0xa6;
    *(uint8_t*)0x7fff001fed99 = 0x72;
    *(uint64_t*)0x7fff001fed98 = v6677;

    // 0x1413570a5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x51;
    *(uint8_t*)0x7fff001fedae = 0xc3;
    *(uint8_t*)0x7fff001fedad = 0xc1;
    *(uint8_t*)0x7fff001fedac = 0xd0;
    *(uint8_t*)0x7fff001fedab = 0xa9;
    *(uint8_t*)0x7fff001fedaa = 0x15;
    *(uint8_t*)0x7fff001feda9 = 0x4b;
    *(uint64_t*)0x7fff001feda8 = v6791;

    // 0x1413570d0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6873;

    // 0x1413570ec: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xab;
    *(uint8_t*)0x7fff001fed5e = 0xf4;
    *(uint8_t*)0x7fff001fed5d = 0xb9;
    *(uint8_t*)0x7fff001fed5c = 0x1d;
    *(uint8_t*)0x7fff001fed5b = 0x74;
    *(uint8_t*)0x7fff001fed5a = 0xf1;
    *(uint8_t*)0x7fff001fed59 = 0xea;
    *(uint64_t*)0x7fff001fed58 = v6906;

    // 0x1413570f9: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0xcc9e8e9;

    // 0x141357102: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x2a;
    *(uint8_t*)0x7fff001feda6 = 0x96;
    *(uint8_t*)0x7fff001feda5 = 0xe8;
    *(uint8_t*)0x7fff001feda4 = 0xa3;
    *(uint8_t*)0x7fff001feda3 = 0x87;
    *(uint8_t*)0x7fff001feda2 = 0x83;
    *(uint8_t*)0x7fff001feda1 = 0xa1;
    *(uint64_t*)0x7fff001feda0 = v6935;

    // 0x14135716c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7062;

    // 0x14135717a: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x56;
    *(uint8_t*)0x7fff001fedb6 = 0xe1;
    *(uint8_t*)0x7fff001fedb5 = 0x2;
    *(uint8_t*)0x7fff001fedb4 = 0xe2;
    *(uint8_t*)0x7fff001fedb3 = 0xf5;
    *(uint8_t*)0x7fff001fedb2 = 0xc4;
    *(uint8_t*)0x7fff001fedb1 = 0xfb;
    *(uint64_t*)0x7fff001fedb0 = v7053;

    // 0x1413571a7: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7153;

    // 0x1413571ae: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6802;

    // 0x1413571bb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x89;
    *(uint8_t*)0x7fff001fed8e = 0xf6;
    *(uint8_t*)0x7fff001fed8d = 0x82;
    *(uint8_t*)0x7fff001fed8c = 0xad;
    *(uint8_t*)0x7fff001fed8b = 0xc2;
    *(uint8_t*)0x7fff001fed8a = 0x5;
    *(uint8_t*)0x7fff001fed89 = 0xc5;
    *(uint64_t*)0x7fff001fed88 = v7193;

    // 0x14135720f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x8d;
    *(uint8_t*)0x7fff001fedbe = 0x65;
    *(uint8_t*)0x7fff001fedbd = 0x68;
    *(uint8_t*)0x7fff001fedbc = 0x73;
    *(uint8_t*)0x7fff001fedbb = 0xd0;
    *(uint8_t*)0x7fff001fedba = 0xbd;
    *(uint8_t*)0x7fff001fedb9 = 0xc5;
    *(uint64_t*)0x7fff001fedb8 = v7332;

    // 0x141357317: mov qword ptr [rax], rdx
    *(uint8_t*)0x7fff001fee47 = 0x8d;
    *(uint8_t*)0x7fff001fee46 = 0x65;
    *(uint8_t*)0x7fff001fee45 = 0x68;
    *(uint8_t*)0x7fff001fee44 = 0x73;
    *(uint8_t*)0x7fff001fee43 = 0xd0;
    *(uint8_t*)0x7fff001fee42 = 0xbd;
    *(uint8_t*)0x7fff001fee41 = 0xc5;
    *(uint64_t*)0x7fff001fee40 = v7332;

    // 0x14135731a: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7681;

    // 0x1413573e7: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t240;
    *(uint8_t*)0x7fff001fee76 = t241;
    *(uint8_t*)0x7fff001fee75 = t242;
    *(uint8_t*)0x7fff001fee74 = t243;
    *(uint8_t*)0x7fff001fee73 = t244;
    *(uint8_t*)0x7fff001fee72 = t245;
    *(uint8_t*)0x7fff001fee71 = t246;
    *(uint64_t*)0x7fff001fee70 = v7939;

    // 0x14135748f: mov qword ptr [rax + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t247;
    *(uint8_t*)0x7fff001fef2e = t248;
    *(uint8_t*)0x7fff001fef2d = t249;
    *(uint8_t*)0x7fff001fef2c = t250;
    *(uint8_t*)0x7fff001fef2b = t251;
    *(uint8_t*)0x7fff001fef2a = t252;
    *(uint8_t*)0x7fff001fef29 = t253;
    *(uint64_t*)0x7fff001fef28 = v8164;

    // 0x14135754a: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7184;

    // 0x141357559: mov qword ptr [rbx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x5c;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x3f;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x3f;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8456;

    // 0x141357609: mov qword ptr [rbx + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8683;

    // 0x141357624: cmp cx, 0xa
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413576ef: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x2e3bb0a7;

    // 0x141357757: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9039;

    // 0x141357768: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x73;
    *(uint8_t*)0x7fff001fedde = 0xde;
    *(uint8_t*)0x7fff001feddd = 0xad;
    *(uint8_t*)0x7fff001feddc = 0x47;
    *(uint8_t*)0x7fff001feddb = 0xc5;
    *(uint8_t*)0x7fff001fedda = 0x73;
    *(uint8_t*)0x7fff001fedd9 = 0xa;
    *(uint64_t*)0x7fff001fedd8 = v9056;

    // 0x141357780: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9005;

    // 0x1413577c2: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9164;

    // 0x1413577da: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9197;

    // 0x141357822: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9304;

    // 0x14135788e: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9495;

    // 0x141357973: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x9f;
    *(uint8_t*)0x7fff001fefde = 0x4c;
    *(uint8_t*)0x7fff001fefdd = 0x34;
    *(uint8_t*)0x7fff001fefdc = 0x3c;
    *(uint8_t*)0x7fff001fefdb = 0x7a;
    *(uint8_t*)0x7fff001fefda = 0x77;
    *(uint8_t*)0x7fff001fefd9 = 0xe5;
    *(uint64_t*)0x7fff001fefd8 = v9778;

    // 0x141357985: mov qword ptr [rbx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9801;

    // 0x1403b58eb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x1403b58f0;

    // 0x1403b58f8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x58;
    *(uint64_t*)0x7fff001feff8 = 0x1403b58fc;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t254;
    *(uint8_t*)0x7fff001feff6 = t255;
    *(uint8_t*)0x7fff001feff5 = t256;
    *(uint8_t*)0x7fff001feff4 = t257;
    *(uint8_t*)0x7fff001feff3 = t258;
    *(uint8_t*)0x7fff001feff2 = t259;
    *(uint8_t*)0x7fff001feff1 = t260;
    *(uint64_t*)0x7fff001feff0 = v10042;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v10074;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t261;
    *(uint8_t*)0x7fff001fefe6 = t262;
    *(uint8_t*)0x7fff001fefe5 = t263;
    *(uint8_t*)0x7fff001fefe4 = t264;
    *(uint8_t*)0x7fff001fefe3 = t265;
    *(uint8_t*)0x7fff001fefe2 = t266;
    *(uint8_t*)0x7fff001fefe1 = t267;
    *(uint64_t*)0x7fff001fefe0 = v10072;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60ceeb2: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

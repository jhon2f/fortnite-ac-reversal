# Devirtualized pseudocode — chain bdll_1803d557a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d557a` |
| seed | `0x54d24ba70ea88cb9` |
| insns_emulated | `4000` |
| expected_insns | `945` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1762` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 899 |
| raw mem_writes | 7096 |
| stmts after lifting | 7995 |
| constant-only writes before fold | 7294 |
| constant-only writes after fold  | 7294 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 6652 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x8e9688c2ab459e9e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1764
```

## CSE common sub-expressions

```
    t1 = (v2807 * v2794)
    t2 = (0x54 + v2809)
    t3 = (v2809 >> 0x23)
    t4 = (v2824 & v2833)
    t5 = zext<?>(v2850)
    t6 = (v2851 << 0x23)
    t7 = (v2861 | v2835)
    t8 = (v2985 - v2868)
    t9 = (v6099 - v6087)
   t10 = (v6115 + v6107)
   t11 = (v6125 + v6091)
   t12 = (v6148 - v6150)
   t13 = (v6164 * v6150)
   t14 = (v6166 - v6160)
   t15 = (v6190 * v6150)
   t16 = (v6192 - v6182)
   t17 = (v6182 + v6150)
   t18 = -(v6182)
   t19 = (v6206 - v6150)
   t20 = (v6204 + v6232)
   t21 = (v6214 - v6232)
   t22 = (v6224 - v6232)
   t23 = (v6236 + v6260)
   t24 = (v6252 - v6260)
   t25 = (v6280 + v6264)
   t26 = (v6320 * v6294)
   t27 = (v6312 + v6334)
   t28 = -(v6334)
   t29 = (v6356 + v6346)
   t30 = (v6338 + v6371)
   t31 = (v6371 + v6294)
   t32 = (v6363 - v6383)
   t33 = (v6399 + v6391)
   t34 = (v6409 + v6375)
   t35 = (v6528 + v6535)
   t36 = -(v6641)
   t37 = (v6651 + v6641)
   t38 = (v6685 * v2794)
   t39 = (v6693 + v2809)
   t40 = (v7036 - v6537)
   t41 = (v7054 - v6537)
   t42 = (v7072 + v7064)
   t43 = (v7086 - v7082)
   t44 = (v7096 + v7088)
   t45 = (v7064 + v5518)
   t46 = (v7106 - v7082)
   t47 = (v7120 - v7116)
   t48 = (v7136 + v7128)
   t49 = (v7146 + v7082)
   t50 = (v7154 + v7116)
   t51 = (v7170 + v7162)
   t52 = extract<63:56>(v2059)
   t53 = extract<55:48>(v2059)
   t54 = extract<47:40>(v2059)
   t55 = extract<39:32>(v2059)
   t56 = extract<31:24>(v2059)
   t57 = extract<23:16>(v2059)
   t58 = extract<15:8>(v2059)
   t59 = extract<63:56>(v2050)
   t60 = extract<55:48>(v2050)
   t61 = extract<47:40>(v2050)
   t62 = extract<39:32>(v2050)
   t63 = extract<31:24>(v2050)
   t64 = extract<23:16>(v2050)
   t65 = extract<15:8>(v2050)
   t66 = extract<63:56>(v2056)
   t67 = extract<55:48>(v2056)
   t68 = extract<47:40>(v2056)
   t69 = extract<39:32>(v2056)
   t70 = extract<31:24>(v2056)
   t71 = extract<23:16>(v2056)
   t72 = extract<15:8>(v2056)
   t73 = extract<63:56>(v2048)
   t74 = extract<55:48>(v2048)
   t75 = extract<47:40>(v2048)
   t76 = extract<39:32>(v2048)
   t77 = extract<31:24>(v2048)
   t78 = extract<23:16>(v2048)
   t79 = extract<15:8>(v2048)
   t80 = extract<63:56>(v2049)
   t81 = extract<55:48>(v2049)
   t82 = extract<47:40>(v2049)
   t83 = extract<39:32>(v2049)
   t84 = extract<31:24>(v2049)
   t85 = extract<23:16>(v2049)
   t86 = extract<15:8>(v2049)
   t87 = extract<63:56>(v2055)
   t88 = extract<55:48>(v2055)
   t89 = extract<47:40>(v2055)
   t90 = extract<39:32>(v2055)
   t91 = extract<31:24>(v2055)
   t92 = extract<23:16>(v2055)
   t93 = extract<15:8>(v2055)
   t94 = extract<63:56>(v2054)
   t95 = extract<55:48>(v2054)
   t96 = extract<47:40>(v2054)
   t97 = extract<39:32>(v2054)
   t98 = extract<31:24>(v2054)
   t99 = extract<23:16>(v2054)
  t100 = extract<15:8>(v2054)
  t101 = extract<63:56>(v2051)
  t102 = extract<55:48>(v2051)
  t103 = extract<47:40>(v2051)
  t104 = extract<39:32>(v2051)
  t105 = extract<31:24>(v2051)
  t106 = extract<23:16>(v2051)
  t107 = extract<15:8>(v2051)
  t108 = extract<63:56>(v2247)
  t109 = extract<55:48>(v2247)
  t110 = extract<47:40>(v2247)
  t111 = extract<39:32>(v2247)
  t112 = extract<31:24>(v2247)
  t113 = extract<23:16>(v2247)
  t114 = extract<15:8>(v2247)
  t115 = extract<63:56>(v2058)
  t116 = extract<55:48>(v2058)
  t117 = extract<47:40>(v2058)
  t118 = extract<39:32>(v2058)
  t119 = extract<31:24>(v2058)
  t120 = extract<23:16>(v2058)
  t121 = extract<15:8>(v2058)
  t122 = extract<63:56>(v2053)
  t123 = extract<55:48>(v2053)
  t124 = extract<47:40>(v2053)
  t125 = extract<39:32>(v2053)
  t126 = extract<31:24>(v2053)
  t127 = extract<23:16>(v2053)
  t128 = extract<15:8>(v2053)
  t129 = extract<63:56>(v2057)
  t130 = extract<55:48>(v2057)
  t131 = extract<47:40>(v2057)
  t132 = extract<39:32>(v2057)
  t133 = extract<31:24>(v2057)
  t134 = extract<23:16>(v2057)
  t135 = extract<15:8>(v2057)
  t136 = extract<63:56>(v2794)
  t137 = extract<55:48>(v2794)
  t138 = extract<47:40>(v2794)
  t139 = extract<39:32>(v2794)
  t140 = extract<31:24>(v2794)
  t141 = extract<23:16>(v2794)
  t142 = extract<15:8>(v2794)
  t143 = extract<63:56>(v2809)
  t144 = extract<55:48>(v2809)
  t145 = extract<47:40>(v2809)
  t146 = extract<39:32>(v2809)
  t147 = extract<31:24>(v2809)
  t148 = extract<23:16>(v2809)
  t149 = extract<15:8>(v2809)
  t150 = (v2835 - 0x54)
  t151 = (extract<31:0>(v2826) + zext<?>(v2844))
  t152 = extract<63:56>(v3380)
  t153 = extract<55:48>(v3380)
  t154 = extract<47:40>(v3380)
  t155 = extract<39:32>(v3380)
  t156 = extract<31:24>(v3380)
  t157 = extract<23:16>(v3380)
  t158 = extract<15:8>(v3380)
  t159 = extract<63:56>(v3393)
  t160 = extract<55:48>(v3393)
  t161 = extract<47:40>(v3393)
  t162 = extract<39:32>(v3393)
  t163 = extract<31:24>(v3393)
  t164 = extract<23:16>(v3393)
  t165 = extract<15:8>(v3393)
  t166 = extract<63:56>(v3406)
  t167 = extract<55:48>(v3406)
  t168 = extract<47:40>(v3406)
  t169 = extract<39:32>(v3406)
  t170 = extract<31:24>(v3406)
  t171 = extract<23:16>(v3406)
  t172 = extract<15:8>(v3406)
  t173 = extract<63:56>(v3419)
  t174 = extract<55:48>(v3419)
  t175 = extract<47:40>(v3419)
  t176 = extract<39:32>(v3419)
  t177 = extract<31:24>(v3419)
  t178 = extract<23:16>(v3419)
  t179 = extract<15:8>(v3419)
  t180 = extract<63:56>(v3432)
  t181 = extract<55:48>(v3432)
  t182 = extract<47:40>(v3432)
  t183 = extract<39:32>(v3432)
  t184 = extract<31:24>(v3432)
  t185 = extract<23:16>(v3432)
  t186 = extract<15:8>(v3432)
  t187 = extract<63:56>(v3447)
  t188 = extract<55:48>(v3447)
  t189 = extract<47:40>(v3447)
  t190 = extract<39:32>(v3447)
  t191 = extract<31:24>(v3447)
  t192 = extract<23:16>(v3447)
  t193 = extract<15:8>(v3447)
  t194 = extract<63:56>(v3473)
  t195 = extract<55:48>(v3473)
  t196 = extract<47:40>(v3473)
  t197 = extract<39:32>(v3473)
  t198 = extract<31:24>(v3473)
  t199 = extract<23:16>(v3473)
  t200 = extract<15:8>(v3473)
  t201 = extract<63:56>(v3486)
  t202 = extract<55:48>(v3486)
  t203 = extract<47:40>(v3486)
  t204 = extract<39:32>(v3486)
  t205 = extract<31:24>(v3486)
  t206 = extract<23:16>(v3486)
  t207 = extract<15:8>(v3486)
  t208 = extract<63:56>(v5943)
  t209 = extract<55:48>(v5943)
  t210 = extract<47:40>(v5943)
  t211 = extract<39:32>(v5943)
  t212 = extract<31:24>(v5943)
  t213 = extract<23:16>(v5943)
  t214 = extract<15:8>(v5943)
  t215 = extract<63:56>(v6129)
  t216 = extract<55:48>(v6129)
  t217 = extract<47:40>(v6129)
  t218 = extract<39:32>(v6129)
  t219 = extract<31:24>(v6129)
  t220 = extract<23:16>(v6129)
  t221 = extract<15:8>(v6129)
  t222 = extract<63:56>(v6284)
  t223 = extract<55:48>(v6284)
  t224 = extract<47:40>(v6284)
  t225 = extract<39:32>(v6284)
  t226 = extract<31:24>(v6284)
  t227 = extract<23:16>(v6284)
  t228 = extract<15:8>(v6284)
  t229 = extract<63:56>(v6413)
  t230 = extract<55:48>(v6413)
  t231 = extract<47:40>(v6413)
  t232 = extract<39:32>(v6413)
  t233 = extract<31:24>(v6413)
  t234 = extract<23:16>(v6413)
  t235 = extract<15:8>(v6413)
  t236 = extract<63:56>(v6594)
  t237 = extract<55:48>(v6594)
  t238 = extract<47:40>(v6594)
  t239 = extract<39:32>(v6594)
  t240 = extract<31:24>(v6594)
  t241 = extract<23:16>(v6594)
  t242 = extract<15:8>(v6594)
  t243 = extract<63:56>(v6666)
  t244 = extract<55:48>(v6666)
  t245 = extract<47:40>(v6666)
  t246 = extract<39:32>(v6666)
  t247 = extract<31:24>(v6666)
  t248 = extract<23:16>(v6666)
  t249 = extract<15:8>(v6666)
  t250 = extract<63:56>(v6697)
  t251 = extract<55:48>(v6697)
  t252 = extract<47:40>(v6697)
  t253 = extract<39:32>(v6697)
  t254 = extract<31:24>(v6697)
  t255 = extract<23:16>(v6697)
  t256 = extract<15:8>(v6697)
  t257 = extract<63:56>(v6809)
  t258 = extract<55:48>(v6809)
  t259 = extract<47:40>(v6809)
  t260 = extract<39:32>(v6809)
  t261 = extract<31:24>(v6809)
  t262 = extract<23:16>(v6809)
  t263 = extract<15:8>(v6809)
  t264 = extract<63:56>(v6844)
  t265 = extract<55:48>(v6844)
  t266 = extract<47:40>(v6844)
  t267 = extract<39:32>(v6844)
  t268 = extract<31:24>(v6844)
  t269 = extract<23:16>(v6844)
  t270 = extract<15:8>(v6844)
  t271 = extract<63:56>(v7186)
  t272 = extract<55:48>(v7186)
  t273 = extract<47:40>(v7186)
  t274 = extract<39:32>(v7186)
  t275 = extract<31:24>(v7186)
  t276 = extract<23:16>(v7186)
  t277 = extract<15:8>(v7186)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180efbd8e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812b68bc: mov rbp, rsp
    rbp = v2770;

    // 0x1812b68c6: mov r15, r12
    r15 = v2673;

    // 0x1812b68c9: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1812b68e2: imul rdx, rax
    rdx = t1;

    // 0x1812b68ed: lea rcx, [rdx + 0x54]
    rcx = t2;

    // 0x1812b68f1: shr rdx, 0x23
    rdx = t3;

    // 0x1812b68ff: and rcx, rax
    rcx = t4;

    // 0x1812b6906: adc edx, 0
    rdx = t5;

    // 0x1812b6909: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1812b6911: shl rdx, 0x23
    rdx = t6;

    // 0x1812b6915: or rdx, rcx
    rdx = t7;

    // 0x1812b692c: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1812b6974: sub rdi, rdx
    rdi = t8;

    // 0x1812b6977: imul rdi, rcx
    rdi = v2987;

    // 0x1812b69a2: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1812b69bc: mov r11, r12
    r11 = v3049;

    // 0x1812b69bf: xor r11, r10
    r11 = v3051;

    // 0x1812b69c6: mov rcx, r11
    rcx = v3062;

    // 0x1812b69cd: mov r8, r11
    r8 = v3062;

    // 0x1812b69e4: mov rbx, r12
    rbx = v3049;

    // 0x1812b69e7: xor rbx, r11
    rbx = v3098;

    // 0x1812b69ee: mov rcx, rbx
    rcx = v3109;

    // 0x1812b69f5: mov rax, rbx
    rax = v3109;

    // 0x1812b6a17: mov r14, r12
    r14 = v3049;

    // 0x1812b6a1e: mov r11, r12
    r11 = v3049;

    // 0x1812b6a21: xor r11, r10
    r11 = v3160;

    // 0x1812b6a28: mov rcx, r11
    rcx = v3184;

    // 0x1812b6a2f: mov rbx, r11
    rbx = v3184;

    // 0x1812b6a61: mov r8, rsi
    r8 = v3008;

    // 0x1812b6a70: or r10, rcx
    r10 = v3215;

    // 0x1812b6a80: mov r11, r14
    r11 = v3162;

    // 0x1812b6a83: xor r11, r10
    r11 = v3288;

    // 0x1812b6a8a: mov rcx, r11
    rcx = v3299;

    // 0x1812b6a91: mov r14, r11
    r14 = v3299;

    // 0x1812b6ab6: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x1812b6abd: mov rcx, qword ptr [r15 + 8]
    rcx = v2059;

    // 0x1812b6ac8: mov rcx, qword ptr [r15 + 0x38]
    rcx = v2050;

    // 0x1812b6ad3: mov rcx, qword ptr [r15 + 0x78]
    rcx = v2048;

    // 0x1812b6ade: mov rcx, qword ptr [r15 + 0x80]
    rcx = v2049;

    // 0x1812b6aec: mov rcx, qword ptr [r15 + 0xb8]
    rcx = v2054;

    // 0x1812b6afa: mov rcx, qword ptr [r15 + 0xc0]
    rcx = v2398;

    // 0x1812b6b01: mov r10, qword ptr [r15 + 0xc8]
    r10 = v2051;

    // 0x1812b6b1a: mov r10, qword ptr [r15 + 0x120]
    r10 = v2058;

    // 0x1812b6b28: mov r10, qword ptr [r15 + 0x138]
    r10 = v2053;

    // 0x1812b6b48: imul r9, rax
    r9 = v3028;

    // 0x1812b6b4c: mov r11, rax
    r11 = v3516;

    // 0x1812b6b52: imul r9, r13
    r9 = v3529;

    // 0x1812b6b64: imul rax, r11
    rax = v3554;

    // 0x1812b6b6b: imul rax, r13
    rax = v3566;

    // 0x1812b6b6f: mov r15, r13
    r15 = v2892;

    // 0x1812b6b7f: mov r9, rax
    r9 = v3580;

    // 0x1812b6b91: mov r10, r9
    r10 = v3617;

    // 0x1812b6b98: or rdi, r10
    rdi = v3584;

    // 0x1812b6bc6: add r12, rdi
    r12 = v3690;

    // 0x1812b6bd6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2859;

    // 0x1812b6bf1: imul r12, r11
    r12 = v3698;

    // 0x1812b6bf8: imul rdi, r11
    rdi = v3735;

    // 0x1812b6c19: mov rsi, rax
    rsi = v3789;

    // 0x1812b6c29: mov rax, rdx
    rax = v3716;

    // 0x1812b6c3d: mov r14, rdx
    r14 = v3820;

    // 0x1812b6c51: mov r13, qword ptr [rbp - 0x68]
    r13 = v3036;

    // 0x1812b6c55: mov r10, r13
    r10 = v3843;

    // 0x1812b6c58: xor r10, r9
    r10 = v3841;

    // 0x1812b6c5f: mov rcx, r10
    rcx = v3854;

    // 0x1812b6c66: mov r8, r10
    r8 = v3854;

    // 0x1812b6c7a: mov rbx, r13
    rbx = v3843;

    // 0x1812b6c7d: xor rbx, r11
    rbx = v3883;

    // 0x1812b6c84: mov rcx, rbx
    rcx = v3894;

    // 0x1812b6c8b: mov rdx, rbx
    rdx = v3894;

    // 0x1812b6cad: mov r11, r13
    r11 = v3843;

    // 0x1812b6cb0: xor r11, r10
    r11 = v3945;

    // 0x1812b6cb7: mov rcx, r11
    rcx = v3956;

    // 0x1812b6cbe: mov r9, r11
    r9 = v3956;

    // 0x1812b6cdc: mov r11, r13
    r11 = v3843;

    // 0x1812b6cdf: xor r11, r10
    r11 = v4003;

    // 0x1812b6ce6: mov rcx, r11
    rcx = v4014;

    // 0x1812b6ced: mov rbx, r11
    rbx = v4014;

    // 0x1812b6d22: imul r12, r15
    r12 = v3758;

    // 0x1812b6d26: imul rdi, r15
    rdi = v3770;

    // 0x1812b6d5a: mov r11, r13
    r11 = v3843;

    // 0x1812b6d5d: xor r11, r10
    r11 = v4160;

    // 0x1812b6d64: mov rcx, r11
    rcx = v4171;

    // 0x1812b6d6b: mov r14, r11
    r14 = v4171;

    // 0x1812b6daa: mov r11, rcx
    r11 = v4239;

    // 0x1812b6dad: mov r14, rcx
    r14 = v4239;

    // 0x1812b6db7: mov rcx, r11
    rcx = v4256;

    // 0x1812b6dbe: mov r10, r11
    r10 = v4256;

    // 0x1812b6de2: mov rbx, r14
    rbx = v4247;

    // 0x1812b6dec: mov rcx, rbx
    rcx = v4325;

    // 0x1812b6df3: mov r8, rbx
    r8 = v4325;

    // 0x1812b6e11: mov rbx, r14
    rbx = v4247;

    // 0x1812b6e14: mov r15, r14
    r15 = v4247;

    // 0x1812b6e1e: mov rcx, rbx
    rcx = v4385;

    // 0x1812b6e25: mov r14, rbx
    r14 = v4385;

    // 0x1812b6e6f: sub r10, r9
    r10 = v4478;

    // 0x1812b6e72: imul r10, rdx
    r10 = v4480;

    // 0x1812b6e98: mov rbx, r15
    rbx = v4376;

    // 0x1812b6ea6: mov rcx, rbx
    rcx = v4538;

    // 0x1812b6ead: mov r14, rbx
    r14 = v4538;

    // 0x1812b6eb7: mov rcx, qword ptr [rbp - 8]
    rcx = v4098;

    // 0x1812b6ef0: mov r12, rdx
    r12 = v4635;

    // 0x1812b6f04: mov rdx, r15
    rdx = v4376;

    // 0x1812b6f0e: mov rcx, rdx
    rcx = v4666;

    // 0x1812b6f15: mov rdi, rdx
    rdi = v4666;

    // 0x1812b6f30: add r10, r9
    r10 = v4488;

    // 0x1812b6f36: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3499;

    // 0x1812b6f46: mov r9, rax
    r9 = v4742;

    // 0x1812b6f49: xor r9, r8
    r9 = v4744;

    // 0x1812b6f50: mov rcx, r9
    rcx = v4755;

    // 0x1812b6f57: mov rsi, r9
    rsi = v4755;

    // 0x1812b6f7f: mov r8, rax
    r8 = v4742;

    // 0x1812b6f82: xor r8, rdi
    r8 = v4805;

    // 0x1812b6f89: mov rcx, r8
    rcx = v4816;

    // 0x1812b6f90: mov r9, r8
    r9 = v4816;

    // 0x1812b6fb1: mov r9, rcx
    r9 = v4865;

    // 0x1812b6fc5: mov r8, rax
    r8 = v4742;

    // 0x1812b6fc8: xor r8, rdi
    r8 = v4885;

    // 0x1812b6fcf: mov rcx, r8
    rcx = v4896;

    // 0x1812b6fd6: mov r11, r8
    r11 = v4896;

    // 0x1812b6ff7: mov r8, rcx
    r8 = v4945;

    // 0x1812b700b: xor rax, rdi
    rax = v4965;

    // 0x1812b7012: mov rcx, rax
    rcx = v4974;

    // 0x1812b7019: mov r11, rax
    r11 = v4974;

    // 0x1812b7041: mov rax, r8
    rax = v4952;

    // 0x1812b7044: or rax, r9
    rax = v4872;

    // 0x1812b7047: or rax, r15
    rax = v5023;

    // 0x1812b7054: mov r11, rdx
    r11 = v5034;

    // 0x1812b7064: add r14, r10
    r14 = v4724;

    // 0x1812b7074: imul r9, rax
    r9 = v5109;

    // 0x1812b7082: mov rbx, r13
    rbx = v4512;

    // 0x1812b7085: xor rbx, r10
    rbx = v5121;

    // 0x1812b708c: mov rcx, rbx
    rcx = v5132;

    // 0x1812b7093: mov rdx, rbx
    rdx = v5132;

    // 0x1812b70be: mov rax, r13
    rax = v4512;

    // 0x1812b70c1: xor rax, rbx
    rax = v5190;

    // 0x1812b70c8: mov rcx, rax
    rcx = v5201;

    // 0x1812b70cf: mov r10, rax
    r10 = v5201;

    // 0x1812b70ed: mov rax, r13
    rax = v4512;

    // 0x1812b70f0: xor rax, rsi
    rax = v5248;

    // 0x1812b70f7: mov rcx, rax
    rcx = v5259;

    // 0x1812b70fe: mov rbx, rax
    rbx = v5259;

    // 0x1812b712c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3578;

    // 0x1812b7140: imul r8, rsi
    r8 = v5171;

    // 0x1812b7154: mov rsi, r13
    rsi = v4512;

    // 0x1812b715e: xor rsi, rax
    rsi = v5361;

    // 0x1812b7165: mov rcx, rsi
    rcx = v5383;

    // 0x1812b716c: mov r10, rsi
    r10 = v5383;

    // 0x1812b71a0: mov rsi, r13
    rsi = v4512;

    // 0x1812b71a3: xor rsi, rax
    rsi = v5456;

    // 0x1812b71aa: mov rcx, rsi
    rcx = v5467;

    // 0x1812b71b1: mov r13, qword ptr [rbp - 0x50]
    r13 = v2792;

    // 0x1812b71b5: mov r10, rsi
    r10 = v5467;

    // 0x1812b71d5: mov rcx, r10
    rcx = v5518;

    // 0x1812b71ee: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3527;

    // 0x1812b71ff: mov r10, qword ptr [rbp - 0x28]
    r10 = v3049;

    // 0x1812b7203: xor r10, rdx
    r10 = v5581;

    // 0x1812b720a: mov rcx, r10
    rcx = v5592;

    // 0x1812b7211: mov rsi, r10
    rsi = v5592;

    // 0x1812b7237: sub rsi, rax
    rsi = v5670;

    // 0x1812b7251: add r14, rax
    r14 = v5712;

    // 0x1812b7261: mov r14, rbx
    r14 = v5574;

    // 0x1812b7264: imul rcx, rbx
    rcx = v5688;

    // 0x1812b726b: mov r9, rax
    r9 = v5744;

    // 0x1812b7272: mov r12, rdi
    r12 = v5500;

    // 0x1812b7275: or r12, qword ptr [rbp - 0x10]
    r12 = v5335;

    // 0x1812b7279: mov rax, r12
    rax = v5767;

    // 0x1812b727f: mov r10, rax
    r10 = v5776;

    // 0x1812b7286: mov r8, qword ptr [rbp - 0x18]
    r8 = v2859;

    // 0x1812b728f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2961;

    // 0x1812b729d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4611;

    // 0x1812b72ae: or r15, qword ptr [rbp - 0x98]
    r15 = v4945;

    // 0x1812b72c1: or r15, qword ptr [rbp - 0xa0]
    r15 = v4865;

    // 0x1812b72d8: or rcx, r10
    rcx = v5783;

    // 0x1812b72e9: imul rax, rcx
    rax = v5927;

    // 0x1812b72fa: imul rsi, qword ptr [rbp - 0xd8]
    rsi = v3380;

    // 0x1812b730a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3499;

    // 0x1812b7321: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3393;

    // 0x1812b7328: sub rcx, r9
    rcx = v5997;

    // 0x1812b732b: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4635;

    // 0x1812b7332: mov r15, r10
    r15 = v6007;

    // 0x1812b7335: or r15, rdx
    r15 = v5820;

    // 0x1812b7338: mov rax, r15
    rax = v6011;

    // 0x1812b734d: sub rsi, rax
    rsi = v6026;

    // 0x1812b7350: mov r11, qword ptr [rbp - 8]
    r11 = v5081;

    // 0x1812b7358: add rsi, rax
    rsi = v6020;

    // 0x1812b735b: sub rcx, rsi
    rcx = v5999;

    // 0x1812b736b: mov rbx, r8
    rbx = v5796;

    // 0x1812b736e: sub rax, rsi
    rax = v6062;

    // 0x1812b7371: add rsi, r9
    rsi = v5995;

    // 0x1812b7374: imul rcx, r12
    rcx = v6052;

    // 0x1812b7378: add rsi, rcx
    rsi = v6087;

    // 0x1812b737b: sub rax, r9
    rax = v6071;

    // 0x1812b737e: sub rax, rcx
    rax = t9;

    // 0x1812b738b: add rdi, rax
    rdi = t10;

    // 0x1812b738e: imul rdi, r14
    rdi = v6117;

    // 0x1812b7392: add rdi, rsi
    rdi = t11;

    // 0x1812b7399: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4376;

    // 0x1812b739d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3406;

    // 0x1812b73a4: sub rsi, rcx
    rsi = t12;

    // 0x1812b73a7: imul rsi, qword ptr [rbp - 0x60]
    rsi = v6152;

    // 0x1812b73b6: imul rax, rcx
    rax = t13;

    // 0x1812b73ba: sub rax, rsi
    rax = t14;

    // 0x1812b73c1: add rax, rsi
    rax = v6160;

    // 0x1812b73ce: imul rdi, rcx
    rdi = t15;

    // 0x1812b73d2: sub rdi, rax
    rdi = t16;

    // 0x1812b73d5: lea rsi, [rax + rcx]
    rsi = t17;

    // 0x1812b73d9: neg rax
    rax = t18;

    // 0x1812b73dc: mov r8, rax
    r8 = v6206;

    // 0x1812b73df: sub rax, rcx
    rax = t19;

    // 0x1812b73e2: add rax, qword ptr [rbp - 0xf0]
    rax = v6216;

    // 0x1812b73e9: imul rdi, r11
    rdi = v6196;

    // 0x1812b73ed: add rsi, rdi
    rsi = t20;

    // 0x1812b73f0: sub r8, rdi
    r8 = t21;

    // 0x1812b73f3: sub rax, rdi
    rax = t22;

    // 0x1812b73f6: imul r8, r12
    r8 = v6244;

    // 0x1812b73fa: add rsi, r8
    rsi = t23;

    // 0x1812b73fd: sub rax, r8
    rax = t24;

    // 0x1812b7400: imul rax, r14
    rax = v6272;

    // 0x1812b7404: add rax, rsi
    rax = t25;

    // 0x1812b7407: mov rdi, r10
    rdi = v6007;

    // 0x1812b740a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3419;

    // 0x1812b7431: add rsi, rcx
    rsi = v6294;

    // 0x1812b743e: imul rdi, rcx
    rdi = t26;

    // 0x1812b7442: add rdi, r8
    rdi = v6322;

    // 0x1812b7445: imul rdi, r11
    rdi = v6326;

    // 0x1812b7449: add rsi, rdi
    rsi = t27;

    // 0x1812b744c: sub r8, rdi
    r8 = t28;

    // 0x1812b745c: add rdi, r8
    rdi = t29;

    // 0x1812b745f: imul r8, r12
    r8 = v6346;

    // 0x1812b7463: add rsi, r8
    rsi = t30;

    // 0x1812b7466: add r8, rcx
    r8 = t31;

    // 0x1812b7469: sub rdi, r8
    rdi = t32;

    // 0x1812b7476: add r8, rdi
    r8 = t33;

    // 0x1812b7479: imul r8, r14
    r8 = v6401;

    // 0x1812b747d: add r8, rsi
    r8 = t34;

    // 0x1812b7480: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3499;

    // 0x1812b7484: mov rsi, rdi
    rsi = v6421;

    // 0x1812b748a: sub r9, rdi
    r9 = v5995;

    // 0x1812b748d: mov rbx, rdi
    rbx = v6421;

    // 0x1812b7494: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5034;

    // 0x1812b749e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x1812b74c4: or r9, rdi
    r9 = v6510;

    // 0x1812b74d1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2859;

    // 0x1812b74d8: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3432;

    // 0x1812b74df: add rax, rsi
    rax = t35;

    // 0x1812b74e2: sub rsi, r9
    rsi = v6535;

    // 0x1812b74e5: or rdx, qword ptr [rbp - 0x10]
    rdx = v5335;

    // 0x1812b74e9: or rdx, r14
    rdx = v6553;

    // 0x1812b74ec: or rdx, r10
    rdx = v6560;

    // 0x1812b74ef: mov r8, qword ptr [rbp - 8]
    r8 = v5081;

    // 0x1812b74f6: or rdx, qword ptr [rbp - 0x48]
    rdx = v6576;

    // 0x1812b74fa: imul rdx, rsi
    rdx = v6545;

    // 0x1812b74fe: add rdx, r9
    rdx = v6590;

    // 0x1812b7501: mov r13, rcx
    r13 = v6461;

    // 0x1812b7513: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3820;

    // 0x1812b751d: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3447;

    // 0x1812b7524: sub rsi, rcx
    rsi = t36;

    // 0x1812b7527: imul rsi, r14
    rsi = v6643;

    // 0x1812b752f: add rsi, rcx
    rsi = t37;

    // 0x1812b7543: imul rcx, qword ptr [rbp - 0x148]
    rcx = t38;

    // 0x1812b754b: mov r9, qword ptr [rbp - 0x40]
    r9 = v5909;

    // 0x1812b754f: imul rcx, r9
    rcx = v6687;

    // 0x1812b7553: add rcx, qword ptr [rbp - 0x140]
    rcx = t39;

    // 0x1812b7570: imul rcx, r9
    rcx = v6718;

    // 0x1812b757f: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3473;

    // 0x1812b7586: sub rdi, rbx
    rdi = v6745;

    // 0x1812b759f: sub rcx, r15
    rcx = v6761;

    // 0x1812b75a2: sub rdi, r15
    rdi = v6747;

    // 0x1812b75a9: mov rdx, r8
    rdx = v6574;

    // 0x1812b75ac: add rsi, rcx
    rsi = v6783;

    // 0x1812b75af: sub rdi, rcx
    rdi = v6775;

    // 0x1812b75b2: imul rdi, qword ptr [rbp - 0x20]
    rdi = v6797;

    // 0x1812b75b7: add rdi, rsi
    rdi = v6805;

    // 0x1812b75cb: imul rcx, r9
    rcx = v6828;

    // 0x1812b75dc: imul rsi, qword ptr [rbp - 0x138]
    rsi = v3486;

    // 0x1812b75f5: mov r15, qword ptr [rbp - 0x100]
    r15 = v4285;

    // 0x1812b760a: add rcx, rsi
    rcx = v6867;

    // 0x1812b760d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4465;

    // 0x1812b7611: imul rcx, rdi
    rcx = v6869;

    // 0x1812b7615: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3036;

    // 0x1812b7639: add rdi, rbx
    rdi = v6883;

    // 0x1812b764a: add r11, r8
    r11 = v6891;

    // 0x1812b7651: add rdi, r11
    rdi = v6923;

    // 0x1812b7654: sub r8, r11
    r8 = v6891;

    // 0x1812b765b: add r9, r8
    r9 = v6935;

    // 0x1812b765e: mov r11, rdx
    r11 = v6787;

    // 0x1812b7665: add rdi, r9
    rdi = v6957;

    // 0x1812b7668: sub r8, r9
    r8 = v6935;

    // 0x1812b766f: add rdi, r12
    rdi = v6977;

    // 0x1812b7672: add r12, rbx
    r12 = v6883;

    // 0x1812b7675: add r8, qword ptr [rbp - 0xd0]
    r8 = v4512;

    // 0x1812b767c: sub r8, r12
    r8 = v6997;

    // 0x1812b7683: add r8, rdi
    r8 = v6981;

    // 0x1812b7697: sub rdx, rax
    rdx = t40;

    // 0x1812b769e: mov r12, r10
    r12 = v6007;

    // 0x1812b76a1: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3367;

    // 0x1812b76a5: mov rdi, rbx
    rdi = v7052;

    // 0x1812b76a8: sub rdi, rax
    rdi = t41;

    // 0x1812b76ab: sub rdi, rdx
    rdi = v7056;

    // 0x1812b76b8: add r8, rdi
    r8 = t42;

    // 0x1812b76bb: imul r8, r11
    r8 = v7074;

    // 0x1812b76bf: mov r9, rdi
    r9 = v7064;

    // 0x1812b76c2: sub r9, r8
    r9 = t43;

    // 0x1812b76cf: add r11, r9
    r11 = t44;

    // 0x1812b76d2: add rdi, qword ptr [rbp - 0xc8]
    rdi = t45;

    // 0x1812b76d9: mov r14, qword ptr [rbp - 0x10]
    r14 = v5335;

    // 0x1812b76dd: imul r11, r14
    r11 = v7098;

    // 0x1812b76e1: sub rdi, r8
    rdi = t46;

    // 0x1812b76e4: sub rdi, r11
    rdi = t47;

    // 0x1812b76f1: add r9, rdi
    r9 = t48;

    // 0x1812b76f4: add rdx, rax
    rdx = v6537;

    // 0x1812b76f7: add rdx, r8
    rdx = t49;

    // 0x1812b76fa: add rdx, r11
    rdx = t50;

    // 0x1812b7707: add rax, rdx
    rax = t51;

    // 0x1812b770a: mov r10, qword ptr [rbp - 0x48]
    r10 = v5500;

    // 0x1812b7712: add rax, r9
    rax = v7172;

    // 0x1812b771c: mov r11, qword ptr [rbp - 0x78]
    r11 = v2894;

    // 0x1812b7720: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4116;

    // 0x1812b773b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4706;

    // 0x1812b7745: sub rdx, rax
    rdx = v7233;

    // 0x1812b7748: mov rdi, rdx
    rdi = v7241;

    // 0x1812b7758: mov rdi, rbx
    rdi = v7052;

    // 0x1812b775e: add rdi, rax
    rdi = v7263;

    // 0x1812b7772: add rax, rdx
    rax = v7281;

    // 0x1812b779e: sub rsi, rdx
    rsi = v7318;

    // 0x1812b77ae: imul rdi, qword ptr [rbp - 8]
    rdi = v7350;

    // 0x1812b77c3: imul r8, r14
    r8 = v7372;

    // 0x1812b77db: sub rsi, r9
    rsi = v7384;

    // 0x1812b77eb: imul r10, qword ptr [rbp - 0x38]
    r10 = v7416;

    // 0x1812b77f0: add rax, r11
    rax = v7205;

    // 0x1812b77f6: add rax, rdx
    rax = v7436;

    // 0x1812b77ff: add rax, r9
    rax = v7460;

    // 0x1812b7816: mov r12, r13
    r12 = v6602;

    // 0x1812b7820: pop rbp
    rbp = v2057;

    // 0x1803aec39: mov rsp, r12
    rsp = v7502;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5943;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6129;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6284;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6413;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6594;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6666;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6697;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6726;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6809;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6844;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7017;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803aec49: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t52;
    *(uint8_t*)0x7fff001fee4e = t53;
    *(uint8_t*)0x7fff001fee4d = t54;
    *(uint8_t*)0x7fff001fee4c = t55;
    *(uint8_t*)0x7fff001fee4b = t56;
    *(uint8_t*)0x7fff001fee4a = t57;
    *(uint8_t*)0x7fff001fee49 = t58;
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
    *(uint8_t*)0x7fff001fee7f = t59;
    *(uint8_t*)0x7fff001fee7e = t60;
    *(uint8_t*)0x7fff001fee7d = t61;
    *(uint8_t*)0x7fff001fee7c = t62;
    *(uint8_t*)0x7fff001fee7b = t63;
    *(uint8_t*)0x7fff001fee7a = t64;
    *(uint8_t*)0x7fff001fee79 = t65;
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
    *(uint8_t*)0x7fff001fee27 = t66;
    *(uint8_t*)0x7fff001fee26 = t67;
    *(uint8_t*)0x7fff001fee25 = t68;
    *(uint8_t*)0x7fff001fee24 = t69;
    *(uint8_t*)0x7fff001fee23 = t70;
    *(uint8_t*)0x7fff001fee22 = t71;
    *(uint8_t*)0x7fff001fee21 = t72;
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
    *(uint8_t*)0x7fff001feebf = t73;
    *(uint8_t*)0x7fff001feebe = t74;
    *(uint8_t*)0x7fff001feebd = t75;
    *(uint8_t*)0x7fff001feebc = t76;
    *(uint8_t*)0x7fff001feebb = t77;
    *(uint8_t*)0x7fff001feeba = t78;
    *(uint8_t*)0x7fff001feeb9 = t79;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t80;
    *(uint8_t*)0x7fff001feec6 = t81;
    *(uint8_t*)0x7fff001feec5 = t82;
    *(uint8_t*)0x7fff001feec4 = t83;
    *(uint8_t*)0x7fff001feec3 = t84;
    *(uint8_t*)0x7fff001feec2 = t85;
    *(uint8_t*)0x7fff001feec1 = t86;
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
    *(uint8_t*)0x7fff001feee7 = t87;
    *(uint8_t*)0x7fff001feee6 = t88;
    *(uint8_t*)0x7fff001feee5 = t89;
    *(uint8_t*)0x7fff001feee4 = t90;
    *(uint8_t*)0x7fff001feee3 = t91;
    *(uint8_t*)0x7fff001feee2 = t92;
    *(uint8_t*)0x7fff001feee1 = t93;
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
    *(uint8_t*)0x7fff001feeff = t94;
    *(uint8_t*)0x7fff001feefe = t95;
    *(uint8_t*)0x7fff001feefd = t96;
    *(uint8_t*)0x7fff001feefc = t97;
    *(uint8_t*)0x7fff001feefb = t98;
    *(uint8_t*)0x7fff001feefa = t99;
    *(uint8_t*)0x7fff001feef9 = t100;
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
    *(uint8_t*)0x7fff001fef0f = t101;
    *(uint8_t*)0x7fff001fef0e = t102;
    *(uint8_t*)0x7fff001fef0d = t103;
    *(uint8_t*)0x7fff001fef0c = t104;
    *(uint8_t*)0x7fff001fef0b = t105;
    *(uint8_t*)0x7fff001fef0a = t106;
    *(uint8_t*)0x7fff001fef09 = t107;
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
    *(uint8_t*)0x7fff001fef37 = t108;
    *(uint8_t*)0x7fff001fef36 = t109;
    *(uint8_t*)0x7fff001fef35 = t110;
    *(uint8_t*)0x7fff001fef34 = t111;
    *(uint8_t*)0x7fff001fef33 = t112;
    *(uint8_t*)0x7fff001fef32 = t113;
    *(uint8_t*)0x7fff001fef31 = t114;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t115;
    *(uint8_t*)0x7fff001fef66 = t116;
    *(uint8_t*)0x7fff001fef65 = t117;
    *(uint8_t*)0x7fff001fef64 = t118;
    *(uint8_t*)0x7fff001fef63 = t119;
    *(uint8_t*)0x7fff001fef62 = t120;
    *(uint8_t*)0x7fff001fef61 = t121;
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
    *(uint8_t*)0x7fff001fef7f = t122;
    *(uint8_t*)0x7fff001fef7e = t123;
    *(uint8_t*)0x7fff001fef7d = t124;
    *(uint8_t*)0x7fff001fef7c = t125;
    *(uint8_t*)0x7fff001fef7b = t126;
    *(uint8_t*)0x7fff001fef7a = t127;
    *(uint8_t*)0x7fff001fef79 = t128;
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
    *(uint8_t*)0x7fff001fefbf = t129;
    *(uint8_t*)0x7fff001fefbe = t130;
    *(uint8_t*)0x7fff001fefbd = t131;
    *(uint8_t*)0x7fff001fefbc = t132;
    *(uint8_t*)0x7fff001fefbb = t133;
    *(uint8_t*)0x7fff001fefba = t134;
    *(uint8_t*)0x7fff001fefb9 = t135;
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

    // 0x1803d5591: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180efbd9f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180efbdb0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812b68bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t129;
    *(uint8_t*)0x7fff001fee36 = t130;
    *(uint8_t*)0x7fff001fee35 = t131;
    *(uint8_t*)0x7fff001fee34 = t132;
    *(uint8_t*)0x7fff001fee33 = t133;
    *(uint8_t*)0x7fff001fee32 = t134;
    *(uint8_t*)0x7fff001fee31 = t135;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812b68d1: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t136;
    *(uint8_t*)0x7fff001fecee = t137;
    *(uint8_t*)0x7fff001feced = t138;
    *(uint8_t*)0x7fff001fecec = t139;
    *(uint8_t*)0x7fff001feceb = t140;
    *(uint8_t*)0x7fff001fecea = t141;
    *(uint8_t*)0x7fff001fece9 = t142;
    *(uint64_t*)0x7fff001fece8 = v2794;

    // 0x1812b68e6: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t143;
    *(uint8_t*)0x7fff001fecf6 = t144;
    *(uint8_t*)0x7fff001fecf5 = t145;
    *(uint8_t*)0x7fff001fecf4 = t146;
    *(uint8_t*)0x7fff001fecf3 = t147;
    *(uint8_t*)0x7fff001fecf2 = t148;
    *(uint8_t*)0x7fff001fecf1 = t149;
    *(uint64_t*)0x7fff001fecf0 = v2809;

    // 0x1812b6902: cmp rcx, 0x54
    *(bytes<0>*)<sym> = t150;

    // 0x1812b6906: adc edx, 0
    *(bytes<0>*)<sym> = t151;

    // 0x1812b6925: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x47f9a7210c6ed2e6;

    // 0x1812b6931: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x7f;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xb6;
    *(uint64_t*)0x7fff001fedb8 = v2894;

    // 0x1812b6941: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x76d2d1bbd52631f2;

    // 0x1812b6947: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x1812b6956: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x76d2d1bbd52631f1;

    // 0x1812b6959: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0xe4;
    *(uint8_t*)0x7fff001fee1e = 0xe5;
    *(uint8_t*)0x7fff001fee1d = 0x4f;
    *(uint8_t*)0x7fff001fee1c = 0x7f;
    *(uint8_t*)0x7fff001fee1b = 0x97;
    *(uint8_t*)0x7fff001fee1a = 0xfd;
    *(uint8_t*)0x7fff001fee19 = 0x36;
    *(uint64_t*)0x7fff001fee18 = v2859;

    // 0x1812b6961: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2961;

    // 0x1812b69aa: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3036;

    // 0x1812b6a1a: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3049;

    // 0x1812b6a50: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3149;

    // 0x1812b6aaf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b6ab2: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1812b6ab9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x40;
    *(uint8_t*)0x7fff001fedb6 = 0xc5;
    *(uint8_t*)0x7fff001fedb5 = 0x76;
    *(uint8_t*)0x7fff001fedb4 = 0xdb;
    *(uint8_t*)0x7fff001fedb3 = 0x95;
    *(uint8_t*)0x7fff001fedb2 = 0xf6;
    *(uint8_t*)0x7fff001fedb1 = 0xf8;
    *(uint64_t*)0x7fff001fedb0 = v3367;

    // 0x1812b6ac1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t152;
    *(uint8_t*)0x7fff001fed5e = t153;
    *(uint8_t*)0x7fff001fed5d = t154;
    *(uint8_t*)0x7fff001fed5c = t155;
    *(uint8_t*)0x7fff001fed5b = t156;
    *(uint8_t*)0x7fff001fed5a = t157;
    *(uint8_t*)0x7fff001fed59 = t158;
    *(uint64_t*)0x7fff001fed58 = v3380;

    // 0x1812b6acc: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t159;
    *(uint8_t*)0x7fff001fed56 = t160;
    *(uint8_t*)0x7fff001fed55 = t161;
    *(uint8_t*)0x7fff001fed54 = t162;
    *(uint8_t*)0x7fff001fed53 = t163;
    *(uint8_t*)0x7fff001fed52 = t164;
    *(uint8_t*)0x7fff001fed51 = t165;
    *(uint64_t*)0x7fff001fed50 = v3393;

    // 0x1812b6ad7: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t166;
    *(uint8_t*)0x7fff001fed4e = t167;
    *(uint8_t*)0x7fff001fed4d = t168;
    *(uint8_t*)0x7fff001fed4c = t169;
    *(uint8_t*)0x7fff001fed4b = t170;
    *(uint8_t*)0x7fff001fed4a = t171;
    *(uint8_t*)0x7fff001fed49 = t172;
    *(uint64_t*)0x7fff001fed48 = v3406;

    // 0x1812b6ae5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t173;
    *(uint8_t*)0x7fff001fed2e = t174;
    *(uint8_t*)0x7fff001fed2d = t175;
    *(uint8_t*)0x7fff001fed2c = t176;
    *(uint8_t*)0x7fff001fed2b = t177;
    *(uint8_t*)0x7fff001fed2a = t178;
    *(uint8_t*)0x7fff001fed29 = t179;
    *(uint64_t*)0x7fff001fed28 = v3419;

    // 0x1812b6af3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t180;
    *(uint8_t*)0x7fff001fed16 = t181;
    *(uint8_t*)0x7fff001fed15 = t182;
    *(uint8_t*)0x7fff001fed14 = t183;
    *(uint8_t*)0x7fff001fed13 = t184;
    *(uint8_t*)0x7fff001fed12 = t185;
    *(uint8_t*)0x7fff001fed11 = t186;
    *(uint64_t*)0x7fff001fed10 = v3432;

    // 0x1812b6b08: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t187;
    *(uint8_t*)0x7fff001fed0e = t188;
    *(uint8_t*)0x7fff001fed0d = t189;
    *(uint8_t*)0x7fff001fed0c = t190;
    *(uint8_t*)0x7fff001fed0b = t191;
    *(uint8_t*)0x7fff001fed0a = t192;
    *(uint8_t*)0x7fff001fed09 = t193;
    *(uint64_t*)0x7fff001fed08 = v3447;

    // 0x1812b6b16: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v3460;

    // 0x1812b6b21: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t194;
    *(uint8_t*)0x7fff001fed06 = t195;
    *(uint8_t*)0x7fff001fed05 = t196;
    *(uint8_t*)0x7fff001fed04 = t197;
    *(uint8_t*)0x7fff001fed03 = t198;
    *(uint8_t*)0x7fff001fed02 = t199;
    *(uint8_t*)0x7fff001fed01 = t200;
    *(uint64_t*)0x7fff001fed00 = v3473;

    // 0x1812b6b2f: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t201;
    *(uint8_t*)0x7fff001fecfe = t202;
    *(uint8_t*)0x7fff001fecfd = t203;
    *(uint8_t*)0x7fff001fecfc = t204;
    *(uint8_t*)0x7fff001fecfb = t205;
    *(uint8_t*)0x7fff001fecfa = t206;
    *(uint8_t*)0x7fff001fecf9 = t207;
    *(uint64_t*)0x7fff001fecf8 = v3486;

    // 0x1812b6b3a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3499;

    // 0x1812b6b5a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3541;

    // 0x1812b6b88: cmp edi, 0x78
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b6b9f: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812b6bed: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3527;

    // 0x1812b6c40: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x80;
    *(uint8_t*)0x7fff001fed22 = 0x2e;
    *(uint8_t*)0x7fff001fed21 = 0x9c;
    *(uint64_t*)0x7fff001fed20 = v3820;

    // 0x1812b6d1b: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3578;

    // 0x1812b6d2d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4098;

    // 0x1812b6d34: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x83;
    *(uint8_t*)0x7fff001fed1e = 0xa3;
    *(uint8_t*)0x7fff001fed1d = 0xb3;
    *(uint8_t*)0x7fff001fed1c = 0xcf;
    *(uint8_t*)0x7fff001fed1b = 0xf1;
    *(uint8_t*)0x7fff001fed1a = 0x5b;
    *(uint8_t*)0x7fff001fed19 = 0xca;
    *(uint64_t*)0x7fff001fed18 = v4116;

    // 0x1812b6d8b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x628bd03907bc754a;

    // 0x1812b6dca: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4285;

    // 0x1812b6e61: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4465;

    // 0x1812b6e79: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0xef;
    *(uint8_t*)0x7fff001fed76 = 0x5b;
    *(uint8_t*)0x7fff001fed75 = 0xdf;
    *(uint8_t*)0x7fff001fed74 = 0xfe;
    *(uint8_t*)0x7fff001fed73 = 0xbd;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xbf;
    *(uint64_t*)0x7fff001fed70 = v4492;

    // 0x1812b6e9b: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0xf0;
    *(uint8_t*)0x7fff001fedde = 0xa3;
    *(uint8_t*)0x7fff001feddd = 0xd6;
    *(uint8_t*)0x7fff001feddc = 0x70;
    *(uint8_t*)0x7fff001feddb = 0x58;
    *(uint8_t*)0x7fff001fedda = 0x28;
    *(uint8_t*)0x7fff001fedd9 = 0x3c;
    *(uint64_t*)0x7fff001fedd8 = v4376;

    // 0x1812b6ebb: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x1;
    *(uint8_t*)0x7fff001ff023 = 0x80;
    *(uint8_t*)0x7fff001ff022 = 0x2e;
    *(uint8_t*)0x7fff001ff021 = 0x9c;
    *(uint64_t*)0x7fff001ff020 = v4567;

    // 0x1812b6edc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x7e;
    *(uint8_t*)0x7fff001fed86 = 0x76;
    *(uint8_t*)0x7fff001fed85 = 0xea;
    *(uint8_t*)0x7fff001fed84 = 0x9b;
    *(uint8_t*)0x7fff001fed83 = 0x90;
    *(uint8_t*)0x7fff001fed82 = 0xb3;
    *(uint8_t*)0x7fff001fed81 = 0x8e;
    *(uint64_t*)0x7fff001fed80 = v4611;

    // 0x1812b6ef3: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4635;

    // 0x1812b6f29: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xc3;
    *(uint8_t*)0x7fff001fed3e = 0x32;
    *(uint8_t*)0x7fff001fed3d = 0xef;
    *(uint8_t*)0x7fff001fed3c = 0xd1;
    *(uint8_t*)0x7fff001fed3b = 0x75;
    *(uint8_t*)0x7fff001fed3a = 0xef;
    *(uint8_t*)0x7fff001fed39 = 0xf1;
    *(uint64_t*)0x7fff001fed38 = v4706;

    // 0x1812b6fb4: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4865;

    // 0x1812b6ffa: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4945;

    // 0x1812b7057: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5034;

    // 0x1812b7060: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5081;

    // 0x1812b713c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5335;

    // 0x1812b7157: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4512;

    // 0x1812b718f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfa360dde86a1b5a4;

    // 0x1812b71ce: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0xac;
    *(uint8_t*)0x7fff001fed6e = 0x11;
    *(uint8_t*)0x7fff001fed6d = 0xc0;
    *(uint8_t*)0x7fff001fed6c = 0xc7;
    *(uint8_t*)0x7fff001fed6b = 0x58;
    *(uint8_t*)0x7fff001fed6a = 0x9d;
    *(uint8_t*)0x7fff001fed69 = 0x8d;
    *(uint64_t*)0x7fff001fed68 = v5518;

    // 0x1812b7226: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5500;

    // 0x1812b726e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x31;
    *(uint8_t*)0x7fff001fee0e = 0xb;
    *(uint8_t*)0x7fff001fee0d = 0x71;
    *(uint8_t*)0x7fff001fee0c = 0x9e;
    *(uint8_t*)0x7fff001fee0b = 0xb9;
    *(uint8_t*)0x7fff001fee0a = 0x9d;
    *(uint8_t*)0x7fff001fee09 = 0xfd;
    *(uint64_t*)0x7fff001fee08 = v5744;

    // 0x1812b7282: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5776;

    // 0x1812b72db: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5909;

    // 0x1812b7302: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = 0x31;
    *(uint8_t*)0x7fff001fee46 = 0xb;
    *(uint8_t*)0x7fff001fee45 = 0x71;
    *(uint8_t*)0x7fff001fee44 = 0x9e;
    *(uint8_t*)0x7fff001fee43 = 0xb9;
    *(uint8_t*)0x7fff001fee42 = 0x9d;
    *(uint8_t*)0x7fff001fee41 = 0xfd;
    *(uint64_t*)0x7fff001fee40 = v5752;

    // 0x1812b7306: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
    *(uint64_t*)0x7fff001fee48 = v5943;

    // 0x1812b7395: mov qword ptr [r13 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t215;
    *(uint8_t*)0x7fff001fee7e = t216;
    *(uint8_t*)0x7fff001fee7d = t217;
    *(uint8_t*)0x7fff001fee7c = t218;
    *(uint8_t*)0x7fff001fee7b = t219;
    *(uint8_t*)0x7fff001fee7a = t220;
    *(uint8_t*)0x7fff001fee79 = t221;
    *(uint64_t*)0x7fff001fee78 = v6129;

    // 0x1812b7490: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1812b74a2: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t222;
    *(uint8_t*)0x7fff001feebe = t223;
    *(uint8_t*)0x7fff001feebd = t224;
    *(uint8_t*)0x7fff001feebc = t225;
    *(uint8_t*)0x7fff001feebb = t226;
    *(uint8_t*)0x7fff001feeba = t227;
    *(uint8_t*)0x7fff001feeb9 = t228;
    *(uint64_t*)0x7fff001feeb8 = v6284;

    // 0x1812b74a6: cmp r9, rsi
    *(bytes<0>*)<sym> = v6433;

    // 0x1812b74ac: mov qword ptr [rcx + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t229;
    *(uint8_t*)0x7fff001feec6 = t230;
    *(uint8_t*)0x7fff001feec5 = t231;
    *(uint8_t*)0x7fff001feec4 = t232;
    *(uint8_t*)0x7fff001feec3 = t233;
    *(uint8_t*)0x7fff001feec2 = t234;
    *(uint8_t*)0x7fff001feec1 = t235;
    *(uint64_t*)0x7fff001feec0 = v6413;

    // 0x1812b7504: mov qword ptr [rcx + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t236;
    *(uint8_t*)0x7fff001feefe = t237;
    *(uint8_t*)0x7fff001feefd = t238;
    *(uint8_t*)0x7fff001feefc = t239;
    *(uint8_t*)0x7fff001feefb = t240;
    *(uint8_t*)0x7fff001feefa = t241;
    *(uint8_t*)0x7fff001feef9 = t242;
    *(uint64_t*)0x7fff001feef8 = v6594;

    // 0x1812b752b: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5738;

    // 0x1812b7532: mov qword ptr [r13 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t243;
    *(uint8_t*)0x7fff001fef0e = t244;
    *(uint8_t*)0x7fff001fef0d = t245;
    *(uint8_t*)0x7fff001fef0c = t246;
    *(uint8_t*)0x7fff001fef0b = t247;
    *(uint8_t*)0x7fff001fef0a = t248;
    *(uint8_t*)0x7fff001fef09 = t249;
    *(uint64_t*)0x7fff001fef08 = v6666;

    // 0x1812b755a: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t250;
    *(uint8_t*)0x7fff001fef36 = t251;
    *(uint8_t*)0x7fff001fef35 = t252;
    *(uint8_t*)0x7fff001fef34 = t253;
    *(uint8_t*)0x7fff001fef33 = t254;
    *(uint8_t*)0x7fff001fef32 = t255;
    *(uint8_t*)0x7fff001fef31 = t256;
    *(uint64_t*)0x7fff001fef30 = v6697;

    // 0x1812b7578: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6726;

    // 0x1812b75ba: mov qword ptr [r13 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
    *(uint64_t*)0x7fff001fef60 = v6809;

    // 0x1812b75e4: mov qword ptr [r13 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t264;
    *(uint8_t*)0x7fff001fef7e = t265;
    *(uint8_t*)0x7fff001fef7d = t266;
    *(uint8_t*)0x7fff001fef7c = t267;
    *(uint8_t*)0x7fff001fef7b = t268;
    *(uint8_t*)0x7fff001fef7a = t269;
    *(uint8_t*)0x7fff001fef79 = t270;
    *(uint64_t*)0x7fff001fef78 = v6844;

    // 0x1812b7686: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7017;

    // 0x1812b7715: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t271;
    *(uint8_t*)0x7fff001fefde = t272;
    *(uint8_t*)0x7fff001fefdd = t273;
    *(uint8_t*)0x7fff001fefdc = t274;
    *(uint8_t*)0x7fff001fefdb = t275;
    *(uint8_t*)0x7fff001fefda = t276;
    *(uint8_t*)0x7fff001fefd9 = t277;
    *(uint64_t*)0x7fff001fefd8 = v7186;

    // 0x1812b7775: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3d;
    *(uint8_t*)0x7fff001fefe1 = 0xa1;
    *(uint64_t*)0x7fff001fefe0 = v7293;

    // 0x1803aec3c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xec;
    *(uint64_t*)0x7fff001fee38 = 0x1803aec41;

    // 0x1803aec49: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xec;
    *(uint64_t*)0x7fff001feff8 = 0x1803aec4b;

    // 0x1762: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

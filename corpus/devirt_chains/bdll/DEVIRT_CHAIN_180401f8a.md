# Devirtualized pseudocode — chain bdll_180401f8a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180401f8a` |
| seed | `0x76ce8a97060b8322` |
| insns_emulated | `907` |
| expected_insns | `815` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 797 |
| raw mem_writes | 1166 |
| stmts after lifting | 1963 |
| constant-only writes before fold | 1309 |
| constant-only writes after fold  | 1309 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 637 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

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
    t1 = (v2805 - v2820)
    t2 = (v2912 + v2893)
    t3 = (v2993 + v2974)
    t4 = (v3356 - v2820)
    t5 = (v3614 - v3590)
    t6 = (v3616 - v3383)
    t7 = (v3632 + v3624)
    t8 = (v3844 - v3393)
    t9 = (v3846 + v3826)
   t10 = (v3854 - v3862)
   t11 = (v3874 + v3866)
   t12 = (v3896 - v3393)
   t13 = (v3927 + v3912)
   t14 = (v3942 + v3934)
   t15 = (v5888 - v5890)
   t16 = (v5900 + v5890)
   t17 = (v5914 - v5904)
   t18 = (v5929 + v5921)
   t19 = (v6125 - v5945)
   t20 = (v5183 - v5945)
   t21 = (v6219 - v3027)
   t22 = (v6235 + v6233)
   t23 = (v5886 + v6233)
   t24 = (v6249 - v6245)
   t25 = (v6269 - v6245)
   t26 = (v6237 - v6245)
   t27 = (v6245 + v6211)
   t28 = (v6374 - v6376)
   t29 = (v6536 + v3068)
   t30 = (v6553 + v6426)
   t31 = (v6229 + v3027)
   t32 = (v6578 - v6585)
   t33 = (v6601 + v6593)
   t34 = (v6623 - v6615)
   t35 = (v6637 - v6615)
   t36 = (v6686 + v2805)
   t37 = (v6696 + v6211)
   t38 = (v7064 * v7062)
   t39 = (v7070 >> 0x20)
   t40 = (v7079 >> 0x3c)
   t41 = (v7072 >> (zext<64>(extract<7:0>(v7081)) & 0x3f))
   t42 = (v7088 ^ v7066)
   t43 = (v7095 * v7062)
   t44 = (v7102 ^ v7060)
   t45 = (v7113 * v7106)
   t46 = (v7119 ^ v7115)
   t47 = (v7106 * v7136)
   t48 = (v7142 ^ v7138)
   t49 = extract<63:0>(bvudiv(0x0, zext<?>(v6950)))
   t50 = extract<63:0>(bvurem(0x0, zext<?>(v6950)))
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
  t142 = extract<63:56>(v2914)
  t143 = extract<55:48>(v2914)
  t144 = extract<47:40>(v2914)
  t145 = extract<39:32>(v2914)
  t146 = extract<31:24>(v2914)
  t147 = extract<23:16>(v2914)
  t148 = extract<15:8>(v2914)
  t149 = extract<63:56>(v2995)
  t150 = extract<55:48>(v2995)
  t151 = extract<47:40>(v2995)
  t152 = extract<39:32>(v2995)
  t153 = extract<31:24>(v2995)
  t154 = extract<23:16>(v2995)
  t155 = extract<15:8>(v2995)
  t156 = extract<63:56>(v3027)
  t157 = extract<55:48>(v3027)
  t158 = extract<47:40>(v3027)
  t159 = extract<39:32>(v3027)
  t160 = extract<31:24>(v3027)
  t161 = extract<23:16>(v3027)
  t162 = extract<15:8>(v3027)
  t163 = extract<63:56>(v3040)
  t164 = extract<55:48>(v3040)
  t165 = extract<47:40>(v3040)
  t166 = extract<39:32>(v3040)
  t167 = extract<31:24>(v3040)
  t168 = extract<23:16>(v3040)
  t169 = extract<15:8>(v3040)
  t170 = extract<63:56>(v3068)
  t171 = extract<55:48>(v3068)
  t172 = extract<47:40>(v3068)
  t173 = extract<39:32>(v3068)
  t174 = extract<31:24>(v3068)
  t175 = extract<23:16>(v3068)
  t176 = extract<15:8>(v3068)
  t177 = extract<63:56>(v3081)
  t178 = extract<55:48>(v3081)
  t179 = extract<47:40>(v3081)
  t180 = extract<39:32>(v3081)
  t181 = extract<31:24>(v3081)
  t182 = extract<23:16>(v3081)
  t183 = extract<15:8>(v3081)
  t184 = extract<63:56>(v3094)
  t185 = extract<55:48>(v3094)
  t186 = extract<47:40>(v3094)
  t187 = extract<39:32>(v3094)
  t188 = extract<31:24>(v3094)
  t189 = extract<23:16>(v3094)
  t190 = extract<15:8>(v3094)
  t191 = extract<63:56>(v3122)
  t192 = extract<55:48>(v3122)
  t193 = extract<47:40>(v3122)
  t194 = extract<39:32>(v3122)
  t195 = extract<31:24>(v3122)
  t196 = extract<23:16>(v3122)
  t197 = extract<15:8>(v3122)
  t198 = extract<63:56>(v3148)
  t199 = extract<55:48>(v3148)
  t200 = extract<47:40>(v3148)
  t201 = extract<39:32>(v3148)
  t202 = extract<31:24>(v3148)
  t203 = extract<23:16>(v3148)
  t204 = extract<15:8>(v3148)
  t205 = extract<63:56>(v3120)
  t206 = extract<55:48>(v3120)
  t207 = extract<47:40>(v3120)
  t208 = extract<39:32>(v3120)
  t209 = extract<31:24>(v3120)
  t210 = extract<23:16>(v3120)
  t211 = extract<15:8>(v3120)
  t212 = extract<63:56>(v6167)
  t213 = extract<55:48>(v6167)
  t214 = extract<47:40>(v6167)
  t215 = extract<39:32>(v6167)
  t216 = extract<31:24>(v6167)
  t217 = extract<23:16>(v6167)
  t218 = extract<15:8>(v6167)
  t219 = extract<63:56>(v6345)
  t220 = extract<55:48>(v6345)
  t221 = extract<47:40>(v6345)
  t222 = extract<39:32>(v6345)
  t223 = extract<31:24>(v6345)
  t224 = extract<23:16>(v6345)
  t225 = extract<15:8>(v6345)
  t226 = extract<63:56>(v6557)
  t227 = extract<55:48>(v6557)
  t228 = extract<47:40>(v6557)
  t229 = extract<39:32>(v6557)
  t230 = extract<31:24>(v6557)
  t231 = extract<23:16>(v6557)
  t232 = extract<15:8>(v6557)
  t233 = extract<63:56>(v6667)
  t234 = extract<55:48>(v6667)
  t235 = extract<47:40>(v6667)
  t236 = extract<39:32>(v6667)
  t237 = extract<31:24>(v6667)
  t238 = extract<23:16>(v6667)
  t239 = extract<15:8>(v6667)
  t240 = extract<63:56>(v6700)
  t241 = extract<55:48>(v6700)
  t242 = extract<47:40>(v6700)
  t243 = extract<39:32>(v6700)
  t244 = extract<31:24>(v6700)
  t245 = extract<23:16>(v6700)
  t246 = extract<15:8>(v6700)
  t247 = extract<63:56>(v6735)
  t248 = extract<55:48>(v6735)
  t249 = extract<47:40>(v6735)
  t250 = extract<39:32>(v6735)
  t251 = extract<31:24>(v6735)
  t252 = extract<23:16>(v6735)
  t253 = extract<15:8>(v6735)
  t254 = extract<63:56>(v6986)
  t255 = extract<55:48>(v6986)
  t256 = extract<47:40>(v6986)
  t257 = extract<39:32>(v6986)
  t258 = extract<31:24>(v6986)
  t259 = extract<23:16>(v6986)
  t260 = extract<15:8>(v6986)
  t261 = extract<63:56>(v6944)
  t262 = extract<55:48>(v6944)
  t263 = extract<47:40>(v6944)
  t264 = extract<39:32>(v6944)
  t265 = extract<31:24>(v6944)
  t266 = extract<23:16>(v6944)
  t267 = extract<15:8>(v6944)
  t268 = extract<63:56>(v6978)
  t269 = extract<55:48>(v6978)
  t270 = extract<47:40>(v6978)
  t271 = extract<39:32>(v6978)
  t272 = extract<31:24>(v6978)
  t273 = extract<23:16>(v6978)
  t274 = extract<15:8>(v6978)
  t275 = (v6972 & v7121)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18119ea3f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1810c4759: mov rbp, rsp
    rbp = v2770;

    // 0x1810c4763: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1810c4772: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1810c4781: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1810c478d: sub rax, r14
    rax = t1;

    // 0x1810c47bf: mov rcx, rsi
    rcx = v2873;

    // 0x1810c47d6: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1810c47db: add rcx, rdx
    rcx = t2;

    // 0x1810c4814: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1810c481c: add rdx, rcx
    rdx = t3;

    // 0x1810c4826: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1810c482e: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1810c4837: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1810c4843: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1810c4857: mov r15, qword ptr [r12 + 0xa0]
    r15 = v2055;

    // 0x1810c4866: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1810c4875: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1810c4893: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x1810c489b: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1810c48a7: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1810c48b3: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1810c48d1: mov r8, rax
    r8 = v3161;

    // 0x1810c48ea: or rdx, r8
    rdx = v3176;

    // 0x1810c490e: add rsi, rax
    rsi = v3279;

    // 0x1810c4950: mov rax, r15
    rax = v3068;

    // 0x1810c4953: sub rax, r14
    rax = t4;

    // 0x1810c495e: mov rcx, r10
    rcx = v3053;

    // 0x1810c4961: mov r15, r10
    r15 = v3053;

    // 0x1810c4967: mov r10, r14
    r10 = v2820;

    // 0x1810c49f0: imul rsi, rax
    rsi = v3525;

    // 0x1810c4a1d: mov rax, r11
    rax = v2818;

    // 0x1810c4a24: mov r11, r8
    r11 = v3586;

    // 0x1810c4a36: mov rbx, r13
    rbx = v3120;

    // 0x1810c4a39: sub rbx, rdi
    rbx = t5;

    // 0x1810c4a3c: sub rbx, r15
    rbx = t6;

    // 0x1810c4a49: add r8, rbx
    r8 = t7;

    // 0x1810c4a64: sub rbx, r8
    rbx = v3651;

    // 0x1810c4a7a: add rdx, r8
    rdx = v3700;

    // 0x1810c4a81: add rdx, rdi
    rdx = v3708;

    // 0x1810c4a91: mov r14, qword ptr [rbp - 0x48]
    r14 = v3135;

    // 0x1810c4a95: sub rsi, r14
    rsi = v3730;

    // 0x1810c4aac: mov rsi, rdi
    rsi = v3749;

    // 0x1810c4ab3: add rsi, r14
    rsi = v3737;

    // 0x1810c4ace: mov rdi, rax
    rdi = v3584;

    // 0x1810c4af5: mov rdx, r13
    rdx = v3120;

    // 0x1810c4af8: sub rdx, r10
    rdx = t8;

    // 0x1810c4afb: add rdx, rax
    rdx = t9;

    // 0x1810c4afe: imul rsi, qword ptr [rbp - 8]
    rsi = v3816;

    // 0x1810c4b03: sub rdx, rsi
    rdx = t10;

    // 0x1810c4b10: add rax, rdx
    rax = t11;

    // 0x1810c4b17: add rax, rsi
    rax = v3862;

    // 0x1810c4b1a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3148;

    // 0x1810c4b1e: sub rdx, r10
    rdx = t12;

    // 0x1810c4b21: mov rcx, r9
    rcx = v2847;

    // 0x1810c4b28: mov rsi, rdx
    rsi = v3898;

    // 0x1810c4b3c: add rdx, rsi
    rdx = t13;

    // 0x1810c4b49: add rbx, rdx
    rbx = t14;

    // 0x1810c4b56: mov r10, r14
    r10 = v3737;

    // 0x1810c4b59: mov rsi, r14
    rsi = v3737;

    // 0x1810c4b5c: xor rsi, rdx
    rsi = v3952;

    // 0x1810c4b63: mov rcx, rsi
    rcx = v3965;

    // 0x1810c4b6a: mov r8, rsi
    r8 = v3965;

    // 0x1810c4b7e: xor r14, rdi
    r14 = v3994;

    // 0x1810c4b85: mov rcx, r14
    rcx = v4003;

    // 0x1810c4b8c: mov r15, r14
    r15 = v4003;

    // 0x1810c4bbe: mov rdi, r10
    rdi = v3954;

    // 0x1810c4bc1: xor rdi, rsi
    rdi = v4071;

    // 0x1810c4bc8: mov rcx, rdi
    rcx = v4082;

    // 0x1810c4bcf: mov r15, rdi
    r15 = v4082;

    // 0x1810c4bfa: mov rdi, r10
    rdi = v3954;

    // 0x1810c4bfd: xor rdi, rsi
    rdi = v4138;

    // 0x1810c4c04: mov rcx, rdi
    rcx = v4149;

    // 0x1810c4c0b: mov r15, rdi
    r15 = v4149;

    // 0x1810c4c56: mov r15, r10
    r15 = v3954;

    // 0x1810c4c59: xor r15, r14
    r15 = v4258;

    // 0x1810c4c60: mov rcx, r15
    rcx = v4269;

    // 0x1810c4c6e: mov r12, r15
    r12 = v4269;

    // 0x1810c4ca7: mov r15, r10
    r15 = v3954;

    // 0x1810c4caa: xor r15, r8
    r15 = v4359;

    // 0x1810c4cb1: mov rcx, r15
    rcx = v4370;

    // 0x1810c4cb8: mov rdi, r15
    rdi = v4370;

    // 0x1810c4ccc: mov r13, r10
    r13 = v3954;

    // 0x1810c4ccf: xor r13, r12
    r13 = v4399;

    // 0x1810c4cd6: mov rcx, r13
    rcx = v4410;

    // 0x1810c4cdd: mov r14, r13
    r14 = v4410;

    // 0x1810c4d0f: mov r13, r10
    r13 = v3954;

    // 0x1810c4d12: mov r8, r10
    r8 = v3954;

    // 0x1810c4d15: xor r8, rdi
    r8 = v4477;

    // 0x1810c4d1c: mov rcx, r8
    rcx = v4490;

    // 0x1810c4d23: mov r12, r8
    r12 = v4490;

    // 0x1810c4d48: mov r10, qword ptr [rbp - 0x40]
    r10 = v3797;

    // 0x1810c4d4f: mov r9, qword ptr [rbp - 8]
    r9 = v3482;

    // 0x1810c4d64: sub r8, r11
    r8 = v4574;

    // 0x1810c4d67: imul r8, rdx
    r8 = v4576;

    // 0x1810c4d7c: mov r12, r13
    r12 = v4479;

    // 0x1810c4d7f: mov rdx, r13
    rdx = v4479;

    // 0x1810c4d82: xor r12, r15
    r12 = v4597;

    // 0x1810c4d89: mov rcx, r12
    rcx = v4610;

    // 0x1810c4d90: mov r13, r12
    r13 = v4610;

    // 0x1810c4da1: mov r12, r9
    r12 = v4554;

    // 0x1810c4dd3: mov rsi, rdx
    rsi = v4601;

    // 0x1810c4dd6: xor rsi, rax
    rsi = v4696;

    // 0x1810c4ddd: mov rcx, rsi
    rcx = v4707;

    // 0x1810c4de4: mov rdi, rsi
    rdi = v4707;

    // 0x1810c4df8: add r8, r11
    r8 = v4584;

    // 0x1810c4e0f: add rdx, r8
    rdx = v4754;

    // 0x1810c4e1c: mov r8, r9
    r8 = v4683;

    // 0x1810c4e1f: xor r8, rdi
    r8 = v4792;

    // 0x1810c4e26: mov rcx, r8
    rcx = v4803;

    // 0x1810c4e2d: mov rax, r8
    rax = v4803;

    // 0x1810c4e41: mov r14, r9
    r14 = v4683;

    // 0x1810c4e44: xor r14, r11
    r14 = v4832;

    // 0x1810c4e4b: mov rcx, r14
    rcx = v4843;

    // 0x1810c4e52: mov rsi, r14
    rsi = v4843;

    // 0x1810c4e6d: mov r13, qword ptr [rbp - 0x20]
    r13 = v3588;

    // 0x1810c4eb5: mov r11, r9
    r11 = v4683;

    // 0x1810c4eb8: xor r11, rax
    r11 = v4968;

    // 0x1810c4ebf: mov rcx, r11
    rcx = v4979;

    // 0x1810c4ec6: mov r14, r11
    r14 = v4979;

    // 0x1810c4f03: mov r11, r9
    r11 = v4683;

    // 0x1810c4f06: mov r12, r9
    r12 = v4683;

    // 0x1810c4f0d: xor r11, r8
    r11 = v5064;

    // 0x1810c4f14: mov rcx, r11
    rcx = v5088;

    // 0x1810c4f1b: mov r14, r11
    r14 = v5088;

    // 0x1810c4f49: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3908;

    // 0x1810c4f4d: mov rcx, qword ptr [rcx + r11]
    rcx = v3448;

    // 0x1810c4f55: mov r14, qword ptr [rbx + r11]
    r14 = v3448;

    // 0x1810c4f6e: mov r11, r8
    r11 = v5202;

    // 0x1810c4f82: mov r8, r12
    r8 = v5068;

    // 0x1810c4f85: xor r8, rax
    r8 = v5222;

    // 0x1810c4f8c: mov rcx, r8
    rcx = v5233;

    // 0x1810c4f93: mov r9, r8
    r9 = v5233;

    // 0x1810c4fab: mov rax, r9
    rax = v5273;

    // 0x1810c4fb1: sub rax, rdi
    rax = v5293;

    // 0x1810c4fcb: mov r8, r14
    r8 = v5183;

    // 0x1810c4fd5: mov rcx, r8
    rcx = v5330;

    // 0x1810c4fdc: mov rsi, r8
    rsi = v5330;

    // 0x1810c4ff3: mov r13, r14
    r13 = v5183;

    // 0x1810c4ffd: mov rcx, r13
    rcx = v5377;

    // 0x1810c5004: mov r8, r13
    r8 = v5377;

    // 0x1810c5026: mov r9, r14
    r9 = v5183;

    // 0x1810c5030: mov rcx, r9
    rcx = v5439;

    // 0x1810c5037: mov r13, r9
    r13 = v5439;

    // 0x1810c506c: mov r12, r10
    r12 = v4550;

    // 0x1810c506f: mov r10, qword ptr [rbp - 0x18]
    r10 = v2847;

    // 0x1810c507a: add r8, rdx
    r8 = v4784;

    // 0x1810c50ad: mov r11, r14
    r11 = v5183;

    // 0x1810c50b7: mov rcx, r11
    rcx = v5585;

    // 0x1810c50be: mov r13, r11
    r13 = v5585;

    // 0x1810c50f7: mov r11, r14
    r11 = v5183;

    // 0x1810c5101: mov rcx, r11
    rcx = v5671;

    // 0x1810c5108: mov r13, r11
    r13 = v5671;

    // 0x1810c511f: sub r13, rdi
    r13 = v5718;

    // 0x1810c5122: sub r13, rbx
    r13 = v5726;

    // 0x1810c5125: sub r13, rax
    r13 = v5734;

    // 0x1810c5139: add r8, rax
    r8 = v5760;

    // 0x1810c514d: add rax, rcx
    rax = v5778;

    // 0x1810c5150: mov r8, rax
    r8 = v5790;

    // 0x1810c5173: add rcx, rsi
    rcx = v5817;

    // 0x1810c5176: mov rax, qword ptr [rbp - 0x30]
    rax = v4556;

    // 0x1810c517a: imul rcx, rax
    rcx = v5819;

    // 0x1810c5196: mov rdi, rcx
    rdi = v5862;

    // 0x1810c51a0: or r15, rax
    r15 = v5827;

    // 0x1810c51a3: mov rax, qword ptr [rbp - 0xe8]
    rax = v3081;

    // 0x1810c51aa: mov rcx, rax
    rcx = v5886;

    // 0x1810c51ad: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3120;

    // 0x1810c51b1: sub rcx, rdx
    rcx = t15;

    // 0x1810c51b4: imul rcx, r15
    rcx = v5892;

    // 0x1810c51b8: add rcx, rdx
    rcx = t16;

    // 0x1810c51c8: sub rdx, rcx
    rdx = t17;

    // 0x1810c51d5: add r13, rdx
    r13 = t18;

    // 0x1810c51d8: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4915;

    // 0x1810c51e3: add r13, rcx
    r13 = v5904;

    // 0x1810c51e6: sub rsi, rdi
    rsi = v5844;

    // 0x1810c51ff: sub rsi, rdi
    rsi = v5953;

    // 0x1810c520f: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5202;

    // 0x1810c521e: sub rsi, rdx
    rsi = v5980;

    // 0x1810c522e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5541;

    // 0x1810c523d: sub rsi, rdx
    rsi = v6015;

    // 0x1810c5243: mov rdx, qword ptr [rbp - 8]
    rdx = v4683;

    // 0x1810c5247: add rdx, qword ptr [rbp - 0x60]
    rdx = v2974;

    // 0x1810c524b: mov rcx, r15
    rcx = v5879;

    // 0x1810c524e: or rcx, r9
    rcx = v6076;

    // 0x1810c5251: imul rdx, rcx
    rdx = v6068;

    // 0x1810c5259: or rcx, rdi
    rcx = v6078;

    // 0x1810c525c: or rcx, r10
    rcx = v6100;

    // 0x1810c5263: or r10, rdi
    r10 = v6033;

    // 0x1810c5266: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3040;

    // 0x1810c526d: sub rdx, r13
    rdx = t19;

    // 0x1810c5274: sub r14, r13
    r14 = t20;

    // 0x1810c5277: sub r14, rdx
    r14 = v6139;

    // 0x1810c527a: add rdx, r13
    rdx = v5945;

    // 0x1810c5281: add rdx, r14
    rdx = v6155;

    // 0x1810c5284: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2673;

    // 0x1810c529c: mov rbx, qword ptr [rbp - 0x118]
    rbx = v2792;

    // 0x1810c52ad: mov r8, qword ptr [rbp - 0x108]
    r8 = v3107;

    // 0x1810c52b4: sub r8, qword ptr [rbp - 0x50]
    r8 = t21;

    // 0x1810c52b8: imul r8, r15
    r8 = v6221;

    // 0x1810c52bc: mov r13, qword ptr [rbp - 0x58]
    r13 = v2893;

    // 0x1810c52c0: mov r14, qword ptr [rbp - 0x68]
    r14 = v3122;

    // 0x1810c52c4: add r14, r13
    r14 = t22;

    // 0x1810c52c7: imul r15, r14
    r15 = v6237;

    // 0x1810c52cb: add rax, r13
    rax = t23;

    // 0x1810c52ce: sub rax, r15
    rax = t24;

    // 0x1810c52d5: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2914;

    // 0x1810c52dc: sub rdx, r15
    rdx = t25;

    // 0x1810c52df: sub rdx, rax
    rdx = v6271;

    // 0x1810c52e2: sub r14, r15
    r14 = t26;

    // 0x1810c52e5: sub r14, rax
    r14 = v6287;

    // 0x1810c52e8: add r15, r11
    r15 = t27;

    // 0x1810c52eb: add r15, rax
    r15 = v6303;

    // 0x1810c52ee: mov r13, r12
    r13 = v5998;

    // 0x1810c52f5: sub r14, rdx
    r14 = v6295;

    // 0x1810c52f8: add r15, rdx
    r15 = v6311;

    // 0x1810c52ff: add r15, r14
    r15 = v6333;

    // 0x1810c5306: mov rax, qword ptr [rbp - 0xe0]
    rax = v3428;

    // 0x1810c5314: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2995;

    // 0x1810c531b: mov r12, qword ptr [rbp - 8]
    r12 = v6085;

    // 0x1810c531f: sub rdx, r12
    rdx = t28;

    // 0x1810c5329: sub rax, rdx
    rax = v6390;

    // 0x1810c5350: add r12, rdx
    r12 = v6386;

    // 0x1810c5357: add r12, r14
    r12 = v6450;

    // 0x1810c5361: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4955;

    // 0x1810c536f: mov rax, qword ptr [rbp - 0xd0]
    rax = v3554;

    // 0x1810c5376: or rax, r10
    rax = v6482;

    // 0x1810c5380: or rax, rdx
    rax = v6491;

    // 0x1810c538d: imul r14, rax
    r14 = v6505;

    // 0x1810c53ad: mov r14, qword ptr [rbp - 0x60]
    r14 = v2974;

    // 0x1810c53b1: add r14, qword ptr [rbp - 0xf8]
    r14 = t29;

    // 0x1810c53b8: or rcx, r13
    rcx = v6107;

    // 0x1810c53bb: imul r14, rcx
    r14 = v6538;

    // 0x1810c53bf: add r14, r15
    r14 = t30;

    // 0x1810c53d7: add r8, qword ptr [rbp - 0x50]
    r8 = t31;

    // 0x1810c53db: sub r14, r8
    r14 = t32;

    // 0x1810c53e8: add r15, r14
    r15 = t33;

    // 0x1810c53ef: add r15, r8
    r15 = v6585;

    // 0x1810c53f2: mov r14, qword ptr [rbp - 0x148]
    r14 = v3094;

    // 0x1810c53f9: sub r14, r15
    r14 = t34;

    // 0x1810c5400: mov r8, qword ptr [rbp - 0x28]
    r8 = v5170;

    // 0x1810c5404: sub r8, r15
    r8 = t35;

    // 0x1810c5407: sub r8, r14
    r8 = v6639;

    // 0x1810c540a: add r14, r15
    r14 = v6615;

    // 0x1810c5411: add r14, r8
    r14 = v6655;

    // 0x1810c541b: mov r14, qword ptr [rbp - 0x58]
    r14 = v2893;

    // 0x1810c541f: add r14, qword ptr [rbp - 0x150]
    r14 = t36;

    // 0x1810c5426: imul r14, rcx
    r14 = v6688;

    // 0x1810c542a: add r14, r11
    r14 = t37;

    // 0x1810c543e: imul rcx, rax
    rcx = v6719;

    // 0x1810c544f: imul r11, qword ptr [rbp - 0x68]
    r11 = v3122;

    // 0x1810c545b: mov rax, qword ptr [rbp - 0x48]
    rax = v3135;

    // 0x1810c5471: add r11, rax
    r11 = v6750;

    // 0x1810c5482: add r14, qword ptr [rbp - 0xd8]
    r14 = v3749;

    // 0x1810c548d: add r14, r11
    r14 = v6762;

    // 0x1810c54bf: add rcx, qword ptr [rbp - 0xf0]
    rcx = v3383;

    // 0x1810c54ca: add rcx, qword ptr [rbp - 0x90]
    rcx = v6850;

    // 0x1810c54d1: add rcx, qword ptr [rbp - 0x38]
    rcx = v6858;

    // 0x1810c54d5: add rcx, qword ptr [rbp - 0x30]
    rcx = v6866;

    // 0x1810c54d9: add rcx, qword ptr [rbp - 0x80]
    rcx = v6874;

    // 0x1810c54dd: add rcx, rsi
    rcx = v6882;

    // 0x1810c54f4: mov r12, rdi
    r12 = v6175;

    // 0x1810c54fe: pop rbp
    rbp = v2057;

    // 0x1803af7d6: mov rsp, r12
    rsp = v6916;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6167;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6345;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6454;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6521;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6557;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6667;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6700;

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
    r13 = v6735;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6788;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6960;

    // 0x18014a178: mov rax, rcx
    rax = v6958;

    // 0x18014a185: mov rsi, rcx
    rsi = v6958;

    // 0x18014a188: imul rsi, r11
    rsi = t38;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7066;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t39;

    // 0x18014a193: mov rcx, rsi
    rcx = v7066;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t40;

    // 0x18014a19a: shr rdx, cl
    rdx = t41;

    // 0x18014a19d: xor rdx, rsi
    rdx = t42;

    // 0x18014a1a0: imul rdx, r11
    rdx = t43;

    // 0x18014a1a4: xor rdx, rax
    rdx = t44;

    // 0x18014a1b1: imul rax, rdx
    rax = t45;

    // 0x18014a1bf: xor rcx, rax
    rcx = t46;

    // 0x18014a1d1: imul rdx, rax
    rdx = t47;

    // 0x18014a1df: xor rsi, rdx
    rsi = t48;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7121;

    // 0x18014a1ea: mov rax, r11
    rax = v7151;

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

    // 0x180401fa1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18119ea50: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18119ea61: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1810c4758: push rbp
    *(uint8_t*)0x7fff001fee37 = t128;
    *(uint8_t*)0x7fff001fee36 = t129;
    *(uint8_t*)0x7fff001fee35 = t130;
    *(uint8_t*)0x7fff001fee34 = t131;
    *(uint8_t*)0x7fff001fee33 = t132;
    *(uint8_t*)0x7fff001fee32 = t133;
    *(uint8_t*)0x7fff001fee31 = t134;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1810c476b: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2792;

    // 0x1810c477a: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t135;
    *(uint8_t*)0x7fff001fece6 = t136;
    *(uint8_t*)0x7fff001fece5 = t137;
    *(uint8_t*)0x7fff001fece4 = t138;
    *(uint8_t*)0x7fff001fece3 = t139;
    *(uint8_t*)0x7fff001fece2 = t140;
    *(uint8_t*)0x7fff001fece1 = t141;
    *(uint64_t*)0x7fff001fece0 = v2805;

    // 0x1810c479d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x69b3f865054c9e18;

    // 0x1810c47b5: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x1b;
    *(uint8_t*)0x7fff001fed26 = 0x6;
    *(uint8_t*)0x7fff001fed25 = 0xb6;
    *(uint8_t*)0x7fff001fed24 = 0xe4;
    *(uint8_t*)0x7fff001fed23 = 0xab;
    *(uint8_t*)0x7fff001fed22 = 0x6b;
    *(uint8_t*)0x7fff001fed21 = 0xd5;
    *(uint64_t*)0x7fff001fed20 = v2855;

    // 0x1810c47d2: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xc;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0x88;
    *(uint8_t*)0x7fff001feddc = 0x83;
    *(uint8_t*)0x7fff001feddb = 0xdc;
    *(uint8_t*)0x7fff001fedda = 0xb2;
    *(uint8_t*)0x7fff001fedd9 = 0xe4;
    *(uint64_t*)0x7fff001fedd8 = v2893;

    // 0x1810c47de: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t142;
    *(uint8_t*)0x7fff001fed16 = t143;
    *(uint8_t*)0x7fff001fed15 = t144;
    *(uint8_t*)0x7fff001fed14 = t145;
    *(uint8_t*)0x7fff001fed13 = t146;
    *(uint8_t*)0x7fff001fed12 = t147;
    *(uint8_t*)0x7fff001fed11 = t148;
    *(uint64_t*)0x7fff001fed10 = v2914;

    // 0x1810c47f2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x2b;
    *(uint8_t*)0x7fff001fecfe = 0xad;
    *(uint8_t*)0x7fff001fecfd = 0xf;
    *(uint8_t*)0x7fff001fecfc = 0x98;
    *(uint8_t*)0x7fff001fecfb = 0xae;
    *(uint8_t*)0x7fff001fecfa = 0xc0;
    *(uint8_t*)0x7fff001fecf9 = 0x20;
    *(uint64_t*)0x7fff001fecf8 = v2935;

    // 0x1810c47fc: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xd4;
    *(uint8_t*)0x7fff001fed06 = 0x52;
    *(uint8_t*)0x7fff001fed05 = 0x70;
    *(uint8_t*)0x7fff001fed04 = 0x68;
    *(uint8_t*)0x7fff001fed03 = 0x51;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xef;
    *(uint64_t*)0x7fff001fed00 = v2953;

    // 0x1810c4810: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xec;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0x76;
    *(uint8_t*)0x7fff001fedd4 = 0x83;
    *(uint8_t*)0x7fff001fedd3 = 0xde;
    *(uint8_t*)0x7fff001fedd2 = 0xb5;
    *(uint8_t*)0x7fff001fedd1 = 0x4d;
    *(uint64_t*)0x7fff001fedd0 = v2974;

    // 0x1810c481f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t149;
    *(uint8_t*)0x7fff001fed0e = t150;
    *(uint8_t*)0x7fff001fed0d = t151;
    *(uint8_t*)0x7fff001fed0c = t152;
    *(uint8_t*)0x7fff001fed0b = t153;
    *(uint8_t*)0x7fff001fed0a = t154;
    *(uint8_t*)0x7fff001fed09 = t155;
    *(uint64_t*)0x7fff001fed08 = v2995;

    // 0x1810c482a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x75;
    *(uint8_t*)0x7fff001fedc6 = 0xae;
    *(uint8_t*)0x7fff001fedc5 = 0xba;
    *(uint8_t*)0x7fff001fedc4 = 0xa0;
    *(uint8_t*)0x7fff001fedc3 = 0x6b;
    *(uint8_t*)0x7fff001fedc2 = 0x25;
    *(uint8_t*)0x7fff001fedc1 = 0x1;
    *(uint64_t*)0x7fff001fedc0 = v3014;

    // 0x1810c4833: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t156;
    *(uint8_t*)0x7fff001fede6 = t157;
    *(uint8_t*)0x7fff001fede5 = t158;
    *(uint8_t*)0x7fff001fede4 = t159;
    *(uint8_t*)0x7fff001fede3 = t160;
    *(uint8_t*)0x7fff001fede2 = t161;
    *(uint8_t*)0x7fff001fede1 = t162;
    *(uint64_t*)0x7fff001fede0 = v3027;

    // 0x1810c483c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t163;
    *(uint8_t*)0x7fff001fed36 = t164;
    *(uint8_t*)0x7fff001fed35 = t165;
    *(uint8_t*)0x7fff001fed34 = t166;
    *(uint8_t*)0x7fff001fed33 = t167;
    *(uint8_t*)0x7fff001fed32 = t168;
    *(uint8_t*)0x7fff001fed31 = t169;
    *(uint64_t*)0x7fff001fed30 = v3040;

    // 0x1810c4850: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3055;

    // 0x1810c485f: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t170;
    *(uint8_t*)0x7fff001fed3e = t171;
    *(uint8_t*)0x7fff001fed3d = t172;
    *(uint8_t*)0x7fff001fed3c = t173;
    *(uint8_t*)0x7fff001fed3b = t174;
    *(uint8_t*)0x7fff001fed3a = t175;
    *(uint8_t*)0x7fff001fed39 = t176;
    *(uint64_t*)0x7fff001fed38 = v3068;

    // 0x1810c486e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t177;
    *(uint8_t*)0x7fff001fed4e = t178;
    *(uint8_t*)0x7fff001fed4d = t179;
    *(uint8_t*)0x7fff001fed4c = t180;
    *(uint8_t*)0x7fff001fed4b = t181;
    *(uint8_t*)0x7fff001fed4a = t182;
    *(uint8_t*)0x7fff001fed49 = t183;
    *(uint64_t*)0x7fff001fed48 = v3081;

    // 0x1810c487d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t184;
    *(uint8_t*)0x7fff001fecee = t185;
    *(uint8_t*)0x7fff001feced = t186;
    *(uint8_t*)0x7fff001fecec = t187;
    *(uint8_t*)0x7fff001feceb = t188;
    *(uint8_t*)0x7fff001fecea = t189;
    *(uint8_t*)0x7fff001fece9 = t190;
    *(uint64_t*)0x7fff001fece8 = v3094;

    // 0x1810c488c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v3107;

    // 0x1810c48a3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t191;
    *(uint8_t*)0x7fff001fedce = t192;
    *(uint8_t*)0x7fff001fedcd = t193;
    *(uint8_t*)0x7fff001fedcc = t194;
    *(uint8_t*)0x7fff001fedcb = t195;
    *(uint8_t*)0x7fff001fedca = t196;
    *(uint8_t*)0x7fff001fedc9 = t197;
    *(uint64_t*)0x7fff001fedc8 = v3122;

    // 0x1810c48af: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3135;

    // 0x1810c48bb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
    *(uint64_t*)0x7fff001fee20 = v3148;

    // 0x1810c48dd: cmp edx, edi
    *(bytes<0>*)<sym> = 0x18;

    // 0x1810c48f1: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1810c4932: mov qword ptr [rsi + r14], rdx
    *(uint64_t*)0x7fff001fedb8 = v3314;

    // 0x1810c495a: mov qword ptr [rax + r14], rdx
    *(uint64_t*)0x7fff001fedb8 = v3348;

    // 0x1810c4998: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x4b;
    *(uint8_t*)0x7fff001fed56 = 0x89;
    *(uint8_t*)0x7fff001fed55 = 0x92;
    *(uint8_t*)0x7fff001fed54 = 0x4e;
    *(uint8_t*)0x7fff001fed53 = 0x8d;
    *(uint8_t*)0x7fff001fed52 = 0x22;
    *(uint8_t*)0x7fff001fed51 = 0x9d;
    *(uint64_t*)0x7fff001fed50 = v3428;

    // 0x1810c49c5: cmp r11, r8
    *(bytes<0>*)<sym> = 0x63db59f00a5b052;

    // 0x1810c49cb: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3482;

    // 0x1810c49cf: mov qword ptr [rsi + r14], rdi
    *(uint8_t*)0x7fff001fedbf = 0x77;
    *(uint8_t*)0x7fff001fedbe = 0x46;
    *(uint8_t*)0x7fff001fedbd = 0x7e;
    *(uint8_t*)0x7fff001fedbc = 0x44;
    *(uint8_t*)0x7fff001fedbb = 0xfe;
    *(uint8_t*)0x7fff001fedba = 0x56;
    *(uint8_t*)0x7fff001fedb9 = 0x2a;
    *(uint64_t*)0x7fff001fedb8 = v3448;

    // 0x1810c4a00: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xe315fb39dbcba62f;

    // 0x1810c4a06: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3554;

    // 0x1810c4a1a: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xe315fb39dbcba630;

    // 0x1810c4a2b: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v3383;

    // 0x1810c4a32: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t205;
    *(uint8_t*)0x7fff001fedfe = t206;
    *(uint8_t*)0x7fff001fedfd = t207;
    *(uint8_t*)0x7fff001fedfc = t208;
    *(uint8_t*)0x7fff001fedfb = t209;
    *(uint8_t*)0x7fff001fedfa = t210;
    *(uint8_t*)0x7fff001fedf9 = t211;
    *(uint64_t*)0x7fff001fedf8 = v3120;

    // 0x1810c4a60: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3588;

    // 0x1810c4aa5: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x92;
    *(uint8_t*)0x7fff001fed5e = 0x46;
    *(uint8_t*)0x7fff001fed5d = 0x79;
    *(uint8_t*)0x7fff001fed5c = 0xbf;
    *(uint8_t*)0x7fff001fed5b = 0xd3;
    *(uint8_t*)0x7fff001fed5a = 0xf;
    *(uint8_t*)0x7fff001fed59 = 0x16;
    *(uint64_t*)0x7fff001fed58 = v3749;

    // 0x1810c4ac0: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x180320abf = 0x0;
    *(uint8_t*)0x180320abe = 0x0;
    *(uint8_t*)0x180320abd = 0x0;
    *(uint8_t*)0x180320abc = 0x0;
    *(uint8_t*)0x180320abb = 0x0;
    *(uint8_t*)0x180320aba = 0x0;
    *(uint8_t*)0x180320ab9 = 0x0;
    *(uint64_t*)0x180320ab8 = v3774;

    // 0x1810c4af1: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x20;
    *(uint8_t*)0x7fff001fedf6 = 0xe9;
    *(uint8_t*)0x7fff001fedf5 = 0x90;
    *(uint8_t*)0x7fff001fedf4 = 0xad;
    *(uint8_t*)0x7fff001fedf3 = 0xc1;
    *(uint8_t*)0x7fff001fedf2 = 0x46;
    *(uint8_t*)0x7fff001fedf1 = 0xad;
    *(uint64_t*)0x7fff001fedf0 = v3797;

    // 0x1810c4b2b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3908;

    // 0x1810c4c37: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2847;

    // 0x1810c4c67: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1810c4c8c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x24b15d9564202ced;

    // 0x1810c4c99: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4341;

    // 0x1810c4d56: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4556;

    // 0x1810c4db7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x80722329a62bce63;

    // 0x1810c4e84: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4915;

    // 0x1810c4ea4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4955;

    // 0x1810c4eec: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5042;

    // 0x1810c4f09: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4683;

    // 0x1810c4f42: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf1729afb634b678b;

    // 0x1810c4f51: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x77;
    *(uint8_t*)0x7fff001fee0e = 0x46;
    *(uint8_t*)0x7fff001fee0d = 0x7e;
    *(uint8_t*)0x7fff001fee0c = 0x44;
    *(uint8_t*)0x7fff001fee0b = 0xfe;
    *(uint8_t*)0x7fff001fee0a = 0x56;
    *(uint8_t*)0x7fff001fee09 = 0x2a;
    *(uint64_t*)0x7fff001fee08 = v5170;

    // 0x1810c4f5d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5185;

    // 0x1810c4f71: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5202;

    // 0x1810c4fa7: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xd7;
    *(uint8_t*)0x7fff001fee16 = 0xfa;
    *(uint8_t*)0x7fff001fee15 = 0xfa;
    *(uint8_t*)0x7fff001fee14 = 0x76;
    *(uint8_t*)0x7fff001fee13 = 0x2f;
    *(uint8_t*)0x7fff001fee12 = 0xe0;
    *(uint8_t*)0x7fff001fee11 = 0xa;
    *(uint64_t*)0x7fff001fee10 = v5273;

    // 0x1810c508e: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5541;

    // 0x1810c50df: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdd1b9a5773bdf3cb;

    // 0x1810c5153: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x8c;
    *(uint8_t*)0x7fff001fedae = 0x67;
    *(uint8_t*)0x7fff001fedad = 0xc4;
    *(uint8_t*)0x7fff001fedac = 0x7f;
    *(uint8_t*)0x7fff001fedab = 0x87;
    *(uint8_t*)0x7fff001fedaa = 0x52;
    *(uint8_t*)0x7fff001feda9 = 0xcd;
    *(uint64_t*)0x7fff001feda8 = v5790;

    // 0x1810c517e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xcc;
    *(uint8_t*)0x7fff001fee1e = 0xe3;
    *(uint8_t*)0x7fff001fee1d = 0x9;
    *(uint8_t*)0x7fff001fee1c = 0xf3;
    *(uint8_t*)0x7fff001fee1b = 0x73;
    *(uint8_t*)0x7fff001fee1a = 0xfc;
    *(uint8_t*)0x7fff001fee19 = 0x87;
    *(uint64_t*)0x7fff001fee18 = v5829;

    // 0x1810c5199: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5862;

    // 0x1810c51fb: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5965;

    // 0x1810c521a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6000;

    // 0x1810c5239: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6035;

    // 0x1810c5255: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0xec;
    *(uint8_t*)0x7fff001fee2e = 0xff;
    *(uint8_t*)0x7fff001fee2d = 0x76;
    *(uint8_t*)0x7fff001fee2c = 0x83;
    *(uint8_t*)0x7fff001fee2b = 0xde;
    *(uint8_t*)0x7fff001fee2a = 0xb5;
    *(uint8_t*)0x7fff001fee29 = 0x4d;
    *(uint64_t*)0x7fff001fee28 = v6085;

    // 0x1810c528b: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = 0x8c;
    *(uint8_t*)0x7fff001fee46 = 0x67;
    *(uint8_t*)0x7fff001fee45 = 0xc4;
    *(uint8_t*)0x7fff001fee44 = 0x7f;
    *(uint8_t*)0x7fff001fee43 = 0x87;
    *(uint8_t*)0x7fff001fee42 = 0x52;
    *(uint8_t*)0x7fff001fee41 = 0xcd;
    *(uint64_t*)0x7fff001fee40 = v5798;

    // 0x1810c528e: mov qword ptr [rdi + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t212;
    *(uint8_t*)0x7fff001fee7e = t213;
    *(uint8_t*)0x7fff001fee7d = t214;
    *(uint8_t*)0x7fff001fee7c = t215;
    *(uint8_t*)0x7fff001fee7b = t216;
    *(uint8_t*)0x7fff001fee7a = t217;
    *(uint8_t*)0x7fff001fee79 = t218;
    *(uint64_t*)0x7fff001fee78 = v6167;

    // 0x1810c5302: mov qword ptr [rdi + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t219;
    *(uint8_t*)0x7fff001feebe = t220;
    *(uint8_t*)0x7fff001feebd = t221;
    *(uint8_t*)0x7fff001feebc = t222;
    *(uint8_t*)0x7fff001feebb = t223;
    *(uint8_t*)0x7fff001feeba = t224;
    *(uint8_t*)0x7fff001feeb9 = t225;
    *(uint64_t*)0x7fff001feeb8 = v6345;

    // 0x1810c535a: mov qword ptr [rdi + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6454;

    // 0x1810c53a6: mov qword ptr [rdi + 0x88], r12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6521;

    // 0x1810c53c2: mov qword ptr [rdi + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t226;
    *(uint8_t*)0x7fff001feee6 = t227;
    *(uint8_t*)0x7fff001feee5 = t228;
    *(uint8_t*)0x7fff001feee4 = t229;
    *(uint8_t*)0x7fff001feee3 = t230;
    *(uint8_t*)0x7fff001feee2 = t231;
    *(uint8_t*)0x7fff001feee1 = t232;
    *(uint64_t*)0x7fff001feee0 = v6557;

    // 0x1810c5414: mov qword ptr [rdi + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t233;
    *(uint8_t*)0x7fff001fef0e = t234;
    *(uint8_t*)0x7fff001fef0d = t235;
    *(uint8_t*)0x7fff001fef0c = t236;
    *(uint8_t*)0x7fff001fef0b = t237;
    *(uint8_t*)0x7fff001fef0a = t238;
    *(uint8_t*)0x7fff001fef09 = t239;
    *(uint64_t*)0x7fff001fef08 = v6667;

    // 0x1810c542d: mov qword ptr [rdi + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t240;
    *(uint8_t*)0x7fff001fef36 = t241;
    *(uint8_t*)0x7fff001fef35 = t242;
    *(uint8_t*)0x7fff001fef34 = t243;
    *(uint8_t*)0x7fff001fef33 = t244;
    *(uint8_t*)0x7fff001fef32 = t245;
    *(uint8_t*)0x7fff001fef31 = t246;
    *(uint64_t*)0x7fff001fef30 = v6700;

    // 0x1810c5454: mov qword ptr [rdi + 0x138], r11
    *(uint8_t*)0x7fff001fef7f = t247;
    *(uint8_t*)0x7fff001fef7e = t248;
    *(uint8_t*)0x7fff001fef7d = t249;
    *(uint8_t*)0x7fff001fef7c = t250;
    *(uint8_t*)0x7fff001fef7b = t251;
    *(uint8_t*)0x7fff001fef7a = t252;
    *(uint8_t*)0x7fff001fef79 = t253;
    *(uint64_t*)0x7fff001fef78 = v6735;

    // 0x1810c5490: mov qword ptr [rdi + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6788;

    // 0x1810c54a9: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf5;
    *(uint8_t*)0x7fff001fefde = 0xe4;
    *(uint8_t*)0x7fff001fefdd = 0x7c;
    *(uint8_t*)0x7fff001fefdc = 0xce;
    *(uint8_t*)0x7fff001fefdb = 0x7e;
    *(uint8_t*)0x7fff001fefda = 0x52;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v6817;

    // 0x1803af7d9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xf7;
    *(uint64_t*)0x7fff001fee38 = 0x1803af7de;

    // 0x1803af7e6: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xf7;
    *(uint64_t*)0x7fff001feff8 = 0x1803af7eb;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t254;
    *(uint8_t*)0x7fff001feff6 = t255;
    *(uint8_t*)0x7fff001feff5 = t256;
    *(uint8_t*)0x7fff001feff4 = t257;
    *(uint8_t*)0x7fff001feff3 = t258;
    *(uint8_t*)0x7fff001feff2 = t259;
    *(uint8_t*)0x7fff001feff1 = t260;
    *(uint64_t*)0x7fff001feff0 = v6986;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t261;
    *(uint8_t*)0x7fff001fefee = t262;
    *(uint8_t*)0x7fff001fefed = t263;
    *(uint8_t*)0x7fff001fefec = t264;
    *(uint8_t*)0x7fff001fefeb = t265;
    *(uint8_t*)0x7fff001fefea = t266;
    *(uint8_t*)0x7fff001fefe9 = t267;
    *(uint64_t*)0x7fff001fefe8 = v6944;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t268;
    *(uint8_t*)0x7fff001fefe6 = t269;
    *(uint8_t*)0x7fff001fefe5 = t270;
    *(uint8_t*)0x7fff001fefe4 = t271;
    *(uint8_t*)0x7fff001fefe3 = t272;
    *(uint8_t*)0x7fff001fefe2 = t273;
    *(uint8_t*)0x7fff001fefe1 = t274;
    *(uint64_t*)0x7fff001fefe0 = v6978;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6972;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t275;
```

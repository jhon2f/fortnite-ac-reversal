# Devirtualized pseudocode — chain driver_1403dcb25

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dcb25` |
| seed | `0xa044f3212996bc5c` |
| insns_emulated | `4000` |
| expected_insns | `892` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17cc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 848 |
| raw mem_writes | 7175 |
| stmts after lifting | 8023 |
| constant-only writes before fold | 7368 |
| constant-only writes after fold  | 7368 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 6743 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff048
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x17ce
```

## CSE common sub-expressions

```
    t1 = (v3615 + v3724)
    t2 = (v3832 - v3834)
    t3 = (v3844 - v3852)
    t4 = (v3870 + v2782)
    t5 = (v3878 + 0xffffffffffffff88)
    t6 = -(v3870)
    t7 = (v5957 * v5959)
    t8 = (v5959 - v5949)
    t9 = (v5961 - v5949)
   t10 = (v6135 - v6137)
   t11 = (v6139 - v6131)
   t12 = (v6147 + v6155)
   t13 = (v6183 + v6181)
   t14 = (v6185 - v6131)
   t15 = (v6131 + v6167)
   t16 = (v6394 + v3524)
   t17 = (v6440 + v6167)
   t18 = (v6496 - v6502)
   t19 = (v6498 - v6502)
   t20 = (v6731 & v6733)
   t21 = (v6735 + v6735)
   t22 = (v6733 + v6750)
   t23 = (v6752 - v6742)
   t24 = (v6754 & v6764)
   t25 = (v6773 >> 0x26)
   t26 = (v6733 >> 0x25)
   t27 = zext<?>(v6789)
   t28 = zext<?>(v6805)
   t29 = (v6756 & v6764)
   t30 = zext<?>(v6829)
   t31 = zext<?>(v6838)
   t32 = (v6839 << 0x26)
   t33 = (v6847 | v6814)
   t34 = (v6865 - v6854)
   t35 = (v6880 + v6872)
   t36 = (v6890 + v6854)
   t37 = (v6911 - v6894)
   t38 = (v6904 - v6894)
   t39 = (v6945 + v6937)
   t40 = extract<63:56>(v2048)
   t41 = extract<55:48>(v2048)
   t42 = extract<47:40>(v2048)
   t43 = extract<39:32>(v2048)
   t44 = extract<31:24>(v2048)
   t45 = extract<23:16>(v2048)
   t46 = extract<15:8>(v2048)
   t47 = extract<63:56>(v2050)
   t48 = extract<55:48>(v2050)
   t49 = extract<47:40>(v2050)
   t50 = extract<39:32>(v2050)
   t51 = extract<31:24>(v2050)
   t52 = extract<23:16>(v2050)
   t53 = extract<15:8>(v2050)
   t54 = extract<63:56>(v2054)
   t55 = extract<55:48>(v2054)
   t56 = extract<47:40>(v2054)
   t57 = extract<39:32>(v2054)
   t58 = extract<31:24>(v2054)
   t59 = extract<23:16>(v2054)
   t60 = extract<15:8>(v2054)
   t61 = extract<63:56>(v2058)
   t62 = extract<55:48>(v2058)
   t63 = extract<47:40>(v2058)
   t64 = extract<39:32>(v2058)
   t65 = extract<31:24>(v2058)
   t66 = extract<23:16>(v2058)
   t67 = extract<15:8>(v2058)
   t68 = extract<63:56>(v2056)
   t69 = extract<55:48>(v2056)
   t70 = extract<47:40>(v2056)
   t71 = extract<39:32>(v2056)
   t72 = extract<31:24>(v2056)
   t73 = extract<23:16>(v2056)
   t74 = extract<15:8>(v2056)
   t75 = extract<63:56>(v2051)
   t76 = extract<55:48>(v2051)
   t77 = extract<47:40>(v2051)
   t78 = extract<39:32>(v2051)
   t79 = extract<31:24>(v2051)
   t80 = extract<23:16>(v2051)
   t81 = extract<15:8>(v2051)
   t82 = extract<63:56>(v2053)
   t83 = extract<55:48>(v2053)
   t84 = extract<47:40>(v2053)
   t85 = extract<39:32>(v2053)
   t86 = extract<31:24>(v2053)
   t87 = extract<23:16>(v2053)
   t88 = extract<15:8>(v2053)
   t89 = extract<63:56>(v2055)
   t90 = extract<55:48>(v2055)
   t91 = extract<47:40>(v2055)
   t92 = extract<39:32>(v2055)
   t93 = extract<31:24>(v2055)
   t94 = extract<23:16>(v2055)
   t95 = extract<15:8>(v2055)
   t96 = extract<63:56>(v2057)
   t97 = extract<55:48>(v2057)
   t98 = extract<47:40>(v2057)
   t99 = extract<39:32>(v2057)
  t100 = extract<31:24>(v2057)
  t101 = extract<23:16>(v2057)
  t102 = extract<15:8>(v2057)
  t103 = extract<63:56>(v2403)
  t104 = extract<55:48>(v2403)
  t105 = extract<47:40>(v2403)
  t106 = extract<39:32>(v2403)
  t107 = extract<31:24>(v2403)
  t108 = extract<23:16>(v2403)
  t109 = extract<15:8>(v2403)
  t110 = extract<63:56>(v2059)
  t111 = extract<55:48>(v2059)
  t112 = extract<47:40>(v2059)
  t113 = extract<39:32>(v2059)
  t114 = extract<31:24>(v2059)
  t115 = extract<23:16>(v2059)
  t116 = extract<15:8>(v2059)
  t117 = extract<63:56>(v2049)
  t118 = extract<55:48>(v2049)
  t119 = extract<47:40>(v2049)
  t120 = extract<39:32>(v2049)
  t121 = extract<31:24>(v2049)
  t122 = extract<23:16>(v2049)
  t123 = extract<15:8>(v2049)
  t124 = extract<63:56>(v3440)
  t125 = extract<55:48>(v3440)
  t126 = extract<47:40>(v3440)
  t127 = extract<39:32>(v3440)
  t128 = extract<31:24>(v3440)
  t129 = extract<23:16>(v3440)
  t130 = extract<15:8>(v3440)
  t131 = extract<63:56>(v3455)
  t132 = extract<55:48>(v3455)
  t133 = extract<47:40>(v3455)
  t134 = extract<39:32>(v3455)
  t135 = extract<31:24>(v3455)
  t136 = extract<23:16>(v3455)
  t137 = extract<15:8>(v3455)
  t138 = extract<63:56>(v3470)
  t139 = extract<55:48>(v3470)
  t140 = extract<47:40>(v3470)
  t141 = extract<39:32>(v3470)
  t142 = extract<31:24>(v3470)
  t143 = extract<23:16>(v3470)
  t144 = extract<15:8>(v3470)
  t145 = extract<63:56>(v3498)
  t146 = extract<55:48>(v3498)
  t147 = extract<47:40>(v3498)
  t148 = extract<39:32>(v3498)
  t149 = extract<31:24>(v3498)
  t150 = extract<23:16>(v3498)
  t151 = extract<15:8>(v3498)
  t152 = extract<63:56>(v3511)
  t153 = extract<55:48>(v3511)
  t154 = extract<47:40>(v3511)
  t155 = extract<39:32>(v3511)
  t156 = extract<31:24>(v3511)
  t157 = extract<23:16>(v3511)
  t158 = extract<15:8>(v3511)
  t159 = extract<63:56>(v3524)
  t160 = extract<55:48>(v3524)
  t161 = extract<47:40>(v3524)
  t162 = extract<39:32>(v3524)
  t163 = extract<31:24>(v3524)
  t164 = extract<23:16>(v3524)
  t165 = extract<15:8>(v3524)
  t166 = extract<63:56>(v3537)
  t167 = extract<55:48>(v3537)
  t168 = extract<47:40>(v3537)
  t169 = extract<39:32>(v3537)
  t170 = extract<31:24>(v3537)
  t171 = extract<23:16>(v3537)
  t172 = extract<15:8>(v3537)
  t173 = extract<63:56>(v3563)
  t174 = extract<55:48>(v3563)
  t175 = extract<47:40>(v3563)
  t176 = extract<39:32>(v3563)
  t177 = extract<31:24>(v3563)
  t178 = extract<23:16>(v3563)
  t179 = extract<15:8>(v3563)
  t180 = extract<63:56>(v3589)
  t181 = extract<55:48>(v3589)
  t182 = extract<47:40>(v3589)
  t183 = extract<39:32>(v3589)
  t184 = extract<31:24>(v3589)
  t185 = extract<23:16>(v3589)
  t186 = extract<15:8>(v3589)
  t187 = extract<63:56>(v3602)
  t188 = extract<55:48>(v3602)
  t189 = extract<47:40>(v3602)
  t190 = extract<39:32>(v3602)
  t191 = extract<31:24>(v3602)
  t192 = extract<23:16>(v3602)
  t193 = extract<15:8>(v3602)
  t194 = extract<63:56>(v3743)
  t195 = extract<55:48>(v3743)
  t196 = extract<47:40>(v3743)
  t197 = extract<39:32>(v3743)
  t198 = extract<31:24>(v3743)
  t199 = extract<23:16>(v3743)
  t200 = extract<15:8>(v3743)
  t201 = extract<63:56>(v6268)
  t202 = extract<55:48>(v6268)
  t203 = extract<47:40>(v6268)
  t204 = extract<39:32>(v6268)
  t205 = extract<31:24>(v6268)
  t206 = extract<23:16>(v6268)
  t207 = extract<15:8>(v6268)
  t208 = extract<63:56>(v6444)
  t209 = extract<55:48>(v6444)
  t210 = extract<47:40>(v6444)
  t211 = extract<39:32>(v6444)
  t212 = extract<31:24>(v6444)
  t213 = extract<23:16>(v6444)
  t214 = extract<15:8>(v6444)
  t215 = extract<63:56>(v6564)
  t216 = extract<55:48>(v6564)
  t217 = extract<47:40>(v6564)
  t218 = extract<39:32>(v6564)
  t219 = extract<31:24>(v6564)
  t220 = extract<23:16>(v6564)
  t221 = extract<15:8>(v6564)
  t222 = extract<63:56>(v6659)
  t223 = extract<55:48>(v6659)
  t224 = extract<47:40>(v6659)
  t225 = extract<39:32>(v6659)
  t226 = extract<31:24>(v6659)
  t227 = extract<23:16>(v6659)
  t228 = extract<15:8>(v6659)
  t229 = extract<63:56>(v6672)
  t230 = extract<55:48>(v6672)
  t231 = extract<47:40>(v6672)
  t232 = extract<39:32>(v6672)
  t233 = extract<31:24>(v6672)
  t234 = extract<23:16>(v6672)
  t235 = extract<15:8>(v6672)
  t236 = extract<63:56>(v6685)
  t237 = extract<55:48>(v6685)
  t238 = extract<47:40>(v6685)
  t239 = extract<39:32>(v6685)
  t240 = extract<31:24>(v6685)
  t241 = extract<23:16>(v6685)
  t242 = extract<15:8>(v6685)
  t243 = extract<63:56>(v6716)
  t244 = extract<55:48>(v6716)
  t245 = extract<47:40>(v6716)
  t246 = extract<39:32>(v6716)
  t247 = extract<31:24>(v6716)
  t248 = extract<23:16>(v6716)
  t249 = extract<15:8>(v6716)
  t250 = (extract<31:0>(v6782) & 0x19ad96f)
  t251 = (v6766 - v6750)
  t252 = (extract<31:0>(v6775) + zext<?>(v6799))
  t253 = (v6766 - v6814)
  t254 = (v6805 - (v6789 + zext<?>(v6823)))
  t255 = (v6829 + 0x2cd6cb7)
  t256 = extract<63:56>(v6997)
  t257 = extract<55:48>(v6997)
  t258 = extract<47:40>(v6997)
  t259 = extract<39:32>(v6997)
  t260 = extract<31:24>(v6997)
  t261 = extract<23:16>(v6997)
  t262 = extract<15:8>(v6997)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14015ac1a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bb2c23: mov rbp, rsp
    rbp = v2770;

    // 0x141bb2c2d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141bb2c35: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141bb2c51: mov rsi, r11
    rsi = v2807;

    // 0x141bb2c8c: mov r9, r8
    r9 = v2871;

    // 0x141bb2ccb: or r13, r9
    r13 = v2935;

    // 0x141bb2cce: imul rcx, r13
    rcx = v2827;

    // 0x141bb2ce2: mov r9, rax
    r9 = v2886;

    // 0x141bb2cec: mov rcx, r9
    rcx = v2986;

    // 0x141bb2cf3: mov rsi, r9
    rsi = v2986;

    // 0x141bb2d0a: mov rbx, rax
    rbx = v2886;

    // 0x141bb2d14: mov rcx, rbx
    rcx = v3033;

    // 0x141bb2d1b: mov r9, rbx
    r9 = v3033;

    // 0x141bb2d3d: mov r10, rax
    r10 = v2886;

    // 0x141bb2d4b: mov rcx, r10
    rcx = v3106;

    // 0x141bb2d52: mov rbx, r10
    rbx = v3106;

    // 0x141bb2d98: mov rcx, rax
    rcx = v3198;

    // 0x141bb2d9f: mov rbx, rax
    rbx = v3198;

    // 0x141bb2e10: or r15, rcx
    r15 = v2852;

    // 0x141bb2e13: or r15, rsi
    r15 = v3356;

    // 0x141bb2e20: imul rcx, r15
    rcx = v3370;

    // 0x141bb2e42: imul rcx, r15
    rcx = v3397;

    // 0x141bb2e5d: imul rcx, r15
    rcx = v3413;

    // 0x141bb2e72: imul rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141bb2e82: imul r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x141bb2e92: imul rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x141bb2ea2: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141bb2eaa: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141bb2eb3: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141bb2ebf: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x141bb2ecb: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141bb2eda: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141bb2ee9: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141bb2ef8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141bb2f04: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141bb2f10: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141bb2f1f: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141bb2f42: mov rcx, r11
    rcx = v2807;

    // 0x141bb2f55: imul rsi, r13
    rsi = v3651;

    // 0x141bb2f9e: add r9, rax
    r9 = t1;

    // 0x141bb2fd6: mov rsi, rdi
    rsi = v2792;

    // 0x141bb2fe7: mov rax, rbx
    rax = v3524;

    // 0x141bb2fee: sub rax, rdx
    rax = t2;

    // 0x141bb2ff4: imul rax, r9
    rax = v3836;

    // 0x141bb2ff8: sub rcx, rax
    rcx = t3;

    // 0x141bb2ffb: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2905;

    // 0x141bb3003: add rcx, rax
    rcx = v3852;

    // 0x141bb3006: lea rax, [rcx + rbp]
    rax = t4;

    // 0x141bb300a: add rax, -0x78
    rax = t5;

    // 0x141bb300e: neg rcx
    rcx = t6;

    // 0x141bb3011: mov rdi, qword ptr [rbp - 8]
    rdi = v2871;

    // 0x141bb3047: imul r8, r9
    r8 = v3932;

    // 0x141bb3076: sub r11, rdx
    r11 = v3994;

    // 0x141bb3089: add r8, rdx
    r8 = v4020;

    // 0x141bb3090: add r8, rcx
    r8 = v4028;

    // 0x141bb30c0: imul rdx, r9
    rdx = v4075;

    // 0x141bb30d5: mov r13, qword ptr [rbp - 0x38]
    r13 = v2886;

    // 0x141bb30d9: mov rdi, r13
    rdi = v4118;

    // 0x141bb30e3: mov rcx, rdi
    rcx = v4129;

    // 0x141bb30ea: mov rax, rdi
    rax = v4129;

    // 0x141bb30fe: mov r11, r13
    r11 = v4118;

    // 0x141bb3108: mov rcx, r11
    rcx = v4169;

    // 0x141bb310f: mov rbx, r11
    rbx = v4169;

    // 0x141bb3141: mov r10, r13
    r10 = v4118;

    // 0x141bb314b: mov rcx, r10
    rcx = v4248;

    // 0x141bb3152: mov r11, r10
    r11 = v4248;

    // 0x141bb317d: mov r11, r13
    r11 = v4118;

    // 0x141bb3187: mov rcx, r11
    rcx = v4315;

    // 0x141bb318e: mov rbx, r11
    rbx = v4315;

    // 0x141bb31c1: mov r11, r13
    r11 = v4118;

    // 0x141bb31cb: mov rcx, r11
    rcx = v4398;

    // 0x141bb31d2: mov rbx, r11
    rbx = v4398;

    // 0x141bb320f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3576;

    // 0x141bb3213: mov r11, rsi
    r11 = v4479;

    // 0x141bb3216: xor r11, r10
    r11 = v4477;

    // 0x141bb321d: mov rcx, r11
    rcx = v4490;

    // 0x141bb3224: mov rdx, r11
    rdx = v4490;

    // 0x141bb3238: mov r14, rsi
    r14 = v4479;

    // 0x141bb323b: xor r14, rbx
    r14 = v4519;

    // 0x141bb3242: mov rcx, r14
    rcx = v4530;

    // 0x141bb3249: mov rax, r14
    rax = v4530;

    // 0x141bb327b: mov r14, rsi
    r14 = v4479;

    // 0x141bb327e: mov r11, rsi
    r11 = v4479;

    // 0x141bb3281: xor r11, rdx
    r11 = v4597;

    // 0x141bb3288: mov rcx, r11
    rcx = v4610;

    // 0x141bb328f: mov rbx, r11
    rbx = v4610;

    // 0x141bb32b4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2794;

    // 0x141bb32c9: sub rdx, r15
    rdx = v4690;

    // 0x141bb32cc: imul rdx, rsi
    rdx = v4692;

    // 0x141bb32e0: mov r11, r14
    r11 = v4599;

    // 0x141bb32e3: mov rdi, r14
    rdi = v4599;

    // 0x141bb32e6: xor r11, r10
    r11 = v4713;

    // 0x141bb32ed: mov rcx, r11
    rcx = v4726;

    // 0x141bb32f4: mov r14, r11
    r14 = v4726;

    // 0x141bb3327: mov r9, rsi
    r9 = v4796;

    // 0x141bb333b: mov r10, rdi
    r10 = v4717;

    // 0x141bb333e: xor r10, rsi
    r10 = v4816;

    // 0x141bb3345: mov rcx, r10
    rcx = v4827;

    // 0x141bb334c: mov r11, r10
    r11 = v4827;

    // 0x141bb3360: add rdx, r15
    rdx = v4700;

    // 0x141bb3377: add rdi, rdx
    rdi = v4874;

    // 0x141bb3384: mov rsi, r13
    rsi = v4118;

    // 0x141bb338e: mov rcx, rsi
    rcx = v4923;

    // 0x141bb3395: mov rax, rsi
    rax = v4923;

    // 0x141bb33a9: mov r11, r13
    r11 = v4118;

    // 0x141bb33b3: mov rcx, r11
    rcx = v4963;

    // 0x141bb33ba: mov rbx, r11
    rbx = v4963;

    // 0x141bb33ec: mov r10, r13
    r10 = v4118;

    // 0x141bb33f6: mov rcx, r10
    rcx = v5041;

    // 0x141bb33fd: mov r11, r10
    r11 = v5041;

    // 0x141bb3428: mov r11, r13
    r11 = v4118;

    // 0x141bb342b: mov r14, r13
    r14 = v4118;

    // 0x141bb3435: mov rcx, r11
    rcx = v5110;

    // 0x141bb343c: mov rbx, r11
    rbx = v5110;

    // 0x141bb3460: mov r13, qword ptr [rbp - 0x10]
    r13 = v2905;

    // 0x141bb3467: mov r11, qword ptr [rbp - 0x40]
    r11 = v2794;

    // 0x141bb3491: mov rbx, r9
    rbx = v5227;

    // 0x141bb349e: mov r10, r14
    r10 = v5101;

    // 0x141bb34a8: mov rcx, r10
    rcx = v5242;

    // 0x141bb34af: mov r12, r10
    r12 = v5242;

    // 0x141bb34c3: mov r9, qword ptr [rbp - 0x20]
    r9 = v4097;

    // 0x141bb34dc: mov rax, r12
    rax = v5315;

    // 0x141bb34e2: sub rax, rdx
    rax = v5324;

    // 0x141bb34ef: mov r8, r14
    r8 = v5101;

    // 0x141bb34f9: mov rcx, r8
    rcx = v5351;

    // 0x141bb3500: mov r9, r8
    r9 = v5351;

    // 0x141bb352e: add rax, rdi
    rax = v4904;

    // 0x141bb3531: mov rsi, r9
    rsi = v5401;

    // 0x141bb3537: sub rsi, rdx
    rsi = v5435;

    // 0x141bb353a: sub rsi, rcx
    rsi = v5443;

    // 0x141bb353d: mov rcx, qword ptr [rbp - 8]
    rcx = v2871;

    // 0x141bb3544: mov r13, r11
    r13 = v5177;

    // 0x141bb355f: sub rsi, rcx
    rsi = v5451;

    // 0x141bb3573: add rax, rcx
    rax = v5515;

    // 0x141bb3588: add rcx, rdx
    rcx = v5533;

    // 0x141bb3594: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3576;

    // 0x141bb3598: mov r8, rbx
    r8 = v5566;

    // 0x141bb359e: mov rsi, rbx
    rsi = v5566;

    // 0x141bb35af: mov rdx, rdi
    rdx = v5593;

    // 0x141bb35bd: mov rax, r9
    rax = v5606;

    // 0x141bb35cb: add rax, r14
    rax = v5619;

    // 0x141bb35ce: mov r10, rax
    r10 = v5623;

    // 0x141bb35d1: add rax, rdx
    rax = v5599;

    // 0x141bb35f1: add rcx, rcx
    rcx = v5659;

    // 0x141bb35fe: add rax, r15
    rax = v5674;

    // 0x141bb3601: mov r11, rax
    r11 = v5676;

    // 0x141bb3604: sub rax, rcx
    rax = v5676;

    // 0x141bb3640: mov rcx, rdx
    rcx = v5650;

    // 0x141bb36a5: mov r11, qword ptr [rbp - 0x50]
    r11 = v4672;

    // 0x141bb36a9: imul rax, r11
    rax = v5935;

    // 0x141bb36ba: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3498;

    // 0x141bb36be: imul rcx, rdx
    rcx = t7;

    // 0x141bb36c2: sub rdx, rax
    rdx = t8;

    // 0x141bb36c5: mov rsi, rdx
    rsi = v5965;

    // 0x141bb36c8: mov r10, qword ptr [rbp - 0x88]
    r10 = v4796;

    // 0x141bb36d3: mov r15, qword ptr [rbp - 0x10]
    r15 = v5286;

    // 0x141bb36d7: mov r13, qword ptr [rbp - 0x48]
    r13 = v5196;

    // 0x141bb36db: or r15, r13
    r15 = v5983;

    // 0x141bb36de: mov r8, qword ptr [rbp - 0x38]
    r8 = v2886;

    // 0x141bb36e5: sub r8, rsi
    r8 = v5994;

    // 0x141bb36f4: sub rdx, r9
    rdx = v5965;

    // 0x141bb36f7: add r9, rax
    r9 = v5949;

    // 0x141bb36fa: sub rcx, rax
    rcx = t9;

    // 0x141bb36fd: sub rcx, rsi
    rcx = v6043;

    // 0x141bb3700: sub rcx, r8
    rcx = v6051;

    // 0x141bb3703: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5470;

    // 0x141bb370b: add r9, rdx
    r9 = v6035;

    // 0x141bb370e: sub rcx, rdx
    rcx = v6059;

    // 0x141bb3711: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3318;

    // 0x141bb3719: add rcx, r9
    rcx = v6073;

    // 0x141bb371c: mov rax, qword ptr [rbp - 8]
    rax = v5545;

    // 0x141bb3720: mov r8, qword ptr [rbp - 0x80]
    r8 = v2673;

    // 0x141bb372b: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3743;

    // 0x141bb3732: imul rbx, r11
    rbx = v6129;

    // 0x141bb3736: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3511;

    // 0x141bb373d: mov rax, qword ptr [rbp - 0xa0]
    rax = v3703;

    // 0x141bb3744: sub r9, rax
    r9 = t10;

    // 0x141bb3747: sub r9, rbx
    r9 = t11;

    // 0x141bb3754: add r9, rcx
    r9 = t12;

    // 0x141bb3764: mov rax, r9
    rax = v6157;

    // 0x141bb376b: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3724;

    // 0x141bb3772: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3589;

    // 0x141bb3776: add rcx, r11
    rcx = t13;

    // 0x141bb3779: sub rcx, rbx
    rcx = t14;

    // 0x141bb377c: sub rcx, rax
    rcx = v6193;

    // 0x141bb377f: sub r9, rax
    r9 = v6157;

    // 0x141bb3782: add rbx, rdx
    rbx = t15;

    // 0x141bb3785: add rbx, rax
    rbx = v6217;

    // 0x141bb378c: sub r9, rcx
    r9 = v6209;

    // 0x141bb378f: add rbx, rcx
    rbx = v6225;

    // 0x141bb3792: mov r14, rsi
    r14 = v6089;

    // 0x141bb3795: mov r15, rsi
    r15 = v6089;

    // 0x141bb3798: or r14, rdi
    r14 = v6067;

    // 0x141bb379f: add rbx, r9
    rbx = v6245;

    // 0x141bb37a6: mov rax, qword ptr [rbp - 0xa8]
    rax = v3813;

    // 0x141bb37ad: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2886;

    // 0x141bb37b4: mov rdi, r13
    rdi = v5983;

    // 0x141bb37c5: mov r9, qword ptr [rbp - 0x58]
    r9 = v2792;

    // 0x141bb37d0: mov r13, rbx
    r13 = v6289;

    // 0x141bb37d3: sub rcx, rax
    rcx = v6313;

    // 0x141bb37e3: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5286;

    // 0x141bb37eb: add rsi, rax
    rsi = v6301;

    // 0x141bb37ee: add r13, rsi
    r13 = v6321;

    // 0x141bb37f8: add rsi, r13
    rsi = v6355;

    // 0x141bb37ff: mov rsi, r11
    rsi = v6181;

    // 0x141bb3802: add rsi, qword ptr [rbp - 0xc0]
    rsi = t16;

    // 0x141bb3809: mov rax, rdi
    rax = v6299;

    // 0x141bb380c: mov rcx, rdi
    rcx = v6299;

    // 0x141bb380f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4672;

    // 0x141bb3813: or rcx, rdi
    rcx = v6408;

    // 0x141bb3816: or rcx, r10
    rcx = v6410;

    // 0x141bb3819: or rcx, r14
    rcx = v6417;

    // 0x141bb381c: mov r13, rbx
    r13 = v6341;

    // 0x141bb381f: or rcx, rbx
    rcx = v6424;

    // 0x141bb3822: imul rcx, rsi
    rcx = v6396;

    // 0x141bb3826: add rcx, rdx
    rcx = t17;

    // 0x141bb3837: mov rsi, r9
    rsi = v6307;

    // 0x141bb3842: add rcx, r9
    rcx = v6307;

    // 0x141bb3856: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3681;

    // 0x141bb3861: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3563;

    // 0x141bb3868: sub rdx, r9
    rdx = t18;

    // 0x141bb386f: sub rcx, r9
    rcx = t19;

    // 0x141bb3872: sub rcx, rdx
    rcx = v6516;

    // 0x141bb3879: add rcx, rdx
    rcx = v6512;

    // 0x141bb387c: add r9, rcx
    r9 = v6502;

    // 0x141bb3886: add rcx, r9
    rcx = v6544;

    // 0x141bb3890: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3576;

    // 0x141bb389e: mov rdx, rcx
    rdx = v6593;

    // 0x141bb38ae: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2935;

    // 0x141bb38b5: or rdx, qword ptr [rbp - 0x108]
    rdx = v6613;

    // 0x141bb38bc: or rdx, rbx
    rdx = v6615;

    // 0x141bb38bf: or rdx, r14
    rdx = v6622;

    // 0x141bb38c2: imul rdx, rcx
    rdx = v6605;

    // 0x141bb38d4: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3440;

    // 0x141bb38e2: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3455;

    // 0x141bb38f0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3470;

    // 0x141bb38fe: mov rbx, r8
    rbx = v6105;

    // 0x141bb390b: imul rcx, qword ptr [rbp - 0x100]
    rcx = v6700;

    // 0x141bb3920: imul rdx, qword ptr [rbp - 0x68]
    rdx = v3589;

    // 0x141bb3936: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3537;

    // 0x141bb393d: and rcx, r11
    rcx = t20;

    // 0x141bb3940: add rcx, rcx
    rcx = t21;

    // 0x141bb394d: lea r8, [r11 + rsi]
    r8 = t22;

    // 0x141bb3951: mov r9, r8
    r9 = v6752;

    // 0x141bb3954: sub r8, rcx
    r8 = t23;

    // 0x141bb3961: and r9, rax
    r9 = t24;

    // 0x141bb3964: mov rdx, r11
    rdx = v6733;

    // 0x141bb3967: shr rdx, 0x26
    rdx = t25;

    // 0x141bb396b: shr r11, 0x25
    r11 = t26;

    // 0x141bb396f: and r11d, 0x19ad96f
    r11 = t27;

    // 0x141bb3979: adc edx, 0
    rdx = t28;

    // 0x141bb397c: and r8, rax
    r8 = t29;

    // 0x141bb3982: sbb edx, r11d
    rdx = t30;

    // 0x141bb3985: add edx, 0x2cd6cb7
    rdx = t31;

    // 0x141bb398b: shl rdx, 0x26
    rdx = t32;

    // 0x141bb398f: or rdx, r8
    rdx = t33;

    // 0x141bb399c: mov r8, qword ptr [rbp - 0x40]
    r8 = v2794;

    // 0x141bb39a3: sub rsi, rdx
    rsi = t34;

    // 0x141bb39b0: add rcx, rsi
    rcx = t35;

    // 0x141bb39b3: imul rcx, rdi
    rcx = v6882;

    // 0x141bb39b7: add rcx, rdx
    rcx = t36;

    // 0x141bb39c7: mov r8, qword ptr [rbp - 0x120]
    r8 = v3602;

    // 0x141bb39ce: sub r8, rcx
    r8 = t37;

    // 0x141bb39d1: mov rsi, r8
    rsi = v6913;

    // 0x141bb39d4: mov r9, r8
    r9 = v6913;

    // 0x141bb39db: sub rdx, rcx
    rdx = t38;

    // 0x141bb39de: sub rdx, rsi
    rdx = v6929;

    // 0x141bb39eb: add r8, rdx
    r8 = t39;

    // 0x141bb39f3: add rcx, rsi
    rcx = v6894;

    // 0x141bb39f6: mov rdx, r9
    rdx = v6923;

    // 0x141bb39f9: sub rdx, rsi
    rdx = v6967;

    // 0x141bb39fc: add rcx, r8
    rcx = v6959;

    // 0x141bb39ff: sub rdx, r8
    rdx = v6969;

    // 0x141bb3a06: add rdx, rcx
    rdx = v6977;

    // 0x141bb3a1d: mov r11, qword ptr [rbp - 0x18]
    r11 = v5470;

    // 0x141bb3a25: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5401;

    // 0x141bb3a2c: sub rcx, rax
    rcx = v7034;

    // 0x141bb3a2f: mov rdx, rcx
    rdx = v7042;

    // 0x141bb3a43: add r12, rax
    r12 = v7062;

    // 0x141bb3a57: add rax, rcx
    rax = v7080;

    // 0x141bb3a6b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4459;

    // 0x141bb3a8e: add rdx, rcx
    rdx = v7125;

    // 0x141bb3a91: imul rdx, rdi
    rdx = v7127;

    // 0x141bb3a95: or r10, qword ptr [rbp - 0x48]
    r10 = v5196;

    // 0x141bb3aad: sub rcx, rsi
    rcx = v7146;

    // 0x141bb3ac2: sub rcx, r8
    rcx = v7168;

    // 0x141bb3ad6: sub rcx, r9
    rcx = v7184;

    // 0x141bb3ae0: add rax, qword ptr [rbp - 0x110]
    rax = v3550;

    // 0x141bb3aea: add rax, rsi
    rax = v7234;

    // 0x141bb3aed: add rax, r8
    rax = v7242;

    // 0x141bb3af0: add rax, r9
    rax = v7250;

    // 0x141bb3af3: add rax, rcx
    rax = v7258;

    // 0x141bb3b07: mov r12, rbx
    r12 = v6698;

    // 0x141bb3b11: pop rbp
    rbp = v2057;

    // 0x140395e61: mov rsp, r12
    rsp = v7292;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6095;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6268;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6375;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6444;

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
    r9 = v6564;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6640;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6659;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6672;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6685;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6716;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6997;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140395e71: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t40;
    *(uint8_t*)0x7fff001fee4e = t41;
    *(uint8_t*)0x7fff001fee4d = t42;
    *(uint8_t*)0x7fff001fee4c = t43;
    *(uint8_t*)0x7fff001fee4b = t44;
    *(uint8_t*)0x7fff001fee4a = t45;
    *(uint8_t*)0x7fff001fee49 = t46;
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
    *(uint8_t*)0x7fff001fee77 = t47;
    *(uint8_t*)0x7fff001fee76 = t48;
    *(uint8_t*)0x7fff001fee75 = t49;
    *(uint8_t*)0x7fff001fee74 = t50;
    *(uint8_t*)0x7fff001fee73 = t51;
    *(uint8_t*)0x7fff001fee72 = t52;
    *(uint8_t*)0x7fff001fee71 = t53;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t54;
    *(uint8_t*)0x7fff001fee96 = t55;
    *(uint8_t*)0x7fff001fee95 = t56;
    *(uint8_t*)0x7fff001fee94 = t57;
    *(uint8_t*)0x7fff001fee93 = t58;
    *(uint8_t*)0x7fff001fee92 = t59;
    *(uint8_t*)0x7fff001fee91 = t60;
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
    *(uint8_t*)0x7fff001feecf = t61;
    *(uint8_t*)0x7fff001feece = t62;
    *(uint8_t*)0x7fff001feecd = t63;
    *(uint8_t*)0x7fff001feecc = t64;
    *(uint8_t*)0x7fff001feecb = t65;
    *(uint8_t*)0x7fff001feeca = t66;
    *(uint8_t*)0x7fff001feec9 = t67;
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
    *(uint8_t*)0x7fff001fee27 = t68;
    *(uint8_t*)0x7fff001fee26 = t69;
    *(uint8_t*)0x7fff001fee25 = t70;
    *(uint8_t*)0x7fff001fee24 = t71;
    *(uint8_t*)0x7fff001fee23 = t72;
    *(uint8_t*)0x7fff001fee22 = t73;
    *(uint8_t*)0x7fff001fee21 = t74;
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
    *(uint8_t*)0x7fff001fef2f = t75;
    *(uint8_t*)0x7fff001fef2e = t76;
    *(uint8_t*)0x7fff001fef2d = t77;
    *(uint8_t*)0x7fff001fef2c = t78;
    *(uint8_t*)0x7fff001fef2b = t79;
    *(uint8_t*)0x7fff001fef2a = t80;
    *(uint8_t*)0x7fff001fef29 = t81;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t82;
    *(uint8_t*)0x7fff001fef3e = t83;
    *(uint8_t*)0x7fff001fef3d = t84;
    *(uint8_t*)0x7fff001fef3c = t85;
    *(uint8_t*)0x7fff001fef3b = t86;
    *(uint8_t*)0x7fff001fef3a = t87;
    *(uint8_t*)0x7fff001fef39 = t88;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t89;
    *(uint8_t*)0x7fff001fef46 = t90;
    *(uint8_t*)0x7fff001fef45 = t91;
    *(uint8_t*)0x7fff001fef44 = t92;
    *(uint8_t*)0x7fff001fef43 = t93;
    *(uint8_t*)0x7fff001fef42 = t94;
    *(uint8_t*)0x7fff001fef41 = t95;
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
    *(uint8_t*)0x7fff001fef67 = t96;
    *(uint8_t*)0x7fff001fef66 = t97;
    *(uint8_t*)0x7fff001fef65 = t98;
    *(uint8_t*)0x7fff001fef64 = t99;
    *(uint8_t*)0x7fff001fef63 = t100;
    *(uint8_t*)0x7fff001fef62 = t101;
    *(uint8_t*)0x7fff001fef61 = t102;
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
    *(uint8_t*)0x7fff001fef97 = t103;
    *(uint8_t*)0x7fff001fef96 = t104;
    *(uint8_t*)0x7fff001fef95 = t105;
    *(uint8_t*)0x7fff001fef94 = t106;
    *(uint8_t*)0x7fff001fef93 = t107;
    *(uint8_t*)0x7fff001fef92 = t108;
    *(uint8_t*)0x7fff001fef91 = t109;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t110;
    *(uint8_t*)0x7fff001fef9e = t111;
    *(uint8_t*)0x7fff001fef9d = t112;
    *(uint8_t*)0x7fff001fef9c = t113;
    *(uint8_t*)0x7fff001fef9b = t114;
    *(uint8_t*)0x7fff001fef9a = t115;
    *(uint8_t*)0x7fff001fef99 = t116;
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
    *(uint8_t*)0x7fff001fefb7 = t117;
    *(uint8_t*)0x7fff001fefb6 = t118;
    *(uint8_t*)0x7fff001fefb5 = t119;
    *(uint8_t*)0x7fff001fefb4 = t120;
    *(uint8_t*)0x7fff001fefb3 = t121;
    *(uint8_t*)0x7fff001fefb2 = t122;
    *(uint8_t*)0x7fff001fefb1 = t123;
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

    // 0x1403dcb3c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14015ac2b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14015ac3c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bb2c22: push rbp
    *(uint8_t*)0x7fff001fee37 = t96;
    *(uint8_t*)0x7fff001fee36 = t97;
    *(uint8_t*)0x7fff001fee35 = t98;
    *(uint8_t*)0x7fff001fee34 = t99;
    *(uint8_t*)0x7fff001fee33 = t100;
    *(uint8_t*)0x7fff001fee32 = t101;
    *(uint8_t*)0x7fff001fee31 = t102;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bb2c71: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xb37cf42223ace271;

    // 0x141bb2c85: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xb37cf42223ace272;

    // 0x141bb2c8f: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2871;

    // 0x141bb2ca5: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xce0da894b55ce900;

    // 0x141bb2cac: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2905;

    // 0x141bb2cbd: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xce0da894b55ce8ff;

    // 0x141bb2cc4: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2935;

    // 0x141bb2d40: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v2886;

    // 0x141bb2d73: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3073;

    // 0x141bb2dcd: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x2b;
    *(uint8_t*)0x7fff001fed1e = 0x33;
    *(uint8_t*)0x7fff001fed1d = 0xa2;
    *(uint8_t*)0x7fff001fed1c = 0x45;
    *(uint8_t*)0x7fff001fed1b = 0xe8;
    *(uint8_t*)0x7fff001fed1a = 0x84;
    *(uint8_t*)0x7fff001fed19 = 0x3f;
    *(uint64_t*)0x7fff001fed18 = v3256;

    // 0x141bb2de4: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x48;
    *(uint8_t*)0x7fff001fed5e = 0x1c;
    *(uint8_t*)0x7fff001fed5d = 0xf3;
    *(uint8_t*)0x7fff001fed5c = 0x58;
    *(uint8_t*)0x7fff001fed5b = 0x8f;
    *(uint8_t*)0x7fff001fed5a = 0xb5;
    *(uint8_t*)0x7fff001fed59 = 0xc3;
    *(uint64_t*)0x7fff001fed58 = v3284;

    // 0x141bb2dff: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3318;

    // 0x141bb2e09: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3338;

    // 0x141bb2e24: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3363;

    // 0x141bb2e6e: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x141bb2e7b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t124;
    *(uint8_t*)0x7fff001fed46 = t125;
    *(uint8_t*)0x7fff001fed45 = t126;
    *(uint8_t*)0x7fff001fed44 = t127;
    *(uint8_t*)0x7fff001fed43 = t128;
    *(uint8_t*)0x7fff001fed42 = t129;
    *(uint8_t*)0x7fff001fed41 = t130;
    *(uint64_t*)0x7fff001fed40 = v3440;

    // 0x141bb2e8b: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t131;
    *(uint8_t*)0x7fff001fed4e = t132;
    *(uint8_t*)0x7fff001fed4d = t133;
    *(uint8_t*)0x7fff001fed4c = t134;
    *(uint8_t*)0x7fff001fed4b = t135;
    *(uint8_t*)0x7fff001fed4a = t136;
    *(uint8_t*)0x7fff001fed49 = t137;
    *(uint64_t*)0x7fff001fed48 = v3455;

    // 0x141bb2e9b: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t138;
    *(uint8_t*)0x7fff001fed56 = t139;
    *(uint8_t*)0x7fff001fed55 = t140;
    *(uint8_t*)0x7fff001fed54 = t141;
    *(uint8_t*)0x7fff001fed53 = t142;
    *(uint8_t*)0x7fff001fed52 = t143;
    *(uint8_t*)0x7fff001fed51 = t144;
    *(uint64_t*)0x7fff001fed50 = v3470;

    // 0x141bb2ea6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x3c;
    *(uint8_t*)0x7fff001fedc6 = 0xd2;
    *(uint8_t*)0x7fff001fedc5 = 0x94;
    *(uint8_t*)0x7fff001fedc4 = 0xaa;
    *(uint8_t*)0x7fff001fedc3 = 0xd4;
    *(uint8_t*)0x7fff001fedc2 = 0xbd;
    *(uint8_t*)0x7fff001fedc1 = 0xbf;
    *(uint64_t*)0x7fff001fedc0 = v3485;

    // 0x141bb2eaf: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t145;
    *(uint8_t*)0x7fff001fee0e = t146;
    *(uint8_t*)0x7fff001fee0d = t147;
    *(uint8_t*)0x7fff001fee0c = t148;
    *(uint8_t*)0x7fff001fee0b = t149;
    *(uint8_t*)0x7fff001fee0a = t150;
    *(uint8_t*)0x7fff001fee09 = t151;
    *(uint64_t*)0x7fff001fee08 = v3498;

    // 0x141bb2eb8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t152;
    *(uint8_t*)0x7fff001fed7e = t153;
    *(uint8_t*)0x7fff001fed7d = t154;
    *(uint8_t*)0x7fff001fed7c = t155;
    *(uint8_t*)0x7fff001fed7b = t156;
    *(uint8_t*)0x7fff001fed7a = t157;
    *(uint8_t*)0x7fff001fed79 = t158;
    *(uint64_t*)0x7fff001fed78 = v3511;

    // 0x141bb2ec4: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t159;
    *(uint8_t*)0x7fff001fed76 = t160;
    *(uint8_t*)0x7fff001fed75 = t161;
    *(uint8_t*)0x7fff001fed74 = t162;
    *(uint8_t*)0x7fff001fed73 = t163;
    *(uint8_t*)0x7fff001fed72 = t164;
    *(uint8_t*)0x7fff001fed71 = t165;
    *(uint64_t*)0x7fff001fed70 = v3524;

    // 0x141bb2ed3: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t166;
    *(uint8_t*)0x7fff001fed3e = t167;
    *(uint8_t*)0x7fff001fed3d = t168;
    *(uint8_t*)0x7fff001fed3c = t169;
    *(uint8_t*)0x7fff001fed3b = t170;
    *(uint8_t*)0x7fff001fed3a = t171;
    *(uint8_t*)0x7fff001fed39 = t172;
    *(uint64_t*)0x7fff001fed38 = v3537;

    // 0x141bb2ee2: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3550;

    // 0x141bb2ef1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t173;
    *(uint8_t*)0x7fff001fed66 = t174;
    *(uint8_t*)0x7fff001fed65 = t175;
    *(uint8_t*)0x7fff001fed64 = t176;
    *(uint8_t*)0x7fff001fed63 = t177;
    *(uint8_t*)0x7fff001fed62 = t178;
    *(uint8_t*)0x7fff001fed61 = t179;
    *(uint64_t*)0x7fff001fed60 = v3563;

    // 0x141bb2f00: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3576;

    // 0x141bb2f0c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t180;
    *(uint8_t*)0x7fff001fedce = t181;
    *(uint8_t*)0x7fff001fedcd = t182;
    *(uint8_t*)0x7fff001fedcc = t183;
    *(uint8_t*)0x7fff001fedcb = t184;
    *(uint8_t*)0x7fff001fedca = t185;
    *(uint8_t*)0x7fff001fedc9 = t186;
    *(uint64_t*)0x7fff001fedc8 = v3589;

    // 0x141bb2f18: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t187;
    *(uint8_t*)0x7fff001fed16 = t188;
    *(uint8_t*)0x7fff001fed15 = t189;
    *(uint8_t*)0x7fff001fed14 = t190;
    *(uint8_t*)0x7fff001fed13 = t191;
    *(uint8_t*)0x7fff001fed12 = t192;
    *(uint8_t*)0x7fff001fed11 = t193;
    *(uint64_t*)0x7fff001fed10 = v3602;

    // 0x141bb2f31: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001fedbf = 0x48;
    *(uint8_t*)0x7fff001fedbe = 0x1c;
    *(uint8_t*)0x7fff001fedbd = 0xf3;
    *(uint8_t*)0x7fff001fedbc = 0x58;
    *(uint8_t*)0x7fff001fedbb = 0x8f;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0xc3;
    *(uint64_t*)0x7fff001fedb8 = v3284;

    // 0x141bb2f6c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x8f;
    *(uint8_t*)0x7fff001fed6a = 0xb5;
    *(uint8_t*)0x7fff001fed69 = 0xc3;
    *(uint64_t*)0x7fff001fed68 = v3681;

    // 0x141bb2f83: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x82;
    *(uint8_t*)0x7fff001fed96 = 0xef;
    *(uint8_t*)0x7fff001fed95 = 0x70;
    *(uint8_t*)0x7fff001fed94 = 0xdc;
    *(uint8_t*)0x7fff001fed93 = 0x70;
    *(uint8_t*)0x7fff001fed92 = 0x88;
    *(uint8_t*)0x7fff001fed91 = 0xa9;
    *(uint64_t*)0x7fff001fed90 = v3703;

    // 0x141bb2f97: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x69;
    *(uint8_t*)0x7fff001fed86 = 0xf4;
    *(uint8_t*)0x7fff001fed85 = 0xf9;
    *(uint8_t*)0x7fff001fed84 = 0xb0;
    *(uint8_t*)0x7fff001fed83 = 0x6d;
    *(uint8_t*)0x7fff001fed82 = 0x79;
    *(uint8_t*)0x7fff001fed81 = 0x50;
    *(uint64_t*)0x7fff001fed80 = v3724;

    // 0x141bb2fa1: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t194;
    *(uint8_t*)0x7fff001fed9e = t195;
    *(uint8_t*)0x7fff001fed9d = t196;
    *(uint8_t*)0x7fff001fed9c = t197;
    *(uint8_t*)0x7fff001fed9b = t198;
    *(uint8_t*)0x7fff001fed9a = t199;
    *(uint8_t*)0x7fff001fed99 = t200;
    *(uint64_t*)0x7fff001fed98 = v3743;

    // 0x141bb2fb5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2b800eeb0e7c40e4;

    // 0x141bb2fd9: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141bb2fe0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xc7;
    *(uint8_t*)0x7fff001fed8e = 0xe4;
    *(uint8_t*)0x7fff001fed8d = 0xc;
    *(uint8_t*)0x7fff001fed8c = 0x67;
    *(uint8_t*)0x7fff001fed8b = 0xaf;
    *(uint8_t*)0x7fff001fed8a = 0xba;
    *(uint8_t*)0x7fff001fed89 = 0x44;
    *(uint64_t*)0x7fff001fed88 = v3813;

    // 0x141bb305b: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x4e;
    *(uint8_t*)0x7fff001fedf6 = 0xff;
    *(uint8_t*)0x7fff001fedf5 = 0xd3;
    *(uint8_t*)0x7fff001fedf4 = 0x5f;
    *(uint8_t*)0x7fff001fedf3 = 0xcf;
    *(uint8_t*)0x7fff001fedf2 = 0xae;
    *(uint8_t*)0x7fff001fedf1 = 0x31;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x141bb30c7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4097;

    // 0x141bb31f0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x2bca8c74093d5ec9;

    // 0x141bb31fe: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4459;

    // 0x141bb32bb: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4672;

    // 0x141bb3315: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdfae4b8aac474ccd;

    // 0x141bb332a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4796;

    // 0x141bb347f: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5196;

    // 0x141bb34c7: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5273;

    // 0x141bb34ce: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5286;

    // 0x141bb3522: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x51;
    *(uint8_t*)0x7fff001fee16 = 0x25;
    *(uint8_t*)0x7fff001fee15 = 0x21;
    *(uint8_t*)0x7fff001fee14 = 0x77;
    *(uint8_t*)0x7fff001fee13 = 0xea;
    *(uint8_t*)0x7fff001fee12 = 0xc8;
    *(uint8_t*)0x7fff001fee11 = 0x94;
    *(uint64_t*)0x7fff001fee10 = v5401;

    // 0x141bb354a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5470;

    // 0x141bb358b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x55;
    *(uint8_t*)0x7fff001fee2e = 0x1e;
    *(uint8_t*)0x7fff001fee2d = 0xc8;
    *(uint8_t*)0x7fff001fee2c = 0xfb;
    *(uint8_t*)0x7fff001fee2b = 0xb3;
    *(uint8_t*)0x7fff001fee2a = 0x28;
    *(uint8_t*)0x7fff001fee29 = 0x24;
    *(uint64_t*)0x7fff001fee28 = v5545;

    // 0x141bb3649: cmp r14, r10
    *(bytes<0>*)<sym> = v5619;

    // 0x141bb3650: cmp rdx, r10
    *(bytes<0>*)<sym> = v5650;

    // 0x141bb366a: cmp r11, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bb3672: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bb36ec: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5985;

    // 0x141bb3724: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = 0x55;
    *(uint8_t*)0x7fff001fee46 = 0x1e;
    *(uint8_t*)0x7fff001fee45 = 0xc8;
    *(uint8_t*)0x7fff001fee44 = 0xfb;
    *(uint8_t*)0x7fff001fee43 = 0xb3;
    *(uint8_t*)0x7fff001fee42 = 0x28;
    *(uint8_t*)0x7fff001fee41 = 0x24;
    *(uint64_t*)0x7fff001fee40 = v6103;

    // 0x141bb3727: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v6095;

    // 0x141bb37a2: mov qword ptr [r8 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t201;
    *(uint8_t*)0x7fff001fee76 = t202;
    *(uint8_t*)0x7fff001fee75 = t203;
    *(uint8_t*)0x7fff001fee74 = t204;
    *(uint8_t*)0x7fff001fee73 = t205;
    *(uint8_t*)0x7fff001fee72 = t206;
    *(uint8_t*)0x7fff001fee71 = t207;
    *(uint64_t*)0x7fff001fee70 = v6268;

    // 0x141bb37fb: mov qword ptr [r8 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6375;

    // 0x141bb3829: mov qword ptr [r8 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t208;
    *(uint8_t*)0x7fff001fee96 = t209;
    *(uint8_t*)0x7fff001fee95 = t210;
    *(uint8_t*)0x7fff001fee94 = t211;
    *(uint8_t*)0x7fff001fee93 = t212;
    *(uint8_t*)0x7fff001fee92 = t213;
    *(uint8_t*)0x7fff001fee91 = t214;
    *(uint64_t*)0x7fff001fee90 = v6444;

    // 0x141bb3845: mov qword ptr [r8 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6475;

    // 0x141bb3889: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t215;
    *(uint8_t*)0x7fff001fef2e = t216;
    *(uint8_t*)0x7fff001fef2d = t217;
    *(uint8_t*)0x7fff001fef2c = t218;
    *(uint8_t*)0x7fff001fef2b = t219;
    *(uint8_t*)0x7fff001fef2a = t220;
    *(uint8_t*)0x7fff001fef29 = t221;
    *(uint64_t*)0x7fff001fef28 = v6564;

    // 0x141bb38cd: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6640;

    // 0x141bb38db: mov qword ptr [r8 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t222;
    *(uint8_t*)0x7fff001fef3e = t223;
    *(uint8_t*)0x7fff001fef3d = t224;
    *(uint8_t*)0x7fff001fef3c = t225;
    *(uint8_t*)0x7fff001fef3b = t226;
    *(uint8_t*)0x7fff001fef3a = t227;
    *(uint8_t*)0x7fff001fef39 = t228;
    *(uint64_t*)0x7fff001fef38 = v6659;

    // 0x141bb38e9: mov qword ptr [r8 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t229;
    *(uint8_t*)0x7fff001fef46 = t230;
    *(uint8_t*)0x7fff001fef45 = t231;
    *(uint8_t*)0x7fff001fef44 = t232;
    *(uint8_t*)0x7fff001fef43 = t233;
    *(uint8_t*)0x7fff001fef42 = t234;
    *(uint8_t*)0x7fff001fef41 = t235;
    *(uint64_t*)0x7fff001fef40 = v6672;

    // 0x141bb38f7: mov qword ptr [r8 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t236;
    *(uint8_t*)0x7fff001fef66 = t237;
    *(uint8_t*)0x7fff001fef65 = t238;
    *(uint8_t*)0x7fff001fef64 = t239;
    *(uint8_t*)0x7fff001fef63 = t240;
    *(uint8_t*)0x7fff001fef62 = t241;
    *(uint8_t*)0x7fff001fef61 = t242;
    *(uint64_t*)0x7fff001fef60 = v6685;

    // 0x141bb3925: mov qword ptr [r8 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t243;
    *(uint8_t*)0x7fff001fef96 = t244;
    *(uint8_t*)0x7fff001fef95 = t245;
    *(uint8_t*)0x7fff001fef94 = t246;
    *(uint8_t*)0x7fff001fef93 = t247;
    *(uint8_t*)0x7fff001fef92 = t248;
    *(uint8_t*)0x7fff001fef91 = t249;
    *(uint64_t*)0x7fff001fef90 = v6716;

    // 0x141bb396f: and r11d, 0x19ad96f
    *(bytes<0>*)<sym> = t250;

    // 0x141bb3976: cmp r9, rsi
    *(bytes<0>*)<sym> = t251;

    // 0x141bb3979: adc edx, 0
    *(bytes<0>*)<sym> = t252;

    // 0x141bb397f: cmp r9, r8
    *(bytes<0>*)<sym> = t253;

    // 0x141bb3982: sbb edx, r11d
    *(bytes<0>*)<sym> = t254;

    // 0x141bb3985: add edx, 0x2cd6cb7
    *(bytes<0>*)<sym> = t255;

    // 0x141bb3a09: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t256;
    *(uint8_t*)0x7fff001fefb6 = t257;
    *(uint8_t*)0x7fff001fefb5 = t258;
    *(uint8_t*)0x7fff001fefb4 = t259;
    *(uint8_t*)0x7fff001fefb3 = t260;
    *(uint8_t*)0x7fff001fefb2 = t261;
    *(uint8_t*)0x7fff001fefb1 = t262;
    *(uint64_t*)0x7fff001fefb0 = v6997;

    // 0x141bb3a5a: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd3;
    *(uint8_t*)0x7fff001fefde = 0x7a;
    *(uint8_t*)0x7fff001fefdd = 0x3a;
    *(uint8_t*)0x7fff001fefdc = 0x7f;
    *(uint8_t*)0x7fff001fefdb = 0x3d;
    *(uint8_t*)0x7fff001fefda = 0x88;
    *(uint8_t*)0x7fff001fefd9 = 0x8d;
    *(uint64_t*)0x7fff001fefd8 = v7092;

    // 0x140395e64: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x140395e69;

    // 0x140395e71: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x140395e75;

    // 0x17cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

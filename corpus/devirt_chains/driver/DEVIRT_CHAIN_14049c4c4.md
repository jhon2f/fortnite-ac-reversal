# Devirtualized pseudocode — chain driver_14049c4c4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049c4c4` |
| seed | `0x15cd09c22a4e64db` |
| insns_emulated | `4000` |
| expected_insns | `843` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x182e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 790 |
| raw mem_writes | 7367 |
| stmts after lifting | 8157 |
| constant-only writes before fold | 7496 |
| constant-only writes after fold  | 7496 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 6862 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1830
```

## CSE common sub-expressions

```
    t1 = (v4911 ^ v4907)
    t2 = (v4913 * v4907)
    t3 = (v4924 >> 0x3c)
    t4 = (v4933 >> 0x20)
    t5 = (v4935 >> (zext<64>(extract<7:0>(v4926)) & 0x3f))
    t6 = (v4951 ^ v4949)
    t7 = (v4953 * v4949)
    t8 = (v4964 >> 0x3c)
    t9 = (v4973 >> 0x20)
   t10 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
   t11 = (v4942 ^ v4920)
   t12 = (v4989 * v4907)
   t13 = (v4982 ^ v4960)
   t14 = (v5000 * v4949)
   t15 = (v5007 ^ v4996)
   t16 = (v5018 ^ v5011)
   t17 = (v5029 ^ v5027)
   t18 = (v5031 * v5027)
   t19 = (v5042 >> 0x3c)
   t20 = (v5051 >> 0x20)
   t21 = (v5053 >> (zext<64>(extract<7:0>(v5044)) & 0x3f))
   t22 = (v5060 ^ v5038)
   t23 = (v5067 * v5027)
   t24 = (v5074 ^ v4996)
   t25 = (v5085 ^ v5078)
   t26 = (v5096 ^ v5094)
   t27 = (v5100 * v5094)
   t28 = (v5111 >> 0x3c)
   t29 = (v5120 >> 0x20)
   t30 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t31 = (v5087 | v5020)
   t32 = (v5129 ^ v5107)
   t33 = (v5143 * v5094)
   t34 = (v5150 ^ v4996)
   t35 = (v5161 ^ v5154)
   t36 = (v5163 | v5136)
   t37 = concat(0x0, ((v5222 == 1) ? 0x1 : 0x0))
   t38 = (v5230 ^ v5228)
   t39 = (v5232 * v5228)
   t40 = (v5243 >> 0x3c)
   t41 = (v5252 >> 0x20)
   t42 = (v5254 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
   t43 = (v5261 ^ v5239)
   t44 = (v5303 * v5228)
   t45 = (v5310 ^ v4996)
   t46 = (v5452 + v5404)
   t47 = (v5899 - v5892)
   t48 = (v5909 + v5901)
   t49 = (v6017 + v6048)
   t50 = (v6135 - v6128)
   t51 = (v6145 + v6137)
   t52 = (v6157 + v6165)
   t53 = -(v6223)
   t54 = -(v6256)
   t55 = -(v6415)
   t56 = -(v6448)
   t57 = -(v6483)
   t58 = -(v6518)
   t59 = (v6568 - v6561)
   t60 = (v6578 + v6570)
   t61 = (v6594 + v6588)
   t62 = (v6647 - v6639)
   t63 = (v6657 + v6649)
   t64 = extract<63:56>(v2048)
   t65 = extract<55:48>(v2048)
   t66 = extract<47:40>(v2048)
   t67 = extract<39:32>(v2048)
   t68 = extract<31:24>(v2048)
   t69 = extract<23:16>(v2048)
   t70 = extract<15:8>(v2048)
   t71 = extract<63:56>(v2050)
   t72 = extract<55:48>(v2050)
   t73 = extract<47:40>(v2050)
   t74 = extract<39:32>(v2050)
   t75 = extract<31:24>(v2050)
   t76 = extract<23:16>(v2050)
   t77 = extract<15:8>(v2050)
   t78 = extract<63:56>(v2054)
   t79 = extract<55:48>(v2054)
   t80 = extract<47:40>(v2054)
   t81 = extract<39:32>(v2054)
   t82 = extract<31:24>(v2054)
   t83 = extract<23:16>(v2054)
   t84 = extract<15:8>(v2054)
   t85 = extract<63:56>(v2058)
   t86 = extract<55:48>(v2058)
   t87 = extract<47:40>(v2058)
   t88 = extract<39:32>(v2058)
   t89 = extract<31:24>(v2058)
   t90 = extract<23:16>(v2058)
   t91 = extract<15:8>(v2058)
   t92 = extract<63:56>(v2056)
   t93 = extract<55:48>(v2056)
   t94 = extract<47:40>(v2056)
   t95 = extract<39:32>(v2056)
   t96 = extract<31:24>(v2056)
   t97 = extract<23:16>(v2056)
   t98 = extract<15:8>(v2056)
   t99 = extract<63:56>(v2051)
  t100 = extract<55:48>(v2051)
  t101 = extract<47:40>(v2051)
  t102 = extract<39:32>(v2051)
  t103 = extract<31:24>(v2051)
  t104 = extract<23:16>(v2051)
  t105 = extract<15:8>(v2051)
  t106 = extract<63:56>(v2053)
  t107 = extract<55:48>(v2053)
  t108 = extract<47:40>(v2053)
  t109 = extract<39:32>(v2053)
  t110 = extract<31:24>(v2053)
  t111 = extract<23:16>(v2053)
  t112 = extract<15:8>(v2053)
  t113 = extract<63:56>(v2055)
  t114 = extract<55:48>(v2055)
  t115 = extract<47:40>(v2055)
  t116 = extract<39:32>(v2055)
  t117 = extract<31:24>(v2055)
  t118 = extract<23:16>(v2055)
  t119 = extract<15:8>(v2055)
  t120 = extract<63:56>(v2057)
  t121 = extract<55:48>(v2057)
  t122 = extract<47:40>(v2057)
  t123 = extract<39:32>(v2057)
  t124 = extract<31:24>(v2057)
  t125 = extract<23:16>(v2057)
  t126 = extract<15:8>(v2057)
  t127 = extract<63:56>(v2403)
  t128 = extract<55:48>(v2403)
  t129 = extract<47:40>(v2403)
  t130 = extract<39:32>(v2403)
  t131 = extract<31:24>(v2403)
  t132 = extract<23:16>(v2403)
  t133 = extract<15:8>(v2403)
  t134 = extract<63:56>(v2059)
  t135 = extract<55:48>(v2059)
  t136 = extract<47:40>(v2059)
  t137 = extract<39:32>(v2059)
  t138 = extract<31:24>(v2059)
  t139 = extract<23:16>(v2059)
  t140 = extract<15:8>(v2059)
  t141 = extract<63:56>(v2049)
  t142 = extract<55:48>(v2049)
  t143 = extract<47:40>(v2049)
  t144 = extract<39:32>(v2049)
  t145 = extract<31:24>(v2049)
  t146 = extract<23:16>(v2049)
  t147 = extract<15:8>(v2049)
  t148 = extract<63:56>(v2805)
  t149 = extract<55:48>(v2805)
  t150 = extract<47:40>(v2805)
  t151 = extract<39:32>(v2805)
  t152 = extract<31:24>(v2805)
  t153 = extract<23:16>(v2805)
  t154 = extract<15:8>(v2805)
  t155 = extract<63:56>(v2818)
  t156 = extract<55:48>(v2818)
  t157 = extract<47:40>(v2818)
  t158 = extract<39:32>(v2818)
  t159 = extract<31:24>(v2818)
  t160 = extract<23:16>(v2818)
  t161 = extract<15:8>(v2818)
  t162 = extract<63:56>(v2951)
  t163 = extract<55:48>(v2951)
  t164 = extract<47:40>(v2951)
  t165 = extract<39:32>(v2951)
  t166 = extract<31:24>(v2951)
  t167 = extract<23:16>(v2951)
  t168 = extract<15:8>(v2951)
  t169 = extract<63:56>(v2964)
  t170 = extract<55:48>(v2964)
  t171 = extract<47:40>(v2964)
  t172 = extract<39:32>(v2964)
  t173 = extract<31:24>(v2964)
  t174 = extract<23:16>(v2964)
  t175 = extract<15:8>(v2964)
  t176 = extract<63:56>(v3003)
  t177 = extract<55:48>(v3003)
  t178 = extract<47:40>(v3003)
  t179 = extract<39:32>(v3003)
  t180 = extract<31:24>(v3003)
  t181 = extract<23:16>(v3003)
  t182 = extract<15:8>(v3003)
  t183 = extract<63:56>(v3018)
  t184 = extract<55:48>(v3018)
  t185 = extract<47:40>(v3018)
  t186 = extract<39:32>(v3018)
  t187 = extract<31:24>(v3018)
  t188 = extract<23:16>(v3018)
  t189 = extract<15:8>(v3018)
  t190 = extract<63:56>(v3031)
  t191 = extract<55:48>(v3031)
  t192 = extract<47:40>(v3031)
  t193 = extract<39:32>(v3031)
  t194 = extract<31:24>(v3031)
  t195 = extract<23:16>(v3031)
  t196 = extract<15:8>(v3031)
  t197 = extract<63:56>(v3044)
  t198 = extract<55:48>(v3044)
  t199 = extract<47:40>(v3044)
  t200 = extract<39:32>(v3044)
  t201 = extract<31:24>(v3044)
  t202 = extract<23:16>(v3044)
  t203 = extract<15:8>(v3044)
  t204 = extract<63:56>(v3057)
  t205 = extract<55:48>(v3057)
  t206 = extract<47:40>(v3057)
  t207 = extract<39:32>(v3057)
  t208 = extract<31:24>(v3057)
  t209 = extract<23:16>(v3057)
  t210 = extract<15:8>(v3057)
  t211 = extract<63:56>(v5314)
  t212 = extract<55:48>(v5314)
  t213 = extract<47:40>(v5314)
  t214 = extract<39:32>(v5314)
  t215 = extract<31:24>(v5314)
  t216 = extract<23:16>(v5314)
  t217 = extract<15:8>(v5314)
  t218 = extract<63:56>(v6065)
  t219 = extract<55:48>(v6065)
  t220 = extract<47:40>(v6065)
  t221 = extract<39:32>(v6065)
  t222 = extract<31:24>(v6065)
  t223 = extract<23:16>(v6065)
  t224 = extract<15:8>(v6065)
  t225 = extract<63:56>(v6169)
  t226 = extract<55:48>(v6169)
  t227 = extract<47:40>(v6169)
  t228 = extract<39:32>(v6169)
  t229 = extract<31:24>(v6169)
  t230 = extract<23:16>(v6169)
  t231 = extract<15:8>(v6169)
  t232 = extract<63:56>(v6237)
  t233 = extract<55:48>(v6237)
  t234 = extract<47:40>(v6237)
  t235 = extract<39:32>(v6237)
  t236 = extract<31:24>(v6237)
  t237 = extract<23:16>(v6237)
  t238 = extract<15:8>(v6237)
  t239 = extract<63:56>(v6270)
  t240 = extract<55:48>(v6270)
  t241 = extract<47:40>(v6270)
  t242 = extract<39:32>(v6270)
  t243 = extract<31:24>(v6270)
  t244 = extract<23:16>(v6270)
  t245 = extract<15:8>(v6270)
  t246 = extract<63:56>(v6429)
  t247 = extract<55:48>(v6429)
  t248 = extract<47:40>(v6429)
  t249 = extract<39:32>(v6429)
  t250 = extract<31:24>(v6429)
  t251 = extract<23:16>(v6429)
  t252 = extract<15:8>(v6429)
  t253 = extract<63:56>(v6464)
  t254 = extract<55:48>(v6464)
  t255 = extract<47:40>(v6464)
  t256 = extract<39:32>(v6464)
  t257 = extract<31:24>(v6464)
  t258 = extract<23:16>(v6464)
  t259 = extract<15:8>(v6464)
  t260 = extract<63:56>(v6499)
  t261 = extract<55:48>(v6499)
  t262 = extract<47:40>(v6499)
  t263 = extract<39:32>(v6499)
  t264 = extract<31:24>(v6499)
  t265 = extract<23:16>(v6499)
  t266 = extract<15:8>(v6499)
  t267 = extract<63:56>(v6536)
  t268 = extract<55:48>(v6536)
  t269 = extract<47:40>(v6536)
  t270 = extract<39:32>(v6536)
  t271 = extract<31:24>(v6536)
  t272 = extract<23:16>(v6536)
  t273 = extract<15:8>(v6536)
  t274 = extract<63:56>(v6602)
  t275 = extract<55:48>(v6602)
  t276 = extract<47:40>(v6602)
  t277 = extract<39:32>(v6602)
  t278 = extract<31:24>(v6602)
  t279 = extract<23:16>(v6602)
  t280 = extract<15:8>(v6602)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140185424: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bf9a12: mov rbp, rsp
    rbp = v2770;

    // 0x140bf9a1c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140bf9a24: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140bf9a30: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140bf9a3c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140bf9a44: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140bf9a84: mov rdx, rdi
    rdx = v2879;

    // 0x140bf9aae: add rax, r8
    rax = v2935;

    // 0x140bf9ab1: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140bf9aba: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140bf9ac9: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140bf9ad5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140bf9ae4: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140bf9afb: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140bf9b0a: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140bf9b19: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140bf9b28: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140bf9b4f: mov rax, r9
    rax = v2833;

    // 0x140bf9b62: mov r15, rax
    r15 = v3076;

    // 0x140bf9b8f: add rbx, r8
    rbx = v3078;

    // 0x140bf9bc9: sub rdi, r8
    rdi = v3206;

    // 0x140bf9bdc: add rbx, r8
    rbx = v3232;

    // 0x140bf9be7: add rbx, r9
    rbx = v3240;

    // 0x140bf9c2e: mov r11, r10
    r11 = v3375;

    // 0x140bf9c35: or rdi, r11
    rdi = v3385;

    // 0x140bf9c78: or r9, rdi
    r9 = v3487;

    // 0x140bf9c8c: sub rdi, r9
    rdi = v3510;

    // 0x140bf9cb5: sub rdi, r9
    rdi = v3553;

    // 0x140bf9cb8: sub rdi, r8
    rdi = v3560;

    // 0x140bf9cc8: add r8, r9
    r8 = v3494;

    // 0x140bf9ccf: add rax, r8
    rax = v3586;

    // 0x140bf9dde: mov r10, rdx
    r10 = v3072;

    // 0x140bf9de1: xor r10, r9
    r10 = v3910;

    // 0x140bf9de8: mov rcx, r10
    rcx = v3921;

    // 0x140bf9def: mov r8, r10
    r8 = v3921;

    // 0x140bf9e06: mov r15, rcx
    r15 = v3952;

    // 0x140bf9e1a: mov r9, rdx
    r9 = v3072;

    // 0x140bf9e1d: xor r9, rdi
    r9 = v3973;

    // 0x140bf9e24: mov rcx, r9
    rcx = v3984;

    // 0x140bf9e2b: mov r10, r9
    r10 = v3984;

    // 0x140bf9e32: shr r10, cl
    r10 = v3999;

    // 0x140bf9e56: mov r10, rdx
    r10 = v3072;

    // 0x140bf9e59: xor r10, rsi
    r10 = v4041;

    // 0x140bf9e60: mov rcx, r10
    rcx = v4052;

    // 0x140bf9e67: mov r9, r10
    r9 = v4052;

    // 0x140bf9e85: mov r11, rdx
    r11 = v3072;

    // 0x140bf9e88: xor r11, r10
    r11 = v4099;

    // 0x140bf9e8f: mov rcx, r11
    rcx = v4110;

    // 0x140bf9e96: mov r14, r11
    r14 = v4110;

    // 0x140bf9ec4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3195;

    // 0x140bf9ec8: mov r9, qword ptr [rbp - 0x30]
    r9 = v3657;

    // 0x140bf9ed4: mov r9, qword ptr [rbp - 0x28]
    r9 = v3695;

    // 0x140bf9ee0: mov r9, qword ptr [rbp - 0x20]
    r9 = v3733;

    // 0x140bf9eec: mov r9, qword ptr [rbp - 0x18]
    r9 = v3771;

    // 0x140bf9f03: mov rax, qword ptr [rbp - 0x40]
    rax = v3836;

    // 0x140bf9f0f: mov rax, qword ptr [rbp - 0x38]
    rax = v3874;

    // 0x140bf9f3a: xor rdx, r10
    rdx = v4325;

    // 0x140bf9f41: mov rcx, rdx
    rcx = v4334;

    // 0x140bf9f48: mov r11, rdx
    r11 = v4334;

    // 0x140bf9f6e: mov rsi, rdx
    rsi = v4398;

    // 0x140bf9f7b: mov r10, r13
    r10 = v3016;

    // 0x140bf9f7e: xor r10, r8
    r10 = v4402;

    // 0x140bf9f85: mov rcx, r10
    rcx = v4413;

    // 0x140bf9f8c: mov rdx, r10
    rdx = v4413;

    // 0x140bf9fb1: mov r10, r13
    r10 = v3016;

    // 0x140bf9fb4: xor r10, r9
    r10 = v4471;

    // 0x140bf9fbb: mov rcx, r10
    rcx = v4482;

    // 0x140bf9fc2: mov r8, r10
    r8 = v4482;

    // 0x140bf9fe0: mov r10, r13
    r10 = v3016;

    // 0x140bf9fe3: xor r10, r9
    r10 = v4529;

    // 0x140bf9fea: mov rcx, r10
    rcx = v4540;

    // 0x140bf9ff1: mov r11, r10
    r11 = v4540;

    // 0x140bfa008: mov r14, rax
    r14 = v4571;

    // 0x140bfa034: mov r15, qword ptr [rbp - 0x60]
    r15 = v3094;

    // 0x140bfa03b: mov rax, qword ptr [rbp - 0x10]
    rax = v2875;

    // 0x140bfa052: sub r8, rdi
    r8 = v4657;

    // 0x140bfa059: mov rcx, r14
    rcx = v4578;

    // 0x140bfa06d: mov r11, r13
    r11 = v3016;

    // 0x140bfa070: xor r11, r10
    r11 = v4682;

    // 0x140bfa077: mov rcx, r11
    rcx = v4693;

    // 0x140bfa07e: mov r14, r11
    r14 = v4693;

    // 0x140bfa092: mov r10, rax
    r10 = v4733;

    // 0x140bfa0b1: mov rsi, rax
    rsi = v4776;

    // 0x140bfa0be: xor r13, r9
    r13 = v4780;

    // 0x140bfa0c5: mov rcx, r13
    rcx = v4789;

    // 0x140bfa0cc: mov rax, r13
    rax = v4789;

    // 0x140bfa0f4: add r8, rdi
    r8 = v4629;

    // 0x140bfa0f7: mov rcx, rax
    rcx = v4849;

    // 0x140bfa0fa: sub rcx, r8
    rcx = v4875;

    // 0x140bfa10e: add r14, r8
    r14 = v4867;

    // 0x140bfa11b: mov r9, qword ptr [rbp - 0x70]
    r9 = v2951;

    // 0x140bfa11f: mov rdi, r9
    rdi = v4909;

    // 0x140bfa122: xor rdi, rsi
    rdi = t1;

    // 0x140bfa125: imul rdi, rsi
    rdi = t2;

    // 0x140bfa129: mov rcx, rdi
    rcx = v4920;

    // 0x140bfa12c: shr rcx, 0x3c
    rcx = t3;

    // 0x140bfa130: mov rdx, rdi
    rdx = v4920;

    // 0x140bfa133: shr rdx, 0x20
    rdx = t4;

    // 0x140bfa137: shr rdx, cl
    rdx = t5;

    // 0x140bfa144: mov r10, r9
    r10 = v4909;

    // 0x140bfa147: xor r10, r8
    r10 = t6;

    // 0x140bfa14a: imul r10, r8
    r10 = t7;

    // 0x140bfa14e: mov rcx, r10
    rcx = v4960;

    // 0x140bfa151: shr rcx, 0x3c
    rcx = t8;

    // 0x140bfa155: mov r11, r10
    r11 = v4960;

    // 0x140bfa158: shr r11, 0x20
    r11 = t9;

    // 0x140bfa15c: shr r11, cl
    r11 = t10;

    // 0x140bfa15f: xor rdx, rdi
    rdx = t11;

    // 0x140bfa162: imul rdx, rsi
    rdx = t12;

    // 0x140bfa166: xor r11, r10
    r11 = t13;

    // 0x140bfa169: imul r11, r8
    r11 = t14;

    // 0x140bfa16d: xor r11, rdx
    r11 = t15;

    // 0x140bfa17a: xor rsi, r11
    rsi = t16;

    // 0x140bfa187: mov r8, r9
    r8 = v4909;

    // 0x140bfa18a: xor r8, rdi
    r8 = t17;

    // 0x140bfa18d: imul r8, rdi
    r8 = t18;

    // 0x140bfa191: mov rcx, r8
    rcx = v5038;

    // 0x140bfa194: shr rcx, 0x3c
    rcx = t19;

    // 0x140bfa198: mov r10, r8
    r10 = v5038;

    // 0x140bfa19b: shr r10, 0x20
    r10 = t20;

    // 0x140bfa19f: shr r10, cl
    r10 = t21;

    // 0x140bfa1a2: xor r10, r8
    r10 = t22;

    // 0x140bfa1a5: imul r10, rdi
    r10 = t23;

    // 0x140bfa1a9: xor r10, rdx
    r10 = t24;

    // 0x140bfa1b6: xor rdi, r10
    rdi = t25;

    // 0x140bfa1c3: mov r10, r9
    r10 = v4909;

    // 0x140bfa1c6: mov r13, r9
    r13 = v4909;

    // 0x140bfa1c9: xor r10, r8
    r10 = t26;

    // 0x140bfa1cc: imul r10, r8
    r10 = t27;

    // 0x140bfa1d0: mov rcx, r10
    rcx = v5107;

    // 0x140bfa1d3: shr rcx, 0x3c
    rcx = t28;

    // 0x140bfa1d7: mov r11, r10
    r11 = v5107;

    // 0x140bfa1da: shr r11, 0x20
    r11 = t29;

    // 0x140bfa1de: shr r11, cl
    r11 = t30;

    // 0x140bfa1e1: or rdi, rsi
    rdi = t31;

    // 0x140bfa1e4: xor r11, r10
    r11 = t32;

    // 0x140bfa1e7: imul r11, r8
    r11 = t33;

    // 0x140bfa1eb: xor r11, rdx
    r11 = t34;

    // 0x140bfa1f8: xor rcx, r11
    rcx = t35;

    // 0x140bfa1fb: mov rax, qword ptr [rbp - 0x48]
    rax = v3135;

    // 0x140bfa201: mov r9, r15
    r9 = v4633;

    // 0x140bfa211: sub r8, r14
    r8 = v5183;

    // 0x140bfa222: or rcx, rdi
    rcx = t36;

    // 0x140bfa225: sete sil
    rsi = t37;

    // 0x140bfa229: mov r10, rsi
    r10 = v5224;

    // 0x140bfa236: mov rdi, r13
    rdi = v5098;

    // 0x140bfa239: xor rdi, rsi
    rdi = t38;

    // 0x140bfa23c: imul rdi, rsi
    rdi = t39;

    // 0x140bfa240: mov rcx, rdi
    rcx = v5239;

    // 0x140bfa243: shr rcx, 0x3c
    rcx = t40;

    // 0x140bfa247: mov r15, rdi
    r15 = v5239;

    // 0x140bfa24a: shr r15, 0x20
    r15 = t41;

    // 0x140bfa24e: shr r15, cl
    r15 = t42;

    // 0x140bfa25b: mov r11, qword ptr [rbp - 0x58]
    r11 = v3598;

    // 0x140bfa266: mov rbx, r10
    rbx = v5283;

    // 0x140bfa26d: xor r15, rdi
    r15 = t43;

    // 0x140bfa270: imul r15, rsi
    r15 = t44;

    // 0x140bfa274: xor r15, rdx
    r15 = t45;

    // 0x140bfa27f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4179;

    // 0x140bfa28e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4196;

    // 0x140bfa29a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4213;

    // 0x140bfa2ad: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4230;

    // 0x140bfa2b5: mov rax, r15
    rax = v5314;

    // 0x140bfa2b8: sub rax, r14
    rax = v5394;

    // 0x140bfa2bb: sub rax, r8
    rax = v5396;

    // 0x140bfa2c8: mov r10, r12
    r10 = v5392;

    // 0x140bfa2cb: xor r10, rdx
    r10 = v5412;

    // 0x140bfa2d2: mov rcx, r10
    rcx = v5423;

    // 0x140bfa2d9: mov r11, r10
    r11 = v5423;

    // 0x140bfa2ed: add r15, rax
    r15 = t46;

    // 0x140bfa2f7: mov rax, r12
    rax = v5392;

    // 0x140bfa304: xor rax, rsi
    rax = v5475;

    // 0x140bfa30b: mov rcx, rax
    rcx = v5484;

    // 0x140bfa312: mov rdx, rax
    rdx = v5484;

    // 0x140bfa33d: mov rdx, r12
    rdx = v5392;

    // 0x140bfa340: xor rdx, rax
    rdx = v5540;

    // 0x140bfa347: mov rcx, rdx
    rcx = v5551;

    // 0x140bfa34e: mov r10, rdx
    r10 = v5551;

    // 0x140bfa376: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3195;

    // 0x140bfa381: add rbx, r14
    rbx = v4899;

    // 0x140bfa38e: sub rdx, rbx
    rdx = v5632;

    // 0x140bfa3a9: mov r9, r12
    r9 = v5392;

    // 0x140bfa3ac: xor r9, r13
    r9 = v5657;

    // 0x140bfa3b3: mov rcx, r9
    rcx = v5668;

    // 0x140bfa3ba: mov rdi, r9
    rdi = v5668;

    // 0x140bfa3eb: mov rsi, rcx
    rsi = v5738;

    // 0x140bfa3f8: mov rdi, r12
    rdi = v5392;

    // 0x140bfa3fb: xor rdi, rax
    rdi = v5747;

    // 0x140bfa402: mov rcx, rdi
    rcx = v5758;

    // 0x140bfa409: mov r9, rdi
    r9 = v5758;

    // 0x140bfa41d: mov rax, r9
    rax = v5798;

    // 0x140bfa420: sub rax, r14
    rax = v5805;

    // 0x140bfa423: sub rax, r8
    rax = v5807;

    // 0x140bfa426: sub rax, r15
    rax = v5815;

    // 0x140bfa429: sub rax, rdx
    rax = v5823;

    // 0x140bfa439: add rbx, qword ptr [rbp - 0x80]
    rbx = v2792;

    // 0x140bfa43d: add rbx, rdx
    rbx = v5849;

    // 0x140bfa448: add rbx, rcx
    rbx = v5857;

    // 0x140bfa455: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3094;

    // 0x140bfa45c: mov rax, qword ptr [rbp - 0xe8]
    rax = v2805;

    // 0x140bfa463: sub rax, r11
    rax = t47;

    // 0x140bfa470: add r8, rax
    r8 = t48;

    // 0x140bfa473: mov rax, qword ptr [rbp - 0x90]
    rax = v4758;

    // 0x140bfa483: mov r13, rcx
    r13 = v5890;

    // 0x140bfa488: or r10, rsi
    r10 = v5745;

    // 0x140bfa48f: mov r15, qword ptr [rbp - 0x10]
    r15 = v5193;

    // 0x140bfa493: or r15, qword ptr [rbp - 0x48]
    r15 = v5283;

    // 0x140bfa497: or r15, r10
    r15 = v5934;

    // 0x140bfa4a8: mov rax, qword ptr [rbp - 0xb8]
    rax = v4245;

    // 0x140bfa4b7: mov rax, qword ptr [rbp - 0x40]
    rax = v4262;

    // 0x140bfa4bf: mov rax, qword ptr [rbp - 0x38]
    rax = v4279;

    // 0x140bfa4c7: mov rax, qword ptr [rbp - 0xc0]
    rax = v4294;

    // 0x140bfa4f1: or rdx, r15
    rdx = v6039;

    // 0x140bfa4f4: imul r8, rdx
    r8 = v5911;

    // 0x140bfa4f8: mov rdi, rdx
    rdi = v6041;

    // 0x140bfa4ff: add rax, r8
    rax = t49;

    // 0x140bfa51a: mov r11, qword ptr [rbp - 0x88]
    r11 = v2673;

    // 0x140bfa535: mov rbx, qword ptr [rbp - 0x108]
    rbx = v2818;

    // 0x140bfa53c: sub rbx, rax
    rbx = t50;

    // 0x140bfa549: add rdx, rbx
    rdx = t51;

    // 0x140bfa559: imul rdx, rdi
    rdx = v6147;

    // 0x140bfa55d: add rbx, rdx
    rbx = t52;

    // 0x140bfa564: mov rax, qword ptr [rbp - 0xf0]
    rax = v2907;

    // 0x140bfa56e: mov r8, qword ptr [rbp - 0x50]
    r8 = v5934;

    // 0x140bfa576: add rcx, rax
    rcx = v6188;

    // 0x140bfa57d: mov rax, qword ptr [rbp - 0x70]
    rax = v2951;

    // 0x140bfa581: sub rsi, rax
    rsi = t53;

    // 0x140bfa588: add rsi, rax
    rsi = v6223;

    // 0x140bfa58f: mov rax, qword ptr [rbp - 0xf8]
    rax = v2964;

    // 0x140bfa596: sub r12, rax
    r12 = t54;

    // 0x140bfa59d: add r12, rax
    r12 = v6256;

    // 0x140bfa5b1: mov rax, qword ptr [rbp - 0x100]
    rax = v2990;

    // 0x140bfa5bc: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3494;

    // 0x140bfa5c3: sub rax, rbx
    rax = v6291;

    // 0x140bfa5c6: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4442;

    // 0x140bfa5e2: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4639;

    // 0x140bfa5f7: lea r13, [r14 + rdx]
    r13 = v6329;

    // 0x140bfa5fb: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4820;

    // 0x140bfa606: or rsi, r12
    rsi = v6323;

    // 0x140bfa609: sub rcx, rbx
    rcx = v6293;

    // 0x140bfa60c: sub rcx, rdi
    rcx = v6346;

    // 0x140bfa617: sub rax, rdi
    rax = v6299;

    // 0x140bfa61a: add rsi, rcx
    rsi = v6362;

    // 0x140bfa61d: sub rax, rcx
    rax = v6368;

    // 0x140bfa624: add rax, rsi
    rax = v6376;

    // 0x140bfa62e: mov rax, qword ptr [rbp - 0x110]
    rax = v3003;

    // 0x140bfa635: sub r10, rax
    r10 = t55;

    // 0x140bfa63c: add r10, rax
    r10 = v6415;

    // 0x140bfa646: mov rax, qword ptr [rbp - 0x118]
    rax = v3018;

    // 0x140bfa64d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5351;

    // 0x140bfa651: sub rcx, rax
    rcx = t56;

    // 0x140bfa658: add rcx, rax
    rcx = v6448;

    // 0x140bfa662: mov rax, qword ptr [rbp - 0x120]
    rax = v3031;

    // 0x140bfa669: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5336;

    // 0x140bfa670: sub rcx, rax
    rcx = t57;

    // 0x140bfa677: add rcx, rax
    rcx = v6483;

    // 0x140bfa681: mov rax, qword ptr [rbp - 0x128]
    rax = v3044;

    // 0x140bfa688: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5366;

    // 0x140bfa68c: sub rcx, rax
    rcx = t58;

    // 0x140bfa693: mov r15, r8
    r15 = v6198;

    // 0x140bfa696: add rcx, rax
    rcx = v6518;

    // 0x140bfa6a0: mov rbx, r11
    rbx = v6102;

    // 0x140bfa6ad: mov r8, qword ptr [rbp - 0x60]
    r8 = v3094;

    // 0x140bfa6b4: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3057;

    // 0x140bfa6bb: sub rsi, rax
    rsi = t59;

    // 0x140bfa6c8: add rcx, rsi
    rcx = t60;

    // 0x140bfa6cb: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6580;

    // 0x140bfa6dd: add rsi, rcx
    rsi = t61;

    // 0x140bfa6f1: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4849;

    // 0x140bfa6fb: mov r10, qword ptr [rbp - 0x10]
    r10 = v5193;

    // 0x140bfa703: add rax, rcx
    rax = v6623;

    // 0x140bfa706: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5314;

    // 0x140bfa70a: sub rsi, rax
    rsi = t62;

    // 0x140bfa717: add rcx, rsi
    rcx = t63;

    // 0x140bfa71a: mov r11, qword ptr [rbp - 0x48]
    r11 = v5283;

    // 0x140bfa722: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2792;

    // 0x140bfa726: lea rsi, [rcx + rdi]
    rsi = v6673;

    // 0x140bfa72d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6000;

    // 0x140bfa744: add rax, rcx
    rax = v6705;

    // 0x140bfa758: add rcx, rsi
    rcx = v6723;

    // 0x140bfa795: mov r9, qword ptr [rbp - 0x78]
    r9 = v2977;

    // 0x140bfa7a9: add rcx, rax
    rcx = v6810;

    // 0x140bfa7c1: mov rsi, r14
    rsi = v6325;

    // 0x140bfa7c4: sub rsi, r13
    rsi = v6843;

    // 0x140bfa7d1: add rcx, rsi
    rcx = v6853;

    // 0x140bfa7d8: sub rsi, rcx
    rsi = v6845;

    // 0x140bfa7e5: add rdx, rsi
    rdx = v6875;

    // 0x140bfa7ec: sub rsi, rdx
    rsi = v6867;

    // 0x140bfa7ef: mov rdi, rsi
    rdi = v6889;

    // 0x140bfa7fc: add rsi, rdi
    rsi = v6899;

    // 0x140bfa803: add rax, r9
    rax = v6798;

    // 0x140bfa806: add rax, r13
    rax = v6913;

    // 0x140bfa809: add rax, rcx
    rax = v6921;

    // 0x140bfa80c: add rax, rdx
    rax = v6929;

    // 0x140bfa80f: add rax, rsi
    rax = v6937;

    // 0x140bfa823: mov r12, rbx
    r12 = v6555;

    // 0x140bfa82d: pop rbp
    rbp = v2057;

    // 0x14047bfe0: mov rsp, r12
    rsp = v6971;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6065;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6169;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6204;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6237;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6270;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6396;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6429;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6464;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6499;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6536;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6602;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047bff0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t64;
    *(uint8_t*)0x7fff001fee4e = t65;
    *(uint8_t*)0x7fff001fee4d = t66;
    *(uint8_t*)0x7fff001fee4c = t67;
    *(uint8_t*)0x7fff001fee4b = t68;
    *(uint8_t*)0x7fff001fee4a = t69;
    *(uint8_t*)0x7fff001fee49 = t70;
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
    *(uint8_t*)0x7fff001fee77 = t71;
    *(uint8_t*)0x7fff001fee76 = t72;
    *(uint8_t*)0x7fff001fee75 = t73;
    *(uint8_t*)0x7fff001fee74 = t74;
    *(uint8_t*)0x7fff001fee73 = t75;
    *(uint8_t*)0x7fff001fee72 = t76;
    *(uint8_t*)0x7fff001fee71 = t77;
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
    *(uint8_t*)0x7fff001fee97 = t78;
    *(uint8_t*)0x7fff001fee96 = t79;
    *(uint8_t*)0x7fff001fee95 = t80;
    *(uint8_t*)0x7fff001fee94 = t81;
    *(uint8_t*)0x7fff001fee93 = t82;
    *(uint8_t*)0x7fff001fee92 = t83;
    *(uint8_t*)0x7fff001fee91 = t84;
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
    *(uint8_t*)0x7fff001feecf = t85;
    *(uint8_t*)0x7fff001feece = t86;
    *(uint8_t*)0x7fff001feecd = t87;
    *(uint8_t*)0x7fff001feecc = t88;
    *(uint8_t*)0x7fff001feecb = t89;
    *(uint8_t*)0x7fff001feeca = t90;
    *(uint8_t*)0x7fff001feec9 = t91;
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
    *(uint8_t*)0x7fff001fee27 = t92;
    *(uint8_t*)0x7fff001fee26 = t93;
    *(uint8_t*)0x7fff001fee25 = t94;
    *(uint8_t*)0x7fff001fee24 = t95;
    *(uint8_t*)0x7fff001fee23 = t96;
    *(uint8_t*)0x7fff001fee22 = t97;
    *(uint8_t*)0x7fff001fee21 = t98;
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
    *(uint8_t*)0x7fff001fef2f = t99;
    *(uint8_t*)0x7fff001fef2e = t100;
    *(uint8_t*)0x7fff001fef2d = t101;
    *(uint8_t*)0x7fff001fef2c = t102;
    *(uint8_t*)0x7fff001fef2b = t103;
    *(uint8_t*)0x7fff001fef2a = t104;
    *(uint8_t*)0x7fff001fef29 = t105;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t106;
    *(uint8_t*)0x7fff001fef3e = t107;
    *(uint8_t*)0x7fff001fef3d = t108;
    *(uint8_t*)0x7fff001fef3c = t109;
    *(uint8_t*)0x7fff001fef3b = t110;
    *(uint8_t*)0x7fff001fef3a = t111;
    *(uint8_t*)0x7fff001fef39 = t112;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t113;
    *(uint8_t*)0x7fff001fef46 = t114;
    *(uint8_t*)0x7fff001fef45 = t115;
    *(uint8_t*)0x7fff001fef44 = t116;
    *(uint8_t*)0x7fff001fef43 = t117;
    *(uint8_t*)0x7fff001fef42 = t118;
    *(uint8_t*)0x7fff001fef41 = t119;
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
    *(uint8_t*)0x7fff001fef67 = t120;
    *(uint8_t*)0x7fff001fef66 = t121;
    *(uint8_t*)0x7fff001fef65 = t122;
    *(uint8_t*)0x7fff001fef64 = t123;
    *(uint8_t*)0x7fff001fef63 = t124;
    *(uint8_t*)0x7fff001fef62 = t125;
    *(uint8_t*)0x7fff001fef61 = t126;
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
    *(uint8_t*)0x7fff001fef97 = t127;
    *(uint8_t*)0x7fff001fef96 = t128;
    *(uint8_t*)0x7fff001fef95 = t129;
    *(uint8_t*)0x7fff001fef94 = t130;
    *(uint8_t*)0x7fff001fef93 = t131;
    *(uint8_t*)0x7fff001fef92 = t132;
    *(uint8_t*)0x7fff001fef91 = t133;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t134;
    *(uint8_t*)0x7fff001fef9e = t135;
    *(uint8_t*)0x7fff001fef9d = t136;
    *(uint8_t*)0x7fff001fef9c = t137;
    *(uint8_t*)0x7fff001fef9b = t138;
    *(uint8_t*)0x7fff001fef9a = t139;
    *(uint8_t*)0x7fff001fef99 = t140;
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
    *(uint8_t*)0x7fff001fefb7 = t141;
    *(uint8_t*)0x7fff001fefb6 = t142;
    *(uint8_t*)0x7fff001fefb5 = t143;
    *(uint8_t*)0x7fff001fefb4 = t144;
    *(uint8_t*)0x7fff001fefb3 = t145;
    *(uint8_t*)0x7fff001fefb2 = t146;
    *(uint8_t*)0x7fff001fefb1 = t147;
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

    // 0x14049c4db: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140185435: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140185446: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bf9a11: push rbp
    *(uint8_t*)0x7fff001fee37 = t120;
    *(uint8_t*)0x7fff001fee36 = t121;
    *(uint8_t*)0x7fff001fee35 = t122;
    *(uint8_t*)0x7fff001fee34 = t123;
    *(uint8_t*)0x7fff001fee33 = t124;
    *(uint8_t*)0x7fff001fee32 = t125;
    *(uint8_t*)0x7fff001fee31 = t126;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bf9a20: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xda;
    *(uint8_t*)0x7fff001fedb6 = 0xe8;
    *(uint8_t*)0x7fff001fedb5 = 0xf3;
    *(uint8_t*)0x7fff001fedb4 = 0xaa;
    *(uint8_t*)0x7fff001fedb3 = 0xe4;
    *(uint8_t*)0x7fff001fedb2 = 0x1e;
    *(uint8_t*)0x7fff001fedb1 = 0x5;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x140bf9a29: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t148;
    *(uint8_t*)0x7fff001fed4e = t149;
    *(uint8_t*)0x7fff001fed4d = t150;
    *(uint8_t*)0x7fff001fed4c = t151;
    *(uint8_t*)0x7fff001fed4b = t152;
    *(uint8_t*)0x7fff001fed4a = t153;
    *(uint8_t*)0x7fff001fed49 = t154;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x140bf9a35: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t155;
    *(uint8_t*)0x7fff001fed2e = t156;
    *(uint8_t*)0x7fff001fed2d = t157;
    *(uint8_t*)0x7fff001fed2c = t158;
    *(uint8_t*)0x7fff001fed2b = t159;
    *(uint8_t*)0x7fff001fed2a = t160;
    *(uint8_t*)0x7fff001fed29 = t161;
    *(uint64_t*)0x7fff001fed28 = v2818;

    // 0x140bf9a63: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe0c2dc2636ef1387;

    // 0x140bf9a66: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140bf9a76: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xe0c2dc2636ef1388;

    // 0x140bf9a9c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v2907;

    // 0x140bf9aa7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2875;

    // 0x140bf9ab6: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t162;
    *(uint8_t*)0x7fff001fedc6 = t163;
    *(uint8_t*)0x7fff001fedc5 = t164;
    *(uint8_t*)0x7fff001fedc4 = t165;
    *(uint8_t*)0x7fff001fedc3 = t166;
    *(uint8_t*)0x7fff001fedc2 = t167;
    *(uint8_t*)0x7fff001fedc1 = t168;
    *(uint64_t*)0x7fff001fedc0 = v2951;

    // 0x140bf9ac2: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t169;
    *(uint8_t*)0x7fff001fed3e = t170;
    *(uint8_t*)0x7fff001fed3d = t171;
    *(uint8_t*)0x7fff001fed3c = t172;
    *(uint8_t*)0x7fff001fed3b = t173;
    *(uint8_t*)0x7fff001fed3a = t174;
    *(uint8_t*)0x7fff001fed39 = t175;
    *(uint64_t*)0x7fff001fed38 = v2964;

    // 0x140bf9ad1: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2977;

    // 0x140bf9add: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2990;

    // 0x140bf9aec: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t176;
    *(uint8_t*)0x7fff001fed26 = t177;
    *(uint8_t*)0x7fff001fed25 = t178;
    *(uint8_t*)0x7fff001fed24 = t179;
    *(uint8_t*)0x7fff001fed23 = t180;
    *(uint8_t*)0x7fff001fed22 = t181;
    *(uint8_t*)0x7fff001fed21 = t182;
    *(uint64_t*)0x7fff001fed20 = v3003;

    // 0x140bf9b03: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t183;
    *(uint8_t*)0x7fff001fed1e = t184;
    *(uint8_t*)0x7fff001fed1d = t185;
    *(uint8_t*)0x7fff001fed1c = t186;
    *(uint8_t*)0x7fff001fed1b = t187;
    *(uint8_t*)0x7fff001fed1a = t188;
    *(uint8_t*)0x7fff001fed19 = t189;
    *(uint64_t*)0x7fff001fed18 = v3018;

    // 0x140bf9b12: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t190;
    *(uint8_t*)0x7fff001fed16 = t191;
    *(uint8_t*)0x7fff001fed15 = t192;
    *(uint8_t*)0x7fff001fed14 = t193;
    *(uint8_t*)0x7fff001fed13 = t194;
    *(uint8_t*)0x7fff001fed12 = t195;
    *(uint8_t*)0x7fff001fed11 = t196;
    *(uint64_t*)0x7fff001fed10 = v3031;

    // 0x140bf9b21: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t197;
    *(uint8_t*)0x7fff001fed0e = t198;
    *(uint8_t*)0x7fff001fed0d = t199;
    *(uint8_t*)0x7fff001fed0c = t200;
    *(uint8_t*)0x7fff001fed0b = t201;
    *(uint8_t*)0x7fff001fed0a = t202;
    *(uint8_t*)0x7fff001fed09 = t203;
    *(uint64_t*)0x7fff001fed08 = v3044;

    // 0x140bf9b30: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t204;
    *(uint8_t*)0x7fff001fed06 = t205;
    *(uint8_t*)0x7fff001fed05 = t206;
    *(uint8_t*)0x7fff001fed04 = t207;
    *(uint8_t*)0x7fff001fed03 = t208;
    *(uint8_t*)0x7fff001fed02 = t209;
    *(uint8_t*)0x7fff001fed01 = t210;
    *(uint64_t*)0x7fff001fed00 = v3057;

    // 0x140bf9b85: cmp r15, r9
    *(bytes<0>*)<sym> = 0xadf0b68e9efddeb0;

    // 0x140bf9b8b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3135;

    // 0x140bf9bb2: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x6831b6fafb7a455e;

    // 0x140bf9be3: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3195;

    // 0x140bf9c17: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x140bf9c21: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x140bf9c42: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf9c59: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf9c8f: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3494;

    // 0x140bf9cd2: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3598;

    // 0x140bf9ce0: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x41;
    *(uint8_t*)0x7fff001fedd6 = 0x39;
    *(uint8_t*)0x7fff001fedd5 = 0xa1;
    *(uint8_t*)0x7fff001fedd4 = 0x29;
    *(uint8_t*)0x7fff001fedd3 = 0x86;
    *(uint8_t*)0x7fff001fedd2 = 0xda;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v3094;

    // 0x140bf9cfe: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3657;

    // 0x140bf9d1f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3695;

    // 0x140bf9d40: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3733;

    // 0x140bf9d61: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3771;

    // 0x140bf9d9f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3836;

    // 0x140bf9dc0: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3874;

    // 0x140bf9ed0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4179;

    // 0x140bf9edc: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4196;

    // 0x140bf9ee8: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4213;

    // 0x140bf9ef4: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4230;

    // 0x140bf9efc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4245;

    // 0x140bf9f0b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4262;

    // 0x140bf9f17: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4279;

    // 0x140bf9f1f: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4294;

    // 0x140bf9f68: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2b8a0f7edddfa979;

    // 0x140bf9f99: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4442;

    // 0x140bfa00b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x8f;
    *(uint8_t*)0x7fff001fed96 = 0xaa;
    *(uint8_t*)0x7fff001fed95 = 0x88;
    *(uint8_t*)0x7fff001fed94 = 0x99;
    *(uint8_t*)0x7fff001fed93 = 0xe2;
    *(uint8_t*)0x7fff001fed92 = 0x7f;
    *(uint8_t*)0x7fff001fed91 = 0x3e;
    *(uint64_t*)0x7fff001fed90 = v4571;

    // 0x140bfa029: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xf4;
    *(uint8_t*)0x7fff001fed9e = 0x46;
    *(uint8_t*)0x7fff001fed9d = 0x7e;
    *(uint8_t*)0x7fff001fed9c = 0xa7;
    *(uint8_t*)0x7fff001fed9b = 0x9f;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0xf1;
    *(uint64_t*)0x7fff001fed98 = v4611;

    // 0x140bfa041: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4639;

    // 0x140bfa0a7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x60;
    *(uint8_t*)0x7fff001feda6 = 0x77;
    *(uint8_t*)0x7fff001feda5 = 0xa5;
    *(uint8_t*)0x7fff001feda4 = 0xd0;
    *(uint8_t*)0x7fff001feda3 = 0xc;
    *(uint8_t*)0x7fff001feda2 = 0x34;
    *(uint8_t*)0x7fff001feda1 = 0xc1;
    *(uint64_t*)0x7fff001feda0 = v4758;

    // 0x140bfa0dc: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4820;

    // 0x140bfa0ed: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xc;
    *(uint8_t*)0x7fff001fed66 = 0xc5;
    *(uint8_t*)0x7fff001fed65 = 0xd1;
    *(uint8_t*)0x7fff001fed64 = 0x87;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xd4;
    *(uint8_t*)0x7fff001fed61 = 0x36;
    *(uint64_t*)0x7fff001fed60 = v4849;

    // 0x140bfa218: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5193;

    // 0x140bfa25f: mov qword ptr [rcx + rbx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5270;

    // 0x140bfa269: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5283;

    // 0x140bfa277: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t211;
    *(uint8_t*)0x7fff001fedde = t212;
    *(uint8_t*)0x7fff001feddd = t213;
    *(uint8_t*)0x7fff001feddc = t214;
    *(uint8_t*)0x7fff001feddb = t215;
    *(uint8_t*)0x7fff001fedda = t216;
    *(uint8_t*)0x7fff001fedd9 = t217;
    *(uint64_t*)0x7fff001fedd8 = v5314;

    // 0x140bfa287: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5336;

    // 0x140bfa296: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5351;

    // 0x140bfa2a2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5366;

    // 0x140bfa2a6: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x140bfa3db: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x91e4199f03d878d7;

    // 0x140bfa440: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5745;

    // 0x140bfa48b: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5934;

    // 0x140bfa4d2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6000;

    // 0x140bfa4fb: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6041;

    // 0x140bfa516: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x33;
    *(uint8_t*)0x7fff001fedf6 = 0xa1;
    *(uint8_t*)0x7fff001fedf5 = 0xfe;
    *(uint8_t*)0x7fff001fedf4 = 0x6b;
    *(uint8_t*)0x7fff001fedf3 = 0xc4;
    *(uint8_t*)0x7fff001fedf2 = 0x44;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6083;

    // 0x140bfa521: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = 0x33;
    *(uint8_t*)0x7fff001fee46 = 0xa1;
    *(uint8_t*)0x7fff001fee45 = 0xfe;
    *(uint8_t*)0x7fff001fee44 = 0x6b;
    *(uint8_t*)0x7fff001fee43 = 0xc4;
    *(uint8_t*)0x7fff001fee42 = 0x44;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v6083;

    // 0x140bfa524: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
    *(uint64_t*)0x7fff001fee48 = v6065;

    // 0x140bfa560: mov qword ptr [r11 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t225;
    *(uint8_t*)0x7fff001fee76 = t226;
    *(uint8_t*)0x7fff001fee75 = t227;
    *(uint8_t*)0x7fff001fee74 = t228;
    *(uint8_t*)0x7fff001fee73 = t229;
    *(uint8_t*)0x7fff001fee72 = t230;
    *(uint8_t*)0x7fff001fee71 = t231;
    *(uint64_t*)0x7fff001fee70 = v6169;

    // 0x140bfa579: mov qword ptr [r11 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6204;

    // 0x140bfa58b: mov qword ptr [r11 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t232;
    *(uint8_t*)0x7fff001fee96 = t233;
    *(uint8_t*)0x7fff001fee95 = t234;
    *(uint8_t*)0x7fff001fee94 = t235;
    *(uint8_t*)0x7fff001fee93 = t236;
    *(uint8_t*)0x7fff001fee92 = t237;
    *(uint8_t*)0x7fff001fee91 = t238;
    *(uint64_t*)0x7fff001fee90 = v6237;

    // 0x140bfa5a0: mov qword ptr [r11 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t239;
    *(uint8_t*)0x7fff001feece = t240;
    *(uint8_t*)0x7fff001feecd = t241;
    *(uint8_t*)0x7fff001feecc = t242;
    *(uint8_t*)0x7fff001feecb = t243;
    *(uint8_t*)0x7fff001feeca = t244;
    *(uint8_t*)0x7fff001feec9 = t245;
    *(uint64_t*)0x7fff001feec8 = v6270;

    // 0x140bfa627: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6396;

    // 0x140bfa63f: mov qword ptr [r11 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t246;
    *(uint8_t*)0x7fff001fef3e = t247;
    *(uint8_t*)0x7fff001fef3d = t248;
    *(uint8_t*)0x7fff001fef3c = t249;
    *(uint8_t*)0x7fff001fef3b = t250;
    *(uint8_t*)0x7fff001fef3a = t251;
    *(uint8_t*)0x7fff001fef39 = t252;
    *(uint64_t*)0x7fff001fef38 = v6429;

    // 0x140bfa65b: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
    *(uint64_t*)0x7fff001fef60 = v6464;

    // 0x140bfa67a: mov qword ptr [r11 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t260;
    *(uint8_t*)0x7fff001fef96 = t261;
    *(uint8_t*)0x7fff001fef95 = t262;
    *(uint8_t*)0x7fff001fef94 = t263;
    *(uint8_t*)0x7fff001fef93 = t264;
    *(uint8_t*)0x7fff001fef92 = t265;
    *(uint8_t*)0x7fff001fef91 = t266;
    *(uint64_t*)0x7fff001fef90 = v6499;

    // 0x140bfa699: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t267;
    *(uint8_t*)0x7fff001fef9e = t268;
    *(uint8_t*)0x7fff001fef9d = t269;
    *(uint8_t*)0x7fff001fef9c = t270;
    *(uint8_t*)0x7fff001fef9b = t271;
    *(uint8_t*)0x7fff001fef9a = t272;
    *(uint8_t*)0x7fff001fef99 = t273;
    *(uint64_t*)0x7fff001fef98 = v6536;

    // 0x140bfa6e0: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t274;
    *(uint8_t*)0x7fff001fefb6 = t275;
    *(uint8_t*)0x7fff001fefb5 = t276;
    *(uint8_t*)0x7fff001fefb4 = t277;
    *(uint8_t*)0x7fff001fefb3 = t278;
    *(uint8_t*)0x7fff001fefb2 = t279;
    *(uint8_t*)0x7fff001fefb1 = t280;
    *(uint64_t*)0x7fff001fefb0 = v6602;

    // 0x140bfa75b: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0xdc;
    *(uint8_t*)0x7fff001fefdd = 0xc4;
    *(uint8_t*)0x7fff001fefdc = 0x61;
    *(uint8_t*)0x7fff001fefdb = 0xd1;
    *(uint8_t*)0x7fff001fefda = 0x33;
    *(uint8_t*)0x7fff001fefd9 = 0xef;
    *(uint64_t*)0x7fff001fefd8 = v6735;

    // 0x140bfa77c: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xa8;
    *(uint8_t*)0x7fff001fefe6 = 0xa3;
    *(uint8_t*)0x7fff001fefe5 = 0xa0;
    *(uint8_t*)0x7fff001fefe4 = 0x9;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x51;
    *(uint8_t*)0x7fff001fefe1 = 0x4c;
    *(uint64_t*)0x7fff001fefe0 = v6765;

    // 0x140bfa7ac: mov qword ptr [rbx + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3f;
    *(uint8_t*)0x7fff001fefe9 = 0x28;
    *(uint64_t*)0x7fff001fefe8 = v6818;

    // 0x14047bfe3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x14047bfe8;

    // 0x14047bff0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x14047bff4;

    // 0x182e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

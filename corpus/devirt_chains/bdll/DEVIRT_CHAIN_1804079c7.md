# Devirtualized pseudocode — chain bdll_1804079c7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804079c7` |
| seed | `0xb1fe361e3dddf3e9` |
| insns_emulated | `884` |
| expected_insns | `792` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 785 |
| raw mem_writes | 1091 |
| stmts after lifting | 1876 |
| constant-only writes before fold | 1209 |
| constant-only writes after fold  | 1209 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 524 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0xedac7b30e2676464
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2794)
    t2 = (v3531 + v3391)
    t3 = (v3686 - v3475)
    t4 = (v4060 - v3529)
    t5 = (v4062 - v4078)
    t6 = (v4093 + v4085)
    t7 = (v4078 + v3529)
    t8 = (v5096 ^ v5092)
    t9 = (v5098 * v5092)
   t10 = (v5109 >> 0x3c)
   t11 = (v5118 >> 0x20)
   t12 = (v5120 >> (zext<64>(extract<7:0>(v5111)) & 0x3f))
   t13 = (v5127 ^ v5105)
   t14 = (v5144 * v5092)
   t15 = (v5157 ^ v5155)
   t16 = (v5159 * v5155)
   t17 = (v5170 >> 0x3c)
   t18 = (v5179 >> 0x20)
   t19 = (v5181 >> (zext<64>(extract<7:0>(v5172)) & 0x3f))
   t20 = (v5188 ^ v5166)
   t21 = (v5195 * v5155)
   t22 = (v5202 ^ v5151)
   t23 = (v5213 ^ v5206)
   t24 = (v5224 ^ v5222)
   t25 = (v5226 * v5222)
   t26 = (v5237 >> 0x3c)
   t27 = (v5246 >> 0x20)
   t28 = (v5248 >> (zext<64>(extract<7:0>(v5239)) & 0x3f))
   t29 = (v5255 ^ v5233)
   t30 = (v5262 * v5222)
   t31 = (v5269 ^ v5151)
   t32 = (v5282 ^ v5280)
   t33 = (v5284 * v5280)
   t34 = (v5295 >> 0x3c)
   t35 = (v5304 >> 0x20)
   t36 = (v5306 >> (zext<64>(extract<7:0>(v5297)) & 0x3f))
   t37 = (v5320 ^ v5273)
   t38 = (v5322 | v5215)
   t39 = (v5313 ^ v5291)
   t40 = (v5336 * v5280)
   t41 = (v5343 ^ v5151)
   t42 = (v5354 ^ v5347)
   t43 = (v5356 | v5329)
   t44 = concat(0x0, ((v5427 == 1) ? 0x1 : 0x0))
   t45 = (v5448 ^ v5446)
   t46 = (v5450 * v5446)
   t47 = (v5461 >> 0x3c)
   t48 = (v5470 >> 0x20)
   t49 = (v5472 >> (zext<64>(extract<7:0>(v5463)) & 0x3f))
   t50 = (v5479 ^ v5457)
   t51 = (v5493 * v5446)
   t52 = (v5500 ^ v5151)
   t53 = (v5543 + v5535)
   t54 = (v5635 - v3475)
   t55 = (v5645 + v5637)
   t56 = (v5667 - v5669)
   t57 = (v5633 - v2794)
   t58 = (v6026 - v5669)
   t59 = (v6028 + v6040)
   t60 = (v6067 - v6036)
   t61 = (v6227 - v6235)
   t62 = (v6255 + v6247)
   t63 = (v6279 - v6281)
   t64 = (v6018 - v6303)
   t65 = (v6305 + v6040)
   t66 = (v6350 - v6295)
   t67 = (v6364 - v6295)
   t68 = (v6918 * v6916)
   t69 = (v6924 >> 0x20)
   t70 = (v6933 >> 0x3c)
   t71 = (v6926 >> (zext<64>(extract<7:0>(v6935)) & 0x3f))
   t72 = (v6942 ^ v6920)
   t73 = (v6949 * v6916)
   t74 = (v6956 ^ v6914)
   t75 = (v6967 * v6960)
   t76 = (v6973 ^ v6969)
   t77 = (v6960 * v6990)
   t78 = (v6996 ^ v6992)
   t79 = (v7015 * v6912)
   t80 = extract<127:64>((zext<?>(v7015) * 0x9e6bad64))
   t81 = extract<63:0>(bvudiv(concat(v7018, v7017), 0x0))
   t82 = extract<63:0>(bvurem(concat(v7018, v7017), 0x0))
   t83 = extract<63:56>(v2059)
   t84 = extract<55:48>(v2059)
   t85 = extract<47:40>(v2059)
   t86 = extract<39:32>(v2059)
   t87 = extract<31:24>(v2059)
   t88 = extract<23:16>(v2059)
   t89 = extract<15:8>(v2059)
   t90 = extract<63:56>(v2050)
   t91 = extract<55:48>(v2050)
   t92 = extract<47:40>(v2050)
   t93 = extract<39:32>(v2050)
   t94 = extract<31:24>(v2050)
   t95 = extract<23:16>(v2050)
   t96 = extract<15:8>(v2050)
   t97 = extract<63:56>(v2056)
   t98 = extract<55:48>(v2056)
   t99 = extract<47:40>(v2056)
  t100 = extract<39:32>(v2056)
  t101 = extract<31:24>(v2056)
  t102 = extract<23:16>(v2056)
  t103 = extract<15:8>(v2056)
  t104 = extract<63:56>(v2048)
  t105 = extract<55:48>(v2048)
  t106 = extract<47:40>(v2048)
  t107 = extract<39:32>(v2048)
  t108 = extract<31:24>(v2048)
  t109 = extract<23:16>(v2048)
  t110 = extract<15:8>(v2048)
  t111 = extract<63:56>(v2049)
  t112 = extract<55:48>(v2049)
  t113 = extract<47:40>(v2049)
  t114 = extract<39:32>(v2049)
  t115 = extract<31:24>(v2049)
  t116 = extract<23:16>(v2049)
  t117 = extract<15:8>(v2049)
  t118 = extract<63:56>(v2055)
  t119 = extract<55:48>(v2055)
  t120 = extract<47:40>(v2055)
  t121 = extract<39:32>(v2055)
  t122 = extract<31:24>(v2055)
  t123 = extract<23:16>(v2055)
  t124 = extract<15:8>(v2055)
  t125 = extract<63:56>(v2054)
  t126 = extract<55:48>(v2054)
  t127 = extract<47:40>(v2054)
  t128 = extract<39:32>(v2054)
  t129 = extract<31:24>(v2054)
  t130 = extract<23:16>(v2054)
  t131 = extract<15:8>(v2054)
  t132 = extract<63:56>(v2051)
  t133 = extract<55:48>(v2051)
  t134 = extract<47:40>(v2051)
  t135 = extract<39:32>(v2051)
  t136 = extract<31:24>(v2051)
  t137 = extract<23:16>(v2051)
  t138 = extract<15:8>(v2051)
  t139 = extract<63:56>(v2247)
  t140 = extract<55:48>(v2247)
  t141 = extract<47:40>(v2247)
  t142 = extract<39:32>(v2247)
  t143 = extract<31:24>(v2247)
  t144 = extract<23:16>(v2247)
  t145 = extract<15:8>(v2247)
  t146 = extract<63:56>(v2058)
  t147 = extract<55:48>(v2058)
  t148 = extract<47:40>(v2058)
  t149 = extract<39:32>(v2058)
  t150 = extract<31:24>(v2058)
  t151 = extract<23:16>(v2058)
  t152 = extract<15:8>(v2058)
  t153 = extract<63:56>(v2053)
  t154 = extract<55:48>(v2053)
  t155 = extract<47:40>(v2053)
  t156 = extract<39:32>(v2053)
  t157 = extract<31:24>(v2053)
  t158 = extract<23:16>(v2053)
  t159 = extract<15:8>(v2053)
  t160 = extract<63:56>(v2057)
  t161 = extract<55:48>(v2057)
  t162 = extract<47:40>(v2057)
  t163 = extract<39:32>(v2057)
  t164 = extract<31:24>(v2057)
  t165 = extract<23:16>(v2057)
  t166 = extract<15:8>(v2057)
  t167 = extract<63:56>(v2794)
  t168 = extract<55:48>(v2794)
  t169 = extract<47:40>(v2794)
  t170 = extract<39:32>(v2794)
  t171 = extract<31:24>(v2794)
  t172 = extract<23:16>(v2794)
  t173 = extract<15:8>(v2794)
  t174 = extract<63:56>(v3434)
  t175 = extract<55:48>(v3434)
  t176 = extract<47:40>(v3434)
  t177 = extract<39:32>(v3434)
  t178 = extract<31:24>(v3434)
  t179 = extract<23:16>(v3434)
  t180 = extract<15:8>(v3434)
  t181 = extract<63:56>(v3447)
  t182 = extract<55:48>(v3447)
  t183 = extract<47:40>(v3447)
  t184 = extract<39:32>(v3447)
  t185 = extract<31:24>(v3447)
  t186 = extract<23:16>(v3447)
  t187 = extract<15:8>(v3447)
  t188 = extract<63:56>(v3462)
  t189 = extract<55:48>(v3462)
  t190 = extract<47:40>(v3462)
  t191 = extract<39:32>(v3462)
  t192 = extract<31:24>(v3462)
  t193 = extract<23:16>(v3462)
  t194 = extract<15:8>(v3462)
  t195 = extract<63:56>(v3477)
  t196 = extract<55:48>(v3477)
  t197 = extract<47:40>(v3477)
  t198 = extract<39:32>(v3477)
  t199 = extract<31:24>(v3477)
  t200 = extract<23:16>(v3477)
  t201 = extract<15:8>(v3477)
  t202 = extract<63:56>(v3490)
  t203 = extract<55:48>(v3490)
  t204 = extract<47:40>(v3490)
  t205 = extract<39:32>(v3490)
  t206 = extract<31:24>(v3490)
  t207 = extract<23:16>(v3490)
  t208 = extract<15:8>(v3490)
  t209 = extract<63:56>(v3503)
  t210 = extract<55:48>(v3503)
  t211 = extract<47:40>(v3503)
  t212 = extract<39:32>(v3503)
  t213 = extract<31:24>(v3503)
  t214 = extract<23:16>(v3503)
  t215 = extract<15:8>(v3503)
  t216 = extract<63:56>(v3516)
  t217 = extract<55:48>(v3516)
  t218 = extract<47:40>(v3516)
  t219 = extract<39:32>(v3516)
  t220 = extract<31:24>(v3516)
  t221 = extract<23:16>(v3516)
  t222 = extract<15:8>(v3516)
  t223 = extract<63:56>(v3557)
  t224 = extract<55:48>(v3557)
  t225 = extract<47:40>(v3557)
  t226 = extract<39:32>(v3557)
  t227 = extract<31:24>(v3557)
  t228 = extract<23:16>(v3557)
  t229 = extract<15:8>(v3557)
  t230 = extract<63:56>(v3475)
  t231 = extract<55:48>(v3475)
  t232 = extract<47:40>(v3475)
  t233 = extract<39:32>(v3475)
  t234 = extract<31:24>(v3475)
  t235 = extract<23:16>(v3475)
  t236 = extract<15:8>(v3475)
  t237 = extract<63:56>(v6133)
  t238 = extract<55:48>(v6133)
  t239 = extract<47:40>(v6133)
  t240 = extract<39:32>(v6133)
  t241 = extract<31:24>(v6133)
  t242 = extract<23:16>(v6133)
  t243 = extract<15:8>(v6133)
  t244 = extract<63:56>(v6419)
  t245 = extract<55:48>(v6419)
  t246 = extract<47:40>(v6419)
  t247 = extract<39:32>(v6419)
  t248 = extract<31:24>(v6419)
  t249 = extract<23:16>(v6419)
  t250 = extract<15:8>(v6419)
  t251 = extract<63:56>(v6495)
  t252 = extract<55:48>(v6495)
  t253 = extract<47:40>(v6495)
  t254 = extract<39:32>(v6495)
  t255 = extract<31:24>(v6495)
  t256 = extract<23:16>(v6495)
  t257 = extract<15:8>(v6495)
  t258 = extract<63:56>(v6840)
  t259 = extract<55:48>(v6840)
  t260 = extract<47:40>(v6840)
  t261 = extract<39:32>(v6840)
  t262 = extract<31:24>(v6840)
  t263 = extract<23:16>(v6840)
  t264 = extract<15:8>(v6840)
  t265 = extract<63:56>(v6798)
  t266 = extract<55:48>(v6798)
  t267 = extract<47:40>(v6798)
  t268 = extract<39:32>(v6798)
  t269 = extract<31:24>(v6798)
  t270 = extract<23:16>(v6798)
  t271 = extract<15:8>(v6798)
  t272 = extract<63:56>(v6832)
  t273 = extract<55:48>(v6832)
  t274 = extract<47:40>(v6832)
  t275 = extract<39:32>(v6832)
  t276 = extract<31:24>(v6832)
  t277 = extract<23:16>(v6832)
  t278 = extract<15:8>(v6832)
  t279 = (v6826 & v6975)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180170a17: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816d5a7e: mov rbp, rsp
    rbp = v2770;

    // 0x1816d5a88: mov r13, r12
    r13 = v2673;

    // 0x1816d5a8b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1816d5a97: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1816d5a9f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1816d5aab: sub rdi, rax
    rdi = t1;

    // 0x1816d5af1: mov rax, rdx
    rax = v2807;

    // 0x1816d5af4: xor rax, r9
    rax = v2872;

    // 0x1816d5afb: mov rcx, rax
    rcx = v2883;

    // 0x1816d5b02: mov r8, rax
    r8 = v2883;

    // 0x1816d5b19: mov rbx, rdx
    rbx = v2807;

    // 0x1816d5b1c: xor rbx, r11
    rbx = v2919;

    // 0x1816d5b23: mov rcx, rbx
    rcx = v2930;

    // 0x1816d5b2a: mov r12, rbx
    r12 = v2930;

    // 0x1816d5b4c: mov r11, rdx
    r11 = v2807;

    // 0x1816d5b53: xor r11, r9
    r11 = v2981;

    // 0x1816d5b5a: mov rcx, r11
    rcx = v3003;

    // 0x1816d5b61: mov rbx, r11
    rbx = v3003;

    // 0x1816d5ba9: mov r9, rdx
    r9 = v2807;

    // 0x1816d5bac: xor r9, r8
    r9 = v3097;

    // 0x1816d5bb3: mov rcx, r9
    rcx = v3108;

    // 0x1816d5bba: mov r11, r9
    r11 = v3108;

    // 0x1816d5c01: mov r9, qword ptr [r13 + 0xc0]
    r9 = v2398;

    // 0x1816d5c16: mov rcx, rdx
    rcx = v3209;

    // 0x1816d5c29: mov rcx, r8
    rcx = v3180;

    // 0x1816d5c2c: or rcx, rax
    rcx = v3070;

    // 0x1816d5c52: lea rcx, [rsi + r11]
    rcx = v2846;

    // 0x1816d5c56: mov r8, r9
    r8 = v3207;

    // 0x1816d5c84: add rcx, r9
    rcx = v3314;

    // 0x1816d5ca2: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1816d5caa: mov rax, qword ptr [r13 + 8]
    rax = v2059;

    // 0x1816d5cb5: mov rax, qword ptr [r13 + 0x38]
    rax = v2050;

    // 0x1816d5cc0: mov rax, qword ptr [r13 + 0x50]
    rax = v2234;

    // 0x1816d5cc4: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x1816d5ccf: mov rbx, qword ptr [r13 + 0xa0]
    rbx = v2055;

    // 0x1816d5cd6: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x1816d5ce1: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x1816d5cef: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x1816d5cfa: mov rcx, qword ptr [r13 + 0x138]
    rcx = v2053;

    // 0x1816d5d08: mov rcx, qword ptr [r13 + 0x178]
    rcx = v2057;

    // 0x1816d5d0f: mov r13, qword ptr [r13 + 0x80]
    r13 = v2049;

    // 0x1816d5d16: mov r8, qword ptr [rbp - 0x30]
    r8 = v2794;

    // 0x1816d5d28: mov r9, rdi
    r9 = v3535;

    // 0x1816d5d35: add r13, rdx
    r13 = t2;

    // 0x1816d5d4d: or rdi, r11
    rdi = v3550;

    // 0x1816d5d71: mov r8, rdx
    r8 = v3640;

    // 0x1816d5d99: mov rdi, rdx
    rdi = v3640;

    // 0x1816d5da0: sub rdi, rbx
    rdi = t3;

    // 0x1816d5dbb: mov r8, rdx
    r8 = v3640;

    // 0x1816d5dbe: mov r11, rdx
    r11 = v3640;

    // 0x1816d5dd5: add r9, rdi
    r9 = v3731;

    // 0x1816d5e14: mov rdx, r14
    rdx = v2809;

    // 0x1816d5e2b: add rsi, rdi
    rsi = v3809;

    // 0x1816d5e4f: mov r13, r15
    r13 = v2870;

    // 0x1816d5e76: sub rdi, r8
    rdi = v3918;

    // 0x1816d5e90: add rsi, r8
    rsi = v3955;

    // 0x1816d5e97: add rsi, r9
    rsi = v3963;

    // 0x1816d5eab: mov r15, qword ptr [rbp - 0x48]
    r15 = v2807;

    // 0x1816d5eaf: mov r8, r15
    r8 = v4003;

    // 0x1816d5ed3: add r8, r9
    r8 = v4027;

    // 0x1816d5ee4: mov rsi, r11
    rsi = v3741;

    // 0x1816d5ee7: sub rsi, rcx
    rsi = t4;

    // 0x1816d5eea: mov rdi, r10
    rdi = v2838;

    // 0x1816d5efe: sub rsi, r8
    rsi = t5;

    // 0x1816d5f0b: add r9, rsi
    r9 = t6;

    // 0x1816d5f12: mov rsi, qword ptr [rdi + rcx]
    rsi = v3678;

    // 0x1816d5f1d: add r8, rcx
    r8 = t7;

    // 0x1816d5f20: add r8, r9
    r8 = v4120;

    // 0x1816d5f3e: mov rdx, rax
    rdx = v3460;

    // 0x1816d5f5e: mov r8, r9
    r8 = v4138;

    // 0x1816d5f61: xor r8, rdi
    r8 = v4177;

    // 0x1816d5f68: mov rcx, r8
    rcx = v4188;

    // 0x1816d5f6f: mov rdx, r8
    rdx = v4188;

    // 0x1816d5f76: shr rdx, cl
    rdx = v4203;

    // 0x1816d5f86: mov r10, r9
    r10 = v4138;

    // 0x1816d5f89: xor r9, r8
    r9 = v4224;

    // 0x1816d5f90: mov rcx, r9
    rcx = v4235;

    // 0x1816d5f97: mov rax, r9
    rax = v4235;

    // 0x1816d5fb6: mov r8, r10
    r8 = v4226;

    // 0x1816d5fb9: xor r8, rdi
    r8 = v4279;

    // 0x1816d5fc0: mov rcx, r8
    rcx = v4290;

    // 0x1816d5fc7: mov r9, r8
    r9 = v4290;

    // 0x1816d5ff2: mov r9, r10
    r9 = v4226;

    // 0x1816d5ff9: xor r9, rdi
    r9 = v4346;

    // 0x1816d6000: mov rcx, r9
    rcx = v4368;

    // 0x1816d6007: mov r11, r9
    r11 = v4368;

    // 0x1816d6055: mov r9, r10
    r9 = v4226;

    // 0x1816d6058: xor r9, r8
    r9 = v4472;

    // 0x1816d605f: mov rcx, r9
    rcx = v4483;

    // 0x1816d6066: mov r11, r9
    r11 = v4483;

    // 0x1816d609f: mov r8, r15
    r8 = v4003;

    // 0x1816d60a2: xor r8, rdx
    r8 = v4562;

    // 0x1816d60a9: mov rcx, r8
    rcx = v4573;

    // 0x1816d60b0: mov r9, r8
    r9 = v4573;

    // 0x1816d60c4: mov rcx, r9
    rcx = v4613;

    // 0x1816d60dc: sub rdx, rdi
    rdx = v4637;

    // 0x1816d60e4: add rdx, rdi
    rdx = v4633;

    // 0x1816d60e7: sub rcx, rdx
    rcx = v4620;

    // 0x1816d6101: mov r9, r15
    r9 = v4003;

    // 0x1816d6104: xor r9, r8
    r9 = v4677;

    // 0x1816d610b: mov rcx, r9
    rcx = v4688;

    // 0x1816d6112: mov rdi, r9
    rdi = v4688;

    // 0x1816d6121: add rax, rdx
    rax = v4651;

    // 0x1816d6135: mov r9, r15
    r9 = v4003;

    // 0x1816d6138: xor r9, r8
    r9 = v4740;

    // 0x1816d613f: mov rcx, r9
    rcx = v4751;

    // 0x1816d6146: mov rdx, r9
    rdx = v4751;

    // 0x1816d6164: mov r9, r15
    r9 = v4003;

    // 0x1816d6167: xor r9, r8
    r9 = v4798;

    // 0x1816d616e: mov rcx, r9
    rcx = v4809;

    // 0x1816d6175: mov r11, r9
    r11 = v4809;

    // 0x1816d61ad: sub rdx, rax
    rdx = v4874;

    // 0x1816d61c5: mov r9, r15
    r9 = v4003;

    // 0x1816d61c8: mov r10, r15
    r10 = v4003;

    // 0x1816d61cb: xor r9, r8
    r9 = v4897;

    // 0x1816d61d2: mov rcx, r9
    rcx = v4910;

    // 0x1816d61d9: mov r11, r9
    r11 = v4910;

    // 0x1816d6204: mov rbx, r9
    rbx = v4981;

    // 0x1816d6215: xor r10, r9
    r10 = v4987;

    // 0x1816d621c: mov rcx, r10
    rcx = v4996;

    // 0x1816d6223: mov r11, r10
    r11 = v4996;

    // 0x1816d6230: mov r13, rbx
    r13 = v5025;

    // 0x1816d624b: mov r9, r11
    r9 = v5056;

    // 0x1816d624e: sub r9, rax
    r9 = v5074;

    // 0x1816d6251: sub r9, rdx
    r9 = v5076;

    // 0x1816d625e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3477;

    // 0x1816d6262: mov r11, rbx
    r11 = v5094;

    // 0x1816d6265: xor r11, r10
    r11 = t8;

    // 0x1816d6268: imul r11, r10
    r11 = t9;

    // 0x1816d626c: mov rcx, r11
    rcx = v5105;

    // 0x1816d626f: shr rcx, 0x3c
    rcx = t10;

    // 0x1816d6273: mov r8, r11
    r8 = v5105;

    // 0x1816d6276: shr r8, 0x20
    r8 = t11;

    // 0x1816d627a: shr r8, cl
    r8 = t12;

    // 0x1816d628a: xor r8, r11
    r8 = t13;

    // 0x1816d628d: imul r8, r10
    r8 = t14;

    // 0x1816d629b: mov r10, rbx
    r10 = v5094;

    // 0x1816d629e: xor r10, r9
    r10 = t15;

    // 0x1816d62a1: imul r10, r9
    r10 = t16;

    // 0x1816d62a5: mov rcx, r10
    rcx = v5166;

    // 0x1816d62a8: shr rcx, 0x3c
    rcx = t17;

    // 0x1816d62ac: mov r11, r10
    r11 = v5166;

    // 0x1816d62af: shr r11, 0x20
    r11 = t18;

    // 0x1816d62b3: shr r11, cl
    r11 = t19;

    // 0x1816d62b6: xor r11, r10
    r11 = t20;

    // 0x1816d62b9: imul r11, r9
    r11 = t21;

    // 0x1816d62bd: xor r11, r8
    r11 = t22;

    // 0x1816d62ca: xor r9, r11
    r9 = t23;

    // 0x1816d62d7: mov r15, rbx
    r15 = v5094;

    // 0x1816d62da: xor r15, r11
    r15 = t24;

    // 0x1816d62dd: imul r15, r11
    r15 = t25;

    // 0x1816d62e1: mov rcx, r15
    rcx = v5233;

    // 0x1816d62e4: shr rcx, 0x3c
    rcx = t26;

    // 0x1816d62e8: mov r10, r15
    r10 = v5233;

    // 0x1816d62eb: shr r10, 0x20
    r10 = t27;

    // 0x1816d62ef: shr r10, cl
    r10 = t28;

    // 0x1816d62f2: xor r10, r15
    r10 = t29;

    // 0x1816d62f5: imul r10, r11
    r10 = t30;

    // 0x1816d62f9: xor r10, r8
    r10 = t31;

    // 0x1816d6306: mov r15, rbx
    r15 = v5094;

    // 0x1816d6309: xor r15, r11
    r15 = t32;

    // 0x1816d630c: imul r15, r11
    r15 = t33;

    // 0x1816d6310: mov rcx, r15
    rcx = v5291;

    // 0x1816d6313: shr rcx, 0x3c
    rcx = t34;

    // 0x1816d6317: mov r12, r15
    r12 = v5291;

    // 0x1816d631a: shr r12, 0x20
    r12 = t35;

    // 0x1816d631e: shr r12, cl
    r12 = t36;

    // 0x1816d632b: xor rcx, r10
    rcx = t37;

    // 0x1816d632e: or rcx, r9
    rcx = t38;

    // 0x1816d6331: xor r12, r15
    r12 = t39;

    // 0x1816d6334: imul r12, r11
    r12 = t40;

    // 0x1816d6338: xor r12, r8
    r12 = t41;

    // 0x1816d6345: xor r10, r12
    r10 = t42;

    // 0x1816d634f: mov r13, qword ptr [rbp - 0x20]
    r13 = v3825;

    // 0x1816d635a: add r9, rax
    r9 = v4721;

    // 0x1816d6367: sub r11, r9
    r11 = v5388;

    // 0x1816d637c: or r10, rcx
    r10 = t43;

    // 0x1816d638d: sete r12b
    r12 = t44;

    // 0x1816d639b: mov r10, rbx
    r10 = v5094;

    // 0x1816d639e: xor r10, rsi
    r10 = t45;

    // 0x1816d63a1: imul r10, rsi
    r10 = t46;

    // 0x1816d63a5: mov rcx, r10
    rcx = v5457;

    // 0x1816d63a8: shr rcx, 0x3c
    rcx = t47;

    // 0x1816d63ac: mov r15, r10
    r15 = v5457;

    // 0x1816d63af: shr r15, 0x20
    r15 = t48;

    // 0x1816d63b3: shr r15, cl
    r15 = t49;

    // 0x1816d63b9: xor r15, r10
    r15 = t50;

    // 0x1816d63bc: imul r15, rsi
    r15 = t51;

    // 0x1816d63c0: xor r15, r8
    r15 = t52;

    // 0x1816d63c3: sub r15, rax
    r15 = v5504;

    // 0x1816d63c6: sub r15, rdx
    r15 = v5511;

    // 0x1816d63c9: sub r15, rdi
    r15 = v5519;

    // 0x1816d63cc: sub r15, r11
    r15 = v5527;

    // 0x1816d63d9: add rax, r15
    rax = t53;

    // 0x1816d63dc: add r9, qword ptr [rbp - 0x70]
    r9 = v3421;

    // 0x1816d63e0: add r9, r11
    r9 = v5553;

    // 0x1816d63f4: add rcx, rax
    rcx = v5571;

    // 0x1816d63f7: mov rdi, rcx
    rdi = v5583;

    // 0x1816d6415: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3207;

    // 0x1816d6422: mov r9, rcx
    r9 = v5625;

    // 0x1816d6425: mov rax, qword ptr [rbp - 0x10]
    rax = v3209;

    // 0x1816d6429: sub rax, qword ptr [rbp - 0x60]
    rax = t54;

    // 0x1816d6437: add r10, rax
    r10 = t55;

    // 0x1816d643a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3503;

    // 0x1816d643e: mov rdx, qword ptr [rbp - 8]
    rdx = v4226;

    // 0x1816d6442: sub rcx, rdx
    rcx = v5655;

    // 0x1816d6445: mov r14, r9
    r14 = v5633;

    // 0x1816d6448: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3516;

    // 0x1816d644f: sub r14, rsi
    r14 = t56;

    // 0x1816d6452: mov r11, qword ptr [rbp - 0x18]
    r11 = v3261;

    // 0x1816d6462: sub r9, qword ptr [rbp - 0x30]
    r9 = t57;

    // 0x1816d6471: mov r15, qword ptr [rbp - 0x58]
    r15 = v3353;

    // 0x1816d6475: or r11, r15
    r11 = v5723;

    // 0x1816d647c: add rcx, rdx
    rcx = v5657;

    // 0x1816d6498: add rdx, rax
    rdx = v5750;

    // 0x1816d64a4: sub rax, rdx
    rax = v5746;

    // 0x1816d64b1: add r9, rax
    r9 = v5783;

    // 0x1816d64bd: sub rax, r9
    rax = v5775;

    // 0x1816d64ca: add rdx, rax
    rdx = v5816;

    // 0x1816d64d8: sub rax, rdx
    rax = v5808;

    // 0x1816d64e5: add rdx, rax
    rdx = v5849;

    // 0x1816d64e8: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5025;

    // 0x1816d64fa: sub rax, rdx
    rax = v5841;

    // 0x1816d6507: add r13, rax
    r13 = v5884;

    // 0x1816d650a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5398;

    // 0x1816d6515: sub rax, r13
    rax = v5876;

    // 0x1816d6522: add r9, rax
    r9 = v5908;

    // 0x1816d6530: or r12, rdx
    r12 = v5894;

    // 0x1816d6533: mov rax, qword ptr [rbp - 0x108]
    rax = v3447;

    // 0x1816d653a: sub rax, rcx
    rax = v5940;

    // 0x1816d6541: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3477;

    // 0x1816d6545: sub rdx, rcx
    rdx = v5954;

    // 0x1816d6548: add rcx, rax
    rcx = v5950;

    // 0x1816d654b: sub rdx, rax
    rdx = v5956;

    // 0x1816d6552: add rdx, rcx
    rdx = v5964;

    // 0x1816d6555: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2792;

    // 0x1816d6570: mov rax, rdi
    rax = v6018;

    // 0x1816d6573: sub rax, rsi
    rax = t58;

    // 0x1816d6576: lea rdx, [r14 + rsi]
    rdx = v5669;

    // 0x1816d6588: add rax, rsi
    rax = t59;

    // 0x1816d658b: sub rax, r14
    rax = v6047;

    // 0x1816d6592: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3462;

    // 0x1816d6599: sub rcx, rdx
    rcx = t60;

    // 0x1816d659c: add rdx, rax
    rdx = v6036;

    // 0x1816d659f: sub rcx, rax
    rcx = v6069;

    // 0x1816d65a2: add rax, r14
    rax = v5681;

    // 0x1816d65a9: add rdx, rcx
    rdx = v6077;

    // 0x1816d65ac: add rax, rcx
    rax = v6101;

    // 0x1816d65b6: add rax, rdx
    rax = v6105;

    // 0x1816d65bd: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5431;

    // 0x1816d65c4: add rdx, qword ptr [rbp - 0x110]
    rdx = v3391;

    // 0x1816d65cb: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3775;

    // 0x1816d65d2: add rcx, qword ptr [rbp - 0x138]
    rcx = v6162;

    // 0x1816d65d9: add rcx, qword ptr [rbp - 0x128]
    rcx = v6164;

    // 0x1816d65e0: mov rax, qword ptr [rbp - 0x118]
    rax = v3557;

    // 0x1816d65eb: sub rdx, rax
    rdx = v6154;

    // 0x1816d65ee: add rcx, rax
    rcx = v6172;

    // 0x1816d65f5: add rcx, rdx
    rcx = v6194;

    // 0x1816d65ff: mov rax, qword ptr [rbp - 0x148]
    rax = v3296;

    // 0x1816d6609: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3475;

    // 0x1816d660d: sub rax, rcx
    rax = t61;

    // 0x1816d6610: mov r8, qword ptr [rbp - 0x10]
    r8 = v5685;

    // 0x1816d6614: sub rax, r8
    rax = v6237;

    // 0x1816d6621: add rdx, rax
    rdx = t62;

    // 0x1816d6624: mov rax, r15
    rax = v5723;

    // 0x1816d662b: add rdx, r8
    rdx = v6245;

    // 0x1816d662e: mov r15, qword ptr [rbp - 0x130]
    r15 = v3434;

    // 0x1816d6635: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4107;

    // 0x1816d663c: sub r15, r8
    r15 = t63;

    // 0x1816d6643: add r15, r8
    r15 = v6281;

    // 0x1816d6646: mov r14, qword ptr [rbp - 0x30]
    r14 = v2794;

    // 0x1816d664a: sub rdi, r14
    rdi = t64;

    // 0x1816d664d: add rdi, rsi
    rdi = t65;

    // 0x1816d6650: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5708;

    // 0x1816d6657: sub rdi, r9
    rdi = v6313;

    // 0x1816d665e: or rax, qword ptr [rbp - 0x38]
    rax = v3070;

    // 0x1816d6662: add rcx, rdx
    rcx = v6235;

    // 0x1816d6665: mov r8, qword ptr [rbp - 0x140]
    r8 = v3490;

    // 0x1816d666c: sub r8, r15
    r8 = t66;

    // 0x1816d6673: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3503;

    // 0x1816d6677: sub rsi, r15
    rsi = t67;

    // 0x1816d667a: sub rsi, r8
    rsi = v6366;

    // 0x1816d6681: or rax, rbx
    rax = v5859;

    // 0x1816d6684: or rax, r12
    rax = v5933;

    // 0x1816d6687: or r12, rbx
    r12 = v5859;

    // 0x1816d6691: add rdx, rcx
    rdx = v6342;

    // 0x1816d669b: add r15, r8
    r15 = v6295;

    // 0x1816d669e: add rsi, r15
    rsi = v6438;

    // 0x1816d66a8: add rdi, r9
    rdi = v6321;

    // 0x1816d66ab: mov rdx, r14
    rdx = v6303;

    // 0x1816d66ae: add rdx, rdi
    rdx = v6473;

    // 0x1816d66b8: add rdi, rdx
    rdi = v6475;

    // 0x1816d66d0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2807;

    // 0x1816d66e4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3180;

    // 0x1816d66e8: or rax, rsi
    rax = v6543;

    // 0x1816d66fc: add rdx, rax
    rdx = v6558;

    // 0x1816d6706: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4428;

    // 0x1816d670d: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4613;

    // 0x1816d6728: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5056;

    // 0x1816d6732: sub rcx, rax
    rcx = v6613;

    // 0x1816d6735: mov rsi, rcx
    rsi = v6621;

    // 0x1816d674d: add rdx, rax
    rdx = v6645;

    // 0x1816d675d: add rax, rcx
    rax = v6663;

    // 0x1816d6776: add rax, qword ptr [rbp - 0xf8]
    rax = v3460;

    // 0x1816d677d: add rax, qword ptr [rbp - 0x18]
    rax = v6696;

    // 0x1816d6781: add rax, qword ptr [rbp - 8]
    rax = v6704;

    // 0x1816d6785: add rax, qword ptr [rbp - 0x98]
    rax = v6712;

    // 0x1816d678c: add rax, qword ptr [rbp - 0x90]
    rax = v6720;

    // 0x1816d6793: add rax, r13
    rax = v6728;

    // 0x1816d6796: add rax, qword ptr [rbp - 0x88]
    rax = v6736;

    // 0x1816d67ae: mov r12, r10
    r12 = v5992;

    // 0x1816d67b8: pop rbp
    rbp = v2057;

    // 0x1803f934e: mov rsp, r12
    rsp = v6770;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5984;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6133;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6206;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6419;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6446;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6495;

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
    rax = v6566;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6814;

    // 0x18014a178: mov rax, rcx
    rax = v6812;

    // 0x18014a185: mov rsi, rcx
    rsi = v6812;

    // 0x18014a188: imul rsi, r11
    rsi = t68;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6920;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t69;

    // 0x18014a193: mov rcx, rsi
    rcx = v6920;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t70;

    // 0x18014a19a: shr rdx, cl
    rdx = t71;

    // 0x18014a19d: xor rdx, rsi
    rdx = t72;

    // 0x18014a1a0: imul rdx, r11
    rdx = t73;

    // 0x18014a1a4: xor rdx, rax
    rdx = t74;

    // 0x18014a1b1: imul rax, rdx
    rax = t75;

    // 0x18014a1bf: xor rcx, rax
    rcx = t76;

    // 0x18014a1d1: imul rdx, rax
    rdx = t77;

    // 0x18014a1df: xor rsi, rdx
    rsi = t78;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6975;

    // 0x18014a1ea: mov rax, r11
    rax = v7005;

    // 0x18014a1ed: mul r10
    rax = t79;
    rdx = t80;

    // 0x18014a1f0: div r8
    rax = t81;
    rdx = t82;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t83;
    *(uint8_t*)0x7fff001fee4e = t84;
    *(uint8_t*)0x7fff001fee4d = t85;
    *(uint8_t*)0x7fff001fee4c = t86;
    *(uint8_t*)0x7fff001fee4b = t87;
    *(uint8_t*)0x7fff001fee4a = t88;
    *(uint8_t*)0x7fff001fee49 = t89;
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
    *(uint8_t*)0x7fff001fee7f = t90;
    *(uint8_t*)0x7fff001fee7e = t91;
    *(uint8_t*)0x7fff001fee7d = t92;
    *(uint8_t*)0x7fff001fee7c = t93;
    *(uint8_t*)0x7fff001fee7b = t94;
    *(uint8_t*)0x7fff001fee7a = t95;
    *(uint8_t*)0x7fff001fee79 = t96;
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
    *(uint8_t*)0x7fff001fee27 = t97;
    *(uint8_t*)0x7fff001fee26 = t98;
    *(uint8_t*)0x7fff001fee25 = t99;
    *(uint8_t*)0x7fff001fee24 = t100;
    *(uint8_t*)0x7fff001fee23 = t101;
    *(uint8_t*)0x7fff001fee22 = t102;
    *(uint8_t*)0x7fff001fee21 = t103;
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
    *(uint8_t*)0x7fff001feebf = t104;
    *(uint8_t*)0x7fff001feebe = t105;
    *(uint8_t*)0x7fff001feebd = t106;
    *(uint8_t*)0x7fff001feebc = t107;
    *(uint8_t*)0x7fff001feebb = t108;
    *(uint8_t*)0x7fff001feeba = t109;
    *(uint8_t*)0x7fff001feeb9 = t110;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t111;
    *(uint8_t*)0x7fff001feec6 = t112;
    *(uint8_t*)0x7fff001feec5 = t113;
    *(uint8_t*)0x7fff001feec4 = t114;
    *(uint8_t*)0x7fff001feec3 = t115;
    *(uint8_t*)0x7fff001feec2 = t116;
    *(uint8_t*)0x7fff001feec1 = t117;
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
    *(uint8_t*)0x7fff001feee7 = t118;
    *(uint8_t*)0x7fff001feee6 = t119;
    *(uint8_t*)0x7fff001feee5 = t120;
    *(uint8_t*)0x7fff001feee4 = t121;
    *(uint8_t*)0x7fff001feee3 = t122;
    *(uint8_t*)0x7fff001feee2 = t123;
    *(uint8_t*)0x7fff001feee1 = t124;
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
    *(uint8_t*)0x7fff001feeff = t125;
    *(uint8_t*)0x7fff001feefe = t126;
    *(uint8_t*)0x7fff001feefd = t127;
    *(uint8_t*)0x7fff001feefc = t128;
    *(uint8_t*)0x7fff001feefb = t129;
    *(uint8_t*)0x7fff001feefa = t130;
    *(uint8_t*)0x7fff001feef9 = t131;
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
    *(uint8_t*)0x7fff001fef0f = t132;
    *(uint8_t*)0x7fff001fef0e = t133;
    *(uint8_t*)0x7fff001fef0d = t134;
    *(uint8_t*)0x7fff001fef0c = t135;
    *(uint8_t*)0x7fff001fef0b = t136;
    *(uint8_t*)0x7fff001fef0a = t137;
    *(uint8_t*)0x7fff001fef09 = t138;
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
    *(uint8_t*)0x7fff001fef37 = t139;
    *(uint8_t*)0x7fff001fef36 = t140;
    *(uint8_t*)0x7fff001fef35 = t141;
    *(uint8_t*)0x7fff001fef34 = t142;
    *(uint8_t*)0x7fff001fef33 = t143;
    *(uint8_t*)0x7fff001fef32 = t144;
    *(uint8_t*)0x7fff001fef31 = t145;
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
    *(uint8_t*)0x7fff001fef67 = t146;
    *(uint8_t*)0x7fff001fef66 = t147;
    *(uint8_t*)0x7fff001fef65 = t148;
    *(uint8_t*)0x7fff001fef64 = t149;
    *(uint8_t*)0x7fff001fef63 = t150;
    *(uint8_t*)0x7fff001fef62 = t151;
    *(uint8_t*)0x7fff001fef61 = t152;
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
    *(uint8_t*)0x7fff001fef7f = t153;
    *(uint8_t*)0x7fff001fef7e = t154;
    *(uint8_t*)0x7fff001fef7d = t155;
    *(uint8_t*)0x7fff001fef7c = t156;
    *(uint8_t*)0x7fff001fef7b = t157;
    *(uint8_t*)0x7fff001fef7a = t158;
    *(uint8_t*)0x7fff001fef79 = t159;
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
    *(uint8_t*)0x7fff001fefbf = t160;
    *(uint8_t*)0x7fff001fefbe = t161;
    *(uint8_t*)0x7fff001fefbd = t162;
    *(uint8_t*)0x7fff001fefbc = t163;
    *(uint8_t*)0x7fff001fefbb = t164;
    *(uint8_t*)0x7fff001fefba = t165;
    *(uint8_t*)0x7fff001fefb9 = t166;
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

    // 0x1804079de: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180170a28: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180170a39: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1816d5a7d: push rbp
    *(uint8_t*)0x7fff001fee37 = t160;
    *(uint8_t*)0x7fff001fee36 = t161;
    *(uint8_t*)0x7fff001fee35 = t162;
    *(uint8_t*)0x7fff001fee34 = t163;
    *(uint8_t*)0x7fff001fee33 = t164;
    *(uint8_t*)0x7fff001fee32 = t165;
    *(uint8_t*)0x7fff001fee31 = t166;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816d5a93: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t167;
    *(uint8_t*)0x7fff001fee06 = t168;
    *(uint8_t*)0x7fff001fee05 = t169;
    *(uint8_t*)0x7fff001fee04 = t170;
    *(uint8_t*)0x7fff001fee03 = t171;
    *(uint8_t*)0x7fff001fee02 = t172;
    *(uint8_t*)0x7fff001fee01 = t173;
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1816d5abb: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe907266441575936;

    // 0x1816d5ae0: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd96fb1937f1123e4;

    // 0x1816d5b4f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1816d5b95: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3070;

    // 0x1816d5bdd: cmp r11, r8
    *(bytes<0>*)<sym> = 0xf0d5bef10b698403;

    // 0x1816d5bf0: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3180;

    // 0x1816d5c0b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3209;

    // 0x1816d5c0f: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v3207;

    // 0x1816d5c2f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3261;

    // 0x1816d5c37: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3279;

    // 0x1816d5c4b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xfd;
    *(uint8_t*)0x7fff001fecee = 0xd1;
    *(uint8_t*)0x7fff001feced = 0x47;
    *(uint8_t*)0x7fff001fecec = 0x21;
    *(uint8_t*)0x7fff001feceb = 0x8f;
    *(uint8_t*)0x7fff001fecea = 0x23;
    *(uint8_t*)0x7fff001fece9 = 0x50;
    *(uint64_t*)0x7fff001fece8 = v3296;

    // 0x1816d5c75: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3353;

    // 0x1816d5c7d: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3366;

    // 0x1816d5c94: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x61;
    *(uint8_t*)0x7fff001fed22 = 0x94;
    *(uint8_t*)0x7fff001fed21 = 0x52;
    *(uint64_t*)0x7fff001fed20 = v3391;

    // 0x1816d5c9b: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1816d5ca6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x46;
    *(uint8_t*)0x7fff001fedc6 = 0x57;
    *(uint8_t*)0x7fff001fedc5 = 0x5f;
    *(uint8_t*)0x7fff001fedc4 = 0x29;
    *(uint8_t*)0x7fff001fedc3 = 0xeb;
    *(uint8_t*)0x7fff001fedc2 = 0xed;
    *(uint8_t*)0x7fff001fedc1 = 0xb2;
    *(uint64_t*)0x7fff001fedc0 = v3421;

    // 0x1816d5cae: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t174;
    *(uint8_t*)0x7fff001fed06 = t175;
    *(uint8_t*)0x7fff001fed05 = t176;
    *(uint8_t*)0x7fff001fed04 = t177;
    *(uint8_t*)0x7fff001fed03 = t178;
    *(uint8_t*)0x7fff001fed02 = t179;
    *(uint8_t*)0x7fff001fed01 = t180;
    *(uint64_t*)0x7fff001fed00 = v3434;

    // 0x1816d5cb9: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t181;
    *(uint8_t*)0x7fff001fed2e = t182;
    *(uint8_t*)0x7fff001fed2d = t183;
    *(uint8_t*)0x7fff001fed2c = t184;
    *(uint8_t*)0x7fff001fed2b = t185;
    *(uint8_t*)0x7fff001fed2a = t186;
    *(uint8_t*)0x7fff001fed29 = t187;
    *(uint64_t*)0x7fff001fed28 = v3447;

    // 0x1816d5cc8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t188;
    *(uint8_t*)0x7fff001fed16 = t189;
    *(uint8_t*)0x7fff001fed15 = t190;
    *(uint8_t*)0x7fff001fed14 = t191;
    *(uint8_t*)0x7fff001fed13 = t192;
    *(uint8_t*)0x7fff001fed12 = t193;
    *(uint8_t*)0x7fff001fed11 = t194;
    *(uint64_t*)0x7fff001fed10 = v3462;

    // 0x1816d5cdd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t195;
    *(uint8_t*)0x7fff001fedf6 = t196;
    *(uint8_t*)0x7fff001fedf5 = t197;
    *(uint8_t*)0x7fff001fedf4 = t198;
    *(uint8_t*)0x7fff001fedf3 = t199;
    *(uint8_t*)0x7fff001fedf2 = t200;
    *(uint8_t*)0x7fff001fedf1 = t201;
    *(uint64_t*)0x7fff001fedf0 = v3477;

    // 0x1816d5ce8: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t202;
    *(uint8_t*)0x7fff001fecf6 = t203;
    *(uint8_t*)0x7fff001fecf5 = t204;
    *(uint8_t*)0x7fff001fecf4 = t205;
    *(uint8_t*)0x7fff001fecf3 = t206;
    *(uint8_t*)0x7fff001fecf2 = t207;
    *(uint8_t*)0x7fff001fecf1 = t208;
    *(uint64_t*)0x7fff001fecf0 = v3490;

    // 0x1816d5cf6: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t209;
    *(uint8_t*)0x7fff001fedce = t210;
    *(uint8_t*)0x7fff001fedcd = t211;
    *(uint8_t*)0x7fff001fedcc = t212;
    *(uint8_t*)0x7fff001fedcb = t213;
    *(uint8_t*)0x7fff001fedca = t214;
    *(uint8_t*)0x7fff001fedc9 = t215;
    *(uint64_t*)0x7fff001fedc8 = v3503;

    // 0x1816d5d01: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t216;
    *(uint8_t*)0x7fff001fed4e = t217;
    *(uint8_t*)0x7fff001fed4d = t218;
    *(uint8_t*)0x7fff001fed4c = t219;
    *(uint8_t*)0x7fff001fed4b = t220;
    *(uint8_t*)0x7fff001fed4a = t221;
    *(uint8_t*)0x7fff001fed49 = t222;
    *(uint64_t*)0x7fff001fed48 = v3516;

    // 0x1816d5d38: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t223;
    *(uint8_t*)0x7fff001fed1e = t224;
    *(uint8_t*)0x7fff001fed1d = t225;
    *(uint8_t*)0x7fff001fed1c = t226;
    *(uint8_t*)0x7fff001fed1b = t227;
    *(uint8_t*)0x7fff001fed1a = t228;
    *(uint8_t*)0x7fff001fed19 = t229;
    *(uint64_t*)0x7fff001fed18 = v3557;

    // 0x1816d5d43: cmp r11, r9
    *(bytes<0>*)<sym> = v3550;

    // 0x1816d5d7b: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x33;
    *(uint8_t*)0x19 = 0xf;
    *(uint64_t*)0x18 = v3632;

    // 0x1816d5d9c: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t230;
    *(uint8_t*)0x7fff001fedd6 = t231;
    *(uint8_t*)0x7fff001fedd5 = t232;
    *(uint8_t*)0x7fff001fedd4 = t233;
    *(uint8_t*)0x7fff001fedd3 = t234;
    *(uint8_t*)0x7fff001fedd2 = t235;
    *(uint8_t*)0x7fff001fedd1 = t236;
    *(uint64_t*)0x7fff001fedd0 = v3475;

    // 0x1816d5da7: mov qword ptr [rdi + rbx], r8
    *(uint8_t*)0x7 = 0xd1;
    *(uint8_t*)0x6 = 0xc;
    *(uint8_t*)0x5 = 0x82;
    *(uint8_t*)0x4 = 0xf8;
    *(uint8_t*)0x3 = 0xe7;
    *(uint8_t*)0x2 = 0x51;
    *(uint8_t*)0x1 = 0xa0;
    *(uint64_t*)0x0 = v3678;

    // 0x1816d5de5: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x9e;
    *(uint8_t*)0x7fff001fed32 = 0x6b;
    *(uint8_t*)0x7fff001fed31 = 0xad;
    *(uint64_t*)0x7fff001fed30 = v3775;

    // 0x1816d5df6: mov qword ptr [rsi + r9], rdx
    *(uint8_t*)0x18033106f = 0x0;
    *(uint8_t*)0x18033106e = 0x0;
    *(uint8_t*)0x18033106d = 0x0;
    *(uint8_t*)0x18033106c = 0x0;
    *(uint8_t*)0x18033106b = 0x9e;
    *(uint8_t*)0x18033106a = 0x6b;
    *(uint8_t*)0x180331069 = 0xad;
    *(uint64_t*)0x180331068 = v3775;

    // 0x1816d5e5f: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x6f27de3a1f8a002c;

    // 0x1816d5e86: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v3460;

    // 0x1816d5ea7: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x31;
    *(uint8_t*)0x7fff001fee16 = 0xa4;
    *(uint8_t*)0x7fff001fee15 = 0xa3;
    *(uint8_t*)0x7fff001fee14 = 0x5e;
    *(uint8_t*)0x7fff001fee13 = 0xd8;
    *(uint8_t*)0x7fff001fee12 = 0x6e;
    *(uint8_t*)0x7fff001fee11 = 0x78;
    *(uint64_t*)0x7fff001fee10 = v3825;

    // 0x1816d5ee0: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x180331077 = 0x0;
    *(uint8_t*)0x180331076 = 0x0;
    *(uint8_t*)0x180331075 = 0x0;
    *(uint8_t*)0x180331074 = 0x0;
    *(uint8_t*)0x180331073 = 0x12;
    *(uint8_t*)0x180331072 = 0x4d;
    *(uint8_t*)0x180331071 = 0x92;
    *(uint64_t*)0x180331070 = v4039;

    // 0x1816d5f16: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xd1;
    *(uint8_t*)0x7fff001fed46 = 0xc;
    *(uint8_t*)0x7fff001fed45 = 0x82;
    *(uint8_t*)0x7fff001fed44 = 0xf8;
    *(uint8_t*)0x7fff001fed43 = 0xe7;
    *(uint8_t*)0x7fff001fed42 = 0x51;
    *(uint8_t*)0x7fff001fed41 = 0xa0;
    *(uint64_t*)0x7fff001fed40 = v4107;

    // 0x1816d5ff5: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v4226;

    // 0x1816d602f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xba;
    *(uint8_t*)0x7fff001fed56 = 0xeb;
    *(uint8_t*)0x7fff001fed55 = 0x28;
    *(uint8_t*)0x7fff001fed54 = 0x5;
    *(uint8_t*)0x7fff001fed53 = 0x36;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0x8b;
    *(uint64_t*)0x7fff001fed50 = v4428;

    // 0x1816d6084: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdc27c79fdbf5d5c3;

    // 0x1816d6091: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4544;

    // 0x1816d60c7: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xce;
    *(uint8_t*)0x7fff001fed66 = 0x9f;
    *(uint8_t*)0x7fff001fed65 = 0x48;
    *(uint8_t*)0x7fff001fed64 = 0x56;
    *(uint8_t*)0x7fff001fed63 = 0xa9;
    *(uint8_t*)0x7fff001fed62 = 0x5a;
    *(uint8_t*)0x7fff001fed61 = 0xe4;
    *(uint64_t*)0x7fff001fed60 = v4613;

    // 0x1816d61fd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb79f1f5a7aaf51bf;

    // 0x1816d6233: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5025;

    // 0x1816d6244: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x85;
    *(uint8_t*)0x7fff001fed76 = 0x7b;
    *(uint8_t*)0x7fff001fed75 = 0xd4;
    *(uint8_t*)0x7fff001fed74 = 0xa0;
    *(uint8_t*)0x7fff001fed73 = 0x8b;
    *(uint8_t*)0x7fff001fed72 = 0x64;
    *(uint8_t*)0x7fff001fed71 = 0xf;
    *(uint64_t*)0x7fff001fed70 = v5056;

    // 0x1816d636e: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5398;

    // 0x1816d6386: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5431;

    // 0x1816d63fa: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xf7;
    *(uint8_t*)0x7fff001fedb6 = 0x5a;
    *(uint8_t*)0x7fff001fedb5 = 0x3a;
    *(uint8_t*)0x7fff001fedb4 = 0x3c;
    *(uint8_t*)0x7fff001fedb3 = 0x6b;
    *(uint8_t*)0x7fff001fedb2 = 0x47;
    *(uint8_t*)0x7fff001fedb1 = 0xd3;
    *(uint64_t*)0x7fff001fedb0 = v5583;

    // 0x1816d645e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5685;

    // 0x1816d646a: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5708;

    // 0x1816d64a0: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5760;

    // 0x1816d64b9: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5793;

    // 0x1816d64d1: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5826;

    // 0x1816d64f3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5861;

    // 0x1816d6529: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5918;

    // 0x1816d655c: mov qword ptr [r10], rdi
    *(uint8_t*)0x7fff001fee47 = 0xf7;
    *(uint8_t*)0x7fff001fee46 = 0x5a;
    *(uint8_t*)0x7fff001fee45 = 0x3a;
    *(uint8_t*)0x7fff001fee44 = 0x3c;
    *(uint8_t*)0x7fff001fee43 = 0x6b;
    *(uint8_t*)0x7fff001fee42 = 0x47;
    *(uint8_t*)0x7fff001fee41 = 0xd3;
    *(uint64_t*)0x7fff001fee40 = v5591;

    // 0x1816d655f: mov qword ptr [r10 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v5984;

    // 0x1816d65b9: mov qword ptr [r10 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t237;
    *(uint8_t*)0x7fff001feebe = t238;
    *(uint8_t*)0x7fff001feebd = t239;
    *(uint8_t*)0x7fff001feebc = t240;
    *(uint8_t*)0x7fff001feebb = t241;
    *(uint8_t*)0x7fff001feeba = t242;
    *(uint8_t*)0x7fff001feeb9 = t243;
    *(uint64_t*)0x7fff001feeb8 = v6133;

    // 0x1816d65f8: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x9e;
    *(uint8_t*)0x7fff001feec2 = 0x6b;
    *(uint8_t*)0x7fff001feec1 = 0xad;
    *(uint64_t*)0x7fff001feec0 = v6206;

    // 0x1816d6694: mov qword ptr [r10 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t244;
    *(uint8_t*)0x7fff001feee6 = t245;
    *(uint8_t*)0x7fff001feee5 = t246;
    *(uint8_t*)0x7fff001feee4 = t247;
    *(uint8_t*)0x7fff001feee3 = t248;
    *(uint8_t*)0x7fff001feee2 = t249;
    *(uint8_t*)0x7fff001feee1 = t250;
    *(uint64_t*)0x7fff001feee0 = v6419;

    // 0x1816d66a1: mov qword ptr [r10 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = 0xd1;
    *(uint8_t*)0x7fff001fef0e = 0xc;
    *(uint8_t*)0x7fff001fef0d = 0x82;
    *(uint8_t*)0x7fff001fef0c = 0xf8;
    *(uint8_t*)0x7fff001fef0b = 0xe7;
    *(uint8_t*)0x7fff001fef0a = 0x51;
    *(uint8_t*)0x7fff001fef09 = 0xa0;
    *(uint64_t*)0x7fff001fef08 = v6446;

    // 0x1816d66bb: mov qword ptr [r10 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t251;
    *(uint8_t*)0x7fff001fef36 = t252;
    *(uint8_t*)0x7fff001fef35 = t253;
    *(uint8_t*)0x7fff001fef34 = t254;
    *(uint8_t*)0x7fff001fef33 = t255;
    *(uint8_t*)0x7fff001fef32 = t256;
    *(uint8_t*)0x7fff001fef31 = t257;
    *(uint64_t*)0x7fff001fef30 = v6495;

    // 0x1816d66ff: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0xb6;
    *(uint8_t*)0x7fff001fefb1 = 0x46;
    *(uint64_t*)0x7fff001fefb0 = v6566;

    // 0x1816d6760: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xc7;
    *(uint8_t*)0x7fff001fefde = 0x45;
    *(uint8_t*)0x7fff001fefdd = 0x6e;
    *(uint8_t*)0x7fff001fefdc = 0x13;
    *(uint8_t*)0x7fff001fefdb = 0x48;
    *(uint8_t*)0x7fff001fefda = 0x6b;
    *(uint8_t*)0x7fff001fefd9 = 0x9c;
    *(uint64_t*)0x7fff001fefd8 = v6671;

    // 0x1803f9351: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x93;
    *(uint64_t*)0x7fff001fee38 = 0x1803f9356;

    // 0x1803f935e: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x93;
    *(uint64_t*)0x7fff001feff8 = 0x1803f9363;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t258;
    *(uint8_t*)0x7fff001feff6 = t259;
    *(uint8_t*)0x7fff001feff5 = t260;
    *(uint8_t*)0x7fff001feff4 = t261;
    *(uint8_t*)0x7fff001feff3 = t262;
    *(uint8_t*)0x7fff001feff2 = t263;
    *(uint8_t*)0x7fff001feff1 = t264;
    *(uint64_t*)0x7fff001feff0 = v6840;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t265;
    *(uint8_t*)0x7fff001fefee = t266;
    *(uint8_t*)0x7fff001fefed = t267;
    *(uint8_t*)0x7fff001fefec = t268;
    *(uint8_t*)0x7fff001fefeb = t269;
    *(uint8_t*)0x7fff001fefea = t270;
    *(uint8_t*)0x7fff001fefe9 = t271;
    *(uint64_t*)0x7fff001fefe8 = v6798;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t272;
    *(uint8_t*)0x7fff001fefe6 = t273;
    *(uint8_t*)0x7fff001fefe5 = t274;
    *(uint8_t*)0x7fff001fefe4 = t275;
    *(uint8_t*)0x7fff001fefe3 = t276;
    *(uint8_t*)0x7fff001fefe2 = t277;
    *(uint8_t*)0x7fff001fefe1 = t278;
    *(uint64_t*)0x7fff001fefe0 = v6832;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6826;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t279;
```

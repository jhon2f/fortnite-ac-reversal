# Devirtualized pseudocode — chain bdll_1803a4424

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a4424` |
| seed | `0x6d3163f4b0502dbd` |
| insns_emulated | `3285` |
| expected_insns | `808` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc2fab8ea65c4be30` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 840 |
| raw mem_writes | 5668 |
| stmts after lifting | 1882 |
| constant-only writes before fold | 1179 |
| constant-only writes after fold  | 1179 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 672 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x4fac92e0864a5b4
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc2fab8ea65c4be32
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2792)
    t2 = (v2824 - v2816)
    t3 = (v2834 + v2826)
    t4 = zext<?>(v3541)
    t5 = (v4816 - v3516)
    t6 = (v4826 + v4818)
    t7 = (v4893 - v4878)
    t8 = (v4909 + v4901)
    t9 = (v4828 - v4878)
   t10 = (v4878 + v3516)
   t11 = (v4957 + v4949)
   t12 = (v4990 - v4992)
   t13 = (v5012 - v5019)
   t14 = (v5029 + v5021)
   t15 = (v4994 - v5052)
   t16 = (v5068 - v5019)
   t17 = (v5019 + v5048)
   t18 = (v5070 - v5048)
   t19 = (v5180 ^ v4992)
   t20 = (v5195 - v5197)
   t21 = (v5188 - v5213)
   t22 = (v5235 - v5213)
   t23 = (v5242 - v5229)
   t24 = (v5258 + v5250)
   t25 = (v5199 - v5268)
   t26 = zext<?>(v5284)
   t27 = (v5285 - v5213)
   t28 = (v5213 + v5229)
   t29 = (v5287 - v5229)
   t30 = (v5406 - v5399)
   t31 = (v5416 + v5408)
   t32 = (v5428 + v5476)
   t33 = (v5581 ^ v5573)
   t34 = -(v5583)
   t35 = (v5633 + v5645)
   t36 = (v6414 - v6446)
   t37 = (v6448 + v6439)
   t38 = (v5635 - v5645)
   t39 = zext<?>(v6980)
   t40 = (v6985 * v6983)
   t41 = (v6991 >> 0x20)
   t42 = (v7000 >> 0x3c)
   t43 = (v6993 >> (zext<64>(extract<7:0>(v7002)) & 0x3f))
   t44 = (v7009 ^ v6987)
   t45 = (v7016 * v6983)
   t46 = (v7023 ^ v6978)
   t47 = zext<?>(v7034)
   t48 = zext<?>(v7039)
   t49 = (v7049 * v7027)
   t50 = (v7055 ^ v7051)
   t51 = (v7057 * v7047)
   t52 = (v7068 * v7027)
   t53 = (v7074 ^ v7070)
   t54 = ((v7089 == 0) ? v7064 : v7076)
   t55 = (v7106 * v7027)
   t56 = -(v7108)
   t57 = (v7124 * v7027)
   t58 = -(v7126)
   t59 = (v7142 * v7027)
   t60 = -(v7144)
   t61 = (v7160 * v7027)
   t62 = (v7166 ^ v6978)
   t63 = (v7168 ^ v7162)
   t64 = (v7182 * v7027)
   t65 = (v7188 - v7184)
   t66 = extract<63:56>(v2059)
   t67 = extract<55:48>(v2059)
   t68 = extract<47:40>(v2059)
   t69 = extract<39:32>(v2059)
   t70 = extract<31:24>(v2059)
   t71 = extract<23:16>(v2059)
   t72 = extract<15:8>(v2059)
   t73 = extract<63:56>(v2050)
   t74 = extract<55:48>(v2050)
   t75 = extract<47:40>(v2050)
   t76 = extract<39:32>(v2050)
   t77 = extract<31:24>(v2050)
   t78 = extract<23:16>(v2050)
   t79 = extract<15:8>(v2050)
   t80 = extract<63:56>(v2056)
   t81 = extract<55:48>(v2056)
   t82 = extract<47:40>(v2056)
   t83 = extract<39:32>(v2056)
   t84 = extract<31:24>(v2056)
   t85 = extract<23:16>(v2056)
   t86 = extract<15:8>(v2056)
   t87 = extract<63:56>(v2048)
   t88 = extract<55:48>(v2048)
   t89 = extract<47:40>(v2048)
   t90 = extract<39:32>(v2048)
   t91 = extract<31:24>(v2048)
   t92 = extract<23:16>(v2048)
   t93 = extract<15:8>(v2048)
   t94 = extract<63:56>(v2049)
   t95 = extract<55:48>(v2049)
   t96 = extract<47:40>(v2049)
   t97 = extract<39:32>(v2049)
   t98 = extract<31:24>(v2049)
   t99 = extract<23:16>(v2049)
  t100 = extract<15:8>(v2049)
  t101 = extract<63:56>(v2055)
  t102 = extract<55:48>(v2055)
  t103 = extract<47:40>(v2055)
  t104 = extract<39:32>(v2055)
  t105 = extract<31:24>(v2055)
  t106 = extract<23:16>(v2055)
  t107 = extract<15:8>(v2055)
  t108 = extract<63:56>(v2054)
  t109 = extract<55:48>(v2054)
  t110 = extract<47:40>(v2054)
  t111 = extract<39:32>(v2054)
  t112 = extract<31:24>(v2054)
  t113 = extract<23:16>(v2054)
  t114 = extract<15:8>(v2054)
  t115 = extract<63:56>(v2051)
  t116 = extract<55:48>(v2051)
  t117 = extract<47:40>(v2051)
  t118 = extract<39:32>(v2051)
  t119 = extract<31:24>(v2051)
  t120 = extract<23:16>(v2051)
  t121 = extract<15:8>(v2051)
  t122 = extract<63:56>(v2247)
  t123 = extract<55:48>(v2247)
  t124 = extract<47:40>(v2247)
  t125 = extract<39:32>(v2247)
  t126 = extract<31:24>(v2247)
  t127 = extract<23:16>(v2247)
  t128 = extract<15:8>(v2247)
  t129 = extract<63:56>(v2058)
  t130 = extract<55:48>(v2058)
  t131 = extract<47:40>(v2058)
  t132 = extract<39:32>(v2058)
  t133 = extract<31:24>(v2058)
  t134 = extract<23:16>(v2058)
  t135 = extract<15:8>(v2058)
  t136 = extract<63:56>(v2053)
  t137 = extract<55:48>(v2053)
  t138 = extract<47:40>(v2053)
  t139 = extract<39:32>(v2053)
  t140 = extract<31:24>(v2053)
  t141 = extract<23:16>(v2053)
  t142 = extract<15:8>(v2053)
  t143 = extract<63:56>(v2057)
  t144 = extract<55:48>(v2057)
  t145 = extract<47:40>(v2057)
  t146 = extract<39:32>(v2057)
  t147 = extract<31:24>(v2057)
  t148 = extract<23:16>(v2057)
  t149 = extract<15:8>(v2057)
  t150 = extract<63:56>(v2792)
  t151 = extract<55:48>(v2792)
  t152 = extract<47:40>(v2792)
  t153 = extract<39:32>(v2792)
  t154 = extract<31:24>(v2792)
  t155 = extract<23:16>(v2792)
  t156 = extract<15:8>(v2792)
  t157 = extract<63:56>(v2920)
  t158 = extract<55:48>(v2920)
  t159 = extract<47:40>(v2920)
  t160 = extract<39:32>(v2920)
  t161 = extract<31:24>(v2920)
  t162 = extract<23:16>(v2920)
  t163 = extract<15:8>(v2920)
  t164 = (0x3c940a47 * extract<31:0>(v2057))
  t165 = extract<63:56>(v3542)
  t166 = extract<55:48>(v3542)
  t167 = extract<47:40>(v3542)
  t168 = extract<39:32>(v3542)
  t169 = extract<31:24>(v3541)
  t170 = extract<23:16>(v3541)
  t171 = extract<15:8>(v3541)
  t172 = extract<63:56>(v4971)
  t173 = extract<55:48>(v4971)
  t174 = extract<47:40>(v4971)
  t175 = extract<39:32>(v4971)
  t176 = extract<31:24>(v4971)
  t177 = extract<23:16>(v4971)
  t178 = extract<15:8>(v4971)
  t179 = extract<31:0>(v2792)
  t180 = extract<63:56>(v5480)
  t181 = extract<55:48>(v5480)
  t182 = extract<47:40>(v5480)
  t183 = extract<39:32>(v5480)
  t184 = extract<31:24>(v5480)
  t185 = extract<23:16>(v5480)
  t186 = extract<15:8>(v5480)
  t187 = extract<63:56>(v5645)
  t188 = extract<55:48>(v5645)
  t189 = extract<47:40>(v5645)
  t190 = extract<39:32>(v5645)
  t191 = extract<31:24>(v5645)
  t192 = extract<23:16>(v5645)
  t193 = extract<15:8>(v5645)
  t194 = extract<63:56>(v5660)
  t195 = extract<55:48>(v5660)
  t196 = extract<47:40>(v5660)
  t197 = extract<39:32>(v5660)
  t198 = extract<31:24>(v5660)
  t199 = extract<23:16>(v5660)
  t200 = extract<15:8>(v5660)
  t201 = extract<63:56>(v6345)
  t202 = extract<55:48>(v6345)
  t203 = extract<47:40>(v6345)
  t204 = extract<39:32>(v6345)
  t205 = extract<31:24>(v6345)
  t206 = extract<23:16>(v6345)
  t207 = extract<15:8>(v6345)
  t208 = extract<63:56>(v5159)
  t209 = extract<55:48>(v5159)
  t210 = extract<47:40>(v5159)
  t211 = extract<39:32>(v5159)
  t212 = extract<31:24>(v5159)
  t213 = extract<23:16>(v5159)
  t214 = extract<15:8>(v5159)
  t215 = extract<63:56>(v5389)
  t216 = extract<55:48>(v5389)
  t217 = extract<47:40>(v5389)
  t218 = extract<39:32>(v5389)
  t219 = extract<31:24>(v5389)
  t220 = extract<23:16>(v5389)
  t221 = extract<15:8>(v5389)
  t222 = extract<63:56>(v6380)
  t223 = extract<55:48>(v6380)
  t224 = extract<47:40>(v6380)
  t225 = extract<39:32>(v6380)
  t226 = extract<31:24>(v6380)
  t227 = extract<23:16>(v6380)
  t228 = extract<15:8>(v6380)
  t229 = extract<63:56>(v6500)
  t230 = extract<55:48>(v6500)
  t231 = extract<47:40>(v6500)
  t232 = extract<39:32>(v6500)
  t233 = extract<31:24>(v6500)
  t234 = extract<23:16>(v6500)
  t235 = extract<15:8>(v6500)
  t236 = extract<63:56>(v6858)
  t237 = extract<55:48>(v6858)
  t238 = extract<47:40>(v6858)
  t239 = extract<39:32>(v6858)
  t240 = extract<31:24>(v6858)
  t241 = extract<23:16>(v6858)
  t242 = extract<15:8>(v6858)
  t243 = extract<63:56>(v6874)
  t244 = extract<55:48>(v6874)
  t245 = extract<47:40>(v6874)
  t246 = extract<39:32>(v6874)
  t247 = extract<31:24>(v6874)
  t248 = extract<23:16>(v6874)
  t249 = extract<15:8>(v6874)
  t250 = extract<63:56>(v6832)
  t251 = extract<55:48>(v6832)
  t252 = extract<47:40>(v6832)
  t253 = extract<39:32>(v6832)
  t254 = extract<31:24>(v6832)
  t255 = extract<23:16>(v6832)
  t256 = extract<15:8>(v6832)
  t257 = extract<63:56>(v6888)
  t258 = extract<55:48>(v6888)
  t259 = extract<47:40>(v6888)
  t260 = extract<39:32>(v6888)
  t261 = extract<31:24>(v6888)
  t262 = extract<23:16>(v6888)
  t263 = extract<15:8>(v6888)
  t264 = extract<63:56>(v6866)
  t265 = extract<55:48>(v6866)
  t266 = extract<47:40>(v6866)
  t267 = extract<39:32>(v6866)
  t268 = extract<31:24>(v6866)
  t269 = extract<23:16>(v6866)
  t270 = extract<15:8>(v6866)
  t271 = extract<31:0>(v6846)
  t272 = (extract<31:0>(v7027) * 0x678a5e12)
  t273 = (v7034 ^ v6980)
  t274 = (v7039 - 0x1967ac6f)
  t275 = extract<63:56>(v7091)
  t276 = extract<55:48>(v7091)
  t277 = extract<47:40>(v7091)
  t278 = extract<39:32>(v7091)
  t279 = extract<31:24>(v7091)
  t280 = extract<23:16>(v7091)
  t281 = extract<15:8>(v7091)
  t282 = extract<7:0>(v7184)
  t283 = (0x2 * extract<7:0>(v7184))
  t284 = (0x3 * extract<7:0>(v7184))
  t285 = (0x4 * extract<7:0>(v7184))
  t286 = (0x5 * extract<7:0>(v7184))
  t287 = (0x6 * extract<7:0>(v7184))
  t288 = (0x7 * extract<7:0>(v7184))
  t289 = (0x8 * extract<7:0>(v7184))
  t290 = (0x9 * extract<7:0>(v7184))
  t291 = (0xa * extract<7:0>(v7184))
  t292 = (0xb * extract<7:0>(v7184))
  t293 = (0xc * extract<7:0>(v7184))
  t294 = (0xd * extract<7:0>(v7184))
  t295 = (0xe * extract<7:0>(v7184))
  t296 = (0xf * extract<7:0>(v7184))
  t297 = (0x10 * extract<7:0>(v7184))
  t298 = (0x11 * extract<7:0>(v7184))
  t299 = (0x12 * extract<7:0>(v7184))
  t300 = (0x13 * extract<7:0>(v7184))
  t301 = (0x14 * extract<7:0>(v7184))
  t302 = (0x15 * extract<7:0>(v7184))
  t303 = (0x16 * extract<7:0>(v7184))
  t304 = (0x17 * extract<7:0>(v7184))
  t305 = (0x18 * extract<7:0>(v7184))
  t306 = (0x19 * extract<7:0>(v7184))
  t307 = (0x1a * extract<7:0>(v7184))
  t308 = (0x1b * extract<7:0>(v7184))
  t309 = (0x1c * extract<7:0>(v7184))
  t310 = (0x1d * extract<7:0>(v7184))
  t311 = (0x1e * extract<7:0>(v7184))
  t312 = (0x1f * extract<7:0>(v7184))
  t313 = (0x20 * extract<7:0>(v7184))
  t314 = (0x21 * extract<7:0>(v7184))
  t315 = (0x22 * extract<7:0>(v7184))
  t316 = (0x23 * extract<7:0>(v7184))
  t317 = (0x24 * extract<7:0>(v7184))
  t318 = (0x25 * extract<7:0>(v7184))
  t319 = (0x26 * extract<7:0>(v7184))
  t320 = (0x27 * extract<7:0>(v7184))
  t321 = (0x28 * extract<7:0>(v7184))
  t322 = (0x29 * extract<7:0>(v7184))
  t323 = (0x2a * extract<7:0>(v7184))
  t324 = (0x2b * extract<7:0>(v7184))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c9d1c8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18070e9a1: mov rbp, rsp
    rbp = v2770;

    // 0x18070e9ab: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18070e9b7: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18070e9cc: add rcx, rax
    rcx = t1;

    // 0x18070e9d6: sub rax, rcx
    rax = t2;

    // 0x18070e9e3: add rdi, rax
    rdi = t3;

    // 0x18070ea0a: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18070ea40: add rax, rcx
    rax = v2816;

    // 0x18070ea6b: mov r11, rsi
    r11 = v2874;

    // 0x18070ea6e: xor r11, r10
    r11 = v2950;

    // 0x18070ea75: mov rcx, r11
    rcx = v2961;

    // 0x18070ea7c: mov rdi, r11
    rdi = v2961;

    // 0x18070eaa1: mov r10, rsi
    r10 = v2874;

    // 0x18070eaa4: xor r10, r9
    r10 = v3020;

    // 0x18070eaab: mov rcx, r10
    rcx = v3031;

    // 0x18070eab2: mov r11, r10
    r11 = v3031;

    // 0x18070eadd: mov r11, rsi
    r11 = v2874;

    // 0x18070eae0: xor r11, r9
    r11 = v3087;

    // 0x18070eae7: mov rcx, r11
    rcx = v3098;

    // 0x18070eaee: mov r14, r11
    r14 = v3098;

    // 0x18070eb23: mov r11, rsi
    r11 = v2874;

    // 0x18070eb26: xor r11, r10
    r11 = v3170;

    // 0x18070eb2d: mov rcx, r11
    rcx = v3181;

    // 0x18070eb34: mov r14, r11
    r14 = v3181;

    // 0x18070eb64: mov r11, rsi
    r11 = v2874;

    // 0x18070eb67: xor r11, r10
    r11 = v3247;

    // 0x18070eb6e: mov rcx, r11
    rcx = v3258;

    // 0x18070eb75: mov r14, r11
    r14 = v3258;

    // 0x18070eba3: mov r10, rsi
    r10 = v2874;

    // 0x18070eba6: xor r10, r11
    r10 = v3322;

    // 0x18070ebad: mov rcx, r10
    rcx = v3333;

    // 0x18070ebb4: mov rdi, r10
    rdi = v3333;

    // 0x18070ebcb: mov r15, rsi
    r15 = v2874;

    // 0x18070ebce: xor r15, r14
    r15 = v3369;

    // 0x18070ebd5: mov rcx, r15
    rcx = v3380;

    // 0x18070ebdc: mov r10, r15
    r10 = v3380;

    // 0x18070ebfe: mov r14, rsi
    r14 = v2874;

    // 0x18070ec01: xor r14, r11
    r14 = v3431;

    // 0x18070ec08: mov rcx, r14
    rcx = v3442;

    // 0x18070ec0f: mov r15, r14
    r15 = v3442;

    // 0x18070ec63: imul r11d, dword ptr [r12 + 0x178]
    r11 = t4;

    // 0x18070ec82: add rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18070eca5: sub r11, r9
    r11 = v3617;

    // 0x18070eca8: imul r11, rax
    r11 = v3619;

    // 0x18070ecc1: mov r12, rsi
    r12 = v2874;

    // 0x18070ecc4: xor r12, r15
    r12 = v3640;

    // 0x18070eccb: mov rcx, r12
    rcx = v3662;

    // 0x18070ecd2: mov r13, r12
    r13 = v3662;

    // 0x18070ed05: mov r15, rsi
    r15 = v2874;

    // 0x18070ed08: xor r15, r14
    r15 = v3735;

    // 0x18070ed0f: mov rcx, r15
    rcx = v3746;

    // 0x18070ed16: mov rdx, r15
    rdx = v3746;

    // 0x18070ed3a: add r11, r9
    r11 = v3627;

    // 0x18070ed3d: mov rcx, rdx
    rcx = v3806;

    // 0x18070ed54: add r9, r11
    r9 = v3824;

    // 0x18070ed61: mov rbx, rsi
    rbx = v2874;

    // 0x18070ed64: xor rbx, r10
    rbx = v3864;

    // 0x18070ed6b: mov rcx, rbx
    rcx = v3875;

    // 0x18070ed72: mov r11, rbx
    r11 = v3875;

    // 0x18070ed86: mov r15, rsi
    r15 = v2874;

    // 0x18070ed89: xor r15, r14
    r15 = v3904;

    // 0x18070ed90: mov rcx, r15
    rcx = v3915;

    // 0x18070ed97: mov r12, r15
    r12 = v3915;

    // 0x18070edc9: mov r14, rsi
    r14 = v2874;

    // 0x18070edcc: xor r14, r10
    r14 = v3982;

    // 0x18070edd3: mov rcx, r14
    rcx = v3993;

    // 0x18070edda: mov r15, r14
    r15 = v3993;

    // 0x18070edfb: mov rdx, r8
    rdx = v2805;

    // 0x18070ee31: mov r15, rsi
    r15 = v2874;

    // 0x18070ee34: xor r15, r14
    r15 = v4098;

    // 0x18070ee3b: mov rcx, r15
    rcx = v4109;

    // 0x18070ee42: mov r12, r15
    r12 = v4109;

    // 0x18070ee49: shr r12, cl
    r12 = v4124;

    // 0x18070ee81: mov rbx, rsi
    rbx = v2874;

    // 0x18070ee84: xor rbx, r8
    rbx = v4197;

    // 0x18070ee8b: mov rcx, rbx
    rcx = v4208;

    // 0x18070ee92: mov r14, rbx
    r14 = v4208;

    // 0x18070eea9: sub r14, r10
    r14 = v4255;

    // 0x18070eedb: mov r15, rsi
    r15 = v2874;

    // 0x18070eede: xor r15, r11
    r15 = v4308;

    // 0x18070eee5: mov rcx, r15
    rcx = v4319;

    // 0x18070eeec: mov r14, r15
    r14 = v4319;

    // 0x18070ef07: mov r12, rsi
    r12 = v2874;

    // 0x18070ef0a: xor r12, r15
    r12 = v4359;

    // 0x18070ef11: mov rcx, r12
    rcx = v4370;

    // 0x18070ef18: mov r11, r12
    r11 = v4370;

    // 0x18070ef36: mov r12, rsi
    r12 = v2874;

    // 0x18070ef39: xor r12, r15
    r12 = v4417;

    // 0x18070ef40: mov rcx, r12
    rcx = v4428;

    // 0x18070ef47: mov r13, r12
    r13 = v4428;

    // 0x18070ef7f: add r14, r9
    r14 = v3856;

    // 0x18070efac: mov rdx, rsi
    rdx = v2874;

    // 0x18070efb3: xor rdx, r13
    rdx = v4548;

    // 0x18070efba: mov rcx, rdx
    rcx = v4570;

    // 0x18070efc1: mov rax, rdx
    rax = v4570;

    // 0x18070eff0: mov r12, rdx
    r12 = v4645;

    // 0x18070effd: xor rsi, rax
    rsi = v4654;

    // 0x18070f004: mov rcx, rsi
    rcx = v4663;

    // 0x18070f00b: mov rbx, rsi
    rbx = v4663;

    // 0x18070f022: sub rbx, r10
    rbx = v4710;

    // 0x18070f025: sub rbx, r8
    rbx = v4718;

    // 0x18070f028: sub rbx, r15
    rbx = v4726;

    // 0x18070f038: mov r11, qword ptr [rbp - 0x28]
    r11 = v2673;

    // 0x18070f03c: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x18070f049: add r14, r15
    r14 = v4767;

    // 0x18070f05d: add rcx, rax
    rcx = v4785;

    // 0x18070f064: mov rax, qword ptr [r11 + 0x38]
    rax = v2050;

    // 0x18070f068: sub rax, rdi
    rax = t5;

    // 0x18070f075: add rcx, rax
    rcx = t6;

    // 0x18070f078: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4049;

    // 0x18070f089: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4179;

    // 0x18070f08d: or rax, rbx
    rax = v4851;

    // 0x18070f094: imul rax, rcx
    rax = v4828;

    // 0x18070f0a5: mov r14, rsi
    r14 = v4836;

    // 0x18070f0ab: sub rdx, rax
    rdx = t7;

    // 0x18070f0b8: add rsi, rdx
    rsi = t8;

    // 0x18070f0bb: sub rcx, rax
    rcx = t9;

    // 0x18070f0be: add rax, rdi
    rax = t10;

    // 0x18070f0c1: mov r13, qword ptr [rbp - 0x10]
    r13 = v4522;

    // 0x18070f0c9: sub rcx, rsi
    rcx = v4919;

    // 0x18070f0cc: add rax, rsi
    rax = v4927;

    // 0x18070f0d9: add rdx, rax
    rdx = t11;

    // 0x18070f0e0: add rdx, rcx
    rdx = v4959;

    // 0x18070f0e7: mov r15, qword ptr [r11 + 0x78]
    r15 = v2048;

    // 0x18070f0eb: mov rsi, qword ptr [r11 + 0xa0]
    rsi = v2055;

    // 0x18070f0f2: sub r15, rsi
    r15 = t12;

    // 0x18070f0f5: mov r9, qword ptr [rbp - 0x60]
    r9 = v3287;

    // 0x18070f0f9: mov rax, r9
    rax = v5002;

    // 0x18070f10d: lea rdx, [rax + rsi]
    rdx = v4992;

    // 0x18070f111: sub rcx, rdx
    rcx = t13;

    // 0x18070f11e: add r8, rcx
    r8 = t14;

    // 0x18070f121: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3777;

    // 0x18070f125: or rdi, qword ptr [rbp - 0x38]
    rdi = v3599;

    // 0x18070f129: imul r8, rdi
    r8 = v5031;

    // 0x18070f12d: add rax, r8
    rax = v5048;

    // 0x18070f130: sub r15, rax
    r15 = t15;

    // 0x18070f133: mov rax, qword ptr [r11 + 0xb8]
    rax = v2054;

    // 0x18070f13a: sub rax, rdx
    rax = t16;

    // 0x18070f13d: add rdx, r8
    rdx = t17;

    // 0x18070f140: sub rax, r8
    rax = t18;

    // 0x18070f143: mov rcx, rbx
    rcx = v4858;

    // 0x18070f146: mov r10, qword ptr [rbp - 0x50]
    r10 = v4072;

    // 0x18070f14a: or rcx, r10
    rcx = v5096;

    // 0x18070f14d: mov r8, r15
    r8 = v5060;

    // 0x18070f154: add rdx, r8
    rdx = v5078;

    // 0x18070f157: sub rax, r8
    rax = v5086;

    // 0x18070f15a: sub r15, r8
    r15 = v5060;

    // 0x18070f161: add rdx, rax
    rdx = v5111;

    // 0x18070f164: sub r15, rax
    r15 = v5127;

    // 0x18070f16b: add r15, rdx
    r15 = v5139;

    // 0x18070f178: mov r13, r14
    r13 = v4891;

    // 0x18070f18b: xor r8, rsi
    r8 = t19;

    // 0x18070f18e: mov r14, qword ptr [r11 + 0x80]
    r14 = v2049;

    // 0x18070f195: mov rsi, qword ptr [r11 + 0xf0]
    rsi = v2247;

    // 0x18070f19c: sub r14, rsi
    r14 = t20;

    // 0x18070f19f: mov rax, r9
    rax = v5002;

    // 0x18070f1a6: add rsi, rax
    rsi = v5197;

    // 0x18070f1a9: sub r8, rsi
    r8 = t21;

    // 0x18070f1ac: imul r8, rdi
    r8 = v5221;

    // 0x18070f1bd: sub rdx, rsi
    rdx = t22;

    // 0x18070f1c0: sub rdx, r8
    rdx = t23;

    // 0x18070f1cd: add rdi, rdx
    rdi = t24;

    // 0x18070f1d0: add rax, r8
    rax = v5229;

    // 0x18070f1d3: sub r14, rax
    r14 = t25;

    // 0x18070f1d6: mov eax, dword ptr [rbp - 0x20]
    rax = t26;

    // 0x18070f1d9: sub rax, rsi
    rax = t27;

    // 0x18070f1dc: lea rdx, [rsi + r8]
    rdx = t28;

    // 0x18070f1e0: sub rax, r8
    rax = t29;

    // 0x18070f1e7: add rdx, rdi
    rdx = v5295;

    // 0x18070f1ea: sub r14, rdi
    r14 = v5276;

    // 0x18070f1ed: sub rax, rdi
    rax = v5297;

    // 0x18070f1f0: mov rsi, r14
    rsi = v5317;

    // 0x18070f1f7: add rdx, rsi
    rdx = v5309;

    // 0x18070f1fa: sub rax, rsi
    rax = v5325;

    // 0x18070f1fd: sub r14, rsi
    r14 = v5317;

    // 0x18070f200: mov r10, qword ptr [rbp - 0x10]
    r10 = v4522;

    // 0x18070f208: add rdx, rax
    rdx = v5339;

    // 0x18070f20b: sub r14, rax
    r14 = v5355;

    // 0x18070f212: add r14, rdx
    r14 = v5369;

    // 0x18070f222: mov rdx, qword ptr [r11 + 0xc8]
    rdx = v2051;

    // 0x18070f229: sub rdx, rax
    rdx = t30;

    // 0x18070f236: add rsi, rdx
    rsi = t31;

    // 0x18070f246: mov rdx, r10
    rdx = v5363;

    // 0x18070f249: or rdx, r12
    rdx = v4652;

    // 0x18070f250: mov rbx, qword ptr [rbp - 8]
    rbx = v4860;

    // 0x18070f254: or rdx, rbx
    rdx = v5456;

    // 0x18070f25b: imul rsi, rdx
    rsi = v5418;

    // 0x18070f25f: add r8, rsi
    r8 = t32;

    // 0x18070f266: or r10, qword ptr [rbp - 0x38]
    r10 = v3599;

    // 0x18070f26a: or r10, r9
    r10 = v5499;

    // 0x18070f26d: or r10, qword ptr [rbp - 0x30]
    r10 = v5506;

    // 0x18070f271: or r10, rcx
    r10 = v5513;

    // 0x18070f27b: mov r9, qword ptr [rbp - 0x18]
    r9 = v2874;

    // 0x18070f282: mov rcx, rdx
    rcx = v5527;

    // 0x18070f285: sub rcx, rax
    rcx = v5533;

    // 0x18070f288: or r10, r12
    r10 = v5520;

    // 0x18070f28b: imul r10, rcx
    r10 = v5535;

    // 0x18070f28f: add r10, rax
    r10 = v5550;

    // 0x18070f2ac: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3542;

    // 0x18070f2b0: xor rdi, rcx
    rdi = t33;

    // 0x18070f2b3: mov rax, r9
    rax = v5529;

    // 0x18070f2bd: mov r11, r9
    r11 = v5529;

    // 0x18070f2d1: mov rax, rdi
    rax = v5583;

    // 0x18070f2d4: sub r11, rdi
    r11 = t34;

    // 0x18070f2d7: mov rdi, rbx
    rdi = v5456;

    // 0x18070f2da: imul rdi, r11
    rdi = v5635;

    // 0x18070f2e2: add rax, rdi
    rax = t35;

    // 0x18070f2fd: mov rax, rdx
    rax = v5527;

    // 0x18070f349: mov r8, r9
    r8 = v5740;

    // 0x18070f374: or rcx, rax
    rcx = v5901;

    // 0x18070f392: mov rax, rcx
    rax = v5924;

    // 0x18070f398: mov rdi, rax
    rdi = v5935;

    // 0x18070f39b: mov r8, rdx
    r8 = v5936;

    // 0x18070f3b6: mov rax, rsi
    rax = v5917;

    // 0x18070f3bc: mov r13, rax
    r13 = v5968;

    // 0x18070f3bf: mov r9, rdx
    r9 = v5969;

    // 0x18070f3cb: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x18070f3e4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2920;

    // 0x18070f3eb: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2990;

    // 0x18070f41f: mov r8, r13
    r8 = v5985;

    // 0x18070f42b: mov rcx, r13
    rcx = v5985;

    // 0x18070f461: mov rax, r13
    rax = v5985;

    // 0x18070f49f: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x18070f4a3: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4797;

    // 0x18070f4ab: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4971;

    // 0x18070f4c1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5480;

    // 0x18070f4ef: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5660;

    // 0x18070f4f3: sub rsi, rcx
    rsi = t36;

    // 0x18070f4f6: add rsi, rax
    rsi = t37;

    // 0x18070f4f9: sub r11, qword ptr [rbp - 8]
    r11 = t38;

    // 0x18070f4fd: mov r9, qword ptr [rbp - 0x10]
    r9 = v4522;

    // 0x18070f505: add rcx, rsi
    rcx = v6446;

    // 0x18070f508: sub r11, rsi
    r11 = v6464;

    // 0x18070f50b: mov r10, qword ptr [rbp - 0x70]
    r10 = v4652;

    // 0x18070f513: add r11, rcx
    r11 = v6478;

    // 0x18070f52c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6003;

    // 0x18070f540: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6540;

    // 0x18070f596: add rax, rcx
    rax = v6616;

    // 0x18070f599: imul rax, qword ptr [rbp - 0x38]
    rax = v6618;

    // 0x18070f5b3: sub rcx, rdx
    rcx = v6630;

    // 0x18070f5c8: sub rcx, rsi
    rcx = v6652;

    // 0x18070f5dd: sub rcx, rdi
    rcx = v6674;

    // 0x18070f5f1: sub rcx, r8
    rcx = v6696;

    // 0x18070f60c: add rax, rdx
    rax = v6740;

    // 0x18070f60f: add rax, rsi
    rax = v6748;

    // 0x18070f612: add rax, rdi
    rax = v6756;

    // 0x18070f615: add rax, r8
    rax = v6764;

    // 0x18070f618: add rax, r9
    rax = v6772;

    // 0x18070f632: pop rbp
    rbp = v2057;

    // 0x1803c66d0: mov rsp, r12
    rsp = v6330;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6345;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5159;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5389;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6380;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5554;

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
    rax = v6500;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6562;

    // 0x1801a1e36: mov rsi, rdx
    rsi = v6848;

    // 0x1801a1e39: mov eax, ecx
    rax = t39;

    // 0x1801a1e45: mov r8, rsi
    r8 = v6978;

    // 0x1801a1e48: imul r8, rdx
    r8 = t40;

    // 0x1801a1e4c: mov r14, r8
    r14 = v6987;

    // 0x1801a1e4f: shr r14, 0x20
    r14 = t41;

    // 0x1801a1e53: mov rcx, r8
    rcx = v6987;

    // 0x1801a1e56: shr rcx, 0x3c
    rcx = t42;

    // 0x1801a1e5a: shr r14, cl
    r14 = t43;

    // 0x1801a1e5d: xor r14, r8
    r14 = t44;

    // 0x1801a1e60: imul r14, rdx
    r14 = t45;

    // 0x1801a1e64: xor r14, rsi
    r14 = t46;

    // 0x1801a1e67: imul ecx, r14d, 0x678a5e12
    rcx = t47;

    // 0x1801a1e6e: xor ecx, eax
    rcx = t48;

    // 0x1801a1e70: mov eax, eax
    rax = t39;

    // 0x1801a1e7c: imul rdx, r14
    rdx = t49;

    // 0x1801a1e8a: xor r8, rdx
    r8 = t50;

    // 0x1801a1e8d: imul r8, rax
    r8 = t51;

    // 0x1801a1e9b: imul rax, r14
    rax = t52;

    // 0x1801a1ea9: xor rdx, rax
    rdx = t53;

    // 0x1801a1eb2: cmovne rdx, r8
    rdx = t54;

    // 0x1801a1eb6: lea rdi, [rsp + 0x28]
    rdi = 0x7fff001fefc8;

    // 0x1801a1ec8: imul rax, r14
    rax = t55;

    // 0x1801a1ed3: neg rax
    rax = t56;

    // 0x1801a1ed6: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a1ee4: imul rax, r14
    rax = t57;

    // 0x1801a1eef: neg rax
    rax = t58;

    // 0x1801a1ef2: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801a1f00: imul rax, r14
    rax = t59;

    // 0x1801a1f0b: neg rax
    rax = t60;

    // 0x1801a1f0e: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801a1f1c: imul rax, r14
    rax = t61;

    // 0x1801a1f2a: xor r8, rsi
    r8 = t62;

    // 0x1801a1f2d: xor r8, rax
    r8 = t63;

    // 0x1801a1f3a: imul rax, r14
    rax = t64;

    // 0x1801a1f45: sub r9, rax
    r9 = t65;

    // 0x1801a1f48: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t66;
    *(uint8_t*)0x7fff001fee4e = t67;
    *(uint8_t*)0x7fff001fee4d = t68;
    *(uint8_t*)0x7fff001fee4c = t69;
    *(uint8_t*)0x7fff001fee4b = t70;
    *(uint8_t*)0x7fff001fee4a = t71;
    *(uint8_t*)0x7fff001fee49 = t72;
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
    *(uint8_t*)0x7fff001fee7f = t73;
    *(uint8_t*)0x7fff001fee7e = t74;
    *(uint8_t*)0x7fff001fee7d = t75;
    *(uint8_t*)0x7fff001fee7c = t76;
    *(uint8_t*)0x7fff001fee7b = t77;
    *(uint8_t*)0x7fff001fee7a = t78;
    *(uint8_t*)0x7fff001fee79 = t79;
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
    *(uint8_t*)0x7fff001fee27 = t80;
    *(uint8_t*)0x7fff001fee26 = t81;
    *(uint8_t*)0x7fff001fee25 = t82;
    *(uint8_t*)0x7fff001fee24 = t83;
    *(uint8_t*)0x7fff001fee23 = t84;
    *(uint8_t*)0x7fff001fee22 = t85;
    *(uint8_t*)0x7fff001fee21 = t86;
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
    *(uint8_t*)0x7fff001feebf = t87;
    *(uint8_t*)0x7fff001feebe = t88;
    *(uint8_t*)0x7fff001feebd = t89;
    *(uint8_t*)0x7fff001feebc = t90;
    *(uint8_t*)0x7fff001feebb = t91;
    *(uint8_t*)0x7fff001feeba = t92;
    *(uint8_t*)0x7fff001feeb9 = t93;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t94;
    *(uint8_t*)0x7fff001feec6 = t95;
    *(uint8_t*)0x7fff001feec5 = t96;
    *(uint8_t*)0x7fff001feec4 = t97;
    *(uint8_t*)0x7fff001feec3 = t98;
    *(uint8_t*)0x7fff001feec2 = t99;
    *(uint8_t*)0x7fff001feec1 = t100;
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
    *(uint8_t*)0x7fff001feee7 = t101;
    *(uint8_t*)0x7fff001feee6 = t102;
    *(uint8_t*)0x7fff001feee5 = t103;
    *(uint8_t*)0x7fff001feee4 = t104;
    *(uint8_t*)0x7fff001feee3 = t105;
    *(uint8_t*)0x7fff001feee2 = t106;
    *(uint8_t*)0x7fff001feee1 = t107;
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
    *(uint8_t*)0x7fff001feeff = t108;
    *(uint8_t*)0x7fff001feefe = t109;
    *(uint8_t*)0x7fff001feefd = t110;
    *(uint8_t*)0x7fff001feefc = t111;
    *(uint8_t*)0x7fff001feefb = t112;
    *(uint8_t*)0x7fff001feefa = t113;
    *(uint8_t*)0x7fff001feef9 = t114;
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
    *(uint8_t*)0x7fff001fef0f = t115;
    *(uint8_t*)0x7fff001fef0e = t116;
    *(uint8_t*)0x7fff001fef0d = t117;
    *(uint8_t*)0x7fff001fef0c = t118;
    *(uint8_t*)0x7fff001fef0b = t119;
    *(uint8_t*)0x7fff001fef0a = t120;
    *(uint8_t*)0x7fff001fef09 = t121;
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
    *(uint8_t*)0x7fff001fef37 = t122;
    *(uint8_t*)0x7fff001fef36 = t123;
    *(uint8_t*)0x7fff001fef35 = t124;
    *(uint8_t*)0x7fff001fef34 = t125;
    *(uint8_t*)0x7fff001fef33 = t126;
    *(uint8_t*)0x7fff001fef32 = t127;
    *(uint8_t*)0x7fff001fef31 = t128;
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
    *(uint8_t*)0x7fff001fef67 = t129;
    *(uint8_t*)0x7fff001fef66 = t130;
    *(uint8_t*)0x7fff001fef65 = t131;
    *(uint8_t*)0x7fff001fef64 = t132;
    *(uint8_t*)0x7fff001fef63 = t133;
    *(uint8_t*)0x7fff001fef62 = t134;
    *(uint8_t*)0x7fff001fef61 = t135;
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
    *(uint8_t*)0x7fff001fef7f = t136;
    *(uint8_t*)0x7fff001fef7e = t137;
    *(uint8_t*)0x7fff001fef7d = t138;
    *(uint8_t*)0x7fff001fef7c = t139;
    *(uint8_t*)0x7fff001fef7b = t140;
    *(uint8_t*)0x7fff001fef7a = t141;
    *(uint8_t*)0x7fff001fef79 = t142;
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
    *(uint8_t*)0x7fff001fefbf = t143;
    *(uint8_t*)0x7fff001fefbe = t144;
    *(uint8_t*)0x7fff001fefbd = t145;
    *(uint8_t*)0x7fff001fefbc = t146;
    *(uint8_t*)0x7fff001fefbb = t147;
    *(uint8_t*)0x7fff001fefba = t148;
    *(uint8_t*)0x7fff001fefb9 = t149;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a443b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c9d1d9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c9d1ea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18070e9a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t143;
    *(uint8_t*)0x7fff001fee36 = t144;
    *(uint8_t*)0x7fff001fee35 = t145;
    *(uint8_t*)0x7fff001fee34 = t146;
    *(uint8_t*)0x7fff001fee33 = t147;
    *(uint8_t*)0x7fff001fee32 = t148;
    *(uint8_t*)0x7fff001fee31 = t149;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18070e9b3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t150;
    *(uint8_t*)0x7fff001fee16 = t151;
    *(uint8_t*)0x7fff001fee15 = t152;
    *(uint8_t*)0x7fff001fee14 = t153;
    *(uint8_t*)0x7fff001fee13 = t154;
    *(uint8_t*)0x7fff001fee12 = t155;
    *(uint8_t*)0x7fff001fee11 = t156;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x18070e9f0: cmp r8, rax
    *(bytes<0>*)<sym> = 0xccb30f775880d011;

    // 0x18070ea01: cmp r8, rax
    *(bytes<0>*)<sym> = 0xccb30f775880d012;

    // 0x18070ea1e: cmp r8, r9
    *(bytes<0>*)<sym> = 0x71e2e2656bdef6;

    // 0x18070ea2e: cmp r8, r9
    *(bytes<0>*)<sym> = 0x71e2e2656bdef5;

    // 0x18070ea43: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t157;
    *(uint8_t*)0x7fff001fed8e = t158;
    *(uint8_t*)0x7fff001fed8d = t159;
    *(uint8_t*)0x7fff001fed8c = t160;
    *(uint8_t*)0x7fff001fed8b = t161;
    *(uint8_t*)0x7fff001fed8a = t162;
    *(uint8_t*)0x7fff001fed89 = t163;
    *(uint64_t*)0x7fff001fed88 = v2920;

    // 0x18070ea89: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2990;

    // 0x18070eb54: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4c652405431dd28e;

    // 0x18070ec63: imul r11d, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t164;

    // 0x18070ec6c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t165;
    *(uint8_t*)0x7fff001fedf6 = t166;
    *(uint8_t*)0x7fff001fedf5 = t167;
    *(uint8_t*)0x7fff001fedf4 = t168;
    *(uint8_t*)0x7fff001fedf3 = t169;
    *(uint8_t*)0x7fff001fedf2 = t170;
    *(uint8_t*)0x7fff001fedf1 = t171;
    *(uint64_t*)0x7fff001fedf0 = v3542;

    // 0x18070ec7a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3287;

    // 0x18070ec87: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v3574;

    // 0x18070ec97: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3599;

    // 0x18070ecbd: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x18070ecf5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5bf1d41320c4d2e5;

    // 0x18070ed25: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3777;

    // 0x18070ed33: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x81;
    *(uint8_t*)0x7fff001feda6 = 0xe3;
    *(uint8_t*)0x7fff001feda5 = 0xf1;
    *(uint8_t*)0x7fff001feda4 = 0x61;
    *(uint8_t*)0x7fff001feda3 = 0x91;
    *(uint8_t*)0x7fff001feda2 = 0x7b;
    *(uint8_t*)0x7fff001feda1 = 0x67;
    *(uint64_t*)0x7fff001feda0 = v3806;

    // 0x18070ee19: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4072;

    // 0x18070ee63: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7672ec7d85147a8;

    // 0x18070ee73: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4179;

    // 0x18070eec7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x6477a0fde9c28ffa;

    // 0x18070eeca: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x39;
    *(uint8_t*)0x7fff001fedee = 0x3e;
    *(uint8_t*)0x7fff001feded = 0xf3;
    *(uint8_t*)0x7fff001fedec = 0xa5;
    *(uint8_t*)0x7fff001fedeb = 0xc5;
    *(uint8_t*)0x7fff001fedea = 0x17;
    *(uint8_t*)0x7fff001fede9 = 0x92;
    *(uint64_t*)0x7fff001fede8 = v4049;

    // 0x18070ef93: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4522;

    // 0x18070efaf: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2874;

    // 0x18070efe4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf26af7030af4bcbe;

    // 0x18070f03f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x99;
    *(uint8_t*)0x7fff001fedae = 0xe1;
    *(uint8_t*)0x7fff001fedad = 0x21;
    *(uint8_t*)0x7fff001fedac = 0xd1;
    *(uint8_t*)0x7fff001fedab = 0x8f;
    *(uint8_t*)0x7fff001fedaa = 0xb2;
    *(uint8_t*)0x7fff001feda9 = 0xbc;
    *(uint64_t*)0x7fff001feda8 = v4754;

    // 0x18070f060: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x3c;
    *(uint8_t*)0x7fff001fedb6 = 0x5e;
    *(uint8_t*)0x7fff001fedb5 = 0xd8;
    *(uint8_t*)0x7fff001fedb4 = 0x73;
    *(uint8_t*)0x7fff001fedb3 = 0x49;
    *(uint8_t*)0x7fff001fedb2 = 0xd1;
    *(uint8_t*)0x7fff001fedb1 = 0x10;
    *(uint64_t*)0x7fff001fedb0 = v4797;

    // 0x18070f090: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4860;

    // 0x18070f0e3: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t172;
    *(uint8_t*)0x7fff001fedbe = t173;
    *(uint8_t*)0x7fff001fedbd = t174;
    *(uint8_t*)0x7fff001fedbc = t175;
    *(uint8_t*)0x7fff001fedbb = t176;
    *(uint8_t*)0x7fff001fedba = t177;
    *(uint8_t*)0x7fff001fedb9 = t178;
    *(uint64_t*)0x7fff001fedb8 = v4971;

    // 0x18070f1d6: mov eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t179;

    // 0x18070f24c: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4652;

    // 0x18070f257: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5458;

    // 0x18070f262: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t180;
    *(uint8_t*)0x7fff001fedce = t181;
    *(uint8_t*)0x7fff001fedcd = t182;
    *(uint8_t*)0x7fff001fedcc = t183;
    *(uint8_t*)0x7fff001fedcb = t184;
    *(uint8_t*)0x7fff001fedca = t185;
    *(uint8_t*)0x7fff001fedc9 = t186;
    *(uint64_t*)0x7fff001fedc8 = v5480;

    // 0x18070f2de: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t187;
    *(uint8_t*)0x7fff001fee2e = t188;
    *(uint8_t*)0x7fff001fee2d = t189;
    *(uint8_t*)0x7fff001fee2c = t190;
    *(uint8_t*)0x7fff001fee2b = t191;
    *(uint8_t*)0x7fff001fee2a = t192;
    *(uint8_t*)0x7fff001fee29 = t193;
    *(uint64_t*)0x7fff001fee28 = v5645;

    // 0x18070f2e5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t194;
    *(uint8_t*)0x7fff001fedf6 = t195;
    *(uint8_t*)0x7fff001fedf5 = t196;
    *(uint8_t*)0x7fff001fedf4 = t197;
    *(uint8_t*)0x7fff001fedf3 = t198;
    *(uint8_t*)0x7fff001fedf2 = t199;
    *(uint8_t*)0x7fff001fedf1 = t200;
    *(uint64_t*)0x7fff001fedf0 = v5660;

    // 0x18070f308: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070f355: cmp edi, esi
    *(bytes<0>*)<sym> = 0x30000;

    // 0x18070f35a: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070f3d6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6003;

    // 0x18070f3f2: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x0;
    *(uint8_t*)0x6b = 0x0;
    *(uint8_t*)0x6a = 0x0;
    *(uint8_t*)0x69 = 0x0;
    *(uint64_t*)0x68 = v6020;

    // 0x18070f43b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xf7e00000;

    // 0x18070f441: cmp edi, eax
    *(bytes<0>*)<sym> = 0x4710862;

    // 0x18070f484: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1eff1fe0;

    // 0x18070f490: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xfeff1fe0;

    // 0x18070f49c: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x18817874;

    // 0x18070f4a7: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x3c;
    *(uint8_t*)0x7fff001fee46 = 0x5e;
    *(uint8_t*)0x7fff001fee45 = 0xd8;
    *(uint8_t*)0x7fff001fee44 = 0x73;
    *(uint8_t*)0x7fff001fee43 = 0x49;
    *(uint8_t*)0x7fff001fee42 = 0xd1;
    *(uint8_t*)0x7fff001fee41 = 0x10;
    *(uint64_t*)0x7fff001fee40 = v6332;

    // 0x18070f4af: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t201;
    *(uint8_t*)0x7fff001fee7e = t202;
    *(uint8_t*)0x7fff001fee7d = t203;
    *(uint8_t*)0x7fff001fee7c = t204;
    *(uint8_t*)0x7fff001fee7b = t205;
    *(uint8_t*)0x7fff001fee7a = t206;
    *(uint8_t*)0x7fff001fee79 = t207;
    *(uint64_t*)0x7fff001fee78 = v6345;

    // 0x18070f4b4: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t208;
    *(uint8_t*)0x7fff001feebe = t209;
    *(uint8_t*)0x7fff001feebd = t210;
    *(uint8_t*)0x7fff001feebc = t211;
    *(uint8_t*)0x7fff001feebb = t212;
    *(uint8_t*)0x7fff001feeba = t213;
    *(uint8_t*)0x7fff001feeb9 = t214;
    *(uint64_t*)0x7fff001feeb8 = v5159;

    // 0x18070f4b9: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t215;
    *(uint8_t*)0x7fff001feec6 = t216;
    *(uint8_t*)0x7fff001feec5 = t217;
    *(uint8_t*)0x7fff001feec4 = t218;
    *(uint8_t*)0x7fff001feec3 = t219;
    *(uint8_t*)0x7fff001feec2 = t220;
    *(uint8_t*)0x7fff001feec1 = t221;
    *(uint64_t*)0x7fff001feec0 = v5389;

    // 0x18070f4c5: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t222;
    *(uint8_t*)0x7fff001fef0e = t223;
    *(uint8_t*)0x7fff001fef0d = t224;
    *(uint8_t*)0x7fff001fef0c = t225;
    *(uint8_t*)0x7fff001fef0b = t226;
    *(uint8_t*)0x7fff001fef0a = t227;
    *(uint8_t*)0x7fff001fef09 = t228;
    *(uint64_t*)0x7fff001fef08 = v6380;

    // 0x18070f4cf: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5554;

    // 0x18070f516: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
    *(uint64_t*)0x7fff001fefb0 = v6500;

    // 0x18070f555: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v6562;

    // 0x18070f575: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6591;

    // 0x1803c66d3: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x1803c66d8;

    // 0x1803c66e0: call 0x1801a1e2c
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x66;
    *(uint64_t*)0x7fff001feff8 = 0x1803c66e5;

    // 0x1801a1e2c: push r14
    *(uint8_t*)0x7fff001feff7 = t236;
    *(uint8_t*)0x7fff001feff6 = t237;
    *(uint8_t*)0x7fff001feff5 = t238;
    *(uint8_t*)0x7fff001feff4 = t239;
    *(uint8_t*)0x7fff001feff3 = t240;
    *(uint8_t*)0x7fff001feff2 = t241;
    *(uint8_t*)0x7fff001feff1 = t242;
    *(uint64_t*)0x7fff001feff0 = v6858;

    // 0x1801a1e2e: push rsi
    *(uint8_t*)0x7fff001fefef = t243;
    *(uint8_t*)0x7fff001fefee = t244;
    *(uint8_t*)0x7fff001fefed = t245;
    *(uint8_t*)0x7fff001fefec = t246;
    *(uint8_t*)0x7fff001fefeb = t247;
    *(uint8_t*)0x7fff001fefea = t248;
    *(uint8_t*)0x7fff001fefe9 = t249;
    *(uint64_t*)0x7fff001fefe8 = v6874;

    // 0x1801a1e2f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t250;
    *(uint8_t*)0x7fff001fefe6 = t251;
    *(uint8_t*)0x7fff001fefe5 = t252;
    *(uint8_t*)0x7fff001fefe4 = t253;
    *(uint8_t*)0x7fff001fefe3 = t254;
    *(uint8_t*)0x7fff001fefe2 = t255;
    *(uint8_t*)0x7fff001fefe1 = t256;
    *(uint64_t*)0x7fff001fefe0 = v6832;

    // 0x1801a1e30: push rbp
    *(uint8_t*)0x7fff001fefdf = t257;
    *(uint8_t*)0x7fff001fefde = t258;
    *(uint8_t*)0x7fff001fefdd = t259;
    *(uint8_t*)0x7fff001fefdc = t260;
    *(uint8_t*)0x7fff001fefdb = t261;
    *(uint8_t*)0x7fff001fefda = t262;
    *(uint8_t*)0x7fff001fefd9 = t263;
    *(uint64_t*)0x7fff001fefd8 = v6888;

    // 0x1801a1e31: push rbx
    *(uint8_t*)0x7fff001fefd7 = t264;
    *(uint8_t*)0x7fff001fefd6 = t265;
    *(uint8_t*)0x7fff001fefd5 = t266;
    *(uint8_t*)0x7fff001fefd4 = t267;
    *(uint8_t*)0x7fff001fefd3 = t268;
    *(uint8_t*)0x7fff001fefd2 = t269;
    *(uint8_t*)0x7fff001fefd1 = t270;
    *(uint64_t*)0x7fff001fefd0 = v6866;

    // 0x1801a1e39: mov eax, ecx
    *(bytes<0>*)<sym> = t271;

    // 0x1801a1e67: imul ecx, r14d, 0x678a5e12
    *(bytes<0>*)<sym> = t272;

    // 0x1801a1e6e: xor ecx, eax
    *(bytes<0>*)<sym> = t273;

    // 0x1801a1eac: cmp ecx, 0x1967ac6f
    *(bytes<0>*)<sym> = t274;

    // 0x1801a1ebb: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fefcf = t275;
    *(uint8_t*)0x7fff001fefce = t276;
    *(uint8_t*)0x7fff001fefcd = t277;
    *(uint8_t*)0x7fff001fefcc = t278;
    *(uint8_t*)0x7fff001fefcb = t279;
    *(uint8_t*)0x7fff001fefca = t280;
    *(uint8_t*)0x7fff001fefc9 = t281;
    *(uint64_t*)0x7fff001fefc8 = v7091;

    // 0x1801a1f48: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x1a;
    *(uint8_t*)0x7fff001fef99 = 0x1f;
    *(uint64_t*)0x7fff001fef98 = 0x1801a1f4b;

    // 0xc2fab8ea65c4abca: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t282;
    *(uint8_t*)0x4fac92e0864a5b4 = t282;

    // 0xc2fab8ea65c4abcc: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t283;
    *(uint8_t*)0x4fac92e0864a5b4 = t283;

    // 0xc2fab8ea65c4abce: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t284;
    *(uint8_t*)0x4fac92e0864a5b4 = t284;

    // 0xc2fab8ea65c4abd0: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t285;
    *(uint8_t*)0x4fac92e0864a5b4 = t285;

    // 0xc2fab8ea65c4abd2: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t286;
    *(uint8_t*)0x4fac92e0864a5b4 = t286;

    // 0xc2fab8ea65c4abd4: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t287;
    *(uint8_t*)0x4fac92e0864a5b4 = t287;

    // 0xc2fab8ea65c4abd6: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t288;
    *(uint8_t*)0x4fac92e0864a5b4 = t288;

    // 0xc2fab8ea65c4abd8: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t289;
    *(uint8_t*)0x4fac92e0864a5b4 = t289;

    // 0xc2fab8ea65c4abda: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t290;
    *(uint8_t*)0x4fac92e0864a5b4 = t290;

    // 0xc2fab8ea65c4abdc: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t291;
    *(uint8_t*)0x4fac92e0864a5b4 = t291;

    // 0xc2fab8ea65c4abde: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t292;
    *(uint8_t*)0x4fac92e0864a5b4 = t292;

    // 0xc2fab8ea65c4abe0: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t293;
    *(uint8_t*)0x4fac92e0864a5b4 = t293;

    // 0xc2fab8ea65c4abe2: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t294;
    *(uint8_t*)0x4fac92e0864a5b4 = t294;

    // 0xc2fab8ea65c4abe4: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t295;
    *(uint8_t*)0x4fac92e0864a5b4 = t295;

    // 0xc2fab8ea65c4abe6: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t296;
    *(uint8_t*)0x4fac92e0864a5b4 = t296;

    // 0xc2fab8ea65c4abe8: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t297;
    *(uint8_t*)0x4fac92e0864a5b4 = t297;

    // 0xc2fab8ea65c4abea: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t298;
    *(uint8_t*)0x4fac92e0864a5b4 = t298;

    // 0xc2fab8ea65c4abec: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t299;
    *(uint8_t*)0x4fac92e0864a5b4 = t299;

    // 0xc2fab8ea65c4abee: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t300;
    *(uint8_t*)0x4fac92e0864a5b4 = t300;

    // 0xc2fab8ea65c4abf0: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t301;
    *(uint8_t*)0x4fac92e0864a5b4 = t301;

    // 0xc2fab8ea65c4abf2: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t302;
    *(uint8_t*)0x4fac92e0864a5b4 = t302;

    // 0xc2fab8ea65c4abf4: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t303;
    *(uint8_t*)0x4fac92e0864a5b4 = t303;

    // 0xc2fab8ea65c4abf6: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t304;
    *(uint8_t*)0x4fac92e0864a5b4 = t304;

    // 0xc2fab8ea65c4abf8: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t305;
    *(uint8_t*)0x4fac92e0864a5b4 = t305;

    // 0xc2fab8ea65c4abfa: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t306;
    *(uint8_t*)0x4fac92e0864a5b4 = t306;

    // 0xc2fab8ea65c4abfc: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t307;
    *(uint8_t*)0x4fac92e0864a5b4 = t307;

    // 0xc2fab8ea65c4abfe: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t308;
    *(uint8_t*)0x4fac92e0864a5b4 = t308;

    // 0xc2fab8ea65c4ac00: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t309;
    *(uint8_t*)0x4fac92e0864a5b4 = t309;

    // 0xc2fab8ea65c4ac02: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t310;
    *(uint8_t*)0x4fac92e0864a5b4 = t310;

    // 0xc2fab8ea65c4ac04: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t311;
    *(uint8_t*)0x4fac92e0864a5b4 = t311;

    // 0xc2fab8ea65c4ac06: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t312;
    *(uint8_t*)0x4fac92e0864a5b4 = t312;

    // 0xc2fab8ea65c4ac08: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t313;
    *(uint8_t*)0x4fac92e0864a5b4 = t313;

    // 0xc2fab8ea65c4ac0a: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t314;
    *(uint8_t*)0x4fac92e0864a5b4 = t314;

    // 0xc2fab8ea65c4ac0c: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t315;
    *(uint8_t*)0x4fac92e0864a5b4 = t315;

    // 0xc2fab8ea65c4ac0e: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t316;
    *(uint8_t*)0x4fac92e0864a5b4 = t316;

    // 0xc2fab8ea65c4ac10: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t317;
    *(uint8_t*)0x4fac92e0864a5b4 = t317;

    // 0xc2fab8ea65c4ac12: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t318;
    *(uint8_t*)0x4fac92e0864a5b4 = t318;

    // 0xc2fab8ea65c4ac14: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t319;
    *(uint8_t*)0x4fac92e0864a5b4 = t319;

    // 0xc2fab8ea65c4ac16: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t320;
    *(uint8_t*)0x4fac92e0864a5b4 = t320;

    // 0xc2fab8ea65c4ac18: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t321;
    *(uint8_t*)0x4fac92e0864a5b4 = t321;

    // 0xc2fab8ea65c4ac1a: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t322;
    *(uint8_t*)0x4fac92e0864a5b4 = t322;

    // 0xc2fab8ea65c4ac1c: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t323;
    *(uint8_t*)0x4fac92e0864a5b4 = t323;

    // 0xc2fab8ea65c4ac1e: add byte ptr [rax], al
    *(uint8_t*)0x4fac92e0864a5b4 = t324;
    *(uint8_t*)0x4fac92e0864a5b4 = t324;
```

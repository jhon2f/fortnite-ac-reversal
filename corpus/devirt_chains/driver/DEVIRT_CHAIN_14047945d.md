# Devirtualized pseudocode — chain driver_14047945d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047945d` |
| seed | `0x9f3205126a87cd4c` |
| insns_emulated | `3289` |
| expected_insns | `621` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f327433` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 601 |
| raw mem_writes | 6078 |
| stmts after lifting | 1551 |
| constant-only writes before fold | 924 |
| constant-only writes after fold  | 924 |
| byte-stores coalesced | 79 |
| stmts killed by DCE | 434 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f327435
```

## CSE common sub-expressions

```
    t1 = (v3968 ^ v3966)
    t2 = (v3970 * v3966)
    t3 = (v3981 >> 0x3c)
    t4 = (v3990 >> 0x20)
    t5 = (v3992 >> (zext<64>(extract<7:0>(v3983)) & 0x3f))
    t6 = (v4008 ^ v4006)
    t7 = (v4010 * v4006)
    t8 = (v4021 >> 0x3c)
    t9 = (v4030 >> 0x20)
   t10 = (v4032 >> (zext<64>(extract<7:0>(v4023)) & 0x3f))
   t11 = (v3999 ^ v3977)
   t12 = (v4046 * v3966)
   t13 = (v4039 ^ v4017)
   t14 = (v4057 * v4006)
   t15 = (v4064 ^ v4053)
   t16 = (v4075 ^ v4068)
   t17 = (v4086 ^ v4084)
   t18 = (v4099 * v4084)
   t19 = (v4110 >> 0x3c)
   t20 = (v4119 >> 0x20)
   t21 = (v4121 >> (zext<64>(extract<7:0>(v4112)) & 0x3f))
   t22 = (v4128 ^ v4106)
   t23 = (v4135 * v4084)
   t24 = (v4142 ^ v4053)
   t25 = (v4153 ^ v4146)
   t26 = (v4155 | v4077)
   t27 = concat(extract<63:8>(v4068), ((v4178 == 1) ? 0x1 : 0x0))
   t28 = (v4184 ^ v4182)
   t29 = (v4186 * v4182)
   t30 = (v4197 >> 0x3c)
   t31 = (v4206 >> 0x20)
   t32 = (v4208 >> (zext<64>(extract<7:0>(v4199)) & 0x3f))
   t33 = concat(extract<63:8>(v4068), (((v4178 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v4215 ^ v4193)
   t35 = (v4229 * v4182)
   t36 = (v4236 ^ v4053)
   t37 = concat(0x0, ((v4255 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4262)
   t39 = zext<?>(v4265)
   t40 = (v4319 | v4266)
   t41 = (v4344 * v4326)
   t42 = (v4398 + v4346)
   t43 = (v4408 * v2055)
   t44 = (v4908 ^ v4906)
   t45 = (v4910 * v4906)
   t46 = (v4921 >> 0x3c)
   t47 = (v4930 >> 0x20)
   t48 = (v4932 >> (zext<64>(extract<7:0>(v4923)) & 0x3f))
   t49 = (v4939 ^ v4917)
   t50 = (v4964 * v4906)
   t51 = (v4971 ^ v4053)
   t52 = (v4975 - v4874)
   t53 = (v4994 - v4982)
   t54 = (v5010 + v5002)
   t55 = (v5012 * v5054)
   t56 = (v5046 + v5056)
   t57 = zext<?>(v5079)
   t58 = zext<?>(v5082)
   t59 = zext<?>(v5090)
   t60 = (0x2d3264de + v4722)
   t61 = (v5099 - v5091)
   t62 = (v5113 & v5111)
   t63 = (v5101 & v5111)
   t64 = (v5103 & v5111)
   t65 = (v5136 >> 0x22)
   t66 = (v5145 >> 0x21)
   t67 = zext<?>(v5154)
   t68 = concat(0x0, (((~(v5171) & ~(v5175)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v5179)
   t70 = zext<?>(v5195)
   t71 = zext<?>(v5204)
   t72 = zext<?>(v5213)
   t73 = (v5214 << 0x22)
   t74 = (v5222 | v5129)
   t75 = (v5337 * v5344)
   t76 = -(v5229)
   t77 = (v5346 + v5350)
   t78 = (v5350 + v5344)
   t79 = (v5382 + v5390)
   t80 = (v5366 - v5390)
   t81 = (v5374 - v5390)
   t82 = (v5394 + v5420)
   t83 = (v5410 - v5420)
   t84 = (v5432 * v5054)
   t85 = (v5442 + v5424)
   t86 = (v4722 - v5229)
   t87 = (v5490 - v5488)
   t88 = (v5492 * v5500)
   t89 = (v5506 * v5480)
   t90 = (v5513 + v5229)
   t91 = (v5609 * v5440)
   t92 = (v5627 + v5635)
   t93 = (v5502 + v5488)
   t94 = (v5778 * v5440)
   t95 = (v5798 + v5786)
   t96 = (v5814 + v5806)
   t97 = (v5816 + v5060)
   t98 = extract<63:56>(v2048)
   t99 = extract<55:48>(v2048)
  t100 = extract<47:40>(v2048)
  t101 = extract<39:32>(v2048)
  t102 = extract<31:24>(v2048)
  t103 = extract<23:16>(v2048)
  t104 = extract<15:8>(v2048)
  t105 = extract<63:56>(v2050)
  t106 = extract<55:48>(v2050)
  t107 = extract<47:40>(v2050)
  t108 = extract<39:32>(v2050)
  t109 = extract<31:24>(v2050)
  t110 = extract<23:16>(v2050)
  t111 = extract<15:8>(v2050)
  t112 = extract<63:56>(v2054)
  t113 = extract<55:48>(v2054)
  t114 = extract<47:40>(v2054)
  t115 = extract<39:32>(v2054)
  t116 = extract<31:24>(v2054)
  t117 = extract<23:16>(v2054)
  t118 = extract<15:8>(v2054)
  t119 = extract<63:56>(v2058)
  t120 = extract<55:48>(v2058)
  t121 = extract<47:40>(v2058)
  t122 = extract<39:32>(v2058)
  t123 = extract<31:24>(v2058)
  t124 = extract<23:16>(v2058)
  t125 = extract<15:8>(v2058)
  t126 = extract<63:56>(v2056)
  t127 = extract<55:48>(v2056)
  t128 = extract<47:40>(v2056)
  t129 = extract<39:32>(v2056)
  t130 = extract<31:24>(v2056)
  t131 = extract<23:16>(v2056)
  t132 = extract<15:8>(v2056)
  t133 = extract<63:56>(v2051)
  t134 = extract<55:48>(v2051)
  t135 = extract<47:40>(v2051)
  t136 = extract<39:32>(v2051)
  t137 = extract<31:24>(v2051)
  t138 = extract<23:16>(v2051)
  t139 = extract<15:8>(v2051)
  t140 = extract<63:56>(v2053)
  t141 = extract<55:48>(v2053)
  t142 = extract<47:40>(v2053)
  t143 = extract<39:32>(v2053)
  t144 = extract<31:24>(v2053)
  t145 = extract<23:16>(v2053)
  t146 = extract<15:8>(v2053)
  t147 = extract<63:56>(v2055)
  t148 = extract<55:48>(v2055)
  t149 = extract<47:40>(v2055)
  t150 = extract<39:32>(v2055)
  t151 = extract<31:24>(v2055)
  t152 = extract<23:16>(v2055)
  t153 = extract<15:8>(v2055)
  t154 = extract<63:56>(v2057)
  t155 = extract<55:48>(v2057)
  t156 = extract<47:40>(v2057)
  t157 = extract<39:32>(v2057)
  t158 = extract<31:24>(v2057)
  t159 = extract<23:16>(v2057)
  t160 = extract<15:8>(v2057)
  t161 = extract<63:56>(v2403)
  t162 = extract<55:48>(v2403)
  t163 = extract<47:40>(v2403)
  t164 = extract<39:32>(v2403)
  t165 = extract<31:24>(v2403)
  t166 = extract<23:16>(v2403)
  t167 = extract<15:8>(v2403)
  t168 = extract<63:56>(v2059)
  t169 = extract<55:48>(v2059)
  t170 = extract<47:40>(v2059)
  t171 = extract<39:32>(v2059)
  t172 = extract<31:24>(v2059)
  t173 = extract<23:16>(v2059)
  t174 = extract<15:8>(v2059)
  t175 = extract<63:56>(v2049)
  t176 = extract<55:48>(v2049)
  t177 = extract<47:40>(v2049)
  t178 = extract<39:32>(v2049)
  t179 = extract<31:24>(v2049)
  t180 = extract<23:16>(v2049)
  t181 = extract<15:8>(v2049)
  t182 = extract<63:56>(v3964)
  t183 = extract<55:48>(v3964)
  t184 = extract<47:40>(v3964)
  t185 = extract<39:32>(v3964)
  t186 = extract<31:24>(v3964)
  t187 = extract<23:16>(v3964)
  t188 = extract<15:8>(v3964)
  t189 = (v4240 - v4247)
  t190 = (((v4178 == 1) ? 0x1 : 0x0) & 0x1)
  t191 = zext<?>(v4261)
  t192 = (extract<31:0>(v4259) & v4262)
  t193 = extract<63:56>(v4266)
  t194 = extract<55:48>(v4266)
  t195 = extract<47:40>(v4266)
  t196 = extract<39:32>(v4266)
  t197 = extract<31:24>(v4265)
  t198 = extract<23:16>(v4265)
  t199 = extract<15:8>(v4265)
  t200 = extract<63:56>(v4326)
  t201 = extract<55:48>(v4326)
  t202 = extract<47:40>(v4326)
  t203 = extract<39:32>(v4326)
  t204 = extract<31:24>(v4326)
  t205 = extract<23:16>(v4326)
  t206 = extract<15:8>(v4326)
  t207 = extract<63:56>(v4610)
  t208 = extract<55:48>(v4610)
  t209 = extract<47:40>(v4610)
  t210 = extract<39:32>(v4610)
  t211 = extract<31:24>(v4610)
  t212 = extract<23:16>(v4610)
  t213 = extract<15:8>(v4610)
  t214 = extract<63:56>(v4709)
  t215 = extract<55:48>(v4709)
  t216 = extract<47:40>(v4709)
  t217 = extract<39:32>(v4709)
  t218 = extract<31:24>(v4709)
  t219 = extract<23:16>(v4709)
  t220 = extract<15:8>(v4709)
  t221 = extract<63:56>(v4724)
  t222 = extract<55:48>(v4724)
  t223 = extract<47:40>(v4724)
  t224 = extract<39:32>(v4724)
  t225 = extract<31:24>(v4724)
  t226 = extract<23:16>(v4724)
  t227 = extract<15:8>(v4724)
  t228 = extract<63:56>(v5060)
  t229 = extract<55:48>(v5060)
  t230 = extract<47:40>(v5060)
  t231 = extract<39:32>(v5060)
  t232 = extract<31:24>(v5060)
  t233 = extract<23:16>(v5060)
  t234 = extract<15:8>(v5060)
  t235 = extract<31:0>(v4722)
  t236 = (v5079 & 0x2d3264de)
  t237 = (v5082 + v5082)
  t238 = (extract<31:0>(v5147) & 0x20d88802)
  t239 = (v5129 - v5122)
  t240 = (extract<31:0>(v5177) | v5154)
  t241 = (v5122 - v5115)
  t242 = (extract<31:0>(v5138) + zext<?>(v5189))
  t243 = (v5195 - v5179)
  t244 = (v5204 + 0x106c4401)
  t245 = extract<63:56>(v5456)
  t246 = extract<55:48>(v5456)
  t247 = extract<47:40>(v5456)
  t248 = extract<39:32>(v5456)
  t249 = extract<31:24>(v5456)
  t250 = extract<23:16>(v5456)
  t251 = extract<15:8>(v5456)
  t252 = extract<63:56>(v5446)
  t253 = extract<55:48>(v5446)
  t254 = extract<47:40>(v5446)
  t255 = extract<39:32>(v5446)
  t256 = extract<31:24>(v5446)
  t257 = extract<23:16>(v5446)
  t258 = extract<15:8>(v5446)
  t259 = extract<63:56>(v5517)
  t260 = extract<55:48>(v5517)
  t261 = extract<47:40>(v5517)
  t262 = extract<39:32>(v5517)
  t263 = extract<31:24>(v5517)
  t264 = extract<23:16>(v5517)
  t265 = extract<15:8>(v5517)
  t266 = extract<63:56>(v5639)
  t267 = extract<55:48>(v5639)
  t268 = extract<47:40>(v5639)
  t269 = extract<39:32>(v5639)
  t270 = extract<31:24>(v5639)
  t271 = extract<23:16>(v5639)
  t272 = extract<15:8>(v5639)
  t273 = extract<63:56>(v5658)
  t274 = extract<55:48>(v5658)
  t275 = extract<47:40>(v5658)
  t276 = extract<39:32>(v5658)
  t277 = extract<31:24>(v5658)
  t278 = extract<23:16>(v5658)
  t279 = extract<15:8>(v5658)
  t280 = extract<63:56>(v5671)
  t281 = extract<55:48>(v5671)
  t282 = extract<47:40>(v5671)
  t283 = extract<39:32>(v5671)
  t284 = extract<31:24>(v5671)
  t285 = extract<23:16>(v5671)
  t286 = extract<15:8>(v5671)
  t287 = extract<7:0>(v5892)
  t288 = (0x2 * extract<7:0>(v5892))
  t289 = (0x3 * extract<7:0>(v5892))
  t290 = (0x4 * extract<7:0>(v5892))
  t291 = (0x5 * extract<7:0>(v5892))
  t292 = (0x6 * extract<7:0>(v5892))
  t293 = (0x7 * extract<7:0>(v5892))
  t294 = (0x8 * extract<7:0>(v5892))
  t295 = (0x9 * extract<7:0>(v5892))
  t296 = (0xa * extract<7:0>(v5892))
  t297 = (0xb * extract<7:0>(v5892))
  t298 = (0xc * extract<7:0>(v5892))
  t299 = (0xd * extract<7:0>(v5892))
  t300 = (0xe * extract<7:0>(v5892))
  t301 = (0xf * extract<7:0>(v5892))
  t302 = (0x10 * extract<7:0>(v5892))
  t303 = (0x11 * extract<7:0>(v5892))
  t304 = (0x12 * extract<7:0>(v5892))
  t305 = (0x13 * extract<7:0>(v5892))
  t306 = (0x14 * extract<7:0>(v5892))
  t307 = (0x15 * extract<7:0>(v5892))
  t308 = (0x16 * extract<7:0>(v5892))
  t309 = (0x17 * extract<7:0>(v5892))
  t310 = (0x18 * extract<7:0>(v5892))
  t311 = (0x19 * extract<7:0>(v5892))
  t312 = (0x1a * extract<7:0>(v5892))
  t313 = (0x1b * extract<7:0>(v5892))
  t314 = (0x1c * extract<7:0>(v5892))
  t315 = (0x1d * extract<7:0>(v5892))
  t316 = (0x1e * extract<7:0>(v5892))
  t317 = (0x1f * extract<7:0>(v5892))
  t318 = (0x20 * extract<7:0>(v5892))
  t319 = (0x21 * extract<7:0>(v5892))
  t320 = (0x22 * extract<7:0>(v5892))
  t321 = (0x23 * extract<7:0>(v5892))
  t322 = (0x24 * extract<7:0>(v5892))
  t323 = (0x25 * extract<7:0>(v5892))
  t324 = (0x26 * extract<7:0>(v5892))
  t325 = (0x27 * extract<7:0>(v5892))
  t326 = (0x28 * extract<7:0>(v5892))
  t327 = (0x29 * extract<7:0>(v5892))
  t328 = (0x2a * extract<7:0>(v5892))
  t329 = (0x2b * extract<7:0>(v5892))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f03369: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140deb8bc: mov rbp, rsp
    rbp = v2770;

    // 0x140deb8c6: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140deb8ed: mov rdi, rdx
    rdi = v2820;

    // 0x140deb8f4: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140deb91a: imul rdx, rdi
    rdx = v2868;

    // 0x140deb931: mov r9, rdi
    r9 = v2897;

    // 0x140deb938: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140deb94d: mov r11, rsi
    r11 = v2792;

    // 0x140deb967: imul rsi, r9
    rsi = v2954;

    // 0x140deb97d: mov r8, rdi
    r8 = v2912;

    // 0x140deb984: mov r9, rdi
    r9 = v2912;

    // 0x140deb9a3: mov rax, r10
    rax = v3054;

    // 0x140deb9b1: mov rdi, rbx
    rdi = v3067;

    // 0x140deb9b8: add rdi, rcx
    rdi = v3025;

    // 0x140deb9bb: mov r13, rdi
    r13 = v3080;

    // 0x140deb9be: add rdi, rax
    rdi = v3060;

    // 0x140deb9db: mov r15, rdi
    r15 = v3090;

    // 0x140deba0c: mov r14, r15
    r14 = v3118;

    // 0x140deba57: add r8, rax
    r8 = v3295;

    // 0x140deba5e: mov rax, qword ptr [rbp - 0x28]
    rax = v2912;

    // 0x140deba6d: add rax, rbx
    rax = v3311;

    // 0x140deba70: add rax, r8
    rax = v3303;

    // 0x140deba77: add r10, rax
    r10 = v3339;

    // 0x140deba7a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2673;

    // 0x140deba9e: mov r9, r8
    r9 = v3400;

    // 0x140debad8: mov rdx, qword ptr [rbx + 0xc0]
    rdx = v2390;

    // 0x140debb19: mov r13, qword ptr [rbp - 0x18]
    r13 = v2897;

    // 0x140debb1d: imul rcx, r13
    rcx = v3607;

    // 0x140debb3f: mov r8, qword ptr [rbp - 0x28]
    r8 = v2912;

    // 0x140debb43: mov rsi, r8
    rsi = v3652;

    // 0x140debb46: xor rsi, rdx
    rsi = v3650;

    // 0x140debb4d: mov rcx, rsi
    rcx = v3663;

    // 0x140debb54: mov rax, rsi
    rax = v3663;

    // 0x140debb68: mov r9, r8
    r9 = v3652;

    // 0x140debb6b: xor r9, rdi
    r9 = v3692;

    // 0x140debb72: mov rcx, r9
    rcx = v3703;

    // 0x140debb79: mov r15, r9
    r15 = v3703;

    // 0x140debbab: mov r9, r8
    r9 = v3652;

    // 0x140debbae: mov rsi, r8
    rsi = v3652;

    // 0x140debbb1: xor rsi, rax
    rsi = v3770;

    // 0x140debbb8: mov rcx, rsi
    rcx = v3783;

    // 0x140debbbf: mov rdi, rsi
    rdi = v3783;

    // 0x140debbe0: mov r10, qword ptr [rbp - 0x20]
    r10 = v2820;

    // 0x140debbe7: mov r8, qword ptr [rbp - 0x48]
    r8 = v2792;

    // 0x140debbfe: mov rdi, r9
    rdi = v3772;

    // 0x140debc01: mov r14, r9
    r14 = v3772;

    // 0x140debc04: xor rdi, rsi
    rdi = v3861;

    // 0x140debc0b: mov rcx, rdi
    rcx = v3874;

    // 0x140debc12: mov r9, rdi
    r9 = v3874;

    // 0x140debc44: mov rdi, rsi
    rdi = v3944;

    // 0x140debc4b: mov r12, qword ptr [rbx + 0x158]
    r12 = v2059;

    // 0x140debc5c: mov rsi, r12
    rsi = v3964;

    // 0x140debc5f: xor rsi, rdx
    rsi = t1;

    // 0x140debc62: imul rsi, rdx
    rsi = t2;

    // 0x140debc66: mov rcx, rsi
    rcx = v3977;

    // 0x140debc69: shr rcx, 0x3c
    rcx = t3;

    // 0x140debc6d: mov r11, rsi
    r11 = v3977;

    // 0x140debc70: shr r11, 0x20
    r11 = t4;

    // 0x140debc74: shr r11, cl
    r11 = t5;

    // 0x140debc81: mov r10, r12
    r10 = v3964;

    // 0x140debc84: xor r10, r9
    r10 = t6;

    // 0x140debc87: imul r10, r9
    r10 = t7;

    // 0x140debc8b: mov rcx, r10
    rcx = v4017;

    // 0x140debc8e: shr rcx, 0x3c
    rcx = t8;

    // 0x140debc92: mov rbx, r10
    rbx = v4017;

    // 0x140debc95: shr rbx, 0x20
    rbx = t9;

    // 0x140debc99: shr rbx, cl
    rbx = t10;

    // 0x140debc9c: xor r11, rsi
    r11 = t11;

    // 0x140debc9f: imul r11, rdx
    r11 = t12;

    // 0x140debca3: xor rbx, r10
    rbx = t13;

    // 0x140debca6: imul rbx, r9
    rbx = t14;

    // 0x140debcaa: xor rbx, r11
    rbx = t15;

    // 0x140debcb7: xor rsi, rbx
    rsi = t16;

    // 0x140debcc4: mov r9, r12
    r9 = v3964;

    // 0x140debccb: xor r9, rdx
    r9 = t17;

    // 0x140debcce: imul r9, rdx
    r9 = t18;

    // 0x140debcd2: mov rcx, r9
    rcx = v4106;

    // 0x140debcd5: shr rcx, 0x3c
    rcx = t19;

    // 0x140debcd9: mov r10, r9
    r10 = v4106;

    // 0x140debcdc: shr r10, 0x20
    r10 = t20;

    // 0x140debce0: shr r10, cl
    r10 = t21;

    // 0x140debce3: xor r10, r9
    r10 = t22;

    // 0x140debce6: imul r10, rdx
    r10 = t23;

    // 0x140debcea: xor r10, r11
    r10 = t24;

    // 0x140debcf7: xor rcx, r10
    rcx = t25;

    // 0x140debcfd: mov r8, r13
    r8 = v3615;

    // 0x140debd03: or rcx, rsi
    rcx = t26;

    // 0x140debd06: sete bl
    rbx = t27;

    // 0x140debd13: mov r9, r12
    r9 = v3964;

    // 0x140debd16: xor r9, rsi
    r9 = t28;

    // 0x140debd19: imul r9, rsi
    r9 = t29;

    // 0x140debd1d: mov rcx, r9
    rcx = v4193;

    // 0x140debd20: shr rcx, 0x3c
    rcx = t30;

    // 0x140debd24: mov r10, r9
    r10 = v4193;

    // 0x140debd27: shr r10, 0x20
    r10 = t31;

    // 0x140debd2b: shr r10, cl
    r10 = t32;

    // 0x140debd2e: and bl, r8b
    rbx = t33;

    // 0x140debd31: xor r10, r9
    r10 = t34;

    // 0x140debd34: imul r10, rsi
    r10 = t35;

    // 0x140debd38: xor r10, r11
    r10 = t36;

    // 0x140debd4d: sete sil
    rsi = t37;

    // 0x140debd51: movzx ecx, bl
    rcx = t38;

    // 0x140debd54: and esi, ecx
    rsi = t39;

    // 0x140debd69: mov rcx, rax
    rcx = v4297;

    // 0x140debd6f: or rcx, rdi
    rcx = v4312;

    // 0x140debd72: or rcx, rsi
    rcx = t40;

    // 0x140debd83: imul rax, rcx
    rax = t41;

    // 0x140debd91: mov rdi, r14
    rdi = v3865;

    // 0x140debda2: mov rsi, r10
    rsi = v4354;

    // 0x140debda5: xor rsi, rdx
    rsi = v4358;

    // 0x140debdac: mov rcx, rsi
    rcx = v4369;

    // 0x140debdb3: mov r9, rsi
    r9 = v4369;

    // 0x140debdc7: add rcx, rax
    rcx = t42;

    // 0x140debdca: mov r8, rcx
    r8 = v4400;

    // 0x140debdd4: mov r13, r9
    r13 = v4417;

    // 0x140debde1: mov rsi, r10
    rsi = v4354;

    // 0x140debde4: xor rsi, rdx
    rsi = v4423;

    // 0x140debdeb: mov rcx, rsi
    rcx = v4434;

    // 0x140debdf2: mov rax, rsi
    rax = v4434;

    // 0x140debe06: mov rbx, r10
    rbx = v4354;

    // 0x140debe09: xor rbx, r9
    rbx = v4463;

    // 0x140debe10: mov rcx, rbx
    rcx = v4474;

    // 0x140debe17: mov r14, rbx
    r14 = v4474;

    // 0x140debe49: mov rsi, r10
    rsi = v4354;

    // 0x140debe4c: xor rsi, rdx
    rsi = v4541;

    // 0x140debe53: mov rcx, rsi
    rcx = v4552;

    // 0x140debe5a: mov rbx, rsi
    rbx = v4552;

    // 0x140debe7b: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x140debe7f: imul r8, qword ptr [r12 + 0x100]
    r8 = t43;

    // 0x140debeaf: xor r10, rbx
    r10 = v4658;

    // 0x140debeb6: mov rcx, r10
    rcx = v4667;

    // 0x140debebd: mov r14, r10
    r14 = v4667;

    // 0x140debec7: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x140debecf: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140debed8: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x140debee0: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x140debef6: mov r8, qword ptr [rbp - 8]
    r8 = v2982;

    // 0x140debefa: mov r12, qword ptr [rbp - 0x70]
    r12 = v3631;

    // 0x140debf2a: mov r14, rdi
    r14 = v4352;

    // 0x140debf2d: xor r14, rbx
    r14 = v4791;

    // 0x140debf34: mov rcx, r14
    rcx = v4802;

    // 0x140debf3b: mov r8, r14
    r8 = v4802;

    // 0x140debf60: sub rsi, rdx
    rsi = v4860;

    // 0x140debf63: imul rsi, qword ptr [rbp - 0x40]
    rsi = v4862;

    // 0x140debf68: add rsi, rdx
    rsi = v4870;

    // 0x140debf6b: mov rcx, r8
    rcx = v4849;

    // 0x140debf8d: mov rax, qword ptr [rbp - 0x20]
    rax = v3964;

    // 0x140debf91: xor rax, rbx
    rax = t44;

    // 0x140debf94: imul rax, rbx
    rax = t45;

    // 0x140debf98: mov rcx, rax
    rcx = v4917;

    // 0x140debf9b: shr rcx, 0x3c
    rcx = t46;

    // 0x140debf9f: mov r14, rax
    r14 = v4917;

    // 0x140debfa2: shr r14, 0x20
    r14 = t47;

    // 0x140debfa6: shr r14, cl
    r14 = t48;

    // 0x140debfb6: sub rcx, rdx
    rcx = v4948;

    // 0x140debfb9: xor r14, rax
    r14 = t49;

    // 0x140debfbc: imul r14, rbx
    r14 = t50;

    // 0x140debfc0: xor r14, r11
    r14 = t51;

    // 0x140debfc3: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4956;

    // 0x140debfc8: sub r14, rsi
    r14 = t52;

    // 0x140debfcb: sub r14, rdx
    r14 = v4986;

    // 0x140debfce: sub r14, rcx
    r14 = t53;

    // 0x140debfdb: add rax, r14
    rax = t54;

    // 0x140debfe2: add rsi, rdx
    rsi = v5020;

    // 0x140debff5: mov r10, qword ptr [rbp - 0x58]
    r10 = v4266;

    // 0x140debff9: imul rax, r10
    rax = t55;

    // 0x140debffd: add rcx, rax
    rcx = t56;

    // 0x140dec004: mov eax, r9d
    rax = t57;

    // 0x140dec007: and eax, 0x2d3264de
    rax = t58;

    // 0x140dec00c: add eax, eax
    rax = t59;

    // 0x140dec00e: lea rsi, [r9 + 0x2d3264de]
    rsi = t60;

    // 0x140dec015: mov rdi, rsi
    rdi = v5099;

    // 0x140dec018: sub rsi, rax
    rsi = t61;

    // 0x140dec025: mov r11, r9
    r11 = v4722;

    // 0x140dec028: and r11, rax
    r11 = t62;

    // 0x140dec02b: and rdi, rax
    rdi = t63;

    // 0x140dec02e: and rsi, rax
    rsi = t64;

    // 0x140dec031: mov rdx, r9
    rdx = v4722;

    // 0x140dec034: shr rdx, 0x22
    rdx = t65;

    // 0x140dec038: mov rax, r9
    rax = v4722;

    // 0x140dec03b: shr rax, 0x21
    rax = t66;

    // 0x140dec03f: and eax, 0x20d88802
    rax = t67;

    // 0x140dec049: seta bl
    rbx = t68;

    // 0x140dec04c: or ebx, eax
    rbx = t69;

    // 0x140dec051: adc edx, 0
    rdx = t70;

    // 0x140dec054: sub edx, ebx
    rdx = t71;

    // 0x140dec056: add edx, 0x106c4401
    rdx = t72;

    // 0x140dec05c: shl rdx, 0x22
    rdx = t73;

    // 0x140dec060: or rdx, rsi
    rdx = t74;

    // 0x140dec074: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4284;

    // 0x140dec078: imul r14, rcx
    r14 = v5249;

    // 0x140dec08f: mov rax, qword ptr [rbp - 0x10]
    rax = v3944;

    // 0x140dec097: or rax, rcx
    rax = v5257;

    // 0x140dec09a: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3400;

    // 0x140dec0a5: add rbx, qword ptr [rbp - 0x98]
    rbx = v3118;

    // 0x140dec0ac: mov rdi, r12
    rdi = v4831;

    // 0x140dec0d2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4709;

    // 0x140dec0d6: imul r11, rcx
    r11 = t75;

    // 0x140dec0da: sub r8, rdx
    r8 = t76;

    // 0x140dec0dd: add r11, r8
    r11 = t77;

    // 0x140dec0e0: add rbx, r8
    rbx = v5350;

    // 0x140dec0e3: add r8, rcx
    r8 = t78;

    // 0x140dec0e6: add rdi, rdx
    rdi = v5229;

    // 0x140dec0e9: imul r11, rax
    r11 = v5358;

    // 0x140dec0ed: add rdi, r11
    rdi = t79;

    // 0x140dec0f0: sub rbx, r11
    rbx = t80;

    // 0x140dec0f3: sub r8, r11
    r8 = t81;

    // 0x140dec0f6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4297;

    // 0x140dec0fa: imul rbx, rsi
    rbx = v5402;

    // 0x140dec0fe: add rdi, rbx
    rdi = t82;

    // 0x140dec101: sub r8, rbx
    r8 = t83;

    // 0x140dec104: mov r13, r10
    r13 = v5054;

    // 0x140dec107: imul r8, r10
    r8 = t84;

    // 0x140dec10b: add r8, rdi
    r8 = t85;

    // 0x140dec10e: mov r10, qword ptr [rbp - 0x30]
    r10 = v2673;

    // 0x140dec112: mov rcx, qword ptr [rbp - 8]
    rcx = v5060;

    // 0x140dec11d: sub r9, rdx
    r9 = t86;

    // 0x140dec120: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3964;

    // 0x140dec124: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4724;

    // 0x140dec128: sub rcx, rbx
    rcx = t87;

    // 0x140dec12b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4326;

    // 0x140dec12f: imul rcx, rdi
    rcx = t88;

    // 0x140dec133: or rdi, r12
    rdi = v5500;

    // 0x140dec136: imul rdi, r9
    rdi = t89;

    // 0x140dec13a: add rdi, rdx
    rdi = t90;

    // 0x140dec152: mov r9, qword ptr [rbp - 0x28]
    r9 = v2912;

    // 0x140dec166: mov r8, rax
    r8 = v5295;

    // 0x140dec169: imul r8, r9
    r8 = v5557;

    // 0x140dec170: mov r11, qword ptr [rbp - 0x90]
    r11 = v3571;

    // 0x140dec180: imul r11, rsi
    r11 = v5589;

    // 0x140dec197: imul r9, r13
    r9 = t91;

    // 0x140dec19b: add rdx, r9
    rdx = t92;

    // 0x140dec1a5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4610;

    // 0x140dec1b0: add rcx, rbx
    rcx = t93;

    // 0x140dec1ba: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4625;

    // 0x140dec1d2: add rdx, r15
    rdx = v5710;

    // 0x140dec1dc: or rax, r12
    rax = v5295;

    // 0x140dec1e9: imul rdx, rax
    rdx = v5744;

    // 0x140dec1fe: imul rcx, rax
    rcx = v5752;

    // 0x140dec20f: imul rax, rsi
    rax = v5766;

    // 0x140dec216: imul rcx, r13
    rcx = t94;

    // 0x140dec224: add rdx, rcx
    rdx = t95;

    // 0x140dec231: add rax, rdx
    rax = t96;

    // 0x140dec234: add rax, qword ptr [rbp - 8]
    rax = t97;

    // 0x140dec238: mov r12, r10
    r12 = v5454;

    // 0x140dec242: pop rbp
    rbp = v2057;

    // 0x1403f3124: mov rsp, r12
    rsp = v5832;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5446;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v5517;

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
    rax = v5639;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5658;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5671;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f3134: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t98;
    *(uint8_t*)0x7fff001fee4e = t99;
    *(uint8_t*)0x7fff001fee4d = t100;
    *(uint8_t*)0x7fff001fee4c = t101;
    *(uint8_t*)0x7fff001fee4b = t102;
    *(uint8_t*)0x7fff001fee4a = t103;
    *(uint8_t*)0x7fff001fee49 = t104;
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
    *(uint8_t*)0x7fff001fee77 = t105;
    *(uint8_t*)0x7fff001fee76 = t106;
    *(uint8_t*)0x7fff001fee75 = t107;
    *(uint8_t*)0x7fff001fee74 = t108;
    *(uint8_t*)0x7fff001fee73 = t109;
    *(uint8_t*)0x7fff001fee72 = t110;
    *(uint8_t*)0x7fff001fee71 = t111;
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
    *(uint8_t*)0x7fff001fee97 = t112;
    *(uint8_t*)0x7fff001fee96 = t113;
    *(uint8_t*)0x7fff001fee95 = t114;
    *(uint8_t*)0x7fff001fee94 = t115;
    *(uint8_t*)0x7fff001fee93 = t116;
    *(uint8_t*)0x7fff001fee92 = t117;
    *(uint8_t*)0x7fff001fee91 = t118;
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
    *(uint8_t*)0x7fff001feecf = t119;
    *(uint8_t*)0x7fff001feece = t120;
    *(uint8_t*)0x7fff001feecd = t121;
    *(uint8_t*)0x7fff001feecc = t122;
    *(uint8_t*)0x7fff001feecb = t123;
    *(uint8_t*)0x7fff001feeca = t124;
    *(uint8_t*)0x7fff001feec9 = t125;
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
    *(uint8_t*)0x7fff001fee27 = t126;
    *(uint8_t*)0x7fff001fee26 = t127;
    *(uint8_t*)0x7fff001fee25 = t128;
    *(uint8_t*)0x7fff001fee24 = t129;
    *(uint8_t*)0x7fff001fee23 = t130;
    *(uint8_t*)0x7fff001fee22 = t131;
    *(uint8_t*)0x7fff001fee21 = t132;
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
    *(uint8_t*)0x7fff001fef2f = t133;
    *(uint8_t*)0x7fff001fef2e = t134;
    *(uint8_t*)0x7fff001fef2d = t135;
    *(uint8_t*)0x7fff001fef2c = t136;
    *(uint8_t*)0x7fff001fef2b = t137;
    *(uint8_t*)0x7fff001fef2a = t138;
    *(uint8_t*)0x7fff001fef29 = t139;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t140;
    *(uint8_t*)0x7fff001fef3e = t141;
    *(uint8_t*)0x7fff001fef3d = t142;
    *(uint8_t*)0x7fff001fef3c = t143;
    *(uint8_t*)0x7fff001fef3b = t144;
    *(uint8_t*)0x7fff001fef3a = t145;
    *(uint8_t*)0x7fff001fef39 = t146;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t147;
    *(uint8_t*)0x7fff001fef46 = t148;
    *(uint8_t*)0x7fff001fef45 = t149;
    *(uint8_t*)0x7fff001fef44 = t150;
    *(uint8_t*)0x7fff001fef43 = t151;
    *(uint8_t*)0x7fff001fef42 = t152;
    *(uint8_t*)0x7fff001fef41 = t153;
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
    *(uint8_t*)0x7fff001fef67 = t154;
    *(uint8_t*)0x7fff001fef66 = t155;
    *(uint8_t*)0x7fff001fef65 = t156;
    *(uint8_t*)0x7fff001fef64 = t157;
    *(uint8_t*)0x7fff001fef63 = t158;
    *(uint8_t*)0x7fff001fef62 = t159;
    *(uint8_t*)0x7fff001fef61 = t160;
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
    *(uint8_t*)0x7fff001fef97 = t161;
    *(uint8_t*)0x7fff001fef96 = t162;
    *(uint8_t*)0x7fff001fef95 = t163;
    *(uint8_t*)0x7fff001fef94 = t164;
    *(uint8_t*)0x7fff001fef93 = t165;
    *(uint8_t*)0x7fff001fef92 = t166;
    *(uint8_t*)0x7fff001fef91 = t167;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t168;
    *(uint8_t*)0x7fff001fef9e = t169;
    *(uint8_t*)0x7fff001fef9d = t170;
    *(uint8_t*)0x7fff001fef9c = t171;
    *(uint8_t*)0x7fff001fef9b = t172;
    *(uint8_t*)0x7fff001fef9a = t173;
    *(uint8_t*)0x7fff001fef99 = t174;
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
    *(uint8_t*)0x7fff001fefb7 = t175;
    *(uint8_t*)0x7fff001fefb6 = t176;
    *(uint8_t*)0x7fff001fefb5 = t177;
    *(uint8_t*)0x7fff001fefb4 = t178;
    *(uint8_t*)0x7fff001fefb3 = t179;
    *(uint8_t*)0x7fff001fefb2 = t180;
    *(uint8_t*)0x7fff001fefb1 = t181;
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

    // 0x140479474: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f0337a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f0338b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140deb8bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t154;
    *(uint8_t*)0x7fff001fee36 = t155;
    *(uint8_t*)0x7fff001fee35 = t156;
    *(uint8_t*)0x7fff001fee34 = t157;
    *(uint8_t*)0x7fff001fee33 = t158;
    *(uint8_t*)0x7fff001fee32 = t159;
    *(uint8_t*)0x7fff001fee31 = t160;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140deb8e7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb71361ccf3eb8178;

    // 0x140deb8f0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x140deb8fc: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x140deb92a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x41e2c73d0813df18;

    // 0x140deb934: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2897;

    // 0x140deb950: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xf6;
    *(uint8_t*)0x7fff001fedee = 0xee;
    *(uint8_t*)0x7fff001feded = 0x93;
    *(uint8_t*)0x7fff001fedec = 0x3f;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x9d;
    *(uint8_t*)0x7fff001fede9 = 0xcd;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x140deb974: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2982;

    // 0x140deb980: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2912;

    // 0x140deb991: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3025;

    // 0x140deba1f: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140deba26: cmp edx, eax
    *(bytes<0>*)<sym> = 0x3325fd7;

    // 0x140deba81: cmp qword ptr [rbp - 0x10], r13
    *(bytes<0>*)<sym> = v3025;

    // 0x140deba89: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3118;

    // 0x140deba90: cmp r15, r13
    *(bytes<0>*)<sym> = v3118;

    // 0x140debaa1: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3400;

    // 0x140debab0: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140debabc: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140debacc: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x2d0190b;

    // 0x140debadf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3534;

    // 0x140debaff: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xeb;
    *(uint8_t*)0x7fff001feda6 = 0x4b;
    *(uint8_t*)0x7fff001feda5 = 0x40;
    *(uint8_t*)0x7fff001feda4 = 0x64;
    *(uint8_t*)0x7fff001feda3 = 0x2f;
    *(uint8_t*)0x7fff001feda2 = 0x32;
    *(uint8_t*)0x7fff001feda1 = 0x5f;
    *(uint64_t*)0x7fff001feda0 = v3571;

    // 0x140debb31: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xeb;
    *(uint8_t*)0x7fff001fedc6 = 0x4b;
    *(uint8_t*)0x7fff001fedc5 = 0x40;
    *(uint8_t*)0x7fff001fedc4 = 0x64;
    *(uint8_t*)0x7fff001fedc3 = 0x2f;
    *(uint8_t*)0x7fff001fedc2 = 0x32;
    *(uint8_t*)0x7fff001fedc1 = 0x5f;
    *(uint64_t*)0x7fff001fedc0 = v3631;

    // 0x140debc33: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2021d8b4b4a26fcb;

    // 0x140debc47: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3944;

    // 0x140debcc7: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t182;
    *(uint8_t*)0x7fff001fee16 = t183;
    *(uint8_t*)0x7fff001fee15 = t184;
    *(uint8_t*)0x7fff001fee14 = t185;
    *(uint8_t*)0x7fff001fee13 = t186;
    *(uint8_t*)0x7fff001fee12 = t187;
    *(uint8_t*)0x7fff001fee11 = t188;
    *(uint64_t*)0x7fff001fee10 = v3964;

    // 0x140debd45: cmp r10, rcx
    *(bytes<0>*)<sym> = t189;

    // 0x140debd51: movzx ecx, bl
    *(bytes<0>*)<sym> = t190;
    *(bytes<0>*)<sym> = t191;

    // 0x140debd54: and esi, ecx
    *(bytes<0>*)<sym> = t192;

    // 0x140debd56: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t193;
    *(uint8_t*)0x7fff001fedde = t194;
    *(uint8_t*)0x7fff001feddd = t195;
    *(uint8_t*)0x7fff001feddc = t196;
    *(uint8_t*)0x7fff001feddb = t197;
    *(uint8_t*)0x7fff001fedda = t198;
    *(uint8_t*)0x7fff001fedd9 = t199;
    *(uint64_t*)0x7fff001fedd8 = v4266;

    // 0x140debd5e: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4284;

    // 0x140debd65: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4297;

    // 0x140debd75: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t200;
    *(uint8_t*)0x7fff001fedb6 = t201;
    *(uint8_t*)0x7fff001fedb5 = t202;
    *(uint8_t*)0x7fff001fedb4 = t203;
    *(uint8_t*)0x7fff001fedb3 = t204;
    *(uint8_t*)0x7fff001fedb2 = t205;
    *(uint8_t*)0x7fff001fedb1 = t206;
    *(uint64_t*)0x7fff001fedb0 = v4326;

    // 0x140debe88: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t207;
    *(uint8_t*)0x7fff001fedbe = t208;
    *(uint8_t*)0x7fff001fedbd = t209;
    *(uint8_t*)0x7fff001fedbc = t210;
    *(uint8_t*)0x7fff001fedbb = t211;
    *(uint8_t*)0x7fff001fedba = t212;
    *(uint8_t*)0x7fff001fedb9 = t213;
    *(uint64_t*)0x7fff001fedb8 = v4610;

    // 0x140debecb: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xf1;
    *(uint8_t*)0x7fff001fedfe = 0xb7;
    *(uint8_t*)0x7fff001fedfd = 0x44;
    *(uint8_t*)0x7fff001fedfc = 0x8b;
    *(uint8_t*)0x7fff001fedfb = 0x2f;
    *(uint8_t*)0x7fff001fedfa = 0xf2;
    *(uint8_t*)0x7fff001fedf9 = 0x57;
    *(uint64_t*)0x7fff001fedf8 = v4696;

    // 0x140debed4: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t214;
    *(uint8_t*)0x7fff001fedd6 = t215;
    *(uint8_t*)0x7fff001fedd5 = t216;
    *(uint8_t*)0x7fff001fedd4 = t217;
    *(uint8_t*)0x7fff001fedd3 = t218;
    *(uint8_t*)0x7fff001fedd2 = t219;
    *(uint8_t*)0x7fff001fedd1 = t220;
    *(uint64_t*)0x7fff001fedd0 = v4709;

    // 0x140debee8: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t221;
    *(uint8_t*)0x7fff001fedce = t222;
    *(uint8_t*)0x7fff001fedcd = t223;
    *(uint8_t*)0x7fff001fedcc = t224;
    *(uint8_t*)0x7fff001fedcb = t225;
    *(uint8_t*)0x7fff001fedca = t226;
    *(uint8_t*)0x7fff001fedc9 = t227;
    *(uint64_t*)0x7fff001fedc8 = v4724;

    // 0x140debefe: mov qword ptr [rcx + r8], r12
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v4741;

    // 0x140debf19: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2d2f58a926b03a8;

    // 0x140dec000: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t228;
    *(uint8_t*)0x7fff001fee2e = t229;
    *(uint8_t*)0x7fff001fee2d = t230;
    *(uint8_t*)0x7fff001fee2c = t231;
    *(uint8_t*)0x7fff001fee2b = t232;
    *(uint8_t*)0x7fff001fee2a = t233;
    *(uint8_t*)0x7fff001fee29 = t234;
    *(uint64_t*)0x7fff001fee28 = v5060;

    // 0x140dec004: mov eax, r9d
    *(bytes<0>*)<sym> = t235;

    // 0x140dec007: and eax, 0x2d3264de
    *(bytes<0>*)<sym> = t236;

    // 0x140dec00c: add eax, eax
    *(bytes<0>*)<sym> = t237;

    // 0x140dec03f: and eax, 0x20d88802
    *(bytes<0>*)<sym> = t238;

    // 0x140dec046: cmp rsi, rdi
    *(bytes<0>*)<sym> = t239;

    // 0x140dec04c: or ebx, eax
    *(bytes<0>*)<sym> = t240;

    // 0x140dec04e: cmp rdi, r11
    *(bytes<0>*)<sym> = t241;

    // 0x140dec051: adc edx, 0
    *(bytes<0>*)<sym> = t242;

    // 0x140dec054: sub edx, ebx
    *(bytes<0>*)<sym> = t243;

    // 0x140dec056: add edx, 0x106c4401
    *(bytes<0>*)<sym> = t244;

    // 0x140dec06d: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x5d;
    *(uint8_t*)0x7fff001fede6 = 0x2e;
    *(uint8_t*)0x7fff001fede5 = 0xe2;
    *(uint8_t*)0x7fff001fede4 = 0x81;
    *(uint8_t*)0x7fff001fede3 = 0x89;
    *(uint8_t*)0x7fff001fede2 = 0x86;
    *(uint8_t*)0x7fff001fede1 = 0x9c;
    *(uint64_t*)0x7fff001fede0 = v4625;

    // 0x140dec116: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t245;
    *(uint8_t*)0x7fff001fee46 = t246;
    *(uint8_t*)0x7fff001fee45 = t247;
    *(uint8_t*)0x7fff001fee44 = t248;
    *(uint8_t*)0x7fff001fee43 = t249;
    *(uint8_t*)0x7fff001fee42 = t250;
    *(uint8_t*)0x7fff001fee41 = t251;
    *(uint64_t*)0x7fff001fee40 = v5456;

    // 0x140dec119: mov qword ptr [r10 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
    *(uint64_t*)0x7fff001fee48 = v5446;

    // 0x140dec13d: mov qword ptr [r10 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
    *(uint64_t*)0x7fff001feec8 = v5517;

    // 0x140dec19e: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t266;
    *(uint8_t*)0x7fff001fef36 = t267;
    *(uint8_t*)0x7fff001fef35 = t268;
    *(uint8_t*)0x7fff001fef34 = t269;
    *(uint8_t*)0x7fff001fef33 = t270;
    *(uint8_t*)0x7fff001fef32 = t271;
    *(uint8_t*)0x7fff001fef31 = t272;
    *(uint64_t*)0x7fff001fef30 = v5639;

    // 0x140dec1a9: mov qword ptr [r10 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t273;
    *(uint8_t*)0x7fff001fef46 = t274;
    *(uint8_t*)0x7fff001fef45 = t275;
    *(uint8_t*)0x7fff001fef44 = t276;
    *(uint8_t*)0x7fff001fef43 = t277;
    *(uint8_t*)0x7fff001fef42 = t278;
    *(uint8_t*)0x7fff001fef41 = t279;
    *(uint64_t*)0x7fff001fef40 = v5658;

    // 0x140dec1b3: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t280;
    *(uint8_t*)0x7fff001fefb6 = t281;
    *(uint8_t*)0x7fff001fefb5 = t282;
    *(uint8_t*)0x7fff001fefb4 = t283;
    *(uint8_t*)0x7fff001fefb3 = t284;
    *(uint8_t*)0x7fff001fefb2 = t285;
    *(uint8_t*)0x7fff001fefb1 = t286;
    *(uint64_t*)0x7fff001fefb0 = v5671;

    // 0x140dec1d5: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa;
    *(uint8_t*)0x7fff001fefde = 0xad;
    *(uint8_t*)0x7fff001fefdd = 0x85;
    *(uint8_t*)0x7fff001fefdc = 0x9f;
    *(uint8_t*)0x7fff001fefdb = 0xe7;
    *(uint8_t*)0x7fff001fefda = 0x47;
    *(uint8_t*)0x7fff001fefd9 = 0x37;
    *(uint64_t*)0x7fff001fefd8 = v5718;

    // 0x1403f3127: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x1403f312c;

    // 0x1403f3134: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x1403f3138;

    // 0xeb4b40642f325fd7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t287;
    *(uint8_t*)0xeb4b40642f325fd7 = t287;

    // 0xeb4b40642f325fd9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t288;
    *(uint8_t*)0xeb4b40642f325fd7 = t288;

    // 0xeb4b40642f325fdb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t289;
    *(uint8_t*)0xeb4b40642f325fd7 = t289;

    // 0xeb4b40642f325fdd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t290;
    *(uint8_t*)0xeb4b40642f325fd7 = t290;

    // 0xeb4b40642f325fdf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t291;
    *(uint8_t*)0xeb4b40642f325fd7 = t291;

    // 0xeb4b40642f325fe1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t292;
    *(uint8_t*)0xeb4b40642f325fd7 = t292;

    // 0xeb4b40642f325fe3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t293;
    *(uint8_t*)0xeb4b40642f325fd7 = t293;

    // 0xeb4b40642f325fe5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t294;
    *(uint8_t*)0xeb4b40642f325fd7 = t294;

    // 0xeb4b40642f325fe7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t295;
    *(uint8_t*)0xeb4b40642f325fd7 = t295;

    // 0xeb4b40642f325fe9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t296;
    *(uint8_t*)0xeb4b40642f325fd7 = t296;

    // 0xeb4b40642f325feb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t297;
    *(uint8_t*)0xeb4b40642f325fd7 = t297;

    // 0xeb4b40642f325fed: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t298;
    *(uint8_t*)0xeb4b40642f325fd7 = t298;

    // 0xeb4b40642f325fef: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t299;
    *(uint8_t*)0xeb4b40642f325fd7 = t299;

    // 0xeb4b40642f325ff1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t300;
    *(uint8_t*)0xeb4b40642f325fd7 = t300;

    // 0xeb4b40642f325ff3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t301;
    *(uint8_t*)0xeb4b40642f325fd7 = t301;

    // 0xeb4b40642f325ff5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t302;
    *(uint8_t*)0xeb4b40642f325fd7 = t302;

    // 0xeb4b40642f325ff7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t303;
    *(uint8_t*)0xeb4b40642f325fd7 = t303;

    // 0xeb4b40642f325ff9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t304;
    *(uint8_t*)0xeb4b40642f325fd7 = t304;

    // 0xeb4b40642f325ffb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t305;
    *(uint8_t*)0xeb4b40642f325fd7 = t305;

    // 0xeb4b40642f325ffd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t306;
    *(uint8_t*)0xeb4b40642f325fd7 = t306;

    // 0xeb4b40642f325fff: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t307;
    *(uint8_t*)0xeb4b40642f325fd7 = t307;

    // 0xeb4b40642f326001: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t308;
    *(uint8_t*)0xeb4b40642f325fd7 = t308;

    // 0xeb4b40642f326003: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t309;
    *(uint8_t*)0xeb4b40642f325fd7 = t309;

    // 0xeb4b40642f326005: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t310;
    *(uint8_t*)0xeb4b40642f325fd7 = t310;

    // 0xeb4b40642f326007: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t311;
    *(uint8_t*)0xeb4b40642f325fd7 = t311;

    // 0xeb4b40642f326009: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t312;
    *(uint8_t*)0xeb4b40642f325fd7 = t312;

    // 0xeb4b40642f32600b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t313;
    *(uint8_t*)0xeb4b40642f325fd7 = t313;

    // 0xeb4b40642f32600d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t314;
    *(uint8_t*)0xeb4b40642f325fd7 = t314;

    // 0xeb4b40642f32600f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t315;
    *(uint8_t*)0xeb4b40642f325fd7 = t315;

    // 0xeb4b40642f326011: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t316;
    *(uint8_t*)0xeb4b40642f325fd7 = t316;

    // 0xeb4b40642f326013: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t317;
    *(uint8_t*)0xeb4b40642f325fd7 = t317;

    // 0xeb4b40642f326015: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t318;
    *(uint8_t*)0xeb4b40642f325fd7 = t318;

    // 0xeb4b40642f326017: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t319;
    *(uint8_t*)0xeb4b40642f325fd7 = t319;

    // 0xeb4b40642f326019: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t320;
    *(uint8_t*)0xeb4b40642f325fd7 = t320;

    // 0xeb4b40642f32601b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t321;
    *(uint8_t*)0xeb4b40642f325fd7 = t321;

    // 0xeb4b40642f32601d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t322;
    *(uint8_t*)0xeb4b40642f325fd7 = t322;

    // 0xeb4b40642f32601f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t323;
    *(uint8_t*)0xeb4b40642f325fd7 = t323;

    // 0xeb4b40642f326021: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t324;
    *(uint8_t*)0xeb4b40642f325fd7 = t324;

    // 0xeb4b40642f326023: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t325;
    *(uint8_t*)0xeb4b40642f325fd7 = t325;

    // 0xeb4b40642f326025: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t326;
    *(uint8_t*)0xeb4b40642f325fd7 = t326;

    // 0xeb4b40642f326027: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t327;
    *(uint8_t*)0xeb4b40642f325fd7 = t327;

    // 0xeb4b40642f326029: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t328;
    *(uint8_t*)0xeb4b40642f325fd7 = t328;

    // 0xeb4b40642f32602b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t329;
    *(uint8_t*)0xeb4b40642f325fd7 = t329;
```

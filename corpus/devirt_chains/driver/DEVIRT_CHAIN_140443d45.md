# Devirtualized pseudocode — chain driver_140443d45

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140443d45` |
| seed | `0xe9cf96c29ffdaffe` |
| insns_emulated | `3940` |
| expected_insns | `1245` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2f4760f5c6bb4f89` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1233 |
| raw mem_writes | 6326 |
| stmts after lifting | 2443 |
| constant-only writes before fold | 1513 |
| constant-only writes after fold  | 1513 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 865 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x2f4760f5c6bb3b39
   rcx = 0x1acec28d00a8f365
   rdx = 0x8a3eb63e2c9f4c40
   r12 = 0x7fff001ff078
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x2f4760f5c6bb4f8b
```

## CSE common sub-expressions

```
    t1 = (v4629 ^ v4625)
    t2 = (v4631 * v4625)
    t3 = (v4642 >> 0x3c)
    t4 = (v4651 >> 0x20)
    t5 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
    t6 = (v4660 ^ v4638)
    t7 = (v4676 ^ v4674)
    t8 = (v4678 * v4674)
    t9 = (v4689 >> 0x3c)
   t10 = (v4698 >> 0x20)
   t11 = (v4700 >> (zext<64>(extract<7:0>(v4691)) & 0x3f))
   t12 = (v4667 * v4625)
   t13 = (v4707 ^ v4685)
   t14 = (v4718 * v4674)
   t15 = (v4725 ^ v4714)
   t16 = (v4738 ^ v4736)
   t17 = (v4742 * v4736)
   t18 = (v4753 >> 0x3c)
   t19 = (v4762 >> 0x20)
   t20 = (v4764 >> (zext<64>(extract<7:0>(v4755)) & 0x3f))
   t21 = (v4778 + v4729)
   t22 = (v4771 ^ v4749)
   t23 = (v4788 * v4736)
   t24 = (v4795 ^ v4714)
   t25 = (v4806 ^ v4799)
   t26 = (v4817 ^ v4815)
   t27 = (v4819 * v4815)
   t28 = (v4830 >> 0x3c)
   t29 = (v4839 >> 0x20)
   t30 = (v4841 >> (zext<64>(extract<7:0>(v4832)) & 0x3f))
   t31 = (v4848 ^ v4826)
   t32 = (v4855 * v4815)
   t33 = (v4862 ^ v4714)
   t34 = (v4873 ^ v4866)
   t35 = (v4875 | v4808)
   t36 = concat(0x0, ((v4909 == 1) ? 0x1 : 0x0))
   t37 = (v4915 ^ v4913)
   t38 = (v4917 * v4913)
   t39 = (v4928 >> 0x3c)
   t40 = (v4937 >> 0x20)
   t41 = (v4939 >> (zext<64>(extract<7:0>(v4930)) & 0x3f))
   t42 = (v4946 ^ v4924)
   t43 = (v4953 * v4913)
   t44 = (v4960 ^ v4714)
   t45 = concat(0x0, ((v4979 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4985)
   t47 = (v4780 * v4986)
   t48 = (v5028 - v5004)
   t49 = (v5168 - v5160)
   t50 = (v5178 + v5170)
   t51 = (v5259 - v5160)
   t52 = (v5277 + v5269)
   t53 = concat(extract<63:8>(v5269), 0x0)
   t54 = (v5405 - v5160)
   t55 = (v5511 + v5459)
   t56 = (v5860 - v5160)
   t57 = (v5947 + v5899)
   t58 = (v6290 - v5160)
   t59 = (v6378 + v6326)
   t60 = (v6707 - v5160)
   t61 = (v6759 + v6751)
   t62 = (v6862 - v5160)
   t63 = (v6920 + v6912)
   t64 = (v5160 + v2792)
   t65 = (v6986 + v6978)
   t66 = zext<?>(v7040)
   t67 = zext<?>(v7043)
   t68 = zext<?>(v7051)
   t69 = (v7038 + v7060)
   t70 = (v7062 - v7052)
   t71 = (v7066 & v7082)
   t72 = (v7093 >> 0x24)
   t73 = (v7091 >> 0x23)
   t74 = zext<?>(v7109)
   t75 = (v7068 & v7082)
   t76 = concat(0x0, (((~(v7135) & ~(v7139)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v7143)
   t78 = zext<?>(v7159)
   t79 = zext<?>(v7168)
   t80 = zext<?>(v7177)
   t81 = (v7178 << 0x24)
   t82 = (v7228 | v7119)
   t83 = -(v7235)
   t84 = -(v7346)
   t85 = (v7326 - v7346)
   t86 = (v7384 + v7376)
   t87 = (v7464 - v7346)
   t88 = (v8148 - v7967)
   t89 = (v8291 - v8284)
   t90 = (v8636 - v8608)
   t91 = (v8892 * v8894)
   t92 = (v8900 * v8894)
   t93 = (v8913 + v8902)
   t94 = (v8935 + v8927)
   t95 = (v8957 + v8949)
   t96 = (v8896 + v2876)
   t97 = (v9003 + v8995)
   t98 = (v9005 + v7013)
   t99 = (v9187 * v9185)
  t100 = (v9193 >> 0x20)
  t101 = (v9202 >> 0x3c)
  t102 = (v9195 >> (zext<64>(extract<7:0>(v9204)) & 0x3f))
  t103 = (v9211 ^ v9189)
  t104 = (v9220 * v9185)
  t105 = (v9227 ^ v9183)
  t106 = (v9265 * v9231)
  t107 = (v9271 ^ v9183)
  t108 = (v9273 ^ v9267)
  t109 = (v9231 * v9218)
  t110 = (v9291 - v9287)
  t111 = extract<63:56>(v2048)
  t112 = extract<55:48>(v2048)
  t113 = extract<47:40>(v2048)
  t114 = extract<39:32>(v2048)
  t115 = extract<31:24>(v2048)
  t116 = extract<23:16>(v2048)
  t117 = extract<15:8>(v2048)
  t118 = extract<63:56>(v2050)
  t119 = extract<55:48>(v2050)
  t120 = extract<47:40>(v2050)
  t121 = extract<39:32>(v2050)
  t122 = extract<31:24>(v2050)
  t123 = extract<23:16>(v2050)
  t124 = extract<15:8>(v2050)
  t125 = extract<63:56>(v2054)
  t126 = extract<55:48>(v2054)
  t127 = extract<47:40>(v2054)
  t128 = extract<39:32>(v2054)
  t129 = extract<31:24>(v2054)
  t130 = extract<23:16>(v2054)
  t131 = extract<15:8>(v2054)
  t132 = extract<63:56>(v2058)
  t133 = extract<55:48>(v2058)
  t134 = extract<47:40>(v2058)
  t135 = extract<39:32>(v2058)
  t136 = extract<31:24>(v2058)
  t137 = extract<23:16>(v2058)
  t138 = extract<15:8>(v2058)
  t139 = extract<63:56>(v2056)
  t140 = extract<55:48>(v2056)
  t141 = extract<47:40>(v2056)
  t142 = extract<39:32>(v2056)
  t143 = extract<31:24>(v2056)
  t144 = extract<23:16>(v2056)
  t145 = extract<15:8>(v2056)
  t146 = extract<63:56>(v2051)
  t147 = extract<55:48>(v2051)
  t148 = extract<47:40>(v2051)
  t149 = extract<39:32>(v2051)
  t150 = extract<31:24>(v2051)
  t151 = extract<23:16>(v2051)
  t152 = extract<15:8>(v2051)
  t153 = extract<63:56>(v2053)
  t154 = extract<55:48>(v2053)
  t155 = extract<47:40>(v2053)
  t156 = extract<39:32>(v2053)
  t157 = extract<31:24>(v2053)
  t158 = extract<23:16>(v2053)
  t159 = extract<15:8>(v2053)
  t160 = extract<63:56>(v2055)
  t161 = extract<55:48>(v2055)
  t162 = extract<47:40>(v2055)
  t163 = extract<39:32>(v2055)
  t164 = extract<31:24>(v2055)
  t165 = extract<23:16>(v2055)
  t166 = extract<15:8>(v2055)
  t167 = extract<63:56>(v2057)
  t168 = extract<55:48>(v2057)
  t169 = extract<47:40>(v2057)
  t170 = extract<39:32>(v2057)
  t171 = extract<31:24>(v2057)
  t172 = extract<23:16>(v2057)
  t173 = extract<15:8>(v2057)
  t174 = extract<63:56>(v2403)
  t175 = extract<55:48>(v2403)
  t176 = extract<47:40>(v2403)
  t177 = extract<39:32>(v2403)
  t178 = extract<31:24>(v2403)
  t179 = extract<23:16>(v2403)
  t180 = extract<15:8>(v2403)
  t181 = extract<63:56>(v2059)
  t182 = extract<55:48>(v2059)
  t183 = extract<47:40>(v2059)
  t184 = extract<39:32>(v2059)
  t185 = extract<31:24>(v2059)
  t186 = extract<23:16>(v2059)
  t187 = extract<15:8>(v2059)
  t188 = extract<63:56>(v2049)
  t189 = extract<55:48>(v2049)
  t190 = extract<47:40>(v2049)
  t191 = extract<39:32>(v2049)
  t192 = extract<31:24>(v2049)
  t193 = extract<23:16>(v2049)
  t194 = extract<15:8>(v2049)
  t195 = extract<63:56>(v2805)
  t196 = extract<55:48>(v2805)
  t197 = extract<47:40>(v2805)
  t198 = extract<39:32>(v2805)
  t199 = extract<31:24>(v2805)
  t200 = extract<23:16>(v2805)
  t201 = extract<15:8>(v2805)
  t202 = extract<63:56>(v2818)
  t203 = extract<55:48>(v2818)
  t204 = extract<47:40>(v2818)
  t205 = extract<39:32>(v2818)
  t206 = extract<31:24>(v2818)
  t207 = extract<23:16>(v2818)
  t208 = extract<15:8>(v2818)
  t209 = extract<63:56>(v2968)
  t210 = extract<55:48>(v2968)
  t211 = extract<47:40>(v2968)
  t212 = extract<39:32>(v2968)
  t213 = extract<31:24>(v2968)
  t214 = extract<23:16>(v2968)
  t215 = extract<15:8>(v2968)
  t216 = extract<63:56>(v2994)
  t217 = extract<55:48>(v2994)
  t218 = extract<47:40>(v2994)
  t219 = extract<39:32>(v2994)
  t220 = extract<31:24>(v2994)
  t221 = extract<23:16>(v2994)
  t222 = extract<15:8>(v2994)
  t223 = extract<63:56>(v3007)
  t224 = extract<55:48>(v3007)
  t225 = extract<47:40>(v3007)
  t226 = extract<39:32>(v3007)
  t227 = extract<31:24>(v3007)
  t228 = extract<23:16>(v3007)
  t229 = extract<15:8>(v3007)
  t230 = (v4964 - v4971)
  t231 = (extract<31:0>(v4983) & extract<31:0>(v4911))
  t232 = extract<63:56>(v4986)
  t233 = extract<55:48>(v4986)
  t234 = extract<47:40>(v4986)
  t235 = extract<39:32>(v4986)
  t236 = extract<31:24>(v4985)
  t237 = extract<23:16>(v4985)
  t238 = extract<15:8>(v4985)
  t239 = extract<63:56>(v7013)
  t240 = extract<55:48>(v7013)
  t241 = extract<47:40>(v7013)
  t242 = extract<39:32>(v7013)
  t243 = extract<31:24>(v7013)
  t244 = extract<23:16>(v7013)
  t245 = extract<15:8>(v7013)
  t246 = extract<31:0>(v7038)
  t247 = (v7040 & 0x28a35044)
  t248 = (v7043 + v7043)
  t249 = (extract<31:0>(v7102) & 0x4316f76)
  t250 = (v7119 - v7084)
  t251 = (extract<31:0>(v7141) | v7109)
  t252 = (v7084 - v7060)
  t253 = (extract<31:0>(v7095) + zext<?>(v7153))
  t254 = (v7159 - v7143)
  t255 = (v7168 + 0xa18b7bb)
  t256 = extract<63:56>(v7910)
  t257 = extract<55:48>(v7910)
  t258 = extract<47:40>(v7910)
  t259 = extract<39:32>(v7910)
  t260 = extract<31:24>(v7910)
  t261 = extract<23:16>(v7910)
  t262 = extract<15:8>(v7910)
  t263 = extract<63:56>(v7567)
  t264 = extract<55:48>(v7567)
  t265 = extract<47:40>(v7567)
  t266 = extract<39:32>(v7567)
  t267 = extract<31:24>(v7567)
  t268 = extract<23:16>(v7567)
  t269 = extract<15:8>(v7567)
  t270 = extract<63:56>(v9059)
  t271 = extract<55:48>(v9059)
  t272 = extract<47:40>(v9059)
  t273 = extract<39:32>(v9059)
  t274 = extract<31:24>(v9059)
  t275 = extract<23:16>(v9059)
  t276 = extract<15:8>(v9059)
  t277 = extract<63:56>(v9067)
  t278 = extract<55:48>(v9067)
  t279 = extract<47:40>(v9067)
  t280 = extract<39:32>(v9067)
  t281 = extract<31:24>(v9067)
  t282 = extract<23:16>(v9067)
  t283 = extract<15:8>(v9067)
  t284 = extract<63:56>(v9099)
  t285 = extract<55:48>(v9099)
  t286 = extract<47:40>(v9099)
  t287 = extract<39:32>(v9099)
  t288 = extract<31:24>(v9099)
  t289 = extract<23:16>(v9099)
  t290 = extract<15:8>(v9099)
  t291 = extract<63:56>(v9097)
  t292 = extract<55:48>(v9097)
  t293 = extract<47:40>(v9097)
  t294 = extract<39:32>(v9097)
  t295 = extract<31:24>(v9097)
  t296 = extract<23:16>(v9097)
  t297 = extract<15:8>(v9097)
  t298 = extract<7:0>(v9293)
  t299 = (0x2 * extract<7:0>(v9293))
  t300 = (0x3 * extract<7:0>(v9293))
  t301 = (0x4 * extract<7:0>(v9293))
  t302 = (0x5 * extract<7:0>(v9293))
  t303 = (0x6 * extract<7:0>(v9293))
  t304 = (0x7 * extract<7:0>(v9293))
  t305 = (0x8 * extract<7:0>(v9293))
  t306 = (0x9 * extract<7:0>(v9293))
  t307 = (0xa * extract<7:0>(v9293))
  t308 = (0xb * extract<7:0>(v9293))
  t309 = (0xc * extract<7:0>(v9293))
  t310 = (0xd * extract<7:0>(v9293))
  t311 = (0xe * extract<7:0>(v9293))
  t312 = (0xf * extract<7:0>(v9293))
  t313 = (0x10 * extract<7:0>(v9293))
  t314 = (0x11 * extract<7:0>(v9293))
  t315 = (0x12 * extract<7:0>(v9293))
  t316 = (0x13 * extract<7:0>(v9293))
  t317 = (0x14 * extract<7:0>(v9293))
  t318 = (0x15 * extract<7:0>(v9293))
  t319 = (0x16 * extract<7:0>(v9293))
  t320 = (0x17 * extract<7:0>(v9293))
  t321 = (0x18 * extract<7:0>(v9293))
  t322 = (0x19 * extract<7:0>(v9293))
  t323 = (0x1a * extract<7:0>(v9293))
  t324 = (0x1b * extract<7:0>(v9293))
  t325 = (0x1c * extract<7:0>(v9293))
  t326 = (0x1d * extract<7:0>(v9293))
  t327 = (0x1e * extract<7:0>(v9293))
  t328 = (0x1f * extract<7:0>(v9293))
  t329 = (0x20 * extract<7:0>(v9293))
  t330 = (0x21 * extract<7:0>(v9293))
  t331 = (0x22 * extract<7:0>(v9293))
  t332 = (0x23 * extract<7:0>(v9293))
  t333 = (0x24 * extract<7:0>(v9293))
  t334 = (0x25 * extract<7:0>(v9293))
  t335 = (0x26 * extract<7:0>(v9293))
  t336 = (0x27 * extract<7:0>(v9293))
  t337 = (0x28 * extract<7:0>(v9293))
  t338 = (0x29 * extract<7:0>(v9293))
  t339 = (0x2a * extract<7:0>(v9293))
  t340 = (0x2b * extract<7:0>(v9293))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14274717b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141850724: mov rbp, rsp
    rbp = v2770;

    // 0x14185072e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141850739: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141850745: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14185075d: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141850765: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14185078e: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1418507a4: mov rcx, rdx
    rcx = v2889;

    // 0x1418507a7: mov r9, rdx
    r9 = v2889;

    // 0x1418507c4: add rax, rdx
    rax = v2925;

    // 0x1418507e4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1418507f3: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1418507ff: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14185080b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141850828: mov rdx, r8
    rdx = v2844;

    // 0x141850832: mov r13, r8
    r13 = v2844;

    // 0x141850880: mov rax, rdi
    rax = v3122;

    // 0x141850890: mov rdx, rcx
    rdx = v3098;

    // 0x1418508a0: mov rbx, rdx
    rbx = v3155;

    // 0x1418508a3: xor rbx, r10
    rbx = v3162;

    // 0x1418508aa: mov rcx, rbx
    rcx = v3173;

    // 0x1418508b1: mov rsi, rbx
    rsi = v3173;

    // 0x1418508d9: mov r10, rdx
    r10 = v3155;

    // 0x1418508dc: xor r10, rax
    r10 = v3223;

    // 0x1418508e3: mov rcx, r10
    rcx = v3234;

    // 0x1418508ea: mov rbx, r10
    rbx = v3234;

    // 0x141850915: mov rbx, rdx
    rbx = v3155;

    // 0x141850918: xor rbx, rax
    rbx = v3290;

    // 0x14185091f: mov rcx, rbx
    rcx = v3301;

    // 0x141850926: mov r14, rbx
    r14 = v3301;

    // 0x14185095e: mov r14, rdx
    r14 = v3155;

    // 0x141850961: xor r14, rax
    r14 = v3388;

    // 0x141850968: mov rcx, r14
    rcx = v3399;

    // 0x14185096f: mov r15, r14
    r15 = v3399;

    // 0x1418509ab: mov rbx, rdx
    rbx = v3155;

    // 0x1418509ae: xor rbx, rax
    rbx = v3489;

    // 0x1418509b5: mov rcx, rbx
    rcx = v3500;

    // 0x1418509bc: mov rsi, rbx
    rsi = v3500;

    // 0x1418509d7: mov rbx, rdx
    rbx = v3155;

    // 0x1418509da: xor rbx, rax
    rbx = v3540;

    // 0x1418509e1: mov rcx, rbx
    rcx = v3551;

    // 0x1418509e8: mov r14, rbx
    r14 = v3551;

    // 0x141850a13: mov r14, rdx
    r14 = v3155;

    // 0x141850a1a: xor r14, rbx
    r14 = v3607;

    // 0x141850a21: mov rcx, r14
    rcx = v3629;

    // 0x141850a28: mov r15, r14
    r15 = v3629;

    // 0x141850a5f: mov r14, rdx
    r14 = v3155;

    // 0x141850a62: xor r14, rax
    r14 = v3712;

    // 0x141850a69: mov rcx, r14
    rcx = v3723;

    // 0x141850a70: mov r15, r14
    r15 = v3723;

    // 0x141850a9b: or r10, rax
    r10 = v3487;

    // 0x141850a9e: mov rdx, rax
    rdx = v3784;

    // 0x141850aa5: imul r10, r9
    r10 = v3204;

    // 0x141850aca: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2846;

    // 0x141850ad1: mov r8, rdi
    r8 = v3122;

    // 0x141850af8: add r8, r9
    r8 = v3893;

    // 0x141850b47: mov rdi, r10
    rdi = v3967;

    // 0x141850b4a: xor rdi, rax
    rdi = v3974;

    // 0x141850b51: mov rcx, rdi
    rcx = v3985;

    // 0x141850b58: mov r13, rdi
    r13 = v3985;

    // 0x141850b6f: mov r9, r10
    r9 = v3967;

    // 0x141850b72: xor r9, rdi
    r9 = v4021;

    // 0x141850b79: mov rcx, r9
    rcx = v4032;

    // 0x141850b80: mov r8, r9
    r8 = v4032;

    // 0x141850ba2: mov r9, r10
    r9 = v3967;

    // 0x141850ba5: xor r9, rax
    r9 = v4083;

    // 0x141850bac: mov rcx, r9
    rcx = v4094;

    // 0x141850bb3: mov rbx, r9
    rbx = v4094;

    // 0x141850c09: mov r8, r10
    r8 = v3967;

    // 0x141850c0c: xor r8, rax
    r8 = v4196;

    // 0x141850c13: mov rcx, r8
    rcx = v4207;

    // 0x141850c1a: mov rbx, r8
    rbx = v4207;

    // 0x141850c50: mov r15, r10
    r15 = v3967;

    // 0x141850c53: xor r15, rsi
    r15 = v4286;

    // 0x141850c5a: mov rcx, r15
    rcx = v4297;

    // 0x141850c61: mov rdi, r15
    rdi = v4297;

    // 0x141850c75: mov r9, r10
    r9 = v3967;

    // 0x141850c78: xor r9, rax
    r9 = v4326;

    // 0x141850c7f: mov rcx, r9
    rcx = v4337;

    // 0x141850c86: mov rdx, r9
    rdx = v4337;

    // 0x141850c8d: shr rdx, cl
    rdx = v4352;

    // 0x141850cb8: mov r15, r10
    r15 = v3967;

    // 0x141850cbb: mov rdi, r10
    rdi = v3967;

    // 0x141850cbe: xor rdi, rsi
    rdi = v4404;

    // 0x141850cc5: mov rcx, rdi
    rcx = v4417;

    // 0x141850ccc: mov r9, rdi
    r9 = v4417;

    // 0x141850ced: or rbx, qword ptr [rbp - 0x10]
    rbx = v4284;

    // 0x141850d04: mov rsi, r10
    rsi = v3967;

    // 0x141850d07: xor rsi, rax
    rsi = v4496;

    // 0x141850d0e: mov rcx, rsi
    rcx = v4507;

    // 0x141850d15: mov r9, rsi
    r9 = v4507;

    // 0x141850d44: or rax, rbx
    rax = v4473;

    // 0x141850d47: imul rax, r12
    rax = v3932;

    // 0x141850d5f: mov r14, rcx
    r14 = v4615;

    // 0x141850d6c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2994;

    // 0x141850d70: mov rdi, rbx
    rdi = v4627;

    // 0x141850d73: xor rdi, rsi
    rdi = t1;

    // 0x141850d76: imul rdi, rsi
    rdi = t2;

    // 0x141850d7a: mov rcx, rdi
    rcx = v4638;

    // 0x141850d7d: shr rcx, 0x3c
    rcx = t3;

    // 0x141850d81: mov rax, rdi
    rax = v4638;

    // 0x141850d84: shr rax, 0x20
    rax = t4;

    // 0x141850d88: shr rax, cl
    rax = t5;

    // 0x141850d8b: xor rax, rdi
    rax = t6;

    // 0x141850d98: mov r10, rbx
    r10 = v4627;

    // 0x141850d9b: xor r10, r9
    r10 = t7;

    // 0x141850d9e: imul r10, r9
    r10 = t8;

    // 0x141850da2: mov rcx, r10
    rcx = v4685;

    // 0x141850da5: shr rcx, 0x3c
    rcx = t9;

    // 0x141850da9: mov rdi, r10
    rdi = v4685;

    // 0x141850dac: shr rdi, 0x20
    rdi = t10;

    // 0x141850db0: shr rdi, cl
    rdi = t11;

    // 0x141850db3: imul rax, rsi
    rax = t12;

    // 0x141850db7: xor rdi, r10
    rdi = t13;

    // 0x141850dba: imul rdi, r9
    rdi = t14;

    // 0x141850dbe: xor rdi, rax
    rdi = t15;

    // 0x141850dcb: mov r9, rbx
    r9 = v4627;

    // 0x141850dce: mov r12, rbx
    r12 = v4627;

    // 0x141850dd1: xor r9, rsi
    r9 = t16;

    // 0x141850dd4: imul r9, rsi
    r9 = t17;

    // 0x141850dd8: mov rcx, r9
    rcx = v4749;

    // 0x141850ddb: shr rcx, 0x3c
    rcx = t18;

    // 0x141850ddf: mov rbx, r9
    rbx = v4749;

    // 0x141850de2: shr rbx, 0x20
    rbx = t19;

    // 0x141850de6: shr rbx, cl
    rbx = t20;

    // 0x141850df3: add r10, rdi
    r10 = t21;

    // 0x141850df6: xor rbx, r9
    rbx = t22;

    // 0x141850df9: imul rbx, rsi
    rbx = t23;

    // 0x141850dfd: xor rbx, rax
    rbx = t24;

    // 0x141850e0a: xor rsi, rbx
    rsi = t25;

    // 0x141850e17: mov r9, r12
    r9 = v4740;

    // 0x141850e1a: xor r9, rdi
    r9 = t26;

    // 0x141850e1d: imul r9, rdi
    r9 = t27;

    // 0x141850e21: mov rcx, r9
    rcx = v4826;

    // 0x141850e24: shr rcx, 0x3c
    rcx = t28;

    // 0x141850e28: mov rbx, r9
    rbx = v4826;

    // 0x141850e2b: shr rbx, 0x20
    rbx = t29;

    // 0x141850e2f: shr rbx, cl
    rbx = t30;

    // 0x141850e32: xor rbx, r9
    rbx = t31;

    // 0x141850e35: imul rbx, rdi
    rbx = t32;

    // 0x141850e39: xor rbx, rax
    rbx = t33;

    // 0x141850e46: xor rcx, rbx
    rcx = t34;

    // 0x141850e56: or rcx, rsi
    rcx = t35;

    // 0x141850e59: sete dil
    rdi = t36;

    // 0x141850e67: mov r9, r12
    r9 = v4740;

    // 0x141850e6a: xor r9, rsi
    r9 = t37;

    // 0x141850e6d: imul r9, rsi
    r9 = t38;

    // 0x141850e71: mov rcx, r9
    rcx = v4924;

    // 0x141850e74: shr rcx, 0x3c
    rcx = t39;

    // 0x141850e78: mov rbx, r9
    rbx = v4924;

    // 0x141850e7b: shr rbx, 0x20
    rbx = t40;

    // 0x141850e7f: shr rbx, cl
    rbx = t41;

    // 0x141850e82: xor rbx, r9
    rbx = t42;

    // 0x141850e85: imul rbx, rsi
    rbx = t43;

    // 0x141850e89: xor rbx, rax
    rbx = t44;

    // 0x141850e9e: sete al
    rax = t45;

    // 0x141850ea1: and eax, edi
    rax = t46;

    // 0x141850eaa: imul r10, rax
    r10 = t47;

    // 0x141850eae: mov rax, qword ptr [rbp - 0x50]
    rax = v2846;

    // 0x141850ec3: sub rdi, r10
    rdi = t48;

    // 0x141850ed6: mov r8, qword ptr [rbp - 0x48]
    r8 = v4183;

    // 0x141850ef2: mov rsi, r15
    rsi = v4406;

    // 0x141850ef5: xor rsi, rax
    rsi = v5080;

    // 0x141850efc: mov rcx, rsi
    rcx = v5102;

    // 0x141850f03: mov r9, rsi
    r9 = v5102;

    // 0x141850f0a: shr r9, cl
    r9 = v5117;

    // 0x141850f1e: add rdi, r10
    rdi = v5004;

    // 0x141850f21: mov rax, r9
    rax = v5142;

    // 0x141850f24: sub rax, rdi
    rax = t49;

    // 0x141850f31: add r10, rax
    r10 = t50;

    // 0x141850f3e: xor r15, rax
    r15 = v5188;

    // 0x141850f45: mov rcx, r15
    rcx = v5197;

    // 0x141850f4c: mov r9, r15
    r9 = v5197;

    // 0x141850f6b: mov rax, r9
    rax = v5237;

    // 0x141850f6e: sub rax, rdi
    rax = t51;

    // 0x141850f71: sub rax, r10
    rax = v5261;

    // 0x141850f7e: add rcx, rax
    rcx = t52;

    // 0x141850f81: mov r15, qword ptr [rbp - 0x40]
    r15 = v4568;

    // 0x141850f90: mov r8, rcx
    r8 = v5307;

    // 0x141850f98: sete al
    rax = t53;

    // 0x141850f9b: and al, r11b
    rax = t53;

    // 0x141850f9e: mov rbx, r11
    rbx = v2874;

    // 0x141850fa4: mov r9, qword ptr [rbp - 0x38]
    r9 = v3375;

    // 0x141850fb9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3155;

    // 0x141850fbd: xor rdx, rax
    rdx = v5354;

    // 0x141850fc4: mov rcx, rdx
    rcx = v5365;

    // 0x141850fcb: mov rsi, rdx
    rsi = v5365;

    // 0x141850fe7: mov rax, qword ptr [rbp - 0x88]
    rax = v3098;

    // 0x141850ff7: sub rsi, rdi
    rsi = t54;

    // 0x141850ffa: sub rsi, r10
    rsi = v5441;

    // 0x141850ffd: mov r12, r10
    r12 = v5255;

    // 0x141851000: sub rsi, r8
    rsi = v5449;

    // 0x141851003: mov r15, r8
    r15 = v5311;

    // 0x141851013: mov r11, rdx
    r11 = v5469;

    // 0x141851016: xor r11, r8
    r11 = v5471;

    // 0x14185101d: mov rcx, r11
    rcx = v5482;

    // 0x141851024: mov rax, r11
    rax = v5482;

    // 0x14185102b: shr rax, cl
    rax = v5497;

    // 0x141851038: add r10, rsi
    r10 = t55;

    // 0x14185104c: mov r11, rdx
    r11 = v5469;

    // 0x14185104f: xor r11, r8
    r11 = v5532;

    // 0x141851056: mov rcx, r11
    rcx = v5543;

    // 0x14185105d: mov rsi, r11
    rsi = v5543;

    // 0x141851088: mov r11, rdx
    r11 = v5469;

    // 0x14185108b: xor r11, rax
    r11 = v5599;

    // 0x141851092: mov rcx, r11
    rcx = v5610;

    // 0x141851099: mov r14, r11
    r14 = v5610;

    // 0x1418510ce: mov r11, rdx
    r11 = v5469;

    // 0x1418510d1: xor r11, r8
    r11 = v5679;

    // 0x1418510d8: mov rcx, r11
    rcx = v5690;

    // 0x1418510df: mov r14, r11
    r14 = v5690;

    // 0x141851113: mov r13, rcx
    r13 = v5771;

    // 0x141851124: mov r8, rdx
    r8 = v5469;

    // 0x141851127: xor r8, rax
    r8 = v5791;

    // 0x14185112e: mov rcx, r8
    rcx = v5802;

    // 0x141851135: mov r11, r8
    r11 = v5802;

    // 0x141851150: mov rax, r11
    rax = v5842;

    // 0x141851153: sub rax, rdi
    rax = t56;

    // 0x141851156: sub rax, r12
    rax = v5862;

    // 0x141851160: mov r9, r15
    r9 = v5467;

    // 0x141851163: sub rax, r15
    rax = v5870;

    // 0x141851166: sub rax, r10
    rax = v5891;

    // 0x141851173: mov r14, rdx
    r14 = v5469;

    // 0x141851176: xor r14, r11
    r14 = v5907;

    // 0x14185117d: mov rcx, r14
    rcx = v5918;

    // 0x141851184: mov rsi, r14
    rsi = v5918;

    // 0x141851198: add rcx, rax
    rcx = t57;

    // 0x14185119b: mov r8, rcx
    r8 = v5949;

    // 0x1418511af: mov r11, rdx
    r11 = v5469;

    // 0x1418511b2: xor r11, rax
    r11 = v5970;

    // 0x1418511b9: mov rcx, r11
    rcx = v5981;

    // 0x1418511c0: mov r14, r11
    r14 = v5981;

    // 0x1418511eb: mov r14, rdx
    r14 = v5469;

    // 0x1418511ee: xor r14, r11
    r14 = v6037;

    // 0x1418511f5: mov rcx, r14
    rcx = v6048;

    // 0x1418511fc: mov r15, r14
    r15 = v6048;

    // 0x141851221: mov r13, r8
    r13 = v6104;

    // 0x141851234: mov r14, rdx
    r14 = v5469;

    // 0x141851237: xor r14, r11
    r14 = v6119;

    // 0x14185123e: mov rcx, r14
    rcx = v6130;

    // 0x141851245: mov r15, r14
    r15 = v6130;

    // 0x141851279: xor rdx, r11
    rdx = v6203;

    // 0x141851280: mov rcx, rdx
    rcx = v6212;

    // 0x141851287: mov r15, rdx
    r15 = v6212;

    // 0x1418512ac: mov rax, r15
    rax = v6272;

    // 0x1418512af: sub rax, rdi
    rax = t58;

    // 0x1418512b2: sub rax, r12
    rax = v6292;

    // 0x1418512b5: sub rax, r9
    rax = v6300;

    // 0x1418512b8: mov rdx, r9
    rdx = v5889;

    // 0x1418512bb: sub rax, r10
    rax = v6308;

    // 0x1418512be: sub rax, r13
    rax = v6318;

    // 0x1418512c1: mov rbx, r13
    rbx = v6108;

    // 0x1418512ce: mov r13, qword ptr [rbp - 0x60]
    r13 = v2981;

    // 0x1418512d2: mov r14, r13
    r14 = v6338;

    // 0x1418512d5: xor r14, r11
    r14 = v6336;

    // 0x1418512dc: mov rcx, r14
    rcx = v6349;

    // 0x1418512e3: mov rsi, r14
    rsi = v6349;

    // 0x1418512f7: add r12, rax
    r12 = t59;

    // 0x14185130b: mov r14, r13
    r14 = v6338;

    // 0x14185130e: xor r14, r11
    r14 = v6399;

    // 0x141851315: mov rcx, r14
    rcx = v6410;

    // 0x14185131c: mov rax, r14
    rax = v6410;

    // 0x141851347: mov r14, r13
    r14 = v6338;

    // 0x14185134a: xor r14, rsi
    r14 = v6466;

    // 0x141851351: mov rcx, r14
    rcx = v6477;

    // 0x141851358: mov r15, r14
    r15 = v6477;

    // 0x14185138e: mov r14, r13
    r14 = v6338;

    // 0x141851391: mov r9, r13
    r9 = v6338;

    // 0x141851394: xor r14, r11
    r14 = v6546;

    // 0x14185139b: mov rcx, r14
    rcx = v6559;

    // 0x1418513a2: mov r15, r14
    r15 = v6559;

    // 0x1418513b3: mov r14, qword ptr [rbp - 0x58]
    r14 = v5330;

    // 0x1418513e5: mov r11, r9
    r11 = v6550;

    // 0x1418513e8: xor r11, rsi
    r11 = v6638;

    // 0x1418513ef: mov rcx, r11
    rcx = v6649;

    // 0x1418513f6: mov r8, r11
    r8 = v6649;

    // 0x141851411: mov rcx, r8
    rcx = v6689;

    // 0x141851414: sub rcx, rdi
    rcx = t60;

    // 0x141851417: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5457;

    // 0x14185141e: sub rcx, r9
    rcx = v6709;

    // 0x141851421: sub rcx, rdx
    rcx = v6719;

    // 0x141851424: sub rcx, r10
    rcx = v6727;

    // 0x141851427: sub rcx, rbx
    rcx = v6735;

    // 0x14185142a: sub rcx, r12
    rcx = v6743;

    // 0x141851437: add rax, rcx
    rax = t61;

    // 0x14185143a: mov r11, qword ptr [rbp - 0x10]
    r11 = v3784;

    // 0x14185144b: mov r15, qword ptr [rbp - 0x68]
    r15 = v3155;

    // 0x14185144f: xor r15, rsi
    r15 = v6778;

    // 0x141851456: mov rcx, r15
    rcx = v6789;

    // 0x14185145d: mov r8, r15
    r8 = v6789;

    // 0x14185147e: mov rcx, r8
    rcx = v6829;

    // 0x141851481: sub rcx, rdi
    rcx = t62;

    // 0x141851484: sub rcx, r9
    rcx = v6864;

    // 0x141851487: sub rcx, rdx
    rcx = v6872;

    // 0x14185148a: sub rcx, r10
    rcx = v6880;

    // 0x14185148d: sub rcx, rbx
    rcx = v6888;

    // 0x141851490: sub rcx, r12
    rcx = v6896;

    // 0x141851493: sub rcx, rax
    rcx = v6904;

    // 0x1418514a0: add rsi, rcx
    rsi = t63;

    // 0x1418514a3: add rdi, qword ptr [rbp - 0x90]
    rdi = t64;

    // 0x1418514aa: add rdi, r9
    rdi = v6930;

    // 0x1418514ad: add rdi, rdx
    rdi = v6938;

    // 0x1418514b0: add rdi, r10
    rdi = v6946;

    // 0x1418514b3: add rdi, rbx
    rdi = v6954;

    // 0x1418514b6: add rdi, r12
    rdi = v6962;

    // 0x1418514b9: add rdi, rax
    rdi = v6970;

    // 0x1418514c6: add rax, rdi
    rax = t65;

    // 0x1418514cd: mov rbx, r11
    rbx = v6771;

    // 0x1418514d4: add rax, rsi
    rax = v6988;

    // 0x1418514e2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4882;

    // 0x1418514ed: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2994;

    // 0x1418514f1: mov eax, edx
    rax = t66;

    // 0x1418514f3: and eax, 0x28a35044
    rax = t67;

    // 0x1418514f8: add eax, eax
    rax = t68;

    // 0x1418514ff: lea r10, [rdx + rcx]
    r10 = t69;

    // 0x141851503: mov rsi, rdx
    rsi = v7038;

    // 0x141851506: mov rdx, r10
    rdx = v7062;

    // 0x141851509: sub r10, rax
    r10 = t70;

    // 0x141851524: and rdx, r11
    rdx = t71;

    // 0x141851527: mov rax, rsi
    rax = v7064;

    // 0x14185152a: mov r8, rsi
    r8 = v7064;

    // 0x14185152d: shr r8, 0x24
    r8 = t72;

    // 0x141851531: shr rax, 0x23
    rax = t73;

    // 0x141851535: and eax, 0x4316f76
    rax = t74;

    // 0x14185153a: mov rsi, rax
    rsi = v7110;

    // 0x14185153d: and r10, r11
    r10 = t75;

    // 0x141851545: seta al
    rax = t76;

    // 0x141851548: or eax, esi
    rax = t77;

    // 0x14185154d: adc r8d, 0
    r8 = t78;

    // 0x141851551: sub r8d, eax
    r8 = t79;

    // 0x141851554: add r8d, 0xa18b7bb
    r8 = t80;

    // 0x141851565: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4406;

    // 0x14185156c: mov rsi, r11
    rsi = v7188;

    // 0x14185156f: xor rsi, rdx
    rsi = v7186;

    // 0x141851576: mov rcx, rsi
    rcx = v7199;

    // 0x14185157d: mov rax, rsi
    rax = v7199;

    // 0x141851587: shl r8, 0x24
    r8 = t81;

    // 0x14185158b: or r8, r10
    r8 = t82;

    // 0x14185159f: mov r10, r11
    r10 = v7188;

    // 0x1418515a2: xor r10, rdx
    r10 = v7253;

    // 0x1418515a9: mov rcx, r10
    rcx = v7264;

    // 0x1418515b0: mov rsi, r10
    rsi = v7264;

    // 0x1418515d1: mov rax, qword ptr [rbp - 0x28]
    rax = v3952;

    // 0x1418515dd: sub rax, r8
    rax = t83;

    // 0x1418515e0: mov rsi, rax
    rsi = v7330;

    // 0x1418515e3: mov r10, rax
    r10 = v7330;

    // 0x1418515eb: add r8, rsi
    r8 = v7235;

    // 0x1418515ee: sub rdi, r8
    rdi = t84;

    // 0x1418515f1: mov rax, qword ptr [rbp - 0x48]
    rax = v5062;

    // 0x1418515f9: sub rdx, r8
    rdx = t85;

    // 0x1418515fc: sub rdx, rax
    rdx = v7368;

    // 0x141851609: add rcx, rdx
    rcx = t86;

    // 0x14185160c: add rsi, rax
    rsi = v7364;

    // 0x14185160f: sub r10, rsi
    r10 = v7340;

    // 0x141851612: mov rsi, rcx
    rsi = v7386;

    // 0x14185161a: sub rdi, rax
    rdi = v7354;

    // 0x14185161d: sub rdi, rsi
    rdi = v7416;

    // 0x141851620: sub r10, rsi
    r10 = v7402;

    // 0x141851628: lea rdx, [r8 + rax]
    rdx = v7346;

    // 0x141851630: add rdx, r9
    rdx = v7444;

    // 0x141851633: sub rcx, r9
    rcx = v7386;

    // 0x141851636: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2805;

    // 0x14185163d: sub r14, r8
    r14 = t87;

    // 0x141851640: sub r14, rax
    r14 = v7466;

    // 0x141851643: sub r14, rsi
    r14 = v7474;

    // 0x141851646: sub rdi, r10
    rdi = v7424;

    // 0x141851649: sub r14, r10
    r14 = v7482;

    // 0x141851651: add rdx, rdi
    rdx = v7448;

    // 0x141851654: sub rcx, rdi
    rcx = v7456;

    // 0x141851657: sub r14, rdi
    r14 = v7498;

    // 0x14185165f: add rdx, rcx
    rdx = v7510;

    // 0x141851662: sub r14, rcx
    r14 = v7526;

    // 0x141851665: mov rax, rbx
    rax = v7000;

    // 0x141851668: or rax, r13
    rax = v6631;

    // 0x14185166f: add r14, rdx
    r14 = v7538;

    // 0x141851677: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2981;

    // 0x14185167b: mov rdx, rsi
    rdx = v7577;

    // 0x141851681: mov rax, rsi
    rax = v7577;

    // 0x141851684: mov r13, rsi
    r13 = v7577;

    // 0x141851695: mov r12, r15
    r12 = v7606;

    // 0x1418516a3: add r12, r11
    r12 = v7619;

    // 0x1418516ad: mov r8, r9
    r8 = v7631;

    // 0x1418516b4: add r8, r12
    r8 = v7623;

    // 0x1418516d1: mov rcx, r8
    rcx = v7644;

    // 0x1418516d7: mov r10, r8
    r10 = v7644;

    // 0x1418516da: add r8, rsi
    r8 = v7668;

    // 0x1418516dd: add rcx, rcx
    rcx = v7672;

    // 0x1418516e0: mov rbx, r8
    rbx = v7681;

    // 0x1418516e3: sub r8, rcx
    r8 = v7681;

    // 0x141851708: mov rdx, r13
    rdx = v7590;

    // 0x14185172d: mov rax, rdi
    rax = v7661;

    // 0x14185175b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x14185175f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7013;

    // 0x14185176a: mov rsi, rcx
    rsi = v7908;

    // 0x14185178e: mov r15, qword ptr [rbp - 0x48]
    r15 = v5062;

    // 0x141851796: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5237;

    // 0x14185179d: sub rdx, rcx
    rdx = v7990;

    // 0x1418517ad: mov r13, qword ptr [rbp - 0x40]
    r13 = v5289;

    // 0x1418517b5: add r8, rcx
    r8 = v7986;

    // 0x1418517b8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5405;

    // 0x1418517bf: sub rcx, r8
    rcx = v8024;

    // 0x1418517cf: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5336;

    // 0x1418517d7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5842;

    // 0x1418517de: sub rdx, r8
    rdx = v8050;

    // 0x1418517e1: sub rdx, r14
    rdx = v8052;

    // 0x1418517f1: mov r10, qword ptr [rbp - 0x20]
    r10 = v5771;

    // 0x1418517fd: or r10, rcx
    r10 = v8044;

    // 0x141851800: mov r12, qword ptr [rbp - 0x30]
    r12 = v5010;

    // 0x141851804: mov rbx, r12
    rbx = v8102;

    // 0x141851807: or rbx, qword ptr [rbp - 0x70]
    rbx = v6631;

    // 0x14185180b: or rbx, qword ptr [rbp - 0x10]
    rbx = v6771;

    // 0x14185180f: or rbx, r13
    rbx = v8010;

    // 0x141851812: or rbx, r15
    rbx = v7984;

    // 0x141851815: or rbx, qword ptr [rbp - 8]
    rbx = v6243;

    // 0x141851819: or rbx, r10
    rbx = v8095;

    // 0x14185181c: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2818;

    // 0x141851823: sub rcx, rax
    rcx = t88;

    // 0x14185182a: add rcx, rax
    rcx = v7967;

    // 0x14185182d: mov rdi, rsi
    rdi = v7934;

    // 0x14185183e: mov r9, qword ptr [rbp - 0x50]
    r9 = v2846;

    // 0x141851845: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2844;

    // 0x14185184c: mov rax, qword ptr [rbp - 0x118]
    rax = v2831;

    // 0x14185187a: add rdx, rax
    rdx = v8234;

    // 0x14185189e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2968;

    // 0x1418518a5: sub rcx, rdx
    rcx = t89;

    // 0x1418518ac: add rcx, rdx
    rcx = v8284;

    // 0x1418518b6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3098;

    // 0x1418518cb: mov r9, r12
    r9 = v8102;

    // 0x1418518ce: or r9, r13
    r9 = v8010;

    // 0x1418518db: mov r12, qword ptr [rbp - 0x68]
    r12 = v3155;

    // 0x1418518df: mov rsi, r12
    rsi = v8343;

    // 0x1418518e2: xor rsi, r13
    rsi = v8341;

    // 0x1418518e9: mov rcx, rsi
    rcx = v8354;

    // 0x1418518f0: mov r11, rsi
    r11 = v8354;

    // 0x1418518fa: or r9, r15
    r9 = v7984;

    // 0x141851907: xor r12, r15
    r12 = v8390;

    // 0x14185190e: mov rcx, r12
    rcx = v8399;

    // 0x141851911: mov rdx, r12
    rdx = v8399;

    // 0x14185194b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2981;

    // 0x14185194f: mov r11, rdi
    r11 = v8328;

    // 0x141851952: sub r11, rcx
    r11 = v8474;

    // 0x141851959: add rcx, r11
    rcx = v8484;

    // 0x14185195c: mov r15, qword ptr [rbp - 8]
    r15 = v6243;

    // 0x141851960: or r10, r15
    r10 = v8496;

    // 0x141851963: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4145;

    // 0x14185196a: sub rdi, rcx
    rdi = v8505;

    // 0x141851971: sub rdx, rcx
    rdx = v8468;

    // 0x141851978: add r11, rdi
    r11 = v8515;

    // 0x14185197b: sub rdx, rdi
    rdx = v8519;

    // 0x141851981: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6631;

    // 0x141851989: add rsi, r11
    rsi = v8555;

    // 0x14185198c: sub rdx, r11
    rdx = v8537;

    // 0x14185199c: mov r13, qword ptr [rbp - 0x10]
    r13 = v6771;

    // 0x1418519a4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2846;

    // 0x1418519b1: add r11, rsi
    r11 = v8559;

    // 0x1418519b4: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x1418519c0: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3007;

    // 0x1418519c7: sub rcx, rax
    rcx = t90;

    // 0x1418519ce: add rcx, rax
    rcx = v8608;

    // 0x1418519d9: mov rax, qword ptr [rbp - 0xc0]
    rax = v6272;

    // 0x1418519e0: sub rax, r8
    rax = v8669;

    // 0x1418519e3: sub rax, r14
    rax = v8671;

    // 0x1418519e6: mov r11, qword ptr [rbp - 0x28]
    r11 = v8080;

    // 0x1418519ea: sub rax, r11
    rax = v8679;

    // 0x1418519ed: mov rcx, rax
    rcx = v8689;

    // 0x141851a01: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6689;

    // 0x141851a08: sub rcx, r8
    rcx = v8713;

    // 0x141851a0b: sub rcx, r14
    rcx = v8715;

    // 0x141851a0e: sub rcx, r11
    rcx = v8723;

    // 0x141851a11: sub rcx, rax
    rcx = v8731;

    // 0x141851a14: mov rdx, rcx
    rdx = v8739;

    // 0x141851a28: mov rsi, rdi
    rsi = v8553;

    // 0x141851a2b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6829;

    // 0x141851a2f: sub rdx, r8
    rdx = v8765;

    // 0x141851a32: sub rdx, r14
    rdx = v8767;

    // 0x141851a35: sub rdx, r11
    rdx = v8775;

    // 0x141851a38: sub rdx, rax
    rdx = v8783;

    // 0x141851a3b: sub rdx, rcx
    rdx = v8791;

    // 0x141851a3e: mov rdi, rdx
    rdi = v8799;

    // 0x141851a4e: add r8, qword ptr [rbp - 0x90]
    r8 = v2792;

    // 0x141851a55: add r8, r14
    r8 = v8819;

    // 0x141851a58: add r8, r11
    r8 = v8827;

    // 0x141851a5b: add r8, rax
    r8 = v8835;

    // 0x141851a5e: add r8, rcx
    r8 = v8843;

    // 0x141851a72: add rax, rdx
    rax = v8861;

    // 0x141851a87: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4986;

    // 0x141851a8e: imul rax, rdx
    rax = t91;

    // 0x141851a9c: imul rcx, rdx
    rcx = t92;

    // 0x141851aa0: or r10, r9
    r10 = v8383;

    // 0x141851aad: add rdx, rcx
    rdx = t93;

    // 0x141851ab4: sub rcx, r10
    rcx = v8902;

    // 0x141851ac1: add rdx, rcx
    rdx = t94;

    // 0x141851ac8: sub rcx, rdx
    rcx = v8927;

    // 0x141851ad5: add rsi, rcx
    rsi = t95;

    // 0x141851adc: add rax, qword ptr [rbp - 0x128]
    rax = t96;

    // 0x141851ae3: add rax, r10
    rax = v8971;

    // 0x141851ae6: add rax, rdx
    rax = v8979;

    // 0x141851ae9: add rax, rsi
    rax = v8987;

    // 0x141851af6: add rcx, rax
    rcx = t97;

    // 0x141851af9: add rcx, qword ptr [rbp - 0x18]
    rcx = t98;

    // 0x141851b04: pop rbp
    rbp = v2057;

    // 0x1404393f8: mov rsp, r12
    rsp = v8623;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7567;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8162;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8246;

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
    r9 = v8305;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8615;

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
    rdx = v8650;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023595: mov rsi, rdx
    rsi = v9103;

    // 0x140023598: mov rax, rcx
    rax = v9047;

    // 0x1400235a5: mov r10, rcx
    r10 = v9047;

    // 0x1400235a8: imul r10, rdx
    r10 = t99;

    // 0x1400235ac: mov rbx, r10
    rbx = v9189;

    // 0x1400235af: shr rbx, 0x20
    rbx = t100;

    // 0x1400235b3: mov rcx, r10
    rcx = v9189;

    // 0x1400235b6: shr rcx, 0x3c
    rcx = t101;

    // 0x1400235ba: shr rbx, cl
    rbx = t102;

    // 0x1400235c7: xor rbx, r10
    rbx = t103;

    // 0x1400235ca: imul rbx, rdx
    rbx = t104;

    // 0x1400235ce: xor rbx, rax
    rbx = t105;

    // 0x1400235d5: or rsi, r9
    rsi = 0x7fff001ff078;

    // 0x1400235db: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400235ee: imul rdx, rbx
    rdx = t106;

    // 0x1400235fc: xor rdi, rax
    rdi = t107;

    // 0x1400235ff: xor rdi, rdx
    rdi = t108;

    // 0x140023602: imul rbx, rcx
    rbx = t109;

    // 0x14002360d: sub rax, rbx
    rax = t110;

    // 0x140023610: mov rcx, rdi
    rcx = v9280;

    // 0x140023613: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t111;
    *(uint8_t*)0x7fff001fee4e = t112;
    *(uint8_t*)0x7fff001fee4d = t113;
    *(uint8_t*)0x7fff001fee4c = t114;
    *(uint8_t*)0x7fff001fee4b = t115;
    *(uint8_t*)0x7fff001fee4a = t116;
    *(uint8_t*)0x7fff001fee49 = t117;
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
    *(uint8_t*)0x7fff001fee77 = t118;
    *(uint8_t*)0x7fff001fee76 = t119;
    *(uint8_t*)0x7fff001fee75 = t120;
    *(uint8_t*)0x7fff001fee74 = t121;
    *(uint8_t*)0x7fff001fee73 = t122;
    *(uint8_t*)0x7fff001fee72 = t123;
    *(uint8_t*)0x7fff001fee71 = t124;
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
    *(uint8_t*)0x7fff001fee97 = t125;
    *(uint8_t*)0x7fff001fee96 = t126;
    *(uint8_t*)0x7fff001fee95 = t127;
    *(uint8_t*)0x7fff001fee94 = t128;
    *(uint8_t*)0x7fff001fee93 = t129;
    *(uint8_t*)0x7fff001fee92 = t130;
    *(uint8_t*)0x7fff001fee91 = t131;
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
    *(uint8_t*)0x7fff001feecf = t132;
    *(uint8_t*)0x7fff001feece = t133;
    *(uint8_t*)0x7fff001feecd = t134;
    *(uint8_t*)0x7fff001feecc = t135;
    *(uint8_t*)0x7fff001feecb = t136;
    *(uint8_t*)0x7fff001feeca = t137;
    *(uint8_t*)0x7fff001feec9 = t138;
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
    *(uint8_t*)0x7fff001fee27 = t139;
    *(uint8_t*)0x7fff001fee26 = t140;
    *(uint8_t*)0x7fff001fee25 = t141;
    *(uint8_t*)0x7fff001fee24 = t142;
    *(uint8_t*)0x7fff001fee23 = t143;
    *(uint8_t*)0x7fff001fee22 = t144;
    *(uint8_t*)0x7fff001fee21 = t145;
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
    *(uint8_t*)0x7fff001fef2f = t146;
    *(uint8_t*)0x7fff001fef2e = t147;
    *(uint8_t*)0x7fff001fef2d = t148;
    *(uint8_t*)0x7fff001fef2c = t149;
    *(uint8_t*)0x7fff001fef2b = t150;
    *(uint8_t*)0x7fff001fef2a = t151;
    *(uint8_t*)0x7fff001fef29 = t152;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t153;
    *(uint8_t*)0x7fff001fef3e = t154;
    *(uint8_t*)0x7fff001fef3d = t155;
    *(uint8_t*)0x7fff001fef3c = t156;
    *(uint8_t*)0x7fff001fef3b = t157;
    *(uint8_t*)0x7fff001fef3a = t158;
    *(uint8_t*)0x7fff001fef39 = t159;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t160;
    *(uint8_t*)0x7fff001fef46 = t161;
    *(uint8_t*)0x7fff001fef45 = t162;
    *(uint8_t*)0x7fff001fef44 = t163;
    *(uint8_t*)0x7fff001fef43 = t164;
    *(uint8_t*)0x7fff001fef42 = t165;
    *(uint8_t*)0x7fff001fef41 = t166;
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
    *(uint8_t*)0x7fff001fef67 = t167;
    *(uint8_t*)0x7fff001fef66 = t168;
    *(uint8_t*)0x7fff001fef65 = t169;
    *(uint8_t*)0x7fff001fef64 = t170;
    *(uint8_t*)0x7fff001fef63 = t171;
    *(uint8_t*)0x7fff001fef62 = t172;
    *(uint8_t*)0x7fff001fef61 = t173;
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
    *(uint8_t*)0x7fff001fef97 = t174;
    *(uint8_t*)0x7fff001fef96 = t175;
    *(uint8_t*)0x7fff001fef95 = t176;
    *(uint8_t*)0x7fff001fef94 = t177;
    *(uint8_t*)0x7fff001fef93 = t178;
    *(uint8_t*)0x7fff001fef92 = t179;
    *(uint8_t*)0x7fff001fef91 = t180;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t181;
    *(uint8_t*)0x7fff001fef9e = t182;
    *(uint8_t*)0x7fff001fef9d = t183;
    *(uint8_t*)0x7fff001fef9c = t184;
    *(uint8_t*)0x7fff001fef9b = t185;
    *(uint8_t*)0x7fff001fef9a = t186;
    *(uint8_t*)0x7fff001fef99 = t187;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t188;
    *(uint8_t*)0x7fff001fefb6 = t189;
    *(uint8_t*)0x7fff001fefb5 = t190;
    *(uint8_t*)0x7fff001fefb4 = t191;
    *(uint8_t*)0x7fff001fefb3 = t192;
    *(uint8_t*)0x7fff001fefb2 = t193;
    *(uint8_t*)0x7fff001fefb1 = t194;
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

    // 0x140443d5c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14274718c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14274719d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141850723: push rbp
    *(uint8_t*)0x7fff001fee37 = t167;
    *(uint8_t*)0x7fff001fee36 = t168;
    *(uint8_t*)0x7fff001fee35 = t169;
    *(uint8_t*)0x7fff001fee34 = t170;
    *(uint8_t*)0x7fff001fee33 = t171;
    *(uint8_t*)0x7fff001fee32 = t172;
    *(uint8_t*)0x7fff001fee31 = t173;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141850732: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x87;
    *(uint8_t*)0x7fff001feda6 = 0xc6;
    *(uint8_t*)0x7fff001feda5 = 0x28;
    *(uint8_t*)0x7fff001feda4 = 0xd0;
    *(uint8_t*)0x7fff001feda3 = 0xf4;
    *(uint8_t*)0x7fff001feda2 = 0x8d;
    *(uint8_t*)0x7fff001feda1 = 0xf3;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x14185073e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t195;
    *(uint8_t*)0x7fff001fed46 = t196;
    *(uint8_t*)0x7fff001fed45 = t197;
    *(uint8_t*)0x7fff001fed44 = t198;
    *(uint8_t*)0x7fff001fed43 = t199;
    *(uint8_t*)0x7fff001fed42 = t200;
    *(uint8_t*)0x7fff001fed41 = t201;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x14185074a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t202;
    *(uint8_t*)0x7fff001fed26 = t203;
    *(uint8_t*)0x7fff001fed25 = t204;
    *(uint8_t*)0x7fff001fed24 = t205;
    *(uint8_t*)0x7fff001fed23 = t206;
    *(uint8_t*)0x7fff001fed22 = t207;
    *(uint8_t*)0x7fff001fed21 = t208;
    *(uint64_t*)0x7fff001fed20 = v2818;

    // 0x141850756: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x141850787: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc5b586684517b274;

    // 0x141850796: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v2876;

    // 0x1418507ec: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t209;
    *(uint8_t*)0x7fff001fed2e = t210;
    *(uint8_t*)0x7fff001fed2d = t211;
    *(uint8_t*)0x7fff001fed2c = t212;
    *(uint8_t*)0x7fff001fed2b = t213;
    *(uint8_t*)0x7fff001fed2a = t214;
    *(uint8_t*)0x7fff001fed29 = t215;
    *(uint64_t*)0x7fff001fed28 = v2968;

    // 0x1418507fb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2981;

    // 0x141850807: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t216;
    *(uint8_t*)0x7fff001fedbe = t217;
    *(uint8_t*)0x7fff001fedbd = t218;
    *(uint8_t*)0x7fff001fedbc = t219;
    *(uint8_t*)0x7fff001fedbb = t220;
    *(uint8_t*)0x7fff001fedba = t221;
    *(uint8_t*)0x7fff001fedb9 = t222;
    *(uint64_t*)0x7fff001fedb8 = v2994;

    // 0x141850813: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t223;
    *(uint8_t*)0x7fff001fed16 = t224;
    *(uint8_t*)0x7fff001fed15 = t225;
    *(uint8_t*)0x7fff001fed14 = t226;
    *(uint8_t*)0x7fff001fed13 = t227;
    *(uint8_t*)0x7fff001fed12 = t228;
    *(uint8_t*)0x7fff001fed11 = t229;
    *(uint64_t*)0x7fff001fed10 = v3007;

    // 0x141850824: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v2960;

    // 0x14185082b: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2844;

    // 0x141850842: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x95;
    *(uint8_t*)0x7fff001fede6 = 0xc5;
    *(uint8_t*)0x7fff001fede5 = 0xc;
    *(uint8_t*)0x7fff001fede4 = 0xcc;
    *(uint8_t*)0x7fff001fede3 = 0x5d;
    *(uint8_t*)0x7fff001fede2 = 0x29;
    *(uint8_t*)0x7fff001fede1 = 0x3a;
    *(uint64_t*)0x7fff001fede0 = v2846;

    // 0x141850862: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3098;

    // 0x141850886: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x14185093a: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3219;

    // 0x141850950: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3375;

    // 0x141850993: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3455;

    // 0x141850a16: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3155;

    // 0x141850a3c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3536;

    // 0x141850a8e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2638aafdbda4325e;

    // 0x141850aa1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3784;

    // 0x141850aa9: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3048;

    // 0x141850b30: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3952;

    // 0x141850bdf: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4145;

    // 0x141850bfb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4183;

    // 0x141850d33: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfda1f90833d3d888;

    // 0x141850d40: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4568;

    // 0x141850e4d: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4882;

    // 0x141850e96: cmp rbx, rax
    *(bytes<0>*)<sym> = t230;

    // 0x141850ea1: and eax, edi
    *(bytes<0>*)<sym> = t231;

    // 0x141850ea3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t232;
    *(uint8_t*)0x7fff001fed4e = t233;
    *(uint8_t*)0x7fff001fed4d = t234;
    *(uint8_t*)0x7fff001fed4c = t235;
    *(uint8_t*)0x7fff001fed4b = t236;
    *(uint8_t*)0x7fff001fed4a = t237;
    *(uint8_t*)0x7fff001fed49 = t238;
    *(uint64_t*)0x7fff001fed48 = v4986;

    // 0x141850eb5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5010;

    // 0x141850eca: test r8, r8
    *(bytes<0>*)<sym> = v4263;

    // 0x141850edd: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5062;

    // 0x141850eeb: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4406;

    // 0x141850f17: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x15;
    *(uint8_t*)0x7fff001fed56 = 0xd;
    *(uint8_t*)0x7fff001fed55 = 0xba;
    *(uint8_t*)0x7fff001fed54 = 0x70;
    *(uint8_t*)0x7fff001fed53 = 0x6;
    *(uint8_t*)0x7fff001fed52 = 0x8d;
    *(uint8_t*)0x7fff001fed51 = 0xc3;
    *(uint64_t*)0x7fff001fed50 = v5142;

    // 0x141850f60: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x8d;
    *(uint8_t*)0x7fff001fed5e = 0xb6;
    *(uint8_t*)0x7fff001fed5d = 0x6c;
    *(uint8_t*)0x7fff001fed5c = 0x90;
    *(uint8_t*)0x7fff001fed5b = 0x4c;
    *(uint8_t*)0x7fff001fed5a = 0xf1;
    *(uint8_t*)0x7fff001fed59 = 0xab;
    *(uint64_t*)0x7fff001fed58 = v5237;

    // 0x141850f88: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5289;

    // 0x141850f93: cmp qword ptr [rbp - 0x20], 0
    *(bytes<0>*)<sym> = v3455;

    // 0x141850fab: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5336;

    // 0x141850fe0: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x2e;
    *(uint8_t*)0x7fff001fed66 = 0x23;
    *(uint8_t*)0x7fff001fed65 = 0x48;
    *(uint8_t*)0x7fff001fed64 = 0x71;
    *(uint8_t*)0x7fff001fed63 = 0x4a;
    *(uint8_t*)0x7fff001fed62 = 0x4f;
    *(uint8_t*)0x7fff001fed61 = 0xfd;
    *(uint64_t*)0x7fff001fed60 = v5405;

    // 0x1418510f0: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5330;

    // 0x141851103: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc4de39ce80ad6b48;

    // 0x141851116: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5771;

    // 0x141851149: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xd3;
    *(uint8_t*)0x7fff001fed6e = 0x41;
    *(uint8_t*)0x7fff001fed6d = 0x98;
    *(uint8_t*)0x7fff001fed6c = 0x4f;
    *(uint8_t*)0x7fff001fed6b = 0xa9;
    *(uint8_t*)0x7fff001fed6a = 0x3d;
    *(uint8_t*)0x7fff001fed69 = 0x5c;
    *(uint64_t*)0x7fff001fed68 = v5842;

    // 0x141851159: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5457;

    // 0x141851268: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf700b708e5fab929;

    // 0x141851297: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6243;

    // 0x1418512a5: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x55;
    *(uint8_t*)0x7fff001fed76 = 0xb9;
    *(uint8_t*)0x7fff001fed75 = 0x74;
    *(uint8_t*)0x7fff001fed74 = 0xa8;
    *(uint8_t*)0x7fff001fed73 = 0x71;
    *(uint8_t*)0x7fff001fed72 = 0x13;
    *(uint8_t*)0x7fff001fed71 = 0xdb;
    *(uint64_t*)0x7fff001fed70 = v6272;

    // 0x1418513c7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x592d29c2d326b8af;

    // 0x14185140a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x65;
    *(uint8_t*)0x7fff001fed7e = 0xf7;
    *(uint8_t*)0x7fff001fed7d = 0xe9;
    *(uint8_t*)0x7fff001fed7c = 0x16;
    *(uint8_t*)0x7fff001fed7b = 0x23;
    *(uint8_t*)0x7fff001fed7a = 0x98;
    *(uint8_t*)0x7fff001fed79 = 0xd1;
    *(uint64_t*)0x7fff001fed78 = v6689;

    // 0x141851472: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x83;
    *(uint8_t*)0x7fff001fedde = 0x85;
    *(uint8_t*)0x7fff001feddd = 0xf4;
    *(uint8_t*)0x7fff001feddc = 0xb2;
    *(uint8_t*)0x7fff001feddb = 0xd9;
    *(uint8_t*)0x7fff001fedda = 0x6c;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v6829;

    // 0x14185147a: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6631;

    // 0x1418514d0: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6771;

    // 0x1418514d7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t239;
    *(uint8_t*)0x7fff001fee1e = t240;
    *(uint8_t*)0x7fff001fee1d = t241;
    *(uint8_t*)0x7fff001fee1c = t242;
    *(uint8_t*)0x7fff001fee1b = t243;
    *(uint8_t*)0x7fff001fee1a = t244;
    *(uint8_t*)0x7fff001fee19 = t245;
    *(uint64_t*)0x7fff001fee18 = v7013;

    // 0x1418514f1: mov eax, edx
    *(bytes<0>*)<sym> = t246;

    // 0x1418514f3: and eax, 0x28a35044
    *(bytes<0>*)<sym> = t247;

    // 0x1418514f8: add eax, eax
    *(bytes<0>*)<sym> = t248;

    // 0x141851535: and eax, 0x4316f76
    *(bytes<0>*)<sym> = t249;

    // 0x141851542: cmp r10, rdx
    *(bytes<0>*)<sym> = t250;

    // 0x141851548: or eax, esi
    *(bytes<0>*)<sym> = t251;

    // 0x14185154a: cmp rdx, rcx
    *(bytes<0>*)<sym> = t252;

    // 0x14185154d: adc r8d, 0
    *(bytes<0>*)<sym> = t253;

    // 0x141851551: sub r8d, eax
    *(bytes<0>*)<sym> = t254;

    // 0x141851554: add r8d, 0xa18b7bb
    *(bytes<0>*)<sym> = t255;

    // 0x1418516fb: cmp r8, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141851736: cmp r11, r12
    *(bytes<0>*)<sym> = v7619;

    // 0x14185173c: cmp rdi, r12
    *(bytes<0>*)<sym> = v7661;

    // 0x141851758: cmp rbx, r10
    *(bytes<0>*)<sym> = v7716;

    // 0x141851763: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t256;
    *(uint8_t*)0x7fff001fee46 = t257;
    *(uint8_t*)0x7fff001fee45 = t258;
    *(uint8_t*)0x7fff001fee44 = t259;
    *(uint8_t*)0x7fff001fee43 = t260;
    *(uint8_t*)0x7fff001fee42 = t261;
    *(uint8_t*)0x7fff001fee41 = t262;
    *(uint64_t*)0x7fff001fee40 = v7910;

    // 0x141851766: mov qword ptr [rcx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
    *(uint64_t*)0x7fff001fee48 = v7567;

    // 0x1418517f9: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8080;

    // 0x141851830: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0xb0;
    *(uint8_t*)0x7fff001fee76 = 0xf;
    *(uint8_t*)0x7fff001fee75 = 0x82;
    *(uint8_t*)0x7fff001fee74 = 0xe5;
    *(uint8_t*)0x7fff001fee73 = 0xf1;
    *(uint8_t*)0x7fff001fee72 = 0x25;
    *(uint8_t*)0x7fff001fee71 = 0xd3;
    *(uint64_t*)0x7fff001fee70 = v8162;

    // 0x14185187d: mov qword ptr [rdi + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v8246;

    // 0x1418518af: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0xf;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v8305;

    // 0x1418519b8: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8615;

    // 0x1418519d1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x7;
    *(uint64_t*)0x7fff001fefb0 = v8650;

    // 0x141851a75: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8873;

    // 0x1404393fb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x140439400;

    // 0x140439408: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x94;
    *(uint64_t*)0x7fff001feff8 = 0x14043940c;

    // 0x14002358c: push r14
    *(uint8_t*)0x7fff001feff7 = t270;
    *(uint8_t*)0x7fff001feff6 = t271;
    *(uint8_t*)0x7fff001feff5 = t272;
    *(uint8_t*)0x7fff001feff4 = t273;
    *(uint8_t*)0x7fff001feff3 = t274;
    *(uint8_t*)0x7fff001feff2 = t275;
    *(uint8_t*)0x7fff001feff1 = t276;
    *(uint64_t*)0x7fff001feff0 = v9059;

    // 0x14002358e: push rsi
    *(uint8_t*)0x7fff001fefef = t277;
    *(uint8_t*)0x7fff001fefee = t278;
    *(uint8_t*)0x7fff001fefed = t279;
    *(uint8_t*)0x7fff001fefec = t280;
    *(uint8_t*)0x7fff001fefeb = t281;
    *(uint8_t*)0x7fff001fefea = t282;
    *(uint8_t*)0x7fff001fefe9 = t283;
    *(uint64_t*)0x7fff001fefe8 = v9067;

    // 0x14002358f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t284;
    *(uint8_t*)0x7fff001fefe6 = t285;
    *(uint8_t*)0x7fff001fefe5 = t286;
    *(uint8_t*)0x7fff001fefe4 = t287;
    *(uint8_t*)0x7fff001fefe3 = t288;
    *(uint8_t*)0x7fff001fefe2 = t289;
    *(uint8_t*)0x7fff001fefe1 = t290;
    *(uint64_t*)0x7fff001fefe0 = v9099;

    // 0x140023590: push rbx
    *(uint8_t*)0x7fff001fefdf = t291;
    *(uint8_t*)0x7fff001fefde = t292;
    *(uint8_t*)0x7fff001fefdd = t293;
    *(uint8_t*)0x7fff001fefdc = t294;
    *(uint8_t*)0x7fff001fefdb = t295;
    *(uint8_t*)0x7fff001fefda = t296;
    *(uint8_t*)0x7fff001fefd9 = t297;
    *(uint64_t*)0x7fff001fefd8 = v9097;

    // 0x1400235d8: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff07f = 0xb0;
    *(uint8_t*)0x7fff001ff07e = 0xf;
    *(uint8_t*)0x7fff001ff07d = 0x82;
    *(uint8_t*)0x7fff001ff07c = 0xe5;
    *(uint8_t*)0x7fff001ff07b = 0xf1;
    *(uint8_t*)0x7fff001ff07a = 0x25;
    *(uint8_t*)0x7fff001ff079 = 0xd3;
    *(uint64_t*)0x7fff001ff078 = v9053;

    // 0x140023613: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x36;
    *(uint64_t*)0x7fff001fefa8 = 0x140023615;

    // 0x2f4760f5c6bb3b39: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t298;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t298;

    // 0x2f4760f5c6bb3b3b: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t299;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t299;

    // 0x2f4760f5c6bb3b3d: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t300;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t300;

    // 0x2f4760f5c6bb3b3f: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t301;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t301;

    // 0x2f4760f5c6bb3b41: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t302;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t302;

    // 0x2f4760f5c6bb3b43: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t303;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t303;

    // 0x2f4760f5c6bb3b45: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t304;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t304;

    // 0x2f4760f5c6bb3b47: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t305;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t305;

    // 0x2f4760f5c6bb3b49: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t306;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t306;

    // 0x2f4760f5c6bb3b4b: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t307;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t307;

    // 0x2f4760f5c6bb3b4d: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t308;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t308;

    // 0x2f4760f5c6bb3b4f: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t309;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t309;

    // 0x2f4760f5c6bb3b51: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t310;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t310;

    // 0x2f4760f5c6bb3b53: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t311;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t311;

    // 0x2f4760f5c6bb3b55: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t312;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t312;

    // 0x2f4760f5c6bb3b57: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t313;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t313;

    // 0x2f4760f5c6bb3b59: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t314;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t314;

    // 0x2f4760f5c6bb3b5b: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t315;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t315;

    // 0x2f4760f5c6bb3b5d: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t316;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t316;

    // 0x2f4760f5c6bb3b5f: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t317;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t317;

    // 0x2f4760f5c6bb3b61: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t318;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t318;

    // 0x2f4760f5c6bb3b63: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t319;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t319;

    // 0x2f4760f5c6bb3b65: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t320;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t320;

    // 0x2f4760f5c6bb3b67: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t321;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t321;

    // 0x2f4760f5c6bb3b69: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t322;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t322;

    // 0x2f4760f5c6bb3b6b: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t323;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t323;

    // 0x2f4760f5c6bb3b6d: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t324;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t324;

    // 0x2f4760f5c6bb3b6f: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t325;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t325;

    // 0x2f4760f5c6bb3b71: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t326;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t326;

    // 0x2f4760f5c6bb3b73: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t327;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t327;

    // 0x2f4760f5c6bb3b75: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t328;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t328;

    // 0x2f4760f5c6bb3b77: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t329;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t329;

    // 0x2f4760f5c6bb3b79: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t330;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t330;

    // 0x2f4760f5c6bb3b7b: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t331;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t331;

    // 0x2f4760f5c6bb3b7d: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t332;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t332;

    // 0x2f4760f5c6bb3b7f: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t333;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t333;

    // 0x2f4760f5c6bb3b81: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t334;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t334;

    // 0x2f4760f5c6bb3b83: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t335;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t335;

    // 0x2f4760f5c6bb3b85: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t336;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t336;

    // 0x2f4760f5c6bb3b87: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t337;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t337;

    // 0x2f4760f5c6bb3b89: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t338;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t338;

    // 0x2f4760f5c6bb3b8b: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t339;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t339;

    // 0x2f4760f5c6bb3b8d: add byte ptr [rax], al
    *(uint8_t*)0x2f4760f5c6bb3b39 = t340;
    *(uint8_t*)0x2f4760f5c6bb3b39 = t340;
```

# Devirtualized pseudocode — chain driver_14044f368

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044f368` |
| seed | `0xdc306bd8a90c9b52` |
| insns_emulated | `3605` |
| expected_insns | `939` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafe175` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 884 |
| raw mem_writes | 6365 |
| stmts after lifting | 2125 |
| constant-only writes before fold | 1368 |
| constant-only writes after fold  | 1368 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 718 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafe177
```

## CSE common sub-expressions

```
    t1 = (v4799 ^ v4797)
    t2 = (v4801 * v4797)
    t3 = (v4812 >> 0x3c)
    t4 = (v4821 >> 0x20)
    t5 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
    t6 = (v4830 ^ v4808)
    t7 = (v4846 ^ v4844)
    t8 = (v4848 * v4844)
    t9 = (v4859 >> 0x3c)
   t10 = (v4868 >> 0x20)
   t11 = (v4870 >> (zext<64>(extract<7:0>(v4861)) & 0x3f))
   t12 = (v4837 * v4797)
   t13 = (v4877 ^ v4855)
   t14 = (v4888 * v4844)
   t15 = (v4884 ^ v4895)
   t16 = (v4908 ^ v4906)
   t17 = (v4912 * v4906)
   t18 = (v4923 >> 0x3c)
   t19 = (v4932 >> 0x20)
   t20 = (v4934 >> (zext<64>(extract<7:0>(v4925)) & 0x3f))
   t21 = (v4948 + v4899)
   t22 = (v4941 ^ v4919)
   t23 = (v4958 * v4906)
   t24 = (v4965 ^ v4895)
   t25 = (v4976 ^ v4969)
   t26 = (v4987 ^ v4985)
   t27 = (v5000 * v4985)
   t28 = (v5011 >> 0x3c)
   t29 = (v5020 >> 0x20)
   t30 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t31 = (v5029 ^ v5007)
   t32 = (v5036 * v4985)
   t33 = (v5043 ^ v4895)
   t34 = (v5054 ^ v5047)
   t35 = (v5056 | v4978)
   t36 = concat(0x0, ((v5075 == 1) ? 0x1 : 0x0))
   t37 = (v5081 ^ v5079)
   t38 = (v5083 * v5079)
   t39 = (v5094 >> 0x3c)
   t40 = (v5103 >> 0x20)
   t41 = (v5105 >> (zext<64>(extract<7:0>(v5096)) & 0x3f))
   t42 = (v5112 ^ v5090)
   t43 = (v5119 * v5079)
   t44 = (v5126 ^ v4895)
   t45 = concat(0x0, ((v5152 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5200)
   t47 = (v5201 * v4950)
   t48 = (v5403 - v5208)
   t49 = concat(extract<63:8>(v4910), 0x0)
   t50 = (v5413 + v5208)
   t51 = (v5634 - v5626)
   t52 = (v5644 + v5636)
   t53 = (v5866 - v5658)
   t54 = (v6057 - v5658)
   t55 = (v6064 - v5889)
   t56 = (v6080 + v6072)
   t57 = (v6366 + v5658)
   t58 = (v6376 - v6368)
   t59 = (v6542 - v5658)
   t60 = (v6549 - v5889)
   t61 = (v6565 - v6399)
   t62 = (v6581 + v6573)
   t63 = (v6368 + v4163)
   t64 = (v6591 + v6399)
   t65 = (v6607 + v6599)
   t66 = (v6668 - v6670)
   t67 = (v6690 - v6670)
   t68 = (v6670 + v6709)
   t69 = (v6680 - v6709)
   t70 = (v6736 + v6713)
   t71 = concat(extract<63:8>(v6399), 0x0)
   t72 = concat(extract<63:8>(v6740), 0x1)
   t73 = zext<?>(v6853)
   t74 = (v6904 - v6896)
   t75 = (v6914 + v6896)
   t76 = (v6926 - v6918)
   t77 = concat(extract<63:8>(v6740), 0x0)
   t78 = (v6936 + v6918)
   t79 = (v7502 + v6634)
   t80 = extract<63:56>(v2048)
   t81 = extract<55:48>(v2048)
   t82 = extract<47:40>(v2048)
   t83 = extract<39:32>(v2048)
   t84 = extract<31:24>(v2048)
   t85 = extract<23:16>(v2048)
   t86 = extract<15:8>(v2048)
   t87 = extract<63:56>(v2050)
   t88 = extract<55:48>(v2050)
   t89 = extract<47:40>(v2050)
   t90 = extract<39:32>(v2050)
   t91 = extract<31:24>(v2050)
   t92 = extract<23:16>(v2050)
   t93 = extract<15:8>(v2050)
   t94 = extract<63:56>(v2054)
   t95 = extract<55:48>(v2054)
   t96 = extract<47:40>(v2054)
   t97 = extract<39:32>(v2054)
   t98 = extract<31:24>(v2054)
   t99 = extract<23:16>(v2054)
  t100 = extract<15:8>(v2054)
  t101 = extract<63:56>(v2058)
  t102 = extract<55:48>(v2058)
  t103 = extract<47:40>(v2058)
  t104 = extract<39:32>(v2058)
  t105 = extract<31:24>(v2058)
  t106 = extract<23:16>(v2058)
  t107 = extract<15:8>(v2058)
  t108 = extract<63:56>(v2056)
  t109 = extract<55:48>(v2056)
  t110 = extract<47:40>(v2056)
  t111 = extract<39:32>(v2056)
  t112 = extract<31:24>(v2056)
  t113 = extract<23:16>(v2056)
  t114 = extract<15:8>(v2056)
  t115 = extract<63:56>(v2051)
  t116 = extract<55:48>(v2051)
  t117 = extract<47:40>(v2051)
  t118 = extract<39:32>(v2051)
  t119 = extract<31:24>(v2051)
  t120 = extract<23:16>(v2051)
  t121 = extract<15:8>(v2051)
  t122 = extract<63:56>(v2053)
  t123 = extract<55:48>(v2053)
  t124 = extract<47:40>(v2053)
  t125 = extract<39:32>(v2053)
  t126 = extract<31:24>(v2053)
  t127 = extract<23:16>(v2053)
  t128 = extract<15:8>(v2053)
  t129 = extract<63:56>(v2055)
  t130 = extract<55:48>(v2055)
  t131 = extract<47:40>(v2055)
  t132 = extract<39:32>(v2055)
  t133 = extract<31:24>(v2055)
  t134 = extract<23:16>(v2055)
  t135 = extract<15:8>(v2055)
  t136 = extract<63:56>(v2057)
  t137 = extract<55:48>(v2057)
  t138 = extract<47:40>(v2057)
  t139 = extract<39:32>(v2057)
  t140 = extract<31:24>(v2057)
  t141 = extract<23:16>(v2057)
  t142 = extract<15:8>(v2057)
  t143 = extract<63:56>(v2403)
  t144 = extract<55:48>(v2403)
  t145 = extract<47:40>(v2403)
  t146 = extract<39:32>(v2403)
  t147 = extract<31:24>(v2403)
  t148 = extract<23:16>(v2403)
  t149 = extract<15:8>(v2403)
  t150 = extract<63:56>(v2059)
  t151 = extract<55:48>(v2059)
  t152 = extract<47:40>(v2059)
  t153 = extract<39:32>(v2059)
  t154 = extract<31:24>(v2059)
  t155 = extract<23:16>(v2059)
  t156 = extract<15:8>(v2059)
  t157 = extract<63:56>(v2049)
  t158 = extract<55:48>(v2049)
  t159 = extract<47:40>(v2049)
  t160 = extract<39:32>(v2049)
  t161 = extract<31:24>(v2049)
  t162 = extract<23:16>(v2049)
  t163 = extract<15:8>(v2049)
  t164 = extract<63:56>(v4176)
  t165 = extract<55:48>(v4176)
  t166 = extract<47:40>(v4176)
  t167 = extract<39:32>(v4176)
  t168 = extract<31:24>(v4176)
  t169 = extract<23:16>(v4176)
  t170 = extract<15:8>(v4176)
  t171 = extract<63:56>(v4191)
  t172 = extract<55:48>(v4191)
  t173 = extract<47:40>(v4191)
  t174 = extract<39:32>(v4191)
  t175 = extract<31:24>(v4191)
  t176 = extract<23:16>(v4191)
  t177 = extract<15:8>(v4191)
  t178 = extract<63:56>(v4204)
  t179 = extract<55:48>(v4204)
  t180 = extract<47:40>(v4204)
  t181 = extract<39:32>(v4204)
  t182 = extract<31:24>(v4204)
  t183 = extract<23:16>(v4204)
  t184 = extract<15:8>(v4204)
  t185 = extract<63:56>(v4219)
  t186 = extract<55:48>(v4219)
  t187 = extract<47:40>(v4219)
  t188 = extract<39:32>(v4219)
  t189 = extract<31:24>(v4219)
  t190 = extract<23:16>(v4219)
  t191 = extract<15:8>(v4219)
  t192 = extract<63:56>(v4232)
  t193 = extract<55:48>(v4232)
  t194 = extract<47:40>(v4232)
  t195 = extract<39:32>(v4232)
  t196 = extract<31:24>(v4232)
  t197 = extract<23:16>(v4232)
  t198 = extract<15:8>(v4232)
  t199 = extract<63:56>(v4245)
  t200 = extract<55:48>(v4245)
  t201 = extract<47:40>(v4245)
  t202 = extract<39:32>(v4245)
  t203 = extract<31:24>(v4245)
  t204 = extract<23:16>(v4245)
  t205 = extract<15:8>(v4245)
  t206 = extract<63:56>(v4910)
  t207 = extract<55:48>(v4910)
  t208 = extract<47:40>(v4910)
  t209 = extract<39:32>(v4910)
  t210 = extract<31:24>(v4910)
  t211 = extract<23:16>(v4910)
  t212 = extract<15:8>(v4910)
  t213 = (v5130 - v5137)
  t214 = (extract<31:0>(v5158) & extract<31:0>(v5077))
  t215 = extract<63:56>(v6634)
  t216 = extract<55:48>(v6634)
  t217 = extract<47:40>(v6634)
  t218 = extract<39:32>(v6634)
  t219 = extract<31:24>(v6634)
  t220 = extract<23:16>(v6634)
  t221 = extract<15:8>(v6634)
  t222 = extract<63:56>(v6740)
  t223 = extract<55:48>(v6740)
  t224 = extract<47:40>(v6740)
  t225 = extract<39:32>(v6740)
  t226 = extract<31:24>(v6740)
  t227 = extract<23:16>(v6740)
  t228 = extract<15:8>(v6740)
  t229 = (extract<31:0>(v6688) * 0x58d98e57)
  t230 = extract<63:56>(v7011)
  t231 = extract<55:48>(v7011)
  t232 = extract<47:40>(v7011)
  t233 = extract<39:32>(v7011)
  t234 = extract<31:24>(v7011)
  t235 = extract<23:16>(v7011)
  t236 = extract<15:8>(v7011)
  t237 = extract<63:56>(v7046)
  t238 = extract<55:48>(v7046)
  t239 = extract<47:40>(v7046)
  t240 = extract<39:32>(v7046)
  t241 = extract<31:24>(v7046)
  t242 = extract<23:16>(v7046)
  t243 = extract<15:8>(v7046)
  t244 = extract<63:56>(v7101)
  t245 = extract<55:48>(v7101)
  t246 = extract<47:40>(v7101)
  t247 = extract<39:32>(v7101)
  t248 = extract<31:24>(v7101)
  t249 = extract<23:16>(v7101)
  t250 = extract<15:8>(v7101)
  t251 = extract<63:56>(v7134)
  t252 = extract<55:48>(v7134)
  t253 = extract<47:40>(v7134)
  t254 = extract<39:32>(v7134)
  t255 = extract<31:24>(v7134)
  t256 = extract<23:16>(v7134)
  t257 = extract<15:8>(v7134)
  t258 = extract<63:56>(v7169)
  t259 = extract<55:48>(v7169)
  t260 = extract<47:40>(v7169)
  t261 = extract<39:32>(v7169)
  t262 = extract<31:24>(v7169)
  t263 = extract<23:16>(v7169)
  t264 = extract<15:8>(v7169)
  t265 = extract<63:56>(v7204)
  t266 = extract<55:48>(v7204)
  t267 = extract<47:40>(v7204)
  t268 = extract<39:32>(v7204)
  t269 = extract<31:24>(v7204)
  t270 = extract<23:16>(v7204)
  t271 = extract<15:8>(v7204)
  t272 = extract<63:56>(v7239)
  t273 = extract<55:48>(v7239)
  t274 = extract<47:40>(v7239)
  t275 = extract<39:32>(v7239)
  t276 = extract<31:24>(v7239)
  t277 = extract<23:16>(v7239)
  t278 = extract<15:8>(v7239)
  t279 = extract<7:0>(v7576)
  t280 = (0x2 * extract<7:0>(v7576))
  t281 = (0x3 * extract<7:0>(v7576))
  t282 = (0x4 * extract<7:0>(v7576))
  t283 = (0x5 * extract<7:0>(v7576))
  t284 = (0x6 * extract<7:0>(v7576))
  t285 = (0x7 * extract<7:0>(v7576))
  t286 = (0x8 * extract<7:0>(v7576))
  t287 = (0x9 * extract<7:0>(v7576))
  t288 = (0xa * extract<7:0>(v7576))
  t289 = (0xb * extract<7:0>(v7576))
  t290 = (0xc * extract<7:0>(v7576))
  t291 = (0xd * extract<7:0>(v7576))
  t292 = (0xe * extract<7:0>(v7576))
  t293 = (0xf * extract<7:0>(v7576))
  t294 = (0x10 * extract<7:0>(v7576))
  t295 = (0x11 * extract<7:0>(v7576))
  t296 = (0x12 * extract<7:0>(v7576))
  t297 = (0x13 * extract<7:0>(v7576))
  t298 = (0x14 * extract<7:0>(v7576))
  t299 = (0x15 * extract<7:0>(v7576))
  t300 = (0x16 * extract<7:0>(v7576))
  t301 = (0x17 * extract<7:0>(v7576))
  t302 = (0x18 * extract<7:0>(v7576))
  t303 = (0x19 * extract<7:0>(v7576))
  t304 = (0x1a * extract<7:0>(v7576))
  t305 = (0x1b * extract<7:0>(v7576))
  t306 = (0x1c * extract<7:0>(v7576))
  t307 = (0x1d * extract<7:0>(v7576))
  t308 = (0x1e * extract<7:0>(v7576))
  t309 = (0x1f * extract<7:0>(v7576))
  t310 = (0x20 * extract<7:0>(v7576))
  t311 = (0x21 * extract<7:0>(v7576))
  t312 = (0x22 * extract<7:0>(v7576))
  t313 = (0x23 * extract<7:0>(v7576))
  t314 = (0x24 * extract<7:0>(v7576))
  t315 = (0x25 * extract<7:0>(v7576))
  t316 = (0x26 * extract<7:0>(v7576))
  t317 = (0x27 * extract<7:0>(v7576))
  t318 = (0x28 * extract<7:0>(v7576))
  t319 = (0x29 * extract<7:0>(v7576))
  t320 = (0x2a * extract<7:0>(v7576))
  t321 = (0x2b * extract<7:0>(v7576))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142290843: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bcada4: mov rbp, rsp
    rbp = v2770;

    // 0x142bcadae: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x142bcadb6: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142bcadc5: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142bcadcd: mov r9, r12
    r9 = v2673;

    // 0x142bcae01: mov r8, rdi
    r8 = v2851;

    // 0x142bcae15: mov rdi, rdx
    rdi = v2807;

    // 0x142bcae22: mov rdx, r10
    rdx = v2792;

    // 0x142bcae43: imul r12, r8
    r12 = v2914;

    // 0x142bcae7d: imul rax, rdx
    rax = v2983;

    // 0x142bcae93: mov r8, rdx
    r8 = v3012;

    // 0x142bcaeba: imul rdx, r8
    rdx = v3054;

    // 0x142bcaefc: mov rdx, rcx
    rdx = v3148;

    // 0x142bcaeff: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2406;

    // 0x142bcaf06: mov r11, r9
    r11 = v2809;

    // 0x142bcaf0e: mov r14, rcx
    r14 = v3158;

    // 0x142bcaf14: mov r15, rcx
    r15 = v3158;

    // 0x142bcaf17: mov rbx, rcx
    rbx = v3158;

    // 0x142bcaf2c: mov rax, r8
    rax = v3202;

    // 0x142bcaf3a: mov rcx, r10
    rcx = v3215;

    // 0x142bcaf4c: add rcx, rsi
    rcx = v3228;

    // 0x142bcaf4f: mov r13, rcx
    r13 = v3243;

    // 0x142bcaf52: add rcx, rax
    rcx = v3208;

    // 0x142bcaf6f: mov rsi, rcx
    rsi = v3253;

    // 0x142bcaf79: mov rax, rcx
    rax = v3253;

    // 0x142bcaf7c: add rcx, r9
    rcx = v3277;

    // 0x142bcaf7f: add rsi, rsi
    rsi = v3281;

    // 0x142bcaf82: mov r9, rcx
    r9 = v3301;

    // 0x142bcaf85: sub rcx, rsi
    rcx = v3301;

    // 0x142bcaf9f: imul rdx, qword ptr [rbp - 0x20]
    rdx = v3156;

    // 0x142bcafb2: mov rsi, rdi
    rsi = v3270;

    // 0x142bcafbd: mov rax, rbx
    rax = v3175;

    // 0x142bcb037: mov rdi, rsi
    rdi = v3613;

    // 0x142bcb03e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3158;

    // 0x142bcb04d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2875;

    // 0x142bcb05a: mov r8, qword ptr [rbp - 0x10]
    r8 = v3361;

    // 0x142bcb07a: add rdx, rax
    rdx = v3688;

    // 0x142bcb07d: add r11, rdx
    r11 = v3710;

    // 0x142bcb091: imul rsi, qword ptr [rbp - 0x18]
    rsi = v3736;

    // 0x142bcb0c2: mov rdx, r11
    rdx = v3718;

    // 0x142bcb0c9: mov r13, r11
    r13 = v3718;

    // 0x142bcb0cc: mov rax, r11
    rax = v3718;

    // 0x142bcb10e: mov r15, rax
    r15 = v3808;

    // 0x142bcb115: mov r10, rax
    r10 = v3808;

    // 0x142bcb175: mov rdx, rax
    rdx = v4095;

    // 0x142bcb196: imul rcx, qword ptr [rbp - 0x38]
    rcx = v4141;

    // 0x142bcb19e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3160;

    // 0x142bcb1a2: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x142bcb1a9: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x142bcb1b5: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x142bcb1c0: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x142bcb1ce: mov r10, qword ptr [rcx + 0xf8]
    r10 = v2053;

    // 0x142bcb1d5: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x142bcb1e3: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x142bcb1f1: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x142bcb217: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2792;

    // 0x142bcb21e: mov rcx, rdi
    rcx = v4273;

    // 0x142bcb239: mov r15, qword ptr [rbp - 0x70]
    r15 = v2875;

    // 0x142bcb240: mov rdx, rcx
    rdx = v4283;

    // 0x142bcb267: mov r12, qword ptr [rbp - 0x18]
    r12 = v2943;

    // 0x142bcb271: imul rsi, rdx
    rsi = v4314;

    // 0x142bcb288: mov rsi, rcx
    rsi = v4283;

    // 0x142bcb29b: imul rdi, rdx
    rdi = v4389;

    // 0x142bcb2b6: mov rsi, rcx
    rsi = v4283;

    // 0x142bcb2c9: imul rdi, rdx
    rdi = v4449;

    // 0x142bcb2e4: mov rsi, rcx
    rsi = v4283;

    // 0x142bcb2f7: imul rdi, rdx
    rdi = v4509;

    // 0x142bcb319: mov rsi, rcx
    rsi = v4283;

    // 0x142bcb32c: imul rdi, rdx
    rdi = v4580;

    // 0x142bcb34a: mov rsi, rcx
    rsi = v4283;

    // 0x142bcb35d: imul rdi, rdx
    rdi = v4640;

    // 0x142bcb37b: mov rsi, rcx
    rsi = v4283;

    // 0x142bcb38e: imul rdi, rdx
    rdi = v4700;

    // 0x142bcb3bc: imul rsi, rdx
    rsi = v4758;

    // 0x142bcb3d7: mov rdx, r10
    rdx = v4217;

    // 0x142bcb3da: xor rdx, rsi
    rdx = t1;

    // 0x142bcb3dd: imul rdx, rsi
    rdx = t2;

    // 0x142bcb3e1: mov rcx, rdx
    rcx = v4808;

    // 0x142bcb3e4: shr rcx, 0x3c
    rcx = t3;

    // 0x142bcb3e8: mov rdi, rdx
    rdi = v4808;

    // 0x142bcb3eb: shr rdi, 0x20
    rdi = t4;

    // 0x142bcb3ef: shr rdi, cl
    rdi = t5;

    // 0x142bcb3f2: xor rdi, rdx
    rdi = t6;

    // 0x142bcb3ff: mov r9, r10
    r9 = v4217;

    // 0x142bcb402: xor r9, r8
    r9 = t7;

    // 0x142bcb405: imul r9, r8
    r9 = t8;

    // 0x142bcb409: mov rcx, r9
    rcx = v4855;

    // 0x142bcb40c: shr rcx, 0x3c
    rcx = t9;

    // 0x142bcb410: mov rdx, r9
    rdx = v4855;

    // 0x142bcb413: shr rdx, 0x20
    rdx = t10;

    // 0x142bcb417: shr rdx, cl
    rdx = t11;

    // 0x142bcb41a: imul rdi, rsi
    rdi = t12;

    // 0x142bcb41e: xor rdx, r9
    rdx = t13;

    // 0x142bcb421: imul rdx, r8
    rdx = t14;

    // 0x142bcb425: xor rdi, rdx
    rdi = t15;

    // 0x142bcb432: mov r9, r10
    r9 = v4217;

    // 0x142bcb435: mov r11, r10
    r11 = v4217;

    // 0x142bcb438: xor r9, r8
    r9 = t16;

    // 0x142bcb43b: imul r9, r8
    r9 = t17;

    // 0x142bcb43f: mov rcx, r9
    rcx = v4919;

    // 0x142bcb442: shr rcx, 0x3c
    rcx = t18;

    // 0x142bcb446: mov r10, r9
    r10 = v4919;

    // 0x142bcb449: shr r10, 0x20
    r10 = t19;

    // 0x142bcb44d: shr r10, cl
    r10 = t20;

    // 0x142bcb45a: add rsi, rdi
    rsi = t21;

    // 0x142bcb45d: xor r10, r9
    r10 = t22;

    // 0x142bcb460: imul r10, r8
    r10 = t23;

    // 0x142bcb464: xor r10, rdx
    r10 = t24;

    // 0x142bcb471: xor r8, r10
    r8 = t25;

    // 0x142bcb47e: mov r9, r11
    r9 = v4910;

    // 0x142bcb488: xor r9, rdi
    r9 = t26;

    // 0x142bcb48b: imul r9, rdi
    r9 = t27;

    // 0x142bcb48f: mov rcx, r9
    rcx = v5007;

    // 0x142bcb492: shr rcx, 0x3c
    rcx = t28;

    // 0x142bcb496: mov r10, r9
    r10 = v5007;

    // 0x142bcb499: shr r10, 0x20
    r10 = t29;

    // 0x142bcb49d: shr r10, cl
    r10 = t30;

    // 0x142bcb4a0: xor r10, r9
    r10 = t31;

    // 0x142bcb4a3: imul r10, rdi
    r10 = t32;

    // 0x142bcb4a7: xor r10, rdx
    r10 = t33;

    // 0x142bcb4b4: xor rcx, r10
    rcx = t34;

    // 0x142bcb4b9: or rcx, r8
    rcx = t35;

    // 0x142bcb4bc: sete dil
    rdi = t36;

    // 0x142bcb4ca: mov r9, r11
    r9 = v4910;

    // 0x142bcb4cd: xor r9, r8
    r9 = t37;

    // 0x142bcb4d0: imul r9, r8
    r9 = t38;

    // 0x142bcb4d4: mov rcx, r9
    rcx = v5090;

    // 0x142bcb4d7: shr rcx, 0x3c
    rcx = t39;

    // 0x142bcb4db: mov r10, r9
    r10 = v5090;

    // 0x142bcb4de: shr r10, 0x20
    r10 = t40;

    // 0x142bcb4e2: shr r10, cl
    r10 = t41;

    // 0x142bcb4e5: xor r10, r9
    r10 = t42;

    // 0x142bcb4e8: imul r10, r8
    r10 = t43;

    // 0x142bcb4ec: xor r10, rdx
    r10 = t44;

    // 0x142bcb50c: sete dl
    rdx = t45;

    // 0x142bcb519: mov r9, rbx
    r9 = v5156;

    // 0x142bcb51c: xor r9, r8
    r9 = v5160;

    // 0x142bcb523: mov rcx, r9
    rcx = v5171;

    // 0x142bcb52a: mov rax, r9
    rax = v5171;

    // 0x142bcb534: and edx, edi
    rdx = t46;

    // 0x142bcb536: imul rdx, rsi
    rdx = t47;

    // 0x142bcb54b: mov r8, rbx
    r8 = v5156;

    // 0x142bcb54e: xor r8, rdi
    r8 = v5223;

    // 0x142bcb555: mov rcx, r8
    rcx = v5234;

    // 0x142bcb55c: mov rsi, r8
    rsi = v5234;

    // 0x142bcb57a: mov r8, rbx
    r8 = v5156;

    // 0x142bcb57d: xor r8, rdi
    r8 = v5281;

    // 0x142bcb584: mov rcx, r8
    rcx = v5292;

    // 0x142bcb58b: mov r9, r8
    r9 = v5292;

    // 0x142bcb5a2: mov rsi, rcx
    rsi = v5323;

    // 0x142bcb5cd: mov r9, qword ptr [rbp - 0x20]
    r9 = v2851;

    // 0x142bcb5e2: sub rdi, rdx
    rdi = t48;

    // 0x142bcb5e5: imul rdi, rcx
    rdi = v5405;

    // 0x142bcb5e9: mov rcx, rsi
    rcx = v5330;

    // 0x142bcb5ef: sete r11b
    r11 = t49;

    // 0x142bcb5fd: mov r8, rbx
    r8 = v5156;

    // 0x142bcb607: xor r8, rsi
    r8 = v5428;

    // 0x142bcb60e: mov rcx, r8
    rcx = v5450;

    // 0x142bcb615: mov r10, r8
    r10 = v5450;

    // 0x142bcb626: mov rcx, r9
    rcx = v5383;

    // 0x142bcb649: mov r9, rsi
    r9 = v5533;

    // 0x142bcb659: xor rbx, r8
    rbx = v5539;

    // 0x142bcb660: mov rcx, rbx
    rcx = v5548;

    // 0x142bcb667: mov r10, rbx
    r10 = v5548;

    // 0x142bcb671: mov rcx, r9
    rcx = v5535;

    // 0x142bcb68e: add rdi, rdx
    rdi = t50;

    // 0x142bcb691: mov rax, r10
    rax = v5608;

    // 0x142bcb694: sub rax, rdi
    rax = t51;

    // 0x142bcb6a1: add r9, rax
    r9 = t52;

    // 0x142bcb6a8: add r9, rdi
    r9 = v5626;

    // 0x142bcb6b5: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3158;

    // 0x142bcb6b9: mov rax, rsi
    rax = v5668;

    // 0x142bcb6bc: xor rax, rdi
    rax = v5666;

    // 0x142bcb6c3: mov rcx, rax
    rcx = v5679;

    // 0x142bcb6ca: mov rdx, rax
    rdx = v5679;

    // 0x142bcb6e1: mov r11, rsi
    r11 = v5668;

    // 0x142bcb6e4: xor r11, r8
    r11 = v5715;

    // 0x142bcb6eb: mov rcx, r11
    rcx = v5726;

    // 0x142bcb6f2: mov rax, r11
    rax = v5726;

    // 0x142bcb714: mov r8, rsi
    r8 = v5668;

    // 0x142bcb717: mov r10, rsi
    r10 = v5668;

    // 0x142bcb71a: xor r8, rdi
    r8 = v5777;

    // 0x142bcb721: mov rcx, r8
    rcx = v5790;

    // 0x142bcb728: mov r11, r8
    r11 = v5790;

    // 0x142bcb72f: shr r11, cl
    r11 = v5805;

    // 0x142bcb756: mov rsi, r12
    rsi = v4337;

    // 0x142bcb768: sub rdi, r9
    rdi = t53;

    // 0x142bcb773: imul rdi, r8
    rdi = v5868;

    // 0x142bcb78a: mov r11, r10
    r11 = v5781;

    // 0x142bcb78d: xor r11, r8
    r11 = v5909;

    // 0x142bcb794: mov rcx, r11
    rcx = v5920;

    // 0x142bcb79b: mov rbx, r11
    rbx = v5920;

    // 0x142bcb7cd: mov r11, r10
    r11 = v5781;

    // 0x142bcb7d0: xor r11, r8
    r11 = v5986;

    // 0x142bcb7d7: mov rcx, r11
    rcx = v5997;

    // 0x142bcb7de: mov rbx, r11
    rbx = v5997;

    // 0x142bcb7fc: sub rbx, r9
    rbx = t54;

    // 0x142bcb7ff: sub rbx, rdi
    rbx = t55;

    // 0x142bcb80c: add rsi, rbx
    rsi = t56;

    // 0x142bcb819: mov r10, r13
    r10 = v4189;

    // 0x142bcb81c: mov r11, r13
    r11 = v4189;

    // 0x142bcb826: mov rcx, r11
    rcx = v6103;

    // 0x142bcb82d: mov rdx, r11
    rdx = v6103;

    // 0x142bcb841: mov r12, r13
    r12 = v4189;

    // 0x142bcb84b: mov rcx, r12
    rcx = v6143;

    // 0x142bcb852: mov r13, r12
    r13 = v6143;

    // 0x142bcb884: mov rbx, r10
    rbx = v6092;

    // 0x142bcb88e: mov rcx, rbx
    rcx = v6221;

    // 0x142bcb895: mov r13, rbx
    r13 = v6221;

    // 0x142bcb8c0: mov rbx, r10
    rbx = v6092;

    // 0x142bcb8ca: mov rcx, rbx
    rcx = v6288;

    // 0x142bcb8d1: mov r13, rbx
    r13 = v6288;

    // 0x142bcb8f9: mov rax, qword ptr [rbp - 0x38]
    rax = v3012;

    // 0x142bcb903: lea r11, [rdi + rsi]
    r11 = v5889;

    // 0x142bcb907: add r11, r9
    r11 = t57;

    // 0x142bcb914: sub rbx, r11
    rbx = t58;

    // 0x142bcb91f: imul rbx, r8
    rbx = v6378;

    // 0x142bcb930: mov r14, qword ptr [rbp - 0x50]
    r14 = v4409;

    // 0x142bcb949: mov r14, qword ptr [rbp - 0x48]
    r14 = v4469;

    // 0x142bcb95f: mov r14, qword ptr [rbp - 0x40]
    r14 = v4540;

    // 0x142bcb975: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4600;

    // 0x142bcb98e: mov r8, rcx
    r8 = v6482;

    // 0x142bcb99b: mov rax, r10
    rax = v6092;

    // 0x142bcb9a5: mov rcx, rax
    rcx = v6502;

    // 0x142bcb9ac: mov r13, rax
    r13 = v6502;

    // 0x142bcb9c0: sub r13, r9
    r13 = t59;

    // 0x142bcb9c3: sub r13, rdi
    r13 = t60;

    // 0x142bcb9c6: sub r13, rsi
    r13 = v6557;

    // 0x142bcb9c9: sub r13, rbx
    r13 = t61;

    // 0x142bcb9d6: add rcx, r13
    rcx = t62;

    // 0x142bcb9d9: add r11, qword ptr [rbp - 0x30]
    r11 = t63;

    // 0x142bcb9dd: add r11, rbx
    r11 = t64;

    // 0x142bcb9ea: add r14, r11
    r14 = t65;

    // 0x142bcb9ed: mov rdi, r8
    rdi = v6489;

    // 0x142bcb9f8: add r14, rcx
    r14 = v6609;

    // 0x142bcba0a: mov rax, qword ptr [rbp - 0x60]
    rax = v3808;

    // 0x142bcba18: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4176;

    // 0x142bcba1c: sub r11, rdx
    r11 = t66;

    // 0x142bcba1f: add r11, rax
    r11 = v6672;

    // 0x142bcba22: mov rax, qword ptr [rbp - 0xf8]
    rax = v4204;

    // 0x142bcba29: mov rcx, rax
    rcx = v6688;

    // 0x142bcba2c: sub rcx, rdx
    rcx = t67;

    // 0x142bcba2f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6028;

    // 0x142bcba33: or rsi, qword ptr [rbp - 0x20]
    rsi = v5876;

    // 0x142bcba37: imul rcx, rsi
    rcx = v6692;

    // 0x142bcba3b: add rdx, rcx
    rdx = t68;

    // 0x142bcba3e: sub r11, rcx
    r11 = t69;

    // 0x142bcba41: or rdi, qword ptr [rbp - 0x18]
    rdi = v6386;

    // 0x142bcba45: imul r11, rdi
    r11 = v6721;

    // 0x142bcba49: add r11, rdx
    r11 = t70;

    // 0x142bcba4c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5515;

    // 0x142bcba60: mov r8, qword ptr [rbp - 0x40]
    r8 = v6465;

    // 0x142bcba64: sub r10, r8
    r10 = v6092;

    // 0x142bcba6b: mov bl, byte ptr [rbp - 1]
    rbx = t71;

    // 0x142bcba82: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4660;

    // 0x142bcba97: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4720;

    // 0x142bcbaac: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4778;

    // 0x142bcbabb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3160;

    // 0x142bcbac6: setne r11b
    r11 = t72;

    // 0x142bcbaca: imul r9d, eax, 0x58d98e57
    r9 = t73;

    // 0x142bcbad1: mov rcx, rax
    rcx = v6688;

    // 0x142bcbad4: mov r12, qword ptr [rbp - 0x78]
    r12 = v3158;

    // 0x142bcbad8: sub r9, r12
    r9 = v6854;

    // 0x142bcbadb: mov rax, qword ptr [rbp - 0x10]
    rax = v5385;

    // 0x142bcbadf: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5579;

    // 0x142bcbae6: or rax, r10
    rax = v6870;

    // 0x142bcbaed: imul r9, rax
    r9 = v6862;

    // 0x142bcbaf1: add r9, r12
    r9 = v6892;

    // 0x142bcbaf4: mov r12, qword ptr [rbp - 0x68]
    r12 = v3613;

    // 0x142bcbaf8: sub r12, r9
    r12 = t74;

    // 0x142bcbafb: imul r12, rsi
    r12 = v6906;

    // 0x142bcbaff: add r12, r9
    r12 = t75;

    // 0x142bcbb02: mov rax, qword ptr [rbp - 0x100]
    rax = v4095;

    // 0x142bcbb09: sub rax, r12
    rax = t76;

    // 0x142bcbb0c: imul rax, rdi
    rax = v6928;

    // 0x142bcbb10: or rdi, rsi
    rdi = v6729;

    // 0x142bcbb13: or r11b, bl
    r11 = t72;

    // 0x142bcbb16: and r11b, r13b
    r11 = t77;

    // 0x142bcbb1d: or rdi, rsi
    rdi = v6940;

    // 0x142bcbb20: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6763;

    // 0x142bcbb24: imul rsi, rdi
    rsi = v6970;

    // 0x142bcbb28: add rsi, r8
    rsi = v6972;

    // 0x142bcbb2b: mov r9, qword ptr [rbp - 0x80]
    r9 = v3160;

    // 0x142bcbb33: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4191;

    // 0x142bcbb3a: sub rsi, r15
    rsi = v6997;

    // 0x142bcbb3d: imul rsi, rdi
    rsi = v6999;

    // 0x142bcbb41: add rsi, r15
    rsi = v7007;

    // 0x142bcbb48: mov rsi, rcx
    rsi = v6858;

    // 0x142bcbb4b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6448;

    // 0x142bcbb4f: sub rsi, rcx
    rsi = v7030;

    // 0x142bcbb52: imul rsi, rdi
    rsi = v7034;

    // 0x142bcbb56: add rsi, rcx
    rsi = v7042;

    // 0x142bcbb75: imul rcx, rdi
    rcx = v7074;

    // 0x142bcbb87: add rax, r12
    rax = t78;

    // 0x142bcbb91: mov rax, qword ptr [rbp - 0xd0]
    rax = v4910;

    // 0x142bcbb98: sub rax, rdx
    rax = v7120;

    // 0x142bcbb9b: imul rax, rdi
    rax = v7122;

    // 0x142bcbb9f: add rax, rdx
    rax = v7130;

    // 0x142bcbba9: mov rax, qword ptr [rbp - 0x110]
    rax = v4219;

    // 0x142bcbbb0: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6414;

    // 0x142bcbbb7: sub rax, rcx
    rax = v7153;

    // 0x142bcbbba: imul rax, rdi
    rax = v7157;

    // 0x142bcbbbe: add rax, rcx
    rax = v7165;

    // 0x142bcbbc8: mov rax, qword ptr [rbp - 0x118]
    rax = v4232;

    // 0x142bcbbcf: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5156;

    // 0x142bcbbd6: sub rax, rcx
    rax = v7188;

    // 0x142bcbbd9: imul rax, rdi
    rax = v7192;

    // 0x142bcbbdd: add rax, rcx
    rax = v7200;

    // 0x142bcbbe7: mov rax, qword ptr [rbp - 0x120]
    rax = v4245;

    // 0x142bcbbee: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6431;

    // 0x142bcbbf2: sub rax, rcx
    rax = v7223;

    // 0x142bcbbf5: imul rax, rdi
    rax = v7227;

    // 0x142bcbbf9: add rax, rcx
    rax = v7235;

    // 0x142bcbc03: mov rax, qword ptr [rbp - 0x60]
    rax = v6814;

    // 0x142bcbc30: mov r12, r9
    r12 = v6984;

    // 0x142bcbc48: mov r10, qword ptr [rbp - 0x128]
    r10 = v2794;

    // 0x142bcbc4f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4163;

    // 0x142bcbc63: add rdx, rcx
    rdx = v7331;

    // 0x142bcbc77: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6874;

    // 0x142bcbc7b: imul rcx, rdx
    rcx = v7358;

    // 0x142bcbc8f: imul rax, rdx
    rax = v7368;

    // 0x142bcbca0: imul rdx, qword ptr [rbp - 0x20]
    rdx = v7382;

    // 0x142bcbcba: sub rax, rsi
    rax = v7394;

    // 0x142bcbcca: imul rdi, qword ptr [rbp - 0x18]
    rdi = v7426;

    // 0x142bcbcea: add rcx, rsi
    rcx = v7468;

    // 0x142bcbcf0: add rcx, r9
    rcx = v7484;

    // 0x142bcbd00: add rdx, r14
    rdx = t79;

    // 0x142bcbd0a: pop rbp
    rbp = v2057;

    // 0x14040cf27: mov rsp, r12
    rsp = v7301;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6740;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6976;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7011;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7046;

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
    rax = v7101;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7134;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7169;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7204;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7239;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040cf37: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t80;
    *(uint8_t*)0x7fff001fee4e = t81;
    *(uint8_t*)0x7fff001fee4d = t82;
    *(uint8_t*)0x7fff001fee4c = t83;
    *(uint8_t*)0x7fff001fee4b = t84;
    *(uint8_t*)0x7fff001fee4a = t85;
    *(uint8_t*)0x7fff001fee49 = t86;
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
    *(uint8_t*)0x7fff001fee77 = t87;
    *(uint8_t*)0x7fff001fee76 = t88;
    *(uint8_t*)0x7fff001fee75 = t89;
    *(uint8_t*)0x7fff001fee74 = t90;
    *(uint8_t*)0x7fff001fee73 = t91;
    *(uint8_t*)0x7fff001fee72 = t92;
    *(uint8_t*)0x7fff001fee71 = t93;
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
    *(uint8_t*)0x7fff001fee97 = t94;
    *(uint8_t*)0x7fff001fee96 = t95;
    *(uint8_t*)0x7fff001fee95 = t96;
    *(uint8_t*)0x7fff001fee94 = t97;
    *(uint8_t*)0x7fff001fee93 = t98;
    *(uint8_t*)0x7fff001fee92 = t99;
    *(uint8_t*)0x7fff001fee91 = t100;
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
    *(uint8_t*)0x7fff001feecf = t101;
    *(uint8_t*)0x7fff001feece = t102;
    *(uint8_t*)0x7fff001feecd = t103;
    *(uint8_t*)0x7fff001feecc = t104;
    *(uint8_t*)0x7fff001feecb = t105;
    *(uint8_t*)0x7fff001feeca = t106;
    *(uint8_t*)0x7fff001feec9 = t107;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t108;
    *(uint8_t*)0x7fff001fee26 = t109;
    *(uint8_t*)0x7fff001fee25 = t110;
    *(uint8_t*)0x7fff001fee24 = t111;
    *(uint8_t*)0x7fff001fee23 = t112;
    *(uint8_t*)0x7fff001fee22 = t113;
    *(uint8_t*)0x7fff001fee21 = t114;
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
    *(uint8_t*)0x7fff001fef2f = t115;
    *(uint8_t*)0x7fff001fef2e = t116;
    *(uint8_t*)0x7fff001fef2d = t117;
    *(uint8_t*)0x7fff001fef2c = t118;
    *(uint8_t*)0x7fff001fef2b = t119;
    *(uint8_t*)0x7fff001fef2a = t120;
    *(uint8_t*)0x7fff001fef29 = t121;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t122;
    *(uint8_t*)0x7fff001fef3e = t123;
    *(uint8_t*)0x7fff001fef3d = t124;
    *(uint8_t*)0x7fff001fef3c = t125;
    *(uint8_t*)0x7fff001fef3b = t126;
    *(uint8_t*)0x7fff001fef3a = t127;
    *(uint8_t*)0x7fff001fef39 = t128;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t129;
    *(uint8_t*)0x7fff001fef46 = t130;
    *(uint8_t*)0x7fff001fef45 = t131;
    *(uint8_t*)0x7fff001fef44 = t132;
    *(uint8_t*)0x7fff001fef43 = t133;
    *(uint8_t*)0x7fff001fef42 = t134;
    *(uint8_t*)0x7fff001fef41 = t135;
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
    *(uint8_t*)0x7fff001fef67 = t136;
    *(uint8_t*)0x7fff001fef66 = t137;
    *(uint8_t*)0x7fff001fef65 = t138;
    *(uint8_t*)0x7fff001fef64 = t139;
    *(uint8_t*)0x7fff001fef63 = t140;
    *(uint8_t*)0x7fff001fef62 = t141;
    *(uint8_t*)0x7fff001fef61 = t142;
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
    *(uint8_t*)0x7fff001fef97 = t143;
    *(uint8_t*)0x7fff001fef96 = t144;
    *(uint8_t*)0x7fff001fef95 = t145;
    *(uint8_t*)0x7fff001fef94 = t146;
    *(uint8_t*)0x7fff001fef93 = t147;
    *(uint8_t*)0x7fff001fef92 = t148;
    *(uint8_t*)0x7fff001fef91 = t149;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t150;
    *(uint8_t*)0x7fff001fef9e = t151;
    *(uint8_t*)0x7fff001fef9d = t152;
    *(uint8_t*)0x7fff001fef9c = t153;
    *(uint8_t*)0x7fff001fef9b = t154;
    *(uint8_t*)0x7fff001fef9a = t155;
    *(uint8_t*)0x7fff001fef99 = t156;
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
    *(uint8_t*)0x7fff001fefb7 = t157;
    *(uint8_t*)0x7fff001fefb6 = t158;
    *(uint8_t*)0x7fff001fefb5 = t159;
    *(uint8_t*)0x7fff001fefb4 = t160;
    *(uint8_t*)0x7fff001fefb3 = t161;
    *(uint8_t*)0x7fff001fefb2 = t162;
    *(uint8_t*)0x7fff001fefb1 = t163;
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

    // 0x14044f37f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142290854: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142290865: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bcada3: push rbp
    *(uint8_t*)0x7fff001fee37 = t136;
    *(uint8_t*)0x7fff001fee36 = t137;
    *(uint8_t*)0x7fff001fee35 = t138;
    *(uint8_t*)0x7fff001fee34 = t139;
    *(uint8_t*)0x7fff001fee33 = t140;
    *(uint8_t*)0x7fff001fee32 = t141;
    *(uint8_t*)0x7fff001fee31 = t142;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bcadbe: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v2794;

    // 0x142bcade7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9c8b1448dbc1c1c1;

    // 0x142bcadea: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142bcadfa: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9c8b1448dbc1c1c2;

    // 0x142bcae04: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2851;

    // 0x142bcae25: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x142bcae53: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2bbace9f8a65d0bc;

    // 0x142bcae59: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2943;

    // 0x142bcae8d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb82185932c5a3dc;

    // 0x142bcae96: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3012;

    // 0x142bcaed1: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xc0;
    *(uint8_t*)0x7fff001fedc6 = 0xc3;
    *(uint8_t*)0x7fff001fedc5 = 0xea;
    *(uint8_t*)0x7fff001fedc4 = 0xcf;
    *(uint8_t*)0x7fff001fedc3 = 0xc4;
    *(uint8_t*)0x7fff001fedc2 = 0xea;
    *(uint8_t*)0x7fff001fedc1 = 0xe7;
    *(uint64_t*)0x7fff001fedc0 = v2875;

    // 0x142bcaee8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3119;

    // 0x142bcaf1a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3158;

    // 0x142bcaf48: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3228;

    // 0x142bcaf75: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v3160;

    // 0x142bcaf95: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3329;

    // 0x142bcafa4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3361;

    // 0x142bcafab: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bcafdb: cmp qword ptr [rbp - 0x68], r13
    *(bytes<0>*)<sym> = v3228;

    // 0x142bcb005: cmp rdi, r13
    *(bytes<0>*)<sym> = v3270;

    // 0x142bcb022: cmp r9, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v3347;

    // 0x142bcb03a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x1;
    *(uint8_t*)0x7fff001fedce = 0x52;
    *(uint8_t*)0x7fff001fedcd = 0xab;
    *(uint8_t*)0x7fff001fedcc = 0xe7;
    *(uint8_t*)0x7fff001fedcb = 0x9d;
    *(uint8_t*)0x7fff001fedca = 0xb8;
    *(uint8_t*)0x7fff001fedc9 = 0xe8;
    *(uint64_t*)0x7fff001fedc8 = v3613;

    // 0x142bcb062: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3669;

    // 0x142bcb0dc: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bcb0e5: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bcb111: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3808;

    // 0x142bcb129: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bcb136: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bcb140: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bcb178: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xaf;
    *(uint8_t*)0x7fff001fed36 = 0x80;
    *(uint8_t*)0x7fff001fed35 = 0x68;
    *(uint8_t*)0x7fff001fed34 = 0x9b;
    *(uint8_t*)0x7fff001fed33 = 0x3e;
    *(uint8_t*)0x7fff001fed32 = 0xaf;
    *(uint8_t*)0x7fff001fed31 = 0xcd;
    *(uint64_t*)0x7fff001fed30 = v4095;

    // 0x142bcb1a5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x67;
    *(uint8_t*)0x7fff001fee06 = 0xd9;
    *(uint8_t*)0x7fff001fee05 = 0x66;
    *(uint8_t*)0x7fff001fee04 = 0x4b;
    *(uint8_t*)0x7fff001fee03 = 0xa7;
    *(uint8_t*)0x7fff001fee02 = 0xd4;
    *(uint8_t*)0x7fff001fee01 = 0xbe;
    *(uint64_t*)0x7fff001fee00 = v4163;

    // 0x142bcb1ad: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t164;
    *(uint8_t*)0x7fff001fedde = t165;
    *(uint8_t*)0x7fff001feddd = t166;
    *(uint8_t*)0x7fff001feddc = t167;
    *(uint8_t*)0x7fff001feddb = t168;
    *(uint8_t*)0x7fff001fedda = t169;
    *(uint8_t*)0x7fff001fedd9 = t170;
    *(uint64_t*)0x7fff001fedd8 = v4176;

    // 0x142bcb1b9: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t171;
    *(uint8_t*)0x7fff001fed2e = t172;
    *(uint8_t*)0x7fff001fed2d = t173;
    *(uint8_t*)0x7fff001fed2c = t174;
    *(uint8_t*)0x7fff001fed2b = t175;
    *(uint8_t*)0x7fff001fed2a = t176;
    *(uint8_t*)0x7fff001fed29 = t177;
    *(uint64_t*)0x7fff001fed28 = v4191;

    // 0x142bcb1c7: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t178;
    *(uint8_t*)0x7fff001fed3e = t179;
    *(uint8_t*)0x7fff001fed3d = t180;
    *(uint8_t*)0x7fff001fed3c = t181;
    *(uint8_t*)0x7fff001fed3b = t182;
    *(uint8_t*)0x7fff001fed3a = t183;
    *(uint8_t*)0x7fff001fed39 = t184;
    *(uint64_t*)0x7fff001fed38 = v4204;

    // 0x142bcb1dc: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t185;
    *(uint8_t*)0x7fff001fed26 = t186;
    *(uint8_t*)0x7fff001fed25 = t187;
    *(uint8_t*)0x7fff001fed24 = t188;
    *(uint8_t*)0x7fff001fed23 = t189;
    *(uint8_t*)0x7fff001fed22 = t190;
    *(uint8_t*)0x7fff001fed21 = t191;
    *(uint64_t*)0x7fff001fed20 = v4219;

    // 0x142bcb1ea: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t192;
    *(uint8_t*)0x7fff001fed1e = t193;
    *(uint8_t*)0x7fff001fed1d = t194;
    *(uint8_t*)0x7fff001fed1c = t195;
    *(uint8_t*)0x7fff001fed1b = t196;
    *(uint8_t*)0x7fff001fed1a = t197;
    *(uint8_t*)0x7fff001fed19 = t198;
    *(uint64_t*)0x7fff001fed18 = v4232;

    // 0x142bcb1f8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t199;
    *(uint8_t*)0x7fff001fed16 = t200;
    *(uint8_t*)0x7fff001fed15 = t201;
    *(uint8_t*)0x7fff001fed14 = t202;
    *(uint8_t*)0x7fff001fed13 = t203;
    *(uint8_t*)0x7fff001fed12 = t204;
    *(uint8_t*)0x7fff001fed11 = t205;
    *(uint64_t*)0x7fff001fed10 = v4245;

    // 0x142bcb209: mov qword ptr [rcx + r12], rax
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v4153;

    // 0x142bcb2a5: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4409;

    // 0x142bcb2d3: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4469;

    // 0x142bcb2fb: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x5f;
    *(uint8_t*)0x7fff001fed46 = 0x8;
    *(uint8_t*)0x7fff001fed45 = 0x29;
    *(uint8_t*)0x7fff001fed44 = 0xe4;
    *(uint8_t*)0x7fff001fed43 = 0xdb;
    *(uint8_t*)0x7fff001fed42 = 0xa4;
    *(uint8_t*)0x7fff001fed41 = 0x70;
    *(uint64_t*)0x7fff001fed40 = v4331;

    // 0x142bcb308: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4540;

    // 0x142bcb336: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x92;
    *(uint8_t*)0x7fff001fed6e = 0x7f;
    *(uint8_t*)0x7fff001fed6d = 0x19;
    *(uint8_t*)0x7fff001fed6c = 0xce;
    *(uint8_t*)0x7fff001fed6b = 0xeb;
    *(uint8_t*)0x7fff001fed6a = 0x5c;
    *(uint8_t*)0x7fff001fed69 = 0xfc;
    *(uint64_t*)0x7fff001fed68 = v4600;

    // 0x142bcb367: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x4c;
    *(uint8_t*)0x7fff001fed4e = 0x28;
    *(uint8_t*)0x7fff001fed4d = 0x72;
    *(uint8_t*)0x7fff001fed4c = 0xed;
    *(uint8_t*)0x7fff001fed4b = 0x64;
    *(uint8_t*)0x7fff001fed4a = 0x33;
    *(uint8_t*)0x7fff001fed49 = 0x5c;
    *(uint64_t*)0x7fff001fed48 = v4660;

    // 0x142bcb398: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x11;
    *(uint8_t*)0x7fff001fed56 = 0x2a;
    *(uint8_t*)0x7fff001fed55 = 0xf7;
    *(uint8_t*)0x7fff001fed54 = 0xed;
    *(uint8_t*)0x7fff001fed53 = 0x48;
    *(uint8_t*)0x7fff001fed52 = 0x9e;
    *(uint8_t*)0x7fff001fed51 = 0x82;
    *(uint64_t*)0x7fff001fed50 = v4720;

    // 0x142bcb3c6: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x4;
    *(uint8_t*)0x7fff001fed5e = 0x2;
    *(uint8_t*)0x7fff001fed5d = 0xd6;
    *(uint8_t*)0x7fff001fed5c = 0xd6;
    *(uint8_t*)0x7fff001fed5b = 0xbc;
    *(uint8_t*)0x7fff001fed5a = 0x45;
    *(uint8_t*)0x7fff001fed59 = 0x5b;
    *(uint64_t*)0x7fff001fed58 = v4778;

    // 0x142bcb481: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t206;
    *(uint8_t*)0x7fff001fed66 = t207;
    *(uint8_t*)0x7fff001fed65 = t208;
    *(uint8_t*)0x7fff001fed64 = t209;
    *(uint8_t*)0x7fff001fed63 = t210;
    *(uint8_t*)0x7fff001fed62 = t211;
    *(uint8_t*)0x7fff001fed61 = t212;
    *(uint64_t*)0x7fff001fed60 = v4910;

    // 0x142bcb4fb: cmp r10, rcx
    *(bytes<0>*)<sym> = t213;

    // 0x142bcb534: and edx, edi
    *(bytes<0>*)<sym> = t214;

    // 0x142bcb5a5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc1;
    *(uint8_t*)0x7fff001fed86 = 0x7e;
    *(uint8_t*)0x7fff001fed85 = 0x14;
    *(uint8_t*)0x7fff001fed84 = 0x1c;
    *(uint8_t*)0x7fff001fed83 = 0x1e;
    *(uint8_t*)0x7fff001fed82 = 0xa6;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v5323;

    // 0x142bcb5c3: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xbb;
    *(uint8_t*)0x7fff001fed8e = 0xb9;
    *(uint8_t*)0x7fff001fed8d = 0x88;
    *(uint8_t*)0x7fff001fed8c = 0x87;
    *(uint8_t*)0x7fff001fed8b = 0x19;
    *(uint8_t*)0x7fff001fed8a = 0x32;
    *(uint8_t*)0x7fff001fed89 = 0x84;
    *(uint64_t*)0x7fff001fed88 = v5363;

    // 0x142bcb5d4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5385;

    // 0x142bcb600: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5156;

    // 0x142bcb63e: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x96;
    *(uint8_t*)0x7fff001fed9e = 0x9b;
    *(uint8_t*)0x7fff001fed9d = 0x6a;
    *(uint8_t*)0x7fff001fed9c = 0x3c;
    *(uint8_t*)0x7fff001fed9b = 0xdf;
    *(uint8_t*)0x7fff001fed9a = 0x10;
    *(uint8_t*)0x7fff001fed99 = 0x9c;
    *(uint64_t*)0x7fff001fed98 = v5515;

    // 0x142bcb676: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5579;

    // 0x142bcb687: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x81;
    *(uint8_t*)0x7fff001fed76 = 0xa1;
    *(uint8_t*)0x7fff001fed75 = 0x7a;
    *(uint8_t*)0x7fff001fed74 = 0x16;
    *(uint8_t*)0x7fff001fed73 = 0xe8;
    *(uint8_t*)0x7fff001fed72 = 0x44;
    *(uint8_t*)0x7fff001fed71 = 0xd1;
    *(uint64_t*)0x7fff001fed70 = v5608;

    // 0x142bcb76f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5876;

    // 0x142bcb7bc: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x15820bcb68e89873;

    // 0x142bcb7ee: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6028;

    // 0x142bcb91b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6386;

    // 0x142bcb938: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6414;

    // 0x142bcb951: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6431;

    // 0x142bcb967: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6448;

    // 0x142bcb980: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6465;

    // 0x142bcb9f0: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6489;

    // 0x142bcba67: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v6763;

    // 0x142bcbab7: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6814;

    // 0x142bcbabf: mov qword ptr [rcx], r14
    *(uint8_t*)0x7fff001fee47 = t215;
    *(uint8_t*)0x7fff001fee46 = t216;
    *(uint8_t*)0x7fff001fee45 = t217;
    *(uint8_t*)0x7fff001fee44 = t218;
    *(uint8_t*)0x7fff001fee43 = t219;
    *(uint8_t*)0x7fff001fee42 = t220;
    *(uint8_t*)0x7fff001fee41 = t221;
    *(uint64_t*)0x7fff001fee40 = v6634;

    // 0x142bcbac2: mov qword ptr [rcx + 8], r11
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
    *(uint64_t*)0x7fff001fee48 = v6740;

    // 0x142bcbaca: imul r9d, eax, 0x58d98e57
    *(bytes<0>*)<sym> = t229;

    // 0x142bcbae9: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6874;

    // 0x142bcbb2f: mov qword ptr [r9 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6976;

    // 0x142bcbb44: mov qword ptr [r9 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t230;
    *(uint8_t*)0x7fff001fee96 = t231;
    *(uint8_t*)0x7fff001fee95 = t232;
    *(uint8_t*)0x7fff001fee94 = t233;
    *(uint8_t*)0x7fff001fee93 = t234;
    *(uint8_t*)0x7fff001fee92 = t235;
    *(uint8_t*)0x7fff001fee91 = t236;
    *(uint64_t*)0x7fff001fee90 = v7011;

    // 0x142bcbb59: mov qword ptr [r9 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t237;
    *(uint8_t*)0x7fff001feece = t238;
    *(uint8_t*)0x7fff001feecd = t239;
    *(uint8_t*)0x7fff001feecc = t240;
    *(uint8_t*)0x7fff001feecb = t241;
    *(uint8_t*)0x7fff001feeca = t242;
    *(uint8_t*)0x7fff001feec9 = t243;
    *(uint64_t*)0x7fff001feec8 = v7046;

    // 0x142bcbb80: mov qword ptr [r9 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7082;

    // 0x142bcbb8a: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t244;
    *(uint8_t*)0x7fff001fef36 = t245;
    *(uint8_t*)0x7fff001fef35 = t246;
    *(uint8_t*)0x7fff001fef34 = t247;
    *(uint8_t*)0x7fff001fef33 = t248;
    *(uint8_t*)0x7fff001fef32 = t249;
    *(uint8_t*)0x7fff001fef31 = t250;
    *(uint64_t*)0x7fff001fef30 = v7101;

    // 0x142bcbba2: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t251;
    *(uint8_t*)0x7fff001fef3e = t252;
    *(uint8_t*)0x7fff001fef3d = t253;
    *(uint8_t*)0x7fff001fef3c = t254;
    *(uint8_t*)0x7fff001fef3b = t255;
    *(uint8_t*)0x7fff001fef3a = t256;
    *(uint8_t*)0x7fff001fef39 = t257;
    *(uint64_t*)0x7fff001fef38 = v7134;

    // 0x142bcbbc1: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
    *(uint64_t*)0x7fff001fef60 = v7169;

    // 0x142bcbbe0: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t265;
    *(uint8_t*)0x7fff001fef96 = t266;
    *(uint8_t*)0x7fff001fef95 = t267;
    *(uint8_t*)0x7fff001fef94 = t268;
    *(uint8_t*)0x7fff001fef93 = t269;
    *(uint8_t*)0x7fff001fef92 = t270;
    *(uint8_t*)0x7fff001fef91 = t271;
    *(uint64_t*)0x7fff001fef90 = v7204;

    // 0x142bcbbfc: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t272;
    *(uint8_t*)0x7fff001fef9e = t273;
    *(uint8_t*)0x7fff001fef9d = t274;
    *(uint8_t*)0x7fff001fef9c = t275;
    *(uint8_t*)0x7fff001fef9b = t276;
    *(uint8_t*)0x7fff001fef9a = t277;
    *(uint8_t*)0x7fff001fef99 = t278;
    *(uint64_t*)0x7fff001fef98 = v7239;

    // 0x142bcbc07: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v7258;

    // 0x142bcbc29: mov qword ptr [r9 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x9e;
    *(uint8_t*)0x7fff001fefe6 = 0x8a;
    *(uint8_t*)0x7fff001fefe5 = 0xe;
    *(uint8_t*)0x7fff001fefe4 = 0x22;
    *(uint8_t*)0x7fff001fefe3 = 0x9a;
    *(uint8_t*)0x7fff001fefe2 = 0xc;
    *(uint8_t*)0x7fff001fefe1 = 0x14;
    *(uint64_t*)0x7fff001fefe0 = v7282;

    // 0x142bcbc66: mov qword ptr [r9 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x41;
    *(uint8_t*)0x7fff001fefe9 = 0x70;
    *(uint64_t*)0x7fff001fefe8 = v7339;

    // 0x14040cf2a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x14040cf2f;

    // 0x14040cf37: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x14040cf3b;

    // 0xaf80689b3eafcd1d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t279;
    *(uint8_t*)0xaf80689b3eafcd1d = t279;

    // 0xaf80689b3eafcd1f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t280;
    *(uint8_t*)0xaf80689b3eafcd1d = t280;

    // 0xaf80689b3eafcd21: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t281;
    *(uint8_t*)0xaf80689b3eafcd1d = t281;

    // 0xaf80689b3eafcd23: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t282;
    *(uint8_t*)0xaf80689b3eafcd1d = t282;

    // 0xaf80689b3eafcd25: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t283;
    *(uint8_t*)0xaf80689b3eafcd1d = t283;

    // 0xaf80689b3eafcd27: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t284;
    *(uint8_t*)0xaf80689b3eafcd1d = t284;

    // 0xaf80689b3eafcd29: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t285;
    *(uint8_t*)0xaf80689b3eafcd1d = t285;

    // 0xaf80689b3eafcd2b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t286;
    *(uint8_t*)0xaf80689b3eafcd1d = t286;

    // 0xaf80689b3eafcd2d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t287;
    *(uint8_t*)0xaf80689b3eafcd1d = t287;

    // 0xaf80689b3eafcd2f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t288;
    *(uint8_t*)0xaf80689b3eafcd1d = t288;

    // 0xaf80689b3eafcd31: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t289;
    *(uint8_t*)0xaf80689b3eafcd1d = t289;

    // 0xaf80689b3eafcd33: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t290;
    *(uint8_t*)0xaf80689b3eafcd1d = t290;

    // 0xaf80689b3eafcd35: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t291;
    *(uint8_t*)0xaf80689b3eafcd1d = t291;

    // 0xaf80689b3eafcd37: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t292;
    *(uint8_t*)0xaf80689b3eafcd1d = t292;

    // 0xaf80689b3eafcd39: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t293;
    *(uint8_t*)0xaf80689b3eafcd1d = t293;

    // 0xaf80689b3eafcd3b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t294;
    *(uint8_t*)0xaf80689b3eafcd1d = t294;

    // 0xaf80689b3eafcd3d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t295;
    *(uint8_t*)0xaf80689b3eafcd1d = t295;

    // 0xaf80689b3eafcd3f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t296;
    *(uint8_t*)0xaf80689b3eafcd1d = t296;

    // 0xaf80689b3eafcd41: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t297;
    *(uint8_t*)0xaf80689b3eafcd1d = t297;

    // 0xaf80689b3eafcd43: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t298;
    *(uint8_t*)0xaf80689b3eafcd1d = t298;

    // 0xaf80689b3eafcd45: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t299;
    *(uint8_t*)0xaf80689b3eafcd1d = t299;

    // 0xaf80689b3eafcd47: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t300;
    *(uint8_t*)0xaf80689b3eafcd1d = t300;

    // 0xaf80689b3eafcd49: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t301;
    *(uint8_t*)0xaf80689b3eafcd1d = t301;

    // 0xaf80689b3eafcd4b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t302;
    *(uint8_t*)0xaf80689b3eafcd1d = t302;

    // 0xaf80689b3eafcd4d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t303;
    *(uint8_t*)0xaf80689b3eafcd1d = t303;

    // 0xaf80689b3eafcd4f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t304;
    *(uint8_t*)0xaf80689b3eafcd1d = t304;

    // 0xaf80689b3eafcd51: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t305;
    *(uint8_t*)0xaf80689b3eafcd1d = t305;

    // 0xaf80689b3eafcd53: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t306;
    *(uint8_t*)0xaf80689b3eafcd1d = t306;

    // 0xaf80689b3eafcd55: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t307;
    *(uint8_t*)0xaf80689b3eafcd1d = t307;

    // 0xaf80689b3eafcd57: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t308;
    *(uint8_t*)0xaf80689b3eafcd1d = t308;

    // 0xaf80689b3eafcd59: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t309;
    *(uint8_t*)0xaf80689b3eafcd1d = t309;

    // 0xaf80689b3eafcd5b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t310;
    *(uint8_t*)0xaf80689b3eafcd1d = t310;

    // 0xaf80689b3eafcd5d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t311;
    *(uint8_t*)0xaf80689b3eafcd1d = t311;

    // 0xaf80689b3eafcd5f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t312;
    *(uint8_t*)0xaf80689b3eafcd1d = t312;

    // 0xaf80689b3eafcd61: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t313;
    *(uint8_t*)0xaf80689b3eafcd1d = t313;

    // 0xaf80689b3eafcd63: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t314;
    *(uint8_t*)0xaf80689b3eafcd1d = t314;

    // 0xaf80689b3eafcd65: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t315;
    *(uint8_t*)0xaf80689b3eafcd1d = t315;

    // 0xaf80689b3eafcd67: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t316;
    *(uint8_t*)0xaf80689b3eafcd1d = t316;

    // 0xaf80689b3eafcd69: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t317;
    *(uint8_t*)0xaf80689b3eafcd1d = t317;

    // 0xaf80689b3eafcd6b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t318;
    *(uint8_t*)0xaf80689b3eafcd1d = t318;

    // 0xaf80689b3eafcd6d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t319;
    *(uint8_t*)0xaf80689b3eafcd1d = t319;

    // 0xaf80689b3eafcd6f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t320;
    *(uint8_t*)0xaf80689b3eafcd1d = t320;

    // 0xaf80689b3eafcd71: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t321;
    *(uint8_t*)0xaf80689b3eafcd1d = t321;
```

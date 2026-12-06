# Devirtualized pseudocode — chain driver_14044a746

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044a746` |
| seed | `0x6f0bec1a5d2c7f56` |
| insns_emulated | `3205` |
| expected_insns | `552` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf68d7024d59a3bd5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 529 |
| raw mem_writes | 6110 |
| stmts after lifting | 1541 |
| constant-only writes before fold | 934 |
| constant-only writes after fold  | 934 |
| byte-stores coalesced | 86 |
| stmts killed by DCE | 389 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0xf68d7024d59a2797
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xf68d7024d59a3bd7
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3295)
    t2 = zext<?>(v3348)
    t3 = (v4577 ^ v4573)
    t4 = (v4579 * v4573)
    t5 = (v4590 >> 0x3c)
    t6 = (v4599 >> 0x20)
    t7 = (v4601 >> (zext<64>(extract<7:0>(v4592)) & 0x3f))
    t8 = (v4608 ^ v4586)
    t9 = (v4626 * v4573)
   t10 = (v4639 ^ v4637)
   t11 = (v4641 * v4637)
   t12 = (v4652 >> 0x3c)
   t13 = (v4661 >> 0x20)
   t14 = (v4663 >> (zext<64>(extract<7:0>(v4654)) & 0x3f))
   t15 = (v4670 ^ v4648)
   t16 = (v4677 * v4637)
   t17 = (v4633 ^ v4684)
   t18 = (v4697 ^ v4695)
   t19 = (v4699 * v4695)
   t20 = (v4710 >> 0x3c)
   t21 = (v4719 >> 0x20)
   t22 = (v4721 >> (zext<64>(extract<7:0>(v4712)) & 0x3f))
   t23 = (v4735 ^ v4688)
   t24 = (v4728 ^ v4706)
   t25 = (v4744 * v4695)
   t26 = (v4751 ^ v4684)
   t27 = (v4762 ^ v4755)
   t28 = (v4764 | v4737)
   t29 = (v4780 ^ v4778)
   t30 = (v4784 * v4778)
   t31 = (v4795 >> 0x3c)
   t32 = (v4804 >> 0x20)
   t33 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t34 = (v4813 ^ v4791)
   t35 = (v4820 * v4778)
   t36 = (v4827 ^ v4684)
   t37 = (v4838 ^ v4831)
   t38 = (v4840 | v4771)
   t39 = concat(0x0, ((v4933 == 1) ? 0x1 : 0x0))
   t40 = (v4782 ^ v4941)
   t41 = (v4943 * v4941)
   t42 = (v4954 >> 0x3c)
   t43 = (v4963 >> 0x20)
   t44 = (v4965 >> (zext<64>(extract<7:0>(v4956)) & 0x3f))
   t45 = zext<?>(v4994)
   t46 = (v4972 ^ v4950)
   t47 = (v5002 * v4941)
   t48 = (v5009 ^ v4684)
   t49 = (v5020 - v4917)
   t50 = (v5036 + v5028)
   t51 = (v5038 * v4995)
   t52 = (v5064 + v5072)
   t53 = (v5136 * v4995)
   t54 = (v4995 | v5120)
   t55 = (v5157 - v5155)
   t56 = (v5167 | v5148)
   t57 = (v5169 * v5159)
   t58 = (v5176 + v5155)
   t59 = (v5214 - v5212)
   t60 = zext<?>(v5230)
   t61 = (v5231 - v5212)
   t62 = (v5241 * v5148)
   t63 = (v5257 + v5249)
   t64 = -(v5280)
   t65 = (v5282 * v5148)
   t66 = (v5290 + v5280)
   t67 = (v5337 * v5148)
   t68 = (v5345 + v5329)
   t69 = -(v5368)
   t70 = (v5372 * v5148)
   t71 = (v5380 + v5368)
   t72 = (v5403 - v5228)
   t73 = (v5417 - v5228)
   t74 = (v5427 * v5148)
   t75 = (v5439 + v5228)
   t76 = (v5497 + v5144)
   t77 = (v5505 + v5076)
   t78 = (v5521 + v5513)
   t79 = extract<63:56>(v2048)
   t80 = extract<55:48>(v2048)
   t81 = extract<47:40>(v2048)
   t82 = extract<39:32>(v2048)
   t83 = extract<31:24>(v2048)
   t84 = extract<23:16>(v2048)
   t85 = extract<15:8>(v2048)
   t86 = extract<63:56>(v2050)
   t87 = extract<55:48>(v2050)
   t88 = extract<47:40>(v2050)
   t89 = extract<39:32>(v2050)
   t90 = extract<31:24>(v2050)
   t91 = extract<23:16>(v2050)
   t92 = extract<15:8>(v2050)
   t93 = extract<63:56>(v2054)
   t94 = extract<55:48>(v2054)
   t95 = extract<47:40>(v2054)
   t96 = extract<39:32>(v2054)
   t97 = extract<31:24>(v2054)
   t98 = extract<23:16>(v2054)
   t99 = extract<15:8>(v2054)
  t100 = extract<63:56>(v2058)
  t101 = extract<55:48>(v2058)
  t102 = extract<47:40>(v2058)
  t103 = extract<39:32>(v2058)
  t104 = extract<31:24>(v2058)
  t105 = extract<23:16>(v2058)
  t106 = extract<15:8>(v2058)
  t107 = extract<63:56>(v2056)
  t108 = extract<55:48>(v2056)
  t109 = extract<47:40>(v2056)
  t110 = extract<39:32>(v2056)
  t111 = extract<31:24>(v2056)
  t112 = extract<23:16>(v2056)
  t113 = extract<15:8>(v2056)
  t114 = extract<63:56>(v2051)
  t115 = extract<55:48>(v2051)
  t116 = extract<47:40>(v2051)
  t117 = extract<39:32>(v2051)
  t118 = extract<31:24>(v2051)
  t119 = extract<23:16>(v2051)
  t120 = extract<15:8>(v2051)
  t121 = extract<63:56>(v2053)
  t122 = extract<55:48>(v2053)
  t123 = extract<47:40>(v2053)
  t124 = extract<39:32>(v2053)
  t125 = extract<31:24>(v2053)
  t126 = extract<23:16>(v2053)
  t127 = extract<15:8>(v2053)
  t128 = extract<63:56>(v2055)
  t129 = extract<55:48>(v2055)
  t130 = extract<47:40>(v2055)
  t131 = extract<39:32>(v2055)
  t132 = extract<31:24>(v2055)
  t133 = extract<23:16>(v2055)
  t134 = extract<15:8>(v2055)
  t135 = extract<63:56>(v2057)
  t136 = extract<55:48>(v2057)
  t137 = extract<47:40>(v2057)
  t138 = extract<39:32>(v2057)
  t139 = extract<31:24>(v2057)
  t140 = extract<23:16>(v2057)
  t141 = extract<15:8>(v2057)
  t142 = extract<63:56>(v2403)
  t143 = extract<55:48>(v2403)
  t144 = extract<47:40>(v2403)
  t145 = extract<39:32>(v2403)
  t146 = extract<31:24>(v2403)
  t147 = extract<23:16>(v2403)
  t148 = extract<15:8>(v2403)
  t149 = extract<63:56>(v2059)
  t150 = extract<55:48>(v2059)
  t151 = extract<47:40>(v2059)
  t152 = extract<39:32>(v2059)
  t153 = extract<31:24>(v2059)
  t154 = extract<23:16>(v2059)
  t155 = extract<15:8>(v2059)
  t156 = extract<63:56>(v2049)
  t157 = extract<55:48>(v2049)
  t158 = extract<47:40>(v2049)
  t159 = extract<39:32>(v2049)
  t160 = extract<31:24>(v2049)
  t161 = extract<23:16>(v2049)
  t162 = extract<15:8>(v2049)
  t163 = extract<63:56>(v3267)
  t164 = extract<55:48>(v3267)
  t165 = extract<47:40>(v3267)
  t166 = extract<39:32>(v3267)
  t167 = extract<31:24>(v3267)
  t168 = extract<23:16>(v3267)
  t169 = extract<15:8>(v3267)
  t170 = extract<63:56>(v3280)
  t171 = extract<55:48>(v3280)
  t172 = extract<47:40>(v3280)
  t173 = extract<39:32>(v3280)
  t174 = extract<31:24>(v3280)
  t175 = extract<23:16>(v3280)
  t176 = extract<15:8>(v3280)
  t177 = extract<31:0>(v2054)
  t178 = extract<63:56>(v3296)
  t179 = extract<55:48>(v3296)
  t180 = extract<47:40>(v3296)
  t181 = extract<39:32>(v3296)
  t182 = extract<63:56>(v3309)
  t183 = extract<55:48>(v3309)
  t184 = extract<47:40>(v3309)
  t185 = extract<39:32>(v3309)
  t186 = extract<31:24>(v3309)
  t187 = extract<23:16>(v3309)
  t188 = extract<15:8>(v3309)
  t189 = extract<63:56>(v3322)
  t190 = extract<55:48>(v3322)
  t191 = extract<47:40>(v3322)
  t192 = extract<39:32>(v3322)
  t193 = extract<31:24>(v3322)
  t194 = extract<23:16>(v3322)
  t195 = extract<15:8>(v3322)
  t196 = extract<63:56>(v3335)
  t197 = extract<55:48>(v3335)
  t198 = extract<47:40>(v3335)
  t199 = extract<39:32>(v3335)
  t200 = extract<31:24>(v3335)
  t201 = extract<23:16>(v3335)
  t202 = extract<15:8>(v3335)
  t203 = extract<31:0>(v2057)
  t204 = extract<7:0>(v2057)
  t205 = extract<63:56>(v3358)
  t206 = extract<55:48>(v3358)
  t207 = extract<47:40>(v3358)
  t208 = extract<39:32>(v3358)
  t209 = extract<31:24>(v3358)
  t210 = extract<23:16>(v3358)
  t211 = extract<15:8>(v3358)
  t212 = extract<63:56>(v3371)
  t213 = extract<55:48>(v3371)
  t214 = extract<47:40>(v3371)
  t215 = extract<39:32>(v3371)
  t216 = extract<31:24>(v3371)
  t217 = extract<23:16>(v3371)
  t218 = extract<15:8>(v3371)
  t219 = (extract<31:0>(v4939) & 0x1)
  t220 = extract<63:56>(v5076)
  t221 = extract<55:48>(v5076)
  t222 = extract<47:40>(v5076)
  t223 = extract<39:32>(v5076)
  t224 = extract<31:24>(v5076)
  t225 = extract<23:16>(v5076)
  t226 = extract<15:8>(v5076)
  t227 = extract<63:56>(v5180)
  t228 = extract<55:48>(v5180)
  t229 = extract<47:40>(v5180)
  t230 = extract<39:32>(v5180)
  t231 = extract<31:24>(v5180)
  t232 = extract<23:16>(v5180)
  t233 = extract<15:8>(v5180)
  t234 = extract<31:0>(v5228)
  t235 = extract<63:56>(v5261)
  t236 = extract<55:48>(v5261)
  t237 = extract<47:40>(v5261)
  t238 = extract<39:32>(v5261)
  t239 = extract<31:24>(v5261)
  t240 = extract<23:16>(v5261)
  t241 = extract<15:8>(v5261)
  t242 = extract<63:56>(v5294)
  t243 = extract<55:48>(v5294)
  t244 = extract<47:40>(v5294)
  t245 = extract<39:32>(v5294)
  t246 = extract<31:24>(v5294)
  t247 = extract<23:16>(v5294)
  t248 = extract<15:8>(v5294)
  t249 = extract<63:56>(v5349)
  t250 = extract<55:48>(v5349)
  t251 = extract<47:40>(v5349)
  t252 = extract<39:32>(v5349)
  t253 = extract<31:24>(v5349)
  t254 = extract<23:16>(v5349)
  t255 = extract<15:8>(v5349)
  t256 = extract<63:56>(v5384)
  t257 = extract<55:48>(v5384)
  t258 = extract<47:40>(v5384)
  t259 = extract<39:32>(v5384)
  t260 = extract<31:24>(v5384)
  t261 = extract<23:16>(v5384)
  t262 = extract<15:8>(v5384)
  t263 = extract<63:56>(v5447)
  t264 = extract<55:48>(v5447)
  t265 = extract<47:40>(v5447)
  t266 = extract<39:32>(v5447)
  t267 = extract<31:24>(v5447)
  t268 = extract<23:16>(v5447)
  t269 = extract<15:8>(v5447)
  t270 = extract<7:0>(v5589)
  t271 = (0x2 * extract<7:0>(v5589))
  t272 = (0x3 * extract<7:0>(v5589))
  t273 = (0x4 * extract<7:0>(v5589))
  t274 = (0x5 * extract<7:0>(v5589))
  t275 = (0x6 * extract<7:0>(v5589))
  t276 = (0x7 * extract<7:0>(v5589))
  t277 = (0x8 * extract<7:0>(v5589))
  t278 = (0x9 * extract<7:0>(v5589))
  t279 = (0xa * extract<7:0>(v5589))
  t280 = (0xb * extract<7:0>(v5589))
  t281 = (0xc * extract<7:0>(v5589))
  t282 = (0xd * extract<7:0>(v5589))
  t283 = (0xe * extract<7:0>(v5589))
  t284 = (0xf * extract<7:0>(v5589))
  t285 = (0x10 * extract<7:0>(v5589))
  t286 = (0x11 * extract<7:0>(v5589))
  t287 = (0x12 * extract<7:0>(v5589))
  t288 = (0x13 * extract<7:0>(v5589))
  t289 = (0x14 * extract<7:0>(v5589))
  t290 = (0x15 * extract<7:0>(v5589))
  t291 = (0x16 * extract<7:0>(v5589))
  t292 = (0x17 * extract<7:0>(v5589))
  t293 = (0x18 * extract<7:0>(v5589))
  t294 = (0x19 * extract<7:0>(v5589))
  t295 = (0x1a * extract<7:0>(v5589))
  t296 = (0x1b * extract<7:0>(v5589))
  t297 = (0x1c * extract<7:0>(v5589))
  t298 = (0x1d * extract<7:0>(v5589))
  t299 = (0x1e * extract<7:0>(v5589))
  t300 = (0x1f * extract<7:0>(v5589))
  t301 = (0x20 * extract<7:0>(v5589))
  t302 = (0x21 * extract<7:0>(v5589))
  t303 = (0x22 * extract<7:0>(v5589))
  t304 = (0x23 * extract<7:0>(v5589))
  t305 = (0x24 * extract<7:0>(v5589))
  t306 = (0x25 * extract<7:0>(v5589))
  t307 = (0x26 * extract<7:0>(v5589))
  t308 = (0x27 * extract<7:0>(v5589))
  t309 = (0x28 * extract<7:0>(v5589))
  t310 = (0x29 * extract<7:0>(v5589))
  t311 = (0x2a * extract<7:0>(v5589))
  t312 = (0x2b * extract<7:0>(v5589))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140193c32: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420d80a8: mov rbp, rsp
    rbp = v2770;

    // 0x1420d80b2: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1420d80ba: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1420d80d6: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1420d80ef: mov rdx, rax
    rdx = v2792;

    // 0x1420d810c: mov r9, rbx
    r9 = v2815;

    // 0x1420d810f: xor r9, r8
    r9 = v2848;

    // 0x1420d8116: mov rcx, r9
    rcx = v2859;

    // 0x1420d811d: mov r10, r9
    r10 = v2859;

    // 0x1420d8131: mov r13, r10
    r13 = v2903;

    // 0x1420d813e: mov r8, rbx
    r8 = v2815;

    // 0x1420d8141: xor r8, r9
    r8 = v2909;

    // 0x1420d8148: mov rcx, r8
    rcx = v2920;

    // 0x1420d814f: mov rdi, r8
    rdi = v2920;

    // 0x1420d8166: mov r11, rbx
    r11 = v2815;

    // 0x1420d8169: xor r11, r10
    r11 = v2956;

    // 0x1420d8170: mov rcx, r11
    rcx = v2967;

    // 0x1420d8177: mov r8, r11
    r8 = v2967;

    // 0x1420d8196: mov r10, rbx
    r10 = v2815;

    // 0x1420d8199: xor r10, r9
    r10 = v3011;

    // 0x1420d81a0: mov rcx, r10
    rcx = v3022;

    // 0x1420d81a7: mov r11, r10
    r11 = v3022;

    // 0x1420d81b4: imul rsi, r14
    rsi = v2888;

    // 0x1420d823f: add rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1420d824e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1420d8256: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1420d8262: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1420d8273: mov edi, dword ptr [r12 + 0x50]
    rdi = t1;

    // 0x1420d827f: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1420d828b: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1420d829a: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1420d82a9: mov edi, dword ptr [r12 + 0x120]
    rdi = t2;

    // 0x1420d82b4: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1420d82c3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1420d82fb: mov r9, rsi
    r9 = v3427;

    // 0x1420d831b: mov r11, rsi
    r11 = v3456;

    // 0x1420d833b: mov r13, rsi
    r13 = v3485;

    // 0x1420d835b: mov r8, rdx
    r8 = v3514;

    // 0x1420d838b: imul rdx, r14
    rdx = v3552;

    // 0x1420d8396: mov rsi, rbx
    rsi = v2815;

    // 0x1420d83a7: mov rax, rsi
    rax = v3593;

    // 0x1420d83ad: mov rcx, rax
    rcx = v3604;

    // 0x1420d83c2: mov rax, rbx
    rax = v2815;

    // 0x1420d83c8: mov r10, rbx
    r10 = v2815;

    // 0x1420d83e4: imul r9, r14
    r9 = v3435;

    // 0x1420d83ec: imul r11, r14
    r11 = v3464;

    // 0x1420d83f4: imul r13, r14
    r13 = v3493;

    // 0x1420d83fc: imul r8, r14
    r8 = v3522;

    // 0x1420d8404: add rax, rcx
    rax = v3609;

    // 0x1420d8413: mov r8, rax
    r8 = v3737;

    // 0x1420d8419: add r8, r8
    r8 = v3757;

    // 0x1420d841c: lea rcx, [rax + rdi]
    rcx = v3753;

    // 0x1420d8420: mov r9, rcx
    r9 = v3772;

    // 0x1420d8423: sub rcx, r8
    rcx = v3772;

    // 0x1420d8430: mov r8, rax
    r8 = v3737;

    // 0x1420d8474: mov r13, r10
    r13 = v3634;

    // 0x1420d847b: mov r11, r10
    r11 = v3634;

    // 0x1420d848f: mov r15, rdi
    r15 = v3965;

    // 0x1420d84a1: add r15, rax
    r15 = v3978;

    // 0x1420d84ab: mov rax, r10
    rax = v4001;

    // 0x1420d84b2: add rax, r15
    rax = v3993;

    // 0x1420d84f1: mov rcx, r9
    rcx = v4031;

    // 0x1420d854a: mov r14, qword ptr [rbp - 0x28]
    r14 = v3634;

    // 0x1420d854e: mov rsi, r14
    rsi = v4259;

    // 0x1420d8562: mov rsi, r9
    rsi = v4031;

    // 0x1420d85b7: mov rax, qword ptr [rbp - 8]
    rax = v3677;

    // 0x1420d85c3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3692;

    // 0x1420d85ce: mov eax, dword ptr [rbp - 0x14]
    rax = t2;

    // 0x1420d85d1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3707;

    // 0x1420d8600: mov rdx, r14
    rdx = v4259;

    // 0x1420d8603: xor rdx, rdi
    rdx = v4526;

    // 0x1420d860a: mov rcx, rdx
    rcx = v4537;

    // 0x1420d8611: mov r14, rdx
    r14 = v4537;

    // 0x1420d8628: mov r10, qword ptr [rbp - 0x30]
    r10 = v3309;

    // 0x1420d862c: mov r9, r10
    r9 = v4575;

    // 0x1420d862f: xor r9, r8
    r9 = t3;

    // 0x1420d8632: imul r9, r8
    r9 = t4;

    // 0x1420d8636: mov rcx, r9
    rcx = v4586;

    // 0x1420d8639: shr rcx, 0x3c
    rcx = t5;

    // 0x1420d863d: mov rdx, r9
    rdx = v4586;

    // 0x1420d8640: shr rdx, 0x20
    rdx = t6;

    // 0x1420d8644: shr rdx, cl
    rdx = t7;

    // 0x1420d864f: xor rdx, r9
    rdx = t8;

    // 0x1420d8652: imul rdx, r8
    rdx = t9;

    // 0x1420d8660: mov r8, r10
    r8 = v4575;

    // 0x1420d8663: xor r8, rdi
    r8 = t10;

    // 0x1420d8666: imul r8, rdi
    r8 = t11;

    // 0x1420d866a: mov rcx, r8
    rcx = v4648;

    // 0x1420d866d: shr rcx, 0x3c
    rcx = t12;

    // 0x1420d8671: mov rbx, r8
    rbx = v4648;

    // 0x1420d8674: shr rbx, 0x20
    rbx = t13;

    // 0x1420d8678: shr rbx, cl
    rbx = t14;

    // 0x1420d867b: xor rbx, r8
    rbx = t15;

    // 0x1420d867e: imul rbx, rdi
    rbx = t16;

    // 0x1420d8682: xor rdx, rbx
    rdx = t17;

    // 0x1420d868f: mov r8, r10
    r8 = v4575;

    // 0x1420d8692: xor r8, rdi
    r8 = t18;

    // 0x1420d8695: imul r8, rdi
    r8 = t19;

    // 0x1420d8699: mov rcx, r8
    rcx = v4706;

    // 0x1420d869c: shr rcx, 0x3c
    rcx = t20;

    // 0x1420d86a0: mov r9, r8
    r9 = v4706;

    // 0x1420d86a3: shr r9, 0x20
    r9 = t21;

    // 0x1420d86a7: shr r9, cl
    r9 = t22;

    // 0x1420d86b4: xor rcx, rdx
    rcx = t23;

    // 0x1420d86b7: xor r9, r8
    r9 = t24;

    // 0x1420d86ba: imul r9, rdi
    r9 = t25;

    // 0x1420d86be: xor r9, rbx
    r9 = t26;

    // 0x1420d86cb: xor r8, r9
    r8 = t27;

    // 0x1420d86ce: or r8, rcx
    r8 = t28;

    // 0x1420d86db: mov rdi, r10
    rdi = v4575;

    // 0x1420d86de: mov r15, r10
    r15 = v4575;

    // 0x1420d86e1: xor rdi, rdx
    rdi = t29;

    // 0x1420d86e4: imul rdi, rdx
    rdi = t30;

    // 0x1420d86e8: mov rcx, rdi
    rcx = v4791;

    // 0x1420d86eb: shr rcx, 0x3c
    rcx = t31;

    // 0x1420d86ef: mov r9, rdi
    r9 = v4791;

    // 0x1420d86f2: shr r9, 0x20
    r9 = t32;

    // 0x1420d86f6: shr r9, cl
    r9 = t33;

    // 0x1420d86f9: xor r9, rdi
    r9 = t34;

    // 0x1420d86fc: imul r9, rdx
    r9 = t35;

    // 0x1420d8700: xor r9, rbx
    r9 = t36;

    // 0x1420d870d: xor rcx, r9
    rcx = t37;

    // 0x1420d8710: mov r9, r12
    r9 = v4519;

    // 0x1420d8713: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3909;

    // 0x1420d871a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2813;

    // 0x1420d871e: imul r9, rsi
    r9 = v4851;

    // 0x1420d8737: mov r10, qword ptr [rbp - 0x10]
    r10 = v2794;

    // 0x1420d874c: sub rdi, rdx
    rdi = v4907;

    // 0x1420d874f: imul rdi, r10
    rdi = v4909;

    // 0x1420d8756: or rcx, r8
    rcx = t38;

    // 0x1420d8759: mov rax, qword ptr [rbp - 0x70]
    rax = v3722;

    // 0x1420d8761: sete r10b
    r10 = t39;

    // 0x1420d876f: xor r15, r11
    r15 = t40;

    // 0x1420d8772: imul r15, r11
    r15 = t41;

    // 0x1420d8776: mov rcx, r15
    rcx = v4950;

    // 0x1420d8779: shr rcx, 0x3c
    rcx = t42;

    // 0x1420d877d: mov r13, r15
    r13 = v4950;

    // 0x1420d8780: shr r13, 0x20
    r13 = t43;

    // 0x1420d8784: shr r13, cl
    r13 = t44;

    // 0x1420d8791: mov rax, qword ptr [rbp - 0x80]
    rax = v3572;

    // 0x1420d8799: and r10d, esi
    r10 = t45;

    // 0x1420d879c: xor r13, r15
    r13 = t46;

    // 0x1420d879f: imul r13, r11
    r13 = t47;

    // 0x1420d87a3: xor r13, rbx
    r13 = t48;

    // 0x1420d87a6: sub r13, rdx
    r13 = v5013;

    // 0x1420d87a9: sub r13, rdi
    r13 = t49;

    // 0x1420d87b6: add r9, r13
    r9 = t50;

    // 0x1420d87b9: add rdx, qword ptr [rbp - 0x40]
    rdx = v3254;

    // 0x1420d87cd: imul r9, r10
    r9 = t51;

    // 0x1420d87d1: add r11, r9
    r11 = t52;

    // 0x1420d87d4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3122;

    // 0x1420d87e2: mov r15, qword ptr [rbp - 0x98]
    r15 = v3153;

    // 0x1420d87f6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3211;

    // 0x1420d8808: add rdx, r9
    rdx = v5110;

    // 0x1420d880b: mov rax, qword ptr [rbp - 0x10]
    rax = v4889;

    // 0x1420d880f: imul rdx, rax
    rdx = v5112;

    // 0x1420d8823: imul rdi, r10
    rdi = t53;

    // 0x1420d8827: or r10, rax
    r10 = t54;

    // 0x1420d882a: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3267;

    // 0x1420d8831: mov rax, qword ptr [rbp - 0xa8]
    rax = v3296;

    // 0x1420d8838: sub rax, r13
    rax = t55;

    // 0x1420d883b: mov r9, r15
    r9 = v5095;

    // 0x1420d883e: or r9, r10
    r9 = t56;

    // 0x1420d8841: imul r9, rax
    r9 = t57;

    // 0x1420d8845: add r9, r13
    r9 = t58;

    // 0x1420d8848: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x1420d8856: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3358;

    // 0x1420d885d: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3280;

    // 0x1420d8864: sub r13, r15
    r13 = t59;

    // 0x1420d886b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3309;

    // 0x1420d886f: mov r9d, ecx
    r9 = t60;

    // 0x1420d8872: sub r9, r15
    r9 = t61;

    // 0x1420d8875: sub r9, r13
    r9 = v5233;

    // 0x1420d8878: add r13, r15
    r13 = v5212;

    // 0x1420d887b: imul r9, r10
    r9 = t62;

    // 0x1420d887f: add r9, r13
    r9 = t63;

    // 0x1420d8886: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3322;

    // 0x1420d888d: sub r8, r9
    r8 = t64;

    // 0x1420d8890: imul r8, r10
    r8 = t65;

    // 0x1420d8894: add r8, r9
    r8 = t66;

    // 0x1420d889e: mov r8, qword ptr [rbp - 0x28]
    r8 = v3634;

    // 0x1420d88a2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3909;

    // 0x1420d88ad: add r8, rsi
    r8 = v5315;

    // 0x1420d88b3: imul r12, r10
    r12 = t67;

    // 0x1420d88b7: add r12, r8
    r12 = t68;

    // 0x1420d88c1: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3335;

    // 0x1420d88c8: mov rsi, qword ptr [rbp - 8]
    rsi = v4442;

    // 0x1420d88cc: sub rsi, r8
    rsi = t69;

    // 0x1420d88cf: imul rsi, r10
    rsi = t70;

    // 0x1420d88d3: add rsi, r8
    rsi = t71;

    // 0x1420d88dd: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3371;

    // 0x1420d88e4: sub r9, rcx
    r9 = t72;

    // 0x1420d88eb: mov r8, r15
    r8 = v5212;

    // 0x1420d88ee: sub r8, rcx
    r8 = t73;

    // 0x1420d88f1: sub r8, r9
    r8 = v5419;

    // 0x1420d88f4: imul r8, r10
    r8 = t74;

    // 0x1420d88f8: add r8, r9
    r8 = v5435;

    // 0x1420d88fb: add r8, rcx
    r8 = t75;

    // 0x1420d891d: mov r12, rax
    r12 = v5188;

    // 0x1420d8927: add rdx, rdi
    rdx = t76;

    // 0x1420d892a: add rdx, r11
    rdx = t77;

    // 0x1420d8937: add rax, rdx
    rax = t78;

    // 0x1420d8941: pop rbp
    rbp = v2057;

    // 0x1403b0e23: mov rsp, r12
    rsp = v5495;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5180;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5261;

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
    r9 = v5294;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5349;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5384;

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
    rdx = v5447;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b0e33: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t79;
    *(uint8_t*)0x7fff001fee4e = t80;
    *(uint8_t*)0x7fff001fee4d = t81;
    *(uint8_t*)0x7fff001fee4c = t82;
    *(uint8_t*)0x7fff001fee4b = t83;
    *(uint8_t*)0x7fff001fee4a = t84;
    *(uint8_t*)0x7fff001fee49 = t85;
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
    *(uint8_t*)0x7fff001fee77 = t86;
    *(uint8_t*)0x7fff001fee76 = t87;
    *(uint8_t*)0x7fff001fee75 = t88;
    *(uint8_t*)0x7fff001fee74 = t89;
    *(uint8_t*)0x7fff001fee73 = t90;
    *(uint8_t*)0x7fff001fee72 = t91;
    *(uint8_t*)0x7fff001fee71 = t92;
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
    *(uint8_t*)0x7fff001fee97 = t93;
    *(uint8_t*)0x7fff001fee96 = t94;
    *(uint8_t*)0x7fff001fee95 = t95;
    *(uint8_t*)0x7fff001fee94 = t96;
    *(uint8_t*)0x7fff001fee93 = t97;
    *(uint8_t*)0x7fff001fee92 = t98;
    *(uint8_t*)0x7fff001fee91 = t99;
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
    *(uint8_t*)0x7fff001feecf = t100;
    *(uint8_t*)0x7fff001feece = t101;
    *(uint8_t*)0x7fff001feecd = t102;
    *(uint8_t*)0x7fff001feecc = t103;
    *(uint8_t*)0x7fff001feecb = t104;
    *(uint8_t*)0x7fff001feeca = t105;
    *(uint8_t*)0x7fff001feec9 = t106;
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
    *(uint8_t*)0x7fff001fee27 = t107;
    *(uint8_t*)0x7fff001fee26 = t108;
    *(uint8_t*)0x7fff001fee25 = t109;
    *(uint8_t*)0x7fff001fee24 = t110;
    *(uint8_t*)0x7fff001fee23 = t111;
    *(uint8_t*)0x7fff001fee22 = t112;
    *(uint8_t*)0x7fff001fee21 = t113;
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
    *(uint8_t*)0x7fff001fef2f = t114;
    *(uint8_t*)0x7fff001fef2e = t115;
    *(uint8_t*)0x7fff001fef2d = t116;
    *(uint8_t*)0x7fff001fef2c = t117;
    *(uint8_t*)0x7fff001fef2b = t118;
    *(uint8_t*)0x7fff001fef2a = t119;
    *(uint8_t*)0x7fff001fef29 = t120;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t121;
    *(uint8_t*)0x7fff001fef3e = t122;
    *(uint8_t*)0x7fff001fef3d = t123;
    *(uint8_t*)0x7fff001fef3c = t124;
    *(uint8_t*)0x7fff001fef3b = t125;
    *(uint8_t*)0x7fff001fef3a = t126;
    *(uint8_t*)0x7fff001fef39 = t127;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t128;
    *(uint8_t*)0x7fff001fef46 = t129;
    *(uint8_t*)0x7fff001fef45 = t130;
    *(uint8_t*)0x7fff001fef44 = t131;
    *(uint8_t*)0x7fff001fef43 = t132;
    *(uint8_t*)0x7fff001fef42 = t133;
    *(uint8_t*)0x7fff001fef41 = t134;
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
    *(uint8_t*)0x7fff001fef67 = t135;
    *(uint8_t*)0x7fff001fef66 = t136;
    *(uint8_t*)0x7fff001fef65 = t137;
    *(uint8_t*)0x7fff001fef64 = t138;
    *(uint8_t*)0x7fff001fef63 = t139;
    *(uint8_t*)0x7fff001fef62 = t140;
    *(uint8_t*)0x7fff001fef61 = t141;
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
    *(uint8_t*)0x7fff001fef97 = t142;
    *(uint8_t*)0x7fff001fef96 = t143;
    *(uint8_t*)0x7fff001fef95 = t144;
    *(uint8_t*)0x7fff001fef94 = t145;
    *(uint8_t*)0x7fff001fef93 = t146;
    *(uint8_t*)0x7fff001fef92 = t147;
    *(uint8_t*)0x7fff001fef91 = t148;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t149;
    *(uint8_t*)0x7fff001fef9e = t150;
    *(uint8_t*)0x7fff001fef9d = t151;
    *(uint8_t*)0x7fff001fef9c = t152;
    *(uint8_t*)0x7fff001fef9b = t153;
    *(uint8_t*)0x7fff001fef9a = t154;
    *(uint8_t*)0x7fff001fef99 = t155;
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
    *(uint8_t*)0x7fff001fefb7 = t156;
    *(uint8_t*)0x7fff001fefb6 = t157;
    *(uint8_t*)0x7fff001fefb5 = t158;
    *(uint8_t*)0x7fff001fefb4 = t159;
    *(uint8_t*)0x7fff001fefb3 = t160;
    *(uint8_t*)0x7fff001fefb2 = t161;
    *(uint8_t*)0x7fff001fefb1 = t162;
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

    // 0x14044a75d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140193c43: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140193c54: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420d80a7: push rbp
    *(uint8_t*)0x7fff001fee37 = t135;
    *(uint8_t*)0x7fff001fee36 = t136;
    *(uint8_t*)0x7fff001fee35 = t137;
    *(uint8_t*)0x7fff001fee34 = t138;
    *(uint8_t*)0x7fff001fee33 = t139;
    *(uint8_t*)0x7fff001fee32 = t140;
    *(uint8_t*)0x7fff001fee31 = t141;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420d80cf: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1d3d88aecef6f36;

    // 0x1420d81b8: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x6e;
    *(uint8_t*)0x7fff001fedbe = 0xcf;
    *(uint8_t*)0x7fff001fedbd = 0xee;
    *(uint8_t*)0x7fff001fedbc = 0x34;
    *(uint8_t*)0x7fff001fedbb = 0xb1;
    *(uint8_t*)0x7fff001fedba = 0x3d;
    *(uint8_t*)0x7fff001fedb9 = 0xfa;
    *(uint64_t*)0x7fff001fedb8 = v2907;

    // 0x1420d81d9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe30ae2464c543748;

    // 0x1420d81e0: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3122;

    // 0x1420d81ff: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3153;

    // 0x1420d821a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3182;

    // 0x1420d822d: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3211;

    // 0x1420d8247: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3235;

    // 0x1420d8252: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x71;
    *(uint8_t*)0x7fff001fedf6 = 0x56;
    *(uint8_t*)0x7fff001fedf5 = 0x98;
    *(uint8_t*)0x7fff001fedf4 = 0xf8;
    *(uint8_t*)0x7fff001fedf3 = 0x44;
    *(uint8_t*)0x7fff001fedf2 = 0x3f;
    *(uint8_t*)0x7fff001fedf1 = 0x95;
    *(uint64_t*)0x7fff001fedf0 = v3254;

    // 0x1420d825b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t163;
    *(uint8_t*)0x7fff001fed7e = t164;
    *(uint8_t*)0x7fff001fed7d = t165;
    *(uint8_t*)0x7fff001fed7c = t166;
    *(uint8_t*)0x7fff001fed7b = t167;
    *(uint8_t*)0x7fff001fed7a = t168;
    *(uint8_t*)0x7fff001fed79 = t169;
    *(uint64_t*)0x7fff001fed78 = v3267;

    // 0x1420d8267: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t170;
    *(uint8_t*)0x7fff001fed76 = t171;
    *(uint8_t*)0x7fff001fed75 = t172;
    *(uint8_t*)0x7fff001fed74 = t173;
    *(uint8_t*)0x7fff001fed73 = t174;
    *(uint8_t*)0x7fff001fed72 = t175;
    *(uint8_t*)0x7fff001fed71 = t176;
    *(uint64_t*)0x7fff001fed70 = v3280;

    // 0x1420d8273: mov edi, dword ptr [r12 + 0x50]
    *(bytes<0>*)<sym> = t177;

    // 0x1420d8278: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t178;
    *(uint8_t*)0x7fff001fed8e = t179;
    *(uint8_t*)0x7fff001fed8d = t180;
    *(uint8_t*)0x7fff001fed8c = t181;
    *(uint8_t*)0x7fff001fed8b = t97;
    *(uint8_t*)0x7fff001fed8a = t98;
    *(uint8_t*)0x7fff001fed89 = t99;
    *(uint64_t*)0x7fff001fed88 = v3296;

    // 0x1420d8287: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t182;
    *(uint8_t*)0x7fff001fee06 = t183;
    *(uint8_t*)0x7fff001fee05 = t184;
    *(uint8_t*)0x7fff001fee04 = t185;
    *(uint8_t*)0x7fff001fee03 = t186;
    *(uint8_t*)0x7fff001fee02 = t187;
    *(uint8_t*)0x7fff001fee01 = t188;
    *(uint64_t*)0x7fff001fee00 = v3309;

    // 0x1420d8293: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t189;
    *(uint8_t*)0x7fff001fed6e = t190;
    *(uint8_t*)0x7fff001fed6d = t191;
    *(uint8_t*)0x7fff001fed6c = t192;
    *(uint8_t*)0x7fff001fed6b = t193;
    *(uint8_t*)0x7fff001fed6a = t194;
    *(uint8_t*)0x7fff001fed69 = t195;
    *(uint64_t*)0x7fff001fed68 = v3322;

    // 0x1420d82a2: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t196;
    *(uint8_t*)0x7fff001fed66 = t197;
    *(uint8_t*)0x7fff001fed65 = t198;
    *(uint8_t*)0x7fff001fed64 = t199;
    *(uint8_t*)0x7fff001fed63 = t200;
    *(uint8_t*)0x7fff001fed62 = t201;
    *(uint8_t*)0x7fff001fed61 = t202;
    *(uint64_t*)0x7fff001fed60 = v3335;

    // 0x1420d82a9: mov edi, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t203;

    // 0x1420d82b1: mov dword ptr [rbp - 0x14], edi
    *(uint8_t*)0x7fff001fee1f = t139;
    *(uint8_t*)0x7fff001fee1e = t140;
    *(uint8_t*)0x7fff001fee1d = t141;
    *(uint8_t*)0x7fff001fee1c = t204;
    *(uint32_t*)0x7fff001fee1c = v3348;

    // 0x1420d82bc: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t205;
    *(uint8_t*)0x7fff001fed86 = t206;
    *(uint8_t*)0x7fff001fed85 = t207;
    *(uint8_t*)0x7fff001fed84 = t208;
    *(uint8_t*)0x7fff001fed83 = t209;
    *(uint8_t*)0x7fff001fed82 = t210;
    *(uint8_t*)0x7fff001fed81 = t211;
    *(uint64_t*)0x7fff001fed80 = v3358;

    // 0x1420d82cb: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t212;
    *(uint8_t*)0x7fff001fed5e = t213;
    *(uint8_t*)0x7fff001fed5d = t214;
    *(uint8_t*)0x7fff001fed5c = t215;
    *(uint8_t*)0x7fff001fed5b = t216;
    *(uint8_t*)0x7fff001fed5a = t217;
    *(uint8_t*)0x7fff001fed59 = t218;
    *(uint64_t*)0x7fff001fed58 = v3371;

    // 0x1420d82d6: mov qword ptr [rsi + rdi], rcx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x60;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x4;
    *(uint64_t*)0x7fff001ff030 = v3293;

    // 0x1420d82e4: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1420d8392: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x26;
    *(uint8_t*)0x7fff001fedb6 = 0xb;
    *(uint8_t*)0x7fff001fedb5 = 0x97;
    *(uint8_t*)0x7fff001fedb4 = 0x22;
    *(uint8_t*)0x7fff001fedb3 = 0xc9;
    *(uint8_t*)0x7fff001fedb2 = 0x83;
    *(uint8_t*)0x7fff001fedb1 = 0x7d;
    *(uint64_t*)0x7fff001fedb0 = v3572;

    // 0x1420d83e0: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2813;

    // 0x1420d83e8: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3677;

    // 0x1420d83f0: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x2;
    *(uint64_t*)0x7fff001fedd8 = v3692;

    // 0x1420d83f8: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x2;
    *(uint64_t*)0x7fff001fedd0 = v3707;

    // 0x1420d8400: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3;
    *(uint64_t*)0x7fff001fedc0 = v3722;

    // 0x1420d8429: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1420d844b: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d8453: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d846b: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x2d;
    *(uint8_t*)0x7fff001fee16 = 0x2c;
    *(uint8_t*)0x7fff001fee15 = 0x87;
    *(uint8_t*)0x7fff001fee14 = 0x18;
    *(uint8_t*)0x7fff001fee13 = 0x8c;
    *(uint8_t*)0x7fff001fee12 = 0x9c;
    *(uint8_t*)0x7fff001fee11 = 0x5e;
    *(uint64_t*)0x7fff001fee10 = v3909;

    // 0x1420d8477: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3634;

    // 0x1420d849d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3978;

    // 0x1420d8509: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d850f: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x1a2797;

    // 0x1420d856c: cmp qword ptr [rbp - 0x50], r15
    *(bytes<0>*)<sym> = v3978;

    // 0x1420d8574: cmp r9, r15
    *(bytes<0>*)<sym> = v4031;

    // 0x1420d8595: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420d85b0: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x9356;

    // 0x1420d85bf: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4442;

    // 0x1420d85c7: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4442;

    // 0x1420d85d5: mov dword ptr [rcx + r11], eax
    *(uint8_t*)0x7fff001ff023 = t139;
    *(uint8_t*)0x7fff001ff022 = t140;
    *(uint8_t*)0x7fff001ff021 = t141;
    *(uint8_t*)0x7fff001ff020 = t204;
    *(uint32_t*)0x7fff001ff020 = v3348;

    // 0x1420d873e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4889;

    // 0x1420d8795: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0xf6;
    *(uint8_t*)0x7fff001ff00e = 0x8d;
    *(uint8_t*)0x7fff001ff00d = 0x70;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0xd5;
    *(uint8_t*)0x7fff001ff00a = 0x9a;
    *(uint8_t*)0x7fff001ff009 = 0x27;
    *(uint64_t*)0x7fff001ff008 = v4865;

    // 0x1420d8799: and r10d, esi
    *(bytes<0>*)<sym> = t219;

    // 0x1420d884f: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t220;
    *(uint8_t*)0x7fff001fee46 = t221;
    *(uint8_t*)0x7fff001fee45 = t222;
    *(uint8_t*)0x7fff001fee44 = t223;
    *(uint8_t*)0x7fff001fee43 = t224;
    *(uint8_t*)0x7fff001fee42 = t225;
    *(uint8_t*)0x7fff001fee41 = t226;
    *(uint64_t*)0x7fff001fee40 = v5076;

    // 0x1420d8852: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
    *(uint64_t*)0x7fff001fee48 = v5180;

    // 0x1420d886f: mov r9d, ecx
    *(bytes<0>*)<sym> = t234;

    // 0x1420d8882: mov qword ptr [rax + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t235;
    *(uint8_t*)0x7fff001fee76 = t236;
    *(uint8_t*)0x7fff001fee75 = t237;
    *(uint8_t*)0x7fff001fee74 = t238;
    *(uint8_t*)0x7fff001fee73 = t239;
    *(uint8_t*)0x7fff001fee72 = t240;
    *(uint8_t*)0x7fff001fee71 = t241;
    *(uint64_t*)0x7fff001fee70 = v5261;

    // 0x1420d8897: mov qword ptr [rax + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t242;
    *(uint8_t*)0x7fff001fef2e = t243;
    *(uint8_t*)0x7fff001fef2d = t244;
    *(uint8_t*)0x7fff001fef2c = t245;
    *(uint8_t*)0x7fff001fef2b = t246;
    *(uint8_t*)0x7fff001fef2a = t247;
    *(uint8_t*)0x7fff001fef29 = t248;
    *(uint64_t*)0x7fff001fef28 = v5294;

    // 0x1420d88ba: mov qword ptr [rax + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t249;
    *(uint8_t*)0x7fff001fef36 = t250;
    *(uint8_t*)0x7fff001fef35 = t251;
    *(uint8_t*)0x7fff001fef34 = t252;
    *(uint8_t*)0x7fff001fef33 = t253;
    *(uint8_t*)0x7fff001fef32 = t254;
    *(uint8_t*)0x7fff001fef31 = t255;
    *(uint64_t*)0x7fff001fef30 = v5349;

    // 0x1420d88d6: mov qword ptr [rax + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t256;
    *(uint8_t*)0x7fff001fef46 = t257;
    *(uint8_t*)0x7fff001fef45 = t258;
    *(uint8_t*)0x7fff001fef44 = t259;
    *(uint8_t*)0x7fff001fef43 = t260;
    *(uint8_t*)0x7fff001fef42 = t261;
    *(uint8_t*)0x7fff001fef41 = t262;
    *(uint64_t*)0x7fff001fef40 = v5384;

    // 0x1420d88fe: mov qword ptr [rax + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t263;
    *(uint8_t*)0x7fff001fefb6 = t264;
    *(uint8_t*)0x7fff001fefb5 = t265;
    *(uint8_t*)0x7fff001fefb4 = t266;
    *(uint8_t*)0x7fff001fefb3 = t267;
    *(uint8_t*)0x7fff001fefb2 = t268;
    *(uint8_t*)0x7fff001fefb1 = t269;
    *(uint64_t*)0x7fff001fefb0 = v5447;

    // 0x1420d8916: mov qword ptr [rax + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x24;
    *(uint8_t*)0x7fff001fefde = 0xcb;
    *(uint8_t*)0x7fff001fefdd = 0x9d;
    *(uint8_t*)0x7fff001fefdc = 0xc2;
    *(uint8_t*)0x7fff001fefdb = 0x30;
    *(uint8_t*)0x7fff001fefda = 0x22;
    *(uint8_t*)0x7fff001fefd9 = 0xb4;
    *(uint64_t*)0x7fff001fefd8 = v5476;

    // 0x1403b0e26: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xe;
    *(uint64_t*)0x7fff001fee38 = 0x1403b0e2b;

    // 0x1403b0e33: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xe;
    *(uint64_t*)0x7fff001feff8 = 0x1403b0e37;

    // 0xf68d7024d59a2797: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t270;
    *(uint8_t*)0xf68d7024d59a2797 = t270;

    // 0xf68d7024d59a2799: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t271;
    *(uint8_t*)0xf68d7024d59a2797 = t271;

    // 0xf68d7024d59a279b: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t272;
    *(uint8_t*)0xf68d7024d59a2797 = t272;

    // 0xf68d7024d59a279d: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t273;
    *(uint8_t*)0xf68d7024d59a2797 = t273;

    // 0xf68d7024d59a279f: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t274;
    *(uint8_t*)0xf68d7024d59a2797 = t274;

    // 0xf68d7024d59a27a1: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t275;
    *(uint8_t*)0xf68d7024d59a2797 = t275;

    // 0xf68d7024d59a27a3: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t276;
    *(uint8_t*)0xf68d7024d59a2797 = t276;

    // 0xf68d7024d59a27a5: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t277;
    *(uint8_t*)0xf68d7024d59a2797 = t277;

    // 0xf68d7024d59a27a7: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t278;
    *(uint8_t*)0xf68d7024d59a2797 = t278;

    // 0xf68d7024d59a27a9: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t279;
    *(uint8_t*)0xf68d7024d59a2797 = t279;

    // 0xf68d7024d59a27ab: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t280;
    *(uint8_t*)0xf68d7024d59a2797 = t280;

    // 0xf68d7024d59a27ad: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t281;
    *(uint8_t*)0xf68d7024d59a2797 = t281;

    // 0xf68d7024d59a27af: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t282;
    *(uint8_t*)0xf68d7024d59a2797 = t282;

    // 0xf68d7024d59a27b1: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t283;
    *(uint8_t*)0xf68d7024d59a2797 = t283;

    // 0xf68d7024d59a27b3: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t284;
    *(uint8_t*)0xf68d7024d59a2797 = t284;

    // 0xf68d7024d59a27b5: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t285;
    *(uint8_t*)0xf68d7024d59a2797 = t285;

    // 0xf68d7024d59a27b7: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t286;
    *(uint8_t*)0xf68d7024d59a2797 = t286;

    // 0xf68d7024d59a27b9: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t287;
    *(uint8_t*)0xf68d7024d59a2797 = t287;

    // 0xf68d7024d59a27bb: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t288;
    *(uint8_t*)0xf68d7024d59a2797 = t288;

    // 0xf68d7024d59a27bd: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t289;
    *(uint8_t*)0xf68d7024d59a2797 = t289;

    // 0xf68d7024d59a27bf: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t290;
    *(uint8_t*)0xf68d7024d59a2797 = t290;

    // 0xf68d7024d59a27c1: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t291;
    *(uint8_t*)0xf68d7024d59a2797 = t291;

    // 0xf68d7024d59a27c3: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t292;
    *(uint8_t*)0xf68d7024d59a2797 = t292;

    // 0xf68d7024d59a27c5: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t293;
    *(uint8_t*)0xf68d7024d59a2797 = t293;

    // 0xf68d7024d59a27c7: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t294;
    *(uint8_t*)0xf68d7024d59a2797 = t294;

    // 0xf68d7024d59a27c9: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t295;
    *(uint8_t*)0xf68d7024d59a2797 = t295;

    // 0xf68d7024d59a27cb: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t296;
    *(uint8_t*)0xf68d7024d59a2797 = t296;

    // 0xf68d7024d59a27cd: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t297;
    *(uint8_t*)0xf68d7024d59a2797 = t297;

    // 0xf68d7024d59a27cf: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t298;
    *(uint8_t*)0xf68d7024d59a2797 = t298;

    // 0xf68d7024d59a27d1: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t299;
    *(uint8_t*)0xf68d7024d59a2797 = t299;

    // 0xf68d7024d59a27d3: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t300;
    *(uint8_t*)0xf68d7024d59a2797 = t300;

    // 0xf68d7024d59a27d5: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t301;
    *(uint8_t*)0xf68d7024d59a2797 = t301;

    // 0xf68d7024d59a27d7: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t302;
    *(uint8_t*)0xf68d7024d59a2797 = t302;

    // 0xf68d7024d59a27d9: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t303;
    *(uint8_t*)0xf68d7024d59a2797 = t303;

    // 0xf68d7024d59a27db: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t304;
    *(uint8_t*)0xf68d7024d59a2797 = t304;

    // 0xf68d7024d59a27dd: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t305;
    *(uint8_t*)0xf68d7024d59a2797 = t305;

    // 0xf68d7024d59a27df: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t306;
    *(uint8_t*)0xf68d7024d59a2797 = t306;

    // 0xf68d7024d59a27e1: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t307;
    *(uint8_t*)0xf68d7024d59a2797 = t307;

    // 0xf68d7024d59a27e3: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t308;
    *(uint8_t*)0xf68d7024d59a2797 = t308;

    // 0xf68d7024d59a27e5: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t309;
    *(uint8_t*)0xf68d7024d59a2797 = t309;

    // 0xf68d7024d59a27e7: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t310;
    *(uint8_t*)0xf68d7024d59a2797 = t310;

    // 0xf68d7024d59a27e9: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t311;
    *(uint8_t*)0xf68d7024d59a2797 = t311;

    // 0xf68d7024d59a27eb: add byte ptr [rax], al
    *(uint8_t*)0xf68d7024d59a2797 = t312;
    *(uint8_t*)0xf68d7024d59a2797 = t312;
```

# Devirtualized pseudocode — chain driver_14042d833

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042d833` |
| seed | `0xcb78cfc4c247ecd2` |
| insns_emulated | `3312` |
| expected_insns | `651` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x71a5ee4023b81cc8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 632 |
| raw mem_writes | 6083 |
| stmts after lifting | 1601 |
| constant-only writes before fold | 979 |
| constant-only writes after fold  | 979 |
| byte-stores coalesced | 84 |
| stmts killed by DCE | 469 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x71a5ee4023b8087a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x71a5ee4023b81cca
```

## CSE common sub-expressions

```
    t1 = (v4551 ^ v4549)
    t2 = (v4553 * v4549)
    t3 = (v4564 >> 0x3c)
    t4 = (v4573 >> 0x20)
    t5 = (v4575 >> (zext<64>(extract<7:0>(v4566)) & 0x3f))
    t6 = (v4591 ^ v4589)
    t7 = (v4593 * v4589)
    t8 = (v4604 >> 0x3c)
    t9 = (v4613 >> 0x20)
   t10 = (v4615 >> (zext<64>(extract<7:0>(v4606)) & 0x3f))
   t11 = (v4582 ^ v4560)
   t12 = (v4629 * v4549)
   t13 = (v4622 ^ v4600)
   t14 = (v4640 * v4589)
   t15 = (v4647 ^ v4636)
   t16 = (v4658 ^ v4651)
   t17 = (v4669 ^ v4667)
   t18 = (v4671 * v4667)
   t19 = (v4682 >> 0x3c)
   t20 = (v4691 >> 0x20)
   t21 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t22 = (v4700 ^ v4678)
   t23 = (v4707 * v4667)
   t24 = (v4714 ^ v4636)
   t25 = (v4725 ^ v4718)
   t26 = (v4727 | v4660)
   t27 = concat(0x4040b02dfa1181, ((v4773 == 1) ? 0x1 : 0x0))
   t28 = (v4809 ^ v4807)
   t29 = (v4811 * v4807)
   t30 = (v4822 >> 0x3c)
   t31 = (v4831 >> 0x20)
   t32 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t33 = (v4840 ^ v4818)
   t34 = (v4862 * v4807)
   t35 = concat(0x0, (0x1 & ((v4773 == 1) ? 0x1 : 0x0)))
   t36 = (v4869 ^ v4636)
   t37 = concat(0x0, ((v4904 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4909)
   t39 = zext<?>(v4912)
   t40 = (v4547 ^ v4920)
   t41 = (v4922 * v4920)
   t42 = (v4933 >> 0x3c)
   t43 = (v4942 >> 0x20)
   t44 = (v4944 >> (zext<64>(extract<7:0>(v4935)) & 0x3f))
   t45 = (v4951 ^ v4929)
   t46 = (v4958 * v4920)
   t47 = (v4965 ^ v4636)
   t48 = (v4984 - v4764)
   t49 = (v4994 + v4986)
   t50 = (v4996 * v4913)
   t51 = (v5004 + v4764)
   t52 = -(v5008)
   t53 = (v5136 - v5008)
   t54 = (v5154 + v5146)
   t55 = (v5228 - v5008)
   t56 = (v5008 + v3904)
   t57 = (v5282 + v5274)
   t58 = (v5266 + v5292)
   t59 = (v5325 + v4976)
   t60 = (v5327 * v4913)
   t61 = -(v5335)
   t62 = (v5347 + v5339)
   t63 = (v5357 | v5359)
   t64 = (v5402 * v4913)
   t65 = (v5400 - v5410)
   t66 = (v5460 * v5462)
   t67 = (v5453 * v5470)
   t68 = (v5482 - v5478)
   t69 = (v5470 - v5478)
   t70 = (v5597 * v5361)
   t71 = -(v5605)
   t72 = -(v5638)
   t73 = (v5128 - v5711)
   t74 = (v5721 + v5713)
   t75 = (v5220 - v5335)
   t76 = (v5751 + v5759)
   t77 = (v5769 + v5711)
   t78 = (v5787 + v5779)
   t79 = (v5830 + v5822)
   t80 = (v5410 + v4338)
   t81 = (v5888 + v5880)
   t82 = (v5890 + v5306)
   t83 = extract<63:56>(v2048)
   t84 = extract<55:48>(v2048)
   t85 = extract<47:40>(v2048)
   t86 = extract<39:32>(v2048)
   t87 = extract<31:24>(v2048)
   t88 = extract<23:16>(v2048)
   t89 = extract<15:8>(v2048)
   t90 = extract<63:56>(v2050)
   t91 = extract<55:48>(v2050)
   t92 = extract<47:40>(v2050)
   t93 = extract<39:32>(v2050)
   t94 = extract<31:24>(v2050)
   t95 = extract<23:16>(v2050)
   t96 = extract<15:8>(v2050)
   t97 = extract<63:56>(v2054)
   t98 = extract<55:48>(v2054)
   t99 = extract<47:40>(v2054)
  t100 = extract<39:32>(v2054)
  t101 = extract<31:24>(v2054)
  t102 = extract<23:16>(v2054)
  t103 = extract<15:8>(v2054)
  t104 = extract<63:56>(v2058)
  t105 = extract<55:48>(v2058)
  t106 = extract<47:40>(v2058)
  t107 = extract<39:32>(v2058)
  t108 = extract<31:24>(v2058)
  t109 = extract<23:16>(v2058)
  t110 = extract<15:8>(v2058)
  t111 = extract<63:56>(v2056)
  t112 = extract<55:48>(v2056)
  t113 = extract<47:40>(v2056)
  t114 = extract<39:32>(v2056)
  t115 = extract<31:24>(v2056)
  t116 = extract<23:16>(v2056)
  t117 = extract<15:8>(v2056)
  t118 = extract<63:56>(v2051)
  t119 = extract<55:48>(v2051)
  t120 = extract<47:40>(v2051)
  t121 = extract<39:32>(v2051)
  t122 = extract<31:24>(v2051)
  t123 = extract<23:16>(v2051)
  t124 = extract<15:8>(v2051)
  t125 = extract<63:56>(v2053)
  t126 = extract<55:48>(v2053)
  t127 = extract<47:40>(v2053)
  t128 = extract<39:32>(v2053)
  t129 = extract<31:24>(v2053)
  t130 = extract<23:16>(v2053)
  t131 = extract<15:8>(v2053)
  t132 = extract<63:56>(v2055)
  t133 = extract<55:48>(v2055)
  t134 = extract<47:40>(v2055)
  t135 = extract<39:32>(v2055)
  t136 = extract<31:24>(v2055)
  t137 = extract<23:16>(v2055)
  t138 = extract<15:8>(v2055)
  t139 = extract<63:56>(v2057)
  t140 = extract<55:48>(v2057)
  t141 = extract<47:40>(v2057)
  t142 = extract<39:32>(v2057)
  t143 = extract<31:24>(v2057)
  t144 = extract<23:16>(v2057)
  t145 = extract<15:8>(v2057)
  t146 = extract<63:56>(v2403)
  t147 = extract<55:48>(v2403)
  t148 = extract<47:40>(v2403)
  t149 = extract<39:32>(v2403)
  t150 = extract<31:24>(v2403)
  t151 = extract<23:16>(v2403)
  t152 = extract<15:8>(v2403)
  t153 = extract<63:56>(v2059)
  t154 = extract<55:48>(v2059)
  t155 = extract<47:40>(v2059)
  t156 = extract<39:32>(v2059)
  t157 = extract<31:24>(v2059)
  t158 = extract<23:16>(v2059)
  t159 = extract<15:8>(v2059)
  t160 = extract<63:56>(v2049)
  t161 = extract<55:48>(v2049)
  t162 = extract<47:40>(v2049)
  t163 = extract<39:32>(v2049)
  t164 = extract<31:24>(v2049)
  t165 = extract<23:16>(v2049)
  t166 = extract<15:8>(v2049)
  t167 = extract<63:56>(v4274)
  t168 = extract<55:48>(v4274)
  t169 = extract<47:40>(v4274)
  t170 = extract<39:32>(v4274)
  t171 = extract<31:24>(v4274)
  t172 = extract<23:16>(v4274)
  t173 = extract<15:8>(v4274)
  t174 = extract<63:56>(v4289)
  t175 = extract<55:48>(v4289)
  t176 = extract<47:40>(v4289)
  t177 = extract<39:32>(v4289)
  t178 = extract<31:24>(v4289)
  t179 = extract<23:16>(v4289)
  t180 = extract<15:8>(v4289)
  t181 = extract<63:56>(v4304)
  t182 = extract<55:48>(v4304)
  t183 = extract<47:40>(v4304)
  t184 = extract<39:32>(v4304)
  t185 = extract<31:24>(v4304)
  t186 = extract<23:16>(v4304)
  t187 = extract<15:8>(v4304)
  t188 = extract<63:56>(v4775)
  t189 = extract<55:48>(v4775)
  t190 = extract<47:40>(v4775)
  t191 = extract<39:32>(v4775)
  t192 = extract<31:24>(v4775)
  t193 = extract<23:16>(v4775)
  t194 = extract<15:8>(v4775)
  t195 = (v4882 - v4889)
  t196 = (0x1 & ((v4773 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v4908)
  t198 = (extract<31:0>(v4906) & v4909)
  t199 = extract<63:56>(v5306)
  t200 = extract<55:48>(v5306)
  t201 = extract<47:40>(v5306)
  t202 = extract<39:32>(v5306)
  t203 = extract<31:24>(v5306)
  t204 = extract<23:16>(v5306)
  t205 = extract<15:8>(v5306)
  t206 = extract<63:56>(v5414)
  t207 = extract<55:48>(v5414)
  t208 = extract<47:40>(v5414)
  t209 = extract<39:32>(v5414)
  t210 = extract<31:24>(v5414)
  t211 = extract<23:16>(v5414)
  t212 = extract<15:8>(v5414)
  t213 = extract<63:56>(v5550)
  t214 = extract<55:48>(v5550)
  t215 = extract<47:40>(v5550)
  t216 = extract<39:32>(v5550)
  t217 = extract<31:24>(v5550)
  t218 = extract<23:16>(v5550)
  t219 = extract<15:8>(v5550)
  t220 = extract<63:56>(v5540)
  t221 = extract<55:48>(v5540)
  t222 = extract<47:40>(v5540)
  t223 = extract<39:32>(v5540)
  t224 = extract<31:24>(v5540)
  t225 = extract<23:16>(v5540)
  t226 = extract<15:8>(v5540)
  t227 = extract<63:56>(v5574)
  t228 = extract<55:48>(v5574)
  t229 = extract<47:40>(v5574)
  t230 = extract<39:32>(v5574)
  t231 = extract<31:24>(v5574)
  t232 = extract<23:16>(v5574)
  t233 = extract<15:8>(v5574)
  t234 = extract<63:56>(v5666)
  t235 = extract<55:48>(v5666)
  t236 = extract<47:40>(v5666)
  t237 = extract<39:32>(v5666)
  t238 = extract<31:24>(v5666)
  t239 = extract<23:16>(v5666)
  t240 = extract<15:8>(v5666)
  t241 = extract<63:56>(v5685)
  t242 = extract<55:48>(v5685)
  t243 = extract<47:40>(v5685)
  t244 = extract<39:32>(v5685)
  t245 = extract<31:24>(v5685)
  t246 = extract<23:16>(v5685)
  t247 = extract<15:8>(v5685)
  t248 = extract<63:56>(v5698)
  t249 = extract<55:48>(v5698)
  t250 = extract<47:40>(v5698)
  t251 = extract<39:32>(v5698)
  t252 = extract<31:24>(v5698)
  t253 = extract<23:16>(v5698)
  t254 = extract<15:8>(v5698)
  t255 = extract<63:56>(v5801)
  t256 = extract<55:48>(v5801)
  t257 = extract<47:40>(v5801)
  t258 = extract<39:32>(v5801)
  t259 = extract<31:24>(v5801)
  t260 = extract<23:16>(v5801)
  t261 = extract<15:8>(v5801)
  t262 = extract<7:0>(v5966)
  t263 = (0x2 * extract<7:0>(v5966))
  t264 = (0x3 * extract<7:0>(v5966))
  t265 = (0x4 * extract<7:0>(v5966))
  t266 = (0x5 * extract<7:0>(v5966))
  t267 = (0x6 * extract<7:0>(v5966))
  t268 = (0x7 * extract<7:0>(v5966))
  t269 = (0x8 * extract<7:0>(v5966))
  t270 = (0x9 * extract<7:0>(v5966))
  t271 = (0xa * extract<7:0>(v5966))
  t272 = (0xb * extract<7:0>(v5966))
  t273 = (0xc * extract<7:0>(v5966))
  t274 = (0xd * extract<7:0>(v5966))
  t275 = (0xe * extract<7:0>(v5966))
  t276 = (0xf * extract<7:0>(v5966))
  t277 = (0x10 * extract<7:0>(v5966))
  t278 = (0x11 * extract<7:0>(v5966))
  t279 = (0x12 * extract<7:0>(v5966))
  t280 = (0x13 * extract<7:0>(v5966))
  t281 = (0x14 * extract<7:0>(v5966))
  t282 = (0x15 * extract<7:0>(v5966))
  t283 = (0x16 * extract<7:0>(v5966))
  t284 = (0x17 * extract<7:0>(v5966))
  t285 = (0x18 * extract<7:0>(v5966))
  t286 = (0x19 * extract<7:0>(v5966))
  t287 = (0x1a * extract<7:0>(v5966))
  t288 = (0x1b * extract<7:0>(v5966))
  t289 = (0x1c * extract<7:0>(v5966))
  t290 = (0x1d * extract<7:0>(v5966))
  t291 = (0x1e * extract<7:0>(v5966))
  t292 = (0x1f * extract<7:0>(v5966))
  t293 = (0x20 * extract<7:0>(v5966))
  t294 = (0x21 * extract<7:0>(v5966))
  t295 = (0x22 * extract<7:0>(v5966))
  t296 = (0x23 * extract<7:0>(v5966))
  t297 = (0x24 * extract<7:0>(v5966))
  t298 = (0x25 * extract<7:0>(v5966))
  t299 = (0x26 * extract<7:0>(v5966))
  t300 = (0x27 * extract<7:0>(v5966))
  t301 = (0x28 * extract<7:0>(v5966))
  t302 = (0x29 * extract<7:0>(v5966))
  t303 = (0x2a * extract<7:0>(v5966))
  t304 = (0x2b * extract<7:0>(v5966))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14283221b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14207e687: mov rbp, rsp
    rbp = v2770;

    // 0x14207e691: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14207e699: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14207e6a1: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14207e739: add r9, rdi
    r9 = v2963;

    // 0x14207e74a: mov r9, r14
    r9 = v2794;

    // 0x14207e74d: xor r9, r8
    r9 = v2990;

    // 0x14207e754: mov rcx, r9
    rcx = v3001;

    // 0x14207e75b: mov rdi, r9
    rdi = v3001;

    // 0x14207e76f: mov r11, r14
    r11 = v2794;

    // 0x14207e772: xor r11, r10
    r11 = v3030;

    // 0x14207e779: mov rcx, r11
    rcx = v3041;

    // 0x14207e780: mov rbx, r11
    rbx = v3041;

    // 0x14207e7b2: mov r10, r14
    r10 = v2794;

    // 0x14207e7b5: xor r10, r9
    r10 = v3109;

    // 0x14207e7bc: mov rcx, r10
    rcx = v3120;

    // 0x14207e7c3: mov r11, r10
    r11 = v3120;

    // 0x14207e7ee: mov r11, r14
    r11 = v2794;

    // 0x14207e7f1: xor r11, r10
    r11 = v3176;

    // 0x14207e7f8: mov rcx, r11
    rcx = v3187;

    // 0x14207e7ff: mov rbx, r11
    rbx = v3187;

    // 0x14207e832: mov r10, r14
    r10 = v2794;

    // 0x14207e835: xor r10, r9
    r10 = v3259;

    // 0x14207e83c: mov rcx, r10
    rcx = v3270;

    // 0x14207e843: mov r11, r10
    r11 = v3270;

    // 0x14207e886: mov r8, r9
    r8 = v3338;

    // 0x14207e889: mov rbx, r9
    rbx = v3338;

    // 0x14207e893: mov rcx, r8
    rcx = v3368;

    // 0x14207e89a: mov r9, r8
    r9 = v3368;

    // 0x14207e8b1: mov r11, rbx
    r11 = v3359;

    // 0x14207e8bb: mov rcx, r11
    rcx = v3415;

    // 0x14207e8c2: mov r8, r11
    r8 = v3415;

    // 0x14207e8eb: mov r10, rbx
    r10 = v3359;

    // 0x14207e8f5: mov rcx, r10
    rcx = v3488;

    // 0x14207e8fc: mov r11, r10
    r11 = v3488;

    // 0x14207e938: mov r13, rcx
    r13 = v3568;

    // 0x14207e94c: mov r10, rbx
    r10 = v3359;

    // 0x14207e956: mov rcx, r10
    rcx = v3599;

    // 0x14207e95d: mov r8, r10
    r8 = v3599;

    // 0x14207e98f: mov r11, rbx
    r11 = v3659;

    // 0x14207e992: xor r11, r10
    r11 = v3673;

    // 0x14207e999: mov rcx, r11
    rcx = v3684;

    // 0x14207e9a0: mov rdi, r11
    rdi = v3684;

    // 0x14207e9b7: mov r9, rcx
    r9 = v3715;

    // 0x14207e9d2: mov r10, rbx
    r10 = v3659;

    // 0x14207e9d5: xor r10, r8
    r10 = v3746;

    // 0x14207e9dc: mov rcx, r10
    rcx = v3757;

    // 0x14207e9e7: mov rax, r10
    rax = v3757;

    // 0x14207e9ee: shr rax, cl
    rax = v3783;

    // 0x14207ea05: mov r10, rbx
    r10 = v3659;

    // 0x14207ea08: xor r10, r8
    r10 = v3815;

    // 0x14207ea0f: mov rcx, r10
    rcx = v3826;

    // 0x14207ea16: mov r11, r10
    r11 = v3826;

    // 0x14207ea48: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x14207ea4c: add r8, rsi
    r8 = v3902;

    // 0x14207ea5e: mov r12, r8
    r12 = v3936;

    // 0x14207ea72: mov r10, rbx
    r10 = v3659;

    // 0x14207ea75: xor r10, r8
    r10 = v3954;

    // 0x14207ea7c: mov rcx, r10
    rcx = v3965;

    // 0x14207ea83: mov r11, r10
    r11 = v3965;

    // 0x14207eabb: mov rcx, r9
    rcx = v3722;

    // 0x14207eacd: or rcx, rsi
    rcx = v4078;

    // 0x14207eada: imul rdi, rcx
    rdi = v4087;

    // 0x14207eaf5: imul rdi, rcx
    rdi = v4103;

    // 0x14207eb06: mov r8, rsi
    r8 = v4111;

    // 0x14207eb13: imul rdi, rcx
    rdi = v4121;

    // 0x14207eb24: mov r10, rcx
    r10 = v4129;

    // 0x14207eb34: mov rax, qword ptr [rbp - 0x28]
    rax = v2809;

    // 0x14207eb51: mov rsi, r14
    rsi = v2794;

    // 0x14207eb62: mov rax, rsi
    rax = v4182;

    // 0x14207eb68: mov rcx, rax
    rcx = v4193;

    // 0x14207eb6b: add r11, rdi
    r11 = v4172;

    // 0x14207eba2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2673;

    // 0x14207eba6: imul r9, qword ptr [rdi + 0xe8]
    r9 = v2051;

    // 0x14207ebb5: imul r8, qword ptr [rdi + 0xf8]
    r8 = v2053;

    // 0x14207ebc1: imul r10, qword ptr [rdi + 0x158]
    r10 = v2059;

    // 0x14207ebd7: mov r13, r12
    r13 = v3943;

    // 0x14207ebde: imul r8, r12
    r8 = v4319;

    // 0x14207ebed: mov r9, rdi
    r9 = v4272;

    // 0x14207ebf0: add rax, rcx
    rax = v4198;

    // 0x14207ec06: mov rdi, rcx
    rdi = v4392;

    // 0x14207ec09: sub rcx, rsi
    rcx = v4392;

    // 0x14207ec0f: mov rsi, rax
    rsi = v4359;

    // 0x14207ec22: mov r8, rax
    r8 = v4359;

    // 0x14207ec5a: mov rdi, qword ptr [r9 + 0x50]
    rdi = v2054;

    // 0x14207ec68: mov r8, rdi
    r8 = v4547;

    // 0x14207ec6b: xor r8, rdx
    r8 = t1;

    // 0x14207ec6e: imul r8, rdx
    r8 = t2;

    // 0x14207ec72: mov rcx, r8
    rcx = v4560;

    // 0x14207ec75: shr rcx, 0x3c
    rcx = t3;

    // 0x14207ec79: mov rax, r8
    rax = v4560;

    // 0x14207ec7c: shr rax, 0x20
    rax = t4;

    // 0x14207ec80: shr rax, cl
    rax = t5;

    // 0x14207ec8d: mov r14, rdi
    r14 = v4547;

    // 0x14207ec90: xor r14, r10
    r14 = t6;

    // 0x14207ec93: imul r14, r10
    r14 = t7;

    // 0x14207ec97: mov rcx, r14
    rcx = v4600;

    // 0x14207ec9a: shr rcx, 0x3c
    rcx = t8;

    // 0x14207ec9e: mov r15, r14
    r15 = v4600;

    // 0x14207eca1: shr r15, 0x20
    r15 = t9;

    // 0x14207eca5: shr r15, cl
    r15 = t10;

    // 0x14207eca8: xor rax, r8
    rax = t11;

    // 0x14207ecab: imul rax, rdx
    rax = t12;

    // 0x14207ecaf: xor r15, r14
    r15 = t13;

    // 0x14207ecb2: imul r15, r10
    r15 = t14;

    // 0x14207ecb6: xor r15, rax
    r15 = t15;

    // 0x14207ecc3: xor rdx, r15
    rdx = t16;

    // 0x14207ecd0: mov r10, rdi
    r10 = v4547;

    // 0x14207ecd3: xor r10, r8
    r10 = t17;

    // 0x14207ecd6: imul r10, r8
    r10 = t18;

    // 0x14207ecda: mov rcx, r10
    rcx = v4678;

    // 0x14207ecdd: shr rcx, 0x3c
    rcx = t19;

    // 0x14207ece1: mov r14, r10
    r14 = v4678;

    // 0x14207ece4: shr r14, 0x20
    r14 = t20;

    // 0x14207ece8: shr r14, cl
    r14 = t21;

    // 0x14207eceb: xor r14, r10
    r14 = t22;

    // 0x14207ecee: imul r14, r8
    r14 = t23;

    // 0x14207ecf2: xor r14, rax
    r14 = t24;

    // 0x14207ecff: xor rcx, r14
    rcx = t25;

    // 0x14207ed02: mov r12, qword ptr [rbp - 0x78]
    r12 = v3340;

    // 0x14207ed06: mov rsi, r12
    rsi = v4734;

    // 0x14207ed16: sub r14, r12
    r14 = v4746;

    // 0x14207ed20: imul r14, r13
    r14 = v4756;

    // 0x14207ed24: or rcx, rdx
    rcx = t26;

    // 0x14207ed27: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x14207ed39: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2971;

    // 0x14207ed45: sete dl
    rdx = t27;

    // 0x14207ed52: mov r10, rdi
    r10 = v4547;

    // 0x14207ed55: xor r10, r8
    r10 = t28;

    // 0x14207ed58: imul r10, r8
    r10 = t29;

    // 0x14207ed5c: mov rcx, r10
    rcx = v4818;

    // 0x14207ed5f: shr rcx, 0x3c
    rcx = t30;

    // 0x14207ed63: mov r15, r10
    r15 = v4818;

    // 0x14207ed66: shr r15, 0x20
    r15 = t31;

    // 0x14207ed6a: shr r15, cl
    r15 = t32;

    // 0x14207ed77: mov r9, qword ptr [rbp - 0x20]
    r9 = v4529;

    // 0x14207ed7f: xor r15, r10
    r15 = t33;

    // 0x14207ed82: imul r15, r8
    r15 = t34;

    // 0x14207ed8a: and r10b, dl
    r10 = t35;

    // 0x14207ed8d: xor r15, rax
    r15 = t36;

    // 0x14207eda0: sete r8b
    r8 = t37;

    // 0x14207eda4: movzx ecx, r10b
    rcx = t38;

    // 0x14207eda8: and r8d, ecx
    r8 = t39;

    // 0x14207edb5: xor rdi, rdx
    rdi = t40;

    // 0x14207edb8: imul rdi, rdx
    rdi = t41;

    // 0x14207edbc: mov rcx, rdi
    rcx = v4929;

    // 0x14207edbf: shr rcx, 0x3c
    rcx = t42;

    // 0x14207edc3: mov r11, rdi
    r11 = v4929;

    // 0x14207edc6: shr r11, 0x20
    r11 = t43;

    // 0x14207edca: shr r11, cl
    r11 = t44;

    // 0x14207edcd: xor r11, rdi
    r11 = t45;

    // 0x14207edd0: imul r11, rdx
    r11 = t46;

    // 0x14207edd4: xor r11, rax
    r11 = t47;

    // 0x14207edd7: sub r11, r12
    r11 = v4969;

    // 0x14207edda: mov rcx, r11
    rcx = v4976;

    // 0x14207eddd: sub rcx, r14
    rcx = t48;

    // 0x14207edea: add rax, rcx
    rax = t49;

    // 0x14207eded: imul rax, r8
    rax = t50;

    // 0x14207edf1: add rax, r14
    rax = t51;

    // 0x14207edf4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3568;

    // 0x14207ee0a: mov r15, rsi
    r15 = v4738;

    // 0x14207ee0d: sub r15, rax
    r15 = t52;

    // 0x14207ee36: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3359;

    // 0x14207ee44: mov rcx, rdi
    rcx = v5081;

    // 0x14207ee4b: mov r13, rdi
    r13 = v5081;

    // 0x14207ee63: sub r13, r12
    r13 = v5121;

    // 0x14207ee66: mov rcx, r13
    rcx = v5128;

    // 0x14207ee69: sub rcx, rax
    rcx = t53;

    // 0x14207ee6c: sub rcx, r15
    rcx = v5138;

    // 0x14207ee79: add rdx, rcx
    rdx = t54;

    // 0x14207ee86: xor rbx, rdi
    rbx = v5164;

    // 0x14207ee8d: mov rcx, rbx
    rcx = v5173;

    // 0x14207ee94: mov r9, rbx
    r9 = v5173;

    // 0x14207eea9: sub r9, r12
    r9 = v5213;

    // 0x14207eeac: mov rdi, r9
    rdi = v5220;

    // 0x14207eeaf: sub rdi, rax
    rdi = t55;

    // 0x14207eeb2: sub rdi, r15
    rdi = v5230;

    // 0x14207eeb5: add rax, qword ptr [rbp - 0x68]
    rax = t56;

    // 0x14207eeb9: add rax, r15
    rax = v5246;

    // 0x14207eec0: sub rdi, rdx
    rdi = v5238;

    // 0x14207eec3: add rax, rdx
    rax = v5254;

    // 0x14207eed0: add rcx, rax
    rcx = t57;

    // 0x14207eedd: add rdi, rax
    rdi = t58;

    // 0x14207eee5: add rcx, rdi
    rcx = v5284;

    // 0x14207eef6: add rdi, r11
    rdi = t59;

    // 0x14207eef9: imul rdi, r8
    rdi = t60;

    // 0x14207eefd: sub rsi, rdi
    rsi = t61;

    // 0x14207ef0a: add r11, rsi
    r11 = t62;

    // 0x14207ef0d: mov rsi, r8
    rsi = v4913;

    // 0x14207ef10: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3943;

    // 0x14207ef14: or rsi, rcx
    rsi = t63;

    // 0x14207ef21: imul rcx, rax
    rcx = v5368;

    // 0x14207ef25: mov rax, qword ptr [rbp - 0x50]
    rax = v2796;

    // 0x14207ef2e: mov r15, r10
    r15 = v5063;

    // 0x14207ef31: or r10, r14
    r10 = v5046;

    // 0x14207ef42: mov r12, rcx
    r12 = v5370;

    // 0x14207ef48: imul rbx, r8
    rbx = t64;

    // 0x14207ef4c: sub r12, rbx
    r12 = t65;

    // 0x14207ef62: or r14, r8
    r14 = v4913;

    // 0x14207ef6f: mov rax, qword ptr [rbp - 0x80]
    rax = v4775;

    // 0x14207ef73: imul r8, rax
    r8 = t66;

    // 0x14207ef77: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4792;

    // 0x14207ef7b: sub rax, rcx
    rax = v5462;

    // 0x14207ef7e: imul r14, rax
    r14 = t67;

    // 0x14207ef82: sub r8, rcx
    r8 = v5464;

    // 0x14207ef85: add rcx, r14
    rcx = v5478;

    // 0x14207ef88: sub r8, r14
    r8 = t68;

    // 0x14207ef8b: sub rax, r14
    rax = t69;

    // 0x14207ef92: add rcx, r8
    rcx = v5490;

    // 0x14207ef95: sub rax, r8
    rax = v5506;

    // 0x14207ef98: mov r8, qword ptr [rbp - 0x60]
    r8 = v4035;

    // 0x14207efa0: add rax, rcx
    rax = v5518;

    // 0x14207efa3: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x14207efa7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5306;

    // 0x14207efb2: mov rax, qword ptr [rbp - 0xb0]
    rax = v4274;

    // 0x14207efca: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2794;

    // 0x14207efd1: mov rcx, rdx
    rcx = v5589;

    // 0x14207efd8: add rcx, qword ptr [rbp - 0x20]
    rcx = v4529;

    // 0x14207efdc: imul rcx, rsi
    rcx = t70;

    // 0x14207eff5: sub rax, rcx
    rax = t71;

    // 0x14207effc: add rax, rcx
    rax = v5605;

    // 0x14207efff: add rsi, rax
    rsi = v5638;

    // 0x14207f002: neg rax
    rax = t72;

    // 0x14207f009: add rax, rsi
    rax = v5646;

    // 0x14207f013: mov rax, qword ptr [rbp - 0x30]
    rax = v4289;

    // 0x14207f01e: mov rax, qword ptr [rbp - 0x28]
    rax = v4304;

    // 0x14207f029: lea rax, [rdi + r11]
    rax = v5335;

    // 0x14207f02d: sub r13, rax
    r13 = t73;

    // 0x14207f03a: add rcx, r13
    rcx = t74;

    // 0x14207f03d: sub r9, rdi
    r9 = t75;

    // 0x14207f040: sub r9, r11
    r9 = v5731;

    // 0x14207f047: sub r9, rcx
    r9 = v5739;

    // 0x14207f054: add r9, rdx
    r9 = t76;

    // 0x14207f057: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3904;

    // 0x14207f05b: add rdx, rax
    rdx = t77;

    // 0x14207f05e: add rdx, rcx
    rdx = v5771;

    // 0x14207f06b: add rax, rdx
    rax = t78;

    // 0x14207f072: add rax, r9
    rax = v5789;

    // 0x14207f07c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5414;

    // 0x14207f080: sub rcx, r12
    rcx = v5820;

    // 0x14207f08d: add rax, rcx
    rax = t79;

    // 0x14207f094: sub rcx, rax
    rcx = v5822;

    // 0x14207f09b: add rbx, qword ptr [rbp - 0x38]
    rbx = t80;

    // 0x14207f09f: add rbx, r12
    rbx = v5856;

    // 0x14207f0a2: add rbx, rax
    rbx = v5864;

    // 0x14207f0a5: add rbx, rcx
    rbx = v5872;

    // 0x14207f0b2: add rax, rbx
    rax = t81;

    // 0x14207f0b5: add rax, qword ptr [rbp - 0x10]
    rax = t82;

    // 0x14207f0b9: mov r12, r14
    r12 = v5548;

    // 0x14207f0c3: pop rbp
    rbp = v2057;

    // 0x14045aef5: mov rsp, r12
    rsp = v5906;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5540;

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
    r9 = v5574;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5666;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5685;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v5698;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045af05: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t83;
    *(uint8_t*)0x7fff001fee4e = t84;
    *(uint8_t*)0x7fff001fee4d = t85;
    *(uint8_t*)0x7fff001fee4c = t86;
    *(uint8_t*)0x7fff001fee4b = t87;
    *(uint8_t*)0x7fff001fee4a = t88;
    *(uint8_t*)0x7fff001fee49 = t89;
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
    *(uint8_t*)0x7fff001fee77 = t90;
    *(uint8_t*)0x7fff001fee76 = t91;
    *(uint8_t*)0x7fff001fee75 = t92;
    *(uint8_t*)0x7fff001fee74 = t93;
    *(uint8_t*)0x7fff001fee73 = t94;
    *(uint8_t*)0x7fff001fee72 = t95;
    *(uint8_t*)0x7fff001fee71 = t96;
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
    *(uint8_t*)0x7fff001fee97 = t97;
    *(uint8_t*)0x7fff001fee96 = t98;
    *(uint8_t*)0x7fff001fee95 = t99;
    *(uint8_t*)0x7fff001fee94 = t100;
    *(uint8_t*)0x7fff001fee93 = t101;
    *(uint8_t*)0x7fff001fee92 = t102;
    *(uint8_t*)0x7fff001fee91 = t103;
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
    *(uint8_t*)0x7fff001feecf = t104;
    *(uint8_t*)0x7fff001feece = t105;
    *(uint8_t*)0x7fff001feecd = t106;
    *(uint8_t*)0x7fff001feecc = t107;
    *(uint8_t*)0x7fff001feecb = t108;
    *(uint8_t*)0x7fff001feeca = t109;
    *(uint8_t*)0x7fff001feec9 = t110;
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
    *(uint8_t*)0x7fff001fee27 = t111;
    *(uint8_t*)0x7fff001fee26 = t112;
    *(uint8_t*)0x7fff001fee25 = t113;
    *(uint8_t*)0x7fff001fee24 = t114;
    *(uint8_t*)0x7fff001fee23 = t115;
    *(uint8_t*)0x7fff001fee22 = t116;
    *(uint8_t*)0x7fff001fee21 = t117;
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
    *(uint8_t*)0x7fff001fef2f = t118;
    *(uint8_t*)0x7fff001fef2e = t119;
    *(uint8_t*)0x7fff001fef2d = t120;
    *(uint8_t*)0x7fff001fef2c = t121;
    *(uint8_t*)0x7fff001fef2b = t122;
    *(uint8_t*)0x7fff001fef2a = t123;
    *(uint8_t*)0x7fff001fef29 = t124;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t125;
    *(uint8_t*)0x7fff001fef3e = t126;
    *(uint8_t*)0x7fff001fef3d = t127;
    *(uint8_t*)0x7fff001fef3c = t128;
    *(uint8_t*)0x7fff001fef3b = t129;
    *(uint8_t*)0x7fff001fef3a = t130;
    *(uint8_t*)0x7fff001fef39 = t131;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t132;
    *(uint8_t*)0x7fff001fef46 = t133;
    *(uint8_t*)0x7fff001fef45 = t134;
    *(uint8_t*)0x7fff001fef44 = t135;
    *(uint8_t*)0x7fff001fef43 = t136;
    *(uint8_t*)0x7fff001fef42 = t137;
    *(uint8_t*)0x7fff001fef41 = t138;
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
    *(uint8_t*)0x7fff001fef67 = t139;
    *(uint8_t*)0x7fff001fef66 = t140;
    *(uint8_t*)0x7fff001fef65 = t141;
    *(uint8_t*)0x7fff001fef64 = t142;
    *(uint8_t*)0x7fff001fef63 = t143;
    *(uint8_t*)0x7fff001fef62 = t144;
    *(uint8_t*)0x7fff001fef61 = t145;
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
    *(uint8_t*)0x7fff001fef97 = t146;
    *(uint8_t*)0x7fff001fef96 = t147;
    *(uint8_t*)0x7fff001fef95 = t148;
    *(uint8_t*)0x7fff001fef94 = t149;
    *(uint8_t*)0x7fff001fef93 = t150;
    *(uint8_t*)0x7fff001fef92 = t151;
    *(uint8_t*)0x7fff001fef91 = t152;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t153;
    *(uint8_t*)0x7fff001fef9e = t154;
    *(uint8_t*)0x7fff001fef9d = t155;
    *(uint8_t*)0x7fff001fef9c = t156;
    *(uint8_t*)0x7fff001fef9b = t157;
    *(uint8_t*)0x7fff001fef9a = t158;
    *(uint8_t*)0x7fff001fef99 = t159;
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
    *(uint8_t*)0x7fff001fefb7 = t160;
    *(uint8_t*)0x7fff001fefb6 = t161;
    *(uint8_t*)0x7fff001fefb5 = t162;
    *(uint8_t*)0x7fff001fefb4 = t163;
    *(uint8_t*)0x7fff001fefb3 = t164;
    *(uint8_t*)0x7fff001fefb2 = t165;
    *(uint8_t*)0x7fff001fefb1 = t166;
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

    // 0x14042d84a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14283222c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14283223d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14207e686: push rbp
    *(uint8_t*)0x7fff001fee37 = t139;
    *(uint8_t*)0x7fff001fee36 = t140;
    *(uint8_t*)0x7fff001fee35 = t141;
    *(uint8_t*)0x7fff001fee34 = t142;
    *(uint8_t*)0x7fff001fee33 = t143;
    *(uint8_t*)0x7fff001fee32 = t144;
    *(uint8_t*)0x7fff001fee31 = t145;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14207e6c0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2809;

    // 0x14207e6c4: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x14207e6e2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc2cf0a8448a846ad;

    // 0x14207e6f5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc2cf0a8448a846ae;

    // 0x14207e6fb: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x14207e70b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x100efea9f25ff744;

    // 0x14207e712: mov dword ptr [rbp - 0x10], r8d
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x14207e720: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x100efea9f25ff743;

    // 0x14207e726: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14207e72e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2946;

    // 0x14207e73c: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2971;

    // 0x14207e861: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfe374283e751bc37;

    // 0x14207e878: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3340;

    // 0x14207e8e4: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v3359;

    // 0x14207e913: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x2c;
    *(uint8_t*)0x7fff001feda6 = 0x72;
    *(uint8_t*)0x7fff001feda5 = 0x53;
    *(uint8_t*)0x7fff001feda4 = 0xf8;
    *(uint8_t*)0x7fff001feda3 = 0x5b;
    *(uint8_t*)0x7fff001feda2 = 0x14;
    *(uint8_t*)0x7fff001feda1 = 0x33;
    *(uint64_t*)0x7fff001feda0 = v3519;

    // 0x14207e924: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xb2;
    *(uint8_t*)0x7fff001fed96 = 0x14;
    *(uint8_t*)0x7fff001fed95 = 0x15;
    *(uint8_t*)0x7fff001fed94 = 0x44;
    *(uint8_t*)0x7fff001fed93 = 0xae;
    *(uint8_t*)0x7fff001fed92 = 0x62;
    *(uint8_t*)0x7fff001fed91 = 0xef;
    *(uint64_t*)0x7fff001fed90 = v3444;

    // 0x14207e93b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xf5;
    *(uint8_t*)0x7fff001fedae = 0x87;
    *(uint8_t*)0x7fff001fedad = 0xd3;
    *(uint8_t*)0x7fff001fedac = 0xb6;
    *(uint8_t*)0x7fff001fedab = 0xbf;
    *(uint8_t*)0x7fff001fedaa = 0x35;
    *(uint8_t*)0x7fff001feda9 = 0xd7;
    *(uint64_t*)0x7fff001feda8 = v3568;

    // 0x14207e9ba: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xc8;
    *(uint8_t*)0x7fff001fed9e = 0xce;
    *(uint8_t*)0x7fff001fed9d = 0x8f;
    *(uint8_t*)0x7fff001fed9c = 0xd7;
    *(uint8_t*)0x7fff001fed9b = 0xce;
    *(uint8_t*)0x7fff001fed9a = 0x38;
    *(uint8_t*)0x7fff001fed99 = 0xd8;
    *(uint64_t*)0x7fff001fed98 = v3715;

    // 0x14207e9e3: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x14207ea37: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x3b;
    *(uint8_t*)0x7fff001fedc6 = 0x88;
    *(uint8_t*)0x7fff001fedc5 = 0x8b;
    *(uint8_t*)0x7fff001fedc4 = 0x33;
    *(uint8_t*)0x7fff001fedc3 = 0x7f;
    *(uint8_t*)0x7fff001fedc2 = 0x87;
    *(uint8_t*)0x7fff001fedc1 = 0x1a;
    *(uint64_t*)0x7fff001fedc0 = v3804;

    // 0x14207ea4f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x62;
    *(uint8_t*)0x7fff001fedce = 0x15;
    *(uint8_t*)0x7fff001fedcd = 0xea;
    *(uint8_t*)0x7fff001fedcc = 0x72;
    *(uint8_t*)0x7fff001fedcb = 0x88;
    *(uint8_t*)0x7fff001fedca = 0xcf;
    *(uint8_t*)0x7fff001fedc9 = 0x18;
    *(uint64_t*)0x7fff001fedc8 = v3904;

    // 0x14207ea53: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x6c;
    *(uint8_t*)0x7fff001fede6 = 0xb6;
    *(uint8_t*)0x7fff001fede5 = 0x6d;
    *(uint8_t*)0x7fff001fede4 = 0xfb;
    *(uint8_t*)0x7fff001fede3 = 0x53;
    *(uint8_t*)0x7fff001fede2 = 0xf0;
    *(uint8_t*)0x7fff001fede1 = 0x10;
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x14207eaa5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1827ef73c81b0d80;

    // 0x14207eab7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4035;

    // 0x14207eb80: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x14207ebae: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t167;
    *(uint8_t*)0x7fff001fed86 = t168;
    *(uint8_t*)0x7fff001fed85 = t169;
    *(uint8_t*)0x7fff001fed84 = t170;
    *(uint8_t*)0x7fff001fed83 = t171;
    *(uint8_t*)0x7fff001fed82 = t172;
    *(uint8_t*)0x7fff001fed81 = t173;
    *(uint64_t*)0x7fff001fed80 = v4274;

    // 0x14207ebbd: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t174;
    *(uint8_t*)0x7fff001fee06 = t175;
    *(uint8_t*)0x7fff001fee05 = t176;
    *(uint8_t*)0x7fff001fee04 = t177;
    *(uint8_t*)0x7fff001fee03 = t178;
    *(uint8_t*)0x7fff001fee02 = t179;
    *(uint8_t*)0x7fff001fee01 = t180;
    *(uint64_t*)0x7fff001fee00 = v4289;

    // 0x14207ebc9: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t181;
    *(uint8_t*)0x7fff001fee0e = t182;
    *(uint8_t*)0x7fff001fee0d = t183;
    *(uint8_t*)0x7fff001fee0c = t184;
    *(uint8_t*)0x7fff001fee0b = t185;
    *(uint8_t*)0x7fff001fee0a = t186;
    *(uint8_t*)0x7fff001fee09 = t187;
    *(uint64_t*)0x7fff001fee08 = v4304;

    // 0x14207ebda: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v3943;

    // 0x14207ebe9: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x7f;
    *(uint8_t*)0x7fff001fedfe = 0x1f;
    *(uint8_t*)0x7fff001fedfd = 0xd6;
    *(uint8_t*)0x7fff001fedfc = 0x7a;
    *(uint8_t*)0x7fff001fedfb = 0x99;
    *(uint8_t*)0x7fff001fedfa = 0xca;
    *(uint8_t*)0x7fff001fedf9 = 0x31;
    *(uint64_t*)0x7fff001fedf8 = v4338;

    // 0x14207ec39: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14207ec41: cmp rdi, r8
    *(bytes<0>*)<sym> = v4438;

    // 0x14207ec56: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x71;
    *(uint8_t*)0x7fff001fee16 = 0xa5;
    *(uint8_t*)0x7fff001fee15 = 0xee;
    *(uint8_t*)0x7fff001fee14 = 0x40;
    *(uint8_t*)0x7fff001fee13 = 0x23;
    *(uint8_t*)0x7fff001fee12 = 0xb8;
    *(uint8_t*)0x7fff001fee11 = 0x8;
    *(uint64_t*)0x7fff001fee10 = v4529;

    // 0x14207ed2b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t188;
    *(uint8_t*)0x7fff001fedb6 = t189;
    *(uint8_t*)0x7fff001fedb5 = t190;
    *(uint8_t*)0x7fff001fedb4 = t191;
    *(uint8_t*)0x7fff001fedb3 = t192;
    *(uint8_t*)0x7fff001fedb2 = t193;
    *(uint8_t*)0x7fff001fedb1 = t194;
    *(uint64_t*)0x7fff001fedb0 = v4775;

    // 0x14207ed41: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4792;

    // 0x14207ed7b: mov qword ptr [rcx + r11], r9
    *(uint8_t*)0x7fff001ff00f = 0x71;
    *(uint8_t*)0x7fff001ff00e = 0xa5;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x40;
    *(uint8_t*)0x7fff001ff00b = 0x23;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v4849;

    // 0x14207ed9d: cmp r15, rcx
    *(bytes<0>*)<sym> = t195;

    // 0x14207eda4: movzx ecx, r10b
    *(bytes<0>*)<sym> = t196;
    *(bytes<0>*)<sym> = t197;

    // 0x14207eda8: and r8d, ecx
    *(bytes<0>*)<sym> = t198;

    // 0x14207eee8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
    *(uint64_t*)0x7fff001fee20 = v5306;

    // 0x14207ef4f: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t206;
    *(uint8_t*)0x7fff001fedee = t207;
    *(uint8_t*)0x7fff001feded = t208;
    *(uint8_t*)0x7fff001fedec = t209;
    *(uint8_t*)0x7fff001fedeb = t210;
    *(uint8_t*)0x7fff001fedea = t211;
    *(uint8_t*)0x7fff001fede9 = t212;
    *(uint64_t*)0x7fff001fede8 = v5414;

    // 0x14207efab: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t213;
    *(uint8_t*)0x7fff001fee46 = t214;
    *(uint8_t*)0x7fff001fee45 = t215;
    *(uint8_t*)0x7fff001fee44 = t216;
    *(uint8_t*)0x7fff001fee43 = t217;
    *(uint8_t*)0x7fff001fee42 = t218;
    *(uint8_t*)0x7fff001fee41 = t219;
    *(uint64_t*)0x7fff001fee40 = v5550;

    // 0x14207efae: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t220;
    *(uint8_t*)0x7fff001fee4e = t221;
    *(uint8_t*)0x7fff001fee4d = t222;
    *(uint8_t*)0x7fff001fee4c = t223;
    *(uint8_t*)0x7fff001fee4b = t224;
    *(uint8_t*)0x7fff001fee4a = t225;
    *(uint8_t*)0x7fff001fee49 = t226;
    *(uint64_t*)0x7fff001fee48 = v5540;

    // 0x14207efb9: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t227;
    *(uint8_t*)0x7fff001fef2e = t228;
    *(uint8_t*)0x7fff001fef2d = t229;
    *(uint8_t*)0x7fff001fef2c = t230;
    *(uint8_t*)0x7fff001fef2b = t231;
    *(uint8_t*)0x7fff001fef2a = t232;
    *(uint8_t*)0x7fff001fef29 = t233;
    *(uint64_t*)0x7fff001fef28 = v5574;

    // 0x14207f00c: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t234;
    *(uint8_t*)0x7fff001fef36 = t235;
    *(uint8_t*)0x7fff001fef35 = t236;
    *(uint8_t*)0x7fff001fef34 = t237;
    *(uint8_t*)0x7fff001fef33 = t238;
    *(uint8_t*)0x7fff001fef32 = t239;
    *(uint8_t*)0x7fff001fef31 = t240;
    *(uint64_t*)0x7fff001fef30 = v5666;

    // 0x14207f017: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t241;
    *(uint8_t*)0x7fff001fef3e = t242;
    *(uint8_t*)0x7fff001fef3d = t243;
    *(uint8_t*)0x7fff001fef3c = t244;
    *(uint8_t*)0x7fff001fef3b = t245;
    *(uint8_t*)0x7fff001fef3a = t246;
    *(uint8_t*)0x7fff001fef39 = t247;
    *(uint64_t*)0x7fff001fef38 = v5685;

    // 0x14207f022: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t248;
    *(uint8_t*)0x7fff001fef9e = t249;
    *(uint8_t*)0x7fff001fef9d = t250;
    *(uint8_t*)0x7fff001fef9c = t251;
    *(uint8_t*)0x7fff001fef9b = t252;
    *(uint8_t*)0x7fff001fef9a = t253;
    *(uint8_t*)0x7fff001fef99 = t254;
    *(uint64_t*)0x7fff001fef98 = v5698;

    // 0x14207f075: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t255;
    *(uint8_t*)0x7fff001fefde = t256;
    *(uint8_t*)0x7fff001fefdd = t257;
    *(uint8_t*)0x7fff001fefdc = t258;
    *(uint8_t*)0x7fff001fefdb = t259;
    *(uint8_t*)0x7fff001fefda = t260;
    *(uint8_t*)0x7fff001fefd9 = t261;
    *(uint64_t*)0x7fff001fefd8 = v5801;

    // 0x14045aef8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xae;
    *(uint64_t*)0x7fff001fee38 = 0x14045aefd;

    // 0x14045af05: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x14045af09;

    // 0x71a5ee4023b8087a: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t262;
    *(uint8_t*)0x71a5ee4023b8087a = t262;

    // 0x71a5ee4023b8087c: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t263;
    *(uint8_t*)0x71a5ee4023b8087a = t263;

    // 0x71a5ee4023b8087e: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t264;
    *(uint8_t*)0x71a5ee4023b8087a = t264;

    // 0x71a5ee4023b80880: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t265;
    *(uint8_t*)0x71a5ee4023b8087a = t265;

    // 0x71a5ee4023b80882: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t266;
    *(uint8_t*)0x71a5ee4023b8087a = t266;

    // 0x71a5ee4023b80884: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t267;
    *(uint8_t*)0x71a5ee4023b8087a = t267;

    // 0x71a5ee4023b80886: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t268;
    *(uint8_t*)0x71a5ee4023b8087a = t268;

    // 0x71a5ee4023b80888: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t269;
    *(uint8_t*)0x71a5ee4023b8087a = t269;

    // 0x71a5ee4023b8088a: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t270;
    *(uint8_t*)0x71a5ee4023b8087a = t270;

    // 0x71a5ee4023b8088c: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t271;
    *(uint8_t*)0x71a5ee4023b8087a = t271;

    // 0x71a5ee4023b8088e: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t272;
    *(uint8_t*)0x71a5ee4023b8087a = t272;

    // 0x71a5ee4023b80890: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t273;
    *(uint8_t*)0x71a5ee4023b8087a = t273;

    // 0x71a5ee4023b80892: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t274;
    *(uint8_t*)0x71a5ee4023b8087a = t274;

    // 0x71a5ee4023b80894: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t275;
    *(uint8_t*)0x71a5ee4023b8087a = t275;

    // 0x71a5ee4023b80896: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t276;
    *(uint8_t*)0x71a5ee4023b8087a = t276;

    // 0x71a5ee4023b80898: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t277;
    *(uint8_t*)0x71a5ee4023b8087a = t277;

    // 0x71a5ee4023b8089a: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t278;
    *(uint8_t*)0x71a5ee4023b8087a = t278;

    // 0x71a5ee4023b8089c: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t279;
    *(uint8_t*)0x71a5ee4023b8087a = t279;

    // 0x71a5ee4023b8089e: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t280;
    *(uint8_t*)0x71a5ee4023b8087a = t280;

    // 0x71a5ee4023b808a0: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t281;
    *(uint8_t*)0x71a5ee4023b8087a = t281;

    // 0x71a5ee4023b808a2: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t282;
    *(uint8_t*)0x71a5ee4023b8087a = t282;

    // 0x71a5ee4023b808a4: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t283;
    *(uint8_t*)0x71a5ee4023b8087a = t283;

    // 0x71a5ee4023b808a6: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t284;
    *(uint8_t*)0x71a5ee4023b8087a = t284;

    // 0x71a5ee4023b808a8: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t285;
    *(uint8_t*)0x71a5ee4023b8087a = t285;

    // 0x71a5ee4023b808aa: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t286;
    *(uint8_t*)0x71a5ee4023b8087a = t286;

    // 0x71a5ee4023b808ac: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t287;
    *(uint8_t*)0x71a5ee4023b8087a = t287;

    // 0x71a5ee4023b808ae: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t288;
    *(uint8_t*)0x71a5ee4023b8087a = t288;

    // 0x71a5ee4023b808b0: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t289;
    *(uint8_t*)0x71a5ee4023b8087a = t289;

    // 0x71a5ee4023b808b2: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t290;
    *(uint8_t*)0x71a5ee4023b8087a = t290;

    // 0x71a5ee4023b808b4: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t291;
    *(uint8_t*)0x71a5ee4023b8087a = t291;

    // 0x71a5ee4023b808b6: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t292;
    *(uint8_t*)0x71a5ee4023b8087a = t292;

    // 0x71a5ee4023b808b8: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t293;
    *(uint8_t*)0x71a5ee4023b8087a = t293;

    // 0x71a5ee4023b808ba: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t294;
    *(uint8_t*)0x71a5ee4023b8087a = t294;

    // 0x71a5ee4023b808bc: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t295;
    *(uint8_t*)0x71a5ee4023b8087a = t295;

    // 0x71a5ee4023b808be: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t296;
    *(uint8_t*)0x71a5ee4023b8087a = t296;

    // 0x71a5ee4023b808c0: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t297;
    *(uint8_t*)0x71a5ee4023b8087a = t297;

    // 0x71a5ee4023b808c2: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t298;
    *(uint8_t*)0x71a5ee4023b8087a = t298;

    // 0x71a5ee4023b808c4: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t299;
    *(uint8_t*)0x71a5ee4023b8087a = t299;

    // 0x71a5ee4023b808c6: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t300;
    *(uint8_t*)0x71a5ee4023b8087a = t300;

    // 0x71a5ee4023b808c8: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t301;
    *(uint8_t*)0x71a5ee4023b8087a = t301;

    // 0x71a5ee4023b808ca: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t302;
    *(uint8_t*)0x71a5ee4023b8087a = t302;

    // 0x71a5ee4023b808cc: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t303;
    *(uint8_t*)0x71a5ee4023b8087a = t303;

    // 0x71a5ee4023b808ce: add byte ptr [rax], al
    *(uint8_t*)0x71a5ee4023b8087a = t304;
    *(uint8_t*)0x71a5ee4023b8087a = t304;
```

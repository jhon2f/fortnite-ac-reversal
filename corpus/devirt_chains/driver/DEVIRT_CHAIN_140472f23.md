# Devirtualized pseudocode — chain driver_140472f23

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140472f23` |
| seed | `0x5d06abb014533085` |
| insns_emulated | `4000` |
| expected_insns | `7774` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142bef13a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3512 |
| raw mem_writes | 2579 |
| stmts after lifting | 6091 |
| constant-only writes before fold | 5010 |
| constant-only writes after fold  | 5010 |
| byte-stores coalesced | 299 |
| stmts killed by DCE | 3551 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x36fb3ec
   rcx = 0x0
   rdx = 0x36fb300
   r12 = 0x9eca67d1e8bce53a
   r13 = 0xfe
   rsp = 0x7fff001fea10
   rip = 0x142bef13d
```

## CSE common sub-expressions

```
    t1 = (v3000 + v2981)
    t2 = (v2981 + v2055)
    t3 = zext<?>(v19035)
    t4 = zext<?>(v19038)
    t5 = zext<?>(v19046)
    t6 = zext<?>(v19049)
    t7 = (v19057 >> 0x1b)
    t8 = zext<?>(v19068)
    t9 = zext<?>(v19071)
   t10 = zext<?>(v19087)
   t11 = (v19088 << 0x1b)
   t12 = (v19050 | v19098)
   t13 = zext<?>(v19112)
   t14 = (v19059 >> 0x36)
   t15 = concat(extract<63:16>(v19120), (extract<15:0>(v19120) + zext<?>(v19129)))
   t16 = (v19225 & v19105)
   t17 = zext<?>(v19235)
   t18 = (v19236 << 0x36)
   t19 = (v19227 | v19238)
   t20 = (v18742 - v19245)
   t21 = (v19932 - v19934)
   t22 = (v19936 - v19862)
   t23 = (v20258 + v19934)
   t24 = (v21197 ^ v21193)
   t25 = (v21199 * v21193)
   t26 = (v21210 >> 0x3c)
   t27 = (v21219 >> 0x20)
   t28 = (v21221 >> (zext<64>(extract<7:0>(v21212)) & 0x3f))
   t29 = (v21195 ^ v21235)
   t30 = (v21237 * v21235)
   t31 = (v21248 >> 0x3c)
   t32 = (v21257 >> 0x20)
   t33 = (v21259 >> (zext<64>(extract<7:0>(v21250)) & 0x3f))
   t34 = (v21228 ^ v21206)
   t35 = (v21514 * v21521)
   t36 = (v21266 ^ v21244)
   t37 = (v21527 * v21235)
   t38 = (v21523 ^ v21534)
   t39 = concat(0x81d0ad9e3587b0, ((v21597 == 1) ? 0x1 : 0x0))
   t40 = (v21603 ^ v21599)
   t41 = (v21611 * v21599)
   t42 = (v21622 >> 0x3c)
   t43 = (v21631 >> 0x20)
   t44 = (v21633 >> (zext<64>(extract<7:0>(v21624)) & 0x3f))
   t45 = (v21640 ^ v21618)
   t46 = (v21647 * v21599)
   t47 = (v21654 ^ v21534)
   t48 = concat(0x2272ff39865cc7, ((v21673 == 1) ? 0x1 : 0x0))
   t49 = (v21677 ^ v21675)
   t50 = (v21685 * v21675)
   t51 = (v21696 >> 0x3c)
   t52 = (v21705 >> 0x20)
   t53 = (v21707 >> (zext<64>(extract<7:0>(v21698)) & 0x3f))
   t54 = (v21714 ^ v21692)
   t55 = (v21721 * v21675)
   t56 = (v21728 ^ v21534)
   t57 = concat(extract<63:8>(v21698), ((v21747 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v21755)
   t59 = concat(extract<63:8>(v21756), (((v21673 == 1) ? 0x1 : 0x0) & ((v21597 == 1) ? 0x1 : 0x0)))
   t60 = concat(extract<63:8>(v21756), ((((v21673 == 1) ? 0x1 : 0x0) & ((v21597 == 1) ? 0x1 : 0x0)) & ((v21747 == 1) ? 0x1 : 0x0)))
   t61 = zext<?>(v21773)
   t62 = (v21789 ^ v21787)
   t63 = (v21791 * v21787)
   t64 = (v21802 >> 0x3c)
   t65 = (v21811 >> 0x20)
   t66 = (v21813 >> (zext<64>(extract<7:0>(v21804)) & 0x3f))
   t67 = (v21820 ^ v21798)
   t68 = (v21907 * v21914)
   t69 = (v21916 ^ v21534)
   t70 = (v21935 - v21570)
   t71 = (v21951 + v21943)
   t72 = zext<?>(v21963)
   t73 = (v21953 * v21964)
   t74 = (v21971 + v21574)
   t75 = (v22086 - v22079)
   t76 = (v21964 | v21552)
   t77 = (v22127 | v22109)
   t78 = (v22088 * v22148)
   t79 = (v22166 + v22170)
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
  t164 = extract<63:56>(v3002)
  t165 = extract<55:48>(v3002)
  t166 = extract<47:40>(v3002)
  t167 = extract<39:32>(v3002)
  t168 = extract<31:24>(v3002)
  t169 = extract<23:16>(v3002)
  t170 = extract<15:8>(v3002)
  t171 = extract<63:56>(v3021)
  t172 = extract<55:48>(v3021)
  t173 = extract<47:40>(v3021)
  t174 = extract<39:32>(v3021)
  t175 = extract<31:24>(v3021)
  t176 = extract<23:16>(v3021)
  t177 = extract<15:8>(v3021)
  t178 = extract<63:56>(v3053)
  t179 = extract<55:48>(v3053)
  t180 = extract<47:40>(v3053)
  t181 = extract<39:32>(v3053)
  t182 = extract<31:24>(v3053)
  t183 = extract<23:16>(v3053)
  t184 = extract<15:8>(v3053)
  t185 = extract<63:56>(v3066)
  t186 = extract<55:48>(v3066)
  t187 = extract<47:40>(v3066)
  t188 = extract<39:32>(v3066)
  t189 = extract<31:24>(v3066)
  t190 = extract<23:16>(v3066)
  t191 = extract<15:8>(v3066)
  t192 = extract<63:56>(v3079)
  t193 = extract<55:48>(v3079)
  t194 = extract<47:40>(v3079)
  t195 = extract<39:32>(v3079)
  t196 = extract<31:24>(v3079)
  t197 = extract<23:16>(v3079)
  t198 = extract<15:8>(v3079)
  t199 = extract<63:56>(v3105)
  t200 = extract<55:48>(v3105)
  t201 = extract<47:40>(v3105)
  t202 = extract<39:32>(v3105)
  t203 = extract<31:24>(v3105)
  t204 = extract<23:16>(v3105)
  t205 = extract<15:8>(v3105)
  t206 = extract<63:56>(v3118)
  t207 = extract<55:48>(v3118)
  t208 = extract<47:40>(v3118)
  t209 = extract<39:32>(v3118)
  t210 = extract<31:24>(v3118)
  t211 = extract<23:16>(v3118)
  t212 = extract<15:8>(v3118)
  t213 = extract<63:56>(v3146)
  t214 = extract<55:48>(v3146)
  t215 = extract<47:40>(v3146)
  t216 = extract<39:32>(v3146)
  t217 = extract<31:24>(v3146)
  t218 = extract<23:16>(v3146)
  t219 = extract<15:8>(v3146)
  t220 = extract<31:0>(v19033)
  t221 = (v19035 & 0x7ffffff)
  t222 = extract<31:0>((0x418 + v19033))
  t223 = (v19046 & 0x7ffffff)
  t224 = extract<31:0>(v19061)
  t225 = (v19068 & 0x7ffffff)
  t226 = (v19049 - v19038)
  t227 = (extract<31:0>(v19061) + zext<?>(v19081))
  t228 = (v19087 & 0x7ffffff)
  t229 = (v19112 - v19071)
  t230 = (extract<15:0>(v19120) + zext<?>(v19129))
  t231 = zext<?>(v19234)
  t232 = extract<63:56>(v19245)
  t233 = extract<55:48>(v19245)
  t234 = extract<47:40>(v19245)
  t235 = extract<39:32>(v19245)
  t236 = extract<31:24>(v19245)
  t237 = extract<23:16>(v19245)
  t238 = extract<15:8>(v19245)
  t239 = extract<63:56>(v19285)
  t240 = extract<55:48>(v19285)
  t241 = extract<47:40>(v19285)
  t242 = extract<39:32>(v19285)
  t243 = extract<31:24>(v19285)
  t244 = extract<23:16>(v19285)
  t245 = extract<15:8>(v19285)
  t246 = extract<63:56>(v19862)
  t247 = extract<55:48>(v19862)
  t248 = extract<47:40>(v19862)
  t249 = extract<39:32>(v19862)
  t250 = extract<31:24>(v19862)
  t251 = extract<23:16>(v19862)
  t252 = extract<15:8>(v19862)
  t253 = (v21582 - v21589)
  t254 = ((v21597 == 1) ? 0x1 : 0x0)
  t255 = (v21658 - v21665)
  t256 = ((v21673 == 1) ? 0x1 : 0x0)
  t257 = (v21732 - v21739)
  t258 = ((v21747 == 1) ? 0x1 : 0x0)
  t259 = extract<31:0>(v21679)
  t260 = ((((v21673 == 1) ? 0x1 : 0x0) & ((v21597 == 1) ? 0x1 : 0x0)) & ((v21747 == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v21772)
  t262 = extract<63:56>(v21774)
  t263 = extract<55:48>(v21774)
  t264 = extract<47:40>(v21774)
  t265 = extract<39:32>(v21774)
  t266 = extract<31:24>(v21773)
  t267 = extract<23:16>(v21773)
  t268 = extract<15:8>(v21773)
  t269 = (v21773 & 0x1)
  t270 = extract<63:56>(v21964)
  t271 = extract<55:48>(v21964)
  t272 = extract<47:40>(v21964)
  t273 = extract<39:32>(v21964)
  t274 = extract<31:24>(v21963)
  t275 = extract<23:16>(v21963)
  t276 = extract<15:8>(v21963)
  t277 = extract<63:56>(v21986)
  t278 = extract<55:48>(v21986)
  t279 = extract<47:40>(v21986)
  t280 = extract<39:32>(v21986)
  t281 = extract<31:24>(v21986)
  t282 = extract<23:16>(v21986)
  t283 = extract<15:8>(v21986)
  t284 = extract<63:56>(v22148)
  t285 = extract<55:48>(v22148)
  t286 = extract<47:40>(v22148)
  t287 = extract<39:32>(v22148)
  t288 = extract<31:24>(v22148)
  t289 = extract<23:16>(v22148)
  t290 = extract<15:8>(v22148)
  t291 = extract<63:56>(v22189)
  t292 = extract<55:48>(v22189)
  t293 = extract<47:40>(v22189)
  t294 = extract<39:32>(v22189)
  t295 = extract<31:24>(v22189)
  t296 = extract<23:16>(v22189)
  t297 = extract<15:8>(v22189)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425c7586: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142beb635: mov rbp, rsp
    rbp = v2770;

    // 0x142beb638: sub rsp, 0x420
    rsp = 0x7fff001fea10;

    // 0x142beb64b: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142beb653: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142beb65b: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142beb6a9: mov r9, rdi
    r9 = v2868;

    // 0x142beb6ba: mov rdi, rsi
    rdi = v2807;

    // 0x142beb6c7: add rdx, r11
    rdx = v2882;

    // 0x142beb6e1: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x142beb6ec: imul rsi, r9
    rsi = v2919;

    // 0x142beb6fa: add rax, rcx
    rax = v2955;

    // 0x142beb711: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142beb716: add rdx, rcx
    rdx = t1;

    // 0x142beb720: add rcx, qword ptr [r12 + 0x100]
    rcx = t2;

    // 0x142beb73b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142beb747: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142beb753: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142beb762: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142beb771: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142beb780: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142beb7a6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142beb804: add rcx, r11
    rcx = v2882;

    // 0x142beb817: mov r10, rdx
    r10 = v3233;

    // 0x142beb847: mov r13, rax
    r13 = v3294;

    // 0x142beb84e: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x142beb865: imul r10, r9
    r10 = v3241;

    // 0x142beb8a4: mov rcx, r11
    rcx = v3272;

    // 0x142beb8cc: mov r13, r11
    r13 = v3447;

    // 0x142beb945: mov r10, rdx
    r10 = v3697;

    // 0x142beb99b: mov r13, qword ptr [rbp - 0x108]
    r13 = v2809;

    // 0x142beb9b4: mov r9, qword ptr [rbp - 0x28]
    r9 = v3394;

    // 0x142beb9fb: mov rax, rsi
    rax = v3605;

    // 0x142beba07: mov r10, qword ptr [rbp - 0x20]
    r10 = v3294;

    // 0x142beba9e: mov r8, rdx
    r8 = v4220;

    // 0x142bebaa1: xor r8, rsi
    r8 = v4227;

    // 0x142bebaa8: mov rcx, r8
    rcx = v4238;

    // 0x142bebaaf: mov rdi, r8
    rdi = v4238;

    // 0x142bebaca: mov r9, rdx
    r9 = v4220;

    // 0x142bebacd: xor r9, r8
    r9 = v4278;

    // 0x142bebad4: mov rcx, r9
    rcx = v4289;

    // 0x142bebadb: mov rsi, r9
    rsi = v4289;

    // 0x142bebaf9: mov r10, rdx
    r10 = v4220;

    // 0x142bebafc: xor r10, r9
    r10 = v4336;

    // 0x142bebb03: mov rcx, r10
    rcx = v4347;

    // 0x142bebb0a: mov r8, r10
    r8 = v4347;

    // 0x142bebb35: xor rdx, rdi
    rdx = v4403;

    // 0x142bebb3c: mov rcx, rdx
    rcx = v4412;

    // 0x142bebb43: mov r9, rdx
    r9 = v4412;

    // 0x142bebb79: mov r15, qword ptr [rbp - 0x250]
    r15 = v3144;

    // 0x142bebb83: mov r8, qword ptr [rbp - 0x40]
    r8 = v3429;

    // 0x142bebbcb: mov r10, rax
    r10 = v4608;

    // 0x142bebc03: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3811;

    // 0x142bebc34: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3394;

    // 0x142bebc4e: mov r9, rsi
    r9 = v4799;

    // 0x142bebc5b: mov r14, r8
    r14 = v4502;

    // 0x142bebcf9: mov rax, r15
    rax = v4498;

    // 0x142bebd00: mov rbx, r14
    rbx = v4859;

    // 0x142bebd2f: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4959;

    // 0x142bebd88: mov r13, qword ptr [rbp - 0x88]
    r13 = v4608;

    // 0x142bebe20: mov r10, rdx
    r10 = v5592;

    // 0x142bebe23: xor r10, r9
    r10 = v5599;

    // 0x142bebe2a: mov rcx, r10
    rcx = v5610;

    // 0x142bebe31: mov rdi, r10
    rdi = v5610;

    // 0x142bebe38: shr rdi, cl
    rdi = v5625;

    // 0x142bebe45: mov rbx, rdx
    rbx = v5592;

    // 0x142bebe48: xor rbx, r11
    rbx = v5639;

    // 0x142bebe4f: mov rcx, rbx
    rcx = v5650;

    // 0x142bebe56: mov r12, rbx
    r12 = v5650;

    // 0x142bebe88: mov r11, rdx
    r11 = v5592;

    // 0x142bebe8b: xor r11, r9
    r11 = v5717;

    // 0x142bebe92: mov rcx, r11
    rcx = v5728;

    // 0x142bebe99: mov rbx, r11
    rbx = v5728;

    // 0x142bebec7: xor rdx, r10
    rdx = v5791;

    // 0x142bebece: mov rcx, rdx
    rcx = v5800;

    // 0x142bebed5: mov r11, rdx
    r11 = v5800;

    // 0x142bebefb: mov rdi, r15
    rdi = v4498;

    // 0x142bebf01: mov r15, r14
    r15 = v4859;

    // 0x142bebf3c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4700;

    // 0x142bebf7e: mov r8, rax
    r8 = v6073;

    // 0x142bebf81: xor r8, rdi
    r8 = v6080;

    // 0x142bebf88: mov rcx, r8
    rcx = v6091;

    // 0x142bebf8f: mov rsi, r8
    rsi = v6091;

    // 0x142bebfaa: mov r9, rax
    r9 = v6073;

    // 0x142bebfad: xor r9, rdi
    r9 = v6131;

    // 0x142bebfb4: mov rcx, r9
    rcx = v6142;

    // 0x142bebfbb: mov r8, r9
    r8 = v6142;

    // 0x142bebfd9: mov r10, rax
    r10 = v6073;

    // 0x142bebfdc: xor r10, r9
    r10 = v6189;

    // 0x142bebfe3: mov rcx, r10
    rcx = v6200;

    // 0x142bebfea: mov rdi, r10
    rdi = v6200;

    // 0x142bec015: xor rax, r8
    rax = v6256;

    // 0x142bec01c: mov rcx, rax
    rcx = v6265;

    // 0x142bec023: mov r9, rax
    r9 = v6265;

    // 0x142bec066: mov r14, qword ptr [rbp - 0x90]
    r14 = v5185;

    // 0x142bec088: mov rax, qword ptr [rbp - 0x238]
    rax = v3605;

    // 0x142bec098: mov rsi, rax
    rsi = v6411;

    // 0x142bec0d5: mov r14, qword ptr [rbp - 0x160]
    r14 = v4959;

    // 0x142bec0fe: mov r14, qword ptr [rbp - 0x278]
    r14 = v3522;

    // 0x142bec15f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2809;

    // 0x142bec1c1: mov rax, r15
    rax = v5879;

    // 0x142bec1c8: mov r12, qword ptr [rbp - 0x250]
    r12 = v3144;

    // 0x142bec1cf: mov rcx, r12
    rcx = v6918;

    // 0x142bec1de: mov r8, qword ptr [rbp - 0x28]
    r8 = v3394;

    // 0x142bec1e2: mov rax, r8
    rax = v6946;

    // 0x142bec1f0: mov rcx, r15
    rcx = v5879;

    // 0x142bec1fc: mov r13, r12
    r13 = v6918;

    // 0x142bec21f: mov rdx, r8
    rdx = v6946;

    // 0x142bec22d: mov rdx, r8
    rdx = v6946;

    // 0x142bec246: mov r11, r12
    r11 = v6918;

    // 0x142bec262: mov rdx, r15
    rdx = v7075;

    // 0x142bec340: mov r10, rdi
    r10 = v7442;

    // 0x142bec343: xor r10, r8
    r10 = v7449;

    // 0x142bec34a: mov rcx, r10
    rcx = v7460;

    // 0x142bec351: mov r9, r10
    r9 = v7460;

    // 0x142bec368: mov r14, rdi
    r14 = v7442;

    // 0x142bec36b: xor r14, r11
    r14 = v7496;

    // 0x142bec372: mov rcx, r14
    rcx = v7507;

    // 0x142bec379: mov r10, r14
    r10 = v7507;

    // 0x142bec39b: mov r11, rdi
    r11 = v7442;

    // 0x142bec39e: xor r11, r8
    r11 = v7558;

    // 0x142bec3a5: mov rcx, r11
    rcx = v7569;

    // 0x142bec3ac: mov r14, r11
    r14 = v7569;

    // 0x142bec3e7: xor rdi, r10
    rdi = v7641;

    // 0x142bec3ee: mov rcx, rdi
    rcx = v7650;

    // 0x142bec3f5: mov r11, rdi
    r11 = v7650;

    // 0x142bec41b: mov r9, qword ptr [rbp - 0x88]
    r9 = v5872;

    // 0x142bec48e: mov rcx, r12
    rcx = v6918;

    // 0x142bec495: mov r13, qword ptr [rbp - 0x28]
    r13 = v3394;

    // 0x142bec499: mov rax, r13
    rax = v7905;

    // 0x142bec4a7: mov r14, qword ptr [rbp - 0x40]
    r14 = v3429;

    // 0x142bec4ab: mov rax, r14
    rax = v7927;

    // 0x142bec599: mov rbx, r14
    rbx = v7927;

    // 0x142bec5a0: mov rsi, r12
    rsi = v6918;

    // 0x142bec5ba: mov r11, rcx
    r11 = v8348;

    // 0x142bec5c4: mov rdx, r13
    rdx = v7905;

    // 0x142bec5db: mov rsi, r12
    rsi = v6918;

    // 0x142bec5e8: mov rdx, r13
    rdx = v7905;

    // 0x142bec5eb: mov r15, r13
    r15 = v7905;

    // 0x142bec5f9: mov r8, r14
    r8 = v7927;

    // 0x142bec5fc: mov rcx, r14
    rcx = v7927;

    // 0x142bec647: mov rax, r12
    rax = v6918;

    // 0x142bec659: mov r13, rcx
    r13 = v8447;

    // 0x142bec6c5: mov r10, qword ptr [rbp - 0x28]
    r10 = v3394;

    // 0x142bec6d3: mov r14, qword ptr [rbp - 0x140]
    r14 = v3131;

    // 0x142bec6e0: mov r9, qword ptr [rbp - 0x250]
    r9 = v3144;

    // 0x142bec703: mov rdx, r10
    rdx = v8778;

    // 0x142bec749: mov r8, qword ptr [rbp - 0x110]
    r8 = v8348;

    // 0x142bec7f2: mov r11, r9
    r11 = v9215;

    // 0x142bec7f5: xor r11, rax
    r11 = v9222;

    // 0x142bec7fc: mov rcx, r11
    rcx = v9233;

    // 0x142bec803: mov r13, r11
    r13 = v9233;

    // 0x142bec817: mov rdi, r9
    rdi = v9215;

    // 0x142bec81a: xor rdi, rax
    rdi = v9262;

    // 0x142bec821: mov rcx, rdi
    rcx = v9273;

    // 0x142bec828: mov r15, rdi
    r15 = v9273;

    // 0x142bec83c: mov r10, r9
    r10 = v9215;

    // 0x142bec83f: xor r10, rax
    r10 = v9302;

    // 0x142bec846: mov rcx, r10
    rcx = v9313;

    // 0x142bec84d: mov rdx, r10
    rdx = v9313;

    // 0x142bec861: xor r9, r12
    r9 = v9342;

    // 0x142bec868: mov rcx, r9
    rcx = v9351;

    // 0x142bec86f: mov r8, r9
    r8 = v9351;

    // 0x142bec879: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3429;

    // 0x142bec87d: mov rax, qword ptr [rbp - 0x28]
    rax = v3394;

    // 0x142bec886: mov rcx, qword ptr [rbp - 0x250]
    rcx = v3144;

    // 0x142bec94b: mov rsi, qword ptr [rbp - 0x220]
    rsi = v8753;

    // 0x142bec97d: mov rdi, rax
    rdi = v9691;

    // 0x142bec980: xor rdi, rcx
    rdi = v9698;

    // 0x142bec987: mov rcx, rdi
    rcx = v9709;

    // 0x142bec98e: mov r11, rdi
    r11 = v9709;

    // 0x142bec9a2: mov r15, rax
    r15 = v9691;

    // 0x142bec9a5: xor r15, rsi
    r15 = v9738;

    // 0x142bec9ac: mov rcx, r15
    rcx = v9749;

    // 0x142bec9b3: mov r14, r15
    r14 = v9749;

    // 0x142bec9c7: mov r9, rax
    r9 = v9691;

    // 0x142bec9ca: xor r9, rdx
    r9 = v9778;

    // 0x142bec9d1: mov rcx, r9
    rcx = v9789;

    // 0x142bec9d8: mov r13, r9
    r13 = v9789;

    // 0x142bec9ec: xor rax, r10
    rax = v9818;

    // 0x142bec9f3: mov rcx, rax
    rcx = v9827;

    // 0x142bec9fa: mov r12, rax
    r12 = v9827;

    // 0x142beca6c: mov rax, qword ptr [rbp - 0xc8]
    rax = v8718;

    // 0x142beca7a: mov rdx, rax
    rdx = v9984;

    // 0x142beca8d: mov rsi, qword ptr [rbp - 0x178]
    rsi = v7193;

    // 0x142becaab: mov rax, rsi
    rax = v10023;

    // 0x142becab7: mov rsi, rax
    rsi = v10059;

    // 0x142becadf: mov r13, qword ptr [rbp - 0x138]
    r13 = v8195;

    // 0x142becaec: mov r9, qword ptr [rbp - 0x268]
    r9 = v8529;

    // 0x142becb15: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8052;

    // 0x142becb57: mov rax, qword ptr [rbp - 0x88]
    rax = v5872;

    // 0x142becb69: mov r9, qword ptr [rbp - 0x108]
    r9 = v2809;

    // 0x142becbb9: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7877;

    // 0x142becbd2: mov rax, rdx
    rax = v10500;

    // 0x142becc8a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3394;

    // 0x142becc90: mov r15, qword ptr [rbp - 0x140]
    r15 = v3131;

    // 0x142becc9e: mov r11, rsi
    r11 = v10775;

    // 0x142beccab: mov r8, qword ptr [rbp - 0x248]
    r8 = v3172;

    // 0x142becccc: mov rdx, r11
    rdx = v10790;

    // 0x142becd20: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3409;

    // 0x142becd5d: mov r10, rsi
    r10 = v11074;

    // 0x142becd6d: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3862;

    // 0x142becdb0: mov r14, qword ptr [rbp - 0x100]
    r14 = v3556;

    // 0x142bece93: mov rbx, r10
    rbx = v11524;

    // 0x142bece96: xor rbx, rax
    rbx = v11531;

    // 0x142bece9d: mov rcx, rbx
    rcx = v11542;

    // 0x142becea4: mov r11, rbx
    r11 = v11542;

    // 0x142beceb8: mov r8, r10
    r8 = v11524;

    // 0x142becebb: xor r8, rax
    r8 = v11571;

    // 0x142becec2: mov rcx, r8
    rcx = v11582;

    // 0x142becec9: mov rdx, r8
    rdx = v11582;

    // 0x142beced3: mov rdi, r10
    rdi = v11524;

    // 0x142becee0: xor rdi, rax
    rdi = v11613;

    // 0x142becee7: mov rcx, rdi
    rcx = v11622;

    // 0x142beceee: mov rsi, rdi
    rsi = v11622;

    // 0x142becf02: xor r10, r13
    r10 = v11651;

    // 0x142becf09: mov rcx, r10
    rcx = v11660;

    // 0x142becf10: mov r9, r10
    r9 = v11660;

    // 0x142becfd5: mov rcx, qword ptr [rbp - 0x220]
    rcx = v11074;

    // 0x142becff0: mov r8, rax
    r8 = v11942;

    // 0x142becffe: mov rdi, rcx
    rdi = v11919;

    // 0x142bed034: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3409;

    // 0x142bed07a: mov rax, qword ptr [rbp - 0x100]
    rax = v11276;

    // 0x142bed0c1: mov r10, qword ptr [rbp - 0x140]
    r10 = v3131;

    // 0x142bed0ce: mov r11, qword ptr [rbp - 0x200]
    r11 = v4803;

    // 0x142bed0f2: mov r15, qword ptr [rbp - 0x118]
    r15 = v4841;

    // 0x142bed133: mov rdx, rsi
    rdx = v12429;

    // 0x142bed14f: mov r14, qword ptr [rbp - 0x240]
    r14 = v4997;

    // 0x142bed171: mov r8, rax
    r8 = v12521;

    // 0x142bed17a: mov rdi, r15
    rdi = v12358;

    // 0x142bed1b9: mov rbx, qword ptr [rbp - 0x150]
    rbx = v5239;

    // 0x142bed1d6: mov r10, r14
    r10 = v12476;

    // 0x142bed2bb: mov r11, r10
    r11 = v13020;

    // 0x142bed2be: xor r11, rax
    r11 = v13027;

    // 0x142bed2c5: mov rcx, r11
    rcx = v13038;

    // 0x142bed2cc: mov rsi, r11
    rsi = v13038;

    // 0x142bed2e0: mov r9, r10
    r9 = v13020;

    // 0x142bed2e3: xor r9, rax
    r9 = v13067;

    // 0x142bed2ea: mov rcx, r9
    rcx = v13078;

    // 0x142bed2f1: mov rdx, r9
    rdx = v13078;

    // 0x142bed305: mov r8, r10
    r8 = v13020;

    // 0x142bed308: xor r8, rax
    r8 = v13107;

    // 0x142bed30f: mov rcx, r8
    rcx = v13118;

    // 0x142bed316: mov rdi, r8
    rdi = v13118;

    // 0x142bed32d: xor r10, r14
    r10 = v13155;

    // 0x142bed334: mov rcx, r10
    rcx = v13164;

    // 0x142bed33b: mov r12, r10
    r12 = v13164;

    // 0x142bed350: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3394;

    // 0x142bed43d: mov rsi, rax
    rsi = v13509;

    // 0x142bed440: xor rsi, rcx
    rsi = v13516;

    // 0x142bed447: mov rcx, rsi
    rcx = v13527;

    // 0x142bed44e: mov rdi, rsi
    rdi = v13527;

    // 0x142bed462: mov r11, rax
    r11 = v13509;

    // 0x142bed465: xor r11, rdx
    r11 = v13556;

    // 0x142bed46c: mov rcx, r11
    rcx = v13567;

    // 0x142bed473: mov r8, r11
    r8 = v13567;

    // 0x142bed487: mov r14, rax
    r14 = v13509;

    // 0x142bed48a: xor r14, rbx
    r14 = v13596;

    // 0x142bed491: mov rcx, r14
    rcx = v13607;

    // 0x142bed498: mov r15, r14
    r15 = v13607;

    // 0x142bed4ac: xor rax, r12
    rax = v13636;

    // 0x142bed4b3: mov rcx, rax
    rcx = v13645;

    // 0x142bed4ba: mov r13, rax
    r13 = v13645;

    // 0x142bed528: mov rax, qword ptr [rbp - 0xf0]
    rax = v12599;

    // 0x142bed536: mov rsi, rax
    rsi = v13802;

    // 0x142bed54b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v11276;

    // 0x142bed567: mov rax, rcx
    rax = v13841;

    // 0x142bed570: mov r14, rax
    r14 = v13877;

    // 0x142bed598: mov rsi, qword ptr [rbp - 0x260]
    rsi = v12429;

    // 0x142bed5d1: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v11979;

    // 0x142bed600: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2809;

    // 0x142bed64c: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v11998;

    // 0x142bed65b: mov rdx, rdi
    rdx = v14025;

    // 0x142bed663: mov rax, rsi
    rax = v14251;

    // 0x142bed683: mov rdi, qword ptr [rbp - 0x288]
    rdi = v8018;

    // 0x142bed690: mov rax, qword ptr [rbp - 0x138]
    rax = v8195;

    // 0x142bed6a3: mov r8, rdi
    r8 = v14326;

    // 0x142bed6e1: mov r8, qword ptr [rbp - 0x220]
    r8 = v11074;

    // 0x142bed6f5: mov r12, qword ptr [rbp - 0x2a8]
    r12 = v11923;

    // 0x142bed74e: mov rsi, qword ptr [rbp - 0x248]
    rsi = v3172;

    // 0x142bed7f1: mov r8, qword ptr [rbp - 0x140]
    r8 = v3131;

    // 0x142bed7f8: mov rcx, r8
    rcx = v14832;

    // 0x142bed804: mov rsi, qword ptr [rbp - 0x2b0]
    rsi = v6950;

    // 0x142bed829: mov rdi, r8
    rdi = v14832;

    // 0x142bed82c: mov rax, r8
    rax = v14832;

    // 0x142bed83a: mov r9, qword ptr [rbp - 0x280]
    r9 = v7909;

    // 0x142bed848: mov r12, r9
    r12 = v14920;

    // 0x142bed86f: mov rsi, rax
    rsi = v14902;

    // 0x142bed876: mov r15, qword ptr [rbp - 0x130]
    r15 = v7057;

    // 0x142bed904: mov rbx, rdi
    rbx = v15213;

    // 0x142bed912: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v7037;

    // 0x142bed955: mov rcx, r15
    rcx = v15006;

    // 0x142beda1b: mov rdi, rdx
    rdi = v15627;

    // 0x142beda1e: xor rdi, rax
    rdi = v15634;

    // 0x142beda25: mov rcx, rdi
    rcx = v15645;

    // 0x142beda2c: mov rsi, rdi
    rsi = v15645;

    // 0x142beda40: mov r10, rdx
    r10 = v15627;

    // 0x142beda43: xor r10, rax
    r10 = v15674;

    // 0x142beda4a: mov rcx, r10
    rcx = v15685;

    // 0x142beda51: mov r11, r10
    r11 = v15685;

    // 0x142beda65: mov r15, rdx
    r15 = v15627;

    // 0x142beda68: xor r15, r13
    r15 = v15714;

    // 0x142beda6f: mov rcx, r15
    rcx = v15725;

    // 0x142beda76: mov r12, r15
    r12 = v15725;

    // 0x142beda8a: xor rdx, r14
    rdx = v15754;

    // 0x142beda91: mov rcx, rdx
    rcx = v15763;

    // 0x142beda98: mov r8, rdx
    r8 = v15763;

    // 0x142bedaa8: mov r9, qword ptr [rbp - 0x28]
    r9 = v13216;

    // 0x142bedb52: mov rax, qword ptr [rbp - 0x38]
    rax = v4700;

    // 0x142bedb56: mov r8, qword ptr [rbp - 0xb0]
    r8 = v15213;

    // 0x142bedb6a: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3131;

    // 0x142bedb71: mov rdx, rsi
    rdx = v16068;

    // 0x142bedb78: mov r12, qword ptr [rbp - 0x210]
    r12 = v8371;

    // 0x142bedbb8: mov rdx, rsi
    rdx = v16068;

    // 0x142bedbbb: mov rdi, rsi
    rdi = v16068;

    // 0x142bedbc8: mov r14, qword ptr [rbp - 0x228]
    r14 = v8427;

    // 0x142bedbe6: mov rcx, r9
    rcx = v16195;

    // 0x142bedbfb: mov r13, rcx
    r13 = v16270;

    // 0x142bedc14: mov rax, rdi
    rax = v16175;

    // 0x142bedc1b: mov rcx, qword ptr [rbp - 0x218]
    rcx = v8574;

    // 0x142bedc7e: mov rsi, rdi
    rsi = v16175;

    // 0x142bedc85: mov r13, qword ptr [rbp - 0x208]
    r13 = v8856;

    // 0x142bedc95: mov r9, rcx
    r9 = v16510;

    // 0x142bedd11: mov rdx, r13
    rdx = v16499;

    // 0x142bedd1b: mov rsi, rdx
    rsi = v16739;

    // 0x142bedd4a: mov rax, qword ptr [rbp - 0x28]
    rax = v13216;

    // 0x142bedd9f: mov r9, r8
    r9 = v16941;

    // 0x142bedda2: xor r9, rax
    r9 = v16948;

    // 0x142bedda9: mov rcx, r9
    rcx = v16959;

    // 0x142beddb0: mov r10, r9
    r10 = v16959;

    // 0x142beddc4: mov rdi, r8
    rdi = v16941;

    // 0x142beddc7: xor rdi, r12
    rdi = v16988;

    // 0x142beddce: mov rcx, rdi
    rcx = v16999;

    // 0x142beddd5: mov r15, rdi
    r15 = v16999;

    // 0x142bedde9: mov rsi, r8
    rsi = v16941;

    // 0x142beddec: xor rsi, r11
    rsi = v17028;

    // 0x142beddf3: mov rcx, rsi
    rcx = v17039;

    // 0x142beddfa: mov rax, rsi
    rax = v17039;

    // 0x142bede0e: xor r8, r13
    r8 = v17068;

    // 0x142bede15: mov rcx, r8
    rcx = v17077;

    // 0x142bede1c: mov rdx, r8
    rdx = v17077;

    // 0x142bede89: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16834;

    // 0x142bede96: mov rdx, rcx
    rdx = v17225;

    // 0x142beded6: mov rsi, rdi
    rsi = v17325;

    // 0x142beded9: xor rsi, r8
    rsi = v17332;

    // 0x142bedee0: mov rcx, rsi
    rcx = v17343;

    // 0x142bedee7: mov rdx, rsi
    rdx = v17343;

    // 0x142bedefb: mov r15, rdi
    r15 = v17325;

    // 0x142bedefe: xor r15, rbx
    r15 = v17372;

    // 0x142bedf05: mov rcx, r15
    rcx = v17383;

    // 0x142bedf0c: mov r9, r15
    r9 = v17383;

    // 0x142bedf20: mov r14, rdi
    r14 = v17325;

    // 0x142bedf23: xor r14, r11
    r14 = v17412;

    // 0x142bedf2a: mov rcx, r14
    rcx = v17423;

    // 0x142bedf31: mov r12, r14
    r12 = v17423;

    // 0x142bedf45: xor rdi, r13
    rdi = v17452;

    // 0x142bedf4c: mov rcx, rdi
    rcx = v17461;

    // 0x142bedf53: mov rax, rdi
    rax = v17461;

    // 0x142bedf5a: shr rax, cl
    rax = v17476;

    // 0x142bedfba: mov rax, qword ptr [rbp - 0x130]
    rax = v16436;

    // 0x142bedfc8: mov rsi, rax
    rsi = v17616;

    // 0x142bedfdc: mov rdi, qword ptr [rbp - 0x150]
    rdi = v15010;

    // 0x142bedfee: mov r9, qword ptr [rbp - 0x28]
    r9 = v16834;

    // 0x142bedff7: mov rax, rdi
    rax = v17655;

    // 0x142bee003: mov rdi, rax
    rdi = v17691;

    // 0x142bee036: mov r8, qword ptr [rbp - 0x258]
    r8 = v16270;

    // 0x142bee0bc: mov rax, qword ptr [rbp - 0x140]
    rax = v3131;

    // 0x142bee0d4: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2809;

    // 0x142bee120: mov rsi, qword ptr [rbp - 0x38]
    rsi = v16045;

    // 0x142bee146: mov rax, qword ptr [rbp - 0xc0]
    rax = v12165;

    // 0x142bee198: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v15213;

    // 0x142bee1e9: mov rcx, qword ptr [rbp - 0x248]
    rcx = v3172;

    // 0x142bee262: mov r14, qword ptr [rbp - 0x58]
    r14 = v3319;

    // 0x142bee266: mov r9, r14
    r9 = v18561;

    // 0x142bee269: xor r9, rsi
    r9 = v18559;

    // 0x142bee270: mov rcx, r9
    rcx = v18572;

    // 0x142bee277: mov rdx, r9
    rdx = v18572;

    // 0x142bee28b: mov r15, r14
    r15 = v18561;

    // 0x142bee28e: mov r12, r14
    r12 = v18561;

    // 0x142bee291: xor r15, r10
    r15 = v18601;

    // 0x142bee298: mov rcx, r15
    rcx = v18614;

    // 0x142bee29f: mov r14, r15
    r14 = v18614;

    // 0x142bee2e5: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3253;

    // 0x142bee2ec: lea rax, [r8 + r12]
    rax = v18738;

    // 0x142bee2fd: mov r10, rdx
    r10 = v18723;

    // 0x142bee317: mov rsi, r12
    rsi = v18605;

    // 0x142bee328: xor rsi, rdx
    rsi = v18771;

    // 0x142bee32f: mov rcx, rsi
    rcx = v18794;

    // 0x142bee336: mov rdi, rsi
    rdi = v18794;

    // 0x142bee365: mov rsi, r12
    rsi = v18605;

    // 0x142bee378: xor rsi, rdx
    rsi = v18862;

    // 0x142bee37f: mov rcx, rsi
    rcx = v18885;

    // 0x142bee386: mov rdi, rsi
    rdi = v18885;

    // 0x142bee398: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v3334;

    // 0x142bee3e5: sub rcx, r8
    rcx = v19003;

    // 0x142bee3e8: add r8, r13
    r8 = v18742;

    // 0x142bee3eb: imul rcx, qword ptr [rbp - 0x180]
    rcx = v19011;

    // 0x142bee3f9: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3079;

    // 0x142bee400: mov edx, edi
    rdx = t3;

    // 0x142bee402: and edx, r10d
    rdx = t4;

    // 0x142bee405: lea eax, [rdi + 0x418]
    rax = t5;

    // 0x142bee40b: and eax, r10d
    rax = t6;

    // 0x142bee40e: mov rsi, rdi
    rsi = v19033;

    // 0x142bee411: mov r9, rdi
    r9 = v19033;

    // 0x142bee414: shr rsi, 0x1b
    rsi = t7;

    // 0x142bee418: mov edi, esi
    rdi = t8;

    // 0x142bee41a: and edi, r10d
    rdi = t9;

    // 0x142bee41f: adc esi, 0
    rsi = t10;

    // 0x142bee422: mov edx, esi
    rdx = t10;

    // 0x142bee424: shl rsi, 0x1b
    rsi = t11;

    // 0x142bee428: or rax, rsi
    rax = t12;

    // 0x142bee42b: and edx, r10d
    rdx = t13;

    // 0x142bee42e: shr r9, 0x36
    r9 = t14;

    // 0x142bee438: adc r9w, 0
    r9 = t15;

    // 0x142bee447: mov rdi, r11
    rdi = v19135;

    // 0x142bee44a: xor rdi, rsi
    rdi = v19145;

    // 0x142bee451: mov rcx, rdi
    rcx = v19156;

    // 0x142bee458: mov rdx, rdi
    rdx = v19156;

    // 0x142bee46c: mov r10, r11
    r10 = v19135;

    // 0x142bee46f: xor r10, r8
    r10 = v19185;

    // 0x142bee476: mov rcx, r10
    rcx = v19196;

    // 0x142bee47d: mov r12, r10
    r12 = v19196;

    // 0x142bee491: and rcx, rax
    rcx = t16;

    // 0x142bee494: movzx eax, r9w
    rax = t17;

    // 0x142bee498: shl rax, 0x36
    rax = t18;

    // 0x142bee49c: or rcx, rax
    rcx = t19;

    // 0x142bee4b1: sub r13, rcx
    r13 = t20;

    // 0x142bee4da: mov rdi, rsi
    rdi = v19348;

    // 0x142bee4f5: mov rdx, r11
    rdx = v19135;

    // 0x142bee4f8: xor rdx, rax
    rdx = v19363;

    // 0x142bee4ff: mov rcx, rdx
    rcx = v19385;

    // 0x142bee506: mov rsi, rdx
    rsi = v19385;

    // 0x142bee540: mov rdx, r11
    rdx = v19135;

    // 0x142bee54e: xor rdx, rax
    rdx = v19469;

    // 0x142bee555: mov rcx, rdx
    rcx = v19486;

    // 0x142bee55c: mov rsi, rdx
    rsi = v19486;

    // 0x142bee5c2: mov rdx, r12
    rdx = v19615;

    // 0x142bee5c5: xor rdx, rcx
    rdx = v19617;

    // 0x142bee5cc: mov rcx, rdx
    rcx = v19628;

    // 0x142bee5d3: mov rsi, rdx
    rsi = v19628;

    // 0x142bee5e7: mov r8, r12
    r8 = v19615;

    // 0x142bee5ea: xor r8, r10
    r8 = v19657;

    // 0x142bee5f1: mov rcx, r8
    rcx = v19668;

    // 0x142bee5f8: mov rdi, r8
    rdi = v19668;

    // 0x142bee60c: mov r9, qword ptr [rbp - 0x108]
    r9 = v2809;

    // 0x142bee61d: mov r15, qword ptr [rbp - 0x48]
    r15 = v2805;

    // 0x142bee64a: or r14, r13
    r14 = v19602;

    // 0x142bee64d: imul rbx, r14
    rbx = v19730;

    // 0x142bee65a: mov r13, qword ptr [rbp - 0x180]
    r13 = v2870;

    // 0x142bee661: imul r11, r13
    r11 = v19769;

    // 0x142bee679: mov rax, r9
    rax = v19699;

    // 0x142bee686: mov rbx, rcx
    rbx = v19712;

    // 0x142bee699: mov r9, qword ptr [rbp - 0x20]
    r9 = v19285;

    // 0x142bee69d: imul r9, r14
    r9 = v19860;

    // 0x142bee6a5: imul r11, r14
    r11 = v19852;

    // 0x142bee6e5: mov r10, qword ptr [rbp - 0x50]
    r10 = v19245;

    // 0x142bee6e9: sub r15, r10
    r15 = t21;

    // 0x142bee6ec: sub r15, r9
    r15 = t22;

    // 0x142bee6ef: imul r15, r13
    r15 = v19944;

    // 0x142bee71f: mov rdx, r12
    rdx = v19615;

    // 0x142bee726: xor rdx, rax
    rdx = v19991;

    // 0x142bee72d: mov rcx, rdx
    rcx = v20017;

    // 0x142bee734: mov rsi, rdx
    rsi = v20017;

    // 0x142bee778: xor r12, rax
    r12 = v20113;

    // 0x142bee77f: mov rcx, r12
    rcx = v20122;

    // 0x142bee786: mov rsi, r12
    rsi = v20122;

    // 0x142bee7cb: mov r13, qword ptr [rbp - 0x58]
    r13 = v3319;

    // 0x142bee7cf: xor r13, rax
    r13 = v20218;

    // 0x142bee7d6: mov rcx, r13
    rcx = v20229;

    // 0x142bee7dd: mov rsi, r13
    rsi = v20229;

    // 0x142bee7e7: mov rax, qword ptr [rbp - 0x20]
    rax = v19862;

    // 0x142bee7eb: add rax, r10
    rax = t23;

    // 0x142bee7fc: mov r8, r9
    r8 = v20268;

    // 0x142bee806: xor r8, rcx
    r8 = v20270;

    // 0x142bee80d: mov rcx, r8
    rcx = v20292;

    // 0x142bee814: mov r10, r8
    r10 = v20292;

    // 0x142bee828: xor r9, rax
    r9 = v20321;

    // 0x142bee82f: mov rcx, r9
    rcx = v20330;

    // 0x142bee836: mov r12, r9
    r12 = v20330;

    // 0x142bee840: mov r15, rdx
    r15 = v20164;

    // 0x142bee846: imul r14, r15
    r14 = v19900;

    // 0x142bee84a: mov rdx, qword ptr [rbp - 0x210]
    rdx = v19822;

    // 0x142bee86e: mov rbx, qword ptr [rbp - 0x180]
    rbx = v2870;

    // 0x142bee879: add rdx, rcx
    rdx = v20416;

    // 0x142bee88d: mov rax, qword ptr [rbp - 0x108]
    rax = v2809;

    // 0x142bee8ab: mov rdx, rdi
    rdx = v20462;

    // 0x142bee8ae: mov r11, qword ptr [rbp - 0x338]
    r11 = v3092;

    // 0x142bee8d8: imul rdi, rbx
    rdi = v20502;

    // 0x142bee8fd: mov rdx, rdi
    rdx = v20562;

    // 0x142bee900: mov r14, rdi
    r14 = v20562;

    // 0x142bee913: mov rdx, r11
    rdx = v20482;

    // 0x142bee937: imul rdi, r15
    rdi = v20584;

    // 0x142bee96b: imul rdi, r15
    rdi = v20664;

    // 0x142bee972: mov r14, rsi
    r14 = v20251;

    // 0x142bee9ac: mov r8, r12
    r8 = v20746;

    // 0x142bee9af: imul r11, rbx
    r11 = v20637;

    // 0x142bee9ba: imul rdx, rbx
    rdx = v20694;

    // 0x142bee9c5: mov rdi, rbx
    rdi = v20424;

    // 0x142bee9f7: mov r15, qword ptr [rbp - 0x208]
    r15 = v20268;

    // 0x142bee9fe: mov rdx, r15
    rdx = v20817;

    // 0x142beea07: xor rdx, rax
    rdx = v20815;

    // 0x142beea0e: mov rcx, rdx
    rcx = v20834;

    // 0x142beea15: mov rsi, rdx
    rsi = v20834;

    // 0x142beea3b: mov r9, rcx
    r9 = v20898;

    // 0x142beea4f: mov rdx, r15
    rdx = v20817;

    // 0x142beea52: mov r11, r15
    r11 = v20817;

    // 0x142beea55: xor rdx, rax
    rdx = v20913;

    // 0x142beea5c: mov rcx, rdx
    rcx = v20926;

    // 0x142beea63: mov rsi, rdx
    rsi = v20926;

    // 0x142beea9e: xor r11, rcx
    r11 = v21008;

    // 0x142beeaa5: mov rcx, r11
    rcx = v21017;

    // 0x142beeaac: mov rbx, r11
    rbx = v21017;

    // 0x142beeac0: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v19135;

    // 0x142beeac7: xor r15, rcx
    r15 = v21046;

    // 0x142beeace: mov rcx, r15
    rcx = v21057;

    // 0x142beead5: mov r12, r15
    r12 = v21057;

    // 0x142beeadf: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2809;

    // 0x142beeb13: mov r9, qword ptr [rbp - 0x10]
    r9 = v19615;

    // 0x142beeb17: xor r9, rcx
    r9 = v21144;

    // 0x142beeb22: mov rcx, r9
    rcx = v21155;

    // 0x142beeb3a: mov rsi, qword ptr [rbp - 0x2b8]
    rsi = v3066;

    // 0x142beeb41: mov rdx, rsi
    rdx = v21195;

    // 0x142beeb44: xor rdx, rax
    rdx = t24;

    // 0x142beeb47: imul rdx, rax
    rdx = t25;

    // 0x142beeb4b: mov rcx, rdx
    rcx = v21206;

    // 0x142beeb4e: shr rcx, 0x3c
    rcx = t26;

    // 0x142beeb52: mov rax, rdx
    rax = v21206;

    // 0x142beeb55: shr rax, 0x20
    rax = t27;

    // 0x142beeb59: shr rax, cl
    rax = t28;

    // 0x142beeb66: xor rsi, r10
    rsi = t29;

    // 0x142beeb69: imul rsi, r10
    rsi = t30;

    // 0x142beeb6d: mov rcx, rsi
    rcx = v21244;

    // 0x142beeb70: shr rcx, 0x3c
    rcx = t31;

    // 0x142beeb74: mov rdi, rsi
    rdi = v21244;

    // 0x142beeb77: shr rdi, 0x20
    rdi = t32;

    // 0x142beeb7b: shr rdi, cl
    rdi = t33;

    // 0x142beebc5: mov r8, qword ptr [rbp - 0x50]
    r8 = v21109;

    // 0x142beebd4: sub rcx, r13
    rcx = v21295;

    // 0x142beebdb: add rcx, r13
    rcx = v20794;

    // 0x142beebde: sub r14, rcx
    r14 = v21334;

    // 0x142beebee: mov r8, qword ptr [rbp - 0xf8]
    r8 = v19740;

    // 0x142beec07: add rbx, rcx
    rbx = v21385;

    // 0x142beec27: mov r14, rbx
    r14 = v21435;

    // 0x142beec35: sub r9, rbx
    r9 = v21456;

    // 0x142beec38: sub r9, r14
    r9 = v21488;

    // 0x142beec48: xor rax, rdx
    rax = t34;

    // 0x142beec55: imul rax, rcx
    rax = t35;

    // 0x142beec59: xor rdi, rsi
    rdi = t36;

    // 0x142beec5c: imul rdi, r10
    rdi = t37;

    // 0x142beec60: mov rcx, qword ptr [rbp - 0x358]
    rcx = v2927;

    // 0x142beec67: lea r8, [rbx + rcx]
    r8 = v21538;

    // 0x142beec6b: add r8, r14
    r8 = v21540;

    // 0x142beec6e: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v20361;

    // 0x142beec82: imul r15, rcx
    r15 = v21506;

    // 0x142beec89: xor rax, rdi
    rax = t38;

    // 0x142beeca3: mov r10, qword ptr [rbp - 0x2b8]
    r10 = v3066;

    // 0x142beecaa: mov rdx, r10
    rdx = v21601;

    // 0x142beecad: sete r11b
    r11 = t39;

    // 0x142beecb5: xor rdx, rax
    rdx = t40;

    // 0x142beecb8: imul rdx, rax
    rdx = t41;

    // 0x142beecbc: mov rcx, rdx
    rcx = v21618;

    // 0x142beecbf: shr rcx, 0x3c
    rcx = t42;

    // 0x142beecc3: mov rsi, rdx
    rsi = v21618;

    // 0x142beecc6: shr rsi, 0x20
    rsi = t43;

    // 0x142beecca: shr rsi, cl
    rsi = t44;

    // 0x142beeccd: xor rsi, rdx
    rsi = t45;

    // 0x142beecd0: imul rsi, rax
    rsi = t46;

    // 0x142beecd4: xor rsi, rdi
    rsi = t47;

    // 0x142beecee: mov rdx, r10
    rdx = v21601;

    // 0x142beecf1: sete r12b
    r12 = t48;

    // 0x142beecf9: xor rdx, rax
    rdx = t49;

    // 0x142beecfc: imul rdx, rax
    rdx = t50;

    // 0x142beed00: mov rcx, rdx
    rcx = v21692;

    // 0x142beed03: shr rcx, 0x3c
    rcx = t51;

    // 0x142beed07: mov rsi, rdx
    rsi = v21692;

    // 0x142beed0a: shr rsi, 0x20
    rsi = t52;

    // 0x142beed0e: shr rsi, cl
    rsi = t53;

    // 0x142beed11: xor rsi, rdx
    rsi = t54;

    // 0x142beed14: imul rsi, rax
    rsi = t55;

    // 0x142beed18: xor rsi, rdi
    rsi = t56;

    // 0x142beed28: sete cl
    rcx = t57;

    // 0x142beed2e: mov eax, r12d
    rax = t58;

    // 0x142beed31: and al, r11b
    rax = t59;

    // 0x142beed34: and al, cl
    rax = t60;

    // 0x142beed36: movzx eax, al
    rax = t61;

    // 0x142beed4a: mov r11, r10
    r11 = v21601;

    // 0x142beed4d: xor r11, rax
    r11 = t62;

    // 0x142beed50: imul r11, rax
    r11 = t63;

    // 0x142beed54: mov rcx, r11
    rcx = v21798;

    // 0x142beed57: shr rcx, 0x3c
    rcx = t64;

    // 0x142beed5b: mov r10, r11
    r10 = v21798;

    // 0x142beed5e: shr r10, 0x20
    r10 = t65;

    // 0x142beed62: shr r10, cl
    r10 = t66;

    // 0x142beed6f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3319;

    // 0x142beed73: mov rsi, rdx
    rsi = v21829;

    // 0x142beed76: xor rsi, r9
    rsi = v21827;

    // 0x142beed7d: mov rcx, rsi
    rcx = v21840;

    // 0x142beed84: mov rax, rsi
    rax = v21840;

    // 0x142beed98: xor rdx, r12
    rdx = v21869;

    // 0x142beed9f: mov rcx, rdx
    rcx = v21878;

    // 0x142beeda6: mov r13, rdx
    r13 = v21878;

    // 0x142beedb0: xor r10, r11
    r10 = t67;

    // 0x142beedbd: imul r10, rcx
    r10 = t68;

    // 0x142beedc1: xor r10, rdi
    r10 = t69;

    // 0x142beedc4: sub r10, rbx
    r10 = v21920;

    // 0x142beedc7: sub r10, r14
    r10 = v21927;

    // 0x142beedca: sub r10, r15
    r10 = t70;

    // 0x142beedd7: add rdi, r10
    rdi = t71;

    // 0x142beedda: mov rcx, qword ptr [rbp - 0x148]
    rcx = v21774;

    // 0x142beede1: and ecx, dword ptr [rbp - 0x180]
    rcx = t72;

    // 0x142beede7: imul rdi, rcx
    rdi = t73;

    // 0x142beedf2: add rdi, r8
    rdi = t74;

    // 0x142beee1d: mov r9, rdx
    r9 = v22039;

    // 0x142beee3f: mov rax, qword ptr [rbp - 0x2c0]
    rax = v3002;

    // 0x142beee46: sub rax, rdx
    rax = t75;

    // 0x142beee50: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v19602;

    // 0x142beee65: or rcx, qword ptr [rbp - 0x1c8]
    rcx = t76;

    // 0x142beee6c: or rcx, rsi
    rcx = t77;

    // 0x142beee6f: or rcx, qword ptr [rbp - 0xf8]
    rcx = v22134;

    // 0x142beee76: or rcx, qword ptr [rbp - 0x50]
    rcx = v22141;

    // 0x142beee81: imul rax, rcx
    rax = t78;

    // 0x142beee8f: add rax, rdi
    rax = t79;

    // 0x142beeed2: mov r10, rax
    r10 = v22289;

    // 0x142beeee0: mov r8, rcx
    r8 = v22311;

    // 0x142beef0b: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v4133;

    // 0x142beef18: mov r8, rdx
    r8 = v22390;

    // 0x142beef72: mov rdx, r8
    rdx = v22512;

    // 0x142beef7c: mov rcx, rdx
    rcx = v22532;

    // 0x142beef83: mov rsi, rdx
    rsi = v22532;

    // 0x142beef97: mov r10, r8
    r10 = v22512;

    // 0x142beef9d: imul r10, rax
    r10 = 0xa44b6551cef06fba;

    // 0x142beefa1: mov rcx, r10
    rcx = v22572;

    // 0x142beefa8: mov r11, r10
    r11 = v22572;

    // 0x142beefbc: mov rbx, r8
    rbx = v22512;

    // 0x142beefc6: mov rcx, rbx
    rcx = v22612;

    // 0x142beefcd: mov r14, rbx
    r14 = v22612;

    // 0x142beefd7: movabs r15, 0xb2a9b9a8db99912b
    r15 = 0xb2a9b9a8db99912b;

    // 0x142beefe4: imul r8, r15
    r8 = 0x37e5c922e033c164;

    // 0x142beefe8: mov rcx, r8
    rcx = v22650;

    // 0x142beefef: mov r12, r8
    r12 = v22650;

    // 0x142bef00b: shr r9d, 0xf
    r9 = 0x0;

    // 0x142bef049: xor r11, rsi
    r11 = 0xaa32e19ca296bea5;

    // 0x142bef06a: xor r14, rsi
    r14 = 0xc17e4698c30a7869;

    // 0x142bef084: xor r12, rsi
    r12 = 0x9eca67d1e8bce53a;

    // 0x142bef097: not r13b
    r13 = 0xfe;

    // 0x142bef0bc: mov rax, qword ptr [rbp - 0x40]
    rax = v22039;

    // 0x142bef0c6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3811;

    // 0x142bef0e8: sub bl, al
    rbx = 0x2276d75427ac9ff5;

    // 0x142bef0f0: mov rax, qword ptr [rbp - 0x58]
    rax = v22217;

    // 0x142bef10f: add dil, byte ptr [rbp - 0x20]
    rdi = 0x7;

    // 0x142bef11a: seta cl
    rcx = 0x0;

    // 0x142bef11d: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v5501;

    // 0x142bef126: mov rax, qword ptr [rbp - 0x38]
    rax = v22311;

    // 0x142bef12a: add eax, edx
    rax = 0x36fb3ec;

    // 0x142bef12c: mov rsi, rdx
    rsi = v23083;

    // 0x142bef13a: seta dl
    rdx = 0x36fb300;

    // 0x140472f2b: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x2f;
    *(uint64_t*)0x7fff001fee38 = 0x140472f30;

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
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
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

    // 0x140472f3a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425c7597: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xf3;
    *(uint8_t*)0x7fff001fee46 = 0xd2;
    *(uint8_t*)0x7fff001fee45 = 0xc3;
    *(uint8_t*)0x7fff001fee44 = 0x49;
    *(uint8_t*)0x7fff001fee43 = 0x2b;
    *(uint8_t*)0x7fff001fee42 = 0x31;
    *(uint8_t*)0x7fff001fee41 = 0x79;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425c75a8: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xef;
    *(uint8_t*)0x7fff001fefde = 0xb9;
    *(uint8_t*)0x7fff001fefdd = 0x37;
    *(uint8_t*)0x7fff001fefdc = 0x1e;
    *(uint8_t*)0x7fff001fefdb = 0x1c;
    *(uint8_t*)0x7fff001fefda = 0xee;
    *(uint8_t*)0x7fff001fefd9 = 0xa6;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142beb634: push rbp
    *(uint8_t*)0x7fff001fee37 = t136;
    *(uint8_t*)0x7fff001fee36 = t137;
    *(uint8_t*)0x7fff001fee35 = t138;
    *(uint8_t*)0x7fff001fee34 = t139;
    *(uint8_t*)0x7fff001fee33 = t140;
    *(uint8_t*)0x7fff001fee32 = t141;
    *(uint8_t*)0x7fff001fee31 = t142;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142beb644: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v2792;

    // 0x142beb688: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x40b536ec1b72185;

    // 0x142beb68b: setb byte ptr [rbp - 0x76]
    *(uint8_t*)0x7fff001fedba = 0x0;

    // 0x142beb69b: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x40b536ec1b72186;

    // 0x142beb69e: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xef;
    *(uint8_t*)0x7fff001fed2e = 0xb9;
    *(uint8_t*)0x7fff001fed2d = 0x37;
    *(uint8_t*)0x7fff001fed2c = 0x1e;
    *(uint8_t*)0x7fff001fed2b = 0x1c;
    *(uint8_t*)0x7fff001fed2a = 0xee;
    *(uint8_t*)0x7fff001fed29 = 0xa6;
    *(uint64_t*)0x7fff001fed28 = v2809;

    // 0x142beb6ca: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0xff;
    *(uint8_t*)0x7fff001fecc6 = 0xff;
    *(uint8_t*)0x7fff001fecc5 = 0xff;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0xff;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xfb;
    *(uint64_t*)0x7fff001fecc0 = v2882;

    // 0x142beb6e5: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0xf3;
    *(uint8_t*)0x7fff001feade = 0xd2;
    *(uint8_t*)0x7fff001feadd = 0xc3;
    *(uint8_t*)0x7fff001feadc = 0x49;
    *(uint8_t*)0x7fff001feadb = 0x2b;
    *(uint8_t*)0x7fff001feada = 0x31;
    *(uint8_t*)0x7fff001fead9 = 0x79;
    *(uint64_t*)0x7fff001fead8 = v2927;

    // 0x142beb6f0: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v2870;

    // 0x142beb70d: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x142beb719: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = t164;
    *(uint8_t*)0x7fff001feb76 = t165;
    *(uint8_t*)0x7fff001feb75 = t166;
    *(uint8_t*)0x7fff001feb74 = t167;
    *(uint8_t*)0x7fff001feb73 = t168;
    *(uint8_t*)0x7fff001feb72 = t169;
    *(uint8_t*)0x7fff001feb71 = t170;
    *(uint64_t*)0x7fff001feb70 = v3002;

    // 0x142beb728: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fea37 = t171;
    *(uint8_t*)0x7fff001fea36 = t172;
    *(uint8_t*)0x7fff001fea35 = t173;
    *(uint8_t*)0x7fff001fea34 = t174;
    *(uint8_t*)0x7fff001fea33 = t175;
    *(uint8_t*)0x7fff001fea32 = t176;
    *(uint8_t*)0x7fff001fea31 = t177;
    *(uint64_t*)0x7fff001fea30 = v3021;

    // 0x142beb734: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v3040;

    // 0x142beb740: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = t178;
    *(uint8_t*)0x7fff001feb66 = t179;
    *(uint8_t*)0x7fff001feb65 = t180;
    *(uint8_t*)0x7fff001feb64 = t181;
    *(uint8_t*)0x7fff001feb63 = t182;
    *(uint8_t*)0x7fff001feb62 = t183;
    *(uint8_t*)0x7fff001feb61 = t184;
    *(uint64_t*)0x7fff001feb60 = v3053;

    // 0x142beb74c: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = t185;
    *(uint8_t*)0x7fff001feb7e = t186;
    *(uint8_t*)0x7fff001feb7d = t187;
    *(uint8_t*)0x7fff001feb7c = t188;
    *(uint8_t*)0x7fff001feb7b = t189;
    *(uint8_t*)0x7fff001feb7a = t190;
    *(uint8_t*)0x7fff001feb79 = t191;
    *(uint64_t*)0x7fff001feb78 = v3066;

    // 0x142beb75b: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t192;
    *(uint8_t*)0x7fff001fecce = t193;
    *(uint8_t*)0x7fff001feccd = t194;
    *(uint8_t*)0x7fff001feccc = t195;
    *(uint8_t*)0x7fff001feccb = t196;
    *(uint8_t*)0x7fff001fecca = t197;
    *(uint8_t*)0x7fff001fecc9 = t198;
    *(uint64_t*)0x7fff001fecc8 = v3079;

    // 0x142beb76a: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x1;
    *(uint8_t*)0x7fff001feafb = 0x40;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x3d;
    *(uint64_t*)0x7fff001feaf8 = v3092;

    // 0x142beb779: mov qword ptr [rbp - 0x3f8], rcx
    *(uint8_t*)0x7fff001fea3f = t199;
    *(uint8_t*)0x7fff001fea3e = t200;
    *(uint8_t*)0x7fff001fea3d = t201;
    *(uint8_t*)0x7fff001fea3c = t202;
    *(uint8_t*)0x7fff001fea3b = t203;
    *(uint8_t*)0x7fff001fea3a = t204;
    *(uint8_t*)0x7fff001fea39 = t205;
    *(uint64_t*)0x7fff001fea38 = v3105;

    // 0x142beb788: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = t206;
    *(uint8_t*)0x7fff001fea2e = t207;
    *(uint8_t*)0x7fff001fea2d = t208;
    *(uint8_t*)0x7fff001fea2c = t209;
    *(uint8_t*)0x7fff001fea2b = t210;
    *(uint8_t*)0x7fff001fea2a = t211;
    *(uint8_t*)0x7fff001fea29 = t212;
    *(uint64_t*)0x7fff001fea28 = v3118;

    // 0x142beb797: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3131;

    // 0x142beb7ae: mov qword ptr [rbp - 0x410], rcx
    *(uint8_t*)0x7fff001fea27 = t213;
    *(uint8_t*)0x7fff001fea26 = t214;
    *(uint8_t*)0x7fff001fea25 = t215;
    *(uint8_t*)0x7fff001fea24 = t216;
    *(uint8_t*)0x7fff001fea23 = t217;
    *(uint8_t*)0x7fff001fea22 = t218;
    *(uint8_t*)0x7fff001fea21 = t219;
    *(uint64_t*)0x7fff001fea20 = v3146;

    // 0x142beb7bd: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v3159;

    // 0x142beb7cc: mov qword ptr [rbp - 0x248], rbx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3172;

    // 0x142beb7fd: mov qword ptr [rbp - 0x348], rdi
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v2878;

    // 0x142beb82a: mov qword ptr [rbp - 0x1c0], rcx
    *(uint64_t*)0x7fff001fec70 = v3253;

    // 0x142beb842: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x142beb84a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3294;

    // 0x142beb861: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3319;

    // 0x142beb869: mov qword ptr [rbp - 0x1c8], r10
    *(uint64_t*)0x7fff001fec68 = v3334;

    // 0x142beb879: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x142beb896: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3394;

    // 0x142beb89d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3409;

    // 0x142beb8b8: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beb8c6: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beb8e5: mov qword ptr [rbp - 0x278], r13
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3522;

    // 0x142beb8f9: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v3556;

    // 0x142beb902: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3429;

    // 0x142beb914: cmp r9b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beb91e: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beb92f: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beb93a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beb948: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3697;

    // 0x142beb966: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142beb971: mov qword ptr [rbp - 0x250], r15
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3144;

    // 0x142beb994: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3811;

    // 0x142beb9bc: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v3862;

    // 0x142beb9d3: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beb9e3: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beb9ed: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beb9fe: mov qword ptr [rbp - 0x238], rsi
    *(uint64_t*)0x7fff001febf8 = v3605;

    // 0x142beba1a: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beba29: cmp dil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x142beba36: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beba44: test r9b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beba55: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x142beba5b: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4133;

    // 0x142beba66: mov dword ptr [rbp - 0x1f8], edx
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x142beba7b: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x142bebba4: mov qword ptr [rbp - 0x3f0], r12
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x7f;
    *(uint8_t*)0x7fff001fea44 = 0xff;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x1f;
    *(uint8_t*)0x7fff001fea41 = 0xee;
    *(uint64_t*)0x7fff001fea40 = v2673;

    // 0x142bebbce: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4608;

    // 0x142bebbf7: mov byte ptr [rbp - 7], dl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x142bebbff: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4700;

    // 0x142bebc27: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142bebc3d: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v4803;

    // 0x142bebc54: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4841;

    // 0x142bebc75: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bebc80: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bebc9c: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4959;

    // 0x142bebcb4: mov qword ptr [rbp - 0x240], rcx
    *(uint64_t*)0x7fff001febf0 = v4997;

    // 0x142bebcce: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bebcd8: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bebce6: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bebcf1: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bebd22: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v5185;

    // 0x142bebd48: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v5239;

    // 0x142bebd5d: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bebd6c: cmp r13b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bebd76: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bebd9e: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bebdaf: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x142bebdbc: cmp r12b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bebdc8: test r11b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bebdd6: cmp dil, r12b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x142bebddc: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v5501;

    // 0x142bebdeb: mov dword ptr [rbp - 0x18c], ebx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x142bebe00: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x142bebf04: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v5872;

    // 0x142bebf29: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5892;

    // 0x142bebf43: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x1ceea73e;

    // 0x142bec077: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6366;

    // 0x142bec09b: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v6411;

    // 0x142bec0aa: mov byte ptr [rbp - 0x73], r13b
    *(uint8_t*)0x7fff001fedbd = 0x0;

    // 0x142bec13f: cmp al, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x142bec14a: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x142bec159: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x142bec16a: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0xc1;

    // 0x142bec1e9: mov qword ptr [rbp - 0x2b0], rax
    *(uint64_t*)0x7fff001feb80 = v6950;

    // 0x142bec226: mov qword ptr [rbp - 0x1d0], rdx
    *(uint64_t*)0x7fff001fec60 = v7037;

    // 0x142bec234: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v7057;

    // 0x142bec254: cmp cl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec25b: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v7122;

    // 0x142bec271: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec27c: test r9b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec296: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec29c: mov byte ptr [rbp - 0x75], dil
    *(uint8_t*)0x7fff001fedbb = 0x0;

    // 0x142bec2bb: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142bec2c9: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec2cf: mov byte ptr [rbp - 0x74], r11b
    *(uint8_t*)0x7fff001fedbc = 0x0;

    // 0x142bec2db: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v7193;

    // 0x142bec2e5: test r11b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec2f6: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x142bec2fc: mov dword ptr [rbp - 0x310], ecx
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint8_t*)0x7fff001feb20 = 0x0;
    *(uint32_t*)0x7fff001feb20 = 0x0;

    // 0x142bec31d: mov dword ptr [rbp - 0x314], ecx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint32_t*)0x7fff001feb1c = 0x0;

    // 0x142bec446: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v7722;

    // 0x142bec468: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142bec470: mov dword ptr [rbp - 0x11c], r15d
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x142bec487: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7877;

    // 0x142bec4a0: mov qword ptr [rbp - 0x280], rax
    *(uint64_t*)0x7fff001febb0 = v7909;

    // 0x142bec4c5: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec4d2: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec4f1: mov qword ptr [rbp - 0x288], r10
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint64_t*)0x7fff001feba8 = v8018;

    // 0x142bec4ff: mov byte ptr [rbp - 0x29], r9b
    *(uint8_t*)0x7fff001fee07 = 0x0;

    // 0x142bec50e: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8052;

    // 0x142bec515: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec51f: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec52d: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec537: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec54e: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v8167;

    // 0x142bec55b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8195;

    // 0x142bec583: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v8232;

    // 0x142bec5aa: mov dword ptr [rbp - 0x158], edi
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x142bec5bd: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v8348;

    // 0x142bec5cb: mov qword ptr [rbp - 0x210], rdx
    *(uint64_t*)0x7fff001fec20 = v8371;

    // 0x142bec5f2: mov qword ptr [rbp - 0x228], rdx
    *(uint64_t*)0x7fff001fec08 = v8427;

    // 0x142bec60a: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec616: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec631: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v8529;

    // 0x142bec652: mov qword ptr [rbp - 0x218], r15
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v8574;

    // 0x142bec666: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec670: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec67e: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec68b: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec6a6: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v8718;

    // 0x142bec6ba: mov qword ptr [rbp - 0x220], rdx
    *(uint64_t*)0x7fff001fec10 = v8753;

    // 0x142bec70a: mov qword ptr [rbp - 0x208], rdx
    *(uint64_t*)0x7fff001fec28 = v8856;

    // 0x142bec721: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec731: cmp r13b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec73b: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec755: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec759: mov byte ptr [rbp - 0x72], al
    *(uint8_t*)0x7fff001fedbe = 0x0;

    // 0x142bec774: cmp cl, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x142bec780: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec783: mov byte ptr [rbp - 0x71], dl
    *(uint8_t*)0x7fff001fedbf = 0x0;

    // 0x142bec790: test r12b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bec7a1: cmp cl, dl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x142bec7a7: mov dword ptr [rbp - 0x308], eax
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x0;
    *(uint32_t*)0x7fff001feb28 = 0x0;

    // 0x142bec7b1: mov dword ptr [rbp - 0x304], edx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint32_t*)0x7fff001feb2c = 0x0;

    // 0x142bec7ba: mov dword ptr [rbp - 0x30c], ecx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint32_t*)0x7fff001feb24 = 0x0;

    // 0x142bec925: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9400;

    // 0x142beca7d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9984;

    // 0x142becaba: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10059;

    // 0x142becb47: cmp al, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142becb51: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x142becb62: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10322;

    // 0x142becc3f: mov qword ptr [rbp - 0x3e8], r10
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v10653;

    // 0x142beccd3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10873;

    // 0x142becce1: mov dword ptr [rbp - 0x258], esi
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x142becce9: mov dword ptr [rbp - 0x198], ebx
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x142beccfa: mov dword ptr [rbp - 0x148], esi
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x142becd2b: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142becd3d: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142becd60: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v11074;

    // 0x142becdae: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142becdbb: mov qword ptr [rbp - 0x260], rdx
    *(uint64_t*)0x7fff001febd0 = v11201;

    // 0x142becdd0: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142becddb: test bl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142becdf3: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142becdfc: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v11276;

    // 0x142bece12: cmp dil, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142bece1d: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bece2b: test r8b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bece3c: cmp bl, cl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x142bece41: mov qword ptr [rbp - 0x3e0], rdx
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v11431;

    // 0x142bece4b: mov dword ptr [rbp - 0x2fc], esi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint32_t*)0x7fff001feb34 = 0x0;

    // 0x142bece55: mov dword ptr [rbp - 0x300], ecx
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint8_t*)0x7fff001feb30 = 0x0;
    *(uint32_t*)0x7fff001feb30 = 0x0;

    // 0x142becfbc: mov dword ptr [rbp - 0xdc], r15d
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x142becfe0: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v11923;

    // 0x142bed004: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v11979;

    // 0x142bed00e: mov qword ptr [rbp - 0x1e8], r8
    *(uint64_t*)0x7fff001fec48 = v11998;

    // 0x142bed023: cmp byte ptr [rbp - 0xf0], r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed03b: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed048: cmp byte ptr [rbp - 0xf8], r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed05f: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed06b: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v12123;

    // 0x142bed087: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12165;

    // 0x142bed0ae: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v12202;

    // 0x142bed10d: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed118: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed136: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v12429;

    // 0x142bed15c: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed166: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed174: cmp r12b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed183: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed19e: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v12599;

    // 0x142bed1e5: cmp r11b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed1f5: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed1ff: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed219: cmp r8b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed22c: cmp r8b, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x142bed240: cmp r14b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed248: test r10b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed256: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed260: mov dword ptr [rbp - 0x2f4], edx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint32_t*)0x7fff001feb3c = 0x0;

    // 0x142bed26b: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed27c: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v12948;

    // 0x142bed295: mov dword ptr [rbp - 0x2f8], ecx
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint8_t*)0x7fff001feb38 = 0x0;
    *(uint32_t*)0x7fff001feb38 = 0x0;

    // 0x142bed35b: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v13216;

    // 0x142bed3ed: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13234;

    // 0x142bed40e: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142bed539: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v13802;

    // 0x142bed573: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13877;

    // 0x142bed5df: cmp sil, byte ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = 0x1;

    // 0x142bed5ec: cmp bl, al
    *(bytes<0>*)<sym> = 0x3c;

    // 0x142bed5fa: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x142bed60b: mov byte ptr [rbp - 0x13], bl
    *(uint8_t*)0x7fff001fee1d = 0xc1;

    // 0x142bed73f: mov dword ptr [rbp - 0x1a0], r9d
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x142bed773: cmp word ptr [rbp - 0x64], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed78c: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed7ce: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x142bed7e0: mov dword ptr [rbp - 0x1e8], edx
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x142bed7ea: mov qword ptr [rbp - 0x1b0], rsi
    *(uint64_t*)0x7fff001fec80 = v14814;

    // 0x142bed80e: mov dword ptr [rbp - 0x288], eax
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x142bed81c: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v14872;

    // 0x142bed84b: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed857: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed883: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed88d: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed8a9: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed8b6: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed8c4: mov qword ptr [rbp - 0x198], rdi
    *(uint64_t*)0x7fff001fec98 = v15113;

    // 0x142bed8d2: mov dword ptr [rbp - 0x200], r14d
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x142bed8ed: mov qword ptr [rbp - 0x240], r8
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v15176;

    // 0x142bed907: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v15213;

    // 0x142bed93f: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed94e: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed95b: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed96a: mov qword ptr [rbp - 0x150], r13
    *(uint64_t*)0x7fff001fece0 = v15010;

    // 0x142bed97b: mov byte ptr [rbp - 0x6e], r9b
    *(uint8_t*)0x7fff001fedc2 = 0x0;

    // 0x142bed987: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed998: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142bed9a5: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed9ab: mov byte ptr [rbp - 0x6d], r8b
    *(uint8_t*)0x7fff001fedc3 = 0x0;

    // 0x142bed9b9: test r8b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bed9ca: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x3c;

    // 0x142bed9d0: mov dword ptr [rbp - 0x2e4], edx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint32_t*)0x7fff001feb4c = 0x0;

    // 0x142bed9da: mov qword ptr [rbp - 0x280], r8
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v15543;

    // 0x142bed9e4: mov dword ptr [rbp - 0x2e8], esi
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x142bedb2f: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v15808;

    // 0x142bedb4f: mov byte ptr [rbp - 0x64], dl
    *(uint8_t*)0x7fff001fedcc = 0x0;

    // 0x142bedb64: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v16045;

    // 0x142bedba4: mov dword ptr [rbp - 0x184], ecx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x142bedbd6: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedbe1: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedbfe: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v16270;

    // 0x142bedc28: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedc32: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedc40: cmp r15b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedc4b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedc63: mov qword ptr [rbp - 0x130], r14
    *(uint64_t*)0x7fff001fed00 = v16436;

    // 0x142bedca0: cmp r12b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedcb3: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedcbd: test al, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedcd0: mov dword ptr [rbp - 0x2d8], r9d
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x0;
    *(uint32_t*)0x7fff001feb58 = 0x0;

    // 0x142bedcdb: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedcde: mov byte ptr [rbp - 0x6b], r10b
    *(uint8_t*)0x7fff001fedc5 = 0x0;

    // 0x142bedcf3: mov byte ptr [rbp - 0x6c], r8b
    *(uint8_t*)0x7fff001fedc4 = 0x0;

    // 0x142bedcf7: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedd03: test r11b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedd1e: cmp r10b, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x142bedd2f: cmp dl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedd35: test cl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bedd52: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16834;

    // 0x142bedd62: mov dword ptr [rbp - 0x2dc], eax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint32_t*)0x7fff001feb54 = 0x0;

    // 0x142bedd79: mov dword ptr [rbp - 0x2e0], eax
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x0;
    *(uint32_t*)0x7fff001feb50 = 0x0;

    // 0x142bedfcb: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17616;

    // 0x142bee006: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v17691;

    // 0x142bee096: cmp sil, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x142bee0a8: cmp r11b, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bee0b0: test al, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x142bee0cd: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v17974;

    // 0x142bee203: cmp word ptr [rbp - 0x148], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bee21e: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bee22e: cmp word ptr [rbp - 0x1e8], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bee24e: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bee30a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc2224cc8d04fd2ff;

    // 0x142bee31e: mov byte ptr [rbp - 0x6f], r14b
    *(uint8_t*)0x7fff001fedc1 = 0x1;

    // 0x142bee325: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142bee34a: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v18759;

    // 0x142bee358: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd94032ad0ff8c5db;

    // 0x142bee36c: mov byte ptr [rbp - 0x70], r15b
    *(uint8_t*)0x7fff001fedc0 = 0x1;

    // 0x142bee374: mov byte ptr [rbp - 5], r9b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x142bee39f: mov dword ptr [r9 + rax], r11d
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint8_t*)0x7fff001feb00 = 0x0;
    *(uint32_t*)0x7fff001feb00 = 0x0;

    // 0x142bee3b7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x189d7fb6762b8a64;

    // 0x142bee3c2: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x142bee3cb: mov byte ptr [rbp - 0x11], bl
    *(uint8_t*)0x7fff001fee1f = 0x1;

    // 0x142bee3d0: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v18979;

    // 0x142bee400: mov edx, edi
    *(bytes<0>*)<sym> = t220;

    // 0x142bee402: and edx, r10d
    *(bytes<0>*)<sym> = t221;

    // 0x142bee405: lea eax, [rdi + 0x418]
    *(bytes<0>*)<sym> = t222;

    // 0x142bee40b: and eax, r10d
    *(bytes<0>*)<sym> = t223;

    // 0x142bee418: mov edi, esi
    *(bytes<0>*)<sym> = t224;

    // 0x142bee41a: and edi, r10d
    *(bytes<0>*)<sym> = t225;

    // 0x142bee41d: cmp eax, edx
    *(bytes<0>*)<sym> = t226;

    // 0x142bee41f: adc esi, 0
    *(bytes<0>*)<sym> = t227;

    // 0x142bee42b: and edx, r10d
    *(bytes<0>*)<sym> = t228;

    // 0x142bee432: cmp edx, edi
    *(bytes<0>*)<sym> = t229;

    // 0x142bee494: movzx eax, r9w
    *(bytes<0>*)<sym> = t230;
    *(bytes<0>*)<sym> = t231;

    // 0x142bee49f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t232;
    *(uint8_t*)0x7fff001fede6 = t233;
    *(uint8_t*)0x7fff001fede5 = t234;
    *(uint8_t*)0x7fff001fede4 = t235;
    *(uint8_t*)0x7fff001fede3 = t236;
    *(uint8_t*)0x7fff001fede2 = t237;
    *(uint8_t*)0x7fff001fede1 = t238;
    *(uint64_t*)0x7fff001fede0 = v19245;

    // 0x142bee4b4: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t239;
    *(uint8_t*)0x7fff001fee16 = t240;
    *(uint8_t*)0x7fff001fee15 = t241;
    *(uint8_t*)0x7fff001fee14 = t242;
    *(uint8_t*)0x7fff001fee13 = t243;
    *(uint8_t*)0x7fff001fee12 = t244;
    *(uint8_t*)0x7fff001fee11 = t245;
    *(uint64_t*)0x7fff001fee10 = v19285;

    // 0x142bee4c9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bee4cf: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v19335;

    // 0x142bee4dd: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v19348;

    // 0x142bee4ee: mov qword ptr [rbp - 0x1a0], r11
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v19135;

    // 0x142bee51a: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v19281;

    // 0x142bee52a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bee530: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x142bee547: mov byte ptr [rbp - 0x184], r8b
    *(uint8_t*)0x7fff001fecac = 0x1;

    // 0x142bee588: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bee58e: mov dword ptr [rbp - 0x1e0], ecx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x142bee597: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x142bee5a9: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v19602;

    // 0x142bee643: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v19740;

    // 0x142bee668: mov qword ptr [rbp - 0x3d0], rax
    *(uint8_t*)0x7fff001fea67 = 0x65;
    *(uint8_t*)0x7fff001fea66 = 0xdd;
    *(uint8_t*)0x7fff001fea65 = 0x86;
    *(uint8_t*)0x7fff001fea64 = 0x21;
    *(uint8_t*)0x7fff001fea63 = 0x28;
    *(uint8_t*)0x7fff001fea62 = 0xa8;
    *(uint8_t*)0x7fff001fea61 = 0x84;
    *(uint64_t*)0x7fff001fea60 = v19799;

    // 0x142bee67f: mov qword ptr [rbp - 0x210], r11
    *(uint64_t*)0x7fff001fec20 = v19822;

    // 0x142bee6a1: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t246;
    *(uint8_t*)0x7fff001fee16 = t247;
    *(uint8_t*)0x7fff001fee15 = t248;
    *(uint8_t*)0x7fff001fee14 = t249;
    *(uint8_t*)0x7fff001fee13 = t250;
    *(uint8_t*)0x7fff001fee12 = t251;
    *(uint8_t*)0x7fff001fee11 = t252;
    *(uint64_t*)0x7fff001fee10 = v19862;

    // 0x142bee702: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bee70b: mov dword ptr [rbp - 0x2ec], edx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x1;
    *(uint32_t*)0x7fff001feb44 = 0x1;

    // 0x142bee71b: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v19615;

    // 0x142bee722: setne byte ptr [rbp - 0x12]
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x142bee748: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x62;
    *(uint8_t*)0x7fff001fedb6 = 0x68;
    *(uint8_t*)0x7fff001fedb5 = 0x21;
    *(uint8_t*)0x7fff001fedb4 = 0x12;
    *(uint8_t*)0x7fff001fedb3 = 0x1c;
    *(uint8_t*)0x7fff001fedb2 = 0xe8;
    *(uint8_t*)0x7fff001fedb1 = 0xf4;
    *(uint64_t*)0x7fff001fedb0 = v19928;

    // 0x142bee75b: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v20084;

    // 0x142bee768: mov dword ptr [rbp - 0x2f0], ecx
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x1;
    *(uint32_t*)0x7fff001feb40 = 0x1;

    // 0x142bee7af: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v20187;

    // 0x142bee7ba: mov qword ptr [rbp - 0x3a8], rdi
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v20205;

    // 0x142bee7ff: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v20268;

    // 0x142bee87c: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x26;
    *(uint8_t*)0x7fff001fec26 = 0xfa;
    *(uint8_t*)0x7fff001fec25 = 0x39;
    *(uint8_t*)0x7fff001fec24 = 0xa1;
    *(uint8_t*)0x7fff001fec23 = 0x14;
    *(uint8_t*)0x7fff001fec22 = 0x48;
    *(uint8_t*)0x7fff001fec21 = 0x4b;
    *(uint64_t*)0x7fff001fec20 = v20430;

    // 0x142bee8a4: mov qword ptr [rbp - 0x3c8], rdi
    *(uint8_t*)0x7fff001fea6f = 0x4c;
    *(uint8_t*)0x7fff001fea6e = 0x3b;
    *(uint8_t*)0x7fff001fea6d = 0xc4;
    *(uint8_t*)0x7fff001fea6c = 0xe1;
    *(uint8_t*)0x7fff001fea6b = 0xd;
    *(uint8_t*)0x7fff001fea6a = 0xe1;
    *(uint8_t*)0x7fff001fea69 = 0x4c;
    *(uint64_t*)0x7fff001fea68 = v20462;

    // 0x142bee8df: mov qword ptr [rbp - 0x398], rdx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v20532;

    // 0x142bee930: mov qword ptr [rbp - 0x1c8], r15
    *(uint64_t*)0x7fff001fec68 = v20361;

    // 0x142bee9b3: mov qword ptr [rbp - 0x390], r11
    *(uint8_t*)0x7fff001feaa7 = 0xff;
    *(uint8_t*)0x7fff001feaa6 = 0xff;
    *(uint8_t*)0x7fff001feaa5 = 0xff;
    *(uint8_t*)0x7fff001feaa4 = 0xff;
    *(uint8_t*)0x7fff001feaa3 = 0xff;
    *(uint8_t*)0x7fff001feaa2 = 0xff;
    *(uint8_t*)0x7fff001feaa1 = 0xff;
    *(uint64_t*)0x7fff001feaa0 = v20752;

    // 0x142bee9be: mov qword ptr [rbp - 0x3a0], rdx
    *(uint8_t*)0x7fff001fea97 = 0xff;
    *(uint8_t*)0x7fff001fea96 = 0xff;
    *(uint8_t*)0x7fff001fea95 = 0xff;
    *(uint8_t*)0x7fff001fea94 = 0xff;
    *(uint8_t*)0x7fff001fea93 = 0xff;
    *(uint8_t*)0x7fff001fea92 = 0xff;
    *(uint8_t*)0x7fff001fea91 = 0xff;
    *(uint64_t*)0x7fff001fea90 = v20767;

    // 0x142bee9ea: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe969cd856b0c347a;

    // 0x142beea04: mov byte ptr [rbp - 0x6a], bl
    *(uint8_t*)0x7fff001fedc6 = 0x0;

    // 0x142beea35: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x4b9ada15772e4b20;

    // 0x142beea3e: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v20898;

    // 0x142beea88: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc062c762e2b019a3;

    // 0x142beea8e: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x142beeaf7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v21109;

    // 0x142beeb02: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v21131;

    // 0x142beeb1e: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x9e;
    *(uint8_t*)0x7fff001fee26 = 0x5c;
    *(uint8_t*)0x7fff001fee25 = 0xc0;
    *(uint8_t*)0x7fff001fee24 = 0xa1;
    *(uint64_t*)0x7fff001fee20 = v21155;

    // 0x142beeb9f: mov qword ptr [rbp - 0x3c0], rcx
    *(uint8_t*)0x7fff001fea77 = 0xb0;
    *(uint8_t*)0x7fff001fea76 = 0x90;
    *(uint8_t*)0x7fff001fea75 = 0xec;
    *(uint8_t*)0x7fff001fea74 = 0x3b;
    *(uint8_t*)0x7fff001fea73 = 0x4b;
    *(uint8_t*)0x7fff001fea72 = 0xd8;
    *(uint8_t*)0x7fff001fea71 = 0xde;
    *(uint64_t*)0x7fff001fea70 = v21295;

    // 0x142beebbe: mov qword ptr [rbp - 0x3b0], r14
    *(uint8_t*)0x7fff001fea87 = 0x97;
    *(uint8_t*)0x7fff001fea86 = 0x51;
    *(uint8_t*)0x7fff001fea85 = 0x6a;
    *(uint8_t*)0x7fff001fea84 = 0x5e;
    *(uint8_t*)0x7fff001fea83 = 0xd8;
    *(uint8_t*)0x7fff001fea82 = 0x6c;
    *(uint8_t*)0x7fff001fea81 = 0x29;
    *(uint64_t*)0x7fff001fea80 = v21334;

    // 0x142beebd0: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21355;

    // 0x142beebfc: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v21413;

    // 0x142beec20: mov qword ptr [rbp - 0x3b8], r9
    *(uint8_t*)0x7fff001fea7f = 0x7e;
    *(uint8_t*)0x7fff001fea7e = 0xb9;
    *(uint8_t*)0x7fff001fea7d = 0xcb;
    *(uint8_t*)0x7fff001fea7c = 0x70;
    *(uint8_t*)0x7fff001fea7b = 0x91;
    *(uint8_t*)0x7fff001fea7a = 0x42;
    *(uint8_t*)0x7fff001fea79 = 0x46;
    *(uint64_t*)0x7fff001fea78 = v21456;

    // 0x142beec7b: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v21552;

    // 0x142beec96: cmp rax, rcx
    *(bytes<0>*)<sym> = t253;

    // 0x142beecb1: mov byte ptr [rbp - 0x69], r11b
    *(uint8_t*)0x7fff001fedc7 = t254;
    *(uint8_t*)0x7fff001fedc7 = t254;

    // 0x142beece1: cmp rsi, rax
    *(bytes<0>*)<sym> = t255;

    // 0x142beecf5: mov byte ptr [rbp - 0x68], r12b
    *(uint8_t*)0x7fff001fedc8 = t256;
    *(uint8_t*)0x7fff001fedc8 = t256;

    // 0x142beed25: cmp rsi, rax
    *(bytes<0>*)<sym> = t257;

    // 0x142beed2b: mov byte ptr [rbp - 0x67], cl
    *(uint8_t*)0x7fff001fedc9 = t258;
    *(uint8_t*)0x7fff001fedc9 = t258;

    // 0x142beed2e: mov eax, r12d
    *(bytes<0>*)<sym> = t259;

    // 0x142beed36: movzx eax, al
    *(bytes<0>*)<sym> = t260;
    *(bytes<0>*)<sym> = t261;

    // 0x142beed39: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t262;
    *(uint8_t*)0x7fff001fecee = t263;
    *(uint8_t*)0x7fff001feced = t264;
    *(uint8_t*)0x7fff001fecec = t265;
    *(uint8_t*)0x7fff001feceb = t266;
    *(uint8_t*)0x7fff001fecea = t267;
    *(uint8_t*)0x7fff001fece9 = t268;
    *(uint64_t*)0x7fff001fece8 = v21774;

    // 0x142beede1: and ecx, dword ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = t269;

    // 0x142beedeb: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t270;
    *(uint8_t*)0x7fff001fecee = t271;
    *(uint8_t*)0x7fff001feced = t272;
    *(uint8_t*)0x7fff001fecec = t273;
    *(uint8_t*)0x7fff001feceb = t274;
    *(uint8_t*)0x7fff001fecea = t275;
    *(uint8_t*)0x7fff001fece9 = t276;
    *(uint64_t*)0x7fff001fece8 = v21964;

    // 0x142beedf5: mov qword ptr [rbp - 0x380], rdi
    *(uint8_t*)0x7fff001feab7 = t277;
    *(uint8_t*)0x7fff001feab6 = t278;
    *(uint8_t*)0x7fff001feab5 = t279;
    *(uint8_t*)0x7fff001feab4 = t280;
    *(uint8_t*)0x7fff001feab3 = t281;
    *(uint8_t*)0x7fff001feab2 = t282;
    *(uint8_t*)0x7fff001feab1 = t283;
    *(uint64_t*)0x7fff001feab0 = v21986;

    // 0x142beee20: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v22039;

    // 0x142beee27: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x45;
    *(uint8_t*)0x7fff001fecce = 0x9f;
    *(uint8_t*)0x7fff001feccd = 0xce;
    *(uint8_t*)0x7fff001feccc = 0xdd;
    *(uint8_t*)0x7fff001feccb = 0x24;
    *(uint8_t*)0x7fff001fecca = 0x12;
    *(uint8_t*)0x7fff001fecc9 = 0x9f;
    *(uint64_t*)0x7fff001fecc8 = v22059;

    // 0x142beee49: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x9a;
    *(uint8_t*)0x7fff001feace = 0xe8;
    *(uint8_t*)0x7fff001feacd = 0x9d;
    *(uint8_t*)0x7fff001feacc = 0xe1;
    *(uint8_t*)0x7fff001feacb = 0x92;
    *(uint8_t*)0x7fff001feaca = 0x59;
    *(uint8_t*)0x7fff001feac9 = 0xfd;
    *(uint64_t*)0x7fff001feac8 = v22079;

    // 0x142beee5e: mov qword ptr [rbp - 0x378], rsi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v22109;

    // 0x142beee7a: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = t284;
    *(uint8_t*)0x7fff001fead6 = t285;
    *(uint8_t*)0x7fff001fead5 = t286;
    *(uint8_t*)0x7fff001fead4 = t287;
    *(uint8_t*)0x7fff001fead3 = t288;
    *(uint8_t*)0x7fff001fead2 = t289;
    *(uint8_t*)0x7fff001fead1 = t290;
    *(uint64_t*)0x7fff001fead0 = v22148;

    // 0x142beee88: mov qword ptr [rbp - 0x370], rdi
    *(uint8_t*)0x7fff001feac7 = 0xe5;
    *(uint8_t*)0x7fff001feac6 = 0x8;
    *(uint8_t*)0x7fff001feac5 = 0x43;
    *(uint8_t*)0x7fff001feac4 = 0xc6;
    *(uint8_t*)0x7fff001feac3 = 0x57;
    *(uint8_t*)0x7fff001feac2 = 0xf2;
    *(uint8_t*)0x7fff001feac1 = 0x10;
    *(uint64_t*)0x7fff001feac0 = v22170;

    // 0x142beee92: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = t291;
    *(uint8_t*)0x7fff001feb76 = t292;
    *(uint8_t*)0x7fff001feb75 = t293;
    *(uint8_t*)0x7fff001feb74 = t294;
    *(uint8_t*)0x7fff001feb73 = t295;
    *(uint8_t*)0x7fff001feb72 = t296;
    *(uint8_t*)0x7fff001feb71 = t297;
    *(uint64_t*)0x7fff001feb70 = v22189;

    // 0x142beeea0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x24;
    *(uint8_t*)0x7fff001fedda = 0x12;
    *(uint8_t*)0x7fff001fedd9 = 0x9f;
    *(uint64_t*)0x7fff001fedd8 = v22217;

    // 0x142beeec2: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0xdb;
    *(uint8_t*)0x7fff001fee12 = 0xec;
    *(uint8_t*)0x7fff001fee11 = 0xfb;
    *(uint64_t*)0x7fff001fee10 = v22259;

    // 0x142beeed5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22289;

    // 0x142beeee3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x3;
    *(uint8_t*)0x7fff001fedfa = 0x6f;
    *(uint8_t*)0x7fff001fedf9 = 0xb3;
    *(uint64_t*)0x7fff001fedf8 = v22311;

    // 0x142beef06: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beef20: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142beef25: test r8b, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bef00f: mov dword ptr [rbp - 0x10], r9d
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x142bef0ad: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142bef0c2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x24;
    *(uint8_t*)0x7fff001fedf2 = 0x12;
    *(uint8_t*)0x7fff001fedf1 = 0x9f;
    *(uint64_t*)0x7fff001fedf0 = v22928;

    // 0x142bef0d3: mov byte ptr [rbp - 0x66], al
    *(uint8_t*)0x7fff001fedca = 0xf6;

    // 0x142bef0d9: mov byte ptr [rbp - 0x65], al
    *(uint8_t*)0x7fff001fedcb = 0x0;

    // 0x142bef0e2: mov dword ptr [rbp - 0x2d4], edx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint32_t*)0x7fff001feb5c = 0x0;

    // 0x142bef0f7: mov byte ptr [rbp - 0x9c], al
    *(uint8_t*)0x7fff001fed94 = 0xf;

    // 0x142bef117: cmp byte ptr [rbp - 0x80], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bef134: cmp byte ptr [rbp - 0x170], dl
    *(bytes<0>*)<sym> = 0x0;
```

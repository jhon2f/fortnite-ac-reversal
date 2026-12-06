# Devirtualized pseudocode — chain driver_1404701fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404701fe` |
| seed | `0xda1ec5fec9b1cef1` |
| insns_emulated | `4000` |
| expected_insns | `831` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d2d9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 787 |
| raw mem_writes | 7218 |
| stmts after lifting | 8005 |
| constant-only writes before fold | 7335 |
| constant-only writes after fold  | 7335 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6766 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d2db
```

## CSE common sub-expressions

```
    t1 = (v2851 - v2873)
    t2 = (v2875 + v2866)
    t3 = (v2891 + v2883)
    t4 = (v2794 - v2873)
    t5 = (v2987 + v2980)
    t6 = (v3011 + v3003)
    t7 = (v3060 + v3067)
    t8 = (v3088 - v3080)
    t9 = (v3098 + v3090)
   t10 = (v3117 + v3080)
   t11 = concat(extract<63:8>(v3968), 0x0)
   t12 = concat(extract<63:8>(v4768), 0x0)
   t13 = (v5008 ^ v5004)
   t14 = (v5010 * v5004)
   t15 = (v5021 >> 0x3c)
   t16 = (v5030 >> 0x20)
   t17 = (v5032 >> (zext<64>(extract<7:0>(v5023)) & 0x3f))
   t18 = (v5039 ^ v5017)
   t19 = (v5054 * v5004)
   t20 = (v5067 ^ v5065)
   t21 = (v5069 * v5065)
   t22 = (v5080 >> 0x3c)
   t23 = (v5089 >> 0x20)
   t24 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t25 = (v5098 ^ v5076)
   t26 = (v5105 * v5065)
   t27 = (v5112 ^ v5061)
   t28 = (v5123 ^ v5116)
   t29 = (v5134 ^ v5132)
   t30 = (v5136 * v5132)
   t31 = (v5147 >> 0x3c)
   t32 = (v5156 >> 0x20)
   t33 = (v5158 >> (zext<64>(extract<7:0>(v5149)) & 0x3f))
   t34 = (v5165 ^ v5143)
   t35 = (v5172 * v5132)
   t36 = (v5179 ^ v5061)
   t37 = (v5192 ^ v5190)
   t38 = (v5196 * v5190)
   t39 = (v5207 >> 0x3c)
   t40 = (v5216 >> 0x20)
   t41 = (v5218 >> (zext<64>(extract<7:0>(v5209)) & 0x3f))
   t42 = (v5232 ^ v5183)
   t43 = (v5234 | v5125)
   t44 = (v5225 ^ v5203)
   t45 = (v5248 * v5190)
   t46 = (v5255 ^ v5061)
   t47 = (v5266 ^ v5259)
   t48 = (v5268 | v5241)
   t49 = concat(0x0, ((v5325 == 1) ? 0x1 : 0x0))
   t50 = (v5331 ^ v5329)
   t51 = (v5333 * v5329)
   t52 = (v5344 >> 0x3c)
   t53 = (v5353 >> 0x20)
   t54 = (v5355 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
   t55 = (v5362 ^ v5340)
   t56 = (v5389 * v5329)
   t57 = (v5396 ^ v5061)
   t58 = (v5418 - v5046)
   t59 = (v5440 ^ v5436)
   t60 = (v5442 * v5436)
   t61 = (v5453 >> 0x3c)
   t62 = (v5462 >> 0x20)
   t63 = (v5464 >> (zext<64>(extract<7:0>(v5455)) & 0x3f))
   t64 = (v5478 + v5428)
   t65 = (v5471 ^ v5449)
   t66 = (v5488 * v5436)
   t67 = (v5501 ^ v5499)
   t68 = (v5503 * v5499)
   t69 = (v5514 >> 0x3c)
   t70 = (v5523 >> 0x20)
   t71 = (v5525 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
   t72 = (v5532 ^ v5510)
   t73 = (v5539 * v5499)
   t74 = (v5546 ^ v5495)
   t75 = (v5557 ^ v5550)
   t76 = (v5568 ^ v5566)
   t77 = (v5570 * v5566)
   t78 = (v5581 >> 0x3c)
   t79 = (v5590 >> 0x20)
   t80 = (v5592 >> (zext<64>(extract<7:0>(v5583)) & 0x3f))
   t81 = (v5599 ^ v5577)
   t82 = (v5606 * v5566)
   t83 = (v5613 ^ v5495)
   t84 = (v5624 ^ v5617)
   t85 = (v5626 | v5559)
   t86 = concat(0x0, ((v5690 == 1) ? 0x1 : 0x0))
   t87 = (v5696 ^ v5694)
   t88 = (v5698 * v5694)
   t89 = (v5709 >> 0x3c)
   t90 = (v5718 >> 0x20)
   t91 = (v5720 >> (zext<64>(extract<7:0>(v5711)) & 0x3f))
   t92 = (v5727 ^ v5705)
   t93 = (v5741 * v5694)
   t94 = (v5748 ^ v5495)
   t95 = concat(0x0, ((v5774 == 1) ? 0x1 : 0x0))
   t96 = (v5780 ^ v5778)
   t97 = (v5782 * v5778)
   t98 = (v5793 >> 0x3c)
   t99 = (v5789 >> 0x20)
  t100 = (v5804 >> (zext<64>(extract<7:0>(v5797)) & 0x3f))
  t101 = (v5811 ^ v5795)
  t102 = (v5827 * v5778)
  t103 = (v5834 ^ v5495)
  t104 = (v5838 - v5046)
  t105 = (v5877 + v5869)
  t106 = (v5963 * v5965)
  t107 = (v5965 - v5983)
  t108 = (v5985 + v5949)
  t109 = (v6012 - v5983)
  t110 = (v6070 + v6062)
  t111 = (v6344 * v6346)
  t112 = (v6364 - v6360)
  t113 = (v6352 - v6360)
  t114 = (v6439 & v6441)
  t115 = (v6450 + 0x70)
  t116 = (v6452 & v6441)
  t117 = (v6435 >> 0x27)
  t118 = concat(0x0, (((~(v6483) & ~(v6487)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v6510)
  t120 = (v6511 << 0x27)
  t121 = (v6519 | v6460)
  t122 = (v6533 - v6526)
  t123 = (v6543 + v6526)
  t124 = (v6592 + v6584)
  t125 = extract<63:56>(v2048)
  t126 = extract<55:48>(v2048)
  t127 = extract<47:40>(v2048)
  t128 = extract<39:32>(v2048)
  t129 = extract<31:24>(v2048)
  t130 = extract<23:16>(v2048)
  t131 = extract<15:8>(v2048)
  t132 = extract<63:56>(v2050)
  t133 = extract<55:48>(v2050)
  t134 = extract<47:40>(v2050)
  t135 = extract<39:32>(v2050)
  t136 = extract<31:24>(v2050)
  t137 = extract<23:16>(v2050)
  t138 = extract<15:8>(v2050)
  t139 = extract<63:56>(v2054)
  t140 = extract<55:48>(v2054)
  t141 = extract<47:40>(v2054)
  t142 = extract<39:32>(v2054)
  t143 = extract<31:24>(v2054)
  t144 = extract<23:16>(v2054)
  t145 = extract<15:8>(v2054)
  t146 = extract<63:56>(v2058)
  t147 = extract<55:48>(v2058)
  t148 = extract<47:40>(v2058)
  t149 = extract<39:32>(v2058)
  t150 = extract<31:24>(v2058)
  t151 = extract<23:16>(v2058)
  t152 = extract<15:8>(v2058)
  t153 = extract<63:56>(v2056)
  t154 = extract<55:48>(v2056)
  t155 = extract<47:40>(v2056)
  t156 = extract<39:32>(v2056)
  t157 = extract<31:24>(v2056)
  t158 = extract<23:16>(v2056)
  t159 = extract<15:8>(v2056)
  t160 = extract<63:56>(v2051)
  t161 = extract<55:48>(v2051)
  t162 = extract<47:40>(v2051)
  t163 = extract<39:32>(v2051)
  t164 = extract<31:24>(v2051)
  t165 = extract<23:16>(v2051)
  t166 = extract<15:8>(v2051)
  t167 = extract<63:56>(v2053)
  t168 = extract<55:48>(v2053)
  t169 = extract<47:40>(v2053)
  t170 = extract<39:32>(v2053)
  t171 = extract<31:24>(v2053)
  t172 = extract<23:16>(v2053)
  t173 = extract<15:8>(v2053)
  t174 = extract<63:56>(v2055)
  t175 = extract<55:48>(v2055)
  t176 = extract<47:40>(v2055)
  t177 = extract<39:32>(v2055)
  t178 = extract<31:24>(v2055)
  t179 = extract<23:16>(v2055)
  t180 = extract<15:8>(v2055)
  t181 = extract<63:56>(v2057)
  t182 = extract<55:48>(v2057)
  t183 = extract<47:40>(v2057)
  t184 = extract<39:32>(v2057)
  t185 = extract<31:24>(v2057)
  t186 = extract<23:16>(v2057)
  t187 = extract<15:8>(v2057)
  t188 = extract<63:56>(v2403)
  t189 = extract<55:48>(v2403)
  t190 = extract<47:40>(v2403)
  t191 = extract<39:32>(v2403)
  t192 = extract<31:24>(v2403)
  t193 = extract<23:16>(v2403)
  t194 = extract<15:8>(v2403)
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2049)
  t203 = extract<55:48>(v2049)
  t204 = extract<47:40>(v2049)
  t205 = extract<39:32>(v2049)
  t206 = extract<31:24>(v2049)
  t207 = extract<23:16>(v2049)
  t208 = extract<15:8>(v2049)
  t209 = extract<63:56>(v2851)
  t210 = extract<55:48>(v2851)
  t211 = extract<47:40>(v2851)
  t212 = extract<39:32>(v2851)
  t213 = extract<31:24>(v2851)
  t214 = extract<23:16>(v2851)
  t215 = extract<15:8>(v2851)
  t216 = extract<63:56>(v3067)
  t217 = extract<55:48>(v3067)
  t218 = extract<47:40>(v3067)
  t219 = extract<39:32>(v3067)
  t220 = extract<31:24>(v3067)
  t221 = extract<23:16>(v3067)
  t222 = extract<15:8>(v3067)
  t223 = extract<63:56>(v3121)
  t224 = extract<55:48>(v3121)
  t225 = extract<47:40>(v3121)
  t226 = extract<39:32>(v3121)
  t227 = extract<31:24>(v3121)
  t228 = extract<23:16>(v3121)
  t229 = extract<15:8>(v3121)
  t230 = extract<63:56>(v3888)
  t231 = extract<55:48>(v3888)
  t232 = extract<47:40>(v3888)
  t233 = extract<39:32>(v3888)
  t234 = extract<31:24>(v3888)
  t235 = extract<23:16>(v3888)
  t236 = extract<15:8>(v3888)
  t237 = extract<63:56>(v3901)
  t238 = extract<55:48>(v3901)
  t239 = extract<47:40>(v3901)
  t240 = extract<39:32>(v3901)
  t241 = extract<31:24>(v3901)
  t242 = extract<23:16>(v3901)
  t243 = extract<15:8>(v3901)
  t244 = extract<63:56>(v3916)
  t245 = extract<55:48>(v3916)
  t246 = extract<47:40>(v3916)
  t247 = extract<39:32>(v3916)
  t248 = extract<31:24>(v3916)
  t249 = extract<23:16>(v3916)
  t250 = extract<15:8>(v3916)
  t251 = extract<63:56>(v3942)
  t252 = extract<55:48>(v3942)
  t253 = extract<47:40>(v3942)
  t254 = extract<39:32>(v3942)
  t255 = extract<31:24>(v3942)
  t256 = extract<23:16>(v3942)
  t257 = extract<15:8>(v3942)
  t258 = extract<63:56>(v3955)
  t259 = extract<55:48>(v3955)
  t260 = extract<47:40>(v3955)
  t261 = extract<39:32>(v3955)
  t262 = extract<31:24>(v3955)
  t263 = extract<23:16>(v3955)
  t264 = extract<15:8>(v3955)
  t265 = extract<63:56>(v3968)
  t266 = extract<55:48>(v3968)
  t267 = extract<47:40>(v3968)
  t268 = extract<39:32>(v3968)
  t269 = extract<31:24>(v3968)
  t270 = extract<23:16>(v3968)
  t271 = extract<15:8>(v3968)
  t272 = extract<63:56>(v5400)
  t273 = extract<55:48>(v5400)
  t274 = extract<47:40>(v5400)
  t275 = extract<39:32>(v5400)
  t276 = extract<31:24>(v5400)
  t277 = extract<23:16>(v5400)
  t278 = extract<15:8>(v5400)
  t279 = (v5752 - v5759)
  t280 = extract<63:56>(v6197)
  t281 = extract<55:48>(v6197)
  t282 = extract<47:40>(v6197)
  t283 = extract<39:32>(v6197)
  t284 = extract<31:24>(v6197)
  t285 = extract<23:16>(v6197)
  t286 = extract<15:8>(v6197)
  t287 = extract<63:56>(v6245)
  t288 = extract<55:48>(v6245)
  t289 = extract<47:40>(v6245)
  t290 = extract<39:32>(v6245)
  t291 = extract<31:24>(v6245)
  t292 = extract<23:16>(v6245)
  t293 = extract<15:8>(v6245)
  t294 = extract<63:56>(v6300)
  t295 = extract<55:48>(v6300)
  t296 = extract<47:40>(v6300)
  t297 = extract<39:32>(v6300)
  t298 = extract<31:24>(v6300)
  t299 = extract<23:16>(v6300)
  t300 = extract<15:8>(v6300)
  t301 = extract<63:56>(v6416)
  t302 = extract<55:48>(v6416)
  t303 = extract<47:40>(v6416)
  t304 = extract<39:32>(v6416)
  t305 = extract<31:24>(v6416)
  t306 = extract<23:16>(v6416)
  t307 = extract<15:8>(v6416)
  t308 = -(v6443)
  t309 = extract<63:56>(v5975)
  t310 = extract<55:48>(v5975)
  t311 = extract<47:40>(v5975)
  t312 = extract<39:32>(v5975)
  t313 = extract<31:24>(v5975)
  t314 = extract<23:16>(v5975)
  t315 = extract<15:8>(v5975)
  t316 = (v6460 - v6443)
  t317 = ((extract<31:0>(v6489) + extract<31:0>(v6467)) + zext<?>(v6504))
  t318 = extract<63:56>(v6547)
  t319 = extract<55:48>(v6547)
  t320 = extract<47:40>(v6547)
  t321 = extract<39:32>(v6547)
  t322 = extract<31:24>(v6547)
  t323 = extract<23:16>(v6547)
  t324 = extract<15:8>(v6547)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140222791: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d08325: mov rbp, rsp
    rbp = v2770;

    // 0x140d0832f: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140d08337: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140d0833f: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140d08359: mov rdi, rdx
    rdi = v2815;

    // 0x140d08375: mov r8, rdx
    r8 = v2847;

    // 0x140d08378: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140d08398: sub rdx, rbx
    rdx = t1;

    // 0x140d0839b: add rdx, rcx
    rdx = t2;

    // 0x140d083a8: add rcx, rdx
    rcx = t3;

    // 0x140d083af: mov r11, rcx
    r11 = v2901;

    // 0x140d083f2: sub rax, rbx
    rax = t4;

    // 0x140d083f5: add rax, rcx
    rax = t5;

    // 0x140d083f8: sub rax, r11
    rax = v2995;

    // 0x140d08405: add rcx, rax
    rcx = t6;

    // 0x140d08408: mov r10, rcx
    r10 = v3013;

    // 0x140d08425: mov r14, rsi
    r14 = v2792;

    // 0x140d08439: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140d08448: add r11, rcx
    r11 = t7;

    // 0x140d0844b: mov rcx, rbx
    rcx = v2873;

    // 0x140d0844e: sub rcx, r11
    rcx = t8;

    // 0x140d0845b: add rsi, rcx
    rsi = t9;

    // 0x140d0845e: mov rcx, rdi
    rcx = v2817;

    // 0x140d08461: or rcx, rdx
    rcx = v3108;

    // 0x140d08464: imul rsi, rcx
    rsi = v3100;

    // 0x140d08468: add rsi, r11
    rsi = t10;

    // 0x140d08477: mov rdi, rdx
    rdi = v2976;

    // 0x140d084ab: mov rsi, rcx
    rsi = v3222;

    // 0x140d084b2: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140d084ea: imul rdx, rsi
    rdx = v3266;

    // 0x140d08502: add rax, rdx
    rax = v3291;

    // 0x140d08505: mov rcx, rax
    rcx = v3317;

    // 0x140d0850d: mov rsi, r14
    rsi = v3050;

    // 0x140d08514: mov rdx, r14
    rdx = v3050;

    // 0x140d0854a: mov r15, r11
    r15 = v3424;

    // 0x140d08551: add r15, rax
    r15 = v3409;

    // 0x140d0855b: mov rdi, r9
    rdi = v3445;

    // 0x140d08562: add rdi, r15
    rdi = v3437;

    // 0x140d085a0: mov rdx, rdi
    rdx = v3458;

    // 0x140d08604: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3050;

    // 0x140d08612: mov rax, rcx
    rax = v3714;

    // 0x140d08615: mov r12, rcx
    r12 = v3714;

    // 0x140d0862c: mov rax, r13
    rax = v3475;

    // 0x140d0865e: mov r8, qword ptr [rbp - 0x38]
    r8 = v2901;

    // 0x140d08666: lea r9, [r8 + r9]
    r9 = v3867;

    // 0x140d0866e: mov r11, qword ptr [rbp - 0x78]
    r11 = v2673;

    // 0x140d08672: mov r8, qword ptr [r11]
    r8 = v2710;

    // 0x140d08679: mov r8, qword ptr [r11 + 8]
    r8 = v2048;

    // 0x140d08681: mov r8, qword ptr [r11 + 0x30]
    r8 = v2050;

    // 0x140d08690: mov rbx, qword ptr [r11 + 0x88]
    rbx = v2058;

    // 0x140d0869e: mov r15, qword ptr [r11 + 0xc0]
    r15 = v2390;

    // 0x140d086ac: mov rbx, qword ptr [r11 + 0xf8]
    rbx = v2053;

    // 0x140d086b7: mov rbx, qword ptr [r11 + 0x120]
    rbx = v2057;

    // 0x140d086c5: mov rbx, qword ptr [r11 + 0x170]
    rbx = v2049;

    // 0x140d086d3: mov r11, qword ptr [rbp - 0x60]
    r11 = v3140;

    // 0x140d086d7: mov bl, byte ptr [rbp - 0x58]
    rbx = t11;

    // 0x140d0871f: mov r13, qword ptr [rbp - 0x68]
    r13 = v2796;

    // 0x140d0872c: mov r11, rcx
    r11 = v4089;

    // 0x140d0874a: mov rax, r8
    rax = v3914;

    // 0x140d08754: mov rcx, rax
    rcx = v4157;

    // 0x140d0875b: mov rdx, rax
    rdx = v4157;

    // 0x140d08772: mov r10, r8
    r10 = v3914;

    // 0x140d0877c: mov rcx, r10
    rcx = v4204;

    // 0x140d08783: mov rax, r10
    rax = v4204;

    // 0x140d087a5: mov r9, r8
    r9 = v3914;

    // 0x140d087af: mov rcx, r9
    rcx = v4266;

    // 0x140d087b6: mov r10, r9
    r10 = v4266;

    // 0x140d087ee: mov r9, r8
    r9 = v3914;

    // 0x140d087f8: mov rcx, r9
    rcx = v4343;

    // 0x140d087ff: mov r10, r9
    r10 = v4343;

    // 0x140d08820: mov r14, qword ptr [rbp - 0x40]
    r14 = v2849;

    // 0x140d08828: add rdi, r11
    rdi = v4123;

    // 0x140d08844: mov rcx, r8
    rcx = v4438;

    // 0x140d0884b: mov r9, r8
    r9 = v4438;

    // 0x140d08876: mov r11, rax
    r11 = v4499;

    // 0x140d0888a: mov r8, r12
    r8 = v3735;

    // 0x140d0888d: xor r8, rsi
    r8 = v4519;

    // 0x140d08894: mov rcx, r8
    rcx = v4530;

    // 0x140d0889b: mov rdx, r8
    rdx = v4530;

    // 0x140d088af: mov r10, r12
    r10 = v3735;

    // 0x140d088b2: xor r10, r9
    r10 = v4559;

    // 0x140d088b9: mov rcx, r10
    rcx = v4570;

    // 0x140d088c0: mov rax, r10
    rax = v4570;

    // 0x140d088f2: mov r8, r12
    r8 = v3735;

    // 0x140d088f5: xor r8, rdx
    r8 = v4637;

    // 0x140d088fc: mov rcx, r8
    rcx = v4648;

    // 0x140d08903: mov r9, r8
    r9 = v4648;

    // 0x140d08928: mov rdx, r13
    rdx = v4098;

    // 0x140d08939: mov r11, qword ptr [rbp - 0x20]
    r11 = v3222;

    // 0x140d0894e: sub rdx, rbx
    rdx = v4745;

    // 0x140d08951: imul rdx, r8
    rdx = v4747;

    // 0x140d08962: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3121;

    // 0x140d08971: sete sil
    rsi = t12;

    // 0x140d0897f: mov r9, r12
    r9 = v3735;

    // 0x140d08982: xor r9, r8
    r9 = v4785;

    // 0x140d08989: mov rcx, r9
    rcx = v4796;

    // 0x140d08990: mov r10, r9
    r10 = v4796;

    // 0x140d0899a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3367;

    // 0x140d0899e: mov r15, qword ptr [rbp - 0x50]
    r15 = v3394;

    // 0x140d089ad: mov rdi, r11
    rdi = v4725;

    // 0x140d089d2: mov r8, rsi
    r8 = v4883;

    // 0x140d089e3: mov rdi, r12
    rdi = v3735;

    // 0x140d089e6: xor rdi, rsi
    rdi = v4903;

    // 0x140d089ed: mov rcx, rdi
    rcx = v4914;

    // 0x140d089f4: mov r9, rdi
    r9 = v4914;

    // 0x140d08a0c: add rdx, rbx
    rdx = v4755;

    // 0x140d08a0f: mov rax, r9
    rax = v4954;

    // 0x140d08a30: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3888;

    // 0x140d08a34: mov r8, rdi
    r8 = v5006;

    // 0x140d08a37: xor r8, rsi
    r8 = t13;

    // 0x140d08a3a: imul r8, rsi
    r8 = t14;

    // 0x140d08a3e: mov rcx, r8
    rcx = v5017;

    // 0x140d08a41: shr rcx, 0x3c
    rcx = t15;

    // 0x140d08a45: mov rax, r8
    rax = v5017;

    // 0x140d08a48: shr rax, 0x20
    rax = t16;

    // 0x140d08a4c: shr rax, cl
    rax = t17;

    // 0x140d08a4f: add r10, rdx
    r10 = v4972;

    // 0x140d08a52: xor rax, r8
    rax = t18;

    // 0x140d08a55: imul rax, rsi
    rax = t19;

    // 0x140d08a63: mov rsi, rdi
    rsi = v5006;

    // 0x140d08a66: xor rsi, rdx
    rsi = t20;

    // 0x140d08a69: imul rsi, rdx
    rsi = t21;

    // 0x140d08a6d: mov rcx, rsi
    rcx = v5076;

    // 0x140d08a70: shr rcx, 0x3c
    rcx = t22;

    // 0x140d08a74: mov r8, rsi
    r8 = v5076;

    // 0x140d08a77: shr r8, 0x20
    r8 = t23;

    // 0x140d08a7b: shr r8, cl
    r8 = t24;

    // 0x140d08a7e: xor r8, rsi
    r8 = t25;

    // 0x140d08a81: imul r8, rdx
    r8 = t26;

    // 0x140d08a85: xor r8, rax
    r8 = t27;

    // 0x140d08a92: xor rdx, r8
    rdx = t28;

    // 0x140d08a9f: mov r9, rdi
    r9 = v5006;

    // 0x140d08aa2: xor r9, r8
    r9 = t29;

    // 0x140d08aa5: imul r9, r8
    r9 = t30;

    // 0x140d08aa9: mov rcx, r9
    rcx = v5143;

    // 0x140d08aac: shr rcx, 0x3c
    rcx = t31;

    // 0x140d08ab0: mov rsi, r9
    rsi = v5143;

    // 0x140d08ab3: shr rsi, 0x20
    rsi = t32;

    // 0x140d08ab7: shr rsi, cl
    rsi = t33;

    // 0x140d08aba: xor rsi, r9
    rsi = t34;

    // 0x140d08abd: imul rsi, r8
    rsi = t35;

    // 0x140d08ac1: xor rsi, rax
    rsi = t36;

    // 0x140d08ace: mov r9, rdi
    r9 = v5006;

    // 0x140d08ad1: mov r11, rdi
    r11 = v5006;

    // 0x140d08ad4: xor r9, r8
    r9 = t37;

    // 0x140d08ad7: imul r9, r8
    r9 = t38;

    // 0x140d08adb: mov rcx, r9
    rcx = v5203;

    // 0x140d08ade: shr rcx, 0x3c
    rcx = t39;

    // 0x140d08ae2: mov rbx, r9
    rbx = v5203;

    // 0x140d08ae5: shr rbx, 0x20
    rbx = t40;

    // 0x140d08ae9: shr rbx, cl
    rbx = t41;

    // 0x140d08af6: xor rcx, rsi
    rcx = t42;

    // 0x140d08af9: or rcx, rdx
    rcx = t43;

    // 0x140d08afc: xor rbx, r9
    rbx = t44;

    // 0x140d08aff: imul rbx, r8
    rbx = t45;

    // 0x140d08b03: xor rbx, rax
    rbx = t46;

    // 0x140d08b10: xor rdx, rbx
    rdx = t47;

    // 0x140d08b13: mov rsi, r14
    rsi = v4399;

    // 0x140d08b35: or rdx, rcx
    rdx = t48;

    // 0x140d08b38: sete dil
    rdi = t49;

    // 0x140d08b46: mov r9, r11
    r9 = v5194;

    // 0x140d08b49: xor r9, rdx
    r9 = t50;

    // 0x140d08b4c: imul r9, rdx
    r9 = t51;

    // 0x140d08b50: mov rcx, r9
    rcx = v5340;

    // 0x140d08b53: shr rcx, 0x3c
    rcx = t52;

    // 0x140d08b57: mov r11, r9
    r11 = v5340;

    // 0x140d08b5a: shr r11, 0x20
    r11 = t53;

    // 0x140d08b5e: shr r11, cl
    r11 = t54;

    // 0x140d08b63: mov r13, rdi
    r13 = v5369;

    // 0x140d08b6a: xor r11, r9
    r11 = t55;

    // 0x140d08b6d: imul r11, rdx
    r11 = t56;

    // 0x140d08b71: xor r11, rax
    r11 = t57;

    // 0x140d08b7b: mov r9, r11
    r9 = v5400;

    // 0x140d08b7e: sub r9, r10
    r9 = t58;

    // 0x140d08b81: sub r9, r8
    r9 = v5420;

    // 0x140d08b8e: mov r11, qword ptr [rbp - 0x48]
    r11 = v3942;

    // 0x140d08b92: mov r15, r11
    r15 = v5438;

    // 0x140d08b95: xor r15, r14
    r15 = t59;

    // 0x140d08b98: imul r15, r14
    r15 = t60;

    // 0x140d08b9c: mov rcx, r15
    rcx = v5449;

    // 0x140d08b9f: shr rcx, 0x3c
    rcx = t61;

    // 0x140d08ba3: mov rsi, r15
    rsi = v5449;

    // 0x140d08ba6: shr rsi, 0x20
    rsi = t62;

    // 0x140d08baa: shr rsi, cl
    rsi = t63;

    // 0x140d08bb7: add rdi, r9
    rdi = t64;

    // 0x140d08bba: xor rsi, r15
    rsi = t65;

    // 0x140d08bbd: imul rsi, r14
    rsi = t66;

    // 0x140d08bcb: mov r14, r11
    r14 = v5438;

    // 0x140d08bce: xor r14, r9
    r14 = t67;

    // 0x140d08bd1: imul r14, r9
    r14 = t68;

    // 0x140d08bd5: mov rcx, r14
    rcx = v5510;

    // 0x140d08bd8: shr rcx, 0x3c
    rcx = t69;

    // 0x140d08bdc: mov r15, r14
    r15 = v5510;

    // 0x140d08bdf: shr r15, 0x20
    r15 = t70;

    // 0x140d08be3: shr r15, cl
    r15 = t71;

    // 0x140d08be6: xor r15, r14
    r15 = t72;

    // 0x140d08be9: imul r15, r9
    r15 = t73;

    // 0x140d08bed: xor r15, rsi
    r15 = t74;

    // 0x140d08bfa: xor r9, r15
    r9 = t75;

    // 0x140d08c07: mov r15, r11
    r15 = v5438;

    // 0x140d08c0a: xor r15, r14
    r15 = t76;

    // 0x140d08c0d: imul r15, r14
    r15 = t77;

    // 0x140d08c11: mov rcx, r15
    rcx = v5577;

    // 0x140d08c14: shr rcx, 0x3c
    rcx = t78;

    // 0x140d08c18: mov r12, r15
    r12 = v5577;

    // 0x140d08c1b: shr r12, 0x20
    r12 = t79;

    // 0x140d08c1f: shr r12, cl
    r12 = t80;

    // 0x140d08c22: xor r12, r15
    r12 = t81;

    // 0x140d08c25: imul r12, r14
    r12 = t82;

    // 0x140d08c29: xor r12, rsi
    r12 = t83;

    // 0x140d08c36: xor rcx, r12
    rcx = t84;

    // 0x140d08c3d: mov r13, qword ptr [rbp - 0x10]
    r13 = v2976;

    // 0x140d08c4c: add r15, r10
    r15 = v5046;

    // 0x140d08c68: or rcx, r9
    rcx = t85;

    // 0x140d08c6b: sete r12b
    r12 = t86;

    // 0x140d08c79: mov rdx, r11
    rdx = v5438;

    // 0x140d08c7c: xor rdx, r9
    rdx = t87;

    // 0x140d08c7f: imul rdx, r9
    rdx = t88;

    // 0x140d08c83: mov rcx, rdx
    rcx = v5705;

    // 0x140d08c86: shr rcx, 0x3c
    rcx = t89;

    // 0x140d08c8a: mov rax, rdx
    rax = v5705;

    // 0x140d08c8d: shr rax, 0x20
    rax = t90;

    // 0x140d08c91: shr rax, cl
    rax = t91;

    // 0x140d08c97: xor rax, rdx
    rax = t92;

    // 0x140d08c9a: imul rax, r9
    rax = t93;

    // 0x140d08c9e: xor rax, rsi
    rax = t94;

    // 0x140d08cb1: sete r13b
    r13 = t95;

    // 0x140d08cbf: mov rdx, r11
    rdx = v5438;

    // 0x140d08cc2: xor rdx, rax
    rdx = t96;

    // 0x140d08cc5: imul rdx, rax
    rdx = t97;

    // 0x140d08cc9: mov rcx, rdx
    rcx = v5789;

    // 0x140d08ccc: mov r9, rdx
    r9 = v5789;

    // 0x140d08ccf: shr rcx, 0x3c
    rcx = t98;

    // 0x140d08cd3: shr rdx, 0x20
    rdx = t99;

    // 0x140d08cd7: shr rdx, cl
    rdx = t100;

    // 0x140d08ce1: xor rdx, r9
    rdx = t101;

    // 0x140d08ce4: imul rdx, rax
    rdx = t102;

    // 0x140d08ce8: xor rdx, rsi
    rdx = t103;

    // 0x140d08ceb: sub rdx, r10
    rdx = t104;

    // 0x140d08cee: sub rdx, r8
    rdx = v5845;

    // 0x140d08cf1: sub rdx, rdi
    rdx = v5853;

    // 0x140d08cf4: sub rdx, r14
    rdx = v5861;

    // 0x140d08d01: add rax, rdx
    rax = t105;

    // 0x140d08d08: add r15, r14
    r15 = v5887;

    // 0x140d08d20: add rcx, rax
    rcx = v5905;

    // 0x140d08d35: or r13, qword ptr [rbp - 0x18]
    r13 = v5668;

    // 0x140d08d43: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2851;

    // 0x140d08d4a: imul rsi, r8
    rsi = t106;

    // 0x140d08d52: add rsi, r8
    rsi = v5965;

    // 0x140d08d55: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3916;

    // 0x140d08d5c: sub r8, rbx
    r8 = t107;

    // 0x140d08d5f: add r8, rdx
    r8 = t108;

    // 0x140d08d6b: mov r15, qword ptr [rbp - 0x28]
    r15 = v3888;

    // 0x140d08d6f: sub r15, rbx
    r15 = t109;

    // 0x140d08d78: or rdx, qword ptr [rbp - 0x30]
    rdx = v4883;

    // 0x140d08d7c: mov rax, qword ptr [rbp - 0x20]
    rax = v5296;

    // 0x140d08d80: mov r10, rax
    r10 = v6038;

    // 0x140d08d83: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5369;

    // 0x140d08d87: or r10, rcx
    r10 = v6042;

    // 0x140d08d8a: or r10, rdx
    r10 = v6031;

    // 0x140d08d91: sub r8, rdx
    r8 = v5993;

    // 0x140d08d9e: add r14, r8
    r14 = t110;

    // 0x140d08da1: sub r15, rdx
    r15 = v6014;

    // 0x140d08da4: lea r8, [rdx + rbx]
    r8 = v5983;

    // 0x140d08dac: add r8, r14
    r8 = v6088;

    // 0x140d08daf: sub r15, r14
    r15 = v6080;

    // 0x140d08db2: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3050;

    // 0x140d08dba: mov r11, qword ptr [rbp - 0x60]
    r11 = v4089;

    // 0x140d08dc8: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2815;

    // 0x140d08dcf: or r10, rdi
    r10 = v6135;

    // 0x140d08dd2: or r10, rcx
    r10 = v6137;

    // 0x140d08dd5: mov r9, r10
    r9 = v6144;

    // 0x140d08dd8: or r9, r13
    r9 = v6151;

    // 0x140d08ddb: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3025;

    // 0x140d08de5: sub r12, rdx
    r12 = v6162;

    // 0x140d08dec: mov rax, r13
    rax = v5956;

    // 0x140d08def: or rax, rcx
    rax = v6042;

    // 0x140d08df2: mov r13, rcx
    r13 = v6042;

    // 0x140d08df9: add r15, r8
    r15 = v6094;

    // 0x140d08dfc: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x140d08e00: mov rax, qword ptr [rbp - 0x10]
    rax = v5928;

    // 0x140d08e0b: mov rax, qword ptr [rbp - 0xa8]
    rax = v3901;

    // 0x140d08e12: sub rax, r14
    rax = v6231;

    // 0x140d08e15: imul rax, r9
    rax = v6233;

    // 0x140d08e19: add rax, r14
    rax = v6241;

    // 0x140d08e20: mov rax, qword ptr [rbp - 0xe8]
    rax = v2946;

    // 0x140d08e27: or rax, rdi
    rax = v6264;

    // 0x140d08e2a: mov r15, qword ptr [rbp - 0x48]
    r15 = v5820;

    // 0x140d08e2e: or rax, r15
    rax = v6266;

    // 0x140d08e31: mov rdi, rax
    rdi = v6275;

    // 0x140d08e3e: imul rax, rdi
    rax = v6284;

    // 0x140d08e4f: imul rdi, rbx
    rdi = v5983;

    // 0x140d08e5a: add r12, rdx
    r12 = v6124;

    // 0x140d08e5d: add r12, r11
    r12 = v6114;

    // 0x140d08e67: mov r12, r8
    r12 = v6205;

    // 0x140d08e74: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3955;

    // 0x140d08e7b: imul rax, rdi
    rax = t111;

    // 0x140d08e7f: sub rdi, r14
    rdi = v6346;

    // 0x140d08e82: imul r10, rdi
    r10 = v6352;

    // 0x140d08e86: sub rax, r14
    rax = v6348;

    // 0x140d08e89: lea r8, [r10 + r14]
    r8 = v6360;

    // 0x140d08e8d: sub rax, r10
    rax = t112;

    // 0x140d08e90: sub rdi, r10
    rdi = t113;

    // 0x140d08e93: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5668;

    // 0x140d08e9b: add r8, rax
    r8 = v6372;

    // 0x140d08e9e: sub rdi, rax
    rdi = v6382;

    // 0x140d08ea5: add rdi, r8
    rdi = v6396;

    // 0x140d08eb0: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3067;

    // 0x140d08eb7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4770;

    // 0x140d08ebe: lea rax, [rdx + r10]
    rax = v6435;

    // 0x140d08ecc: and rax, rdi
    rax = t114;

    // 0x140d08ecf: lea r8, [rdx + r10]
    r8 = v6435;

    // 0x140d08ed3: add r8, 0x70
    r8 = t115;

    // 0x140d08ed7: and r8, rdi
    r8 = t116;

    // 0x140d08eda: shr r10, 0x27
    r10 = t117;

    // 0x140d08ee3: seta dil
    rdi = t118;

    // 0x140d08ef2: adc edi, r10d
    rdi = t119;

    // 0x140d08ef5: shl rdi, 0x27
    rdi = t120;

    // 0x140d08ef9: or rdi, r8
    rdi = t121;

    // 0x140d08efc: mov rax, qword ptr [rbp - 0xb8]
    rax = v3968;

    // 0x140d08f03: sub rax, rdi
    rax = t122;

    // 0x140d08f06: imul rax, r9
    rax = v6535;

    // 0x140d08f0a: add rax, rdi
    rax = t123;

    // 0x140d08f23: mov r8, qword ptr [rbp - 0x30]
    r8 = v4883;

    // 0x140d08f2b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5400;

    // 0x140d08f32: sub rsi, rax
    rsi = v6582;

    // 0x140d08f3f: add rdx, rsi
    rdx = t124;

    // 0x140d08f46: add rdx, rax
    rdx = v6578;

    // 0x140d08f53: sub rax, rdx
    rax = v6614;

    // 0x140d08f56: add rdx, qword ptr [rbp - 0x38]
    rdx = v3875;

    // 0x140d08f6b: mov r9, rcx
    r9 = v6390;

    // 0x140d08f6e: add rsi, rax
    rsi = v6634;

    // 0x140d08f83: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4499;

    // 0x140d08fa6: add rdx, rsi
    rdx = v6681;

    // 0x140d08fa9: imul rdx, qword ptr [rbp - 0x58]
    rdx = v6683;

    // 0x140d08fc2: sub rsi, rdi
    rsi = v6695;

    // 0x140d08fd7: sub rsi, r8
    rsi = v6717;

    // 0x140d08feb: sub rsi, r10
    rsi = v6739;

    // 0x140d08fff: sub rsi, r11
    rsi = v6761;

    // 0x140d09013: add rax, qword ptr [rbp - 0xc0]
    rax = v3929;

    // 0x140d0901d: add rax, rdi
    rax = v6813;

    // 0x140d09020: add rax, r8
    rax = v6821;

    // 0x140d09023: add rax, r10
    rax = v6829;

    // 0x140d09026: add rax, r11
    rax = v6837;

    // 0x140d09029: add rax, rbx
    rax = v6845;

    // 0x140d09044: pop rbp
    rbp = v2057;

    // 0x140419b68: mov rsp, r12
    rsp = v6342;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6197;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6245;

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
    rsi = v6300;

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
    rax = v6323;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6416;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5975;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6547;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140419b78: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t125;
    *(uint8_t*)0x7fff001fee4e = t126;
    *(uint8_t*)0x7fff001fee4d = t127;
    *(uint8_t*)0x7fff001fee4c = t128;
    *(uint8_t*)0x7fff001fee4b = t129;
    *(uint8_t*)0x7fff001fee4a = t130;
    *(uint8_t*)0x7fff001fee49 = t131;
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
    *(uint8_t*)0x7fff001fee77 = t132;
    *(uint8_t*)0x7fff001fee76 = t133;
    *(uint8_t*)0x7fff001fee75 = t134;
    *(uint8_t*)0x7fff001fee74 = t135;
    *(uint8_t*)0x7fff001fee73 = t136;
    *(uint8_t*)0x7fff001fee72 = t137;
    *(uint8_t*)0x7fff001fee71 = t138;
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
    *(uint8_t*)0x7fff001fee97 = t139;
    *(uint8_t*)0x7fff001fee96 = t140;
    *(uint8_t*)0x7fff001fee95 = t141;
    *(uint8_t*)0x7fff001fee94 = t142;
    *(uint8_t*)0x7fff001fee93 = t143;
    *(uint8_t*)0x7fff001fee92 = t144;
    *(uint8_t*)0x7fff001fee91 = t145;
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
    *(uint8_t*)0x7fff001feecf = t146;
    *(uint8_t*)0x7fff001feece = t147;
    *(uint8_t*)0x7fff001feecd = t148;
    *(uint8_t*)0x7fff001feecc = t149;
    *(uint8_t*)0x7fff001feecb = t150;
    *(uint8_t*)0x7fff001feeca = t151;
    *(uint8_t*)0x7fff001feec9 = t152;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t153;
    *(uint8_t*)0x7fff001fee26 = t154;
    *(uint8_t*)0x7fff001fee25 = t155;
    *(uint8_t*)0x7fff001fee24 = t156;
    *(uint8_t*)0x7fff001fee23 = t157;
    *(uint8_t*)0x7fff001fee22 = t158;
    *(uint8_t*)0x7fff001fee21 = t159;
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
    *(uint8_t*)0x7fff001fef2f = t160;
    *(uint8_t*)0x7fff001fef2e = t161;
    *(uint8_t*)0x7fff001fef2d = t162;
    *(uint8_t*)0x7fff001fef2c = t163;
    *(uint8_t*)0x7fff001fef2b = t164;
    *(uint8_t*)0x7fff001fef2a = t165;
    *(uint8_t*)0x7fff001fef29 = t166;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t167;
    *(uint8_t*)0x7fff001fef3e = t168;
    *(uint8_t*)0x7fff001fef3d = t169;
    *(uint8_t*)0x7fff001fef3c = t170;
    *(uint8_t*)0x7fff001fef3b = t171;
    *(uint8_t*)0x7fff001fef3a = t172;
    *(uint8_t*)0x7fff001fef39 = t173;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t174;
    *(uint8_t*)0x7fff001fef46 = t175;
    *(uint8_t*)0x7fff001fef45 = t176;
    *(uint8_t*)0x7fff001fef44 = t177;
    *(uint8_t*)0x7fff001fef43 = t178;
    *(uint8_t*)0x7fff001fef42 = t179;
    *(uint8_t*)0x7fff001fef41 = t180;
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
    *(uint8_t*)0x7fff001fef67 = t181;
    *(uint8_t*)0x7fff001fef66 = t182;
    *(uint8_t*)0x7fff001fef65 = t183;
    *(uint8_t*)0x7fff001fef64 = t184;
    *(uint8_t*)0x7fff001fef63 = t185;
    *(uint8_t*)0x7fff001fef62 = t186;
    *(uint8_t*)0x7fff001fef61 = t187;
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
    *(uint8_t*)0x7fff001fef97 = t188;
    *(uint8_t*)0x7fff001fef96 = t189;
    *(uint8_t*)0x7fff001fef95 = t190;
    *(uint8_t*)0x7fff001fef94 = t191;
    *(uint8_t*)0x7fff001fef93 = t192;
    *(uint8_t*)0x7fff001fef92 = t193;
    *(uint8_t*)0x7fff001fef91 = t194;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t195;
    *(uint8_t*)0x7fff001fef9e = t196;
    *(uint8_t*)0x7fff001fef9d = t197;
    *(uint8_t*)0x7fff001fef9c = t198;
    *(uint8_t*)0x7fff001fef9b = t199;
    *(uint8_t*)0x7fff001fef9a = t200;
    *(uint8_t*)0x7fff001fef99 = t201;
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
    *(uint8_t*)0x7fff001fefb7 = t202;
    *(uint8_t*)0x7fff001fefb6 = t203;
    *(uint8_t*)0x7fff001fefb5 = t204;
    *(uint8_t*)0x7fff001fefb4 = t205;
    *(uint8_t*)0x7fff001fefb3 = t206;
    *(uint8_t*)0x7fff001fefb2 = t207;
    *(uint8_t*)0x7fff001fefb1 = t208;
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

    // 0x140470215: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402227a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402227b3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d08324: push rbp
    *(uint8_t*)0x7fff001fee37 = t181;
    *(uint8_t*)0x7fff001fee36 = t182;
    *(uint8_t*)0x7fff001fee35 = t183;
    *(uint8_t*)0x7fff001fee34 = t184;
    *(uint8_t*)0x7fff001fee33 = t185;
    *(uint8_t*)0x7fff001fee32 = t186;
    *(uint8_t*)0x7fff001fee31 = t187;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d08353: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf2ba761bf27e5e1b;

    // 0x140d0835c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2815;

    // 0x140d0836f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf2ba761bf27e5e1c;

    // 0x140d08380: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t209;
    *(uint8_t*)0x7fff001fed5e = t210;
    *(uint8_t*)0x7fff001fed5d = t211;
    *(uint8_t*)0x7fff001fed5c = t212;
    *(uint8_t*)0x7fff001fed5b = t213;
    *(uint8_t*)0x7fff001fed5a = t214;
    *(uint8_t*)0x7fff001fed59 = t215;
    *(uint64_t*)0x7fff001fed58 = v2851;

    // 0x140d083b2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2901;

    // 0x140d083b6: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2849;

    // 0x140d083c6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8d074381e1b328a9;

    // 0x140d083cc: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2946;

    // 0x140d083df: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8d074381e1b328aa;

    // 0x140d08419: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3025;

    // 0x140d08441: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t216;
    *(uint8_t*)0x7fff001fed56 = t217;
    *(uint8_t*)0x7fff001fed55 = t218;
    *(uint8_t*)0x7fff001fed54 = t219;
    *(uint8_t*)0x7fff001fed53 = t220;
    *(uint8_t*)0x7fff001fed52 = t221;
    *(uint8_t*)0x7fff001fed51 = t222;
    *(uint64_t*)0x7fff001fed50 = v3067;

    // 0x140d0846b: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t223;
    *(uint8_t*)0x7fff001fee06 = t224;
    *(uint8_t*)0x7fff001fee05 = t225;
    *(uint8_t*)0x7fff001fee04 = t226;
    *(uint8_t*)0x7fff001fee03 = t227;
    *(uint8_t*)0x7fff001fee02 = t228;
    *(uint8_t*)0x7fff001fee01 = t229;
    *(uint64_t*)0x7fff001fee00 = v3121;

    // 0x140d08473: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3140;

    // 0x140d0847a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2976;

    // 0x140d0848e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x41de068c9fc59e9;

    // 0x140d08491: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140d084a1: cmp r9, rax
    *(bytes<0>*)<sym> = 0x41de068c9fc59ea;

    // 0x140d084a4: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x5b;
    *(uint8_t*)0x7fff001fedce = 0x7e;
    *(uint8_t*)0x7fff001fedcd = 0x52;
    *(uint8_t*)0x7fff001fedcc = 0x9b;
    *(uint8_t*)0x7fff001fedcb = 0x4b;
    *(uint8_t*)0x7fff001fedca = 0x52;
    *(uint8_t*)0x7fff001fedc9 = 0xda;
    *(uint64_t*)0x7fff001fedc8 = v2796;

    // 0x140d084ae: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3222;

    // 0x140d08510: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3050;

    // 0x140d08529: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3367;

    // 0x140d08534: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3394;

    // 0x140d0853f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3409;

    // 0x140d085b3: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d085bc: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d085c5: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140d085e9: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d085f6: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d08635: cmp qword ptr [rbp - 0x28], r15
    *(bytes<0>*)<sym> = v3409;

    // 0x140d0863d: cmp r13, r15
    *(bytes<0>*)<sym> = v3475;

    // 0x140d0865b: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d08675: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xd5;
    *(uint8_t*)0x7fff001fedfe = 0xf6;
    *(uint8_t*)0x7fff001fedfd = 0xba;
    *(uint8_t*)0x7fff001fedfc = 0xb3;
    *(uint8_t*)0x7fff001fedfb = 0x64;
    *(uint8_t*)0x7fff001fedfa = 0x41;
    *(uint8_t*)0x7fff001fedf9 = 0x73;
    *(uint64_t*)0x7fff001fedf8 = v3875;

    // 0x140d0867d: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t230;
    *(uint8_t*)0x7fff001fee0e = t231;
    *(uint8_t*)0x7fff001fee0d = t232;
    *(uint8_t*)0x7fff001fee0c = t233;
    *(uint8_t*)0x7fff001fee0b = t234;
    *(uint8_t*)0x7fff001fee0a = t235;
    *(uint8_t*)0x7fff001fee09 = t236;
    *(uint64_t*)0x7fff001fee08 = v3888;

    // 0x140d08685: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t237;
    *(uint8_t*)0x7fff001fed8e = t238;
    *(uint8_t*)0x7fff001fed8d = t239;
    *(uint8_t*)0x7fff001fed8c = t240;
    *(uint8_t*)0x7fff001fed8b = t241;
    *(uint8_t*)0x7fff001fed8a = t242;
    *(uint8_t*)0x7fff001fed89 = t243;
    *(uint64_t*)0x7fff001fed88 = v3901;

    // 0x140d08697: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t244;
    *(uint8_t*)0x7fff001fed96 = t245;
    *(uint8_t*)0x7fff001fed95 = t246;
    *(uint8_t*)0x7fff001fed94 = t247;
    *(uint8_t*)0x7fff001fed93 = t248;
    *(uint8_t*)0x7fff001fed92 = t249;
    *(uint8_t*)0x7fff001fed91 = t250;
    *(uint64_t*)0x7fff001fed90 = v3916;

    // 0x140d086a5: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3929;

    // 0x140d086b3: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t251;
    *(uint8_t*)0x7fff001fedee = t252;
    *(uint8_t*)0x7fff001feded = t253;
    *(uint8_t*)0x7fff001fedec = t254;
    *(uint8_t*)0x7fff001fedeb = t255;
    *(uint8_t*)0x7fff001fedea = t256;
    *(uint8_t*)0x7fff001fede9 = t257;
    *(uint64_t*)0x7fff001fede8 = v3942;

    // 0x140d086be: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t258;
    *(uint8_t*)0x7fff001fed86 = t259;
    *(uint8_t*)0x7fff001fed85 = t260;
    *(uint8_t*)0x7fff001fed84 = t261;
    *(uint8_t*)0x7fff001fed83 = t262;
    *(uint8_t*)0x7fff001fed82 = t263;
    *(uint8_t*)0x7fff001fed81 = t264;
    *(uint64_t*)0x7fff001fed80 = v3955;

    // 0x140d086cc: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t265;
    *(uint8_t*)0x7fff001fed7e = t266;
    *(uint8_t*)0x7fff001fed7d = t267;
    *(uint8_t*)0x7fff001fed7c = t268;
    *(uint8_t*)0x7fff001fed7b = t269;
    *(uint8_t*)0x7fff001fed7a = t270;
    *(uint8_t*)0x7fff001fed79 = t271;
    *(uint64_t*)0x7fff001fed78 = v3968;

    // 0x140d086da: mov byte ptr [r11 + r9], bl
    *(uint8_t*)0x7fff001fedb0 = 0x0;

    // 0x140d086e5: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d0872f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xb4;
    *(uint8_t*)0x7fff001fedd6 = 0x73;
    *(uint8_t*)0x7fff001fedd5 = 0xee;
    *(uint8_t*)0x7fff001fedd4 = 0x7a;
    *(uint8_t*)0x7fff001fedd3 = 0xc7;
    *(uint8_t*)0x7fff001fedd2 = 0xc8;
    *(uint8_t*)0x7fff001fedd1 = 0xba;
    *(uint64_t*)0x7fff001fedd0 = v4089;

    // 0x140d08869: cmp r9, rax
    *(bytes<0>*)<sym> = 0x22cee57f41b40475;

    // 0x140d08879: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4499;

    // 0x140d08932: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x10;

    // 0x140d08940: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4727;

    // 0x140d0896a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4770;

    // 0x140d089a2: mov qword ptr [r15 + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v4405;

    // 0x140d089c0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb42dd15da13a0166;

    // 0x140d089d5: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4883;

    // 0x140d08a08: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x99;
    *(uint8_t*)0x7fff001fede6 = 0x1d;
    *(uint8_t*)0x7fff001fede5 = 0xa9;
    *(uint8_t*)0x7fff001fede4 = 0x9c;
    *(uint8_t*)0x7fff001fede3 = 0xb5;
    *(uint8_t*)0x7fff001fede2 = 0x35;
    *(uint8_t*)0x7fff001fede1 = 0x44;
    *(uint64_t*)0x7fff001fede0 = v4954;

    // 0x140d08b2b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5296;

    // 0x140d08b66: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5369;

    // 0x140d08b74: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t272;
    *(uint8_t*)0x7fff001fedae = t273;
    *(uint8_t*)0x7fff001fedad = t274;
    *(uint8_t*)0x7fff001fedac = t275;
    *(uint8_t*)0x7fff001fedab = t276;
    *(uint8_t*)0x7fff001fedaa = t277;
    *(uint8_t*)0x7fff001feda9 = t278;
    *(uint64_t*)0x7fff001feda8 = v5400;

    // 0x140d08c60: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5668;

    // 0x140d08cae: cmp rax, rcx
    *(bytes<0>*)<sym> = t279;

    // 0x140d08d1c: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5820;

    // 0x140d08d23: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xb;
    *(uint8_t*)0x7fff001fee26 = 0x54;
    *(uint8_t*)0x7fff001fee25 = 0xf4;
    *(uint8_t*)0x7fff001fee24 = 0x67;
    *(uint8_t*)0x7fff001fee23 = 0xcd;
    *(uint8_t*)0x7fff001fee22 = 0x3;
    *(uint8_t*)0x7fff001fee21 = 0xb6;
    *(uint64_t*)0x7fff001fee20 = v5928;

    // 0x140d08e04: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = 0xb;
    *(uint8_t*)0x7fff001fee46 = 0x54;
    *(uint8_t*)0x7fff001fee45 = 0xf4;
    *(uint8_t*)0x7fff001fee44 = 0x67;
    *(uint8_t*)0x7fff001fee43 = 0xcd;
    *(uint8_t*)0x7fff001fee42 = 0x3;
    *(uint8_t*)0x7fff001fee41 = 0xb6;
    *(uint64_t*)0x7fff001fee40 = v6207;

    // 0x140d08e07: mov qword ptr [r8 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
    *(uint64_t*)0x7fff001fee48 = v6197;

    // 0x140d08e1c: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
    *(uint64_t*)0x7fff001fee70 = v6245;

    // 0x140d08e53: mov qword ptr [r8 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t294;
    *(uint8_t*)0x7fff001feece = t295;
    *(uint8_t*)0x7fff001feecd = t296;
    *(uint8_t*)0x7fff001feecc = t297;
    *(uint8_t*)0x7fff001feecb = t298;
    *(uint8_t*)0x7fff001feeca = t299;
    *(uint8_t*)0x7fff001feec9 = t300;
    *(uint64_t*)0x7fff001feec8 = v6300;

    // 0x140d08e60: mov qword ptr [r8 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v6323;

    // 0x140d08ea8: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
    *(uint64_t*)0x7fff001fef60 = v6416;

    // 0x140d08ee0: cmp rdx, rax
    *(bytes<0>*)<sym> = t308;

    // 0x140d08ee7: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t309;
    *(uint8_t*)0x7fff001fef9e = t310;
    *(uint8_t*)0x7fff001fef9d = t311;
    *(uint8_t*)0x7fff001fef9c = t312;
    *(uint8_t*)0x7fff001fef9b = t313;
    *(uint8_t*)0x7fff001fef9a = t314;
    *(uint8_t*)0x7fff001fef99 = t315;
    *(uint64_t*)0x7fff001fef98 = v5975;

    // 0x140d08eef: cmp r8, rax
    *(bytes<0>*)<sym> = t316;

    // 0x140d08ef2: adc edi, r10d
    *(bytes<0>*)<sym> = t317;

    // 0x140d08f0d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t318;
    *(uint8_t*)0x7fff001fefb6 = t319;
    *(uint8_t*)0x7fff001fefb5 = t320;
    *(uint8_t*)0x7fff001fefb4 = t321;
    *(uint8_t*)0x7fff001fefb3 = t322;
    *(uint8_t*)0x7fff001fefb2 = t323;
    *(uint8_t*)0x7fff001fefb1 = t324;
    *(uint64_t*)0x7fff001fefb0 = v6547;

    // 0x140d08f71: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x8d;
    *(uint8_t*)0x7fff001fefde = 0x2e;
    *(uint8_t*)0x7fff001fefdd = 0x15;
    *(uint8_t*)0x7fff001fefdc = 0x2f;
    *(uint8_t*)0x7fff001fefdb = 0x3b;
    *(uint8_t*)0x7fff001fefda = 0x4c;
    *(uint8_t*)0x7fff001fefd9 = 0xc4;
    *(uint64_t*)0x7fff001fefd8 = v6648;

    // 0x140419b6b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x9b;
    *(uint64_t*)0x7fff001fee38 = 0x140419b70;

    // 0x140419b78: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x9b;
    *(uint64_t*)0x7fff001feff8 = 0x140419b7c;

    // 0xb473ee7ac7c8d2d9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xac;
```

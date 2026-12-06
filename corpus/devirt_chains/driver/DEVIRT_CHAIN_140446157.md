# Devirtualized pseudocode — chain driver_140446157

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140446157` |
| seed | `0x8dd69a5aaa744b24` |
| insns_emulated | `4000` |
| expected_insns | `1058` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25c48` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1039 |
| raw mem_writes | 6909 |
| stmts after lifting | 7948 |
| constant-only writes before fold | 7105 |
| constant-only writes after fold  | 7105 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 6454 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25c4a
```

## CSE common sub-expressions

```
    t1 = (v4465 - v4467)
    t2 = (v4458 + v4469)
    t3 = (v4485 + v4477)
    t4 = (v4560 + v4469)
    t5 = (v4577 + v4569)
    t6 = (v4229 - v4501)
    t7 = (v4650 + v4641)
    t8 = (v4666 + v4658)
    t9 = (v5018 ^ v5016)
   t10 = (v5020 * v5016)
   t11 = (v5031 >> 0x3c)
   t12 = (v5040 >> 0x20)
   t13 = (v5042 >> (zext<64>(extract<7:0>(v5033)) & 0x3f))
   t14 = (v5058 ^ v5056)
   t15 = (v5060 * v5056)
   t16 = (v5071 >> 0x3c)
   t17 = (v5080 >> 0x20)
   t18 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t19 = (v5049 ^ v5027)
   t20 = (v5096 * v5016)
   t21 = (v5089 ^ v5067)
   t22 = (v5107 * v5056)
   t23 = (v5114 ^ v5103)
   t24 = (v5125 ^ v5118)
   t25 = (v5136 ^ v5134)
   t26 = (v5138 * v5134)
   t27 = (v5149 >> 0x3c)
   t28 = (v5158 >> 0x20)
   t29 = (v5160 >> (zext<64>(extract<7:0>(v5151)) & 0x3f))
   t30 = (v5167 ^ v5145)
   t31 = (v5174 * v5134)
   t32 = (v5181 ^ v5103)
   t33 = (v5192 ^ v5185)
   t34 = (v5194 | v5127)
   t35 = concat(extract<63:8>(v5127), ((v5295 == 1) ? 0x1 : 0x0))
   t36 = (v5301 ^ v5299)
   t37 = (v5303 * v5299)
   t38 = (v5314 >> 0x3c)
   t39 = (v5323 >> 0x20)
   t40 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
   t41 = (v5332 ^ v5310)
   t42 = (v5339 * v5299)
   t43 = (v5346 ^ v5103)
   t44 = concat(0x0, ((v5379 == 1) ? 0x1 : 0x0))
   t45 = (v5387 ^ v5385)
   t46 = (v5389 * v5385)
   t47 = (v5400 >> 0x3c)
   t48 = (v5409 >> 0x20)
   t49 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
   t50 = (v5418 ^ v5396)
   t51 = (v5445 * v5385)
   t52 = (v5458 ^ v5456)
   t53 = (v5460 * v5456)
   t54 = (v5471 >> 0x3c)
   t55 = (v5480 >> 0x20)
   t56 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
   t57 = (v5452 ^ v5103)
   t58 = (v5489 ^ v5467)
   t59 = (v5514 * v5456)
   t60 = (v5527 ^ v5525)
   t61 = (v5529 * v5525)
   t62 = (v5540 >> 0x3c)
   t63 = (v5549 >> 0x20)
   t64 = (v5551 >> (zext<64>(extract<7:0>(v5542)) & 0x3f))
   t65 = (v5558 ^ v5536)
   t66 = (v5565 * v5525)
   t67 = (v5521 ^ v5572)
   t68 = (v5583 ^ v5576)
   t69 = (v5594 ^ v5592)
   t70 = (v5596 * v5592)
   t71 = (v5607 >> 0x3c)
   t72 = (v5616 >> 0x20)
   t73 = (v5618 >> (zext<64>(extract<7:0>(v5609)) & 0x3f))
   t74 = (v5625 ^ v5603)
   t75 = (v5632 * v5592)
   t76 = (v5639 ^ v5572)
   t77 = (v5650 ^ v5643)
   t78 = (v5667 + v5496)
   t79 = (v5652 | v5585)
   t80 = concat(extract<63:8>(v5585), ((v5740 == 1) ? 0x1 : 0x0))
   t81 = concat(extract<63:8>(v5585), 0x0)
   t82 = (v5753 ^ v5751)
   t83 = (v5755 * v5751)
   t84 = (v5766 >> 0x3c)
   t85 = (v5775 >> 0x20)
   t86 = (v5777 >> (zext<64>(extract<7:0>(v5768)) & 0x3f))
   t87 = (v5784 ^ v5762)
   t88 = (v5791 * v5751)
   t89 = (v5798 ^ v5572)
   t90 = concat(0x0, ((v5824 == 1) ? 0x1 : 0x0))
   t91 = (v4244 ^ v5836)
   t92 = (v5838 * v5836)
   t93 = (v5849 >> 0x3c)
   t94 = (v5858 >> 0x20)
   t95 = (v5860 >> (zext<64>(extract<7:0>(v5851)) & 0x3f))
   t96 = (v5867 ^ v5845)
   t97 = (v5894 * v5836)
   t98 = (v5901 ^ v5572)
   t99 = (v5933 + v5925)
  t100 = (v6737 - v6601)
  t101 = -(v6601)
  t102 = (v6906 + v7297)
  t103 = (v7297 & 0xffffffffffffff00)
  t104 = (v7320 * v7312)
  t105 = (v7326 * v7312)
  t106 = (v7322 + v6906)
  t107 = (v7328 + v6906)
  t108 = (v7332 - v7301)
  t109 = (v7340 - v7301)
  t110 = (v7301 + v6886)
  t111 = (v7392 + v7384)
  t112 = (v7640 - v7579)
  t113 = (v7642 + v7650)
  t114 = (v7683 + v7581)
  t115 = (v7719 - v7712)
  t116 = (v7729 + v7721)
  t117 = (v7745 + v7739)
  t118 = (v7884 + v5496)
  t119 = (v8091 + v5905)
  t120 = (v8426 * v8424)
  t121 = (v8432 >> 0x20)
  t122 = (v8441 >> 0x3c)
  t123 = (v8434 >> (zext<64>(extract<7:0>(v8443)) & 0x3f))
  t124 = (v8450 ^ v8428)
  t125 = (v8459 * v8424)
  t126 = (v8466 ^ v8420)
  t127 = (v8491 * v8470)
  t128 = -(v8493)
  t129 = (v8509 * v8470)
  t130 = (v8515 ^ v8420)
  t131 = (v8517 ^ v8511)
  t132 = (v8531 * v8470)
  t133 = (v8537 - v8533)
  t134 = extract<63:56>(v2048)
  t135 = extract<55:48>(v2048)
  t136 = extract<47:40>(v2048)
  t137 = extract<39:32>(v2048)
  t138 = extract<31:24>(v2048)
  t139 = extract<23:16>(v2048)
  t140 = extract<15:8>(v2048)
  t141 = extract<63:56>(v2050)
  t142 = extract<55:48>(v2050)
  t143 = extract<47:40>(v2050)
  t144 = extract<39:32>(v2050)
  t145 = extract<31:24>(v2050)
  t146 = extract<23:16>(v2050)
  t147 = extract<15:8>(v2050)
  t148 = extract<63:56>(v2054)
  t149 = extract<55:48>(v2054)
  t150 = extract<47:40>(v2054)
  t151 = extract<39:32>(v2054)
  t152 = extract<31:24>(v2054)
  t153 = extract<23:16>(v2054)
  t154 = extract<15:8>(v2054)
  t155 = extract<63:56>(v2058)
  t156 = extract<55:48>(v2058)
  t157 = extract<47:40>(v2058)
  t158 = extract<39:32>(v2058)
  t159 = extract<31:24>(v2058)
  t160 = extract<23:16>(v2058)
  t161 = extract<15:8>(v2058)
  t162 = extract<63:56>(v2056)
  t163 = extract<55:48>(v2056)
  t164 = extract<47:40>(v2056)
  t165 = extract<39:32>(v2056)
  t166 = extract<31:24>(v2056)
  t167 = extract<23:16>(v2056)
  t168 = extract<15:8>(v2056)
  t169 = extract<63:56>(v2051)
  t170 = extract<55:48>(v2051)
  t171 = extract<47:40>(v2051)
  t172 = extract<39:32>(v2051)
  t173 = extract<31:24>(v2051)
  t174 = extract<23:16>(v2051)
  t175 = extract<15:8>(v2051)
  t176 = extract<63:56>(v2053)
  t177 = extract<55:48>(v2053)
  t178 = extract<47:40>(v2053)
  t179 = extract<39:32>(v2053)
  t180 = extract<31:24>(v2053)
  t181 = extract<23:16>(v2053)
  t182 = extract<15:8>(v2053)
  t183 = extract<63:56>(v2055)
  t184 = extract<55:48>(v2055)
  t185 = extract<47:40>(v2055)
  t186 = extract<39:32>(v2055)
  t187 = extract<31:24>(v2055)
  t188 = extract<23:16>(v2055)
  t189 = extract<15:8>(v2055)
  t190 = extract<63:56>(v2057)
  t191 = extract<55:48>(v2057)
  t192 = extract<47:40>(v2057)
  t193 = extract<39:32>(v2057)
  t194 = extract<31:24>(v2057)
  t195 = extract<23:16>(v2057)
  t196 = extract<15:8>(v2057)
  t197 = extract<63:56>(v2403)
  t198 = extract<55:48>(v2403)
  t199 = extract<47:40>(v2403)
  t200 = extract<39:32>(v2403)
  t201 = extract<31:24>(v2403)
  t202 = extract<23:16>(v2403)
  t203 = extract<15:8>(v2403)
  t204 = extract<63:56>(v2059)
  t205 = extract<55:48>(v2059)
  t206 = extract<47:40>(v2059)
  t207 = extract<39:32>(v2059)
  t208 = extract<31:24>(v2059)
  t209 = extract<23:16>(v2059)
  t210 = extract<15:8>(v2059)
  t211 = extract<63:56>(v2049)
  t212 = extract<55:48>(v2049)
  t213 = extract<47:40>(v2049)
  t214 = extract<39:32>(v2049)
  t215 = extract<31:24>(v2049)
  t216 = extract<23:16>(v2049)
  t217 = extract<15:8>(v2049)
  t218 = extract<63:56>(v4151)
  t219 = extract<55:48>(v4151)
  t220 = extract<47:40>(v4151)
  t221 = extract<39:32>(v4151)
  t222 = extract<31:24>(v4151)
  t223 = extract<23:16>(v4151)
  t224 = extract<15:8>(v4151)
  t225 = extract<63:56>(v4164)
  t226 = extract<55:48>(v4164)
  t227 = extract<47:40>(v4164)
  t228 = extract<39:32>(v4164)
  t229 = extract<31:24>(v4164)
  t230 = extract<23:16>(v4164)
  t231 = extract<15:8>(v4164)
  t232 = extract<63:56>(v4177)
  t233 = extract<55:48>(v4177)
  t234 = extract<47:40>(v4177)
  t235 = extract<39:32>(v4177)
  t236 = extract<31:24>(v4177)
  t237 = extract<23:16>(v4177)
  t238 = extract<15:8>(v4177)
  t239 = extract<63:56>(v4190)
  t240 = extract<55:48>(v4190)
  t241 = extract<47:40>(v4190)
  t242 = extract<39:32>(v4190)
  t243 = extract<31:24>(v4190)
  t244 = extract<23:16>(v4190)
  t245 = extract<15:8>(v4190)
  t246 = extract<63:56>(v4203)
  t247 = extract<55:48>(v4203)
  t248 = extract<47:40>(v4203)
  t249 = extract<39:32>(v4203)
  t250 = extract<31:24>(v4203)
  t251 = extract<23:16>(v4203)
  t252 = extract<15:8>(v4203)
  t253 = extract<63:56>(v4216)
  t254 = extract<55:48>(v4216)
  t255 = extract<47:40>(v4216)
  t256 = extract<39:32>(v4216)
  t257 = extract<31:24>(v4216)
  t258 = extract<23:16>(v4216)
  t259 = extract<15:8>(v4216)
  t260 = extract<63:56>(v4231)
  t261 = extract<55:48>(v4231)
  t262 = extract<47:40>(v4231)
  t263 = extract<39:32>(v4231)
  t264 = extract<31:24>(v4231)
  t265 = extract<23:16>(v4231)
  t266 = extract<15:8>(v4231)
  t267 = extract<63:56>(v4246)
  t268 = extract<55:48>(v4246)
  t269 = extract<47:40>(v4246)
  t270 = extract<39:32>(v4246)
  t271 = extract<31:24>(v4246)
  t272 = extract<23:16>(v4246)
  t273 = extract<15:8>(v4246)
  t274 = (v5357 - v5364)
  t275 = extract<63:56>(v5496)
  t276 = extract<55:48>(v5496)
  t277 = extract<47:40>(v5496)
  t278 = extract<39:32>(v5496)
  t279 = extract<31:24>(v5496)
  t280 = extract<23:16>(v5496)
  t281 = extract<15:8>(v5496)
  t282 = (v5802 - v5809)
  t283 = extract<63:56>(v5905)
  t284 = extract<55:48>(v5905)
  t285 = extract<47:40>(v5905)
  t286 = extract<39:32>(v5905)
  t287 = extract<31:24>(v5905)
  t288 = extract<23:16>(v5905)
  t289 = extract<15:8>(v5905)
  t290 = extract<63:56>(v6882)
  t291 = extract<55:48>(v6882)
  t292 = extract<47:40>(v6882)
  t293 = extract<39:32>(v6882)
  t294 = extract<31:24>(v6882)
  t295 = extract<23:16>(v6882)
  t296 = extract<15:8>(v6882)
  t297 = extract<63:56>(v7408)
  t298 = extract<55:48>(v7408)
  t299 = extract<47:40>(v7408)
  t300 = extract<39:32>(v7408)
  t301 = extract<31:24>(v7408)
  t302 = extract<23:16>(v7408)
  t303 = extract<15:8>(v7408)
  t304 = extract<63:56>(v7689)
  t305 = extract<55:48>(v7689)
  t306 = extract<47:40>(v7689)
  t307 = extract<39:32>(v7689)
  t308 = extract<31:24>(v7689)
  t309 = extract<23:16>(v7689)
  t310 = extract<15:8>(v7689)
  t311 = extract<63:56>(v7753)
  t312 = extract<55:48>(v7753)
  t313 = extract<47:40>(v7753)
  t314 = extract<39:32>(v7753)
  t315 = extract<31:24>(v7753)
  t316 = extract<23:16>(v7753)
  t317 = extract<15:8>(v7753)
  t318 = extract<63:56>(v8099)
  t319 = extract<55:48>(v8099)
  t320 = extract<47:40>(v8099)
  t321 = extract<39:32>(v8099)
  t322 = extract<31:24>(v8099)
  t323 = extract<23:16>(v8099)
  t324 = extract<15:8>(v8099)
  t325 = extract<63:56>(v8298)
  t326 = extract<55:48>(v8298)
  t327 = extract<47:40>(v8298)
  t328 = extract<39:32>(v8298)
  t329 = extract<31:24>(v8298)
  t330 = extract<23:16>(v8298)
  t331 = extract<15:8>(v8298)
  t332 = extract<63:56>(v8306)
  t333 = extract<55:48>(v8306)
  t334 = extract<47:40>(v8306)
  t335 = extract<39:32>(v8306)
  t336 = extract<31:24>(v8306)
  t337 = extract<23:16>(v8306)
  t338 = extract<15:8>(v8306)
  t339 = extract<63:56>(v8338)
  t340 = extract<55:48>(v8338)
  t341 = extract<47:40>(v8338)
  t342 = extract<39:32>(v8338)
  t343 = extract<31:24>(v8338)
  t344 = extract<23:16>(v8338)
  t345 = extract<15:8>(v8338)
  t346 = extract<63:56>(v8336)
  t347 = extract<55:48>(v8336)
  t348 = extract<47:40>(v8336)
  t349 = extract<39:32>(v8336)
  t350 = extract<31:24>(v8336)
  t351 = extract<23:16>(v8336)
  t352 = extract<15:8>(v8336)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14133bd30: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413ba548: mov rbp, rsp
    rbp = v2770;

    // 0x1413ba552: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x1413ba561: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1413ba569: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1413ba583: mov rdx, rax
    rdx = v2820;

    // 0x1413ba5a5: mov r8, rdx
    r8 = v2827;

    // 0x1413ba5d4: sub rax, rcx
    rax = v2919;

    // 0x1413ba5de: add r9, rcx
    r9 = v2939;

    // 0x1413ba5e1: add r9, rax
    r9 = v2947;

    // 0x1413ba5e8: mov rsi, rdi
    rsi = v2805;

    // 0x1413ba5f9: mov rax, rsi
    rax = v2976;

    // 0x1413ba5ff: mov rcx, rax
    rcx = v2987;

    // 0x1413ba614: mov rdx, rdi
    rdx = v2805;

    // 0x1413ba630: mov rsi, rax
    rsi = v3045;

    // 0x1413ba656: add rsi, rcx
    rsi = v2992;

    // 0x1413ba68e: mov rcx, rsi
    rcx = v3091;

    // 0x1413ba69b: mov rax, rsi
    rax = v3091;

    // 0x1413ba6ce: mov r13, rsi
    r13 = v3091;

    // 0x1413ba72b: mov rax, rdi
    rax = v3071;

    // 0x1413ba72e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x1413ba738: sub rax, r10
    rax = v3480;

    // 0x1413ba73e: mov rbx, qword ptr [rbp - 8]
    rbx = v2885;

    // 0x1413ba75d: sub rdi, r10
    rdi = v3529;

    // 0x1413ba763: add r11, r10
    r11 = v3545;

    // 0x1413ba766: sub rdi, rax
    rdi = v3537;

    // 0x1413ba769: add r11, rax
    r11 = v3553;

    // 0x1413ba770: mov r9, rsi
    r9 = v3527;

    // 0x1413ba777: add r11, rdi
    r11 = v3569;

    // 0x1413ba78b: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x1413ba78f: mov rcx, qword ptr [rax + 0xa8]
    rcx = v2315;

    // 0x1413ba7b5: add rax, rsi
    rax = v3615;

    // 0x1413ba7e9: sub r8, rsi
    r8 = v3706;

    // 0x1413ba825: sub r8, rsi
    r8 = v3776;

    // 0x1413ba828: add rax, rsi
    rax = v3784;

    // 0x1413ba82b: sub r8, rdi
    r8 = v3792;

    // 0x1413ba82e: add rax, rdi
    rax = v3800;

    // 0x1413ba835: add rax, r8
    rax = v3816;

    // 0x1413ba86b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2805;

    // 0x1413ba86f: mov rdi, rdx
    rdi = v3885;

    // 0x1413ba875: mov r8, rdx
    r8 = v3885;

    // 0x1413ba886: mov r10, r12
    r10 = v3912;

    // 0x1413ba894: add r10, rsi
    r10 = v3925;

    // 0x1413ba89e: mov r11, rbx
    r11 = v3937;

    // 0x1413ba8a5: add r11, r10
    r11 = v3929;

    // 0x1413ba8b5: add r9, r9
    r9 = v3960;

    // 0x1413ba8c2: add r14, r11
    r14 = v3975;

    // 0x1413ba8c5: mov r13, r14
    r13 = v3977;

    // 0x1413ba8c8: sub r14, r9
    r14 = v3977;

    // 0x1413ba91d: mov rdx, r9
    rdx = v4086;

    // 0x1413ba931: mov r9, qword ptr [rbp - 0x58]
    r9 = v2673;

    // 0x1413ba935: mov rsi, qword ptr [r9]
    rsi = v2710;

    // 0x1413ba93c: mov rsi, qword ptr [r9 + 8]
    rsi = v2048;

    // 0x1413ba944: mov rsi, qword ptr [r9 + 0x30]
    rsi = v2050;

    // 0x1413ba94f: mov rsi, qword ptr [r9 + 0x88]
    rsi = v2058;

    // 0x1413ba95d: mov rsi, qword ptr [r9 + 0xe8]
    rsi = v2051;

    // 0x1413ba96b: mov rsi, qword ptr [r9 + 0xf8]
    rsi = v2053;

    // 0x1413ba979: mov rsi, qword ptr [r9 + 0x100]
    rsi = v2055;

    // 0x1413ba987: mov rsi, qword ptr [r9 + 0x120]
    rsi = v2057;

    // 0x1413ba98e: mov r10, qword ptr [r9 + 0x150]
    r10 = v2403;

    // 0x1413ba99c: mov r10, qword ptr [r9 + 0x158]
    r10 = v2059;

    // 0x1413ba9a3: mov rbx, qword ptr [r9 + 0x170]
    rbx = v2049;

    // 0x1413ba9bb: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2955;

    // 0x1413ba9d4: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3594;

    // 0x1413baa22: add rcx, r15
    rcx = v4385;

    // 0x1413baa47: add rdx, rdi
    rdx = v4421;

    // 0x1413baa62: mov r14, qword ptr [rbp - 0x50]
    r14 = v2807;

    // 0x1413baa69: mov rcx, rsi
    rcx = v4229;

    // 0x1413baa73: sub rcx, r15
    rcx = t1;

    // 0x1413baa76: add rax, rcx
    rax = t2;

    // 0x1413baa83: add rdx, rax
    rdx = t3;

    // 0x1413baa86: mov r9, qword ptr [rbp - 0x20]
    r9 = v2827;

    // 0x1413baa95: mov rax, r11
    rax = v4501;

    // 0x1413baa9b: mov rdi, rax
    rdi = v4505;

    // 0x1413baa9e: sub rdi, rdx
    rdi = v4513;

    // 0x1413baaa1: add rdx, r15
    rdx = v4467;

    // 0x1413baaa4: mov r13, qword ptr [rbp - 8]
    r13 = v2885;

    // 0x1413baac8: mov rdi, r14
    rdi = v4456;

    // 0x1413baacb: add rdx, rcx
    rdx = t4;

    // 0x1413baad8: add rcx, rdx
    rcx = t5;

    // 0x1413baadf: mov r14, r9
    r14 = v4495;

    // 0x1413baae2: add r15, rcx
    r15 = v4467;

    // 0x1413baae5: sub rax, rcx
    rax = v4505;

    // 0x1413baaec: mov rdx, rdi
    rdx = v4567;

    // 0x1413bab0e: mov r15, rdi
    r15 = v4567;

    // 0x1413bab11: sub rsi, r11
    rsi = t6;

    // 0x1413bab14: add rsi, rax
    rsi = t7;

    // 0x1413bab21: add rax, rsi
    rax = t8;

    // 0x1413bab2e: mov rdi, rbx
    rdi = v4280;

    // 0x1413bab31: xor rdi, rsi
    rdi = v4676;

    // 0x1413bab38: mov rcx, rdi
    rcx = v4687;

    // 0x1413bab3f: mov rdx, rdi
    rdx = v4687;

    // 0x1413bab53: mov r9, rbx
    r9 = v4280;

    // 0x1413bab56: xor r9, r8
    r9 = v4716;

    // 0x1413bab5d: mov rcx, r9
    rcx = v4727;

    // 0x1413bab64: mov r11, r9
    r11 = v4727;

    // 0x1413bab9a: mov r8, rbx
    r8 = v4280;

    // 0x1413bab9d: xor r8, rsi
    r8 = v4794;

    // 0x1413baba4: mov rcx, r8
    rcx = v4816;

    // 0x1413babab: mov r9, r8
    r9 = v4816;

    // 0x1413babec: mov r8, rbx
    r8 = v4280;

    // 0x1413babef: xor r8, rdi
    r8 = v4914;

    // 0x1413babf6: mov rcx, r8
    rcx = v4925;

    // 0x1413babfd: mov r9, r8
    r9 = v4925;

    // 0x1413bac2c: mov rbx, rcx
    rbx = v4996;

    // 0x1413bac40: mov rdi, r10
    rdi = v4244;

    // 0x1413bac43: xor rdi, rsi
    rdi = t9;

    // 0x1413bac46: imul rdi, rsi
    rdi = t10;

    // 0x1413bac4a: mov rcx, rdi
    rcx = v5027;

    // 0x1413bac4d: shr rcx, 0x3c
    rcx = t11;

    // 0x1413bac51: mov rdx, rdi
    rdx = v5027;

    // 0x1413bac54: shr rdx, 0x20
    rdx = t12;

    // 0x1413bac58: shr rdx, cl
    rdx = t13;

    // 0x1413bac65: mov r9, r10
    r9 = v4244;

    // 0x1413bac68: xor r9, r8
    r9 = t14;

    // 0x1413bac6b: imul r9, r8
    r9 = t15;

    // 0x1413bac6f: mov rcx, r9
    rcx = v5067;

    // 0x1413bac72: shr rcx, 0x3c
    rcx = t16;

    // 0x1413bac76: mov r11, r9
    r11 = v5067;

    // 0x1413bac79: shr r11, 0x20
    r11 = t17;

    // 0x1413bac7d: shr r11, cl
    r11 = t18;

    // 0x1413bac80: xor rdx, rdi
    rdx = t19;

    // 0x1413bac83: imul rdx, rsi
    rdx = t20;

    // 0x1413bac87: xor r11, r9
    r11 = t21;

    // 0x1413bac8a: imul r11, r8
    r11 = t22;

    // 0x1413bac8e: xor r11, rdx
    r11 = t23;

    // 0x1413bac9b: xor rdi, r11
    rdi = t24;

    // 0x1413baca8: mov r8, r10
    r8 = v4244;

    // 0x1413bacab: xor r8, rsi
    r8 = t25;

    // 0x1413bacae: imul r8, rsi
    r8 = t26;

    // 0x1413bacb2: mov rcx, r8
    rcx = v5145;

    // 0x1413bacb5: shr rcx, 0x3c
    rcx = t27;

    // 0x1413bacb9: mov r9, r8
    r9 = v5145;

    // 0x1413bacbc: shr r9, 0x20
    r9 = t28;

    // 0x1413bacc0: shr r9, cl
    r9 = t29;

    // 0x1413bacc3: xor r9, r8
    r9 = t30;

    // 0x1413bacc6: imul r9, rsi
    r9 = t31;

    // 0x1413bacca: xor r9, rdx
    r9 = t32;

    // 0x1413bacd7: xor rcx, r9
    rcx = t33;

    // 0x1413bacda: or rbx, r14
    rbx = v4591;

    // 0x1413baceb: mov r12, rbx
    r12 = v5201;

    // 0x1413bacf2: mov r11, r15
    r11 = v4648;

    // 0x1413bad23: add rax, rsi
    rax = v5265;

    // 0x1413bad2e: or rcx, rdi
    rcx = t34;

    // 0x1413bad31: sete dil
    rdi = t35;

    // 0x1413bad3f: mov r14, r10
    r14 = v4244;

    // 0x1413bad42: xor r14, r9
    r14 = t36;

    // 0x1413bad45: imul r14, r9
    r14 = t37;

    // 0x1413bad49: mov rcx, r14
    rcx = v5310;

    // 0x1413bad4c: shr rcx, 0x3c
    rcx = t38;

    // 0x1413bad50: mov r15, r14
    r15 = v5310;

    // 0x1413bad53: shr r15, 0x20
    r15 = t39;

    // 0x1413bad57: shr r15, cl
    r15 = t40;

    // 0x1413bad5a: xor r15, r14
    r15 = t41;

    // 0x1413bad5d: imul r15, r9
    r15 = t42;

    // 0x1413bad64: xor r15, rdx
    r15 = t43;

    // 0x1413bad76: sete dil
    rdi = t44;

    // 0x1413bad7a: mov r8, rdi
    r8 = v5381;

    // 0x1413bad87: mov r9, r10
    r9 = v4244;

    // 0x1413bad8a: xor r9, rdi
    r9 = t45;

    // 0x1413bad8d: imul r9, rdi
    r9 = t46;

    // 0x1413bad91: mov rcx, r9
    rcx = v5396;

    // 0x1413bad94: shr rcx, 0x3c
    rcx = t47;

    // 0x1413bad98: mov rbx, r9
    rbx = v5396;

    // 0x1413bad9b: shr rbx, 0x20
    rbx = t48;

    // 0x1413bad9f: shr rbx, cl
    rbx = t49;

    // 0x1413badad: xor rbx, r9
    rbx = t50;

    // 0x1413badb0: imul rbx, rdi
    rbx = t51;

    // 0x1413badbe: mov r14, r10
    r14 = v4244;

    // 0x1413badc1: xor r14, r9
    r14 = t52;

    // 0x1413badc4: imul r14, r9
    r14 = t53;

    // 0x1413badc8: mov rcx, r14
    rcx = v5467;

    // 0x1413badcb: shr rcx, 0x3c
    rcx = t54;

    // 0x1413badcf: mov rdi, r14
    rdi = v5467;

    // 0x1413badd2: shr rdi, 0x20
    rdi = t55;

    // 0x1413badd6: shr rdi, cl
    rdi = t56;

    // 0x1413badd9: xor rbx, rdx
    rbx = t57;

    // 0x1413bade3: xor rdi, r14
    rdi = t58;

    // 0x1413bade6: imul rdi, r9
    rdi = t59;

    // 0x1413badf4: mov r14, r10
    r14 = v4244;

    // 0x1413badf7: xor r14, r9
    r14 = t60;

    // 0x1413badfa: imul r14, r9
    r14 = t61;

    // 0x1413badfe: mov rcx, r14
    rcx = v5536;

    // 0x1413bae01: shr rcx, 0x3c
    rcx = t62;

    // 0x1413bae05: mov rdx, r14
    rdx = v5536;

    // 0x1413bae08: shr rdx, 0x20
    rdx = t63;

    // 0x1413bae0c: shr rdx, cl
    rdx = t64;

    // 0x1413bae0f: xor rdx, r14
    rdx = t65;

    // 0x1413bae12: imul rdx, r9
    rdx = t66;

    // 0x1413bae16: xor rdi, rdx
    rdi = t67;

    // 0x1413bae23: xor r9, rdi
    r9 = t68;

    // 0x1413bae30: mov r14, r10
    r14 = v4244;

    // 0x1413bae33: xor r14, rdi
    r14 = t69;

    // 0x1413bae36: imul r14, rdi
    r14 = t70;

    // 0x1413bae3a: mov rcx, r14
    rcx = v5603;

    // 0x1413bae3d: shr rcx, 0x3c
    rcx = t71;

    // 0x1413bae41: mov r15, r14
    r15 = v5603;

    // 0x1413bae44: shr r15, 0x20
    r15 = t72;

    // 0x1413bae48: shr r15, cl
    r15 = t73;

    // 0x1413bae4b: xor r15, r14
    r15 = t74;

    // 0x1413bae4e: imul r15, rdi
    r15 = t75;

    // 0x1413bae52: xor r15, rdx
    r15 = t76;

    // 0x1413bae5f: xor rcx, r15
    rcx = t77;

    // 0x1413bae62: sub rsi, rax
    rsi = v5261;

    // 0x1413bae6f: add r15, rbx
    r15 = t78;

    // 0x1413bae72: add r15, rsi
    r15 = v5669;

    // 0x1413bae7c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3527;

    // 0x1413bae83: sub rsi, r15
    rsi = v5659;

    // 0x1413bae90: add r11, rsi
    r11 = v5708;

    // 0x1413baea2: or rcx, r9
    rcx = t79;

    // 0x1413baea5: sete r9b
    r9 = t80;

    // 0x1413baea9: and r9b, dil
    r9 = t81;

    // 0x1413baeb6: mov rbx, r10
    rbx = v4244;

    // 0x1413baeb9: xor rbx, r14
    rbx = t82;

    // 0x1413baebc: imul rbx, r14
    rbx = t83;

    // 0x1413baec0: mov rcx, rbx
    rcx = v5762;

    // 0x1413baec3: shr rcx, 0x3c
    rcx = t84;

    // 0x1413baec7: mov r13, rbx
    r13 = v5762;

    // 0x1413baeca: shr r13, 0x20
    r13 = t85;

    // 0x1413baece: shr r13, cl
    r13 = t86;

    // 0x1413baed1: xor r13, rbx
    r13 = t87;

    // 0x1413baed4: imul r13, r14
    r13 = t88;

    // 0x1413baed8: xor r13, rdx
    r13 = t89;

    // 0x1413baef1: mov rax, qword ptr [rbp - 0x28]
    rax = v4872;

    // 0x1413baefa: sete bl
    rbx = t90;

    // 0x1413baefd: mov r8, rbx
    r8 = v5832;

    // 0x1413baf0a: xor r10, rax
    r10 = t91;

    // 0x1413baf0d: imul r10, rax
    r10 = t92;

    // 0x1413baf11: mov rcx, r10
    rcx = v5845;

    // 0x1413baf14: shr rcx, 0x3c
    rcx = t93;

    // 0x1413baf18: mov rdi, r10
    rdi = v5845;

    // 0x1413baf1b: shr rdi, 0x20
    rdi = t94;

    // 0x1413baf1f: shr rdi, cl
    rdi = t95;

    // 0x1413baf2d: xor rdi, r10
    rdi = t96;

    // 0x1413baf30: imul rdi, rax
    rdi = t97;

    // 0x1413baf34: xor rdi, rdx
    rdi = t98;

    // 0x1413baf3e: lea rax, [rsi + rdi]
    rax = v5905;

    // 0x1413baf42: sub rax, r11
    rax = v5923;

    // 0x1413baf4f: add rbx, rax
    rbx = t99;

    // 0x1413baf5e: mov r9, rsi
    r9 = v5700;

    // 0x1413baf61: sub r9, rax
    r9 = v5960;

    // 0x1413baf6e: mov rdi, r13
    rdi = v5830;

    // 0x1413baf71: mov r14, r13
    r14 = v5830;

    // 0x1413baf74: xor r14, r10
    r14 = v5970;

    // 0x1413baf7b: mov rcx, r14
    rcx = v5983;

    // 0x1413baf82: mov rax, r14
    rax = v5983;

    // 0x1413baf96: add r8, r9
    r8 = v6012;

    // 0x1413bafaa: mov r14, r13
    r14 = v5830;

    // 0x1413bafad: xor r14, r10
    r14 = v6033;

    // 0x1413bafb4: mov rcx, r14
    rcx = v6044;

    // 0x1413bafbb: mov r9, r14
    r9 = v6044;

    // 0x1413bafd9: mov r14, r13
    r14 = v5830;

    // 0x1413bafdc: xor r14, r10
    r14 = v6091;

    // 0x1413bafe3: mov rcx, r14
    rcx = v6102;

    // 0x1413bafea: mov r13, r14
    r13 = v6102;

    // 0x1413bb018: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2807;

    // 0x1413bb01f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3753;

    // 0x1413bb032: or r9, rcx
    r9 = v6133;

    // 0x1413bb043: mov r14, rdi
    r14 = v5972;

    // 0x1413bb04d: xor r14, r9
    r14 = v6206;

    // 0x1413bb054: mov rcx, r14
    rcx = v6228;

    // 0x1413bb05b: mov r10, r14
    r10 = v6228;

    // 0x1413bb084: mov r14, rdx
    r14 = v6299;

    // 0x1413bb091: xor rdi, r10
    rdi = v6303;

    // 0x1413bb098: mov rcx, rdi
    rcx = v6312;

    // 0x1413bb09f: mov rdx, rdi
    rdx = v6312;

    // 0x1413bb0be: add rsi, rdx
    rsi = v6361;

    // 0x1413bb0c1: sub rsi, r11
    rsi = v6379;

    // 0x1413bb0c4: sub rsi, rbx
    rsi = v6387;

    // 0x1413bb0c7: sub rsi, r8
    rsi = v6395;

    // 0x1413bb0d7: add r12, qword ptr [rbp - 0x48]
    r12 = v4138;

    // 0x1413bb0db: add r12, qword ptr [rbp - 0x68]
    r12 = v6421;

    // 0x1413bb0df: add r12, r15
    r12 = v6429;

    // 0x1413bb0e2: add r12, qword ptr [rbp - 0x60]
    r12 = v6437;

    // 0x1413bb0e6: add r12, r8
    r12 = v6445;

    // 0x1413bb0fa: mov r15, r14
    r15 = v6343;

    // 0x1413bb0fd: add rcx, rax
    rcx = v6463;

    // 0x1413bb100: mov r13, rcx
    r13 = v6477;

    // 0x1413bb107: mov r12, qword ptr [rbp - 0x50]
    r12 = v2807;

    // 0x1413bb114: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4263;

    // 0x1413bb11e: mov r8, qword ptr [rbp - 0x80]
    r8 = v4151;

    // 0x1413bb122: sub r8, rdx
    r8 = v6526;

    // 0x1413bb125: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5201;

    // 0x1413bb129: mov rcx, rdi
    rcx = v6536;

    // 0x1413bb13d: add rdx, rcx
    rdx = v6540;

    // 0x1413bb140: sub rsi, rdx
    rsi = v6546;

    // 0x1413bb150: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5231;

    // 0x1413bb15b: add rcx, rax
    rcx = v6581;

    // 0x1413bb15e: sub r8, rcx
    r8 = v6528;

    // 0x1413bb161: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4203;

    // 0x1413bb168: mov rcx, rsi
    rcx = v6601;

    // 0x1413bb16b: sub rcx, rdx
    rcx = v6603;

    // 0x1413bb16e: sub rcx, rax
    rcx = v6605;

    // 0x1413bb171: add rax, rdx
    rax = v6553;

    // 0x1413bb174: mov rdx, r8
    rdx = v6593;

    // 0x1413bb177: mov r11, qword ptr [rbp - 8]
    r11 = v5427;

    // 0x1413bb17f: sub rcx, rdx
    rcx = v6613;

    // 0x1413bb182: sub r8, rdx
    r8 = v6593;

    // 0x1413bb185: add rax, rdx
    rax = v6633;

    // 0x1413bb188: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5718;

    // 0x1413bb193: sub r8, rcx
    r8 = v6645;

    // 0x1413bb196: add rax, rcx
    rax = v6663;

    // 0x1413bb199: mov r10, qword ptr [rbp - 0x10]
    r10 = v5876;

    // 0x1413bb19d: mov rcx, r10
    rcx = v6683;

    // 0x1413bb1a0: mov r14, qword ptr [rbp - 0x28]
    r14 = v6180;

    // 0x1413bb1a4: or rcx, r14
    rcx = v6687;

    // 0x1413bb1ae: or rcx, r15
    rcx = v6475;

    // 0x1413bb1b9: add rax, r8
    rax = v6725;

    // 0x1413bb1bc: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4164;

    // 0x1413bb1c3: sub rcx, rsi
    rcx = t100;

    // 0x1413bb1c6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4280;

    // 0x1413bb1ca: sub rdx, rsi
    rdx = t101;

    // 0x1413bb1cd: mov r8, rsi
    r8 = v6601;

    // 0x1413bb1d0: mov rsi, rdi
    rsi = v6536;

    // 0x1413bb1d7: mov rdi, rcx
    rdi = v6739;

    // 0x1413bb1da: lea rcx, [rsi + r8]
    rcx = v6757;

    // 0x1413bb1de: sub rdx, rsi
    rdx = v6749;

    // 0x1413bb1e1: sub rdi, rsi
    rdi = v6765;

    // 0x1413bb1e8: add rcx, rdx
    rcx = v6767;

    // 0x1413bb1eb: sub rdi, rdx
    rdi = v6777;

    // 0x1413bb1ee: mov rsi, rbx
    rsi = v6661;

    // 0x1413bb1f1: or rsi, r14
    rsi = v6687;

    // 0x1413bb1f4: or r10, r11
    r10 = v6631;

    // 0x1413bb1fe: or rsi, r10
    rsi = v6814;

    // 0x1413bb208: or rsi, r15
    rsi = v6475;

    // 0x1413bb212: mov rdx, rdi
    rdx = v6797;

    // 0x1413bb219: add rdx, rcx
    rdx = v6789;

    // 0x1413bb21c: mov rsi, rdx
    rsi = v6874;

    // 0x1413bb23d: mov r8, qword ptr [rbp - 0x20]
    r8 = v2827;

    // 0x1413bb249: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4974;

    // 0x1413bb251: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2673;

    // 0x1413bb268: mov r13, rax
    r13 = v6980;

    // 0x1413bb280: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2805;

    // 0x1413bb295: mov r12, qword ptr [rbp - 0x18]
    r12 = v5201;

    // 0x1413bb29d: mov rdi, r11
    rdi = v7030;

    // 0x1413bb2a3: sub rdi, rsi
    rdi = v7042;

    // 0x1413bb2a6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3458;

    // 0x1413bb2c9: mov rax, r8
    rax = v6914;

    // 0x1413bb2cc: or rax, r14
    rax = v6687;

    // 0x1413bb2cf: or rax, rbx
    rax = v6661;

    // 0x1413bb2e1: sub rcx, rsi
    rcx = v7022;

    // 0x1413bb2e4: sub rcx, rdx
    rcx = v7130;

    // 0x1413bb2ea: mov r8, rcx
    r8 = v7146;

    // 0x1413bb2ed: mov rax, qword ptr [rbp - 8]
    rax = v5427;

    // 0x1413bb2f5: sub rdi, rdx
    rdi = v7068;

    // 0x1413bb2f8: sub rdi, r8
    rdi = v7162;

    // 0x1413bb2ff: mov rdx, rbx
    rdx = v6661;

    // 0x1413bb310: add rbx, r10
    rbx = v7188;

    // 0x1413bb313: mov r11, r9
    r11 = v6579;

    // 0x1413bb31e: sub r10, rbx
    r10 = v7184;

    // 0x1413bb32b: add r9, r10
    r9 = v7223;

    // 0x1413bb339: sub r10, r9
    r10 = v7215;

    // 0x1413bb346: add r12, r10
    r12 = v7256;

    // 0x1413bb34d: mov r9, rdx
    r9 = v7182;

    // 0x1413bb350: or r9, r11
    r9 = v7198;

    // 0x1413bb353: mov rbx, r11
    rbx = v7198;

    // 0x1413bb356: mov r11, qword ptr [rbp - 0xd0]
    r11 = v6814;

    // 0x1413bb35d: or r9, r11
    r9 = v7281;

    // 0x1413bb360: or r9, r13
    r9 = v6987;

    // 0x1413bb363: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4177;

    // 0x1413bb36a: lea r13, [r15 + rdx]
    r13 = t102;

    // 0x1413bb36e: imul r9, r13
    r9 = v7299;

    // 0x1413bb372: and rdx, 0xffffffffffffff00
    rdx = t103;

    // 0x1413bb379: add rdx, qword ptr [rbp - 0xe8]
    rdx = v7305;

    // 0x1413bb38a: imul r13, rdx
    r13 = t104;

    // 0x1413bb398: imul rax, rdx
    rax = t105;

    // 0x1413bb39c: add r13, r15
    r13 = t106;

    // 0x1413bb39f: add rax, r15
    rax = t107;

    // 0x1413bb3a2: sub r13, r9
    r13 = t108;

    // 0x1413bb3a5: sub rax, r9
    rax = t109;

    // 0x1413bb3a8: add r9, qword ptr [rbp - 0x60]
    r9 = t110;

    // 0x1413bb3b0: sub rax, r13
    rax = v7356;

    // 0x1413bb3b3: add r9, r13
    r9 = v7364;

    // 0x1413bb3c0: add r15, r9
    r15 = t111;

    // 0x1413bb3c3: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6475;

    // 0x1413bb3ce: add r15, rax
    r15 = v7394;

    // 0x1413bb3d1: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x1413bb3e6: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4263;

    // 0x1413bb409: or rax, r9
    rax = v7480;

    // 0x1413bb40c: mov r9, qword ptr [rbp - 0x20]
    r9 = v7097;

    // 0x1413bb410: or r9, rbx
    r9 = v7279;

    // 0x1413bb413: or r9, r11
    r9 = v7281;

    // 0x1413bb416: or r9, r13
    r9 = v7402;

    // 0x1413bb419: or r9, qword ptr [rbp - 0x100]
    r9 = v4996;

    // 0x1413bb420: mov r15, qword ptr [rbp - 0x110]
    r15 = v4190;

    // 0x1413bb427: sub r15, rax
    r15 = v7524;

    // 0x1413bb42e: add r9, rax
    r9 = v7487;

    // 0x1413bb438: sub rcx, r8
    rcx = v7146;

    // 0x1413bb43b: sub rcx, rdi
    rcx = v7557;

    // 0x1413bb44d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7002;

    // 0x1413bb454: add rsi, rax
    rsi = v7581;

    // 0x1413bb457: add rsi, qword ptr [rbp - 0xa0]
    rsi = v7589;

    // 0x1413bb45e: add rsi, r8
    rsi = v7597;

    // 0x1413bb461: add rsi, rdi
    rsi = v7605;

    // 0x1413bb464: add rsi, rcx
    rsi = v7613;

    // 0x1413bb46e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4216;

    // 0x1413bb475: sub rcx, rdx
    rcx = t112;

    // 0x1413bb482: add rcx, rdx
    rcx = t113;

    // 0x1413bb485: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6832;

    // 0x1413bb48c: or rdx, rbx
    rdx = v7279;

    // 0x1413bb48f: or rdx, r13
    rdx = v7402;

    // 0x1413bb492: or rdx, qword ptr [rbp - 0x70]
    rdx = v6980;

    // 0x1413bb496: imul rcx, rdx
    rcx = v7652;

    // 0x1413bb49a: mov rdi, rdx
    rdi = v7676;

    // 0x1413bb49d: add rcx, rax
    rcx = t114;

    // 0x1413bb4b1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2807;

    // 0x1413bb4b8: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4231;

    // 0x1413bb4bf: sub rsi, rax
    rsi = t115;

    // 0x1413bb4cc: add rcx, rsi
    rcx = t116;

    // 0x1413bb4cf: imul rcx, rdi
    rcx = v7731;

    // 0x1413bb4e0: add rsi, rcx
    rsi = t117;

    // 0x1413bb4f7: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4246;

    // 0x1413bb4fe: mov r8, qword ptr [rbp - 0x40]
    r8 = v4280;

    // 0x1413bb502: sub rdi, r8
    rdi = v7781;

    // 0x1413bb50f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5201;

    // 0x1413bb51b: sub rax, r8
    rax = v7774;

    // 0x1413bb51e: sub rax, rcx
    rax = v7805;

    // 0x1413bb536: sub rdi, rcx
    rdi = v7785;

    // 0x1413bb539: add rax, rsi
    rax = v7831;

    // 0x1413bb53c: sub rdi, rsi
    rdi = v7837;

    // 0x1413bb547: add rdi, rax
    rdi = v7845;

    // 0x1413bb55b: add rax, qword ptr [rbp - 0xf8]
    rax = t118;

    // 0x1413bb567: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6361;

    // 0x1413bb56b: sub rsi, rax
    rsi = v7898;

    // 0x1413bb56e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4138;

    // 0x1413bb572: add rax, rdi
    rax = v7908;

    // 0x1413bb582: mov r11, qword ptr [rbp - 0x10]
    r11 = v5876;

    // 0x1413bb58a: add rax, rcx
    rax = v7910;

    // 0x1413bb58d: sub rsi, rcx
    rsi = v7900;

    // 0x1413bb59d: mov r8, qword ptr [rbp - 0x28]
    r8 = v6180;

    // 0x1413bb5a5: sub rsi, rcx
    rsi = v7942;

    // 0x1413bb5a8: mov r9, rsi
    r9 = v7966;

    // 0x1413bb5b8: add rcx, rax
    rcx = v7934;

    // 0x1413bb5cc: add rax, rsi
    rax = v7996;

    // 0x1413bb5ee: add rcx, rax
    rcx = v8033;

    // 0x1413bb613: add rcx, rax
    rcx = v8068;

    // 0x1413bb62a: add rax, qword ptr [rbp - 0xf0]
    rax = t119;

    // 0x1413bb638: sub r10, r12
    r10 = v7248;

    // 0x1413bb645: add rax, r10
    rax = v8126;

    // 0x1413bb64c: sub r10, rax
    r10 = v8118;

    // 0x1413bb659: add rcx, r10
    rcx = v8148;

    // 0x1413bb660: sub r10, rcx
    r10 = v8140;

    // 0x1413bb66d: add rsi, r10
    rsi = v8170;

    // 0x1413bb674: add rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x1413bb67b: add rdx, qword ptr [rbp - 0x38]
    rdx = v8184;

    // 0x1413bb67f: add rdx, qword ptr [rbp - 0x98]
    rdx = v8192;

    // 0x1413bb686: add rdx, r12
    rdx = v8200;

    // 0x1413bb689: add rdx, rax
    rdx = v8208;

    // 0x1413bb68c: add rdx, rcx
    rdx = v8216;

    // 0x1413bb68f: add rdx, rsi
    rdx = v8224;

    // 0x1413bb6a3: mov r12, r14
    r12 = v7416;

    // 0x1413bb6ad: pop rbp
    rbp = v2057;

    // 0x14049b936: mov rsp, r12
    rsp = v8258;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6729;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6882;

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
    rsi = v7408;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7538;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7621;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7689;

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
    rbx = v7753;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7865;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8292;

    // 0x14014ff7b: mov rax, rcx
    rax = v8286;

    // 0x14014ff88: mov r10, rsi
    r10 = v8420;

    // 0x14014ff8b: imul r10, r8
    r10 = t120;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8428;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t121;

    // 0x14014ff96: mov rcx, r10
    rcx = v8428;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t122;

    // 0x14014ff9d: shr rbx, cl
    rbx = t123;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8342;

    // 0x14014ffa3: xor rbx, r10
    rbx = t124;

    // 0x14014ffa6: imul rbx, r8
    rbx = t125;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t126;

    // 0x14014ffb1: or rax, r9
    rax = v8316;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t127;

    // 0x14014ffc9: neg rcx
    rcx = t128;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t129;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t130;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t131;

    // 0x14014fff8: imul rdx, rbx
    rdx = t132;

    // 0x140150003: sub r9, rdx
    r9 = t133;

    // 0x140150006: mov rdx, rax
    rdx = v8484;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t134;
    *(uint8_t*)0x7fff001fee4e = t135;
    *(uint8_t*)0x7fff001fee4d = t136;
    *(uint8_t*)0x7fff001fee4c = t137;
    *(uint8_t*)0x7fff001fee4b = t138;
    *(uint8_t*)0x7fff001fee4a = t139;
    *(uint8_t*)0x7fff001fee49 = t140;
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
    *(uint8_t*)0x7fff001fee77 = t141;
    *(uint8_t*)0x7fff001fee76 = t142;
    *(uint8_t*)0x7fff001fee75 = t143;
    *(uint8_t*)0x7fff001fee74 = t144;
    *(uint8_t*)0x7fff001fee73 = t145;
    *(uint8_t*)0x7fff001fee72 = t146;
    *(uint8_t*)0x7fff001fee71 = t147;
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
    *(uint8_t*)0x7fff001fee97 = t148;
    *(uint8_t*)0x7fff001fee96 = t149;
    *(uint8_t*)0x7fff001fee95 = t150;
    *(uint8_t*)0x7fff001fee94 = t151;
    *(uint8_t*)0x7fff001fee93 = t152;
    *(uint8_t*)0x7fff001fee92 = t153;
    *(uint8_t*)0x7fff001fee91 = t154;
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
    *(uint8_t*)0x7fff001feecf = t155;
    *(uint8_t*)0x7fff001feece = t156;
    *(uint8_t*)0x7fff001feecd = t157;
    *(uint8_t*)0x7fff001feecc = t158;
    *(uint8_t*)0x7fff001feecb = t159;
    *(uint8_t*)0x7fff001feeca = t160;
    *(uint8_t*)0x7fff001feec9 = t161;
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
    *(uint8_t*)0x7fff001fee27 = t162;
    *(uint8_t*)0x7fff001fee26 = t163;
    *(uint8_t*)0x7fff001fee25 = t164;
    *(uint8_t*)0x7fff001fee24 = t165;
    *(uint8_t*)0x7fff001fee23 = t166;
    *(uint8_t*)0x7fff001fee22 = t167;
    *(uint8_t*)0x7fff001fee21 = t168;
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
    *(uint8_t*)0x7fff001fef2f = t169;
    *(uint8_t*)0x7fff001fef2e = t170;
    *(uint8_t*)0x7fff001fef2d = t171;
    *(uint8_t*)0x7fff001fef2c = t172;
    *(uint8_t*)0x7fff001fef2b = t173;
    *(uint8_t*)0x7fff001fef2a = t174;
    *(uint8_t*)0x7fff001fef29 = t175;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t176;
    *(uint8_t*)0x7fff001fef3e = t177;
    *(uint8_t*)0x7fff001fef3d = t178;
    *(uint8_t*)0x7fff001fef3c = t179;
    *(uint8_t*)0x7fff001fef3b = t180;
    *(uint8_t*)0x7fff001fef3a = t181;
    *(uint8_t*)0x7fff001fef39 = t182;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t183;
    *(uint8_t*)0x7fff001fef46 = t184;
    *(uint8_t*)0x7fff001fef45 = t185;
    *(uint8_t*)0x7fff001fef44 = t186;
    *(uint8_t*)0x7fff001fef43 = t187;
    *(uint8_t*)0x7fff001fef42 = t188;
    *(uint8_t*)0x7fff001fef41 = t189;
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
    *(uint8_t*)0x7fff001fef67 = t190;
    *(uint8_t*)0x7fff001fef66 = t191;
    *(uint8_t*)0x7fff001fef65 = t192;
    *(uint8_t*)0x7fff001fef64 = t193;
    *(uint8_t*)0x7fff001fef63 = t194;
    *(uint8_t*)0x7fff001fef62 = t195;
    *(uint8_t*)0x7fff001fef61 = t196;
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
    *(uint8_t*)0x7fff001fef97 = t197;
    *(uint8_t*)0x7fff001fef96 = t198;
    *(uint8_t*)0x7fff001fef95 = t199;
    *(uint8_t*)0x7fff001fef94 = t200;
    *(uint8_t*)0x7fff001fef93 = t201;
    *(uint8_t*)0x7fff001fef92 = t202;
    *(uint8_t*)0x7fff001fef91 = t203;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t204;
    *(uint8_t*)0x7fff001fef9e = t205;
    *(uint8_t*)0x7fff001fef9d = t206;
    *(uint8_t*)0x7fff001fef9c = t207;
    *(uint8_t*)0x7fff001fef9b = t208;
    *(uint8_t*)0x7fff001fef9a = t209;
    *(uint8_t*)0x7fff001fef99 = t210;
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
    *(uint8_t*)0x7fff001fefb7 = t211;
    *(uint8_t*)0x7fff001fefb6 = t212;
    *(uint8_t*)0x7fff001fefb5 = t213;
    *(uint8_t*)0x7fff001fefb4 = t214;
    *(uint8_t*)0x7fff001fefb3 = t215;
    *(uint8_t*)0x7fff001fefb2 = t216;
    *(uint8_t*)0x7fff001fefb1 = t217;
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

    // 0x14044616e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14133bd41: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14133bd52: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413ba547: push rbp
    *(uint8_t*)0x7fff001fee37 = t190;
    *(uint8_t*)0x7fff001fee36 = t191;
    *(uint8_t*)0x7fff001fee35 = t192;
    *(uint8_t*)0x7fff001fee34 = t193;
    *(uint8_t*)0x7fff001fee33 = t194;
    *(uint8_t*)0x7fff001fee32 = t195;
    *(uint8_t*)0x7fff001fee31 = t196;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413ba55a: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1413ba5a8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2827;

    // 0x1413ba5b8: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe2dc369bae2395b6;

    // 0x1413ba5bf: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2885;

    // 0x1413ba5cd: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2900;

    // 0x1413ba5e4: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2955;

    // 0x1413ba617: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1413ba667: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1413ba6a9: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ba6af: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x3fc0fcc;

    // 0x1413ba6eb: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ba6f7: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ba701: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x760687d;

    // 0x1413ba724: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3458;

    // 0x1413ba752: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x78a79a0717c6f3c0;

    // 0x1413ba773: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3527;

    // 0x1413ba77a: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3594;

    // 0x1413ba80a: cmp r15, r8
    *(bytes<0>*)<sym> = 0x4a02935e15280192;

    // 0x1413ba811: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3753;

    // 0x1413ba842: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x2e;
    *(uint8_t*)0x7fff001fede6 = 0x2c;
    *(uint8_t*)0x7fff001fede5 = 0x4;
    *(uint8_t*)0x7fff001fede4 = 0x39;
    *(uint8_t*)0x7fff001fede3 = 0xac;
    *(uint8_t*)0x7fff001fede2 = 0x17;
    *(uint8_t*)0x7fff001fede1 = 0xf4;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1413ba927: cmp rsi, r10
    *(bytes<0>*)<sym> = v3925;

    // 0x1413ba92e: cmp r9, r10
    *(bytes<0>*)<sym> = v4086;

    // 0x1413ba938: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x6d;
    *(uint8_t*)0x7fff001fedee = 0x3c;
    *(uint8_t*)0x7fff001feded = 0x6e;
    *(uint8_t*)0x7fff001fedec = 0x17;
    *(uint8_t*)0x7fff001fedeb = 0xb;
    *(uint8_t*)0x7fff001fedea = 0x8e;
    *(uint8_t*)0x7fff001fede9 = 0x72;
    *(uint64_t*)0x7fff001fede8 = v4138;

    // 0x1413ba940: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t218;
    *(uint8_t*)0x7fff001fedb6 = t219;
    *(uint8_t*)0x7fff001fedb5 = t220;
    *(uint8_t*)0x7fff001fedb4 = t221;
    *(uint8_t*)0x7fff001fedb3 = t222;
    *(uint8_t*)0x7fff001fedb2 = t223;
    *(uint8_t*)0x7fff001fedb1 = t224;
    *(uint64_t*)0x7fff001fedb0 = v4151;

    // 0x1413ba948: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t225;
    *(uint8_t*)0x7fff001feda6 = t226;
    *(uint8_t*)0x7fff001feda5 = t227;
    *(uint8_t*)0x7fff001feda4 = t228;
    *(uint8_t*)0x7fff001feda3 = t229;
    *(uint8_t*)0x7fff001feda2 = t230;
    *(uint8_t*)0x7fff001feda1 = t231;
    *(uint64_t*)0x7fff001feda0 = v4164;

    // 0x1413ba956: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t232;
    *(uint8_t*)0x7fff001fed2e = t233;
    *(uint8_t*)0x7fff001fed2d = t234;
    *(uint8_t*)0x7fff001fed2c = t235;
    *(uint8_t*)0x7fff001fed2b = t236;
    *(uint8_t*)0x7fff001fed2a = t237;
    *(uint8_t*)0x7fff001fed29 = t238;
    *(uint64_t*)0x7fff001fed28 = v4177;

    // 0x1413ba964: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t239;
    *(uint8_t*)0x7fff001fed26 = t240;
    *(uint8_t*)0x7fff001fed25 = t241;
    *(uint8_t*)0x7fff001fed24 = t242;
    *(uint8_t*)0x7fff001fed23 = t243;
    *(uint8_t*)0x7fff001fed22 = t244;
    *(uint8_t*)0x7fff001fed21 = t245;
    *(uint64_t*)0x7fff001fed20 = v4190;

    // 0x1413ba972: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t246;
    *(uint8_t*)0x7fff001fedae = t247;
    *(uint8_t*)0x7fff001fedad = t248;
    *(uint8_t*)0x7fff001fedac = t249;
    *(uint8_t*)0x7fff001fedab = t250;
    *(uint8_t*)0x7fff001fedaa = t251;
    *(uint8_t*)0x7fff001feda9 = t252;
    *(uint64_t*)0x7fff001feda8 = v4203;

    // 0x1413ba980: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t253;
    *(uint8_t*)0x7fff001fed1e = t254;
    *(uint8_t*)0x7fff001fed1d = t255;
    *(uint8_t*)0x7fff001fed1c = t256;
    *(uint8_t*)0x7fff001fed1b = t257;
    *(uint8_t*)0x7fff001fed1a = t258;
    *(uint8_t*)0x7fff001fed19 = t259;
    *(uint64_t*)0x7fff001fed18 = v4216;

    // 0x1413ba995: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t260;
    *(uint8_t*)0x7fff001fed16 = t261;
    *(uint8_t*)0x7fff001fed15 = t262;
    *(uint8_t*)0x7fff001fed14 = t263;
    *(uint8_t*)0x7fff001fed13 = t264;
    *(uint8_t*)0x7fff001fed12 = t265;
    *(uint8_t*)0x7fff001fed11 = t266;
    *(uint64_t*)0x7fff001fed10 = v4231;

    // 0x1413ba9aa: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t267;
    *(uint8_t*)0x7fff001fed0e = t268;
    *(uint8_t*)0x7fff001fed0d = t269;
    *(uint8_t*)0x7fff001fed0c = t270;
    *(uint8_t*)0x7fff001fed0b = t271;
    *(uint8_t*)0x7fff001fed0a = t272;
    *(uint8_t*)0x7fff001fed09 = t273;
    *(uint64_t*)0x7fff001fed08 = v4246;

    // 0x1413ba9c3: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4263;

    // 0x1413ba9f8: cmp r13, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413baa01: cmp r13, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413baa14: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4367;

    // 0x1413baa54: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4433;

    // 0x1413baafd: mov dword ptr [rax + r15], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x1;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x1413bab96: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4280;

    // 0x1413babd1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4872;

    // 0x1413babda: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4894;

    // 0x1413bac1e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4974;

    // 0x1413bac2f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4996;

    // 0x1413bacdd: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5201;

    // 0x1413bacfb: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5231;

    // 0x1413bad2a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5275;

    // 0x1413bad73: cmp r15, rcx
    *(bytes<0>*)<sym> = t274;

    // 0x1413bada9: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5427;

    // 0x1413baddc: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t275;
    *(uint8_t*)0x7fff001fed3e = t276;
    *(uint8_t*)0x7fff001fed3d = t277;
    *(uint8_t*)0x7fff001fed3c = t278;
    *(uint8_t*)0x7fff001fed3b = t279;
    *(uint8_t*)0x7fff001fed3a = t280;
    *(uint8_t*)0x7fff001fed39 = t281;
    *(uint64_t*)0x7fff001fed38 = v5496;

    // 0x1413bae97: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5718;

    // 0x1413baee7: cmp r13, rcx
    *(bytes<0>*)<sym> = t282;

    // 0x1413baf29: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5876;

    // 0x1413baf37: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t283;
    *(uint8_t*)0x7fff001fed46 = t284;
    *(uint8_t*)0x7fff001fed45 = t285;
    *(uint8_t*)0x7fff001fed44 = t286;
    *(uint8_t*)0x7fff001fed43 = t287;
    *(uint8_t*)0x7fff001fed42 = t288;
    *(uint8_t*)0x7fff001fed41 = t289;
    *(uint64_t*)0x7fff001fed40 = v5905;

    // 0x1413baf5a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5947;

    // 0x1413bb02a: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6180;

    // 0x1413bb046: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5972;

    // 0x1413bb07e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413bb0ba: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xe8;
    *(uint8_t*)0x7fff001fee06 = 0x6f;
    *(uint8_t*)0x7fff001fee05 = 0x69;
    *(uint8_t*)0x7fff001fee04 = 0x73;
    *(uint8_t*)0x7fff001fee03 = 0xad;
    *(uint8_t*)0x7fff001fee02 = 0x65;
    *(uint8_t*)0x7fff001fee01 = 0x6e;
    *(uint64_t*)0x7fff001fee00 = v6361;

    // 0x1413bb103: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x32;
    *(uint8_t*)0x7fff001fedce = 0x21;
    *(uint8_t*)0x7fff001fedcd = 0x27;
    *(uint8_t*)0x7fff001fedcc = 0x8e;
    *(uint8_t*)0x7fff001fedcb = 0xfc;
    *(uint8_t*)0x7fff001fedca = 0x1c;
    *(uint8_t*)0x7fff001fedc9 = 0x2d;
    *(uint64_t*)0x7fff001fedc8 = v6477;

    // 0x1413bb1a7: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6475;

    // 0x1413bb1b1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6707;

    // 0x1413bb1f7: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6814;

    // 0x1413bb201: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6832;

    // 0x1413bb20b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6850;

    // 0x1413bb22c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xf;
    *(uint8_t*)0x7fff001fedd6 = 0x80;
    *(uint8_t*)0x7fff001fedd5 = 0x67;
    *(uint8_t*)0x7fff001fedd4 = 0x3b;
    *(uint8_t*)0x7fff001fedd3 = 0x9a;
    *(uint8_t*)0x7fff001fedd2 = 0x30;
    *(uint8_t*)0x7fff001fedd1 = 0x84;
    *(uint64_t*)0x7fff001fedd0 = v6886;

    // 0x1413bb255: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fee47 = 0x32;
    *(uint8_t*)0x7fff001fee46 = 0x21;
    *(uint8_t*)0x7fff001fee45 = 0x27;
    *(uint8_t*)0x7fff001fee44 = 0x8e;
    *(uint8_t*)0x7fff001fee43 = 0xfc;
    *(uint8_t*)0x7fff001fee42 = 0x1c;
    *(uint8_t*)0x7fff001fee41 = 0x2d;
    *(uint64_t*)0x7fff001fee40 = v6485;

    // 0x1413bb258: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6729;

    // 0x1413bb25c: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t290;
    *(uint8_t*)0x7fff001fee76 = t291;
    *(uint8_t*)0x7fff001fee75 = t292;
    *(uint8_t*)0x7fff001fee74 = t293;
    *(uint8_t*)0x7fff001fee73 = t294;
    *(uint8_t*)0x7fff001fee72 = t295;
    *(uint8_t*)0x7fff001fee71 = t296;
    *(uint64_t*)0x7fff001fee70 = v6882;

    // 0x1413bb26b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6980;

    // 0x1413bb27c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xac;
    *(uint8_t*)0x7fff001fedbe = 0x49;
    *(uint8_t*)0x7fff001fedbd = 0x36;
    *(uint8_t*)0x7fff001fedbc = 0x92;
    *(uint8_t*)0x7fff001fedbb = 0x8e;
    *(uint8_t*)0x7fff001fedba = 0x93;
    *(uint8_t*)0x7fff001fedb9 = 0x4a;
    *(uint64_t*)0x7fff001fedb8 = v7002;

    // 0x1413bb2d2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7097;

    // 0x1413bb2da: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7115;

    // 0x1413bb31a: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7200;

    // 0x1413bb332: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7233;

    // 0x1413bb3d5: mov qword ptr [r14 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t297;
    *(uint8_t*)0x7fff001feece = t298;
    *(uint8_t*)0x7fff001feecd = t299;
    *(uint8_t*)0x7fff001feecc = t300;
    *(uint8_t*)0x7fff001feecb = t301;
    *(uint8_t*)0x7fff001feeca = t302;
    *(uint8_t*)0x7fff001feec9 = t303;
    *(uint64_t*)0x7fff001feec8 = v7408;

    // 0x1413bb431: mov qword ptr [r14 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7538;

    // 0x1413bb467: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7621;

    // 0x1413bb4a0: mov qword ptr [r14 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t304;
    *(uint8_t*)0x7fff001fef46 = t305;
    *(uint8_t*)0x7fff001fef45 = t306;
    *(uint8_t*)0x7fff001fef44 = t307;
    *(uint8_t*)0x7fff001fef43 = t308;
    *(uint8_t*)0x7fff001fef42 = t309;
    *(uint8_t*)0x7fff001fef41 = t310;
    *(uint64_t*)0x7fff001fef40 = v7689;

    // 0x1413bb4e3: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t311;
    *(uint8_t*)0x7fff001fef96 = t312;
    *(uint8_t*)0x7fff001fef95 = t313;
    *(uint8_t*)0x7fff001fef94 = t314;
    *(uint8_t*)0x7fff001fef93 = t315;
    *(uint8_t*)0x7fff001fef92 = t316;
    *(uint8_t*)0x7fff001fef91 = t317;
    *(uint64_t*)0x7fff001fef90 = v7753;

    // 0x1413bb54a: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7865;

    // 0x1413bb5cf: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8008;

    // 0x1413bb5f1: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8035;

    // 0x1413bb616: mov qword ptr [r14 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8070;

    // 0x1413bb631: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t318;
    *(uint8_t*)0x7fff001feff6 = t319;
    *(uint8_t*)0x7fff001feff5 = t320;
    *(uint8_t*)0x7fff001feff4 = t321;
    *(uint8_t*)0x7fff001feff3 = t322;
    *(uint8_t*)0x7fff001feff2 = t323;
    *(uint8_t*)0x7fff001feff1 = t324;
    *(uint64_t*)0x7fff001feff0 = v8099;

    // 0x14049b939: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x14049b93e;

    // 0x14049b946: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x14049b94a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t325;
    *(uint8_t*)0x7fff001feff6 = t326;
    *(uint8_t*)0x7fff001feff5 = t327;
    *(uint8_t*)0x7fff001feff4 = t328;
    *(uint8_t*)0x7fff001feff3 = t329;
    *(uint8_t*)0x7fff001feff2 = t330;
    *(uint8_t*)0x7fff001feff1 = t331;
    *(uint64_t*)0x7fff001feff0 = v8298;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t332;
    *(uint8_t*)0x7fff001fefee = t333;
    *(uint8_t*)0x7fff001fefed = t334;
    *(uint8_t*)0x7fff001fefec = t335;
    *(uint8_t*)0x7fff001fefeb = t336;
    *(uint8_t*)0x7fff001fefea = t337;
    *(uint8_t*)0x7fff001fefe9 = t338;
    *(uint64_t*)0x7fff001fefe8 = v8306;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t339;
    *(uint8_t*)0x7fff001fefe6 = t340;
    *(uint8_t*)0x7fff001fefe5 = t341;
    *(uint8_t*)0x7fff001fefe4 = t342;
    *(uint8_t*)0x7fff001fefe3 = t343;
    *(uint8_t*)0x7fff001fefe2 = t344;
    *(uint8_t*)0x7fff001fefe1 = t345;
    *(uint64_t*)0x7fff001fefe0 = v8338;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t346;
    *(uint8_t*)0x7fff001fefde = t347;
    *(uint8_t*)0x7fff001fefdd = t348;
    *(uint8_t*)0x7fff001fefdc = t349;
    *(uint8_t*)0x7fff001fefdb = t350;
    *(uint8_t*)0x7fff001fefda = t351;
    *(uint8_t*)0x7fff001fefd9 = t352;
    *(uint64_t*)0x7fff001fefd8 = v8336;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25c48: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

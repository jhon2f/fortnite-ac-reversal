# Devirtualized pseudocode — chain driver_140396d10

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140396d10` |
| seed | `0x94531685321d5fb6` |
| insns_emulated | `10000` |
| expected_insns | `878` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24664013b6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 843 |
| raw mem_writes | 19153 |
| stmts after lifting | 19996 |
| constant-only writes before fold | 19283 |
| constant-only writes after fold  | 19283 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 18679 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.49 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24664013b8
```

## CSE common sub-expressions

```
    t1 = (v4441 ^ v4439)
    t2 = (v4445 * v4439)
    t3 = (v4456 >> 0x3c)
    t4 = (v4465 >> 0x20)
    t5 = (v4467 >> (zext<64>(extract<7:0>(v4458)) & 0x3f))
    t6 = (v4474 ^ v4452)
    t7 = (v4481 * v4439)
    t8 = (v4494 ^ v4492)
    t9 = (v4496 * v4492)
   t10 = (v4507 >> 0x3c)
   t11 = (v4516 >> 0x20)
   t12 = (v4518 >> (zext<64>(extract<7:0>(v4509)) & 0x3f))
   t13 = (v4525 ^ v4503)
   t14 = (v4532 * v4492)
   t15 = (v4488 ^ v4539)
   t16 = (v4443 ^ v4550)
   t17 = (v4554 * v4550)
   t18 = (v4565 >> 0x3c)
   t19 = (v4574 >> 0x20)
   t20 = (v4576 >> (zext<64>(extract<7:0>(v4567)) & 0x3f))
   t21 = (v4590 ^ v4543)
   t22 = (v4583 ^ v4561)
   t23 = (v4612 * v4550)
   t24 = (v4619 ^ v4539)
   t25 = (v4632 ^ v4630)
   t26 = (v4645 * v4630)
   t27 = (v4656 >> 0x3c)
   t28 = (v4665 >> 0x20)
   t29 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
   t30 = (v4681 ^ v4623)
   t31 = (v4674 ^ v4652)
   t32 = (v4703 * v4630)
   t33 = (v4710 ^ v4539)
   t34 = (v4721 ^ v4714)
   t35 = (v4818 | v4599)
   t36 = (v4820 | v4730)
   t37 = concat(0x0, ((v4839 == 1) ? 0x1 : 0x0))
   t38 = (v4845 ^ v4843)
   t39 = (v4847 * v4843)
   t40 = (v4858 >> 0x3c)
   t41 = (v4867 >> 0x20)
   t42 = (v4869 >> (zext<64>(extract<7:0>(v4860)) & 0x3f))
   t43 = (v4876 ^ v4854)
   t44 = (v4883 * v4843)
   t45 = (v4890 ^ v4539)
   t46 = (v4938 + v4930)
   t47 = (v5613 - v5615)
   t48 = (v5230 - v5648)
   t49 = (v5650 - v5641)
   t50 = (v5666 + v5658)
   t51 = (v5676 | v4592)
   t52 = (v5678 | v4683)
   t53 = concat(0xaedf29893f690, ((v5703 == 0) ? 0x1 : 0x0))
   t54 = (v5641 + v5648)
   t55 = (v5715 + v5707)
   t56 = concat(0xaedf29893f690, (((v5703 == 0) ? 0x1 : 0x0) | 0x1))
   t57 = concat(0xaedf29893f690, ((((v5703 == 0) ? 0x1 : 0x0) | 0x1) & 0x99))
   t58 = zext<?>(v5740)
   t59 = (v5668 * v5756)
   t60 = (v5717 + v5763)
   t61 = (v5917 - v5775)
   t62 = (v5919 * v5756)
   t63 = (v5927 + v5775)
   t64 = zext<?>(v5952)
   t65 = zext<?>(v5955)
   t66 = zext<?>(v5963)
   t67 = zext<?>(v5966)
   t68 = zext<?>(v5974)
   t69 = zext<?>(v5983)
   t70 = zext<?>(v5986)
   t71 = zext<?>(v5994)
   t72 = zext<?>(v6003)
   t73 = zext<?>(v6006)
   t74 = zext<?>(v6015)
   t75 = (v6023 >> 0x18)
   t76 = zext<?>(v6032)
   t77 = zext<?>(v6035)
   t78 = (v6043 >> 0x17)
   t79 = zext<?>(v6052)
   t80 = concat(0x0, (((~(v6069) & ~(v6073)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6085)
   t82 = zext<?>(v6096)
   t83 = zext<?>(v6105)
   t84 = (v6106 << 0x18)
   t85 = (v6016 | v6116)
   t86 = zext<?>(v6130)
   t87 = zext<?>(v6138)
   t88 = (v6146 >> 0x30)
   t89 = (v5245 >> 0x2f)
   t90 = zext<?>(v6162)
   t91 = zext<?>(v6177)
   t92 = concat(0x0, ((v6184 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v6188)
   t94 = concat(0x0, (((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v6213)
   t96 = zext<?>(v6221)
   t97 = concat(extract<63:16>(v6148), (extract<15:0>(v6148) + zext<?>(v6231)))
   t98 = zext<?>(v6306)
   t99 = (v6315 & v6123)
  t100 = zext<?>(v6324)
  t101 = (v6325 << 0x30)
  t102 = (v6317 | v6333)
  t103 = (v6347 - v6340)
  t104 = (v6349 * v5756)
  t105 = (v6357 + v6340)
  t106 = (v6384 + v5273)
  t107 = (v6399 - v6391)
  t108 = (v6409 + v6401)
  t109 = (v6428 - v6391)
  t110 = (v6430 + v6421)
  t111 = (v6468 - v6452)
  t112 = (v6496 + v6494)
  t113 = (v6544 + v6536)
  t114 = (v6823 + v4894)
  t115 = (v6877 + v6869)
  t116 = extract<63:56>(v2048)
  t117 = extract<55:48>(v2048)
  t118 = extract<47:40>(v2048)
  t119 = extract<39:32>(v2048)
  t120 = extract<31:24>(v2048)
  t121 = extract<23:16>(v2048)
  t122 = extract<15:8>(v2048)
  t123 = extract<63:56>(v2050)
  t124 = extract<55:48>(v2050)
  t125 = extract<47:40>(v2050)
  t126 = extract<39:32>(v2050)
  t127 = extract<31:24>(v2050)
  t128 = extract<23:16>(v2050)
  t129 = extract<15:8>(v2050)
  t130 = extract<63:56>(v2054)
  t131 = extract<55:48>(v2054)
  t132 = extract<47:40>(v2054)
  t133 = extract<39:32>(v2054)
  t134 = extract<31:24>(v2054)
  t135 = extract<23:16>(v2054)
  t136 = extract<15:8>(v2054)
  t137 = extract<63:56>(v2058)
  t138 = extract<55:48>(v2058)
  t139 = extract<47:40>(v2058)
  t140 = extract<39:32>(v2058)
  t141 = extract<31:24>(v2058)
  t142 = extract<23:16>(v2058)
  t143 = extract<15:8>(v2058)
  t144 = extract<63:56>(v2056)
  t145 = extract<55:48>(v2056)
  t146 = extract<47:40>(v2056)
  t147 = extract<39:32>(v2056)
  t148 = extract<31:24>(v2056)
  t149 = extract<23:16>(v2056)
  t150 = extract<15:8>(v2056)
  t151 = extract<63:56>(v2051)
  t152 = extract<55:48>(v2051)
  t153 = extract<47:40>(v2051)
  t154 = extract<39:32>(v2051)
  t155 = extract<31:24>(v2051)
  t156 = extract<23:16>(v2051)
  t157 = extract<15:8>(v2051)
  t158 = extract<63:56>(v2053)
  t159 = extract<55:48>(v2053)
  t160 = extract<47:40>(v2053)
  t161 = extract<39:32>(v2053)
  t162 = extract<31:24>(v2053)
  t163 = extract<23:16>(v2053)
  t164 = extract<15:8>(v2053)
  t165 = extract<63:56>(v2055)
  t166 = extract<55:48>(v2055)
  t167 = extract<47:40>(v2055)
  t168 = extract<39:32>(v2055)
  t169 = extract<31:24>(v2055)
  t170 = extract<23:16>(v2055)
  t171 = extract<15:8>(v2055)
  t172 = extract<63:56>(v2057)
  t173 = extract<55:48>(v2057)
  t174 = extract<47:40>(v2057)
  t175 = extract<39:32>(v2057)
  t176 = extract<31:24>(v2057)
  t177 = extract<23:16>(v2057)
  t178 = extract<15:8>(v2057)
  t179 = extract<63:56>(v2403)
  t180 = extract<55:48>(v2403)
  t181 = extract<47:40>(v2403)
  t182 = extract<39:32>(v2403)
  t183 = extract<31:24>(v2403)
  t184 = extract<23:16>(v2403)
  t185 = extract<15:8>(v2403)
  t186 = extract<63:56>(v2059)
  t187 = extract<55:48>(v2059)
  t188 = extract<47:40>(v2059)
  t189 = extract<39:32>(v2059)
  t190 = extract<31:24>(v2059)
  t191 = extract<23:16>(v2059)
  t192 = extract<15:8>(v2059)
  t193 = extract<63:56>(v2049)
  t194 = extract<55:48>(v2049)
  t195 = extract<47:40>(v2049)
  t196 = extract<39:32>(v2049)
  t197 = extract<31:24>(v2049)
  t198 = extract<23:16>(v2049)
  t199 = extract<15:8>(v2049)
  t200 = extract<63:56>(v4592)
  t201 = extract<55:48>(v4592)
  t202 = extract<47:40>(v4592)
  t203 = extract<39:32>(v4592)
  t204 = extract<31:24>(v4592)
  t205 = extract<23:16>(v4592)
  t206 = extract<15:8>(v4592)
  t207 = extract<63:56>(v4552)
  t208 = extract<55:48>(v4552)
  t209 = extract<47:40>(v4552)
  t210 = extract<39:32>(v4552)
  t211 = extract<31:24>(v4552)
  t212 = extract<23:16>(v4552)
  t213 = extract<15:8>(v4552)
  t214 = extract<63:56>(v4683)
  t215 = extract<55:48>(v4683)
  t216 = extract<47:40>(v4683)
  t217 = extract<39:32>(v4683)
  t218 = extract<31:24>(v4683)
  t219 = extract<23:16>(v4683)
  t220 = extract<15:8>(v4683)
  t221 = extract<63:56>(v4723)
  t222 = extract<55:48>(v4723)
  t223 = extract<47:40>(v4723)
  t224 = extract<39:32>(v4723)
  t225 = extract<31:24>(v4723)
  t226 = extract<23:16>(v4723)
  t227 = extract<15:8>(v4723)
  t228 = extract<63:56>(v4894)
  t229 = extract<55:48>(v4894)
  t230 = extract<47:40>(v4894)
  t231 = extract<39:32>(v4894)
  t232 = extract<31:24>(v4894)
  t233 = extract<23:16>(v4894)
  t234 = extract<15:8>(v4894)
  t235 = extract<63:56>(v5232)
  t236 = extract<55:48>(v5232)
  t237 = extract<47:40>(v5232)
  t238 = extract<39:32>(v5232)
  t239 = extract<31:24>(v5232)
  t240 = extract<23:16>(v5232)
  t241 = extract<15:8>(v5232)
  t242 = extract<63:56>(v5260)
  t243 = extract<55:48>(v5260)
  t244 = extract<47:40>(v5260)
  t245 = extract<39:32>(v5260)
  t246 = extract<31:24>(v5260)
  t247 = extract<23:16>(v5260)
  t248 = extract<15:8>(v5260)
  t249 = extract<63:56>(v5273)
  t250 = extract<55:48>(v5273)
  t251 = extract<47:40>(v5273)
  t252 = extract<39:32>(v5273)
  t253 = extract<31:24>(v5273)
  t254 = extract<23:16>(v5273)
  t255 = extract<15:8>(v5273)
  t256 = extract<63:56>(v5286)
  t257 = extract<55:48>(v5286)
  t258 = extract<47:40>(v5286)
  t259 = extract<39:32>(v5286)
  t260 = extract<31:24>(v5286)
  t261 = extract<23:16>(v5286)
  t262 = extract<15:8>(v5286)
  t263 = ((((v5703 == 0) ? 0x1 : 0x0) | 0x1) & 0x99)
  t264 = zext<?>(v5739)
  t265 = extract<63:56>(v5931)
  t266 = extract<55:48>(v5931)
  t267 = extract<47:40>(v5931)
  t268 = extract<39:32>(v5931)
  t269 = extract<31:24>(v5931)
  t270 = extract<23:16>(v5931)
  t271 = extract<15:8>(v5931)
  t272 = extract<31:0>(v5245)
  t273 = (v5952 & 0xffffff)
  t274 = (v5963 & 0x65d1f9)
  t275 = (v5966 + v5966)
  t276 = extract<31:0>((0xffffffffffe5d1f9 + v5245))
  t277 = (v5983 & 0xffffff)
  t278 = -(v5974)
  t279 = extract<31:0>((v5245 + v5995))
  t280 = (v6003 + 0xffe5d1f9)
  t281 = (v6006 & 0xffffff)
  t282 = extract<31:0>(v6025)
  t283 = (v6032 & 0xffffff)
  t284 = (extract<31:0>(v6045) & 0x145a9)
  t285 = (v6015 - v5986)
  t286 = (v5986 - v5955)
  t287 = ((extract<31:0>(v6025) + 0xa2d4) + zext<?>(v6079))
  t288 = (v6085 - v6052)
  t289 = (v6096 - extract<31:0>(v6075))
  t290 = (v6105 & 0xffffff)
  t291 = (v6085 & 0xffffff)
  t292 = (extract<31:0>(v6155) & 0x34de)
  t293 = (v6052 + extract<31:0>(v6075))
  t294 = (extract<31:0>(v6186) & extract<31:0>(v6075))
  t295 = (v6130 - v6138)
  t296 = (extract<31:0>(v6211) | v6188)
  t297 = (v6213 | v6162)
  t298 = (v6138 - v6035)
  t299 = extract<63:56>(v5629)
  t300 = extract<55:48>(v5629)
  t301 = extract<47:40>(v5629)
  t302 = extract<39:32>(v5629)
  t303 = extract<31:24>(v5629)
  t304 = extract<23:16>(v5629)
  t305 = extract<15:8>(v5629)
  t306 = extract<63:56>(v5767)
  t307 = extract<55:48>(v5767)
  t308 = extract<47:40>(v5767)
  t309 = extract<39:32>(v5767)
  t310 = extract<31:24>(v5767)
  t311 = extract<23:16>(v5767)
  t312 = extract<15:8>(v5767)
  t313 = extract<63:56>(v6274)
  t314 = extract<55:48>(v6274)
  t315 = extract<47:40>(v6274)
  t316 = extract<39:32>(v6274)
  t317 = extract<31:24>(v6274)
  t318 = extract<23:16>(v6274)
  t319 = extract<15:8>(v6274)
  t320 = (extract<31:0>(v6287) - v6221)
  t321 = (v6306 + 0xffff9a6f)
  t322 = extract<63:56>(v6361)
  t323 = extract<55:48>(v6361)
  t324 = extract<47:40>(v6361)
  t325 = extract<39:32>(v6361)
  t326 = extract<31:24>(v6361)
  t327 = extract<23:16>(v6361)
  t328 = extract<15:8>(v6361)
  t329 = extract<63:56>(v6560)
  t330 = extract<55:48>(v6560)
  t331 = extract<47:40>(v6560)
  t332 = extract<39:32>(v6560)
  t333 = extract<31:24>(v6560)
  t334 = extract<23:16>(v6560)
  t335 = extract<15:8>(v6560)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14104864f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141259643: mov rbp, rsp
    rbp = v2809;

    // 0x14125964d: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14125965c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141259664: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v2770;

    // 0x1412596ab: add rdx, rax
    rdx = v2876;

    // 0x1412596bc: mov rcx, rsi
    rcx = v2844;

    // 0x1412596c2: mov rax, rsi
    rax = v2844;

    // 0x1412596c5: mov r14, rsi
    r14 = v2844;

    // 0x1412596e0: mov rsi, rax
    rsi = v2955;

    // 0x1412596e3: mov rdi, rdx
    rdi = v2956;

    // 0x1412596f2: mov rax, rcx
    rax = v2931;

    // 0x1412596f8: add rax, rsi
    rax = v2960;

    // 0x14125970c: lea rcx, [rax + rdi]
    rcx = v3014;

    // 0x141259710: mov r10, rcx
    r10 = v3016;

    // 0x141259716: sub rcx, rsi
    rcx = v3016;

    // 0x14125971c: mov rsi, rax
    rsi = v2981;

    // 0x141259761: mov rdi, r14
    rdi = v2940;

    // 0x141259764: xor rdi, rax
    rdi = v3160;

    // 0x14125976b: mov rcx, rdi
    rcx = v3171;

    // 0x141259772: mov rsi, rdi
    rsi = v3171;

    // 0x141259786: mov r10, r14
    r10 = v2940;

    // 0x141259789: xor r10, r9
    r10 = v3200;

    // 0x141259790: mov rcx, r10
    rcx = v3211;

    // 0x141259797: mov rdx, r10
    rdx = v3211;

    // 0x1412597c9: mov rdi, r14
    rdi = v2940;

    // 0x1412597cc: xor rdi, rsi
    rdi = v3279;

    // 0x1412597d3: mov rcx, rdi
    rcx = v3290;

    // 0x1412597da: mov r9, rdi
    r9 = v3290;

    // 0x141259805: mov r9, r14
    r9 = v2940;

    // 0x14125980f: xor r9, rsi
    r9 = v3346;

    // 0x141259816: mov rcx, r9
    rcx = v3368;

    // 0x14125981d: mov r10, r9
    r10 = v3368;

    // 0x141259851: mov r9, r14
    r9 = v2940;

    // 0x141259854: xor r9, rdi
    r9 = v3440;

    // 0x14125985b: mov rcx, r9
    rcx = v3451;

    // 0x141259862: mov r10, r9
    r10 = v3451;

    // 0x14125986f: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2755;

    // 0x141259895: mov rbx, rcx
    rbx = v3514;

    // 0x1412598a9: mov rdi, r15
    rdi = v3487;

    // 0x1412598b3: mov rcx, rdi
    rcx = v3545;

    // 0x1412598ba: mov rsi, rdi
    rsi = v3545;

    // 0x1412598d1: mov r10, r15
    r10 = v3487;

    // 0x1412598db: mov rcx, r10
    rcx = v3592;

    // 0x1412598e2: mov rdi, r10
    rdi = v3592;

    // 0x141259904: mov r9, r15
    r9 = v3487;

    // 0x14125990e: mov rcx, r9
    rcx = v3654;

    // 0x141259915: mov r10, r9
    r10 = v3654;

    // 0x14125995b: sub rdx, rax
    rdx = v3743;

    // 0x141259972: mov r9, r15
    r9 = v3487;

    // 0x14125997c: mov rcx, r9
    rcx = v3777;

    // 0x141259983: mov r10, r9
    r10 = v3777;

    // 0x1412599ad: mov r10, rdi
    r10 = v3848;

    // 0x1412599ba: mov r9, r15
    r9 = v3487;

    // 0x1412599c4: mov rcx, r9
    rcx = v3863;

    // 0x1412599cb: mov r14, r9
    r14 = v3863;

    // 0x1412599db: mov rbx, r10
    rbx = v3894;

    // 0x1412599f3: add rdx, rax
    rdx = v3719;

    // 0x1412599f6: mov rsi, r14
    rsi = v3925;

    // 0x1412599f9: sub rsi, rdx
    rsi = v3951;

    // 0x141259a06: mov r9, r15
    r9 = v3487;

    // 0x141259a10: mov rcx, r9
    rcx = v3972;

    // 0x141259a17: mov rax, r9
    rax = v3972;

    // 0x141259a3f: mov rdi, r15
    rdi = v3487;

    // 0x141259a49: mov rcx, rdi
    rcx = v4033;

    // 0x141259a50: mov r9, rdi
    r9 = v4033;

    // 0x141259a7b: mov r9, r15
    r9 = v3487;

    // 0x141259a85: mov rcx, r9
    rcx = v4100;

    // 0x141259a8c: mov r10, r9
    r10 = v4100;

    // 0x141259ac1: mov rdi, r15
    rdi = v3487;

    // 0x141259acb: mov rcx, rdi
    rcx = v4180;

    // 0x141259ad2: mov r9, rdi
    r9 = v4180;

    // 0x141259afc: mov r8, rsi
    r8 = v4251;

    // 0x141259b09: mov rdi, r15
    rdi = v3487;

    // 0x141259b13: mov rcx, rdi
    rcx = v4266;

    // 0x141259b1a: mov r9, rdi
    r9 = v4266;

    // 0x141259b3f: add r14, rdx
    r14 = v3943;

    // 0x141259b42: mov rax, r9
    rax = v4326;

    // 0x141259b45: sub rax, r14
    rax = v4352;

    // 0x141259b59: mov r9, rcx
    r9 = v4372;

    // 0x141259b77: mov rdx, r12
    rdx = v2673;

    // 0x141259b8d: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x141259b9b: mov rsi, rcx
    rsi = v4437;

    // 0x141259b9e: mov r8, rcx
    r8 = v4437;

    // 0x141259ba1: xor rsi, rax
    rsi = t1;

    // 0x141259ba4: imul rsi, rax
    rsi = t2;

    // 0x141259ba8: mov rcx, rsi
    rcx = v4452;

    // 0x141259bab: shr rcx, 0x3c
    rcx = t3;

    // 0x141259baf: mov rdx, rsi
    rdx = v4452;

    // 0x141259bb2: shr rdx, 0x20
    rdx = t4;

    // 0x141259bb6: shr rdx, cl
    rdx = t5;

    // 0x141259bb9: xor rdx, rsi
    rdx = t6;

    // 0x141259bbc: imul rdx, rax
    rdx = t7;

    // 0x141259bca: mov rdi, r8
    rdi = v4443;

    // 0x141259bcd: xor rdi, rsi
    rdi = t8;

    // 0x141259bd0: imul rdi, rsi
    rdi = t9;

    // 0x141259bd4: mov rcx, rdi
    rcx = v4503;

    // 0x141259bd7: shr rcx, 0x3c
    rcx = t10;

    // 0x141259bdb: mov rax, rdi
    rax = v4503;

    // 0x141259bde: shr rax, 0x20
    rax = t11;

    // 0x141259be2: shr rax, cl
    rax = t12;

    // 0x141259be5: xor rax, rdi
    rax = t13;

    // 0x141259be8: imul rax, rsi
    rax = t14;

    // 0x141259bec: xor rdx, rax
    rdx = t15;

    // 0x141259bf9: mov rbx, r8
    rbx = v4443;

    // 0x141259bfc: xor r8, rdi
    r8 = t16;

    // 0x141259bff: imul r8, rdi
    r8 = t17;

    // 0x141259c03: mov rcx, r8
    rcx = v4561;

    // 0x141259c06: shr rcx, 0x3c
    rcx = t18;

    // 0x141259c0a: mov rsi, r8
    rsi = v4561;

    // 0x141259c0d: shr rsi, 0x20
    rsi = t19;

    // 0x141259c11: shr rsi, cl
    rsi = t20;

    // 0x141259c1e: xor rcx, rdx
    rcx = t21;

    // 0x141259c21: mov r10, rcx
    r10 = v4592;

    // 0x141259c2b: xor rsi, r8
    rsi = t22;

    // 0x141259c2e: imul rsi, rdi
    rsi = t23;

    // 0x141259c32: xor rsi, rax
    rsi = t24;

    // 0x141259c3f: mov rdi, rbx
    rdi = v4552;

    // 0x141259c49: xor rdi, rdx
    rdi = t25;

    // 0x141259c4c: imul rdi, rdx
    rdi = t26;

    // 0x141259c50: mov rcx, rdi
    rcx = v4652;

    // 0x141259c53: shr rcx, 0x3c
    rcx = t27;

    // 0x141259c57: mov r8, rdi
    r8 = v4652;

    // 0x141259c5a: shr r8, 0x20
    r8 = t28;

    // 0x141259c5e: shr r8, cl
    r8 = t29;

    // 0x141259c6b: xor rcx, rsi
    rcx = t30;

    // 0x141259c6e: mov rsi, rcx
    rsi = v4683;

    // 0x141259c78: xor r8, rdi
    r8 = t31;

    // 0x141259c7b: imul r8, rdx
    r8 = t32;

    // 0x141259c7f: xor r8, rax
    r8 = t33;

    // 0x141259c8c: xor rcx, r8
    rcx = t34;

    // 0x141259c8f: mov rdx, rcx
    rdx = v4723;

    // 0x141259ca3: mov rdi, r14
    rdi = v4344;

    // 0x141259cb1: add r14, r9
    r14 = v4376;

    // 0x141259cbe: sub r13, r14
    r13 = v4791;

    // 0x141259ccc: mov rcx, rsi
    rcx = v4690;

    // 0x141259ccf: or rcx, r10
    rcx = t35;

    // 0x141259cd5: or rcx, rdx
    rcx = t36;

    // 0x141259cd8: sete r10b
    r10 = t37;

    // 0x141259ce6: mov r8, rbx
    r8 = v4552;

    // 0x141259ce9: xor r8, rdx
    r8 = t38;

    // 0x141259cec: imul r8, rdx
    r8 = t39;

    // 0x141259cf0: mov rcx, r8
    rcx = v4854;

    // 0x141259cf3: shr rcx, 0x3c
    rcx = t40;

    // 0x141259cf7: mov rsi, r8
    rsi = v4854;

    // 0x141259cfa: shr rsi, 0x20
    rsi = t41;

    // 0x141259cfe: shr rsi, cl
    rsi = t42;

    // 0x141259d01: xor rsi, r8
    rsi = t43;

    // 0x141259d04: imul rsi, rdx
    rsi = t44;

    // 0x141259d08: xor rsi, rax
    rsi = t45;

    // 0x141259d12: mov rax, rsi
    rax = v4894;

    // 0x141259d15: sub rax, rdi
    rax = v4912;

    // 0x141259d18: sub rax, r9
    rax = v4914;

    // 0x141259d1b: sub rax, r13
    rax = v4922;

    // 0x141259d28: add r8, rax
    r8 = t46;

    // 0x141259d35: mov rdi, r15
    rdi = v3487;

    // 0x141259d38: mov r11, r15
    r11 = v3487;

    // 0x141259d42: mov rcx, r11
    rcx = v4961;

    // 0x141259d49: mov rdx, r11
    rdx = v4961;

    // 0x141259d64: mov rcx, r15
    rcx = v4999;

    // 0x141259d6b: mov rsi, r15
    rsi = v4999;

    // 0x141259d9d: mov r11, rdi
    r11 = v4950;

    // 0x141259da7: mov rcx, r11
    rcx = v5077;

    // 0x141259dae: mov rbx, r11
    rbx = v5077;

    // 0x141259dea: mov rax, rdi
    rax = v4950;

    // 0x141259dfb: mov rcx, rax
    rcx = v5186;

    // 0x141259e02: mov r15, rax
    r15 = v5186;

    // 0x141259e0c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x141259e10: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x141259e17: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x141259e1b: mov r9, qword ptr [rcx + 0x50]
    r9 = v2054;

    // 0x141259e26: mov r9, qword ptr [rcx + 0x88]
    r9 = v2058;

    // 0x141259e2d: mov r11, qword ptr [rcx + 0xc0]
    r11 = v2390;

    // 0x141259e3b: mov r11, qword ptr [rcx + 0xe8]
    r11 = v2051;

    // 0x141259e46: mov r11, qword ptr [rcx + 0x120]
    r11 = v2057;

    // 0x141259e51: mov r11, qword ptr [rcx + 0x170]
    r11 = v2049;

    // 0x141259e5f: mov r11, qword ptr [rcx + 0x198]
    r11 = v2729;

    // 0x141259e6a: mov r11, qword ptr [rcx + 0x1a0]
    r11 = v2742;

    // 0x141259e7f: mov r11, qword ptr [rbp - 0x88]
    r11 = v3142;

    // 0x141259e86: mov r12, qword ptr [rbp - 0x18]
    r12 = v2908;

    // 0x141259eba: mov r11, rcx
    r11 = v5385;

    // 0x141259ece: mov rcx, rdi
    rcx = v5403;

    // 0x141259ed5: mov r15, rdi
    r15 = v5403;

    // 0x141259ee9: mov rax, r15
    rax = v5443;

    // 0x141259eec: sub rax, qword ptr [rbp - 0x10]
    rax = v5450;

    // 0x141259ef0: sub rax, qword ptr [rbp - 0x98]
    rax = v5452;

    // 0x141259ef7: sub rax, r13
    rax = v5460;

    // 0x141259efa: sub rax, r8
    rax = v5468;

    // 0x141259f0a: add r14, qword ptr [rbp - 0x60]
    r14 = v5217;

    // 0x141259f0e: add r14, r13
    r14 = v5494;

    // 0x141259f11: add r14, r8
    r14 = v5502;

    // 0x141259f21: mov rdi, r11
    rdi = v5392;

    // 0x141259f28: add rax, rcx
    rax = v5520;

    // 0x141259f2f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5133;

    // 0x141259f33: or rcx, qword ptr [rbp - 0x80]
    rcx = v4801;

    // 0x141259f3b: mov r10, qword ptr [rbp - 0x78]
    r10 = v3725;

    // 0x141259f3f: mov rax, r10
    rax = v5573;

    // 0x141259f42: mov r14, qword ptr [rbp - 0x50]
    r14 = v4297;

    // 0x141259f46: or rax, r14
    rax = v5577;

    // 0x141259f49: or rax, rcx
    rax = v5555;

    // 0x141259f4c: mov r11, qword ptr [rbp - 0x68]
    r11 = v3894;

    // 0x141259f50: mov rsi, r11
    rsi = v5593;

    // 0x141259f53: or rsi, rdi
    rsi = v5528;

    // 0x141259f56: mov r8, rdi
    r8 = v5528;

    // 0x141259f59: or rsi, rax
    rsi = v5586;

    // 0x141259f5c: mov rax, qword ptr [rbp - 0xa0]
    rax = v4552;

    // 0x141259f63: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5232;

    // 0x141259f6a: sub rax, rcx
    rax = t47;

    // 0x141259f71: add rsi, rcx
    rsi = v5615;

    // 0x141259f7e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2846;

    // 0x141259f85: mov r13, qword ptr [rbp - 0x38]
    r13 = v5273;

    // 0x141259f89: sub rdx, r13
    rdx = t48;

    // 0x141259f8c: sub rdx, rcx
    rdx = t49;

    // 0x141259f99: add rax, rdx
    rax = t50;

    // 0x141259f9c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4723;

    // 0x141259fa3: or rdx, qword ptr [rbp - 0xb0]
    rdx = t51;

    // 0x141259fb5: or rdx, qword ptr [rbp - 0xb8]
    rdx = t52;

    // 0x141259fbc: setne dil
    rdi = t53;

    // 0x141259fc0: add rcx, r13
    rcx = t54;

    // 0x141259fcd: add rdx, rcx
    rdx = t55;

    // 0x141259fd0: or dil, r12b
    rdi = t56;

    // 0x141259fd3: and dil, bl
    rdi = t57;

    // 0x141259fd6: movzx ecx, dil
    rcx = t58;

    // 0x141259fda: mov rbx, r8
    rbx = v5604;

    // 0x141259fe1: or ecx, ebx
    rcx = t58;

    // 0x141259fe3: imul rax, rcx
    rax = t59;

    // 0x141259fe7: add rdx, rax
    rdx = t60;

    // 0x141259fea: mov r12, qword ptr [rbp - 0x30]
    r12 = v5299;

    // 0x141259fee: mov r8, r12
    r8 = v5775;

    // 0x141259ff1: mov rax, qword ptr [rbp - 0x88]
    rax = v3142;

    // 0x141259fff: add r8, rax
    r8 = v5779;

    // 0x14125a002: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2940;

    // 0x14125a00c: mov rax, rdi
    rax = v5803;

    // 0x14125a025: add r8, rax
    r8 = v5793;

    // 0x14125a028: sub r11, rax
    r11 = v5823;

    // 0x14125a02b: sub rdi, rax
    rdi = v5803;

    // 0x14125a02e: mov rax, r11
    rax = v5839;

    // 0x14125a035: add r8, rax
    r8 = v5831;

    // 0x14125a038: sub rdi, rax
    rdi = v5847;

    // 0x14125a03b: sub r11, rax
    r11 = v5839;

    // 0x14125a043: add r8, rdi
    r8 = v5861;

    // 0x14125a046: sub r11, rdi
    r11 = v5877;

    // 0x14125a04d: add r11, r8
    r11 = v5889;

    // 0x14125a050: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5260;

    // 0x14125a054: sub rdi, r12
    rdi = t61;

    // 0x14125a057: imul rdi, rcx
    rdi = t62;

    // 0x14125a05b: add rdi, r12
    rdi = t63;

    // 0x14125a068: mov ebx, r9d
    rbx = t64;

    // 0x14125a06b: and ebx, r13d
    rbx = t65;

    // 0x14125a06e: mov eax, r9d
    rax = t66;

    // 0x14125a071: and eax, 0x65d1f9
    rax = t67;

    // 0x14125a076: add eax, eax
    rax = t68;

    // 0x14125a078: lea r10d, [r9 - 0x1a2e07]
    r10 = t69;

    // 0x14125a07f: and r10d, r13d
    r10 = t70;

    // 0x14125a082: neg eax
    rax = t71;

    // 0x14125a084: lea r8d, [r9 + rax]
    r8 = t72;

    // 0x14125a088: add r8d, 0xffe5d1f9
    r8 = t73;

    // 0x14125a08f: and r8d, r13d
    r8 = t74;

    // 0x14125a092: mov r14, r9
    r14 = v5245;

    // 0x14125a095: shr r14, 0x18
    r14 = t75;

    // 0x14125a099: mov r12d, r14d
    r12 = t76;

    // 0x14125a09c: and r12d, r13d
    r12 = t77;

    // 0x14125a09f: mov rdi, r9
    rdi = v5245;

    // 0x14125a0a2: shr rdi, 0x17
    rdi = t78;

    // 0x14125a0a6: and edi, 0x145a9
    rdi = t79;

    // 0x14125a0b1: seta al
    rax = t80;

    // 0x14125a0b7: adc r14d, 0xa2d4
    r14 = t81;

    // 0x14125a0be: mov r10d, r14d
    r10 = t81;

    // 0x14125a0c1: sub r10d, edi
    r10 = t82;

    // 0x14125a0c4: sub r10d, eax
    r10 = t83;

    // 0x14125a0c7: mov ebx, r10d
    rbx = t83;

    // 0x14125a0ca: shl r10, 0x18
    r10 = t84;

    // 0x14125a0ce: or r8, r10
    r8 = t85;

    // 0x14125a0d1: and ebx, r13d
    rbx = t86;

    // 0x14125a0d4: and r14d, r13d
    r14 = t87;

    // 0x14125a0d7: mov r13, r9
    r13 = v5245;

    // 0x14125a0da: shr r13, 0x30
    r13 = t88;

    // 0x14125a0de: shr r9, 0x2f
    r9 = t89;

    // 0x14125a0e2: and r9d, 0x34de
    r9 = t90;

    // 0x14125a0ec: add edi, eax
    rdi = t91;

    // 0x14125a0ee: sete r10b
    r10 = t92;

    // 0x14125a0f2: and r10d, eax
    r10 = t93;

    // 0x14125a0fa: seta al
    rax = t94;

    // 0x14125a0fd: or eax, r10d
    rax = t95;

    // 0x14125a100: or eax, r9d
    rax = t96;

    // 0x14125a106: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x14125a10a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5534;

    // 0x14125a11c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5931;

    // 0x14125a128: adc r13w, 0
    r13 = t97;

    // 0x14125a135: sub r13d, eax
    r13 = t98;

    // 0x14125a142: and rax, r8
    rax = t99;

    // 0x14125a145: add r13d, 0xffff9a6f
    r13 = t100;

    // 0x14125a14c: shl r13, 0x30
    r13 = t101;

    // 0x14125a150: or rax, r13
    rax = t102;

    // 0x14125a153: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5286;

    // 0x14125a15a: sub rdx, rax
    rdx = t103;

    // 0x14125a15d: imul rdx, rcx
    rdx = t104;

    // 0x14125a161: add rdx, rax
    rdx = t105;

    // 0x14125a176: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2846;

    // 0x14125a17d: add rax, qword ptr [rbp - 0x38]
    rax = t106;

    // 0x14125a181: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5299;

    // 0x14125a185: sub rdx, rax
    rdx = t107;

    // 0x14125a192: add rcx, rdx
    rcx = t108;

    // 0x14125a1a2: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2831;

    // 0x14125a1a9: sub rsi, rax
    rsi = t109;

    // 0x14125a1ac: add rsi, rdx
    rsi = t110;

    // 0x14125a1af: mov r9, qword ptr [rbp - 0x68]
    r9 = v3894;

    // 0x14125a1b7: add rax, rcx
    rax = v6391;

    // 0x14125a1ba: sub rsi, rcx
    rsi = v6438;

    // 0x14125a1c7: sub rcx, rax
    rcx = t111;

    // 0x14125a1ca: mov rdx, rcx
    rdx = v6470;

    // 0x14125a1cd: mov r10, qword ptr [rbp - 0x50]
    r10 = v4297;

    // 0x14125a1d5: sub rsi, rdx
    rsi = v6460;

    // 0x14125a1d8: mov rdi, rsi
    rdi = v6486;

    // 0x14125a1e5: add rsi, rdi
    rsi = t112;

    // 0x14125a1e8: sub rcx, rdx
    rcx = v6470;

    // 0x14125a1eb: add rdx, rax
    rdx = v6452;

    // 0x14125a1ee: mov r11, qword ptr [rbp - 0x10]
    r11 = v5555;

    // 0x14125a1f6: sub rcx, rsi
    rcx = v6506;

    // 0x14125a1f9: add rdx, rsi
    rdx = v6514;

    // 0x14125a206: add rax, rdx
    rax = t113;

    // 0x14125a209: mov r13, qword ptr [rbp - 0x20]
    r13 = v5604;

    // 0x14125a211: add rax, rcx
    rax = v6546;

    // 0x14125a22a: mov r8, qword ptr [rbp - 0x60]
    r8 = v5217;

    // 0x14125a22e: mov rax, r8
    rax = v6589;

    // 0x14125a234: mov rdx, rax
    rdx = v6593;

    // 0x14125a237: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5247;

    // 0x14125a248: sub rdx, rsi
    rdx = v6605;

    // 0x14125a265: sub rax, rsi
    rax = v6593;

    // 0x14125a26b: mov rdx, rcx
    rdx = v6635;

    // 0x14125a272: sub rax, rdx
    rax = v6660;

    // 0x14125a286: sub rcx, rdx
    rcx = v6635;

    // 0x14125a28d: add rsi, rax
    rsi = v6704;

    // 0x14125a290: add rsi, rdx
    rsi = v6706;

    // 0x14125a293: sub rcx, rdi
    rcx = v6696;

    // 0x14125a296: add rsi, rdi
    rsi = v6714;

    // 0x14125a2aa: add rsi, rcx
    rsi = v6744;

    // 0x14125a2bf: mov rsi, r8
    rsi = v6589;

    // 0x14125a2c5: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4950;

    // 0x14125a2ea: sub rax, rdi
    rax = v6815;

    // 0x14125a2f7: add rax, qword ptr [rbp - 0xd8]
    rax = t114;

    // 0x14125a2fe: mov r11, qword ptr [rbp - 0x80]
    r11 = v4801;

    // 0x14125a306: add rdi, rdx
    rdi = v6857;

    // 0x14125a309: sub rax, rdx
    rax = v6847;

    // 0x14125a316: add rdx, rax
    rdx = t115;

    // 0x14125a319: add r8, rdi
    r8 = v6783;

    // 0x14125a31c: sub rsi, rdi
    rsi = v6785;

    // 0x14125a322: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5133;

    // 0x14125a32a: add r8, rdx
    r8 = v6887;

    // 0x14125a32d: sub rsi, rdx
    rsi = v6903;

    // 0x14125a341: add rax, r8
    rax = v6917;

    // 0x14125a365: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3514;

    // 0x14125a388: add rcx, rdx
    rcx = v6999;

    // 0x14125a390: sub rdx, rcx
    rdx = v6995;

    // 0x14125a39d: add rsi, rdx
    rsi = v7021;

    // 0x14125a3a4: sub rdx, rsi
    rdx = v7013;

    // 0x14125a3b1: lea rdi, [rdx + r8]
    rdi = v7043;

    // 0x14125a3b9: sub rdx, rdi
    rdx = v7035;

    // 0x14125a3c6: add r9, rdx
    r9 = v7059;

    // 0x14125a3cd: sub rdx, r9
    rdx = v7051;

    // 0x14125a3da: add r10, rdx
    r10 = v7081;

    // 0x14125a3e1: sub rdx, r10
    rdx = v7073;

    // 0x14125a3e4: add rdx, r8
    rdx = v7043;

    // 0x14125a3eb: add rax, r14
    rax = v6603;

    // 0x14125a3ee: add rax, rcx
    rax = v7115;

    // 0x14125a3f1: add rax, rsi
    rax = v7123;

    // 0x14125a3f4: add rax, rdi
    rax = v7131;

    // 0x14125a3f7: add rax, r9
    rax = v7139;

    // 0x14125a3fa: add rax, r10
    rax = v7147;

    // 0x14125a3fd: add rax, rdx
    rax = v7155;

    // 0x14125a418: pop rbp
    rbp = v2057;

    // 0x1403ff9e2: mov rsp, r12
    rsp = v6237;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5629;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5767;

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
    r9 = v6274;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5909;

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
    rdx = v6361;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ff9f2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t116;
    *(uint8_t*)0x7fff001fee4e = t117;
    *(uint8_t*)0x7fff001fee4d = t118;
    *(uint8_t*)0x7fff001fee4c = t119;
    *(uint8_t*)0x7fff001fee4b = t120;
    *(uint8_t*)0x7fff001fee4a = t121;
    *(uint8_t*)0x7fff001fee49 = t122;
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
    *(uint8_t*)0x7fff001fee77 = t123;
    *(uint8_t*)0x7fff001fee76 = t124;
    *(uint8_t*)0x7fff001fee75 = t125;
    *(uint8_t*)0x7fff001fee74 = t126;
    *(uint8_t*)0x7fff001fee73 = t127;
    *(uint8_t*)0x7fff001fee72 = t128;
    *(uint8_t*)0x7fff001fee71 = t129;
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
    *(uint8_t*)0x7fff001fee97 = t130;
    *(uint8_t*)0x7fff001fee96 = t131;
    *(uint8_t*)0x7fff001fee95 = t132;
    *(uint8_t*)0x7fff001fee94 = t133;
    *(uint8_t*)0x7fff001fee93 = t134;
    *(uint8_t*)0x7fff001fee92 = t135;
    *(uint8_t*)0x7fff001fee91 = t136;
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
    *(uint8_t*)0x7fff001feecf = t137;
    *(uint8_t*)0x7fff001feece = t138;
    *(uint8_t*)0x7fff001feecd = t139;
    *(uint8_t*)0x7fff001feecc = t140;
    *(uint8_t*)0x7fff001feecb = t141;
    *(uint8_t*)0x7fff001feeca = t142;
    *(uint8_t*)0x7fff001feec9 = t143;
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
    *(uint8_t*)0x7fff001fee27 = t144;
    *(uint8_t*)0x7fff001fee26 = t145;
    *(uint8_t*)0x7fff001fee25 = t146;
    *(uint8_t*)0x7fff001fee24 = t147;
    *(uint8_t*)0x7fff001fee23 = t148;
    *(uint8_t*)0x7fff001fee22 = t149;
    *(uint8_t*)0x7fff001fee21 = t150;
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
    *(uint8_t*)0x7fff001fef2f = t151;
    *(uint8_t*)0x7fff001fef2e = t152;
    *(uint8_t*)0x7fff001fef2d = t153;
    *(uint8_t*)0x7fff001fef2c = t154;
    *(uint8_t*)0x7fff001fef2b = t155;
    *(uint8_t*)0x7fff001fef2a = t156;
    *(uint8_t*)0x7fff001fef29 = t157;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t158;
    *(uint8_t*)0x7fff001fef3e = t159;
    *(uint8_t*)0x7fff001fef3d = t160;
    *(uint8_t*)0x7fff001fef3c = t161;
    *(uint8_t*)0x7fff001fef3b = t162;
    *(uint8_t*)0x7fff001fef3a = t163;
    *(uint8_t*)0x7fff001fef39 = t164;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t165;
    *(uint8_t*)0x7fff001fef46 = t166;
    *(uint8_t*)0x7fff001fef45 = t167;
    *(uint8_t*)0x7fff001fef44 = t168;
    *(uint8_t*)0x7fff001fef43 = t169;
    *(uint8_t*)0x7fff001fef42 = t170;
    *(uint8_t*)0x7fff001fef41 = t171;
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
    *(uint8_t*)0x7fff001fef67 = t172;
    *(uint8_t*)0x7fff001fef66 = t173;
    *(uint8_t*)0x7fff001fef65 = t174;
    *(uint8_t*)0x7fff001fef64 = t175;
    *(uint8_t*)0x7fff001fef63 = t176;
    *(uint8_t*)0x7fff001fef62 = t177;
    *(uint8_t*)0x7fff001fef61 = t178;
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
    *(uint8_t*)0x7fff001fef97 = t179;
    *(uint8_t*)0x7fff001fef96 = t180;
    *(uint8_t*)0x7fff001fef95 = t181;
    *(uint8_t*)0x7fff001fef94 = t182;
    *(uint8_t*)0x7fff001fef93 = t183;
    *(uint8_t*)0x7fff001fef92 = t184;
    *(uint8_t*)0x7fff001fef91 = t185;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t186;
    *(uint8_t*)0x7fff001fef9e = t187;
    *(uint8_t*)0x7fff001fef9d = t188;
    *(uint8_t*)0x7fff001fef9c = t189;
    *(uint8_t*)0x7fff001fef9b = t190;
    *(uint8_t*)0x7fff001fef9a = t191;
    *(uint8_t*)0x7fff001fef99 = t192;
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
    *(uint8_t*)0x7fff001fefb7 = t193;
    *(uint8_t*)0x7fff001fefb6 = t194;
    *(uint8_t*)0x7fff001fefb5 = t195;
    *(uint8_t*)0x7fff001fefb4 = t196;
    *(uint8_t*)0x7fff001fefb3 = t197;
    *(uint8_t*)0x7fff001fefb2 = t198;
    *(uint8_t*)0x7fff001fefb1 = t199;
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

    // 0x140396d27: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141048660: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14104866e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141048680: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141048692: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1410486a7: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141259642: push rbp
    *(uint8_t*)0x7fff001fee37 = t172;
    *(uint8_t*)0x7fff001fee36 = t173;
    *(uint8_t*)0x7fff001fee35 = t174;
    *(uint8_t*)0x7fff001fee34 = t175;
    *(uint8_t*)0x7fff001fee33 = t176;
    *(uint8_t*)0x7fff001fee32 = t177;
    *(uint8_t*)0x7fff001fee31 = t178;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141259655: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2831;

    // 0x141259686: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x66f6696e0aec994e;

    // 0x1412596ae: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2908;

    // 0x141259733: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125973b: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141259750: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xe1;
    *(uint8_t*)0x7fff001fedae = 0x9d;
    *(uint8_t*)0x7fff001fedad = 0x4d;
    *(uint8_t*)0x7fff001fedac = 0x24;
    *(uint8_t*)0x7fff001fedab = 0x66;
    *(uint8_t*)0x7fff001fedaa = 0x3f;
    *(uint8_t*)0x7fff001feda9 = 0xcc;
    *(uint64_t*)0x7fff001feda8 = v3142;

    // 0x141259808: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2940;

    // 0x141259888: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbf7fbaf7c14a1121;

    // 0x141259898: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3514;

    // 0x14125994d: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3725;

    // 0x1412599a6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbcf35648cd58d338;

    // 0x1412599de: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3894;

    // 0x1412599ec: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0xfc;
    *(uint8_t*)0x7fff001fed46 = 0x5f;
    *(uint8_t*)0x7fff001fed45 = 0x10;
    *(uint8_t*)0x7fff001fed44 = 0x85;
    *(uint8_t*)0x7fff001fed43 = 0x57;
    *(uint8_t*)0x7fff001fed42 = 0xb4;
    *(uint8_t*)0x7fff001fed41 = 0xd7;
    *(uint64_t*)0x7fff001fed40 = v3925;

    // 0x141259af5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf09f370f5e13f60d;

    // 0x141259b2a: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4297;

    // 0x141259b38: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x13;
    *(uint8_t*)0x7fff001fed4e = 0xcf;
    *(uint8_t*)0x7fff001fed4d = 0xf;
    *(uint8_t*)0x7fff001fed4c = 0x9f;
    *(uint8_t*)0x7fff001fed4b = 0xd3;
    *(uint8_t*)0x7fff001fed4a = 0x41;
    *(uint8_t*)0x7fff001fed49 = 0x93;
    *(uint64_t*)0x7fff001fed48 = v4326;

    // 0x141259b66: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4b0cf831035f4bbf;

    // 0x141259b69: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141259b7a: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x141259b80: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4b0cf831035f4bc0;

    // 0x141259b83: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xa;
    *(uint8_t*)0x7fff001fedf6 = 0xed;
    *(uint8_t*)0x7fff001fedf5 = 0xf2;
    *(uint8_t*)0x7fff001fedf4 = 0x98;
    *(uint8_t*)0x7fff001fedf3 = 0x93;
    *(uint8_t*)0x7fff001fedf2 = 0xf6;
    *(uint8_t*)0x7fff001fedf1 = 0x90;
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x141259c24: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t200;
    *(uint8_t*)0x7fff001fed86 = t201;
    *(uint8_t*)0x7fff001fed85 = t202;
    *(uint8_t*)0x7fff001fed84 = t203;
    *(uint8_t*)0x7fff001fed83 = t204;
    *(uint8_t*)0x7fff001fed82 = t205;
    *(uint8_t*)0x7fff001fed81 = t206;
    *(uint64_t*)0x7fff001fed80 = v4592;

    // 0x141259c42: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t207;
    *(uint8_t*)0x7fff001fed96 = t208;
    *(uint8_t*)0x7fff001fed95 = t209;
    *(uint8_t*)0x7fff001fed94 = t210;
    *(uint8_t*)0x7fff001fed93 = t211;
    *(uint8_t*)0x7fff001fed92 = t212;
    *(uint8_t*)0x7fff001fed91 = t213;
    *(uint64_t*)0x7fff001fed90 = v4552;

    // 0x141259c71: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t214;
    *(uint8_t*)0x7fff001fed7e = t215;
    *(uint8_t*)0x7fff001fed7d = t216;
    *(uint8_t*)0x7fff001fed7c = t217;
    *(uint8_t*)0x7fff001fed7b = t218;
    *(uint8_t*)0x7fff001fed7a = t219;
    *(uint8_t*)0x7fff001fed79 = t220;
    *(uint64_t*)0x7fff001fed78 = v4683;

    // 0x141259c92: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t221;
    *(uint8_t*)0x7fff001fed8e = t222;
    *(uint8_t*)0x7fff001fed8d = t223;
    *(uint8_t*)0x7fff001fed8c = t224;
    *(uint8_t*)0x7fff001fed8b = t225;
    *(uint8_t*)0x7fff001fed8a = t226;
    *(uint8_t*)0x7fff001fed89 = t227;
    *(uint64_t*)0x7fff001fed88 = v4723;

    // 0x141259c9f: mov dword ptr [rbp - 0x20], r12d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141259ca6: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4344;

    // 0x141259caa: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4376;

    // 0x141259cc4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4801;

    // 0x141259d0b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t228;
    *(uint8_t*)0x7fff001fed5e = t229;
    *(uint8_t*)0x7fff001fed5d = t230;
    *(uint8_t*)0x7fff001fed5c = t231;
    *(uint8_t*)0x7fff001fed5b = t232;
    *(uint8_t*)0x7fff001fed5a = t233;
    *(uint8_t*)0x7fff001fed59 = t234;
    *(uint64_t*)0x7fff001fed58 = v4894;

    // 0x141259dd2: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5133;

    // 0x141259ded: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x48;
    *(uint8_t*)0x7fff001fed66 = 0xfa;
    *(uint8_t*)0x7fff001fed65 = 0xaa;
    *(uint8_t*)0x7fff001fed64 = 0x3b;
    *(uint8_t*)0x7fff001fed63 = 0x93;
    *(uint8_t*)0x7fff001fed62 = 0x6b;
    *(uint8_t*)0x7fff001fed61 = 0x79;
    *(uint64_t*)0x7fff001fed60 = v4950;

    // 0x141259e13: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xc2;
    *(uint8_t*)0x7fff001fedd6 = 0x8a;
    *(uint8_t*)0x7fff001fedd5 = 0x9a;
    *(uint8_t*)0x7fff001fedd4 = 0x8f;
    *(uint8_t*)0x7fff001fedd3 = 0x9f;
    *(uint8_t*)0x7fff001fedd2 = 0x79;
    *(uint8_t*)0x7fff001fedd1 = 0x58;
    *(uint64_t*)0x7fff001fedd0 = v5217;

    // 0x141259e1f: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t235;
    *(uint8_t*)0x7fff001feda6 = t236;
    *(uint8_t*)0x7fff001feda5 = t237;
    *(uint8_t*)0x7fff001feda4 = t238;
    *(uint8_t*)0x7fff001feda3 = t239;
    *(uint8_t*)0x7fff001feda2 = t240;
    *(uint8_t*)0x7fff001feda1 = t241;
    *(uint64_t*)0x7fff001feda0 = v5232;

    // 0x141259e34: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v5247;

    // 0x141259e42: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t242;
    *(uint8_t*)0x7fff001fee0e = t243;
    *(uint8_t*)0x7fff001fee0d = t244;
    *(uint8_t*)0x7fff001fee0c = t245;
    *(uint8_t*)0x7fff001fee0b = t246;
    *(uint8_t*)0x7fff001fee0a = t247;
    *(uint8_t*)0x7fff001fee09 = t248;
    *(uint64_t*)0x7fff001fee08 = v5260;

    // 0x141259e4d: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t249;
    *(uint8_t*)0x7fff001fedfe = t250;
    *(uint8_t*)0x7fff001fedfd = t251;
    *(uint8_t*)0x7fff001fedfc = t252;
    *(uint8_t*)0x7fff001fedfb = t253;
    *(uint8_t*)0x7fff001fedfa = t254;
    *(uint8_t*)0x7fff001fedf9 = t255;
    *(uint64_t*)0x7fff001fedf8 = v5273;

    // 0x141259e58: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t256;
    *(uint8_t*)0x7fff001fed76 = t257;
    *(uint8_t*)0x7fff001fed75 = t258;
    *(uint8_t*)0x7fff001fed74 = t259;
    *(uint8_t*)0x7fff001fed73 = t260;
    *(uint8_t*)0x7fff001fed72 = t261;
    *(uint8_t*)0x7fff001fed71 = t262;
    *(uint64_t*)0x7fff001fed70 = v5286;

    // 0x141259e66: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0xae;
    *(uint8_t*)0x7fff001fee06 = 0x74;
    *(uint8_t*)0x7fff001fee05 = 0xf2;
    *(uint8_t*)0x7fff001fee04 = 0x4e;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3c;
    *(uint8_t*)0x7fff001fee01 = 0x5;
    *(uint64_t*)0x7fff001fee00 = v5299;

    // 0x141259e71: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x59;
    *(uint8_t*)0x7fff001fedde = 0x5f;
    *(uint8_t*)0x7fff001feddd = 0x1e;
    *(uint8_t*)0x7fff001feddc = 0x29;
    *(uint8_t*)0x7fff001feddb = 0x84;
    *(uint8_t*)0x7fff001fedda = 0xf4;
    *(uint8_t*)0x7fff001fedd9 = 0xbe;
    *(uint64_t*)0x7fff001fedd8 = v5312;

    // 0x141259e8a: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v5327;

    // 0x141259ea9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xee996b4294a24965;

    // 0x141259f2b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x41;
    *(uint8_t*)0x7fff001fee1e = 0x32;
    *(uint8_t*)0x7fff001fee1d = 0xed;
    *(uint8_t*)0x7fff001fee1c = 0xb2;
    *(uint8_t*)0x7fff001fee1b = 0x37;
    *(uint8_t*)0x7fff001fee1a = 0x41;
    *(uint8_t*)0x7fff001fee19 = 0x63;
    *(uint64_t*)0x7fff001fee18 = v5534;

    // 0x141259f37: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5555;

    // 0x141259fd6: movzx ecx, dil
    *(bytes<0>*)<sym> = t263;
    *(bytes<0>*)<sym> = t264;

    // 0x141259fdd: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5604;

    // 0x14125a05e: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t265;
    *(uint8_t*)0x7fff001fee0e = t266;
    *(uint8_t*)0x7fff001fee0d = t267;
    *(uint8_t*)0x7fff001fee0c = t268;
    *(uint8_t*)0x7fff001fee0b = t269;
    *(uint8_t*)0x7fff001fee0a = t270;
    *(uint8_t*)0x7fff001fee09 = t271;
    *(uint64_t*)0x7fff001fee08 = v5931;

    // 0x14125a068: mov ebx, r9d
    *(bytes<0>*)<sym> = t272;

    // 0x14125a06b: and ebx, r13d
    *(bytes<0>*)<sym> = t273;

    // 0x14125a06e: mov eax, r9d
    *(bytes<0>*)<sym> = t272;

    // 0x14125a071: and eax, 0x65d1f9
    *(bytes<0>*)<sym> = t274;

    // 0x14125a076: add eax, eax
    *(bytes<0>*)<sym> = t275;

    // 0x14125a078: lea r10d, [r9 - 0x1a2e07]
    *(bytes<0>*)<sym> = t276;

    // 0x14125a07f: and r10d, r13d
    *(bytes<0>*)<sym> = t277;

    // 0x14125a082: neg eax
    *(bytes<0>*)<sym> = t278;

    // 0x14125a084: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t279;

    // 0x14125a088: add r8d, 0xffe5d1f9
    *(bytes<0>*)<sym> = t280;

    // 0x14125a08f: and r8d, r13d
    *(bytes<0>*)<sym> = t281;

    // 0x14125a099: mov r12d, r14d
    *(bytes<0>*)<sym> = t282;

    // 0x14125a09c: and r12d, r13d
    *(bytes<0>*)<sym> = t283;

    // 0x14125a0a6: and edi, 0x145a9
    *(bytes<0>*)<sym> = t284;

    // 0x14125a0ae: cmp r8d, r10d
    *(bytes<0>*)<sym> = t285;

    // 0x14125a0b4: cmp r10d, ebx
    *(bytes<0>*)<sym> = t286;

    // 0x14125a0b7: adc r14d, 0xa2d4
    *(bytes<0>*)<sym> = t287;

    // 0x14125a0c1: sub r10d, edi
    *(bytes<0>*)<sym> = t288;

    // 0x14125a0c4: sub r10d, eax
    *(bytes<0>*)<sym> = t289;

    // 0x14125a0d1: and ebx, r13d
    *(bytes<0>*)<sym> = t290;

    // 0x14125a0d4: and r14d, r13d
    *(bytes<0>*)<sym> = t291;

    // 0x14125a0e2: and r9d, 0x34de
    *(bytes<0>*)<sym> = t292;

    // 0x14125a0ec: add edi, eax
    *(bytes<0>*)<sym> = t293;

    // 0x14125a0f2: and r10d, eax
    *(bytes<0>*)<sym> = t294;

    // 0x14125a0f7: cmp ebx, r14d
    *(bytes<0>*)<sym> = t295;

    // 0x14125a0fd: or eax, r10d
    *(bytes<0>*)<sym> = t296;

    // 0x14125a100: or eax, r9d
    *(bytes<0>*)<sym> = t297;

    // 0x14125a103: cmp r14d, r12d
    *(bytes<0>*)<sym> = t298;

    // 0x14125a10e: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x41;
    *(uint8_t*)0x7fff001fee46 = 0x32;
    *(uint8_t*)0x7fff001fee45 = 0xed;
    *(uint8_t*)0x7fff001fee44 = 0xb2;
    *(uint8_t*)0x7fff001fee43 = 0x37;
    *(uint8_t*)0x7fff001fee42 = 0x41;
    *(uint8_t*)0x7fff001fee41 = 0x63;
    *(uint64_t*)0x7fff001fee40 = v6239;

    // 0x14125a112: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t299;
    *(uint8_t*)0x7fff001fee4e = t300;
    *(uint8_t*)0x7fff001fee4d = t301;
    *(uint8_t*)0x7fff001fee4c = t302;
    *(uint8_t*)0x7fff001fee4b = t303;
    *(uint8_t*)0x7fff001fee4a = t304;
    *(uint8_t*)0x7fff001fee49 = t305;
    *(uint64_t*)0x7fff001fee48 = v5629;

    // 0x14125a117: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t306;
    *(uint8_t*)0x7fff001fee76 = t307;
    *(uint8_t*)0x7fff001fee75 = t308;
    *(uint8_t*)0x7fff001fee74 = t309;
    *(uint8_t*)0x7fff001fee73 = t310;
    *(uint8_t*)0x7fff001fee72 = t311;
    *(uint8_t*)0x7fff001fee71 = t312;
    *(uint64_t*)0x7fff001fee70 = v5767;

    // 0x14125a120: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t313;
    *(uint8_t*)0x7fff001fef2e = t314;
    *(uint8_t*)0x7fff001fef2d = t315;
    *(uint8_t*)0x7fff001fef2c = t316;
    *(uint8_t*)0x7fff001fef2b = t317;
    *(uint8_t*)0x7fff001fef2a = t318;
    *(uint8_t*)0x7fff001fef29 = t319;
    *(uint64_t*)0x7fff001fef28 = v6274;

    // 0x14125a12d: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0xe1;
    *(uint8_t*)0x7fff001fef36 = 0x9d;
    *(uint8_t*)0x7fff001fef35 = 0x4d;
    *(uint8_t*)0x7fff001fef34 = 0x24;
    *(uint8_t*)0x7fff001fef33 = 0x66;
    *(uint8_t*)0x7fff001fef32 = 0x3f;
    *(uint8_t*)0x7fff001fef31 = 0xcc;
    *(uint64_t*)0x7fff001fef30 = v5909;

    // 0x14125a135: sub r13d, eax
    *(bytes<0>*)<sym> = t320;

    // 0x14125a145: add r13d, 0xffff9a6f
    *(bytes<0>*)<sym> = t321;

    // 0x14125a164: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t322;
    *(uint8_t*)0x7fff001fefb6 = t323;
    *(uint8_t*)0x7fff001fefb5 = t324;
    *(uint8_t*)0x7fff001fefb4 = t325;
    *(uint8_t*)0x7fff001fefb3 = t326;
    *(uint8_t*)0x7fff001fefb2 = t327;
    *(uint8_t*)0x7fff001fefb1 = t328;
    *(uint64_t*)0x7fff001fefb0 = v6361;

    // 0x14125a214: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t329;
    *(uint8_t*)0x7fff001fefde = t330;
    *(uint8_t*)0x7fff001fefdd = t331;
    *(uint8_t*)0x7fff001fefdc = t332;
    *(uint8_t*)0x7fff001fefdb = t333;
    *(uint8_t*)0x7fff001fefda = t334;
    *(uint8_t*)0x7fff001fefd9 = t335;
    *(uint64_t*)0x7fff001fefd8 = v6560;

    // 0x14125a2ad: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3b;
    *(uint8_t*)0x7fff001fefe1 = 0xf8;
    *(uint64_t*)0x7fff001fefe0 = v6752;

    // 0x14125a344: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x48;
    *(uint8_t*)0x7fff001fefee = 0xfa;
    *(uint8_t*)0x7fff001fefed = 0xaa;
    *(uint8_t*)0x7fff001fefec = 0x3b;
    *(uint8_t*)0x7fff001fefeb = 0x93;
    *(uint8_t*)0x7fff001fefea = 0x6b;
    *(uint8_t*)0x7fff001fefe9 = 0x79;
    *(uint64_t*)0x7fff001fefe8 = v6947;

    // 0x14125a353: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x24;
    *(uint8_t*)0x7fff001feff6 = 0x8d;
    *(uint8_t*)0x7fff001feff5 = 0xdd;
    *(uint8_t*)0x7fff001feff4 = 0x8f;
    *(uint8_t*)0x7fff001feff3 = 0xac;
    *(uint8_t*)0x7fff001feff2 = 0x83;
    *(uint8_t*)0x7fff001feff1 = 0xc5;
    *(uint64_t*)0x7fff001feff0 = v6966;

    // 0x1403ff9e5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x1403ff9ea;

    // 0x1403ff9f2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x1403ff9f6;

    // 0xe19d4d24664013b6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = 0xe6;
```

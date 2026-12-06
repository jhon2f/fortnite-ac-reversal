# Devirtualized pseudocode — chain driver_1403c2bfc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c2bfc` |
| seed | `0xb0573a4f6ada7008` |
| insns_emulated | `4000` |
| expected_insns | `828` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafe569` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 780 |
| raw mem_writes | 7303 |
| stmts after lifting | 8083 |
| constant-only writes before fold | 7365 |
| constant-only writes after fold  | 7365 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 6792 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafe56b
```

## CSE common sub-expressions

```
    t1 = (v4293 ^ v4289)
    t2 = (v4295 * v4289)
    t3 = (v4306 >> 0x3c)
    t4 = (v4315 >> 0x20)
    t5 = (v4317 >> (zext<64>(extract<7:0>(v4308)) & 0x3f))
    t6 = (v4324 ^ v4302)
    t7 = (v4340 ^ v4338)
    t8 = (v4342 * v4338)
    t9 = (v4353 >> 0x3c)
   t10 = (v4362 >> 0x20)
   t11 = (v4364 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t12 = (v4331 * v4289)
   t13 = (v4371 ^ v4349)
   t14 = (v4382 * v4338)
   t15 = (v4395 ^ v4393)
   t16 = (v4397 * v4393)
   t17 = (v4408 >> 0x3c)
   t18 = (v4417 >> 0x20)
   t19 = (v4419 >> (zext<64>(extract<7:0>(v4410)) & 0x3f))
   t20 = (v4426 ^ v4404)
   t21 = (v4433 * v4393)
   t22 = (v4440 ^ v4389)
   t23 = (v4451 ^ v4444)
   t24 = (v4462 ^ v4460)
   t25 = (v4464 * v4460)
   t26 = (v4475 >> 0x3c)
   t27 = (v4484 >> 0x20)
   t28 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t29 = (v4493 ^ v4471)
   t30 = (v4500 * v4460)
   t31 = (v4507 ^ v4389)
   t32 = (v4518 ^ v4511)
   t33 = (v4378 ^ v4389)
   t34 = (v4570 + v4552)
   t35 = (v4520 | v4453)
   t36 = concat(0x0, ((v4592 == 1) ? 0x1 : 0x0))
   t37 = (v4598 ^ v4596)
   t38 = (v4600 * v4596)
   t39 = (v4611 >> 0x3c)
   t40 = (v4620 >> 0x20)
   t41 = (v4622 >> (zext<64>(extract<7:0>(v4613)) & 0x3f))
   t42 = (v4629 ^ v4607)
   t43 = (v4636 * v4596)
   t44 = (v4643 ^ v4389)
   t45 = concat(0x0, ((v4662 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4672)
   t47 = (v4572 * v4680)
   t48 = (v4823 - v4797)
   t49 = (v5108 - v5115)
   t50 = (v5131 + v5123)
   t51 = (v5231 - v5223)
   t52 = (v5283 + v5233)
   t53 = (v5544 - v5542)
   t54 = (v5666 - v5223)
   t55 = (v5692 + v5684)
   t56 = (v5542 + v2966)
   t57 = (v5710 + v5722)
   t58 = (v5848 - v5804)
   t59 = (v5971 - v5973)
   t60 = (v6004 + v5973)
   t61 = zext<?>(v6068)
   t62 = zext<?>(v6076)
   t63 = zext<?>(v6100)
   t64 = (v6066 >> 0x18)
   t65 = zext<?>(v6140)
   t66 = zext<?>(v6143)
   t67 = concat(0x0, (((~(v6160) & ~(v6164)) == 1) ? 0x1 : 0x0))
   t68 = concat(0x0, (((~(v6177) & ~(v6181)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v6202)
   t70 = zext<?>(v6213)
   t71 = zext<?>(v6221)
   t72 = zext<?>(v6230)
   t73 = zext<?>(v6239)
   t74 = (v6231 << 0x18)
   t75 = (v6261 >> 0x30)
   t76 = zext<?>(v6292)
   t77 = concat(0x0, (((~(v6337) & ~(v6341)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v6345)
   t79 = concat(0x0, ((v6366 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v6370)
   t81 = zext<?>(v6378)
   t82 = concat(0x0, (((~(v6395) & ~(v6399)) == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v6457)
   t84 = zext<?>(v6466)
   t85 = concat(0x0, ((v6487 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v6491)
   t87 = zext<?>(v6499)
   t88 = zext<?>(v6507)
   t89 = zext<?>(v6516)
   t90 = zext<?>(v6523)
   t91 = zext<?>(v6532)
   t92 = zext<?>(v6541)
   t93 = (v6254 & v6550)
   t94 = (v6542 << 0x30)
   t95 = (v6552 | v6559)
   t96 = (v6573 - v6566)
   t97 = (v6583 + v6566)
   t98 = (v6689 - v6687)
   t99 = (v6699 + v6691)
  t100 = (v6721 - v6713)
  t101 = (v5659 - v6713)
  t102 = (v6751 + v6743)
  t103 = (v6713 + v2966)
  t104 = (v6777 + v6769)
  t105 = (v6812 * v6820)
  t106 = (v6826 * v6820)
  t107 = (v6832 + v6828)
  t108 = (v6854 + v6846)
  t109 = (v6876 + v6868)
  t110 = (v6898 + v6890)
  t111 = (v6822 + v3133)
  t112 = (v6952 + v6944)
  t113 = (v6954 + v6403)
  t114 = extract<63:56>(v2048)
  t115 = extract<55:48>(v2048)
  t116 = extract<47:40>(v2048)
  t117 = extract<39:32>(v2048)
  t118 = extract<31:24>(v2048)
  t119 = extract<23:16>(v2048)
  t120 = extract<15:8>(v2048)
  t121 = extract<63:56>(v2050)
  t122 = extract<55:48>(v2050)
  t123 = extract<47:40>(v2050)
  t124 = extract<39:32>(v2050)
  t125 = extract<31:24>(v2050)
  t126 = extract<23:16>(v2050)
  t127 = extract<15:8>(v2050)
  t128 = extract<63:56>(v2054)
  t129 = extract<55:48>(v2054)
  t130 = extract<47:40>(v2054)
  t131 = extract<39:32>(v2054)
  t132 = extract<31:24>(v2054)
  t133 = extract<23:16>(v2054)
  t134 = extract<15:8>(v2054)
  t135 = extract<63:56>(v2058)
  t136 = extract<55:48>(v2058)
  t137 = extract<47:40>(v2058)
  t138 = extract<39:32>(v2058)
  t139 = extract<31:24>(v2058)
  t140 = extract<23:16>(v2058)
  t141 = extract<15:8>(v2058)
  t142 = extract<63:56>(v2056)
  t143 = extract<55:48>(v2056)
  t144 = extract<47:40>(v2056)
  t145 = extract<39:32>(v2056)
  t146 = extract<31:24>(v2056)
  t147 = extract<23:16>(v2056)
  t148 = extract<15:8>(v2056)
  t149 = extract<63:56>(v2051)
  t150 = extract<55:48>(v2051)
  t151 = extract<47:40>(v2051)
  t152 = extract<39:32>(v2051)
  t153 = extract<31:24>(v2051)
  t154 = extract<23:16>(v2051)
  t155 = extract<15:8>(v2051)
  t156 = extract<63:56>(v2053)
  t157 = extract<55:48>(v2053)
  t158 = extract<47:40>(v2053)
  t159 = extract<39:32>(v2053)
  t160 = extract<31:24>(v2053)
  t161 = extract<23:16>(v2053)
  t162 = extract<15:8>(v2053)
  t163 = extract<63:56>(v2055)
  t164 = extract<55:48>(v2055)
  t165 = extract<47:40>(v2055)
  t166 = extract<39:32>(v2055)
  t167 = extract<31:24>(v2055)
  t168 = extract<23:16>(v2055)
  t169 = extract<15:8>(v2055)
  t170 = extract<63:56>(v2057)
  t171 = extract<55:48>(v2057)
  t172 = extract<47:40>(v2057)
  t173 = extract<39:32>(v2057)
  t174 = extract<31:24>(v2057)
  t175 = extract<23:16>(v2057)
  t176 = extract<15:8>(v2057)
  t177 = extract<63:56>(v2403)
  t178 = extract<55:48>(v2403)
  t179 = extract<47:40>(v2403)
  t180 = extract<39:32>(v2403)
  t181 = extract<31:24>(v2403)
  t182 = extract<23:16>(v2403)
  t183 = extract<15:8>(v2403)
  t184 = extract<63:56>(v2059)
  t185 = extract<55:48>(v2059)
  t186 = extract<47:40>(v2059)
  t187 = extract<39:32>(v2059)
  t188 = extract<31:24>(v2059)
  t189 = extract<23:16>(v2059)
  t190 = extract<15:8>(v2059)
  t191 = extract<63:56>(v2049)
  t192 = extract<55:48>(v2049)
  t193 = extract<47:40>(v2049)
  t194 = extract<39:32>(v2049)
  t195 = extract<31:24>(v2049)
  t196 = extract<23:16>(v2049)
  t197 = extract<15:8>(v2049)
  t198 = extract<63:56>(v3068)
  t199 = extract<55:48>(v3068)
  t200 = extract<47:40>(v3068)
  t201 = extract<39:32>(v3068)
  t202 = extract<31:24>(v3068)
  t203 = extract<23:16>(v3068)
  t204 = extract<15:8>(v3068)
  t205 = extract<63:56>(v3081)
  t206 = extract<55:48>(v3081)
  t207 = extract<47:40>(v3081)
  t208 = extract<39:32>(v3081)
  t209 = extract<31:24>(v3081)
  t210 = extract<23:16>(v3081)
  t211 = extract<15:8>(v3081)
  t212 = extract<63:56>(v3094)
  t213 = extract<55:48>(v3094)
  t214 = extract<47:40>(v3094)
  t215 = extract<39:32>(v3094)
  t216 = extract<31:24>(v3094)
  t217 = extract<23:16>(v3094)
  t218 = extract<15:8>(v3094)
  t219 = extract<63:56>(v3107)
  t220 = extract<55:48>(v3107)
  t221 = extract<47:40>(v3107)
  t222 = extract<39:32>(v3107)
  t223 = extract<31:24>(v3107)
  t224 = extract<23:16>(v3107)
  t225 = extract<15:8>(v3107)
  t226 = extract<63:56>(v3135)
  t227 = extract<55:48>(v3135)
  t228 = extract<47:40>(v3135)
  t229 = extract<39:32>(v3135)
  t230 = extract<31:24>(v3135)
  t231 = extract<23:16>(v3135)
  t232 = extract<15:8>(v3135)
  t233 = extract<63:56>(v3161)
  t234 = extract<55:48>(v3161)
  t235 = extract<47:40>(v3161)
  t236 = extract<39:32>(v3161)
  t237 = extract<31:24>(v3161)
  t238 = extract<23:16>(v3161)
  t239 = extract<15:8>(v3161)
  t240 = extract<63:56>(v3174)
  t241 = extract<55:48>(v3174)
  t242 = extract<47:40>(v3174)
  t243 = extract<39:32>(v3174)
  t244 = extract<31:24>(v3174)
  t245 = extract<23:16>(v3174)
  t246 = extract<15:8>(v3174)
  t247 = extract<63:56>(v3187)
  t248 = extract<55:48>(v3187)
  t249 = extract<47:40>(v3187)
  t250 = extract<39:32>(v3187)
  t251 = extract<31:24>(v3187)
  t252 = extract<23:16>(v3187)
  t253 = extract<15:8>(v3187)
  t254 = extract<63:56>(v4552)
  t255 = extract<55:48>(v4552)
  t256 = extract<47:40>(v4552)
  t257 = extract<39:32>(v4552)
  t258 = extract<31:24>(v4552)
  t259 = extract<23:16>(v4552)
  t260 = extract<15:8>(v4552)
  t261 = (v4647 - v4654)
  t262 = (extract<31:0>(v4670) & extract<31:0>(v4594))
  t263 = extract<63:56>(v4673)
  t264 = extract<55:48>(v4673)
  t265 = extract<47:40>(v4673)
  t266 = extract<39:32>(v4673)
  t267 = extract<31:24>(v4672)
  t268 = extract<23:16>(v4672)
  t269 = extract<15:8>(v4672)
  t270 = extract<63:56>(v5732)
  t271 = extract<55:48>(v5732)
  t272 = extract<47:40>(v5732)
  t273 = extract<39:32>(v5732)
  t274 = extract<31:24>(v5732)
  t275 = extract<23:16>(v5732)
  t276 = extract<15:8>(v5732)
  t277 = extract<63:56>(v6008)
  t278 = extract<55:48>(v6008)
  t279 = extract<47:40>(v6008)
  t280 = extract<39:32>(v6008)
  t281 = extract<31:24>(v6008)
  t282 = extract<23:16>(v6008)
  t283 = extract<15:8>(v6008)
  t284 = extract<63:56>(v6043)
  t285 = extract<55:48>(v6043)
  t286 = extract<47:40>(v6043)
  t287 = extract<39:32>(v6043)
  t288 = extract<31:24>(v6043)
  t289 = extract<23:16>(v6043)
  t290 = extract<15:8>(v6043)
  t291 = extract<31:0>(v6066)
  t292 = (v6076 & 0xffffff)
  t293 = extract<31:0>(v6117)
  t294 = -(v6100)
  t295 = (v6140 + extract<31:0>(v6166))
  t296 = (v6202 & 0xffffff)
  t297 = (v6202 - v6143)
  t298 = (v6221 - extract<31:0>(v6183))
  t299 = (0xffffff & v6230)
  t300 = extract<31:0>(v6263)
  t301 = -(v6213)
  t302 = (extract<31:0>(v6117) + extract<31:0>(v6166))
  t303 = (v6345 & 0xffffff)
  t304 = (extract<31:0>(v6368) & extract<31:0>(v6166))
  t305 = (v6370 | extract<31:0>(v6343))
  t306 = (v6239 - v6213)
  t307 = extract<63:56>(v6403)
  t308 = extract<55:48>(v6403)
  t309 = extract<47:40>(v6403)
  t310 = extract<39:32>(v6403)
  t311 = extract<31:24>(v6403)
  t312 = extract<23:16>(v6403)
  t313 = extract<15:8>(v6403)
  t314 = extract<63:56>(v6429)
  t315 = extract<55:48>(v6429)
  t316 = extract<47:40>(v6429)
  t317 = extract<39:32>(v6429)
  t318 = extract<31:24>(v6429)
  t319 = extract<23:16>(v6429)
  t320 = extract<15:8>(v6429)
  t321 = extract<63:56>(v6444)
  t322 = extract<55:48>(v6444)
  t323 = extract<47:40>(v6444)
  t324 = extract<39:32>(v6444)
  t325 = extract<31:24>(v6444)
  t326 = extract<23:16>(v6444)
  t327 = extract<15:8>(v6444)
  t328 = (v6143 + extract<31:0>(v6183))
  t329 = -(v6457)
  t330 = (v6466 & 0xffffff)
  t331 = (extract<31:0>(v6489) & extract<31:0>(v6183))
  t332 = (v6491 | extract<31:0>(v6442))
  t333 = (v6499 + v6292)
  t334 = (v6507 * 0x30322037)
  t335 = (v6523 + v6378)
  t336 = (v6532 + v6516)
  t337 = extract<63:56>(v6587)
  t338 = extract<55:48>(v6587)
  t339 = extract<47:40>(v6587)
  t340 = extract<39:32>(v6587)
  t341 = extract<31:24>(v6587)
  t342 = extract<23:16>(v6587)
  t343 = extract<15:8>(v6587)
  t344 = extract<63:56>(v6668)
  t345 = extract<55:48>(v6668)
  t346 = extract<47:40>(v6668)
  t347 = extract<39:32>(v6668)
  t348 = extract<31:24>(v6668)
  t349 = extract<23:16>(v6668)
  t350 = extract<15:8>(v6668)
  t351 = extract<63:56>(v6793)
  t352 = extract<55:48>(v6793)
  t353 = extract<47:40>(v6793)
  t354 = extract<39:32>(v6793)
  t355 = extract<31:24>(v6793)
  t356 = extract<23:16>(v6793)
  t357 = extract<15:8>(v6793)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421d9a02: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d3de29: mov rbp, rsp
    rbp = v2770;

    // 0x141d3de46: mov rdx, rsi
    rdx = v2792;

    // 0x141d3de49: mov r9, rsi
    r9 = v2792;

    // 0x141d3de5d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141d3de70: mov rdx, r9
    rdx = v2816;

    // 0x141d3de91: or rcx, rax
    rcx = v2922;

    // 0x141d3deaa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d3deee: or r9, rdx
    r9 = v3032;

    // 0x141d3def8: mov rdx, rsi
    rdx = v3052;

    // 0x141d3defe: imul rdx, r9
    rdx = v3056;

    // 0x141d3df02: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d3df0b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141d3df14: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141d3df1d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141d3df2c: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141d3df38: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141d3df40: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141d3df4f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141d3df5b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141d3df6a: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141d3df76: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141d3df93: mov r10, rax
    r10 = v3200;

    // 0x141d3df96: xor r10, r8
    r10 = v3202;

    // 0x141d3df9d: mov rcx, r10
    rcx = v3213;

    // 0x141d3dfa4: mov rdx, r10
    rdx = v3213;

    // 0x141d3dfbf: mov r10, rax
    r10 = v3200;

    // 0x141d3dfc2: xor r10, r8
    r10 = v3253;

    // 0x141d3dfc9: mov rcx, r10
    rcx = v3264;

    // 0x141d3dfd0: mov r11, r10
    r11 = v3264;

    // 0x141d3dfee: mov r10, rax
    r10 = v3200;

    // 0x141d3dff5: xor r10, r8
    r10 = v3311;

    // 0x141d3dffc: mov rcx, r10
    rcx = v3333;

    // 0x141d3e003: mov r14, r10
    r14 = v3333;

    // 0x141d3e050: mov r10, r8
    r10 = v3429;

    // 0x141d3e066: or r12, rcx
    r12 = v3364;

    // 0x141d3e077: xor rax, r12
    rax = v3467;

    // 0x141d3e07e: mov rcx, rax
    rcx = v3476;

    // 0x141d3e085: mov r13, rax
    r13 = v3476;

    // 0x141d3e0b5: imul rax, rcx
    rax = v3544;

    // 0x141d3e0b9: mov r12, rcx
    r12 = v3537;

    // 0x141d3e0bc: mov rcx, rsi
    rcx = v3052;

    // 0x141d3e0ce: imul r14, r9
    r14 = v3570;

    // 0x141d3e0df: mov r15, qword ptr [rbp - 0x28]
    r15 = v2861;

    // 0x141d3e0fd: imul r10, r12
    r10 = v3627;

    // 0x141d3e104: imul rax, r9
    rax = v3658;

    // 0x141d3e10b: mov r13, rdi
    r13 = v3133;

    // 0x141d3e12c: mov r9, qword ptr [rbp - 0x18]
    r9 = v3120;

    // 0x141d3e160: imul rcx, r12
    rcx = v3747;

    // 0x141d3e172: sub rsi, r8
    rsi = v3806;

    // 0x141d3e185: add rdx, r8
    rdx = v3832;

    // 0x141d3e18d: add rdx, rax
    rdx = v3840;

    // 0x141d3e19c: mov r9, qword ptr [rbp - 0x80]
    r9 = v3148;

    // 0x141d3e1a0: mov rdi, r9
    rdi = v3873;

    // 0x141d3e1a6: mov r12, r9
    r12 = v3873;

    // 0x141d3e1b7: mov r10, r14
    r10 = v3900;

    // 0x141d3e1c5: add r10, r11
    r10 = v3913;

    // 0x141d3e1cf: mov rdx, r8
    rdx = v3925;

    // 0x141d3e1d6: add rdx, r10
    rdx = v3917;

    // 0x141d3e1e6: add rax, rax
    rax = v3948;

    // 0x141d3e1f3: add rcx, rdx
    rcx = v3963;

    // 0x141d3e1fa: mov rsi, rcx
    rsi = v3965;

    // 0x141d3e1fd: sub rcx, rax
    rcx = v3965;

    // 0x141d3e20e: add rdi, rax
    rdi = v3994;

    // 0x141d3e220: add rax, r14
    rax = v4010;

    // 0x141d3e223: add rax, rdi
    rax = v4002;

    // 0x141d3e22a: add r8, rax
    r8 = v4036;

    // 0x141d3e22d: mov rax, r10
    rax = v3917;

    // 0x141d3e24d: mov rdx, r10
    rdx = v4070;

    // 0x141d3e2ba: mov r14, rdx
    r14 = v4234;

    // 0x141d3e2db: mov r11, qword ptr [rbp - 8]
    r11 = v3174;

    // 0x141d3e2df: mov rax, r11
    rax = v4291;

    // 0x141d3e2e2: xor rax, r8
    rax = t1;

    // 0x141d3e2e5: imul rax, r8
    rax = t2;

    // 0x141d3e2e9: mov rcx, rax
    rcx = v4302;

    // 0x141d3e2ec: shr rcx, 0x3c
    rcx = t3;

    // 0x141d3e2f0: mov rdx, rax
    rdx = v4302;

    // 0x141d3e2f3: shr rdx, 0x20
    rdx = t4;

    // 0x141d3e2f7: shr rdx, cl
    rdx = t5;

    // 0x141d3e2fa: xor rdx, rax
    rdx = t6;

    // 0x141d3e307: mov r9, r11
    r9 = v4291;

    // 0x141d3e30a: xor r9, rax
    r9 = t7;

    // 0x141d3e30d: imul r9, rax
    r9 = t8;

    // 0x141d3e311: mov rcx, r9
    rcx = v4349;

    // 0x141d3e314: shr rcx, 0x3c
    rcx = t9;

    // 0x141d3e318: mov rsi, r9
    rsi = v4349;

    // 0x141d3e31b: shr rsi, 0x20
    rsi = t10;

    // 0x141d3e31f: shr rsi, cl
    rsi = t11;

    // 0x141d3e322: imul rdx, r8
    rdx = t12;

    // 0x141d3e326: xor rsi, r9
    rsi = t13;

    // 0x141d3e329: imul rsi, rax
    rsi = t14;

    // 0x141d3e337: mov r8, r11
    r8 = v4291;

    // 0x141d3e33a: xor r8, rax
    r8 = t15;

    // 0x141d3e33d: imul r8, rax
    r8 = t16;

    // 0x141d3e341: mov rcx, r8
    rcx = v4404;

    // 0x141d3e344: shr rcx, 0x3c
    rcx = t17;

    // 0x141d3e348: mov r9, r8
    r9 = v4404;

    // 0x141d3e34b: shr r9, 0x20
    r9 = t18;

    // 0x141d3e34f: shr r9, cl
    r9 = t19;

    // 0x141d3e352: xor r9, r8
    r9 = t20;

    // 0x141d3e355: imul r9, rax
    r9 = t21;

    // 0x141d3e359: xor r9, rsi
    r9 = t22;

    // 0x141d3e366: xor r10, r9
    r10 = t23;

    // 0x141d3e373: mov r8, r11
    r8 = v4291;

    // 0x141d3e376: xor r8, rax
    r8 = t24;

    // 0x141d3e379: imul r8, rax
    r8 = t25;

    // 0x141d3e37d: mov rcx, r8
    rcx = v4471;

    // 0x141d3e380: shr rcx, 0x3c
    rcx = t26;

    // 0x141d3e384: mov r9, r8
    r9 = v4471;

    // 0x141d3e387: shr r9, 0x20
    r9 = t27;

    // 0x141d3e38b: shr r9, cl
    r9 = t28;

    // 0x141d3e38e: xor r9, r8
    r9 = t29;

    // 0x141d3e391: imul r9, rax
    r9 = t30;

    // 0x141d3e395: xor r9, rsi
    r9 = t31;

    // 0x141d3e3a2: xor rax, r9
    rax = t32;

    // 0x141d3e3a5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2996;

    // 0x141d3e3ad: add r12, r14
    r12 = v4266;

    // 0x141d3e3b7: xor rdx, rsi
    rdx = t33;

    // 0x141d3e3cb: add r8, rdx
    r8 = t34;

    // 0x141d3e3d1: or rax, r10
    rax = t35;

    // 0x141d3e3d4: sete r9b
    r9 = t36;

    // 0x141d3e3e2: mov rdx, r11
    rdx = v4291;

    // 0x141d3e3e5: xor rdx, rax
    rdx = t37;

    // 0x141d3e3e8: imul rdx, rax
    rdx = t38;

    // 0x141d3e3ec: mov rcx, rdx
    rcx = v4607;

    // 0x141d3e3ef: shr rcx, 0x3c
    rcx = t39;

    // 0x141d3e3f3: mov r10, rdx
    r10 = v4607;

    // 0x141d3e3f6: shr r10, 0x20
    r10 = t40;

    // 0x141d3e3fa: shr r10, cl
    r10 = t41;

    // 0x141d3e3fd: xor r10, rdx
    r10 = t42;

    // 0x141d3e400: imul r10, rax
    r10 = t43;

    // 0x141d3e404: xor r10, rsi
    r10 = t44;

    // 0x141d3e427: sete al
    rax = t45;

    // 0x141d3e42a: and eax, r9d
    rax = t46;

    // 0x141d3e42d: mov rbx, rax
    rbx = v4673;

    // 0x141d3e441: mov rsi, r11
    rsi = v4666;

    // 0x141d3e444: xor rsi, rdx
    rsi = v4693;

    // 0x141d3e44b: mov rcx, rsi
    rcx = v4704;

    // 0x141d3e452: mov rax, rsi
    rax = v4704;

    // 0x141d3e466: mov r10, r11
    r10 = v4666;

    // 0x141d3e469: mov r14, r11
    r14 = v4666;

    // 0x141d3e46c: xor r10, r9
    r10 = v4733;

    // 0x141d3e473: mov rcx, r10
    rcx = v4746;

    // 0x141d3e47a: mov r11, r10
    r11 = v4746;

    // 0x141d3e492: imul r8, rbx
    r8 = t47;

    // 0x141d3e499: mov rbx, rdi
    rbx = v4527;

    // 0x141d3e4ac: sub r9, r8
    r9 = t48;

    // 0x141d3e4d2: mov r10, r14
    r10 = v4737;

    // 0x141d3e4d5: xor r10, rsi
    r10 = v4863;

    // 0x141d3e4dc: mov rcx, r10
    rcx = v4874;

    // 0x141d3e4e3: mov r11, r10
    r11 = v4874;

    // 0x141d3e516: mov r11, r14
    r11 = v4737;

    // 0x141d3e51d: xor r11, r10
    r11 = v4947;

    // 0x141d3e524: mov rcx, r11
    rcx = v4969;

    // 0x141d3e52b: mov r12, r11
    r12 = v4969;

    // 0x141d3e558: mov r11, rcx
    r11 = v5037;

    // 0x141d3e569: mov rsi, r14
    rsi = v4737;

    // 0x141d3e56c: xor rsi, rdx
    rsi = v5057;

    // 0x141d3e573: mov rcx, rsi
    rcx = v5068;

    // 0x141d3e57a: mov r10, rsi
    r10 = v5068;

    // 0x141d3e58e: add r9, r8
    r9 = v4797;

    // 0x141d3e591: sub r10, r9
    r10 = t49;

    // 0x141d3e59e: add rdx, r10
    rdx = t50;

    // 0x141d3e5a1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3550;

    // 0x141d3e5b1: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3200;

    // 0x141d3e5b5: xor rsi, rax
    rsi = v5150;

    // 0x141d3e5bc: mov rcx, rsi
    rcx = v5161;

    // 0x141d3e5c3: mov r8, rsi
    r8 = v5161;

    // 0x141d3e5e0: add rdx, r9
    rdx = v5115;

    // 0x141d3e5e3: mov rax, r8
    rax = v5201;

    // 0x141d3e5e6: sub rax, rdx
    rax = t51;

    // 0x141d3e5f3: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x141d3e5f7: mov r9, r14
    r9 = v5243;

    // 0x141d3e601: mov rcx, r9
    rcx = v5254;

    // 0x141d3e608: mov r8, r9
    r8 = v5254;

    // 0x141d3e61c: add r11, rax
    r11 = t52;

    // 0x141d3e630: mov r9, r14
    r9 = v5243;

    // 0x141d3e63a: mov rcx, r9
    rcx = v5315;

    // 0x141d3e641: mov rax, r9
    rax = v5315;

    // 0x141d3e648: shr rax, cl
    rax = v5330;

    // 0x141d3e66c: mov r10, r14
    r10 = v5243;

    // 0x141d3e676: mov rcx, r10
    rcx = v5382;

    // 0x141d3e67d: mov r8, r10
    r8 = v5382;

    // 0x141d3e69b: mov r10, r14
    r10 = v5243;

    // 0x141d3e6a5: mov rcx, r10
    rcx = v5440;

    // 0x141d3e6ac: mov rbx, r10
    rbx = v5440;

    // 0x141d3e6dd: mov r10, rdi
    r10 = v5143;

    // 0x141d3e6e8: mov r9, qword ptr [rbp - 0x20]
    r9 = v2953;

    // 0x141d3e6ef: mov r13, r15
    r13 = v3608;

    // 0x141d3e6f5: lea rdi, [rdx + r11]
    rdi = v5223;

    // 0x141d3e703: sub rsi, rdi
    rsi = t53;

    // 0x141d3e722: mov r8, qword ptr [rbp - 0x30]
    r8 = v3699;

    // 0x141d3e739: mov rbx, rcx
    rbx = v5599;

    // 0x141d3e746: mov r9, r14
    r9 = v5243;

    // 0x141d3e750: mov rcx, r9
    rcx = v5619;

    // 0x141d3e757: mov r15, r9
    r15 = v5619;

    // 0x141d3e76b: mov rax, r15
    rax = v5659;

    // 0x141d3e76e: sub rax, rdx
    rax = t54;

    // 0x141d3e771: sub rax, r11
    rax = v5668;

    // 0x141d3e774: sub rax, rsi
    rax = v5676;

    // 0x141d3e781: add rcx, rax
    rcx = t55;

    // 0x141d3e784: add rdi, qword ptr [rbp - 0x90]
    rdi = t56;

    // 0x141d3e78b: add rdi, rsi
    rdi = v5702;

    // 0x141d3e79c: add rdi, r14
    rdi = t57;

    // 0x141d3e79f: add rdi, rcx
    rdi = v5724;

    // 0x141d3e7b4: mov rdx, r13
    rdx = v5533;

    // 0x141d3e7c8: or rcx, rax
    rcx = v5779;

    // 0x141d3e7cb: mov rax, qword ptr [rbp - 0xa8]
    rax = v4120;

    // 0x141d3e7d6: or rax, rcx
    rax = v5781;

    // 0x141d3e7d9: mov rsi, rax
    rsi = v5797;

    // 0x141d3e7de: mov r9, r13
    r9 = v5533;

    // 0x141d3e7e7: mov rdi, qword ptr [rbp - 8]
    rdi = v4737;

    // 0x141d3e7eb: mov rax, rdi
    rax = v5825;

    // 0x141d3e7f9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3068;

    // 0x141d3e7fd: sub rdx, rsi
    rdx = t58;

    // 0x141d3e800: lea rcx, [rax + rsi]
    rcx = v5804;

    // 0x141d3e804: sub rdx, rax
    rdx = v5850;

    // 0x141d3e807: mov rax, r10
    rax = v5512;

    // 0x141d3e80a: or rax, r12
    rax = v5554;

    // 0x141d3e80d: mov r8, rax
    r8 = v5870;

    // 0x141d3e818: or rax, rbx
    rax = v5606;

    // 0x141d3e81b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5037;

    // 0x141d3e81f: or rax, rsi
    rax = v5908;

    // 0x141d3e82a: add rdx, rcx
    rdx = v5858;

    // 0x141d3e83e: or r10, qword ptr [rbp - 0xe0]
    r10 = v3032;

    // 0x141d3e845: mov rax, qword ptr [rbp - 0x60]
    rax = v3081;

    // 0x141d3e849: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3161;

    // 0x141d3e850: sub rax, rcx
    rax = t59;

    // 0x141d3e853: or r10, rbx
    r10 = v5964;

    // 0x141d3e856: or r10, r8
    r10 = v5983;

    // 0x141d3e859: or r10, rsi
    r10 = v5990;

    // 0x141d3e85c: imul rax, r10
    rax = v5975;

    // 0x141d3e860: add rax, rcx
    rax = t60;

    // 0x141d3e867: mov rax, qword ptr [rbp - 0x68]
    rax = v3094;

    // 0x141d3e86b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3200;

    // 0x141d3e86f: sub rax, rcx
    rax = v6027;

    // 0x141d3e872: imul rax, r10
    rax = v6031;

    // 0x141d3e876: add rax, rcx
    rax = v6039;

    // 0x141d3e87d: mov rdx, rdi
    rdx = v5825;

    // 0x141d3e882: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3107;

    // 0x141d3e889: or ecx, esi
    rcx = t61;

    // 0x141d3e88b: lea eax, [rdi + rsi]
    rax = t62;

    // 0x141d3e88e: mov ebx, eax
    rbx = t62;

    // 0x141d3e89d: and ebx, ecx
    rbx = t63;

    // 0x141d3e8a7: shr rsi, 0x18
    rsi = t64;

    // 0x141d3e8b5: lea r8d, [rdx + rsi]
    r8 = t65;

    // 0x141d3e8b9: or edx, esi
    rdx = t66;

    // 0x141d3e8c0: seta dil
    rdi = t67;

    // 0x141d3e8c9: seta r13b
    r13 = t68;

    // 0x141d3e8d7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3852;

    // 0x141d3e8de: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4533;

    // 0x141d3e8e9: add r8d, edi
    r8 = t69;

    // 0x141d3e8ec: mov ebx, r8d
    rbx = t69;

    // 0x141d3e8ef: and ebx, r11d
    rbx = t70;

    // 0x141d3e8f2: sub r8d, edx
    r8 = t71;

    // 0x141d3e8f5: sub r8d, r13d
    r8 = t72;

    // 0x141d3e8f8: and r11d, r8d
    r11 = t73;

    // 0x141d3e8fb: shl r8, 0x18
    r8 = t74;

    // 0x141d3e8ff: or rax, r8
    rax = v6247;

    // 0x141d3e902: mov r12, qword ptr [rbp - 0x88]
    r12 = v3107;

    // 0x141d3e909: shr r12, 0x30
    r12 = t75;

    // 0x141d3e90d: mov rcx, qword ptr [rbp - 8]
    rcx = v4737;

    // 0x141d3e91c: or r8d, r12d
    r8 = t76;

    // 0x141d3e91f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2861;

    // 0x141d3e938: seta cl
    rcx = t77;

    // 0x141d3e93b: add esi, edi
    rsi = t78;

    // 0x141d3e946: sete r9b
    r9 = t79;

    // 0x141d3e94a: and r9d, edi
    r9 = t80;

    // 0x141d3e94d: or r9d, ecx
    r9 = t81;

    // 0x141d3e955: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2673;

    // 0x141d3e95c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5732;

    // 0x141d3e963: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5932;

    // 0x141d3e96b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6008;

    // 0x141d3e973: seta cl
    rcx = t82;

    // 0x141d3e976: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6043;

    // 0x141d3e97e: add edx, r13d
    rdx = t83;

    // 0x141d3e981: neg edx
    rdx = t84;

    // 0x141d3e98b: sete sil
    rsi = t85;

    // 0x141d3e98f: and esi, r13d
    rsi = t86;

    // 0x141d3e992: or esi, ecx
    rsi = t87;

    // 0x141d3e994: add esi, r8d
    rsi = t88;

    // 0x141d3e997: imul esi, dword ptr [rbp - 0x28]
    rsi = t89;

    // 0x141d3e99b: mov rdx, qword ptr [rbp - 8]
    rdx = v6272;

    // 0x141d3e99f: add edx, r12d
    rdx = t90;

    // 0x141d3e9a2: add edx, r9d
    rdx = t91;

    // 0x141d3e9a5: add edx, esi
    rdx = t92;

    // 0x141d3e9b1: and rax, rcx
    rax = t93;

    // 0x141d3e9b4: shl rdx, 0x30
    rdx = t94;

    // 0x141d3e9b8: or rax, rdx
    rax = t95;

    // 0x141d3e9bb: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3135;

    // 0x141d3e9c2: sub rcx, rax
    rcx = t96;

    // 0x141d3e9c5: imul rcx, r10
    rcx = v6575;

    // 0x141d3e9c9: add rcx, rax
    rcx = t97;

    // 0x141d3e9d3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4805;

    // 0x141d3e9d7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5910;

    // 0x141d3e9db: or rdx, rsi
    rdx = v6606;

    // 0x141d3e9de: mov rax, qword ptr [rbp - 0x80]
    rax = v3148;

    // 0x141d3e9e2: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4234;

    // 0x141d3e9f0: add rax, rcx
    rax = v6619;

    // 0x141d3e9fa: mov rax, qword ptr [rbp - 0xf8]
    rax = v3187;

    // 0x141d3ea01: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5582;

    // 0x141d3ea05: sub rax, rcx
    rax = v6652;

    // 0x141d3ea08: imul rax, r10
    rax = v6656;

    // 0x141d3ea0c: add rax, rcx
    rax = v6664;

    // 0x141d3ea16: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4552;

    // 0x141d3ea1d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5201;

    // 0x141d3ea21: sub rdx, rcx
    rdx = t98;

    // 0x141d3ea2e: add rax, rdx
    rax = t99;

    // 0x141d3ea36: add rax, rcx
    rax = v6687;

    // 0x141d3ea43: sub rcx, rax
    rcx = t100;

    // 0x141d3ea4e: sub r15, rax
    r15 = t101;

    // 0x141d3ea51: sub r15, rcx
    r15 = v6735;

    // 0x141d3ea5e: add rdx, r15
    rdx = t102;

    // 0x141d3ea61: add rax, qword ptr [rbp - 0x90]
    rax = t103;

    // 0x141d3ea68: add rax, rcx
    rax = v6761;

    // 0x141d3ea75: add rcx, rax
    rcx = t104;

    // 0x141d3ea78: mov r8, qword ptr [rbp - 0x30]
    r8 = v5606;

    // 0x141d3ea80: add rcx, rdx
    rcx = v6779;

    // 0x141d3ea91: mov rax, qword ptr [rbp - 0xb0]
    rax = v4673;

    // 0x141d3ea98: imul r14, rax
    r14 = t105;

    // 0x141d3eaa6: imul rcx, rax
    rcx = t106;

    // 0x141d3eab4: add rax, rcx
    rax = t107;

    // 0x141d3eabb: sub rcx, rax
    rcx = v6828;

    // 0x141d3eac8: add rdx, rcx
    rdx = t108;

    // 0x141d3ead0: sub rcx, rdx
    rcx = v6846;

    // 0x141d3eadd: add rsi, rcx
    rsi = t109;

    // 0x141d3eae5: sub rcx, rsi
    rcx = v6868;

    // 0x141d3eaf2: add rdi, rcx
    rdi = t110;

    // 0x141d3eaf9: add r14, qword ptr [rbp - 0xd0]
    r14 = t111;

    // 0x141d3eb00: add r14, rax
    r14 = v6912;

    // 0x141d3eb03: add r14, rdx
    r14 = v6920;

    // 0x141d3eb06: add r14, rsi
    r14 = v6928;

    // 0x141d3eb09: add r14, rdi
    r14 = v6936;

    // 0x141d3eb16: add rax, r14
    rax = t112;

    // 0x141d3eb19: add rax, rbx
    rax = t113;

    // 0x141d3eb1c: mov r12, r11
    r12 = v6401;

    // 0x141d3eb26: pop rbp
    rbp = v2057;

    // 0x14040531a: mov rsp, r12
    rsp = v6970;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6416;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6429;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6444;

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
    r9 = v6587;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6633;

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
    rdx = v6668;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040532a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t114;
    *(uint8_t*)0x7fff001fee4e = t115;
    *(uint8_t*)0x7fff001fee4d = t116;
    *(uint8_t*)0x7fff001fee4c = t117;
    *(uint8_t*)0x7fff001fee4b = t118;
    *(uint8_t*)0x7fff001fee4a = t119;
    *(uint8_t*)0x7fff001fee49 = t120;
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
    *(uint8_t*)0x7fff001fee77 = t121;
    *(uint8_t*)0x7fff001fee76 = t122;
    *(uint8_t*)0x7fff001fee75 = t123;
    *(uint8_t*)0x7fff001fee74 = t124;
    *(uint8_t*)0x7fff001fee73 = t125;
    *(uint8_t*)0x7fff001fee72 = t126;
    *(uint8_t*)0x7fff001fee71 = t127;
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
    *(uint8_t*)0x7fff001fee97 = t128;
    *(uint8_t*)0x7fff001fee96 = t129;
    *(uint8_t*)0x7fff001fee95 = t130;
    *(uint8_t*)0x7fff001fee94 = t131;
    *(uint8_t*)0x7fff001fee93 = t132;
    *(uint8_t*)0x7fff001fee92 = t133;
    *(uint8_t*)0x7fff001fee91 = t134;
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
    *(uint8_t*)0x7fff001feecf = t135;
    *(uint8_t*)0x7fff001feece = t136;
    *(uint8_t*)0x7fff001feecd = t137;
    *(uint8_t*)0x7fff001feecc = t138;
    *(uint8_t*)0x7fff001feecb = t139;
    *(uint8_t*)0x7fff001feeca = t140;
    *(uint8_t*)0x7fff001feec9 = t141;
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
    *(uint8_t*)0x7fff001fee27 = t142;
    *(uint8_t*)0x7fff001fee26 = t143;
    *(uint8_t*)0x7fff001fee25 = t144;
    *(uint8_t*)0x7fff001fee24 = t145;
    *(uint8_t*)0x7fff001fee23 = t146;
    *(uint8_t*)0x7fff001fee22 = t147;
    *(uint8_t*)0x7fff001fee21 = t148;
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
    *(uint8_t*)0x7fff001fef2f = t149;
    *(uint8_t*)0x7fff001fef2e = t150;
    *(uint8_t*)0x7fff001fef2d = t151;
    *(uint8_t*)0x7fff001fef2c = t152;
    *(uint8_t*)0x7fff001fef2b = t153;
    *(uint8_t*)0x7fff001fef2a = t154;
    *(uint8_t*)0x7fff001fef29 = t155;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t156;
    *(uint8_t*)0x7fff001fef3e = t157;
    *(uint8_t*)0x7fff001fef3d = t158;
    *(uint8_t*)0x7fff001fef3c = t159;
    *(uint8_t*)0x7fff001fef3b = t160;
    *(uint8_t*)0x7fff001fef3a = t161;
    *(uint8_t*)0x7fff001fef39 = t162;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t163;
    *(uint8_t*)0x7fff001fef46 = t164;
    *(uint8_t*)0x7fff001fef45 = t165;
    *(uint8_t*)0x7fff001fef44 = t166;
    *(uint8_t*)0x7fff001fef43 = t167;
    *(uint8_t*)0x7fff001fef42 = t168;
    *(uint8_t*)0x7fff001fef41 = t169;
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
    *(uint8_t*)0x7fff001fef67 = t170;
    *(uint8_t*)0x7fff001fef66 = t171;
    *(uint8_t*)0x7fff001fef65 = t172;
    *(uint8_t*)0x7fff001fef64 = t173;
    *(uint8_t*)0x7fff001fef63 = t174;
    *(uint8_t*)0x7fff001fef62 = t175;
    *(uint8_t*)0x7fff001fef61 = t176;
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
    *(uint8_t*)0x7fff001fef97 = t177;
    *(uint8_t*)0x7fff001fef96 = t178;
    *(uint8_t*)0x7fff001fef95 = t179;
    *(uint8_t*)0x7fff001fef94 = t180;
    *(uint8_t*)0x7fff001fef93 = t181;
    *(uint8_t*)0x7fff001fef92 = t182;
    *(uint8_t*)0x7fff001fef91 = t183;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t184;
    *(uint8_t*)0x7fff001fef9e = t185;
    *(uint8_t*)0x7fff001fef9d = t186;
    *(uint8_t*)0x7fff001fef9c = t187;
    *(uint8_t*)0x7fff001fef9b = t188;
    *(uint8_t*)0x7fff001fef9a = t189;
    *(uint8_t*)0x7fff001fef99 = t190;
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
    *(uint8_t*)0x7fff001fefb7 = t191;
    *(uint8_t*)0x7fff001fefb6 = t192;
    *(uint8_t*)0x7fff001fefb5 = t193;
    *(uint8_t*)0x7fff001fefb4 = t194;
    *(uint8_t*)0x7fff001fefb3 = t195;
    *(uint8_t*)0x7fff001fefb2 = t196;
    *(uint8_t*)0x7fff001fefb1 = t197;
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

    // 0x1403c2c13: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421d9a13: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421d9a24: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d3de28: push rbp
    *(uint8_t*)0x7fff001fee37 = t170;
    *(uint8_t*)0x7fff001fee36 = t171;
    *(uint8_t*)0x7fff001fee35 = t172;
    *(uint8_t*)0x7fff001fee34 = t173;
    *(uint8_t*)0x7fff001fee33 = t174;
    *(uint8_t*)0x7fff001fee32 = t175;
    *(uint8_t*)0x7fff001fee31 = t176;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d3de4c: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141d3de58: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x10;

    // 0x141d3de77: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3dea0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7e8f1a4fc6b3acfe;

    // 0x141d3dea6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2953;

    // 0x141d3deae: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x11;
    *(uint8_t*)0x7fff001feda6 = 0xf0;
    *(uint8_t*)0x7fff001feda5 = 0x65;
    *(uint8_t*)0x7fff001feda4 = 0x19;
    *(uint8_t*)0x7fff001feda3 = 0x71;
    *(uint8_t*)0x7fff001feda2 = 0xac;
    *(uint8_t*)0x7fff001feda1 = 0xf5;
    *(uint64_t*)0x7fff001feda0 = v2966;

    // 0x141d3dec1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa7b8e4caadd6501c;

    // 0x141d3dec8: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2996;

    // 0x141d3ded6: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa7b8e4caadd6501b;

    // 0x141d3ded9: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2861;

    // 0x141d3dee7: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3032;

    // 0x141d3df07: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t198;
    *(uint8_t*)0x7fff001fedde = t199;
    *(uint8_t*)0x7fff001feddd = t200;
    *(uint8_t*)0x7fff001feddc = t201;
    *(uint8_t*)0x7fff001feddb = t202;
    *(uint8_t*)0x7fff001fedda = t203;
    *(uint8_t*)0x7fff001fedd9 = t204;
    *(uint64_t*)0x7fff001fedd8 = v3068;

    // 0x141d3df10: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t205;
    *(uint8_t*)0x7fff001fedd6 = t206;
    *(uint8_t*)0x7fff001fedd5 = t207;
    *(uint8_t*)0x7fff001fedd4 = t208;
    *(uint8_t*)0x7fff001fedd3 = t209;
    *(uint8_t*)0x7fff001fedd2 = t210;
    *(uint8_t*)0x7fff001fedd1 = t211;
    *(uint64_t*)0x7fff001fedd0 = v3081;

    // 0x141d3df19: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t212;
    *(uint8_t*)0x7fff001fedce = t213;
    *(uint8_t*)0x7fff001fedcd = t214;
    *(uint8_t*)0x7fff001fedcc = t215;
    *(uint8_t*)0x7fff001fedcb = t216;
    *(uint8_t*)0x7fff001fedca = t217;
    *(uint8_t*)0x7fff001fedc9 = t218;
    *(uint64_t*)0x7fff001fedc8 = v3094;

    // 0x141d3df25: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t219;
    *(uint8_t*)0x7fff001fedae = t220;
    *(uint8_t*)0x7fff001fedad = t221;
    *(uint8_t*)0x7fff001fedac = t222;
    *(uint8_t*)0x7fff001fedab = t223;
    *(uint8_t*)0x7fff001fedaa = t224;
    *(uint8_t*)0x7fff001feda9 = t225;
    *(uint64_t*)0x7fff001feda8 = v3107;

    // 0x141d3df34: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3120;

    // 0x141d3df48: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t226;
    *(uint8_t*)0x7fff001fed46 = t227;
    *(uint8_t*)0x7fff001fed45 = t228;
    *(uint8_t*)0x7fff001fed44 = t229;
    *(uint8_t*)0x7fff001fed43 = t230;
    *(uint8_t*)0x7fff001fed42 = t231;
    *(uint8_t*)0x7fff001fed41 = t232;
    *(uint64_t*)0x7fff001fed40 = v3135;

    // 0x141d3df57: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3148;

    // 0x141d3df63: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t233;
    *(uint8_t*)0x7fff001fed5e = t234;
    *(uint8_t*)0x7fff001fed5d = t235;
    *(uint8_t*)0x7fff001fed5c = t236;
    *(uint8_t*)0x7fff001fed5b = t237;
    *(uint8_t*)0x7fff001fed5a = t238;
    *(uint8_t*)0x7fff001fed59 = t239;
    *(uint64_t*)0x7fff001fed58 = v3161;

    // 0x141d3df72: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t240;
    *(uint8_t*)0x7fff001fee2e = t241;
    *(uint8_t*)0x7fff001fee2d = t242;
    *(uint8_t*)0x7fff001fee2c = t243;
    *(uint8_t*)0x7fff001fee2b = t244;
    *(uint8_t*)0x7fff001fee2a = t245;
    *(uint8_t*)0x7fff001fee29 = t246;
    *(uint64_t*)0x7fff001fee28 = v3174;

    // 0x141d3df7e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t247;
    *(uint8_t*)0x7fff001fed3e = t248;
    *(uint8_t*)0x7fff001fed3d = t249;
    *(uint8_t*)0x7fff001fed3c = t250;
    *(uint8_t*)0x7fff001fed3b = t251;
    *(uint8_t*)0x7fff001fed3a = t252;
    *(uint8_t*)0x7fff001fed39 = t253;
    *(uint64_t*)0x7fff001fed38 = v3187;

    // 0x141d3dff1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3200;

    // 0x141d3e021: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3300;

    // 0x141d3e028: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141d3e0a3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3e0f9: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v3550;

    // 0x141d3e10e: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3133;

    // 0x141d3e11b: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3699;

    // 0x141d3e190: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xd;
    *(uint8_t*)0x7fff001fed6e = 0x60;
    *(uint8_t*)0x7fff001fed6d = 0xc9;
    *(uint8_t*)0x7fff001fed6c = 0xb;
    *(uint8_t*)0x7fff001fed6b = 0x75;
    *(uint8_t*)0x7fff001fed6a = 0x68;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v3852;

    // 0x141d3e1f6: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3938;

    // 0x141d3e256: cmp r11, rax
    *(bytes<0>*)<sym> = v3913;

    // 0x141d3e25d: cmp r10, rax
    *(bytes<0>*)<sym> = v4070;

    // 0x141d3e263: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4120;

    // 0x141d3e28c: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3e294: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d3e2bd: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xaf;
    *(uint8_t*)0x7fff001fed7e = 0x80;
    *(uint8_t*)0x7fff001fed7d = 0x68;
    *(uint8_t*)0x7fff001fed7c = 0x9b;
    *(uint8_t*)0x7fff001fed7b = 0x3e;
    *(uint8_t*)0x7fff001fed7a = 0xaf;
    *(uint8_t*)0x7fff001fed79 = 0xcd;
    *(uint64_t*)0x7fff001fed78 = v4234;

    // 0x141d3e3b0: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xaf;
    *(uint8_t*)0x7fff001fed96 = 0x80;
    *(uint8_t*)0x7fff001fed95 = 0x68;
    *(uint8_t*)0x7fff001fed94 = 0x9b;
    *(uint8_t*)0x7fff001fed93 = 0x3e;
    *(uint8_t*)0x7fff001fed92 = 0xaf;
    *(uint8_t*)0x7fff001fed91 = 0xcd;
    *(uint64_t*)0x7fff001fed90 = v4533;

    // 0x141d3e3ba: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t254;
    *(uint8_t*)0x7fff001fed76 = t255;
    *(uint8_t*)0x7fff001fed75 = t256;
    *(uint8_t*)0x7fff001fed74 = t257;
    *(uint8_t*)0x7fff001fed73 = t258;
    *(uint8_t*)0x7fff001fed72 = t259;
    *(uint8_t*)0x7fff001fed71 = t260;
    *(uint64_t*)0x7fff001fed70 = v4552;

    // 0x141d3e411: cmp r10, rax
    *(bytes<0>*)<sym> = t261;

    // 0x141d3e42a: and eax, r9d
    *(bytes<0>*)<sym> = t262;

    // 0x141d3e430: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t263;
    *(uint8_t*)0x7fff001fed86 = t264;
    *(uint8_t*)0x7fff001fed85 = t265;
    *(uint8_t*)0x7fff001fed84 = t266;
    *(uint8_t*)0x7fff001fed83 = t267;
    *(uint8_t*)0x7fff001fed82 = t268;
    *(uint8_t*)0x7fff001fed81 = t269;
    *(uint64_t*)0x7fff001fed80 = v4673;

    // 0x141d3e49e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4805;

    // 0x141d3e4c2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6babe4e9e3f719fd;

    // 0x141d3e505: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2c1ea937cd502155;

    // 0x141d3e519: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v4737;

    // 0x141d3e549: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf5f93cea9b50f90c;

    // 0x141d3e55b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5037;

    // 0x141d3e5d8: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0xa8;
    *(uint8_t*)0x7fff001fee26 = 0xfe;
    *(uint8_t*)0x7fff001fee25 = 0xda;
    *(uint8_t*)0x7fff001fee24 = 0xb4;
    *(uint8_t*)0x7fff001fee23 = 0x9e;
    *(uint8_t*)0x7fff001fee22 = 0xc3;
    *(uint8_t*)0x7fff001fee21 = 0x67;
    *(uint64_t*)0x7fff001fee20 = v5201;

    // 0x141d3e6e0: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5143;

    // 0x141d3e70e: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5554;

    // 0x141d3e72a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5582;

    // 0x141d3e7a2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t270;
    *(uint8_t*)0x7fff001fedee = t271;
    *(uint8_t*)0x7fff001feded = t272;
    *(uint8_t*)0x7fff001fedec = t273;
    *(uint8_t*)0x7fff001fedeb = t274;
    *(uint8_t*)0x7fff001fedea = t275;
    *(uint8_t*)0x7fff001fede9 = t276;
    *(uint64_t*)0x7fff001fede8 = v5732;

    // 0x141d3e810: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5870;

    // 0x141d3e814: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5606;

    // 0x141d3e822: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5910;

    // 0x141d3e82d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v5932;

    // 0x141d3e863: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t277;
    *(uint8_t*)0x7fff001fedd6 = t278;
    *(uint8_t*)0x7fff001fedd5 = t279;
    *(uint8_t*)0x7fff001fedd4 = t280;
    *(uint8_t*)0x7fff001fedd3 = t281;
    *(uint8_t*)0x7fff001fedd2 = t282;
    *(uint8_t*)0x7fff001fedd1 = t283;
    *(uint64_t*)0x7fff001fedd0 = v6008;

    // 0x141d3e879: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t284;
    *(uint8_t*)0x7fff001fedce = t285;
    *(uint8_t*)0x7fff001fedcd = t286;
    *(uint8_t*)0x7fff001fedcc = t287;
    *(uint8_t*)0x7fff001fedcb = t288;
    *(uint8_t*)0x7fff001fedca = t289;
    *(uint8_t*)0x7fff001fedc9 = t290;
    *(uint64_t*)0x7fff001fedc8 = v6043;

    // 0x141d3e889: or ecx, esi
    *(bytes<0>*)<sym> = t291;

    // 0x141d3e88b: lea eax, [rdi + rsi]
    *(bytes<0>*)<sym> = t291;

    // 0x141d3e89d: and ebx, ecx
    *(bytes<0>*)<sym> = t292;

    // 0x141d3e8b5: lea r8d, [rdx + rsi]
    *(bytes<0>*)<sym> = t293;

    // 0x141d3e8b9: or edx, esi
    *(bytes<0>*)<sym> = t293;

    // 0x141d3e8bd: cmp r13d, ebx
    *(bytes<0>*)<sym> = t294;

    // 0x141d3e8c7: cmp eax, ebx
    *(bytes<0>*)<sym> = t294;

    // 0x141d3e8e5: mov qword ptr [rbx + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v6189;

    // 0x141d3e8e9: add r8d, edi
    *(bytes<0>*)<sym> = t295;

    // 0x141d3e8ef: and ebx, r11d
    *(bytes<0>*)<sym> = t296;

    // 0x141d3e8f2: sub r8d, edx
    *(bytes<0>*)<sym> = t297;

    // 0x141d3e8f5: sub r8d, r13d
    *(bytes<0>*)<sym> = t298;

    // 0x141d3e8f8: and r11d, r8d
    *(bytes<0>*)<sym> = t299;

    // 0x141d3e915: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6272;

    // 0x141d3e91c: or r8d, r12d
    *(bytes<0>*)<sym> = t300;

    // 0x141d3e92f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x30;
    *(uint8_t*)0x7fff001fee0a = 0x32;
    *(uint8_t*)0x7fff001fee09 = 0x20;
    *(uint64_t*)0x7fff001fee08 = v6309;

    // 0x141d3e935: cmp r9d, ebx
    *(bytes<0>*)<sym> = t301;

    // 0x141d3e93b: add esi, edi
    *(bytes<0>*)<sym> = t302;

    // 0x141d3e940: test esi, 0xffffff
    *(bytes<0>*)<sym> = t303;

    // 0x141d3e94a: and r9d, edi
    *(bytes<0>*)<sym> = t304;

    // 0x141d3e94d: or r9d, ecx
    *(bytes<0>*)<sym> = t305;

    // 0x141d3e952: cmp r11d, ebx
    *(bytes<0>*)<sym> = t306;

    // 0x141d3e960: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001fee47 = t307;
    *(uint8_t*)0x7fff001fee46 = t308;
    *(uint8_t*)0x7fff001fee45 = t309;
    *(uint8_t*)0x7fff001fee44 = t310;
    *(uint8_t*)0x7fff001fee43 = t311;
    *(uint8_t*)0x7fff001fee42 = t312;
    *(uint8_t*)0x7fff001fee41 = t313;
    *(uint64_t*)0x7fff001fee40 = v6403;

    // 0x141d3e967: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0xff;
    *(uint64_t*)0x7fff001fee48 = v6416;

    // 0x141d3e96f: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t314;
    *(uint8_t*)0x7fff001fee76 = t315;
    *(uint8_t*)0x7fff001fee75 = t316;
    *(uint8_t*)0x7fff001fee74 = t317;
    *(uint8_t*)0x7fff001fee73 = t318;
    *(uint8_t*)0x7fff001fee72 = t319;
    *(uint8_t*)0x7fff001fee71 = t320;
    *(uint64_t*)0x7fff001fee70 = v6429;

    // 0x141d3e97a: mov qword ptr [r11 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t321;
    *(uint8_t*)0x7fff001fee96 = t322;
    *(uint8_t*)0x7fff001fee95 = t323;
    *(uint8_t*)0x7fff001fee94 = t324;
    *(uint8_t*)0x7fff001fee93 = t325;
    *(uint8_t*)0x7fff001fee92 = t326;
    *(uint8_t*)0x7fff001fee91 = t327;
    *(uint64_t*)0x7fff001fee90 = v6444;

    // 0x141d3e97e: add edx, r13d
    *(bytes<0>*)<sym> = t328;

    // 0x141d3e981: neg edx
    *(bytes<0>*)<sym> = t329;

    // 0x141d3e985: test edx, 0xffffff
    *(bytes<0>*)<sym> = t330;

    // 0x141d3e98f: and esi, r13d
    *(bytes<0>*)<sym> = t331;

    // 0x141d3e992: or esi, ecx
    *(bytes<0>*)<sym> = t332;

    // 0x141d3e994: add esi, r8d
    *(bytes<0>*)<sym> = t333;

    // 0x141d3e997: imul esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t334;

    // 0x141d3e99f: add edx, r12d
    *(bytes<0>*)<sym> = t300;

    // 0x141d3e9a2: add edx, r9d
    *(bytes<0>*)<sym> = t335;

    // 0x141d3e9a5: add edx, esi
    *(bytes<0>*)<sym> = t336;

    // 0x141d3e9cc: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t337;
    *(uint8_t*)0x7fff001fef2e = t338;
    *(uint8_t*)0x7fff001fef2d = t339;
    *(uint8_t*)0x7fff001fef2c = t340;
    *(uint8_t*)0x7fff001fef2b = t341;
    *(uint8_t*)0x7fff001fef2a = t342;
    *(uint8_t*)0x7fff001fef29 = t343;
    *(uint64_t*)0x7fff001fef28 = v6587;

    // 0x141d3e9f3: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xaf;
    *(uint8_t*)0x7fff001fef36 = 0x80;
    *(uint8_t*)0x7fff001fef35 = 0x68;
    *(uint8_t*)0x7fff001fef34 = 0x9b;
    *(uint8_t*)0x7fff001fef33 = 0x3e;
    *(uint8_t*)0x7fff001fef32 = 0xaf;
    *(uint8_t*)0x7fff001fef31 = 0xcd;
    *(uint64_t*)0x7fff001fef30 = v6633;

    // 0x141d3ea0f: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t344;
    *(uint8_t*)0x7fff001fefb6 = t345;
    *(uint8_t*)0x7fff001fefb5 = t346;
    *(uint8_t*)0x7fff001fefb4 = t347;
    *(uint8_t*)0x7fff001fefb3 = t348;
    *(uint8_t*)0x7fff001fefb2 = t349;
    *(uint8_t*)0x7fff001fefb1 = t350;
    *(uint64_t*)0x7fff001fefb0 = v6668;

    // 0x141d3ea83: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t351;
    *(uint8_t*)0x7fff001fefde = t352;
    *(uint8_t*)0x7fff001fefdd = t353;
    *(uint8_t*)0x7fff001fefdc = t354;
    *(uint8_t*)0x7fff001fefdb = t355;
    *(uint8_t*)0x7fff001fefda = t356;
    *(uint8_t*)0x7fff001fefd9 = t357;
    *(uint64_t*)0x7fff001fefd8 = v6793;

    // 0x14040531d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x140405322;

    // 0x14040532a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x53;
    *(uint64_t*)0x7fff001feff8 = 0x14040532e;

    // 0xaf80689b3eafe569: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = 0x6b;
```

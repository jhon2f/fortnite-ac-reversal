# Devirtualized pseudocode — chain driver_14040d9c1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040d9c1` |
| seed | `0x841cd0ff247ae391` |
| insns_emulated | `3796` |
| expected_insns | `1108` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa61692102b97461a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1072 |
| raw mem_writes | 6463 |
| stmts after lifting | 2421 |
| constant-only writes before fold | 1568 |
| constant-only writes after fold  | 1568 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 846 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0xb45854377f42cd80
   rcx = 0xb2af605248ea46cb
   rdx = 0xa61692102b9731cc
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xa61692102b97461c
```

## CSE common sub-expressions

```
    t1 = (v3181 - v3130)
    t2 = (v3193 + v3183)
    t3 = (v3319 - v3130)
    t4 = (v3193 + v3321)
    t5 = (v3141 + v3130)
    t6 = (v3353 + v3363)
    t7 = (v3183 + v3591)
    t8 = (v3591 + v3321)
    t9 = (v3582 + v3130)
   t10 = (v3646 + v3654)
   t11 = (v3822 + v3130)
   t12 = (v3824 + v3815)
   t13 = (v3483 - v3317)
   t14 = (v4588 ^ v4586)
   t15 = (v4590 * v4586)
   t16 = (v4601 >> 0x3c)
   t17 = (v4610 >> 0x2c)
   t18 = zext<?>(v4621)
   t19 = (v4614 >> (zext<64>(extract<7:0>(v4603)) & 0x3f))
   t20 = (v4624 ^ v4597)
   t21 = (v4631 * v4586)
   t22 = (v4644 ^ v4642)
   t23 = (v4646 * v4642)
   t24 = (v4657 >> 0x3c)
   t25 = (v4666 >> 0x2c)
   t26 = zext<?>(v4679)
   t27 = (v4672 >> (zext<64>(extract<7:0>(v4659)) & 0x3f))
   t28 = (v4682 ^ v4653)
   t29 = (v4689 * v4642)
   t30 = (v4638 ^ v4696)
   t31 = (v4707 ^ v4700)
   t32 = (v4718 ^ v4716)
   t33 = (v4720 * v4716)
   t34 = (v4731 >> 0x3c)
   t35 = (v4740 >> 0x2c)
   t36 = zext<?>(v4751)
   t37 = (v4744 >> (zext<64>(extract<7:0>(v4733)) & 0x3f))
   t38 = (v4754 ^ v4727)
   t39 = (v4761 * v4716)
   t40 = (v4768 ^ v4696)
   t41 = (v4779 ^ v4772)
   t42 = (v4781 | v4709)
   t43 = (v3511 ^ v4795)
   t44 = (v4797 * v4795)
   t45 = (v4808 >> 0x3c)
   t46 = (v4817 >> 0x2c)
   t47 = zext<?>(v4828)
   t48 = (v4821 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
   t49 = (v4831 ^ v4804)
   t50 = (v4838 * v4795)
   t51 = (v4845 ^ v4696)
   t52 = (v4856 ^ v4849)
   t53 = (v4858 | v4788)
   t54 = concat(0x0, ((v4887 == 0) ? 0x1 : 0x0))
   t55 = (v6564 & v6560)
   t56 = (v6566 + v6566)
   t57 = (v6562 + v6560)
   t58 = (v6581 - v6573)
   t59 = (v6583 & v6593)
   t60 = (v6585 & v6593)
   t61 = (v6648 >> 0x27)
   t62 = (v6657 >> 0x26)
   t63 = zext<?>(v6666)
   t64 = concat(0x0, (((~(v6683) & ~(v6687)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v6691)
   t66 = zext<?>(v6707)
   t67 = zext<?>(v6716)
   t68 = zext<?>(v6725)
   t69 = (v6726 << 0x27)
   t70 = (v6741 + v6734)
   t71 = (v6613 - v6761)
   t72 = (v6779 - v6757)
   t73 = (v6884 - v6877)
   t74 = (v6894 + v6886)
   t75 = (v6937 + v3130)
   t76 = (v6944 - v6877)
   t77 = (v6952 - v6931)
   t78 = (v6968 + v6960)
   t79 = (v6931 + v6877)
   t80 = (v6986 + v6978)
   t81 = (v7019 - v6562)
   t82 = (v7054 - v6562)
   t83 = (v7029 + v6562)
   t84 = (v7056 - v7033)
   t85 = concat(extract<63:8>(v7084), 0x1)
   t86 = concat(extract<63:8>(v7084), 0x0)
   t87 = (v7637 - v7364)
   t88 = (v7677 - v7669)
   t89 = (v7663 - v7691)
   t90 = (v7713 - v7669)
   t91 = (v7669 + v7687)
   t92 = (v7720 - v7687)
   t93 = (v7754 + v7746)
   t94 = (v7796 + v3130)
   t95 = (v7798 + v7789)
   t96 = (v8337 * v8335)
   t97 = (v8343 >> 0x20)
   t98 = (v8352 >> 0x3c)
   t99 = (v8345 >> (zext<64>(extract<7:0>(v8354)) & 0x3f))
  t100 = (v8361 ^ v8339)
  t101 = (v8368 * v8335)
  t102 = (v8375 ^ v8333)
  t103 = (v8390 * v8379)
  t104 = (v8396 ^ v8333)
  t105 = (v8398 ^ v8392)
  t106 = (v8412 * v8379)
  t107 = (v8418 - v8414)
  t108 = extract<63:56>(v2048)
  t109 = extract<55:48>(v2048)
  t110 = extract<47:40>(v2048)
  t111 = extract<39:32>(v2048)
  t112 = extract<31:24>(v2048)
  t113 = extract<23:16>(v2048)
  t114 = extract<15:8>(v2048)
  t115 = extract<63:56>(v2050)
  t116 = extract<55:48>(v2050)
  t117 = extract<47:40>(v2050)
  t118 = extract<39:32>(v2050)
  t119 = extract<31:24>(v2050)
  t120 = extract<23:16>(v2050)
  t121 = extract<15:8>(v2050)
  t122 = extract<63:56>(v2054)
  t123 = extract<55:48>(v2054)
  t124 = extract<47:40>(v2054)
  t125 = extract<39:32>(v2054)
  t126 = extract<31:24>(v2054)
  t127 = extract<23:16>(v2054)
  t128 = extract<15:8>(v2054)
  t129 = extract<63:56>(v2058)
  t130 = extract<55:48>(v2058)
  t131 = extract<47:40>(v2058)
  t132 = extract<39:32>(v2058)
  t133 = extract<31:24>(v2058)
  t134 = extract<23:16>(v2058)
  t135 = extract<15:8>(v2058)
  t136 = extract<63:56>(v2056)
  t137 = extract<55:48>(v2056)
  t138 = extract<47:40>(v2056)
  t139 = extract<39:32>(v2056)
  t140 = extract<31:24>(v2056)
  t141 = extract<23:16>(v2056)
  t142 = extract<15:8>(v2056)
  t143 = extract<63:56>(v2051)
  t144 = extract<55:48>(v2051)
  t145 = extract<47:40>(v2051)
  t146 = extract<39:32>(v2051)
  t147 = extract<31:24>(v2051)
  t148 = extract<23:16>(v2051)
  t149 = extract<15:8>(v2051)
  t150 = extract<63:56>(v2053)
  t151 = extract<55:48>(v2053)
  t152 = extract<47:40>(v2053)
  t153 = extract<39:32>(v2053)
  t154 = extract<31:24>(v2053)
  t155 = extract<23:16>(v2053)
  t156 = extract<15:8>(v2053)
  t157 = extract<63:56>(v2055)
  t158 = extract<55:48>(v2055)
  t159 = extract<47:40>(v2055)
  t160 = extract<39:32>(v2055)
  t161 = extract<31:24>(v2055)
  t162 = extract<23:16>(v2055)
  t163 = extract<15:8>(v2055)
  t164 = extract<63:56>(v2057)
  t165 = extract<55:48>(v2057)
  t166 = extract<47:40>(v2057)
  t167 = extract<39:32>(v2057)
  t168 = extract<31:24>(v2057)
  t169 = extract<23:16>(v2057)
  t170 = extract<15:8>(v2057)
  t171 = extract<63:56>(v2403)
  t172 = extract<55:48>(v2403)
  t173 = extract<47:40>(v2403)
  t174 = extract<39:32>(v2403)
  t175 = extract<31:24>(v2403)
  t176 = extract<23:16>(v2403)
  t177 = extract<15:8>(v2403)
  t178 = extract<63:56>(v2059)
  t179 = extract<55:48>(v2059)
  t180 = extract<47:40>(v2059)
  t181 = extract<39:32>(v2059)
  t182 = extract<31:24>(v2059)
  t183 = extract<23:16>(v2059)
  t184 = extract<15:8>(v2059)
  t185 = extract<63:56>(v2049)
  t186 = extract<55:48>(v2049)
  t187 = extract<47:40>(v2049)
  t188 = extract<39:32>(v2049)
  t189 = extract<31:24>(v2049)
  t190 = extract<23:16>(v2049)
  t191 = extract<15:8>(v2049)
  t192 = extract<63:56>(v3390)
  t193 = extract<55:48>(v3390)
  t194 = extract<47:40>(v3390)
  t195 = extract<39:32>(v3390)
  t196 = extract<31:24>(v3390)
  t197 = extract<23:16>(v3390)
  t198 = extract<15:8>(v3390)
  t199 = extract<63:56>(v3403)
  t200 = extract<55:48>(v3403)
  t201 = extract<47:40>(v3403)
  t202 = extract<39:32>(v3403)
  t203 = extract<31:24>(v3403)
  t204 = extract<23:16>(v3403)
  t205 = extract<15:8>(v3403)
  t206 = extract<63:56>(v3416)
  t207 = extract<55:48>(v3416)
  t208 = extract<47:40>(v3416)
  t209 = extract<39:32>(v3416)
  t210 = extract<31:24>(v3416)
  t211 = extract<23:16>(v3416)
  t212 = extract<15:8>(v3416)
  t213 = extract<63:56>(v3429)
  t214 = extract<55:48>(v3429)
  t215 = extract<47:40>(v3429)
  t216 = extract<39:32>(v3429)
  t217 = extract<31:24>(v3429)
  t218 = extract<23:16>(v3429)
  t219 = extract<15:8>(v3429)
  t220 = extract<63:56>(v3457)
  t221 = extract<55:48>(v3457)
  t222 = extract<47:40>(v3457)
  t223 = extract<39:32>(v3457)
  t224 = extract<31:24>(v3457)
  t225 = extract<23:16>(v3457)
  t226 = extract<15:8>(v3457)
  t227 = extract<63:56>(v3485)
  t228 = extract<55:48>(v3485)
  t229 = extract<47:40>(v3485)
  t230 = extract<39:32>(v3485)
  t231 = extract<31:24>(v3485)
  t232 = extract<23:16>(v3485)
  t233 = extract<15:8>(v3485)
  t234 = extract<63:56>(v3498)
  t235 = extract<55:48>(v3498)
  t236 = extract<47:40>(v3498)
  t237 = extract<39:32>(v3498)
  t238 = extract<31:24>(v3498)
  t239 = extract<23:16>(v3498)
  t240 = extract<15:8>(v3498)
  t241 = extract<63:56>(v3539)
  t242 = extract<55:48>(v3539)
  t243 = extract<47:40>(v3539)
  t244 = extract<39:32>(v3539)
  t245 = extract<31:24>(v3539)
  t246 = extract<23:16>(v3539)
  t247 = extract<15:8>(v3539)
  t248 = extract<63:56>(v3130)
  t249 = extract<55:48>(v3130)
  t250 = extract<47:40>(v3130)
  t251 = extract<39:32>(v3130)
  t252 = extract<31:24>(v3130)
  t253 = extract<23:16>(v3130)
  t254 = extract<15:8>(v3130)
  t255 = extract<63:56>(v3832)
  t256 = extract<55:48>(v3832)
  t257 = extract<47:40>(v3832)
  t258 = extract<39:32>(v3832)
  t259 = extract<31:24>(v3832)
  t260 = extract<23:16>(v3832)
  t261 = extract<15:8>(v3832)
  t262 = extract<31:0>(v4603)
  t263 = extract<31:0>(v4659)
  t264 = extract<31:0>(v4733)
  t265 = extract<31:0>(v4810)
  t266 = (extract<31:0>(v6659) & 0x4cdc4)
  t267 = (v6602 - v6595)
  t268 = (extract<31:0>(v6689) | v6666)
  t269 = (v6595 - v6560)
  t270 = (extract<31:0>(v6650) + zext<?>(v6701))
  t271 = (v6707 - v6691)
  t272 = (v6716 + 0x266e2)
  t273 = extract<63:56>(v6854)
  t274 = extract<55:48>(v6854)
  t275 = extract<47:40>(v6854)
  t276 = extract<39:32>(v6854)
  t277 = extract<31:24>(v6854)
  t278 = extract<23:16>(v6854)
  t279 = extract<15:8>(v6854)
  t280 = extract<63:56>(v7407)
  t281 = extract<55:48>(v7407)
  t282 = extract<47:40>(v7407)
  t283 = extract<39:32>(v7407)
  t284 = extract<31:24>(v7407)
  t285 = extract<23:16>(v7407)
  t286 = extract<15:8>(v7407)
  t287 = extract<63:56>(v7011)
  t288 = extract<55:48>(v7011)
  t289 = extract<47:40>(v7011)
  t290 = extract<39:32>(v7011)
  t291 = extract<31:24>(v7011)
  t292 = extract<23:16>(v7011)
  t293 = extract<15:8>(v7011)
  t294 = extract<63:56>(v7084)
  t295 = extract<55:48>(v7084)
  t296 = extract<47:40>(v7084)
  t297 = extract<39:32>(v7084)
  t298 = extract<31:24>(v7084)
  t299 = extract<23:16>(v7084)
  t300 = extract<15:8>(v7084)
  t301 = extract<63:56>(v7768)
  t302 = extract<55:48>(v7768)
  t303 = extract<47:40>(v7768)
  t304 = extract<39:32>(v7768)
  t305 = extract<31:24>(v7768)
  t306 = extract<23:16>(v7768)
  t307 = extract<15:8>(v7768)
  t308 = extract<63:56>(v8243)
  t309 = extract<55:48>(v8243)
  t310 = extract<47:40>(v8243)
  t311 = extract<39:32>(v8243)
  t312 = extract<31:24>(v8243)
  t313 = extract<23:16>(v8243)
  t314 = extract<15:8>(v8243)
  t315 = extract<7:0>(v8414)
  t316 = (0x2 * extract<7:0>(v8414))
  t317 = (0x3 * extract<7:0>(v8414))
  t318 = (0x4 * extract<7:0>(v8414))
  t319 = (0x5 * extract<7:0>(v8414))
  t320 = (0x6 * extract<7:0>(v8414))
  t321 = (0x7 * extract<7:0>(v8414))
  t322 = (0x8 * extract<7:0>(v8414))
  t323 = (0x9 * extract<7:0>(v8414))
  t324 = (0xa * extract<7:0>(v8414))
  t325 = (0xb * extract<7:0>(v8414))
  t326 = (0xc * extract<7:0>(v8414))
  t327 = (0xd * extract<7:0>(v8414))
  t328 = (0xe * extract<7:0>(v8414))
  t329 = (0xf * extract<7:0>(v8414))
  t330 = (0x10 * extract<7:0>(v8414))
  t331 = (0x11 * extract<7:0>(v8414))
  t332 = (0x12 * extract<7:0>(v8414))
  t333 = (0x13 * extract<7:0>(v8414))
  t334 = (0x14 * extract<7:0>(v8414))
  t335 = (0x15 * extract<7:0>(v8414))
  t336 = (0x16 * extract<7:0>(v8414))
  t337 = (0x17 * extract<7:0>(v8414))
  t338 = (0x18 * extract<7:0>(v8414))
  t339 = (0x19 * extract<7:0>(v8414))
  t340 = (0x1a * extract<7:0>(v8414))
  t341 = (0x1b * extract<7:0>(v8414))
  t342 = (0x1c * extract<7:0>(v8414))
  t343 = (0x1d * extract<7:0>(v8414))
  t344 = (0x1e * extract<7:0>(v8414))
  t345 = (0x1f * extract<7:0>(v8414))
  t346 = (0x20 * extract<7:0>(v8414))
  t347 = (0x21 * extract<7:0>(v8414))
  t348 = (0x22 * extract<7:0>(v8414))
  t349 = (0x23 * extract<7:0>(v8414))
  t350 = (0x24 * extract<7:0>(v8414))
  t351 = (0x25 * extract<7:0>(v8414))
  t352 = (0x26 * extract<7:0>(v8414))
  t353 = (0x27 * extract<7:0>(v8414))
  t354 = (0x28 * extract<7:0>(v8414))
  t355 = (0x29 * extract<7:0>(v8414))
  t356 = (0x2a * extract<7:0>(v8414))
  t357 = (0x2b * extract<7:0>(v8414))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14003cea8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406bfb07: mov rbp, rsp
    rbp = v2796;

    // 0x1406bfb11: mov rsi, qword ptr [r12 + 0x1a8]
    rsi = v2757;

    // 0x1406bfb56: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x1406bfb7f: mov r10, rdx
    r10 = v2894;

    // 0x1406bfb82: mov rax, rdx
    rax = v2894;

    // 0x1406bfb8c: mov rdx, r10
    rdx = v2939;

    // 0x1406bfb9e: mov r8, r10
    r8 = v2939;

    // 0x1406bfbb9: mov rbx, rax
    rbx = v2930;

    // 0x1406bfbc3: mov rdx, rbx
    rdx = v3007;

    // 0x1406bfbca: mov r11, rbx
    r11 = v3007;

    // 0x1406bfbf0: mov r10, rax
    r10 = v2930;

    // 0x1406bfbfe: mov rdx, r10
    rdx = v3084;

    // 0x1406bfc05: mov r15, r10
    r15 = v3084;

    // 0x1406bfc24: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1406bfc5b: mov r9, r15
    r9 = v3179;

    // 0x1406bfc5e: sub r9, rdi
    r9 = t1;

    // 0x1406bfc89: mov rdx, rax
    rdx = v2930;

    // 0x1406bfc93: mov rax, rdx
    rax = v3239;

    // 0x1406bfc9a: mov r13, rdx
    r13 = v3239;

    // 0x1406bfca5: shr r13, cl
    r13 = v3256;

    // 0x1406bfccc: lea rax, [r8 + r9]
    rax = t2;

    // 0x1406bfcdb: mov r12, rdx
    r12 = v3317;

    // 0x1406bfcde: sub r12, rdi
    r12 = t3;

    // 0x1406bfce1: add r8, r12
    r8 = t4;

    // 0x1406bfce4: sub r8, rax
    r8 = v3329;

    // 0x1406bfce7: add rbx, rdi
    rbx = t5;

    // 0x1406bfcea: add rbx, rax
    rbx = v3345;

    // 0x1406bfced: mov r14, qword ptr [rbp - 0x10]
    r14 = v2913;

    // 0x1406bfcf1: imul r8, r14
    r8 = v3337;

    // 0x1406bfcf5: add rbx, r8
    rbx = t6;

    // 0x1406bfcf8: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x1406bfcff: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1406bfd09: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1406bfd11: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1406bfd1c: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1406bfd27: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x1406bfd35: mov r11, qword ptr [rax + 0xa8]
    r11 = v2315;

    // 0x1406bfd3c: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x1406bfd4a: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1406bfd58: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x1406bfd63: mov r8, qword ptr [rax + 0xf8]
    r8 = v2053;

    // 0x1406bfd6a: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x1406bfd78: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1406bfd86: mov r13, qword ptr [rax + 0x158]
    r13 = v2059;

    // 0x1406bfda9: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1406bfdb7: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x1406bfdf3: add r9, rbx
    r9 = t7;

    // 0x1406bfdf6: add rbx, r12
    rbx = t8;

    // 0x1406bfdfd: sub rbx, r9
    rbx = v3607;

    // 0x1406bfe07: add rax, rdi
    rax = t9;

    // 0x1406bfe0a: add rax, r9
    rax = v3638;

    // 0x1406bfe0d: imul rbx, r14
    rbx = v3619;

    // 0x1406bfe11: add rax, rbx
    rax = t10;

    // 0x1406bfe33: mov r9, r11
    r9 = v3442;

    // 0x1406bfe49: mov r14, qword ptr [rbp - 0x70]
    r14 = v2881;

    // 0x1406bfeb9: add rcx, rdi
    rcx = t11;

    // 0x1406bfebc: add rcx, rax
    rcx = t12;

    // 0x1406bfec6: mov rdi, r14
    rdi = v3718;

    // 0x1406bff60: mov rbx, rdx
    rbx = v3317;

    // 0x1406bff66: mov r14, r11
    r14 = v3442;

    // 0x1406bff70: sub r12, r9
    r12 = v4042;

    // 0x1406bff73: add r9, rax
    r9 = v3977;

    // 0x1406bff76: mov r11, qword ptr [rbp - 0x10]
    r11 = v2913;

    // 0x1406bff7a: imul r12, r11
    r12 = v4050;

    // 0x1406bffa4: mov r12, rdi
    r12 = v3851;

    // 0x1406bffab: add r9, rcx
    r9 = v4115;

    // 0x1406bffb5: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3567;

    // 0x1406bffd7: sub r8, rdx
    r8 = t13;

    // 0x1406c0014: lea r8, [rdi + r15]
    r8 = v4212;

    // 0x1406c0028: imul rdx, r11
    rdx = v4262;

    // 0x1406c004d: sub rax, rbx
    rax = v4319;

    // 0x1406c0061: add rdi, r15
    rdi = v4345;

    // 0x1406c0067: add rdi, rbx
    rdi = v4361;

    // 0x1406c006e: add rdi, rcx
    rdi = v4369;

    // 0x1406c008f: mov r10, rsi
    r10 = v2818;

    // 0x1406c00a2: imul rdx, r11
    rdx = v4430;

    // 0x1406c00cd: mov r9, rcx
    r9 = v4478;

    // 0x1406c00de: mov r8, qword ptr [rbp - 0x80]
    r8 = v2930;

    // 0x1406c00e9: mov rdx, r8
    rdx = v4503;

    // 0x1406c00f0: mov rsi, r8
    rsi = v4503;

    // 0x1406c0100: add r9, rdi
    r9 = v4486;

    // 0x1406c0123: mov rdi, r13
    rdi = v3511;

    // 0x1406c0126: xor rdi, rax
    rdi = t14;

    // 0x1406c0129: imul rdi, rax
    rdi = t15;

    // 0x1406c012d: mov rdx, rdi
    rdx = v4597;

    // 0x1406c0130: shr rdx, 0x3c
    rdx = t16;

    // 0x1406c0134: mov r11, rdi
    r11 = v4597;

    // 0x1406c0139: shr r11, cl
    r11 = t17;

    // 0x1406c013c: mov ecx, edx
    rcx = t18;

    // 0x1406c013e: shr r11, cl
    r11 = t19;

    // 0x1406c0141: xor r11, rdi
    r11 = t20;

    // 0x1406c0144: imul r11, rax
    r11 = t21;

    // 0x1406c0152: mov rdi, r13
    rdi = v3511;

    // 0x1406c0155: xor rdi, rax
    rdi = t22;

    // 0x1406c0158: imul rdi, rax
    rdi = t23;

    // 0x1406c015c: mov rdx, rdi
    rdx = v4653;

    // 0x1406c015f: shr rdx, 0x3c
    rdx = t24;

    // 0x1406c0163: mov r8, rdi
    r8 = v4653;

    // 0x1406c016b: shr r8, cl
    r8 = t25;

    // 0x1406c016e: mov ecx, edx
    rcx = t26;

    // 0x1406c0170: shr r8, cl
    r8 = t27;

    // 0x1406c0173: xor r8, rdi
    r8 = t28;

    // 0x1406c0176: imul r8, rax
    r8 = t29;

    // 0x1406c017a: xor r11, r8
    r11 = t30;

    // 0x1406c0187: xor rax, r11
    rax = t31;

    // 0x1406c0194: mov r11, r13
    r11 = v3511;

    // 0x1406c0197: xor r11, rdi
    r11 = t32;

    // 0x1406c019a: imul r11, rdi
    r11 = t33;

    // 0x1406c019e: mov rdx, r11
    rdx = v4727;

    // 0x1406c01a1: shr rdx, 0x3c
    rdx = t34;

    // 0x1406c01a5: mov r15, r11
    r15 = v4727;

    // 0x1406c01aa: shr r15, cl
    r15 = t35;

    // 0x1406c01ad: mov ecx, edx
    rcx = t36;

    // 0x1406c01af: shr r15, cl
    r15 = t37;

    // 0x1406c01b2: xor r15, r11
    r15 = t38;

    // 0x1406c01b5: imul r15, rdi
    r15 = t39;

    // 0x1406c01b9: xor r15, r8
    r15 = t40;

    // 0x1406c01c6: xor rbx, r15
    rbx = t41;

    // 0x1406c01c9: or rbx, rax
    rbx = t42;

    // 0x1406c01d6: xor r13, rax
    r13 = t43;

    // 0x1406c01d9: imul r13, rax
    r13 = t44;

    // 0x1406c01dd: mov rdx, r13
    rdx = v4804;

    // 0x1406c01e0: shr rdx, 0x3c
    rdx = t45;

    // 0x1406c01e4: mov rdi, r13
    rdi = v4804;

    // 0x1406c01ea: shr rdi, cl
    rdi = t46;

    // 0x1406c01ed: mov ecx, edx
    rcx = t47;

    // 0x1406c01ef: shr rdi, cl
    rdi = t48;

    // 0x1406c01f2: xor rdi, r13
    rdi = t49;

    // 0x1406c01f5: imul rdi, rax
    rdi = t50;

    // 0x1406c01f9: xor rdi, r8
    rdi = t51;

    // 0x1406c0206: xor rax, rdi
    rax = t52;

    // 0x1406c0218: or rax, rbx
    rax = t53;

    // 0x1406c021b: setne cl
    rcx = t54;

    // 0x1406c021e: mov rsi, rcx
    rsi = v4889;

    // 0x1406c022b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3470;

    // 0x1406c022f: mov r12, rdi
    r12 = v4895;

    // 0x1406c0232: xor r12, r15
    r12 = v4893;

    // 0x1406c0239: mov rdx, r12
    rdx = v4906;

    // 0x1406c0240: mov r13, r10
    r13 = v4418;

    // 0x1406c024a: mov rbx, r12
    rbx = v4906;

    // 0x1406c025a: mov r14, rsi
    r14 = v4958;

    // 0x1406c0261: mov rsi, rdi
    rsi = v4895;

    // 0x1406c0264: mov r9, rdi
    r9 = v4895;

    // 0x1406c0271: xor rsi, rdi
    rsi = v4982;

    // 0x1406c0278: mov rdx, rsi
    rdx = v4991;

    // 0x1406c027f: mov r8, rsi
    r8 = v4991;

    // 0x1406c029d: mov rsi, r9
    rsi = v4980;

    // 0x1406c02aa: xor rsi, rdi
    rsi = v5055;

    // 0x1406c02b1: mov rdx, rsi
    rdx = v5064;

    // 0x1406c02b8: mov r10, rsi
    r10 = v5064;

    // 0x1406c02d2: mov rdx, rcx
    rdx = v5099;

    // 0x1406c0301: mov r14, qword ptr [rbp - 0x10]
    r14 = v2913;

    // 0x1406c0316: sub r10, r11
    r10 = v5183;

    // 0x1406c0319: imul r10, rcx
    r10 = v5185;

    // 0x1406c031d: mov rcx, rdx
    rcx = v5106;

    // 0x1406c0326: mov rsi, r9
    rsi = v4980;

    // 0x1406c0329: mov r12, r9
    r12 = v4980;

    // 0x1406c0336: xor rsi, rdi
    rsi = v5212;

    // 0x1406c033d: mov rdx, rsi
    rdx = v5221;

    // 0x1406c0344: mov r15, rsi
    r15 = v5221;

    // 0x1406c0358: mov rcx, r14
    rcx = v5163;

    // 0x1406c0381: mov r9, rdx
    r9 = v5307;

    // 0x1406c0388: mov rsi, r12
    rsi = v5210;

    // 0x1406c0395: xor rsi, rdi
    rsi = v5329;

    // 0x1406c039c: mov rdx, rsi
    rdx = v5338;

    // 0x1406c03a3: mov rbx, rsi
    rbx = v5338;

    // 0x1406c03ba: add r10, r11
    r10 = v5193;

    // 0x1406c03d1: add rax, r10
    rax = v5389;

    // 0x1406c03d4: mov r15, rax
    r15 = v5419;

    // 0x1406c03e1: mov r9, qword ptr [rbp - 0x80]
    r9 = v2930;

    // 0x1406c03e5: mov rsi, r9
    rsi = v5431;

    // 0x1406c03ef: mov rdx, rsi
    rdx = v5442;

    // 0x1406c03f6: mov r11, r13
    r11 = v4919;

    // 0x1406c0402: mov r8, rsi
    r8 = v5442;

    // 0x1406c0420: mov rdi, r9
    rdi = v5431;

    // 0x1406c0423: mov r14, r9
    r14 = v5431;

    // 0x1406c042d: mov rdx, rdi
    rdx = v5518;

    // 0x1406c0434: mov rax, rdi
    rax = v5518;

    // 0x1406c0462: mov rdi, r9
    rdi = v5431;

    // 0x1406c046c: mov rdx, rdi
    rdx = v5589;

    // 0x1406c0473: mov r8, rdi
    r8 = v5589;

    // 0x1406c047d: shr r8, cl
    r8 = v5606;

    // 0x1406c049a: mov r9, qword ptr [rbp - 0x18]
    r9 = v2851;

    // 0x1406c04ae: mov r12, r15
    r12 = v5427;

    // 0x1406c04bf: mov r15, rsi
    r15 = v5685;

    // 0x1406c04d3: mov rdi, r14
    rdi = v5509;

    // 0x1406c04dd: mov rdx, rdi
    rdx = v5711;

    // 0x1406c04e4: mov r10, rdi
    r10 = v5711;

    // 0x1406c0513: mov r9, rdx
    r9 = v5790;

    // 0x1406c0520: mov rdi, r14
    rdi = v5509;

    // 0x1406c052a: mov rdx, rdi
    rdx = v5805;

    // 0x1406c0531: mov r10, rdi
    r10 = v5805;

    // 0x1406c055a: mov rax, r10
    rax = v5869;

    // 0x1406c0560: mov r13, r12
    r13 = v5670;

    // 0x1406c056a: sub rax, r15
    rax = v5889;

    // 0x1406c056d: mov r12, r15
    r12 = v5689;

    // 0x1406c058b: mov r15, qword ptr [rbp - 0x48]
    r15 = v4197;

    // 0x1406c058f: mov rdi, r15
    rdi = v5943;

    // 0x1406c0599: mov rsi, rdi
    rsi = v5954;

    // 0x1406c05a0: mov r10, r11
    r10 = v5455;

    // 0x1406c05b3: mov r11, rdi
    r11 = v5954;

    // 0x1406c05bd: shr r11, cl
    r11 = v6001;

    // 0x1406c05d1: mov r8, r15
    r8 = v5943;

    // 0x1406c05db: mov rsi, r8
    rsi = v6039;

    // 0x1406c05e2: mov rax, r8
    rax = v6039;

    // 0x1406c05fa: mov r9, qword ptr [rbp - 0x70]
    r9 = v2881;

    // 0x1406c0608: add r10, r13
    r10 = v5897;

    // 0x1406c0649: mov r11, r15
    r11 = v5943;

    // 0x1406c0653: mov rsi, r11
    rsi = v6179;

    // 0x1406c065a: mov r13, r11
    r13 = v6179;

    // 0x1406c0699: mov rsi, r15
    rsi = v5943;

    // 0x1406c06a3: mov rdi, rsi
    rdi = v6276;

    // 0x1406c06aa: mov r13, rsi
    r13 = v6276;

    // 0x1406c06c1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4381;

    // 0x1406c06c5: mov r11, qword ptr [rbp - 0x50]
    r11 = v4538;

    // 0x1406c06f4: mov r11, rcx
    r11 = v6367;

    // 0x1406c0708: mov rsi, r15
    rsi = v6385;

    // 0x1406c070f: mov rbx, r15
    rbx = v6385;

    // 0x1406c072d: mov rax, rbx
    rax = v6436;

    // 0x1406c0737: sub rax, qword ptr [rbp - 0x40]
    rax = v6456;

    // 0x1406c073b: sub rax, r14
    rax = v6464;

    // 0x1406c073e: sub rax, r8
    rax = v6472;

    // 0x1406c0755: add r10, r8
    r10 = v6498;

    // 0x1406c0769: mov r12, r11
    r12 = v6418;

    // 0x1406c0770: add rax, rcx
    rax = v6516;

    // 0x1406c0781: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3429;

    // 0x1406c0788: mov rdx, r15
    rdx = v6562;

    // 0x1406c078b: and rdx, rcx
    rdx = t55;

    // 0x1406c078e: add rdx, rdx
    rdx = t56;

    // 0x1406c0791: lea rax, [r15 + rcx]
    rax = t57;

    // 0x1406c0795: mov rsi, rax
    rsi = v6581;

    // 0x1406c0798: sub rax, rdx
    rax = t58;

    // 0x1406c07a5: and rsi, rdx
    rsi = t59;

    // 0x1406c07a8: and rax, rdx
    rax = t60;

    // 0x1406c07ab: mov r9, qword ptr [rbp - 0x68]
    r9 = v3390;

    // 0x1406c07af: mov r10, qword ptr [rbp - 0x60]
    r10 = v3668;

    // 0x1406c07b3: sub r9, r10
    r9 = v6609;

    // 0x1406c07b6: mov r14, qword ptr [rbp - 0x28]
    r14 = v4958;

    // 0x1406c07ba: mov rdx, r14
    rdx = v6621;

    // 0x1406c07c1: add r10, rdx
    r10 = v6625;

    // 0x1406c07c4: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5307;

    // 0x1406c07c8: or rdi, qword ptr [rbp - 0x38]
    rdi = v5165;

    // 0x1406c07cc: mov r11, rdi
    r11 = v6639;

    // 0x1406c07cf: mov rdi, r15
    rdi = v6562;

    // 0x1406c07d2: shr rdi, 0x27
    rdi = t61;

    // 0x1406c07d6: mov r8, r15
    r8 = v6562;

    // 0x1406c07d9: shr r8, 0x26
    r8 = t62;

    // 0x1406c07dd: and r8d, 0x4cdc4
    r8 = t63;

    // 0x1406c07e9: seta bl
    rbx = t64;

    // 0x1406c07ec: or ebx, r8d
    rbx = t65;

    // 0x1406c07f2: adc edi, 0
    rdi = t66;

    // 0x1406c07f5: sub edi, ebx
    rdi = t67;

    // 0x1406c07f7: add edi, 0x266e2
    rdi = t68;

    // 0x1406c07fd: shl rdi, 0x27
    rdi = t69;

    // 0x1406c0801: sub rax, r10
    rax = v6602;

    // 0x1406c0804: add rax, rdi
    rax = t70;

    // 0x1406c0807: imul rax, r11
    rax = v6749;

    // 0x1406c080b: add rdx, rax
    rdx = v6757;

    // 0x1406c080e: sub r9, rdx
    r9 = t71;

    // 0x1406c0811: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3485;

    // 0x1406c0818: sub rdx, r10
    rdx = v6777;

    // 0x1406c081b: lea rcx, [r10 + rax]
    rcx = v6757;

    // 0x1406c081f: sub rdx, rax
    rdx = t72;

    // 0x1406c0822: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5840;

    // 0x1406c0826: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5672;

    // 0x1406c082d: or rsi, r10
    rsi = v6799;

    // 0x1406c0830: mov rax, r9
    rax = v6769;

    // 0x1406c0837: mov rdi, rsi
    rdi = v6801;

    // 0x1406c083e: add rcx, rax
    rcx = v6787;

    // 0x1406c0841: sub rdx, rax
    rdx = v6789;

    // 0x1406c0844: or r12, qword ptr [rbp - 0x20]
    r12 = v6118;

    // 0x1406c084c: add rdx, rcx
    rdx = v6827;

    // 0x1406c0860: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5455;

    // 0x1406c086a: mov rax, qword ptr [rbp - 0x108]
    rax = v3403;

    // 0x1406c0871: sub rax, rcx
    rax = t73;

    // 0x1406c087e: add rdx, rax
    rdx = t74;

    // 0x1406c0881: mov rax, rdi
    rax = v6814;

    // 0x1406c0884: or rax, r11
    rax = v6646;

    // 0x1406c088b: or rax, r14
    rax = v6906;

    // 0x1406c088e: imul rdx, rax
    rdx = v6896;

    // 0x1406c089f: add rdi, qword ptr [rbp - 0xb8]
    rdi = t75;

    // 0x1406c08a6: sub rdi, rcx
    rdi = t76;

    // 0x1406c08a9: sub rdi, rdx
    rdi = t77;

    // 0x1406c08b6: add r8, rdi
    r8 = t78;

    // 0x1406c08b9: add rdx, rcx
    rdx = t79;

    // 0x1406c08c6: add r13, rdx
    r13 = t80;

    // 0x1406c08d1: add r13, r8
    r13 = v6988;

    // 0x1406c08d4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3457;

    // 0x1406c08db: sub rcx, r15
    rcx = t81;

    // 0x1406c08de: imul rcx, rax
    rcx = v7021;

    // 0x1406c08e2: mov rdx, rcx
    rdx = v7029;

    // 0x1406c08ff: mov rax, rbx
    rax = v7046;

    // 0x1406c0902: sub rax, r15
    rax = t82;

    // 0x1406c0905: add rcx, r15
    rcx = t83;

    // 0x1406c0908: sub rax, rdx
    rax = t84;

    // 0x1406c090f: add rax, rcx
    rax = v7064;

    // 0x1406c0912: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3470;

    // 0x1406c0916: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3567;

    // 0x1406c091d: sub rcx, rdx
    rcx = v7092;

    // 0x1406c0920: mov r8, r11
    r8 = v6646;

    // 0x1406c0923: or r8, r14
    r8 = v7104;

    // 0x1406c092a: add r8, rdx
    r8 = v7094;

    // 0x1406c0937: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2930;

    // 0x1406c093b: mov r12, rdi
    r12 = v7127;

    // 0x1406c0945: mov rdx, r12
    rdx = v7138;

    // 0x1406c094c: mov r15, r12
    r15 = v7138;

    // 0x1406c0975: mov rdx, rdi
    rdx = v7193;

    // 0x1406c097c: mov r12, rdi
    r12 = v7193;

    // 0x1406c09ae: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3552;

    // 0x1406c09b5: sub rcx, r8
    rcx = v7259;

    // 0x1406c09c0: mov rsi, rcx
    rsi = v7269;

    // 0x1406c09c3: sub rdx, rdi
    rdx = v7255;

    // 0x1406c09d3: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3832;

    // 0x1406c09da: sub rdx, r8
    rdx = v7295;

    // 0x1406c09dd: sub rdx, rsi
    rdx = v7297;

    // 0x1406c09e5: sub rdx, rcx
    rdx = v7305;

    // 0x1406c09e8: add rcx, rdi
    rcx = v7273;

    // 0x1406c09eb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6843;

    // 0x1406c09f3: add rcx, rdx
    rcx = v7335;

    // 0x1406c09f6: mov r10, qword ptr [rbp - 0xe0]
    r10 = v5283;

    // 0x1406c0a07: mov r14, qword ptr [rbp - 0x98]
    r14 = v5455;

    // 0x1406c0a14: mov r11, qword ptr [rbp - 0x138]
    r11 = v3498;

    // 0x1406c0a1b: mov r8, r11
    r8 = v7364;

    // 0x1406c0a1e: sub r8, rdx
    r8 = v7366;

    // 0x1406c0a2f: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1406c0a36: mov r9, qword ptr [rbp - 0x18]
    r9 = v6541;

    // 0x1406c0a3e: mov r9, qword ptr [rbp - 0x88]
    r9 = v6854;

    // 0x1406c0a5f: setne al
    rax = t85;

    // 0x1406c0a62: or al, r15b
    rax = t85;

    // 0x1406c0a65: and al, dil
    rax = t86;

    // 0x1406c0a6b: mov r9, qword ptr [rbp - 0x60]
    r9 = v6801;

    // 0x1406c0a6f: or rax, r9
    rax = v7471;

    // 0x1406c0a76: sub rbx, rdx
    rbx = v7046;

    // 0x1406c0a79: sub rbx, rax
    rbx = v7484;

    // 0x1406c0a80: mov r10, rsi
    r10 = v7333;

    // 0x1406c0a83: add rbx, rax
    rbx = v7480;

    // 0x1406c0a86: add rbx, rdx
    rbx = v7356;

    // 0x1406c0a91: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3526;

    // 0x1406c0a98: mov r8, qword ptr [rbp - 0x120]
    r8 = v3910;

    // 0x1406c0a9f: sub r8, rdx
    r8 = v7535;

    // 0x1406c0aa2: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3513;

    // 0x1406c0aa9: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3931;

    // 0x1406c0ab0: sbb rdi, rcx
    rdi = v7547;

    // 0x1406c0ac8: mov r13, qword ptr [rbp - 0x20]
    r13 = v6118;

    // 0x1406c0acc: or rax, r13
    rax = v7582;

    // 0x1406c0ad7: add rax, rdx
    rax = v7533;

    // 0x1406c0aed: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3539;

    // 0x1406c0af4: sub rsi, r11
    rsi = t87;

    // 0x1406c0af7: mov r8, r11
    r8 = v7364;

    // 0x1406c0b04: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4958;

    // 0x1406c0b1a: mov r11, rsi
    r11 = v7639;

    // 0x1406c0b21: add r8, rdx
    r8 = v7647;

    // 0x1406c0b24: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3416;

    // 0x1406c0b2b: sub rdi, r8
    rdi = t88;

    // 0x1406c0b2e: imul rdi, qword ptr [rbp - 0x68]
    rdi = v7679;

    // 0x1406c0b33: add rdx, rdi
    rdx = v7687;

    // 0x1406c0b36: sub r11, rdx
    r11 = t89;

    // 0x1406c0b4a: sub rdx, r8
    rdx = t90;

    // 0x1406c0b4d: lea rsi, [r8 + rdi]
    rsi = t91;

    // 0x1406c0b51: sub rdx, rdi
    rdx = t92;

    // 0x1406c0b54: add rsi, r11
    rsi = v7728;

    // 0x1406c0b57: sub rdx, r11
    rdx = v7730;

    // 0x1406c0b64: add rdi, rdx
    rdi = t93;

    // 0x1406c0b6b: add rdi, rsi
    rdi = v7738;

    // 0x1406c0b8d: add rsi, qword ptr [rbp - 0xb8]
    rsi = t94;

    // 0x1406c0b94: add rsi, rdx
    rsi = t95;

    // 0x1406c0b97: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5672;

    // 0x1406c0ba2: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3377;

    // 0x1406c0ba9: mov rdx, r9
    rdx = v7820;

    // 0x1406c0bac: sub rdx, rsi
    rdx = v7822;

    // 0x1406c0bc7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5840;

    // 0x1406c0bcf: sub rdx, rdi
    rdx = v7850;

    // 0x1406c0bdf: add rdi, rsi
    rdi = v7816;

    // 0x1406c0bec: add rdx, rdi
    rdx = v7890;

    // 0x1406c0bef: mov r15, qword ptr [rbp - 0x58]
    r15 = v6418;

    // 0x1406c0bf7: add rdx, r8
    rdx = v7892;

    // 0x1406c0c0f: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3444;

    // 0x1406c0c34: add rsi, rdi
    rsi = v7959;

    // 0x1406c0c58: add rdx, rcx
    rdx = v7999;

    // 0x1406c0c5b: imul rdx, qword ptr [rbp - 0x38]
    rdx = v8001;

    // 0x1406c0c75: sub rcx, rsi
    rcx = v8013;

    // 0x1406c0c89: sub rcx, rdi
    rcx = v8035;

    // 0x1406c0c9d: sub rcx, r8
    rcx = v8057;

    // 0x1406c0cb1: sub rcx, r9
    rcx = v8079;

    // 0x1406c0cc5: add rax, r11
    rax = v7935;

    // 0x1406c0ccb: add rax, rsi
    rax = v8131;

    // 0x1406c0cce: add rax, rdi
    rax = v8139;

    // 0x1406c0cd1: add rax, r8
    rax = v8147;

    // 0x1406c0cd4: add rax, r9
    rax = v8155;

    // 0x1406c0cd7: add rax, r10
    rax = v8163;

    // 0x1406c0cf2: pop rbp
    rbp = v2057;

    // 0x1403f7397: mov rsp, r12
    rsp = v7392;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7407;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7011;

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
    r9 = v7084;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7339;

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
    rbx = v7514;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7768;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140025cbc: mov rax, rcx
    rax = v8223;

    // 0x140025cbf: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140025cc9: mov r9, rcx
    r9 = v8223;

    // 0x140025ccc: imul r9, r8
    r9 = t96;

    // 0x140025cd0: mov r10, r9
    r10 = v8339;

    // 0x140025cd3: shr r10, 0x20
    r10 = t97;

    // 0x140025cd7: mov rcx, r9
    rcx = v8339;

    // 0x140025cda: shr rcx, 0x3c
    rcx = t98;

    // 0x140025cde: shr r10, cl
    r10 = t99;

    // 0x140025ce1: xor r10, r9
    r10 = t100;

    // 0x140025ce4: imul r10, r8
    r10 = t101;

    // 0x140025ce8: xor r10, rax
    r10 = t102;

    // 0x140025ceb: mov bl, byte ptr [rdx + 8]
    rbx = 0x0;

    // 0x140025cee: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140025d01: imul rdx, r10
    rdx = t103;

    // 0x140025d0f: xor rcx, rax
    rcx = t104;

    // 0x140025d12: xor rcx, rdx
    rcx = t105;

    // 0x140025d1f: imul rax, r10
    rax = t106;

    // 0x140025d2a: sub rdx, rax
    rdx = t107;

    // 0x140025d2d: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t108;
    *(uint8_t*)0x7fff001fee4e = t109;
    *(uint8_t*)0x7fff001fee4d = t110;
    *(uint8_t*)0x7fff001fee4c = t111;
    *(uint8_t*)0x7fff001fee4b = t112;
    *(uint8_t*)0x7fff001fee4a = t113;
    *(uint8_t*)0x7fff001fee49 = t114;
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
    *(uint8_t*)0x7fff001fee77 = t115;
    *(uint8_t*)0x7fff001fee76 = t116;
    *(uint8_t*)0x7fff001fee75 = t117;
    *(uint8_t*)0x7fff001fee74 = t118;
    *(uint8_t*)0x7fff001fee73 = t119;
    *(uint8_t*)0x7fff001fee72 = t120;
    *(uint8_t*)0x7fff001fee71 = t121;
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
    *(uint8_t*)0x7fff001fee97 = t122;
    *(uint8_t*)0x7fff001fee96 = t123;
    *(uint8_t*)0x7fff001fee95 = t124;
    *(uint8_t*)0x7fff001fee94 = t125;
    *(uint8_t*)0x7fff001fee93 = t126;
    *(uint8_t*)0x7fff001fee92 = t127;
    *(uint8_t*)0x7fff001fee91 = t128;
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
    *(uint8_t*)0x7fff001feecf = t129;
    *(uint8_t*)0x7fff001feece = t130;
    *(uint8_t*)0x7fff001feecd = t131;
    *(uint8_t*)0x7fff001feecc = t132;
    *(uint8_t*)0x7fff001feecb = t133;
    *(uint8_t*)0x7fff001feeca = t134;
    *(uint8_t*)0x7fff001feec9 = t135;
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
    *(uint8_t*)0x7fff001fee27 = t136;
    *(uint8_t*)0x7fff001fee26 = t137;
    *(uint8_t*)0x7fff001fee25 = t138;
    *(uint8_t*)0x7fff001fee24 = t139;
    *(uint8_t*)0x7fff001fee23 = t140;
    *(uint8_t*)0x7fff001fee22 = t141;
    *(uint8_t*)0x7fff001fee21 = t142;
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
    *(uint8_t*)0x7fff001fef2f = t143;
    *(uint8_t*)0x7fff001fef2e = t144;
    *(uint8_t*)0x7fff001fef2d = t145;
    *(uint8_t*)0x7fff001fef2c = t146;
    *(uint8_t*)0x7fff001fef2b = t147;
    *(uint8_t*)0x7fff001fef2a = t148;
    *(uint8_t*)0x7fff001fef29 = t149;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t150;
    *(uint8_t*)0x7fff001fef3e = t151;
    *(uint8_t*)0x7fff001fef3d = t152;
    *(uint8_t*)0x7fff001fef3c = t153;
    *(uint8_t*)0x7fff001fef3b = t154;
    *(uint8_t*)0x7fff001fef3a = t155;
    *(uint8_t*)0x7fff001fef39 = t156;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t157;
    *(uint8_t*)0x7fff001fef46 = t158;
    *(uint8_t*)0x7fff001fef45 = t159;
    *(uint8_t*)0x7fff001fef44 = t160;
    *(uint8_t*)0x7fff001fef43 = t161;
    *(uint8_t*)0x7fff001fef42 = t162;
    *(uint8_t*)0x7fff001fef41 = t163;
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
    *(uint8_t*)0x7fff001fef67 = t164;
    *(uint8_t*)0x7fff001fef66 = t165;
    *(uint8_t*)0x7fff001fef65 = t166;
    *(uint8_t*)0x7fff001fef64 = t167;
    *(uint8_t*)0x7fff001fef63 = t168;
    *(uint8_t*)0x7fff001fef62 = t169;
    *(uint8_t*)0x7fff001fef61 = t170;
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
    *(uint8_t*)0x7fff001fef97 = t171;
    *(uint8_t*)0x7fff001fef96 = t172;
    *(uint8_t*)0x7fff001fef95 = t173;
    *(uint8_t*)0x7fff001fef94 = t174;
    *(uint8_t*)0x7fff001fef93 = t175;
    *(uint8_t*)0x7fff001fef92 = t176;
    *(uint8_t*)0x7fff001fef91 = t177;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t178;
    *(uint8_t*)0x7fff001fef9e = t179;
    *(uint8_t*)0x7fff001fef9d = t180;
    *(uint8_t*)0x7fff001fef9c = t181;
    *(uint8_t*)0x7fff001fef9b = t182;
    *(uint8_t*)0x7fff001fef9a = t183;
    *(uint8_t*)0x7fff001fef99 = t184;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t185;
    *(uint8_t*)0x7fff001fefb6 = t186;
    *(uint8_t*)0x7fff001fefb5 = t187;
    *(uint8_t*)0x7fff001fefb4 = t188;
    *(uint8_t*)0x7fff001fefb3 = t189;
    *(uint8_t*)0x7fff001fefb2 = t190;
    *(uint8_t*)0x7fff001fefb1 = t191;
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

    // 0x14040d9d8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14003ceb9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14003cec7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14003ced9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14003ceee: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1406bfb06: push rbp
    *(uint8_t*)0x7fff001fee37 = t164;
    *(uint8_t*)0x7fff001fee36 = t165;
    *(uint8_t*)0x7fff001fee35 = t166;
    *(uint8_t*)0x7fff001fee34 = t167;
    *(uint8_t*)0x7fff001fee33 = t168;
    *(uint8_t*)0x7fff001fee32 = t169;
    *(uint8_t*)0x7fff001fee31 = t170;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406bfb23: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x8fec5038fcde707;

    // 0x1406bfb26: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1406bfb36: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfb21b25652db73c4;

    // 0x1406bfb3c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2851;

    // 0x1406bfb4c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x8b686f9d204b171e;

    // 0x1406bfb52: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2881;

    // 0x1406bfb6a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x8fec5038fcde708;

    // 0x1406bfb71: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2913;

    // 0x1406bfbf3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x13;
    *(uint8_t*)0x7fff001fedb6 = 0x4b;
    *(uint8_t*)0x7fff001fedb5 = 0xdd;
    *(uint8_t*)0x7fff001fedb4 = 0xe2;
    *(uint8_t*)0x7fff001fedb3 = 0x95;
    *(uint8_t*)0x7fff001fedb2 = 0xe7;
    *(uint8_t*)0x7fff001fedb1 = 0x3c;
    *(uint64_t*)0x7fff001fedb0 = v2930;

    // 0x1406bfc43: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3051;

    // 0x1406bfc6e: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1406bfcbc: cmp r13, rax
    *(bytes<0>*)<sym> = 0x564fff7a199c52c0;

    // 0x1406bfd02: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x9c;
    *(uint8_t*)0x7fff001fed76 = 0x5f;
    *(uint8_t*)0x7fff001fed75 = 0x64;
    *(uint8_t*)0x7fff001fed74 = 0x50;
    *(uint8_t*)0x7fff001fed73 = 0xb;
    *(uint8_t*)0x7fff001fed72 = 0xe4;
    *(uint8_t*)0x7fff001fed71 = 0x22;
    *(uint64_t*)0x7fff001fed70 = v3377;

    // 0x1406bfd0d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t192;
    *(uint8_t*)0x7fff001fedce = t193;
    *(uint8_t*)0x7fff001fedcd = t194;
    *(uint8_t*)0x7fff001fedcc = t195;
    *(uint8_t*)0x7fff001fedcb = t196;
    *(uint8_t*)0x7fff001fedca = t197;
    *(uint8_t*)0x7fff001fedc9 = t198;
    *(uint64_t*)0x7fff001fedc8 = v3390;

    // 0x1406bfd15: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t199;
    *(uint8_t*)0x7fff001fed2e = t200;
    *(uint8_t*)0x7fff001fed2d = t201;
    *(uint8_t*)0x7fff001fed2c = t202;
    *(uint8_t*)0x7fff001fed2b = t203;
    *(uint8_t*)0x7fff001fed2a = t204;
    *(uint8_t*)0x7fff001fed29 = t205;
    *(uint64_t*)0x7fff001fed28 = v3403;

    // 0x1406bfd20: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t206;
    *(uint8_t*)0x7fff001fecde = t207;
    *(uint8_t*)0x7fff001fecdd = t208;
    *(uint8_t*)0x7fff001fecdc = t209;
    *(uint8_t*)0x7fff001fecdb = t210;
    *(uint8_t*)0x7fff001fecda = t211;
    *(uint8_t*)0x7fff001fecd9 = t212;
    *(uint64_t*)0x7fff001fecd8 = v3416;

    // 0x1406bfd2e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t213;
    *(uint8_t*)0x7fff001fed3e = t214;
    *(uint8_t*)0x7fff001fed3d = t215;
    *(uint8_t*)0x7fff001fed3c = t216;
    *(uint8_t*)0x7fff001fed3b = t217;
    *(uint8_t*)0x7fff001fed3a = t218;
    *(uint8_t*)0x7fff001fed39 = t219;
    *(uint64_t*)0x7fff001fed38 = v3429;

    // 0x1406bfd43: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3444;

    // 0x1406bfd51: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t220;
    *(uint8_t*)0x7fff001fed1e = t221;
    *(uint8_t*)0x7fff001fed1d = t222;
    *(uint8_t*)0x7fff001fed1c = t223;
    *(uint8_t*)0x7fff001fed1b = t224;
    *(uint8_t*)0x7fff001fed1a = t225;
    *(uint8_t*)0x7fff001fed19 = t226;
    *(uint64_t*)0x7fff001fed18 = v3457;

    // 0x1406bfd5f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3470;

    // 0x1406bfd71: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t227;
    *(uint8_t*)0x7fff001fedae = t228;
    *(uint8_t*)0x7fff001fedad = t229;
    *(uint8_t*)0x7fff001fedac = t230;
    *(uint8_t*)0x7fff001fedab = t231;
    *(uint8_t*)0x7fff001fedaa = t232;
    *(uint8_t*)0x7fff001feda9 = t233;
    *(uint64_t*)0x7fff001feda8 = v3485;

    // 0x1406bfd7f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t234;
    *(uint8_t*)0x7fff001fecfe = t235;
    *(uint8_t*)0x7fff001fecfd = t236;
    *(uint8_t*)0x7fff001fecfc = t237;
    *(uint8_t*)0x7fff001fecfb = t238;
    *(uint8_t*)0x7fff001fecfa = t239;
    *(uint8_t*)0x7fff001fecf9 = t240;
    *(uint64_t*)0x7fff001fecf8 = v3498;

    // 0x1406bfd94: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3513;

    // 0x1406bfda2: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3526;

    // 0x1406bfdb0: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t241;
    *(uint8_t*)0x7fff001fece6 = t242;
    *(uint8_t*)0x7fff001fece5 = t243;
    *(uint8_t*)0x7fff001fece4 = t244;
    *(uint8_t*)0x7fff001fece3 = t245;
    *(uint8_t*)0x7fff001fece2 = t246;
    *(uint8_t*)0x7fff001fece1 = t247;
    *(uint64_t*)0x7fff001fece0 = v3539;

    // 0x1406bfdbe: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x5c;
    *(uint8_t*)0x7fff001fed06 = 0x2c;
    *(uint8_t*)0x7fff001fed05 = 0x72;
    *(uint8_t*)0x7fff001fed04 = 0x90;
    *(uint8_t*)0x7fff001fed03 = 0x98;
    *(uint8_t*)0x7fff001fed02 = 0xb5;
    *(uint8_t*)0x7fff001fed01 = 0xd1;
    *(uint64_t*)0x7fff001fed00 = v3552;

    // 0x1406bfdd2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3567;

    // 0x1406bfe00: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t248;
    *(uint8_t*)0x7fff001fed7e = t249;
    *(uint8_t*)0x7fff001fed7d = t250;
    *(uint8_t*)0x7fff001fed7c = t251;
    *(uint8_t*)0x7fff001fed7b = t252;
    *(uint8_t*)0x7fff001fed7a = t253;
    *(uint8_t*)0x7fff001fed79 = t254;
    *(uint64_t*)0x7fff001fed78 = v3130;

    // 0x1406bfe22: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3668;

    // 0x1406bfebf: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t255;
    *(uint8_t*)0x7fff001fed26 = t256;
    *(uint8_t*)0x7fff001fed25 = t257;
    *(uint8_t*)0x7fff001fed24 = t258;
    *(uint8_t*)0x7fff001fed23 = t259;
    *(uint8_t*)0x7fff001fed22 = t260;
    *(uint8_t*)0x7fff001fed21 = t261;
    *(uint64_t*)0x7fff001fed20 = v3832;

    // 0x1406bfecd: mov qword ptr [rbx + rdx], rcx
    *(uint8_t*)0x7fff001fecc7 = t255;
    *(uint8_t*)0x7fff001fecc6 = t256;
    *(uint8_t*)0x7fff001fecc5 = t257;
    *(uint8_t*)0x7fff001fecc4 = t258;
    *(uint8_t*)0x7fff001fecc3 = t259;
    *(uint8_t*)0x7fff001fecc2 = t260;
    *(uint8_t*)0x7fff001fecc1 = t261;
    *(uint64_t*)0x7fff001fecc0 = v3832;

    // 0x1406bff0c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x62;
    *(uint8_t*)0x7fff001fed16 = 0xea;
    *(uint8_t*)0x7fff001fed15 = 0x5a;
    *(uint8_t*)0x7fff001fed14 = 0xdf;
    *(uint8_t*)0x7fff001fed13 = 0x2c;
    *(uint8_t*)0x7fff001fed12 = 0xe9;
    *(uint8_t*)0x7fff001fed11 = 0x7;
    *(uint64_t*)0x7fff001fed10 = v3910;

    // 0x1406bff1c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3931;

    // 0x1406bff31: movdqu xmmword ptr [r9 + rdx], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x62;
    *(uint8_t*)0x7fff001fecc6 = 0xea;
    *(uint8_t*)0x7fff001fecc5 = 0x5a;
    *(uint8_t*)0x7fff001fecc4 = 0xdf;
    *(uint128_t*)0x7fff001fecc0 = 0x62ea5adf2ce90746;

    // 0x1406bff58: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3304;

    // 0x1406bff69: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3442;

    // 0x1406bffd3: mov dword ptr [rcx + r9], eax
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1406bffe2: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v4197;

    // 0x1406c0071: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4381;

    // 0x1406c0103: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint64_t*)0x7fff001fede0 = v4538;

    // 0x1406c0112: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xe7;
    *(uint8_t*)0x7fff001fed36 = 0x58;
    *(uint8_t*)0x7fff001fed35 = 0x69;
    *(uint8_t*)0x7fff001fed34 = 0x44;
    *(uint8_t*)0x7fff001fed33 = 0x4f;
    *(uint8_t*)0x7fff001fed32 = 0x8f;
    *(uint8_t*)0x7fff001fed31 = 0xf4;
    *(uint64_t*)0x7fff001fed30 = v4568;

    // 0x1406c013c: mov ecx, edx
    *(bytes<0>*)<sym> = t262;

    // 0x1406c016e: mov ecx, edx
    *(bytes<0>*)<sym> = t263;

    // 0x1406c01ad: mov ecx, edx
    *(bytes<0>*)<sym> = t264;

    // 0x1406c01ed: mov ecx, edx
    *(bytes<0>*)<sym> = t265;

    // 0x1406c025d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4958;

    // 0x1406c02d5: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x4d;
    *(uint8_t*)0x7fff001fed46 = 0xbd;
    *(uint8_t*)0x7fff001fed45 = 0xf3;
    *(uint8_t*)0x7fff001fed44 = 0xbd;
    *(uint8_t*)0x7fff001fed43 = 0x6f;
    *(uint8_t*)0x7fff001fed42 = 0xb0;
    *(uint8_t*)0x7fff001fed41 = 0x8d;
    *(uint64_t*)0x7fff001fed40 = v5099;

    // 0x1406c02f3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x34;
    *(uint8_t*)0x7fff001fed4e = 0xca;
    *(uint8_t*)0x7fff001fed4d = 0xb1;
    *(uint8_t*)0x7fff001fed4c = 0x93;
    *(uint8_t*)0x7fff001fed4b = 0x85;
    *(uint8_t*)0x7fff001fed4a = 0x59;
    *(uint8_t*)0x7fff001fed49 = 0xb;
    *(uint64_t*)0x7fff001fed48 = v5139;

    // 0x1406c0308: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5165;

    // 0x1406c036d: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x6b;
    *(uint8_t*)0x7fff001fed56 = 0x18;
    *(uint8_t*)0x7fff001fed55 = 0x99;
    *(uint8_t*)0x7fff001fed54 = 0xf8;
    *(uint8_t*)0x7fff001fed53 = 0x63;
    *(uint8_t*)0x7fff001fed52 = 0xa8;
    *(uint8_t*)0x7fff001fed51 = 0xa1;
    *(uint64_t*)0x7fff001fed50 = v5283;

    // 0x1406c0384: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5307;

    // 0x1406c04b4: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5672;

    // 0x1406c04e7: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1e;

    // 0x1406c050d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x389e86096908f62f;

    // 0x1406c0545: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5840;

    // 0x1406c0553: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x94;
    *(uint8_t*)0x7fff001fed5e = 0x37;
    *(uint8_t*)0x7fff001fed5d = 0xbc;
    *(uint8_t*)0x7fff001fed5c = 0xbd;
    *(uint8_t*)0x7fff001fed5b = 0xa2;
    *(uint8_t*)0x7fff001fed5a = 0x81;
    *(uint8_t*)0x7fff001fed59 = 0x9;
    *(uint64_t*)0x7fff001fed58 = v5869;

    // 0x1406c0563: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0xf7;
    *(uint8_t*)0x7fff001fed66 = 0x54;
    *(uint8_t*)0x7fff001fed65 = 0x23;
    *(uint8_t*)0x7fff001fed64 = 0x45;
    *(uint8_t*)0x7fff001fed63 = 0x9b;
    *(uint8_t*)0x7fff001fed62 = 0xdd;
    *(uint8_t*)0x7fff001fed61 = 0x64;
    *(uint64_t*)0x7fff001fed60 = v5670;

    // 0x1406c0570: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v5689;

    // 0x1406c05a3: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x1f;
    *(uint8_t*)0x7fff001fed9e = 0xfd;
    *(uint8_t*)0x7fff001fed9d = 0x45;
    *(uint8_t*)0x7fff001fed9c = 0x54;
    *(uint8_t*)0x7fff001fed9b = 0x2a;
    *(uint8_t*)0x7fff001fed9a = 0xd2;
    *(uint8_t*)0x7fff001fed99 = 0xfb;
    *(uint64_t*)0x7fff001fed98 = v5455;

    // 0x1406c061b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6118;

    // 0x1406c0632: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xde1a35e1277475be;

    // 0x1406c0639: mov dword ptr [rbp - 0x90], edi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1406c0683: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7d424664a02b1da2;

    // 0x1406c0689: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1406c06c9: mov qword ptr [rcx + rdi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x5c;
    *(uint64_t*)0x7fff001ff008 = v6313;

    // 0x1406c06e1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb8ba89fdf3a1ea8a;

    // 0x1406c06ed: mov dword ptr [rbp - 0x50], esi
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1406c0729: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0xab;
    *(uint8_t*)0x7fff001fedee = 0xc0;
    *(uint8_t*)0x7fff001feded = 0x91;
    *(uint8_t*)0x7fff001fedec = 0xa6;
    *(uint8_t*)0x7fff001fedeb = 0xc0;
    *(uint8_t*)0x7fff001fedea = 0x9a;
    *(uint8_t*)0x7fff001fede9 = 0xd2;
    *(uint64_t*)0x7fff001fede8 = v6436;

    // 0x1406c076c: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6418;

    // 0x1406c0773: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x2;
    *(uint8_t*)0x7fff001fee1e = 0xe3;
    *(uint8_t*)0x7fff001fee1d = 0xa3;
    *(uint8_t*)0x7fff001fee1c = 0x91;
    *(uint8_t*)0x7fff001fee1b = 0x22;
    *(uint8_t*)0x7fff001fee1a = 0xa9;
    *(uint8_t*)0x7fff001fee19 = 0xd3;
    *(uint64_t*)0x7fff001fee18 = v6541;

    // 0x1406c07dd: and r8d, 0x4cdc4
    *(bytes<0>*)<sym> = t266;

    // 0x1406c07e6: cmp rax, rsi
    *(bytes<0>*)<sym> = t267;

    // 0x1406c07ec: or ebx, r8d
    *(bytes<0>*)<sym> = t268;

    // 0x1406c07ef: cmp rsi, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x1406c07f2: adc edi, 0
    *(bytes<0>*)<sym> = t270;

    // 0x1406c07f5: sub edi, ebx
    *(bytes<0>*)<sym> = t271;

    // 0x1406c07f7: add edi, 0x266e2
    *(bytes<0>*)<sym> = t272;

    // 0x1406c083a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6801;

    // 0x1406c084f: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t273;
    *(uint8_t*)0x7fff001fedae = t274;
    *(uint8_t*)0x7fff001fedad = t275;
    *(uint8_t*)0x7fff001fedac = t276;
    *(uint8_t*)0x7fff001fedab = t277;
    *(uint8_t*)0x7fff001fedaa = t278;
    *(uint8_t*)0x7fff001feda9 = t279;
    *(uint64_t*)0x7fff001feda8 = v6854;

    // 0x1406c0887: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6646;

    // 0x1406c08c9: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6843;

    // 0x1406c0a3a: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x2;
    *(uint8_t*)0x7fff001fee46 = 0xe3;
    *(uint8_t*)0x7fff001fee45 = 0xa3;
    *(uint8_t*)0x7fff001fee44 = 0x91;
    *(uint8_t*)0x7fff001fee43 = 0x22;
    *(uint8_t*)0x7fff001fee42 = 0xa9;
    *(uint8_t*)0x7fff001fee41 = 0xd3;
    *(uint64_t*)0x7fff001fee40 = v7394;

    // 0x1406c0a45: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
    *(uint64_t*)0x7fff001fee48 = v7407;

    // 0x1406c0a4a: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
    *(uint64_t*)0x7fff001fee70 = v7011;

    // 0x1406c0a4f: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t294;
    *(uint8_t*)0x7fff001fef2e = t295;
    *(uint8_t*)0x7fff001fef2d = t296;
    *(uint8_t*)0x7fff001fef2c = t297;
    *(uint8_t*)0x7fff001fef2b = t298;
    *(uint8_t*)0x7fff001fef2a = t299;
    *(uint8_t*)0x7fff001fef29 = t300;
    *(uint64_t*)0x7fff001fef28 = v7084;

    // 0x1406c0a57: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7339;

    // 0x1406c0a89: mov qword ptr [r12 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7514;

    // 0x1406c0add: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7599;

    // 0x1406c0ae5: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7607;

    // 0x1406c0b6e: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t301;
    *(uint8_t*)0x7fff001fefb6 = t302;
    *(uint8_t*)0x7fff001fefb5 = t303;
    *(uint8_t*)0x7fff001fefb4 = t304;
    *(uint8_t*)0x7fff001fefb3 = t305;
    *(uint8_t*)0x7fff001fefb2 = t306;
    *(uint8_t*)0x7fff001fefb1 = t307;
    *(uint64_t*)0x7fff001fefb0 = v7768;

    // 0x1406c0bfa: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xd2;
    *(uint8_t*)0x7fff001fefde = 0x5b;
    *(uint8_t*)0x7fff001fefdd = 0x65;
    *(uint8_t*)0x7fff001fefdc = 0x22;
    *(uint8_t*)0x7fff001fefdb = 0xac;
    *(uint8_t*)0x7fff001fefda = 0xc1;
    *(uint8_t*)0x7fff001fefd9 = 0xcf;
    *(uint64_t*)0x7fff001fefd8 = v7906;

    // 0x1406c0c37: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x20;
    *(uint8_t*)0x7fff001fefe6 = 0xd4;
    *(uint8_t*)0x7fff001fefe5 = 0x3a;
    *(uint8_t*)0x7fff001fefe4 = 0x74;
    *(uint8_t*)0x7fff001fefe3 = 0xdc;
    *(uint8_t*)0x7fff001fefe2 = 0xc7;
    *(uint8_t*)0x7fff001fefe1 = 0xcb;
    *(uint64_t*)0x7fff001fefe0 = v7961;

    // 0x1406c0c46: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7980;

    // 0x1403f739a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x1403f739f;

    // 0x1403f73a7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x1403f73ab;

    // 0x140025cb6: push rsi
    *(uint8_t*)0x7fff001feff7 = t308;
    *(uint8_t*)0x7fff001feff6 = t309;
    *(uint8_t*)0x7fff001feff5 = t310;
    *(uint8_t*)0x7fff001feff4 = t311;
    *(uint8_t*)0x7fff001feff3 = t312;
    *(uint8_t*)0x7fff001feff2 = t313;
    *(uint8_t*)0x7fff001feff1 = t314;
    *(uint64_t*)0x7fff001feff0 = v8243;

    // 0x140025cb7: push rbx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8273;

    // 0x140025d2d: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x5d;
    *(uint64_t*)0x7fff001fefb8 = 0x140025d2f;

    // 0xa61692102b9731cc: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t315;
    *(uint8_t*)0xb45854377f42cd80 = t315;

    // 0xa61692102b9731ce: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t316;
    *(uint8_t*)0xb45854377f42cd80 = t316;

    // 0xa61692102b9731d0: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t317;
    *(uint8_t*)0xb45854377f42cd80 = t317;

    // 0xa61692102b9731d2: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t318;
    *(uint8_t*)0xb45854377f42cd80 = t318;

    // 0xa61692102b9731d4: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t319;
    *(uint8_t*)0xb45854377f42cd80 = t319;

    // 0xa61692102b9731d6: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t320;
    *(uint8_t*)0xb45854377f42cd80 = t320;

    // 0xa61692102b9731d8: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t321;
    *(uint8_t*)0xb45854377f42cd80 = t321;

    // 0xa61692102b9731da: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t322;
    *(uint8_t*)0xb45854377f42cd80 = t322;

    // 0xa61692102b9731dc: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t323;
    *(uint8_t*)0xb45854377f42cd80 = t323;

    // 0xa61692102b9731de: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t324;
    *(uint8_t*)0xb45854377f42cd80 = t324;

    // 0xa61692102b9731e0: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t325;
    *(uint8_t*)0xb45854377f42cd80 = t325;

    // 0xa61692102b9731e2: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t326;
    *(uint8_t*)0xb45854377f42cd80 = t326;

    // 0xa61692102b9731e4: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t327;
    *(uint8_t*)0xb45854377f42cd80 = t327;

    // 0xa61692102b9731e6: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t328;
    *(uint8_t*)0xb45854377f42cd80 = t328;

    // 0xa61692102b9731e8: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t329;
    *(uint8_t*)0xb45854377f42cd80 = t329;

    // 0xa61692102b9731ea: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t330;
    *(uint8_t*)0xb45854377f42cd80 = t330;

    // 0xa61692102b9731ec: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t331;
    *(uint8_t*)0xb45854377f42cd80 = t331;

    // 0xa61692102b9731ee: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t332;
    *(uint8_t*)0xb45854377f42cd80 = t332;

    // 0xa61692102b9731f0: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t333;
    *(uint8_t*)0xb45854377f42cd80 = t333;

    // 0xa61692102b9731f2: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t334;
    *(uint8_t*)0xb45854377f42cd80 = t334;

    // 0xa61692102b9731f4: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t335;
    *(uint8_t*)0xb45854377f42cd80 = t335;

    // 0xa61692102b9731f6: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t336;
    *(uint8_t*)0xb45854377f42cd80 = t336;

    // 0xa61692102b9731f8: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t337;
    *(uint8_t*)0xb45854377f42cd80 = t337;

    // 0xa61692102b9731fa: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t338;
    *(uint8_t*)0xb45854377f42cd80 = t338;

    // 0xa61692102b9731fc: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t339;
    *(uint8_t*)0xb45854377f42cd80 = t339;

    // 0xa61692102b9731fe: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t340;
    *(uint8_t*)0xb45854377f42cd80 = t340;

    // 0xa61692102b973200: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t341;
    *(uint8_t*)0xb45854377f42cd80 = t341;

    // 0xa61692102b973202: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t342;
    *(uint8_t*)0xb45854377f42cd80 = t342;

    // 0xa61692102b973204: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t343;
    *(uint8_t*)0xb45854377f42cd80 = t343;

    // 0xa61692102b973206: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t344;
    *(uint8_t*)0xb45854377f42cd80 = t344;

    // 0xa61692102b973208: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t345;
    *(uint8_t*)0xb45854377f42cd80 = t345;

    // 0xa61692102b97320a: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t346;
    *(uint8_t*)0xb45854377f42cd80 = t346;

    // 0xa61692102b97320c: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t347;
    *(uint8_t*)0xb45854377f42cd80 = t347;

    // 0xa61692102b97320e: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t348;
    *(uint8_t*)0xb45854377f42cd80 = t348;

    // 0xa61692102b973210: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t349;
    *(uint8_t*)0xb45854377f42cd80 = t349;

    // 0xa61692102b973212: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t350;
    *(uint8_t*)0xb45854377f42cd80 = t350;

    // 0xa61692102b973214: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t351;
    *(uint8_t*)0xb45854377f42cd80 = t351;

    // 0xa61692102b973216: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t352;
    *(uint8_t*)0xb45854377f42cd80 = t352;

    // 0xa61692102b973218: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t353;
    *(uint8_t*)0xb45854377f42cd80 = t353;

    // 0xa61692102b97321a: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t354;
    *(uint8_t*)0xb45854377f42cd80 = t354;

    // 0xa61692102b97321c: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t355;
    *(uint8_t*)0xb45854377f42cd80 = t355;

    // 0xa61692102b97321e: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t356;
    *(uint8_t*)0xb45854377f42cd80 = t356;

    // 0xa61692102b973220: add byte ptr [rax], al
    *(uint8_t*)0xb45854377f42cd80 = t357;
    *(uint8_t*)0xb45854377f42cd80 = t357;
```

# Devirtualized pseudocode — chain driver_1404892ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404892ba` |
| seed | `0x804bf5c5d6390ca7` |
| insns_emulated | `3428` |
| expected_insns | `762` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef40e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 732 |
| raw mem_writes | 6148 |
| stmts after lifting | 1756 |
| constant-only writes before fold | 1021 |
| constant-only writes after fold  | 1021 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 488 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef410
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3758 ^ v3756)
    t3 = (v3762 * v3756)
    t4 = (v3773 >> 0x3c)
    t5 = (v3782 >> 0x20)
    t6 = (v3784 >> (zext<64>(extract<7:0>(v3775)) & 0x3f))
    t7 = (v3800 ^ v3798)
    t8 = (v3802 * v3798)
    t9 = (v3813 >> 0x3c)
   t10 = (v3822 >> 0x20)
   t11 = (v3824 >> (zext<64>(extract<7:0>(v3815)) & 0x3f))
   t12 = (v3791 ^ v3769)
   t13 = (v3838 * v3756)
   t14 = (v3831 ^ v3809)
   t15 = (v3849 * v3798)
   t16 = (v3856 ^ v3845)
   t17 = (v3867 ^ v3860)
   t18 = (v3891 ^ v3876)
   t19 = (v3893 * v3876)
   t20 = (v3904 >> 0x3c)
   t21 = (v3913 >> 0x20)
   t22 = (v3915 >> (zext<64>(extract<7:0>(v3906)) & 0x3f))
   t23 = (v3922 ^ v3900)
   t24 = (v3929 * v3876)
   t25 = (v3936 ^ v3845)
   t26 = (v3958 ^ v3940)
   t27 = concat(extract<63:8>(v3760), 0x0)
   t28 = (v3960 | v3869)
   t29 = concat(extract<63:8>(v3869), ((v3983 == 1) ? 0x1 : 0x0))
   t30 = (v3989 ^ v3987)
   t31 = (v3991 * v3987)
   t32 = (v4002 >> 0x3c)
   t33 = (v4011 >> 0x20)
   t34 = (v4013 >> (zext<64>(extract<7:0>(v4004)) & 0x3f))
   t35 = (v4020 ^ v3998)
   t36 = (v4027 * v3987)
   t37 = concat(extract<63:8>(v3869), 0x0)
   t38 = (v4034 ^ v3845)
   t39 = concat(0x0, ((v4060 == 1) ? 0x1 : 0x0))
   t40 = (v4260 + v4616)
   t41 = (v4766 ^ v4762)
   t42 = (v4768 * v4762)
   t43 = (v4779 >> 0x3c)
   t44 = (v4788 >> 0x20)
   t45 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
   t46 = (v4797 ^ v4775)
   t47 = (v4813 ^ v4811)
   t48 = (v4815 * v4811)
   t49 = (v4826 >> 0x3c)
   t50 = (v4835 >> 0x20)
   t51 = (v4837 >> (zext<64>(extract<7:0>(v4828)) & 0x3f))
   t52 = (v4804 * v4762)
   t53 = (v4844 ^ v4822)
   t54 = (v4855 * v4811)
   t55 = (v4851 ^ v4862)
   t56 = (v4875 ^ v4873)
   t57 = (v4877 * v4873)
   t58 = (v4888 >> 0x3c)
   t59 = (v4897 >> 0x20)
   t60 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t61 = (v4913 ^ v4866)
   t62 = (v4906 ^ v4884)
   t63 = (v4922 * v4873)
   t64 = (v4929 ^ v4862)
   t65 = (v4940 ^ v4933)
   t66 = (v4942 | v4915)
   t67 = concat(extract<63:8>(v4991), ((v4996 == 1) ? 0x1 : 0x0))
   t68 = (v5002 ^ v5000)
   t69 = (v5004 * v5000)
   t70 = (v5015 >> 0x3c)
   t71 = (v5024 >> 0x20)
   t72 = (v5026 >> (zext<64>(extract<7:0>(v5017)) & 0x3f))
   t73 = (v5033 ^ v5011)
   t74 = (v5040 * v5000)
   t75 = concat(0x0, (0x1 & ((v4996 == 1) ? 0x1 : 0x0)))
   t76 = (v5047 ^ v4862)
   t77 = concat(0x0, ((v5080 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v5089)
   t79 = zext<?>(v5092)
   t80 = (v5102 ^ v5100)
   t81 = (v5104 * v5100)
   t82 = (v5115 >> 0x3c)
   t83 = (v5124 >> 0x20)
   t84 = (v5126 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
   t85 = (v5133 ^ v5111)
   t86 = (v5140 * v5100)
   t87 = (v5147 ^ v4862)
   t88 = (v5166 - v5158)
   t89 = (v5176 + v5168)
   t90 = (v5178 * v5093)
   t91 = (v5186 + v5158)
   t92 = (v5276 - v5228)
   t93 = (v5292 - v5228)
   t94 = (v5310 + v5302)
   t95 = (v5320 + v4764)
   t96 = (v5322 ^ v5332)
   t97 = (v5334 * v5332)
   t98 = (v5345 >> 0x3c)
   t99 = (v5354 >> 0x20)
  t100 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
  t101 = (v5363 ^ v5341)
  t102 = (v5370 * v5332)
  t103 = (v5377 ^ v3845)
  t104 = (v5381 - v5228)
  t105 = (v5428 - v5396)
  t106 = (v5450 + v5442)
  t107 = (v5396 + v4195)
  t108 = (v5468 + v5480)
  t109 = (v5151 - v4221)
  t110 = (v5528 + v5520)
  t111 = (v5577 - v5542)
  t112 = (v5530 * v5093)
  t113 = (v5608 * v5093)
  t114 = (v5640 * v5579)
  t115 = (v5651 + v4596)
  t116 = (v5665 - v5653)
  t117 = (v5672 - v5647)
  t118 = (v5688 + v5680)
  t119 = (v5653 + v5647)
  t120 = (v5706 + v5698)
  t121 = (v5876 * v5587)
  t122 = (v5866 + v5878)
  t123 = (v5882 - v5878)
  t124 = (v5868 - v5878)
  t125 = (v5934 - v5936)
  t126 = (v5952 - v5936)
  t127 = (v5975 + v5967)
  t128 = (v6075 * v6077)
  t129 = (v6077 - v6068)
  t130 = (v6083 + v6091)
  t131 = (v5587 * v6093)
  t132 = (v6079 - v6101)
  t133 = (v6105 - v6068)
  t134 = (v6113 + v6091)
  t135 = (v6133 - v6101)
  t136 = (v6101 + v6068)
  t137 = (v6169 + v6161)
  t138 = (v6202 + v5594)
  t139 = (v6212 - v6204)
  t140 = (v6234 - v6226)
  t141 = (v6244 + v6236)
  t142 = (v6266 - v6258)
  t143 = (v6292 + v6284)
  t144 = (v5598 - v6348)
  t145 = (v6358 + v6350)
  t146 = (v6380 + v6372)
  t147 = (v6402 + v6394)
  t148 = (v6424 + v6416)
  t149 = (v6452 + v6348)
  t150 = (v6500 + v6492)
  t151 = (v6502 + v5490)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v2403)
  t216 = extract<55:48>(v2403)
  t217 = extract<47:40>(v2403)
  t218 = extract<39:32>(v2403)
  t219 = extract<31:24>(v2403)
  t220 = extract<23:16>(v2403)
  t221 = extract<15:8>(v2403)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<63:56>(v3760)
  t237 = extract<55:48>(v3760)
  t238 = extract<47:40>(v3760)
  t239 = extract<39:32>(v3760)
  t240 = extract<31:24>(v3760)
  t241 = extract<23:16>(v3760)
  t242 = extract<15:8>(v3760)
  t243 = extract<63:56>(v3845)
  t244 = extract<55:48>(v3845)
  t245 = extract<47:40>(v3845)
  t246 = extract<39:32>(v3845)
  t247 = extract<31:24>(v3845)
  t248 = extract<23:16>(v3845)
  t249 = extract<15:8>(v3845)
  t250 = (v4045 - v4052)
  t251 = extract<63:56>(v4180)
  t252 = extract<55:48>(v4180)
  t253 = extract<47:40>(v4180)
  t254 = extract<39:32>(v4180)
  t255 = extract<31:24>(v4180)
  t256 = extract<23:16>(v4180)
  t257 = extract<15:8>(v4180)
  t258 = extract<63:56>(v4234)
  t259 = extract<55:48>(v4234)
  t260 = extract<47:40>(v4234)
  t261 = extract<39:32>(v4234)
  t262 = extract<31:24>(v4234)
  t263 = extract<23:16>(v4234)
  t264 = extract<15:8>(v4234)
  t265 = extract<63:56>(v4247)
  t266 = extract<55:48>(v4247)
  t267 = extract<47:40>(v4247)
  t268 = extract<39:32>(v4247)
  t269 = extract<31:24>(v4247)
  t270 = extract<23:16>(v4247)
  t271 = extract<15:8>(v4247)
  t272 = extract<63:56>(v4635)
  t273 = extract<55:48>(v4635)
  t274 = extract<47:40>(v4635)
  t275 = extract<39:32>(v4635)
  t276 = extract<31:24>(v4635)
  t277 = extract<23:16>(v4635)
  t278 = extract<15:8>(v4635)
  t279 = (v5058 - v5065)
  t280 = (0x1 & ((v4996 == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v5088)
  t282 = (extract<31:0>(v5086) & v5089)
  t283 = extract<63:56>(v5490)
  t284 = extract<55:48>(v5490)
  t285 = extract<47:40>(v5490)
  t286 = extract<39:32>(v5490)
  t287 = extract<31:24>(v5490)
  t288 = extract<23:16>(v5490)
  t289 = extract<15:8>(v5490)
  t290 = extract<63:56>(v5616)
  t291 = extract<55:48>(v5616)
  t292 = extract<47:40>(v5616)
  t293 = extract<39:32>(v5616)
  t294 = extract<31:24>(v5616)
  t295 = extract<23:16>(v5616)
  t296 = extract<15:8>(v5616)
  t297 = extract<63:56>(v5498)
  t298 = extract<55:48>(v5498)
  t299 = extract<47:40>(v5498)
  t300 = extract<39:32>(v5498)
  t301 = extract<31:24>(v5498)
  t302 = extract<23:16>(v5498)
  t303 = extract<15:8>(v5498)
  t304 = extract<63:56>(v5722)
  t305 = extract<55:48>(v5722)
  t306 = extract<47:40>(v5722)
  t307 = extract<39:32>(v5722)
  t308 = extract<31:24>(v5722)
  t309 = extract<23:16>(v5722)
  t310 = extract<15:8>(v5722)
  t311 = extract<63:56>(v5754)
  t312 = extract<55:48>(v5754)
  t313 = extract<47:40>(v5754)
  t314 = extract<39:32>(v5754)
  t315 = extract<31:24>(v5754)
  t316 = extract<23:16>(v5754)
  t317 = extract<15:8>(v5754)
  t318 = extract<63:56>(v6028)
  t319 = extract<55:48>(v6028)
  t320 = extract<47:40>(v6028)
  t321 = extract<39:32>(v6028)
  t322 = extract<31:24>(v6028)
  t323 = extract<23:16>(v6028)
  t324 = extract<15:8>(v6028)
  t325 = extract<63:56>(v6047)
  t326 = extract<55:48>(v6047)
  t327 = extract<47:40>(v6047)
  t328 = extract<39:32>(v6047)
  t329 = extract<31:24>(v6047)
  t330 = extract<23:16>(v6047)
  t331 = extract<15:8>(v6047)
  t332 = extract<63:56>(v6179)
  t333 = extract<55:48>(v6179)
  t334 = extract<47:40>(v6179)
  t335 = extract<39:32>(v6179)
  t336 = extract<31:24>(v6179)
  t337 = extract<23:16>(v6179)
  t338 = extract<15:8>(v6179)
  t339 = extract<63:56>(v6308)
  t340 = extract<55:48>(v6308)
  t341 = extract<47:40>(v6308)
  t342 = extract<39:32>(v6308)
  t343 = extract<31:24>(v6308)
  t344 = extract<23:16>(v6308)
  t345 = extract<15:8>(v6308)
  t346 = extract<7:0>(v6578)
  t347 = (0x2 * extract<7:0>(v6578))
  t348 = (0x3 * extract<7:0>(v6578))
  t349 = (0x4 * extract<7:0>(v6578))
  t350 = (0x5 * extract<7:0>(v6578))
  t351 = (0x6 * extract<7:0>(v6578))
  t352 = (0x7 * extract<7:0>(v6578))
  t353 = (0x8 * extract<7:0>(v6578))
  t354 = (0x9 * extract<7:0>(v6578))
  t355 = (0xa * extract<7:0>(v6578))
  t356 = (0xb * extract<7:0>(v6578))
  t357 = (0xc * extract<7:0>(v6578))
  t358 = (0xd * extract<7:0>(v6578))
  t359 = (0xe * extract<7:0>(v6578))
  t360 = (0xf * extract<7:0>(v6578))
  t361 = (0x10 * extract<7:0>(v6578))
  t362 = (0x11 * extract<7:0>(v6578))
  t363 = (0x12 * extract<7:0>(v6578))
  t364 = (0x13 * extract<7:0>(v6578))
  t365 = (0x14 * extract<7:0>(v6578))
  t366 = (0x15 * extract<7:0>(v6578))
  t367 = (0x16 * extract<7:0>(v6578))
  t368 = (0x17 * extract<7:0>(v6578))
  t369 = (0x18 * extract<7:0>(v6578))
  t370 = (0x19 * extract<7:0>(v6578))
  t371 = (0x1a * extract<7:0>(v6578))
  t372 = (0x1b * extract<7:0>(v6578))
  t373 = (0x1c * extract<7:0>(v6578))
  t374 = (0x1d * extract<7:0>(v6578))
  t375 = (0x1e * extract<7:0>(v6578))
  t376 = (0x1f * extract<7:0>(v6578))
  t377 = (0x20 * extract<7:0>(v6578))
  t378 = (0x21 * extract<7:0>(v6578))
  t379 = (0x22 * extract<7:0>(v6578))
  t380 = (0x23 * extract<7:0>(v6578))
  t381 = (0x24 * extract<7:0>(v6578))
  t382 = (0x25 * extract<7:0>(v6578))
  t383 = (0x26 * extract<7:0>(v6578))
  t384 = (0x27 * extract<7:0>(v6578))
  t385 = (0x28 * extract<7:0>(v6578))
  t386 = (0x29 * extract<7:0>(v6578))
  t387 = (0x2a * extract<7:0>(v6578))
  t388 = (0x2b * extract<7:0>(v6578))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429c60b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141adcf06: mov rbp, rsp
    rbp = v2770;

    // 0x141adcf10: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141adcf18: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141adcf43: mov rax, rcx
    rax = v2818;

    // 0x141adcf7a: seta bl
    rbx = t1;

    // 0x141adcf96: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x141adcfc3: mov rcx, r10
    rcx = v2940;

    // 0x141adcfd4: mov rax, rcx
    rax = v2990;

    // 0x141adcfda: mov rsi, rax
    rsi = v3001;

    // 0x141adcfdd: add r11, rdi
    r11 = v2980;

    // 0x141add002: add rax, rsi
    rax = v3006;

    // 0x141add02e: mov r9, rax
    r9 = v3044;

    // 0x141add035: mov r8, rax
    r8 = v3044;

    // 0x141add07a: mov r14, rax
    r14 = v3044;

    // 0x141add0e5: mov r12, rcx
    r12 = v3412;

    // 0x141add0f9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2794;

    // 0x141add10e: mov rdx, r10
    rdx = v2940;

    // 0x141add111: xor rdx, rax
    rdx = v3448;

    // 0x141add118: mov rcx, rdx
    rcx = v3459;

    // 0x141add11f: mov r9, rdx
    r9 = v3459;

    // 0x141add13a: mov rdi, r10
    rdi = v2940;

    // 0x141add13d: xor rdi, rdx
    rdi = v3499;

    // 0x141add144: mov rcx, rdi
    rcx = v3510;

    // 0x141add14b: mov rax, rdi
    rax = v3510;

    // 0x141add152: shr rax, cl
    rax = v3525;

    // 0x141add169: mov rdi, r10
    rdi = v2940;

    // 0x141add170: xor rdi, rdx
    rdi = v3557;

    // 0x141add177: mov rcx, rdi
    rcx = v3579;

    // 0x141add17e: mov r8, rdi
    r8 = v3579;

    // 0x141add1bc: xor r10, rdx
    r10 = v3653;

    // 0x141add1c3: mov rcx, r10
    rcx = v3662;

    // 0x141add1ca: mov r8, r10
    r8 = v3662;

    // 0x141add1fb: mov r13, rcx
    r13 = v3732;

    // 0x141add205: mov r10, qword ptr [rbp - 0x50]
    r10 = v2673;

    // 0x141add209: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x141add217: mov rdx, rcx
    rdx = v3754;

    // 0x141add21a: mov rbx, rcx
    rbx = v3754;

    // 0x141add21d: xor rdx, rax
    rdx = t2;

    // 0x141add220: imul rdx, rax
    rdx = t3;

    // 0x141add224: mov rcx, rdx
    rcx = v3769;

    // 0x141add227: shr rcx, 0x3c
    rcx = t4;

    // 0x141add22b: mov r8, rdx
    r8 = v3769;

    // 0x141add22e: shr r8, 0x20
    r8 = t5;

    // 0x141add232: shr r8, cl
    r8 = t6;

    // 0x141add23f: mov r14, rbx
    r14 = v3760;

    // 0x141add242: xor r14, rdi
    r14 = t7;

    // 0x141add245: imul r14, rdi
    r14 = t8;

    // 0x141add249: mov rcx, r14
    rcx = v3809;

    // 0x141add24c: shr rcx, 0x3c
    rcx = t9;

    // 0x141add250: mov r15, r14
    r15 = v3809;

    // 0x141add253: shr r15, 0x20
    r15 = t10;

    // 0x141add257: shr r15, cl
    r15 = t11;

    // 0x141add25a: xor r8, rdx
    r8 = t12;

    // 0x141add25d: imul r8, rax
    r8 = t13;

    // 0x141add261: xor r15, r14
    r15 = t14;

    // 0x141add264: imul r15, rdi
    r15 = t15;

    // 0x141add268: xor r15, r8
    r15 = t16;

    // 0x141add275: xor rdx, r15
    rdx = t17;

    // 0x141add282: mov r15, rbx
    r15 = v3760;

    // 0x141add289: mov rdi, rbx
    rdi = v3760;

    // 0x141add28c: xor rdi, rax
    rdi = t18;

    // 0x141add28f: imul rdi, rax
    rdi = t19;

    // 0x141add293: mov rcx, rdi
    rcx = v3900;

    // 0x141add296: shr rcx, 0x3c
    rcx = t20;

    // 0x141add29a: mov r14, rdi
    r14 = v3900;

    // 0x141add29d: shr r14, 0x20
    r14 = t21;

    // 0x141add2a1: shr r14, cl
    r14 = t22;

    // 0x141add2a4: xor r14, rdi
    r14 = t23;

    // 0x141add2a7: imul r14, rax
    r14 = t24;

    // 0x141add2ab: xor r14, r8
    r14 = t25;

    // 0x141add2bc: xor rcx, r14
    rcx = t26;

    // 0x141add2c1: mov bl, byte ptr [rbp - 0x18]
    rbx = t27;

    // 0x141add2c6: or rcx, rdx
    rcx = t28;

    // 0x141add2c9: sete dl
    rdx = t29;

    // 0x141add2d6: mov r14, r15
    r14 = v3878;

    // 0x141add2d9: xor r14, rdi
    r14 = t30;

    // 0x141add2dc: imul r14, rdi
    r14 = t31;

    // 0x141add2e0: mov rcx, r14
    rcx = v3998;

    // 0x141add2e3: shr rcx, 0x3c
    rcx = t32;

    // 0x141add2e7: mov r15, r14
    r15 = v3998;

    // 0x141add2ea: shr r15, 0x20
    r15 = t33;

    // 0x141add2ee: shr r15, cl
    r15 = t34;

    // 0x141add2f1: xor r15, r14
    r15 = t35;

    // 0x141add2f4: imul r15, rdi
    r15 = t36;

    // 0x141add2f8: and dl, bl
    rdx = t37;

    // 0x141add2fa: xor r15, r8
    r15 = t38;

    // 0x141add30f: sete dil
    rdi = t39;

    // 0x141add327: or rdi, rax
    rdi = v4090;

    // 0x141add33e: mov r14, qword ptr [rbp - 0x28]
    r14 = v2885;

    // 0x141add342: or rax, r14
    rax = v4141;

    // 0x141add345: or rax, r13
    rax = v4143;

    // 0x141add348: or rax, rdi
    rax = v4150;

    // 0x141add355: imul rcx, rax
    rcx = v4164;

    // 0x141add366: imul rdi, qword ptr [r10 + 0x30]
    rdi = v2050;

    // 0x141add372: mov rcx, qword ptr [r10]
    rcx = v2710;

    // 0x141add384: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v2390;

    // 0x141add38f: mov rcx, qword ptr [r10 + 0x120]
    rcx = v2057;

    // 0x141add39d: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x141add3ab: mov r15, qword ptr [r10 + 8]
    r15 = v2048;

    // 0x141add3ca: mov r12, rsi
    r12 = v3434;

    // 0x141add3cd: mov rcx, qword ptr [rbp - 8]
    rcx = v2818;

    // 0x141add3e1: mov rcx, r14
    rcx = v4141;

    // 0x141add3e9: imul rdx, rcx
    rdx = v4298;

    // 0x141add3f7: mov r13, qword ptr [rbp - 0x48]
    r13 = v2940;

    // 0x141add3fb: mov r10, r13
    r10 = v4323;

    // 0x141add3fe: xor r10, rdi
    r10 = v4321;

    // 0x141add405: mov rcx, r10
    rcx = v4334;

    // 0x141add40c: mov rsi, r10
    rsi = v4334;

    // 0x141add42e: mov r10, r13
    r10 = v4323;

    // 0x141add431: xor r10, rdi
    r10 = v4390;

    // 0x141add438: mov rcx, r10
    rcx = v4401;

    // 0x141add43f: mov rdx, r10
    rdx = v4401;

    // 0x141add446: shr rdx, cl
    rdx = v4416;

    // 0x141add45d: mov r14, r13
    r14 = v4323;

    // 0x141add460: xor r14, r11
    r14 = v4448;

    // 0x141add467: mov rcx, r14
    rcx = v4459;

    // 0x141add46e: mov rdi, r14
    rdi = v4459;

    // 0x141add499: mov r11, r13
    r11 = v4323;

    // 0x141add49c: xor r11, rsi
    r11 = v4516;

    // 0x141add4a3: mov rcx, r11
    rcx = v4527;

    // 0x141add4aa: mov r14, r11
    r14 = v4527;

    // 0x141add4e2: mov rdi, r12
    rdi = v4284;

    // 0x141add500: add r15, r8
    r15 = t40;

    // 0x141add51a: mov r14, r13
    r14 = v4323;

    // 0x141add51d: xor r14, r11
    r14 = v4670;

    // 0x141add524: mov rcx, r14
    rcx = v4681;

    // 0x141add52b: mov r15, r14
    r15 = v4681;

    // 0x141add556: mov r12, rcx
    r12 = v4742;

    // 0x141add567: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3760;

    // 0x141add56b: mov r11, rbx
    r11 = v4764;

    // 0x141add56e: xor r11, rsi
    r11 = t41;

    // 0x141add571: imul r11, rsi
    r11 = t42;

    // 0x141add575: mov rcx, r11
    rcx = v4775;

    // 0x141add578: shr rcx, 0x3c
    rcx = t43;

    // 0x141add57c: mov rdx, r11
    rdx = v4775;

    // 0x141add57f: shr rdx, 0x20
    rdx = t44;

    // 0x141add583: shr rdx, cl
    rdx = t45;

    // 0x141add586: xor rdx, r11
    rdx = t46;

    // 0x141add593: mov r15, rbx
    r15 = v4764;

    // 0x141add596: xor r15, r11
    r15 = t47;

    // 0x141add599: imul r15, r11
    r15 = t48;

    // 0x141add59d: mov rcx, r15
    rcx = v4822;

    // 0x141add5a0: shr rcx, 0x3c
    rcx = t49;

    // 0x141add5a4: mov r14, r15
    r14 = v4822;

    // 0x141add5a7: shr r14, 0x20
    r14 = t50;

    // 0x141add5ab: shr r14, cl
    r14 = t51;

    // 0x141add5ae: imul rdx, rsi
    rdx = t52;

    // 0x141add5b2: xor r14, r15
    r14 = t53;

    // 0x141add5b5: imul r14, r11
    r14 = t54;

    // 0x141add5b9: xor rdx, r14
    rdx = t55;

    // 0x141add5c6: mov r11, rbx
    r11 = v4764;

    // 0x141add5c9: xor r11, rsi
    r11 = t56;

    // 0x141add5cc: imul r11, rsi
    r11 = t57;

    // 0x141add5d0: mov rcx, r11
    rcx = v4884;

    // 0x141add5d3: shr rcx, 0x3c
    rcx = t58;

    // 0x141add5d7: mov r15, r11
    r15 = v4884;

    // 0x141add5da: shr r15, 0x20
    r15 = t59;

    // 0x141add5de: shr r15, cl
    r15 = t60;

    // 0x141add5eb: xor rcx, rdx
    rcx = t61;

    // 0x141add5ee: xor r15, r11
    r15 = t62;

    // 0x141add5f1: imul r15, rsi
    r15 = t63;

    // 0x141add5f5: xor r15, r14
    r15 = t64;

    // 0x141add602: xor rsi, r15
    rsi = t65;

    // 0x141add60c: mov r8, rdi
    r8 = v4594;

    // 0x141add623: sub rdi, r10
    rdi = v4977;

    // 0x141add626: imul rdi, r11
    rdi = v4979;

    // 0x141add62a: or rsi, rcx
    rsi = t66;

    // 0x141add62d: sete sil
    rsi = t67;

    // 0x141add63b: mov r15, rbx
    r15 = v4764;

    // 0x141add63e: xor r15, r11
    r15 = t68;

    // 0x141add641: imul r15, r11
    r15 = t69;

    // 0x141add645: mov rcx, r15
    rcx = v5011;

    // 0x141add648: shr rcx, 0x3c
    rcx = t70;

    // 0x141add64c: mov r12, r15
    r12 = v5011;

    // 0x141add64f: shr r12, 0x20
    r12 = t71;

    // 0x141add653: shr r12, cl
    r12 = t72;

    // 0x141add656: xor r12, r15
    r12 = t73;

    // 0x141add659: imul r12, r11
    r12 = t74;

    // 0x141add65d: and dl, sil
    rdx = t75;

    // 0x141add660: xor r12, r14
    r12 = t76;

    // 0x141add681: sete r15b
    r15 = t77;

    // 0x141add685: movzx eax, dl
    rax = t78;

    // 0x141add688: and r15d, eax
    r15 = t79;

    // 0x141add695: mov r12, rbx
    r12 = v4764;

    // 0x141add698: xor r12, rax
    r12 = t80;

    // 0x141add69b: imul r12, rax
    r12 = t81;

    // 0x141add69f: mov rcx, r12
    rcx = v5111;

    // 0x141add6a2: shr rcx, 0x3c
    rcx = t82;

    // 0x141add6a6: mov rsi, r12
    rsi = v5111;

    // 0x141add6a9: shr rsi, 0x20
    rsi = t83;

    // 0x141add6ad: shr rsi, cl
    rsi = t84;

    // 0x141add6b0: xor rsi, r12
    rsi = t85;

    // 0x141add6b3: imul rsi, rax
    rsi = t86;

    // 0x141add6b7: xor rsi, r14
    rsi = t87;

    // 0x141add6ba: add rdi, r10
    rdi = v4987;

    // 0x141add6bd: mov rcx, rsi
    rcx = v5151;

    // 0x141add6c0: sub rcx, rdi
    rcx = t88;

    // 0x141add6cd: add rdx, rcx
    rdx = t89;

    // 0x141add6d0: imul rdx, r15
    rdx = t90;

    // 0x141add6de: xor r13, r14
    r13 = v5190;

    // 0x141add6e5: mov rcx, r13
    rcx = v5199;

    // 0x141add6ec: mov r10, r13
    r10 = v5199;

    // 0x141add6f6: add rdx, rdi
    rdx = t91;

    // 0x141add70d: mov r13, r8
    r13 = v4955;

    // 0x141add71a: sub rdi, rdx
    rdi = t92;

    // 0x141add725: mov rcx, r10
    rcx = v5247;

    // 0x141add728: sub rcx, rdx
    rcx = t93;

    // 0x141add72b: sub rcx, rdi
    rcx = v5294;

    // 0x141add738: add r9, rcx
    r9 = t94;

    // 0x141add73b: mov r10, qword ptr [rbp - 0x88]
    r10 = v4616;

    // 0x141add742: mov rax, rbx
    rax = v4764;

    // 0x141add745: add r10, rbx
    r10 = t95;

    // 0x141add752: xor rax, r12
    rax = t96;

    // 0x141add755: imul rax, r12
    rax = t97;

    // 0x141add759: mov rcx, rax
    rcx = v5341;

    // 0x141add75c: shr rcx, 0x3c
    rcx = t98;

    // 0x141add760: mov rbx, rax
    rbx = v5341;

    // 0x141add763: shr rbx, 0x20
    rbx = t99;

    // 0x141add767: shr rbx, cl
    rbx = t100;

    // 0x141add76a: xor rbx, rax
    rbx = t101;

    // 0x141add76d: imul rbx, r12
    rbx = t102;

    // 0x141add771: xor rbx, qword ptr [rbp - 0x20]
    rbx = t103;

    // 0x141add775: mov r8, qword ptr [rbp - 0x90]
    r8 = v3732;

    // 0x141add784: add r12, rdx
    r12 = v5228;

    // 0x141add787: sub rbx, rdx
    rbx = t104;

    // 0x141add78a: sub rbx, rdi
    rbx = v5404;

    // 0x141add78d: sub rbx, r9
    rbx = v5412;

    // 0x141add79a: sub rax, r12
    rax = t105;

    // 0x141add7a2: sub rbx, rax
    rbx = v5420;

    // 0x141add7af: add rcx, rbx
    rcx = t106;

    // 0x141add7b2: add r12, qword ptr [rbp - 0x60]
    r12 = t107;

    // 0x141add7b6: add r12, rax
    r12 = v5460;

    // 0x141add7c8: add r12, rdi
    r12 = t108;

    // 0x141add7cb: add r12, rcx
    r12 = v5482;

    // 0x141add7ce: mov rbx, r12
    rbx = v5490;

    // 0x141add7d5: mov r12, qword ptr [rbp - 0x40]
    r12 = v2954;

    // 0x141add7d9: or r12, qword ptr [rbp - 0x98]
    r12 = v4123;

    // 0x141add7e0: sub rsi, qword ptr [rbp - 0x58]
    rsi = t109;

    // 0x141add7ee: add r9, rsi
    r9 = t110;

    // 0x141add7f1: mov rdx, r10
    rdx = v5324;

    // 0x141add7f4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4959;

    // 0x141add7f8: imul rdx, rcx
    rdx = v5538;

    // 0x141add815: add rsi, rax
    rsi = v5552;

    // 0x141add818: imul rsi, rcx
    rsi = v5554;

    // 0x141add820: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4635;

    // 0x141add824: sub rcx, rdx
    rcx = t111;

    // 0x141add827: or r12, r15
    r12 = v5093;

    // 0x141add82a: imul r9, r15
    r9 = t112;

    // 0x141add83c: imul rsi, r15
    rsi = t113;

    // 0x141add844: or r15, r14
    r15 = v5093;

    // 0x141add847: mov rdi, r8
    rdi = v5388;

    // 0x141add84a: or r15, r8
    r15 = v5631;

    // 0x141add84d: imul r15, rcx
    r15 = t114;

    // 0x141add851: mov rcx, rdx
    rcx = v5542;

    // 0x141add854: add rcx, qword ptr [rbp - 0x30]
    rcx = t115;

    // 0x141add862: mov r8, r13
    r8 = v5274;

    // 0x141add868: sub rdx, rcx
    rdx = t116;

    // 0x141add86b: sub rdx, r15
    rdx = t117;

    // 0x141add878: add rsi, rdx
    rsi = t118;

    // 0x141add87b: add rcx, r15
    rcx = t119;

    // 0x141add888: add rdx, rcx
    rdx = t120;

    // 0x141add88b: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4103;

    // 0x141add896: add rdx, rsi
    rdx = v5708;

    // 0x141add899: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2673;

    // 0x141add8a4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4180;

    // 0x141add8af: mov rbx, rcx
    rbx = v5730;

    // 0x141add8c0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4208;

    // 0x141add8d1: sub r11, rdx
    r11 = v5789;

    // 0x141add8d8: mov r13, rdi
    r13 = v5638;

    // 0x141add8db: add r11, rdx
    r11 = v5785;

    // 0x141add8de: add rcx, r11
    rcx = v5775;

    // 0x141add8e8: add r11, rcx
    r11 = v5819;

    // 0x141add8f9: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2940;

    // 0x141add901: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3412;

    // 0x141add90b: mov rdi, rdx
    rdi = v5868;

    // 0x141add90e: imul rdi, r12
    rdi = t121;

    // 0x141add915: add r11, rdi
    r11 = t122;

    // 0x141add918: sub rsi, rdi
    rsi = t123;

    // 0x141add91b: sub rdx, rdi
    rdx = t124;

    // 0x141add922: add r11, rsi
    r11 = v5890;

    // 0x141add925: sub rdx, rsi
    rdx = v5906;

    // 0x141add932: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4234;

    // 0x141add939: sub rsi, rcx
    rsi = t125;

    // 0x141add94d: sub rdi, rcx
    rdi = t126;

    // 0x141add950: sub rdi, rsi
    rdi = v5959;

    // 0x141add95d: add r15, rdi
    r15 = t127;

    // 0x141add964: add r15, rsi
    r15 = v5946;

    // 0x141add967: add rcx, r15
    rcx = v5936;

    // 0x141add971: or r10, r13
    r10 = v5809;

    // 0x141add978: add rdx, r11
    rdx = v5918;

    // 0x141add982: add r15, rcx
    r15 = v5997;

    // 0x141add9a3: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4247;

    // 0x141add9aa: imul rdi, r11
    rdi = t128;

    // 0x141add9ae: sub r11, rdx
    r11 = t129;

    // 0x141add9bb: add r11, r15
    r11 = t130;

    // 0x141add9be: imul r12, r11
    r12 = t131;

    // 0x141add9c2: sub rdi, r12
    rdi = t132;

    // 0x141add9c5: sub rdi, rdx
    rdi = t133;

    // 0x141add9c8: add rdi, r15
    rdi = t134;

    // 0x141add9cf: sub r11, rdi
    r11 = v6093;

    // 0x141add9d2: sub r11, r12
    r11 = t135;

    // 0x141add9d9: add r12, rdx
    r12 = t136;

    // 0x141add9dc: add r12, rdi
    r12 = v6153;

    // 0x141add9e9: add rdx, r12
    rdx = t137;

    // 0x141add9ec: add rdx, r11
    rdx = v6171;

    // 0x141add9f6: mov r11, qword ptr [rbp - 0x58]
    r11 = v4221;

    // 0x141add9fa: mov r15, qword ptr [rbp - 0x60]
    r15 = v4195;

    // 0x141adda02: add rdx, r9
    rdx = t138;

    // 0x141adda0f: sub rsi, rdx
    rsi = t139;

    // 0x141adda16: add r9, rsi
    r9 = v5594;

    // 0x141adda19: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5247;

    // 0x141adda1d: sub rcx, r9
    rcx = t140;

    // 0x141adda2a: add rdi, rcx
    rdi = t141;

    // 0x141adda31: add r9, rdi
    r9 = v6226;

    // 0x141adda3a: sub r10, r9
    r10 = t142;

    // 0x141adda3d: add rsi, rdx
    rsi = v6204;

    // 0x141adda40: add rsi, rdi
    rsi = v6276;

    // 0x141adda4d: add rdx, rsi
    rdx = t143;

    // 0x141adda50: mov r9, qword ptr [rbp - 0x68]
    r9 = v4090;

    // 0x141adda58: add rdx, r10
    rdx = v6294;

    // 0x141adda76: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5616;

    // 0x141adda7a: sub rax, rcx
    rax = t144;

    // 0x141adda87: add rdx, rax
    rdx = t145;

    // 0x141adda8e: sub rax, rdx
    rax = v6350;

    // 0x141adda9b: add rsi, rax
    rsi = t146;

    // 0x141addaa2: sub rax, rsi
    rax = v6372;

    // 0x141addaaf: add rdi, rax
    rdi = t147;

    // 0x141addac0: mov r10, qword ptr [rbp - 8]
    r10 = v4742;

    // 0x141addac8: sub rax, rdi
    rax = v6394;

    // 0x141addacb: add rax, r9
    rax = t148;

    // 0x141addad3: add r10, r11
    r10 = v6198;

    // 0x141addada: add r10, rcx
    r10 = t149;

    // 0x141addadd: add r10, rdx
    r10 = v6460;

    // 0x141addae0: add r10, rsi
    r10 = v6468;

    // 0x141addae3: add r10, rdi
    r10 = v6476;

    // 0x141addae6: add r10, rax
    r10 = v6484;

    // 0x141addaf3: add rax, r10
    rax = t150;

    // 0x141addaf6: add rax, qword ptr [rbp - 0x20]
    rax = t151;

    // 0x141addafa: mov r12, rbx
    r12 = v5767;

    // 0x141addb04: pop rbp
    rbp = v2057;

    // 0x1404582ac: mov rsp, r12
    rsp = v6518;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5722;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5754;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5839;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6028;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6047;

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
    rdx = v6179;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404582bc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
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
    *(uint8_t*)0x7fff001fee77 = t159;
    *(uint8_t*)0x7fff001fee76 = t160;
    *(uint8_t*)0x7fff001fee75 = t161;
    *(uint8_t*)0x7fff001fee74 = t162;
    *(uint8_t*)0x7fff001fee73 = t163;
    *(uint8_t*)0x7fff001fee72 = t164;
    *(uint8_t*)0x7fff001fee71 = t165;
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
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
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
    *(uint8_t*)0x7fff001feecf = t173;
    *(uint8_t*)0x7fff001feece = t174;
    *(uint8_t*)0x7fff001feecd = t175;
    *(uint8_t*)0x7fff001feecc = t176;
    *(uint8_t*)0x7fff001feecb = t177;
    *(uint8_t*)0x7fff001feeca = t178;
    *(uint8_t*)0x7fff001feec9 = t179;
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
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t194;
    *(uint8_t*)0x7fff001fef3e = t195;
    *(uint8_t*)0x7fff001fef3d = t196;
    *(uint8_t*)0x7fff001fef3c = t197;
    *(uint8_t*)0x7fff001fef3b = t198;
    *(uint8_t*)0x7fff001fef3a = t199;
    *(uint8_t*)0x7fff001fef39 = t200;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t201;
    *(uint8_t*)0x7fff001fef46 = t202;
    *(uint8_t*)0x7fff001fef45 = t203;
    *(uint8_t*)0x7fff001fef44 = t204;
    *(uint8_t*)0x7fff001fef43 = t205;
    *(uint8_t*)0x7fff001fef42 = t206;
    *(uint8_t*)0x7fff001fef41 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t222;
    *(uint8_t*)0x7fff001fef9e = t223;
    *(uint8_t*)0x7fff001fef9d = t224;
    *(uint8_t*)0x7fff001fef9c = t225;
    *(uint8_t*)0x7fff001fef9b = t226;
    *(uint8_t*)0x7fff001fef9a = t227;
    *(uint8_t*)0x7fff001fef99 = t228;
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
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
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

    // 0x1404892d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429c60c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429c60d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141adcf05: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141adcf20: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x31;
    *(uint8_t*)0x7fff001fedbe = 0x79;
    *(uint8_t*)0x7fff001fedbd = 0xb2;
    *(uint8_t*)0x7fff001fedbc = 0x12;
    *(uint8_t*)0x7fff001fedbb = 0x5;
    *(uint8_t*)0x7fff001fedba = 0xba;
    *(uint8_t*)0x7fff001fedb9 = 0x28;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x141adcf3b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2818;

    // 0x141adcf3f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x141adcf62: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc5bbbec986bfc6b7;

    // 0x141adcf69: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2885;

    // 0x141adcf77: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc5bbbec986bfc6b8;

    // 0x141adcf8c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xeeb116cfa4c0928;

    // 0x141adcf93: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x141adcfa8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xeeb116cfa4c0927;

    // 0x141adcfb3: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2954;

    // 0x141add045: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141add04c: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141add069: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x141add08d: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141add09b: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141add0a5: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141add0b1: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141add0e8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x45;
    *(uint8_t*)0x7fff001fed7e = 0x8b;
    *(uint8_t*)0x7fff001fed7d = 0x65;
    *(uint8_t*)0x7fff001fed7c = 0xc3;
    *(uint8_t*)0x7fff001fed7b = 0x4;
    *(uint8_t*)0x7fff001fed7a = 0x6e;
    *(uint8_t*)0x7fff001fed79 = 0xdf;
    *(uint64_t*)0x7fff001fed78 = v3412;

    // 0x141add0fd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa08760f024643704;

    // 0x141add16c: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2940;

    // 0x141add1eb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1354badf62ea117e;

    // 0x141add1fe: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3732;

    // 0x141add285: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t236;
    *(uint8_t*)0x7fff001fedb6 = t237;
    *(uint8_t*)0x7fff001fedb5 = t238;
    *(uint8_t*)0x7fff001fedb4 = t239;
    *(uint8_t*)0x7fff001fedb3 = t240;
    *(uint8_t*)0x7fff001fedb2 = t241;
    *(uint8_t*)0x7fff001fedb1 = t242;
    *(uint64_t*)0x7fff001fedb0 = v3760;

    // 0x141add2ae: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t243;
    *(uint8_t*)0x7fff001fee16 = t244;
    *(uint8_t*)0x7fff001fee15 = t245;
    *(uint8_t*)0x7fff001fee14 = t246;
    *(uint8_t*)0x7fff001fee13 = t247;
    *(uint8_t*)0x7fff001fee12 = t248;
    *(uint8_t*)0x7fff001fee11 = t249;
    *(uint64_t*)0x7fff001fee10 = v3845;

    // 0x141add307: cmp r15, rcx
    *(bytes<0>*)<sym> = t250;

    // 0x141add318: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4068;

    // 0x141add323: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4090;

    // 0x141add32a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4103;

    // 0x141add337: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4123;

    // 0x141add36b: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t251;
    *(uint8_t*)0x7fff001fed96 = t252;
    *(uint8_t*)0x7fff001fed95 = t253;
    *(uint8_t*)0x7fff001fed94 = t254;
    *(uint8_t*)0x7fff001fed93 = t255;
    *(uint8_t*)0x7fff001fed92 = t256;
    *(uint8_t*)0x7fff001fed91 = t257;
    *(uint64_t*)0x7fff001fed90 = v4180;

    // 0x141add375: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x35;
    *(uint8_t*)0x7fff001fedd6 = 0x87;
    *(uint8_t*)0x7fff001fedd5 = 0xe3;
    *(uint8_t*)0x7fff001fedd4 = 0xa5;
    *(uint8_t*)0x7fff001fedd3 = 0x70;
    *(uint8_t*)0x7fff001fedd2 = 0xaa;
    *(uint8_t*)0x7fff001fedd1 = 0xdd;
    *(uint64_t*)0x7fff001fedd0 = v4195;

    // 0x141add37d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v4208;

    // 0x141add38b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v4221;

    // 0x141add396: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t258;
    *(uint8_t*)0x7fff001fed76 = t259;
    *(uint8_t*)0x7fff001fed75 = t260;
    *(uint8_t*)0x7fff001fed74 = t261;
    *(uint8_t*)0x7fff001fed73 = t262;
    *(uint8_t*)0x7fff001fed72 = t263;
    *(uint8_t*)0x7fff001fed71 = t264;
    *(uint64_t*)0x7fff001fed70 = v4234;

    // 0x141add3a4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t265;
    *(uint8_t*)0x7fff001fed6e = t266;
    *(uint8_t*)0x7fff001fed6d = t267;
    *(uint8_t*)0x7fff001fed6c = t268;
    *(uint8_t*)0x7fff001fed6b = t269;
    *(uint8_t*)0x7fff001fed6a = t270;
    *(uint8_t*)0x7fff001fed69 = t271;
    *(uint64_t*)0x7fff001fed68 = v4247;

    // 0x141add3b9: mov qword ptr [rax + r11], r12
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v3419;

    // 0x141add4e8: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x9b;
    *(uint8_t*)0x7fff001fee06 = 0xb7;
    *(uint8_t*)0x7fff001fee05 = 0x33;
    *(uint8_t*)0x7fff001fee04 = 0xc1;
    *(uint8_t*)0x7fff001fee03 = 0x28;
    *(uint8_t*)0x7fff001fee02 = 0xe8;
    *(uint8_t*)0x7fff001fee01 = 0x96;
    *(uint64_t*)0x7fff001fee00 = v4596;

    // 0x141add4f9: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xb;
    *(uint8_t*)0x7fff001fedae = 0x2;
    *(uint8_t*)0x7fff001fedad = 0xe;
    *(uint8_t*)0x7fff001fedac = 0xf8;
    *(uint8_t*)0x7fff001fedab = 0x1f;
    *(uint8_t*)0x7fff001fedaa = 0xe6;
    *(uint8_t*)0x7fff001feda9 = 0x4b;
    *(uint64_t*)0x7fff001feda8 = v4616;

    // 0x141add503: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t272;
    *(uint8_t*)0x7fff001fee0e = t273;
    *(uint8_t*)0x7fff001fee0d = t274;
    *(uint8_t*)0x7fff001fee0c = t275;
    *(uint8_t*)0x7fff001fee0b = t276;
    *(uint8_t*)0x7fff001fee0a = t277;
    *(uint8_t*)0x7fff001fee09 = t278;
    *(uint64_t*)0x7fff001fee08 = v4635;

    // 0x141add549: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe5039c90523d17e1;

    // 0x141add559: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4742;

    // 0x141add615: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4959;

    // 0x141add670: cmp r12, rcx
    *(bytes<0>*)<sym> = t279;

    // 0x141add685: movzx eax, dl
    *(bytes<0>*)<sym> = t280;
    *(bytes<0>*)<sym> = t281;

    // 0x141add688: and r15d, eax
    *(bytes<0>*)<sym> = t282;

    // 0x141add703: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0xbd;
    *(uint8_t*)0x7fff001fedfe = 0x7;
    *(uint8_t*)0x7fff001fedfd = 0xe2;
    *(uint8_t*)0x7fff001fedfc = 0xf2;
    *(uint8_t*)0x7fff001fedfb = 0xd5;
    *(uint8_t*)0x7fff001fedfa = 0x8e;
    *(uint8_t*)0x7fff001fedf9 = 0xc6;
    *(uint64_t*)0x7fff001fedf8 = v5247;

    // 0x141add7d1: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t283;
    *(uint8_t*)0x7fff001fee16 = t284;
    *(uint8_t*)0x7fff001fee15 = t285;
    *(uint8_t*)0x7fff001fee14 = t286;
    *(uint8_t*)0x7fff001fee13 = t287;
    *(uint8_t*)0x7fff001fee12 = t288;
    *(uint8_t*)0x7fff001fee11 = t289;
    *(uint64_t*)0x7fff001fee10 = v5490;

    // 0x141add81c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x9;
    *(uint8_t*)0x7fff001fee26 = 0x37;
    *(uint8_t*)0x7fff001fee25 = 0x2b;
    *(uint8_t*)0x7fff001fee24 = 0xac;
    *(uint8_t*)0x7fff001fee23 = 0xb9;
    *(uint8_t*)0x7fff001fee22 = 0x78;
    *(uint8_t*)0x7fff001fee21 = 0x1c;
    *(uint64_t*)0x7fff001fee20 = v5562;

    // 0x141add840: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t290;
    *(uint8_t*)0x7fff001fedf6 = t291;
    *(uint8_t*)0x7fff001fedf5 = t292;
    *(uint8_t*)0x7fff001fedf4 = t293;
    *(uint8_t*)0x7fff001fedf3 = t294;
    *(uint8_t*)0x7fff001fedf2 = t295;
    *(uint8_t*)0x7fff001fedf1 = t296;
    *(uint64_t*)0x7fff001fedf0 = v5616;

    // 0x141add89d: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = t297;
    *(uint8_t*)0x7fff001fee46 = t298;
    *(uint8_t*)0x7fff001fee45 = t299;
    *(uint8_t*)0x7fff001fee44 = t300;
    *(uint8_t*)0x7fff001fee43 = t301;
    *(uint8_t*)0x7fff001fee42 = t302;
    *(uint8_t*)0x7fff001fee41 = t303;
    *(uint64_t*)0x7fff001fee40 = v5498;

    // 0x141add8a0: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
    *(uint64_t*)0x7fff001fee48 = v5722;

    // 0x141add8ab: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
    *(uint64_t*)0x7fff001fee70 = v5754;

    // 0x141add8eb: mov qword ptr [rbx + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v5839;

    // 0x141add97b: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t318;
    *(uint8_t*)0x7fff001fef36 = t319;
    *(uint8_t*)0x7fff001fef35 = t320;
    *(uint8_t*)0x7fff001fef34 = t321;
    *(uint8_t*)0x7fff001fef33 = t322;
    *(uint8_t*)0x7fff001fef32 = t323;
    *(uint8_t*)0x7fff001fef31 = t324;
    *(uint64_t*)0x7fff001fef30 = v6028;

    // 0x141add985: mov qword ptr [rbx + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
    *(uint64_t*)0x7fff001fef60 = v6047;

    // 0x141add9ef: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t332;
    *(uint8_t*)0x7fff001fefb6 = t333;
    *(uint8_t*)0x7fff001fefb5 = t334;
    *(uint8_t*)0x7fff001fefb4 = t335;
    *(uint8_t*)0x7fff001fefb3 = t336;
    *(uint8_t*)0x7fff001fefb2 = t337;
    *(uint8_t*)0x7fff001fefb1 = t338;
    *(uint64_t*)0x7fff001fefb0 = v6179;

    // 0x141adda5b: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t339;
    *(uint8_t*)0x7fff001fefde = t340;
    *(uint8_t*)0x7fff001fefdd = t341;
    *(uint8_t*)0x7fff001fefdc = t342;
    *(uint8_t*)0x7fff001fefdb = t343;
    *(uint8_t*)0x7fff001fefda = t344;
    *(uint8_t*)0x7fff001fefd9 = t345;
    *(uint64_t*)0x7fff001fefd8 = v6308;

    // 0x141adda6f: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x6c;
    *(uint8_t*)0x7fff001fefe6 = 0x5d;
    *(uint8_t*)0x7fff001fefe5 = 0x2b;
    *(uint8_t*)0x7fff001fefe4 = 0xe5;
    *(uint8_t*)0x7fff001fefe3 = 0x51;
    *(uint8_t*)0x7fff001fefe2 = 0x16;
    *(uint8_t*)0x7fff001fefe1 = 0xcf;
    *(uint64_t*)0x7fff001fefe0 = v6329;

    // 0x1404582af: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x1404582b4;

    // 0x1404582bc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x82;
    *(uint64_t*)0x7fff001feff8 = 0x1404582c0;

    // 0x458b65c3046edfb6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t346;
    *(uint8_t*)0x458b65c3046edfb6 = t346;

    // 0x458b65c3046edfb8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t347;
    *(uint8_t*)0x458b65c3046edfb6 = t347;

    // 0x458b65c3046edfba: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t348;
    *(uint8_t*)0x458b65c3046edfb6 = t348;

    // 0x458b65c3046edfbc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t349;
    *(uint8_t*)0x458b65c3046edfb6 = t349;

    // 0x458b65c3046edfbe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t350;
    *(uint8_t*)0x458b65c3046edfb6 = t350;

    // 0x458b65c3046edfc0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t351;
    *(uint8_t*)0x458b65c3046edfb6 = t351;

    // 0x458b65c3046edfc2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t352;
    *(uint8_t*)0x458b65c3046edfb6 = t352;

    // 0x458b65c3046edfc4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t353;
    *(uint8_t*)0x458b65c3046edfb6 = t353;

    // 0x458b65c3046edfc6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t354;
    *(uint8_t*)0x458b65c3046edfb6 = t354;

    // 0x458b65c3046edfc8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t355;
    *(uint8_t*)0x458b65c3046edfb6 = t355;

    // 0x458b65c3046edfca: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t356;
    *(uint8_t*)0x458b65c3046edfb6 = t356;

    // 0x458b65c3046edfcc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t357;
    *(uint8_t*)0x458b65c3046edfb6 = t357;

    // 0x458b65c3046edfce: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t358;
    *(uint8_t*)0x458b65c3046edfb6 = t358;

    // 0x458b65c3046edfd0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t359;
    *(uint8_t*)0x458b65c3046edfb6 = t359;

    // 0x458b65c3046edfd2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t360;
    *(uint8_t*)0x458b65c3046edfb6 = t360;

    // 0x458b65c3046edfd4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t361;
    *(uint8_t*)0x458b65c3046edfb6 = t361;

    // 0x458b65c3046edfd6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t362;
    *(uint8_t*)0x458b65c3046edfb6 = t362;

    // 0x458b65c3046edfd8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t363;
    *(uint8_t*)0x458b65c3046edfb6 = t363;

    // 0x458b65c3046edfda: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t364;
    *(uint8_t*)0x458b65c3046edfb6 = t364;

    // 0x458b65c3046edfdc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t365;
    *(uint8_t*)0x458b65c3046edfb6 = t365;

    // 0x458b65c3046edfde: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t366;
    *(uint8_t*)0x458b65c3046edfb6 = t366;

    // 0x458b65c3046edfe0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t367;
    *(uint8_t*)0x458b65c3046edfb6 = t367;

    // 0x458b65c3046edfe2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t368;
    *(uint8_t*)0x458b65c3046edfb6 = t368;

    // 0x458b65c3046edfe4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t369;
    *(uint8_t*)0x458b65c3046edfb6 = t369;

    // 0x458b65c3046edfe6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t370;
    *(uint8_t*)0x458b65c3046edfb6 = t370;

    // 0x458b65c3046edfe8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t371;
    *(uint8_t*)0x458b65c3046edfb6 = t371;

    // 0x458b65c3046edfea: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t372;
    *(uint8_t*)0x458b65c3046edfb6 = t372;

    // 0x458b65c3046edfec: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t373;
    *(uint8_t*)0x458b65c3046edfb6 = t373;

    // 0x458b65c3046edfee: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t374;
    *(uint8_t*)0x458b65c3046edfb6 = t374;

    // 0x458b65c3046edff0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t375;
    *(uint8_t*)0x458b65c3046edfb6 = t375;

    // 0x458b65c3046edff2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t376;
    *(uint8_t*)0x458b65c3046edfb6 = t376;

    // 0x458b65c3046edff4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t377;
    *(uint8_t*)0x458b65c3046edfb6 = t377;

    // 0x458b65c3046edff6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t378;
    *(uint8_t*)0x458b65c3046edfb6 = t378;

    // 0x458b65c3046edff8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t379;
    *(uint8_t*)0x458b65c3046edfb6 = t379;

    // 0x458b65c3046edffa: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t380;
    *(uint8_t*)0x458b65c3046edfb6 = t380;

    // 0x458b65c3046edffc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t381;
    *(uint8_t*)0x458b65c3046edfb6 = t381;

    // 0x458b65c3046edffe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t382;
    *(uint8_t*)0x458b65c3046edfb6 = t382;

    // 0x458b65c3046ee000: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t383;
    *(uint8_t*)0x458b65c3046edfb6 = t383;

    // 0x458b65c3046ee002: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t384;
    *(uint8_t*)0x458b65c3046edfb6 = t384;

    // 0x458b65c3046ee004: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t385;
    *(uint8_t*)0x458b65c3046edfb6 = t385;

    // 0x458b65c3046ee006: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t386;
    *(uint8_t*)0x458b65c3046edfb6 = t386;

    // 0x458b65c3046ee008: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t387;
    *(uint8_t*)0x458b65c3046edfb6 = t387;

    // 0x458b65c3046ee00a: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t388;
    *(uint8_t*)0x458b65c3046edfb6 = t388;
```

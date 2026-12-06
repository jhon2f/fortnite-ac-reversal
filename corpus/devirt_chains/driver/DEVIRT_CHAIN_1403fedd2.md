# Devirtualized pseudocode — chain driver_1403fedd2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fedd2` |
| seed | `0xc999363c611686ec` |
| insns_emulated | `4000` |
| expected_insns | `1015` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x16d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 7153 |
| stmts after lifting | 8105 |
| constant-only writes before fold | 7260 |
| constant-only writes after fold  | 7260 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 6611 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x16d8
```

## CSE common sub-expressions

```
    t1 = (v2864 - v2818)
    t2 = (v2885 - v2857)
    t3 = (v2941 + v2889)
    t4 = (v3017 - v3015)
    t5 = (v2857 + v3019)
    t6 = (v3262 + v3254)
    t7 = (v3264 + v3272)
    t8 = (v3370 - v3363)
    t9 = (v3380 + v3372)
   t10 = (v3363 + v3019)
   t11 = (v3398 + v3390)
   t12 = (v3400 + v3408)
   t13 = (v3678 - v3671)
   t14 = (v3688 + v3680)
   t15 = (v3671 + v3019)
   t16 = (v3706 + v3698)
   t17 = (v3708 + v3716)
   t18 = (v3760 - v3753)
   t19 = (v3772 + v3764)
   t20 = (v3753 + v3019)
   t21 = (v3790 + v3782)
   t22 = (v3792 + v3800)
   t23 = (v3846 - v3839)
   t24 = (v3856 + v3848)
   t25 = (v3839 + v3019)
   t26 = (v3874 + v3866)
   t27 = (v3876 + v3884)
   t28 = (v3930 + v3762)
   t29 = (v3963 + v3940)
   t30 = (v3967 + v3019)
   t31 = (v4015 - v4008)
   t32 = (v4036 + v4028)
   t33 = (v4008 + v3019)
   t34 = (v4054 + v4046)
   t35 = (v4056 + v4064)
   t36 = (v4110 - v4103)
   t37 = (v4120 + v4112)
   t38 = (v4151 + v4132)
   t39 = (v4155 + v3019)
   t40 = (0x30 + v3504)
   t41 = (v3504 >> 0x25)
   t42 = (v4222 & v4231)
   t43 = zext<?>(v4248)
   t44 = (v4249 << 0x25)
   t45 = (v4257 | v4233)
   t46 = (v4273 - v4264)
   t47 = (v4264 - v3625)
   t48 = (v4293 + v4283)
   t49 = (v4466 - v4468)
   t50 = (v4515 - v4508)
   t51 = (v4525 + v4517)
   t52 = (v4508 + v3019)
   t53 = (v4535 - v4543)
   t54 = (v4568 + v4560)
   t55 = (v4570 + v4589)
   t56 = (v4543 + v4601)
   t57 = (v4814 ^ v4812)
   t58 = (v4816 * v4812)
   t59 = (v4827 >> 0x3c)
   t60 = (v4836 >> 0x20)
   t61 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t62 = (v4854 ^ v4852)
   t63 = (v4856 * v4852)
   t64 = (v4867 >> 0x3c)
   t65 = (v4876 >> 0x20)
   t66 = (v4878 >> (zext<64>(extract<7:0>(v4869)) & 0x3f))
   t67 = (v4845 ^ v4823)
   t68 = (v4892 * v4812)
   t69 = (v4885 ^ v4863)
   t70 = (v4903 * v4852)
   t71 = (v4916 ^ v4914)
   t72 = (v4918 * v4914)
   t73 = (v4929 >> 0x3c)
   t74 = (v4938 >> 0x20)
   t75 = (v4940 >> (zext<64>(extract<7:0>(v4931)) & 0x3f))
   t76 = (v4947 ^ v4925)
   t77 = (v4954 * v4914)
   t78 = (v4961 ^ v4899)
   t79 = (v4974 ^ v4972)
   t80 = (v4976 * v4972)
   t81 = (v4987 >> 0x3c)
   t82 = (v4996 >> 0x20)
   t83 = (v4998 >> (zext<64>(extract<7:0>(v4989)) & 0x3f))
   t84 = (v5012 ^ v4965)
   t85 = (v5005 ^ v4983)
   t86 = (v5021 * v4972)
   t87 = (v5028 ^ v4899)
   t88 = (v5039 ^ v5032)
   t89 = (v4910 ^ v4899)
   t90 = (v5104 + v5086)
   t91 = (v5041 | v5014)
   t92 = concat(0x0, ((v5126 == 1) ? 0x1 : 0x0))
   t93 = (v5132 ^ v5130)
   t94 = (v5134 * v5130)
   t95 = (v5145 >> 0x3c)
   t96 = (v5154 >> 0x20)
   t97 = (v5156 >> (zext<64>(extract<7:0>(v5147)) & 0x3f))
   t98 = (v5163 ^ v5141)
   t99 = (v5170 * v5130)
  t100 = (v5177 ^ v4899)
  t101 = concat(0x0, ((v5196 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v5202)
  t103 = (v5106 * v5210)
  t104 = (v5591 - v5410)
  t105 = (v5601 + v5593)
  t106 = (v5908 - v5615)
  t107 = (v6019 - v5615)
  t108 = (v6026 - v5935)
  t109 = (v6082 + v6034)
  t110 = (v6109 + v5615)
  t111 = (v6130 - v6122)
  t112 = (v6197 - v5615)
  t113 = (v6199 - v6096)
  t114 = (v6231 + v6223)
  t115 = (v6669 - v5615)
  t116 = (v6676 - v5935)
  t117 = (v6716 + v6708)
  t118 = (v5615 + v3426)
  t119 = (v6726 + v6109)
  t120 = (v6758 + v6750)
  t121 = (v6793 - v6795)
  t122 = (v6795 + v6814)
  t123 = (v6847 - v6818)
  t124 = -(v6878)
  t125 = -(v6936)
  t126 = (v7038 + v7051)
  t127 = (v7053 & v7042)
  t128 = (v7051 >> 0x25)
  t129 = zext<?>(v7084)
  t130 = (v7085 << 0x25)
  t131 = (v7055 - v7100)
  t132 = (v7102 + v7093)
  t133 = (v7303 - v7317)
  t134 = (v7319 + v7310)
  t135 = -(v7410)
  t136 = (v7447 + v7445)
  t137 = (v7449 - v7457)
  t138 = (v7492 - v7490)
  t139 = (v7527 + v7445)
  t140 = (v7542 - v7534)
  t141 = (v7552 + v7544)
  t142 = (v7562 + v5086)
  t143 = (v7564 * v7572)
  t144 = (v7574 + v7578)
  t145 = (v7588 - v7580)
  t146 = (v7580 + v7598)
  t147 = (v7598 - v7534)
  t148 = (v7608 + v6151)
  t149 = (v7554 * v7572)
  t150 = (v7534 + v7624)
  t151 = (v7616 - v7624)
  t152 = (v7644 - v7628)
  t153 = (v7668 + v7660)
  t154 = (v7686 + v7678)
  t155 = (v7721 + v7590)
  t156 = (v7731 + v7600)
  t157 = (v7764 * v7572)
  t158 = (v7770 * v7572)
  t159 = (v7776 + v7772)
  t160 = (v7798 + v7790)
  t161 = (v7790 - v7808)
  t162 = (v7820 + v7812)
  t163 = (v7842 + v7834)
  t164 = (v7864 + v7856)
  t165 = (v7886 + v7878)
  t166 = (v7766 + v7578)
  t167 = (v7908 + v7808)
  t168 = (v7956 + v7948)
  t169 = (v7958 + v6772)
  t170 = extract<63:56>(v2048)
  t171 = extract<55:48>(v2048)
  t172 = extract<47:40>(v2048)
  t173 = extract<39:32>(v2048)
  t174 = extract<31:24>(v2048)
  t175 = extract<23:16>(v2048)
  t176 = extract<15:8>(v2048)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2054)
  t185 = extract<55:48>(v2054)
  t186 = extract<47:40>(v2054)
  t187 = extract<39:32>(v2054)
  t188 = extract<31:24>(v2054)
  t189 = extract<23:16>(v2054)
  t190 = extract<15:8>(v2054)
  t191 = extract<63:56>(v2058)
  t192 = extract<55:48>(v2058)
  t193 = extract<47:40>(v2058)
  t194 = extract<39:32>(v2058)
  t195 = extract<31:24>(v2058)
  t196 = extract<23:16>(v2058)
  t197 = extract<15:8>(v2058)
  t198 = extract<63:56>(v2056)
  t199 = extract<55:48>(v2056)
  t200 = extract<47:40>(v2056)
  t201 = extract<39:32>(v2056)
  t202 = extract<31:24>(v2056)
  t203 = extract<23:16>(v2056)
  t204 = extract<15:8>(v2056)
  t205 = extract<63:56>(v2051)
  t206 = extract<55:48>(v2051)
  t207 = extract<47:40>(v2051)
  t208 = extract<39:32>(v2051)
  t209 = extract<31:24>(v2051)
  t210 = extract<23:16>(v2051)
  t211 = extract<15:8>(v2051)
  t212 = extract<63:56>(v2053)
  t213 = extract<55:48>(v2053)
  t214 = extract<47:40>(v2053)
  t215 = extract<39:32>(v2053)
  t216 = extract<31:24>(v2053)
  t217 = extract<23:16>(v2053)
  t218 = extract<15:8>(v2053)
  t219 = extract<63:56>(v2055)
  t220 = extract<55:48>(v2055)
  t221 = extract<47:40>(v2055)
  t222 = extract<39:32>(v2055)
  t223 = extract<31:24>(v2055)
  t224 = extract<23:16>(v2055)
  t225 = extract<15:8>(v2055)
  t226 = extract<63:56>(v2057)
  t227 = extract<55:48>(v2057)
  t228 = extract<47:40>(v2057)
  t229 = extract<39:32>(v2057)
  t230 = extract<31:24>(v2057)
  t231 = extract<23:16>(v2057)
  t232 = extract<15:8>(v2057)
  t233 = extract<63:56>(v2403)
  t234 = extract<55:48>(v2403)
  t235 = extract<47:40>(v2403)
  t236 = extract<39:32>(v2403)
  t237 = extract<31:24>(v2403)
  t238 = extract<23:16>(v2403)
  t239 = extract<15:8>(v2403)
  t240 = extract<63:56>(v2059)
  t241 = extract<55:48>(v2059)
  t242 = extract<47:40>(v2059)
  t243 = extract<39:32>(v2059)
  t244 = extract<31:24>(v2059)
  t245 = extract<23:16>(v2059)
  t246 = extract<15:8>(v2059)
  t247 = extract<63:56>(v2049)
  t248 = extract<55:48>(v2049)
  t249 = extract<47:40>(v2049)
  t250 = extract<39:32>(v2049)
  t251 = extract<31:24>(v2049)
  t252 = extract<23:16>(v2049)
  t253 = extract<15:8>(v2049)
  t254 = extract<63:56>(v2818)
  t255 = extract<55:48>(v2818)
  t256 = extract<47:40>(v2818)
  t257 = extract<39:32>(v2818)
  t258 = extract<31:24>(v2818)
  t259 = extract<23:16>(v2818)
  t260 = extract<15:8>(v2818)
  t261 = extract<63:56>(v3439)
  t262 = extract<55:48>(v3439)
  t263 = extract<47:40>(v3439)
  t264 = extract<39:32>(v3439)
  t265 = extract<31:24>(v3439)
  t266 = extract<23:16>(v3439)
  t267 = extract<15:8>(v3439)
  t268 = extract<63:56>(v3452)
  t269 = extract<55:48>(v3452)
  t270 = extract<47:40>(v3452)
  t271 = extract<39:32>(v3452)
  t272 = extract<31:24>(v3452)
  t273 = extract<23:16>(v3452)
  t274 = extract<15:8>(v3452)
  t275 = extract<63:56>(v3491)
  t276 = extract<55:48>(v3491)
  t277 = extract<47:40>(v3491)
  t278 = extract<39:32>(v3491)
  t279 = extract<31:24>(v3491)
  t280 = extract<23:16>(v3491)
  t281 = extract<15:8>(v3491)
  t282 = extract<63:56>(v3547)
  t283 = extract<55:48>(v3547)
  t284 = extract<47:40>(v3547)
  t285 = extract<39:32>(v3547)
  t286 = extract<31:24>(v3547)
  t287 = extract<23:16>(v3547)
  t288 = extract<15:8>(v3547)
  t289 = extract<63:56>(v3560)
  t290 = extract<55:48>(v3560)
  t291 = extract<47:40>(v3560)
  t292 = extract<39:32>(v3560)
  t293 = extract<31:24>(v3560)
  t294 = extract<23:16>(v3560)
  t295 = extract<15:8>(v3560)
  t296 = extract<63:56>(v3573)
  t297 = extract<55:48>(v3573)
  t298 = extract<47:40>(v3573)
  t299 = extract<39:32>(v3573)
  t300 = extract<31:24>(v3573)
  t301 = extract<23:16>(v3573)
  t302 = extract<15:8>(v3573)
  t303 = extract<63:56>(v3586)
  t304 = extract<55:48>(v3586)
  t305 = extract<47:40>(v3586)
  t306 = extract<39:32>(v3586)
  t307 = extract<31:24>(v3586)
  t308 = extract<23:16>(v3586)
  t309 = extract<15:8>(v3586)
  t310 = extract<63:56>(v3599)
  t311 = extract<55:48>(v3599)
  t312 = extract<47:40>(v3599)
  t313 = extract<39:32>(v3599)
  t314 = extract<31:24>(v3599)
  t315 = extract<23:16>(v3599)
  t316 = extract<15:8>(v3599)
  t317 = extract<63:56>(v3762)
  t318 = extract<55:48>(v3762)
  t319 = extract<47:40>(v3762)
  t320 = extract<39:32>(v3762)
  t321 = extract<31:24>(v3762)
  t322 = extract<23:16>(v3762)
  t323 = extract<15:8>(v3762)
  t324 = (v4233 - 0x30)
  t325 = (extract<31:0>(v4224) + zext<?>(v4242))
  t326 = extract<63:56>(v5086)
  t327 = extract<55:48>(v5086)
  t328 = extract<47:40>(v5086)
  t329 = extract<39:32>(v5086)
  t330 = extract<31:24>(v5086)
  t331 = extract<23:16>(v5086)
  t332 = extract<15:8>(v5086)
  t333 = (v5181 - v5188)
  t334 = (extract<31:0>(v5200) & extract<31:0>(v5128))
  t335 = extract<63:56>(v5203)
  t336 = extract<55:48>(v5203)
  t337 = extract<47:40>(v5203)
  t338 = extract<39:32>(v5203)
  t339 = extract<31:24>(v5202)
  t340 = extract<23:16>(v5202)
  t341 = extract<15:8>(v5202)
  t342 = extract<63:56>(v5935)
  t343 = extract<55:48>(v5935)
  t344 = extract<47:40>(v5935)
  t345 = extract<39:32>(v5935)
  t346 = extract<31:24>(v5935)
  t347 = extract<23:16>(v5935)
  t348 = extract<15:8>(v5935)
  t349 = extract<63:56>(v6109)
  t350 = extract<55:48>(v6109)
  t351 = extract<47:40>(v6109)
  t352 = extract<39:32>(v6109)
  t353 = extract<31:24>(v6109)
  t354 = extract<23:16>(v6109)
  t355 = extract<15:8>(v6109)
  t356 = extract<63:56>(v6772)
  t357 = extract<55:48>(v6772)
  t358 = extract<47:40>(v6772)
  t359 = extract<39:32>(v6772)
  t360 = extract<31:24>(v6772)
  t361 = extract<23:16>(v6772)
  t362 = extract<15:8>(v6772)
  t363 = extract<63:56>(v6780)
  t364 = extract<55:48>(v6780)
  t365 = extract<47:40>(v6780)
  t366 = extract<39:32>(v6780)
  t367 = extract<31:24>(v6780)
  t368 = extract<23:16>(v6780)
  t369 = extract<15:8>(v6780)
  t370 = extract<63:56>(v6926)
  t371 = extract<55:48>(v6926)
  t372 = extract<47:40>(v6926)
  t373 = extract<39:32>(v6926)
  t374 = extract<31:24>(v6926)
  t375 = extract<23:16>(v6926)
  t376 = extract<15:8>(v6926)
  t377 = extract<63:56>(v7019)
  t378 = extract<55:48>(v7019)
  t379 = extract<47:40>(v7019)
  t380 = extract<39:32>(v7019)
  t381 = extract<31:24>(v7019)
  t382 = extract<23:16>(v7019)
  t383 = extract<15:8>(v7019)
  t384 = (v7055 - v7044)
  t385 = ((0xf3a4ae + extract<31:0>(v7062)) + zext<?>(v7078))
  t386 = extract<63:56>(v7122)
  t387 = extract<55:48>(v7122)
  t388 = extract<47:40>(v7122)
  t389 = extract<39:32>(v7122)
  t390 = extract<31:24>(v7122)
  t391 = extract<23:16>(v7122)
  t392 = extract<15:8>(v7122)
  t393 = extract<63:56>(v7339)
  t394 = extract<55:48>(v7339)
  t395 = extract<47:40>(v7339)
  t396 = extract<39:32>(v7339)
  t397 = extract<31:24>(v7339)
  t398 = extract<23:16>(v7339)
  t399 = extract<15:8>(v7339)
  t400 = extract<63:56>(v7426)
  t401 = extract<55:48>(v7426)
  t402 = extract<47:40>(v7426)
  t403 = extract<39:32>(v7426)
  t404 = extract<31:24>(v7426)
  t405 = extract<23:16>(v7426)
  t406 = extract<15:8>(v7426)
  t407 = extract<63:56>(v7471)
  t408 = extract<55:48>(v7471)
  t409 = extract<47:40>(v7471)
  t410 = extract<39:32>(v7471)
  t411 = extract<31:24>(v7471)
  t412 = extract<23:16>(v7471)
  t413 = extract<15:8>(v7471)
  t414 = extract<63:56>(v7506)
  t415 = extract<55:48>(v7506)
  t416 = extract<47:40>(v7506)
  t417 = extract<39:32>(v7506)
  t418 = extract<31:24>(v7506)
  t419 = extract<23:16>(v7506)
  t420 = extract<15:8>(v7506)
  t421 = extract<63:56>(v7702)
  t422 = extract<55:48>(v7702)
  t423 = extract<47:40>(v7702)
  t424 = extract<39:32>(v7702)
  t425 = extract<31:24>(v7702)
  t426 = extract<23:16>(v7702)
  t427 = extract<15:8>(v7702)
  t428 = extract<63:56>(v7745)
  t429 = extract<55:48>(v7745)
  t430 = extract<47:40>(v7745)
  t431 = extract<39:32>(v7745)
  t432 = extract<31:24>(v7745)
  t433 = extract<23:16>(v7745)
  t434 = extract<15:8>(v7745)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f0f77: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ac9827: mov rbp, rsp
    rbp = v2783;

    // 0x142ac9831: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x142ac983d: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142ac9845: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x142ac9886: sub r9, rdx
    r9 = t1;

    // 0x142ac9890: mov rdi, r9
    rdi = v2866;

    // 0x142ac9893: mov r15, r9
    r15 = v2866;

    // 0x142ac9896: sub rdi, rax
    rdi = t2;

    // 0x142ac98a7: mov r10, rcx
    r10 = v2897;

    // 0x142ac98aa: mov r11, rcx
    r11 = v2897;

    // 0x142ac98ad: xor r10, r9
    r10 = v2899;

    // 0x142ac98b4: mov rcx, r10
    rcx = v2912;

    // 0x142ac98bb: mov rsi, r10
    rsi = v2912;

    // 0x142ac98cf: add r8, rdi
    r8 = t3;

    // 0x142ac98e3: mov r9, r11
    r9 = v2903;

    // 0x142ac98e6: mov rbx, r11
    rbx = v2903;

    // 0x142ac98e9: xor r9, rdi
    r9 = v2962;

    // 0x142ac98f0: mov rcx, r9
    rcx = v2975;

    // 0x142ac98f7: mov r11, r9
    r11 = v2975;

    // 0x142ac990f: mov r10, rdx
    r10 = v2818;

    // 0x142ac9912: sub r10, rcx
    r10 = t4;

    // 0x142ac9918: mov rdx, r11
    rdx = v3011;

    // 0x142ac9936: mov r9, rbx
    r9 = v2966;

    // 0x142ac993d: xor r9, rsi
    r9 = v3049;

    // 0x142ac9944: mov rcx, r9
    rcx = v3071;

    // 0x142ac994b: mov r11, r9
    r11 = v3071;

    // 0x142ac9979: or rdi, rcx
    rdi = v3131;

    // 0x142ac998a: mov r9, rbx
    r9 = v2966;

    // 0x142ac998d: xor r9, rdi
    r9 = v3165;

    // 0x142ac9994: mov rcx, r9
    rcx = v3176;

    // 0x142ac999b: mov r11, r9
    r11 = v3176;

    // 0x142ac99cd: add rax, r10
    rax = t5;

    // 0x142ac99da: add rdx, rax
    rdx = t6;

    // 0x142ac99dd: imul r8, rcx
    r8 = v2943;

    // 0x142ac99e1: mov r11, rcx
    r11 = v3247;

    // 0x142ac99e4: add rdx, r8
    rdx = t7;

    // 0x142ac99eb: mov rsi, rdx
    rsi = v3286;

    // 0x142ac9a0e: mov r8, rcx
    r8 = v3321;

    // 0x142ac9a30: mov rcx, r15
    rcx = v2887;

    // 0x142ac9a33: sub rcx, rax
    rcx = t8;

    // 0x142ac9a40: add rdi, rcx
    rdi = t9;

    // 0x142ac9a43: add rax, r10
    rax = t10;

    // 0x142ac9a50: add rcx, rax
    rcx = t11;

    // 0x142ac9a53: imul rdi, r11
    rdi = v3382;

    // 0x142ac9a57: add rcx, rdi
    rcx = t12;

    // 0x142ac9a68: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142ac9a73: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142ac9a7f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142ac9a8b: mov rax, r12
    rax = v2673;

    // 0x142ac9a9e: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142ac9aa7: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x142ac9aaf: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142ac9abb: mov r12, qword ptr [r12 + 0xc0]
    r12 = v2390;

    // 0x142ac9adf: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x142ac9aed: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x142ac9afb: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x142ac9b09: mov rdx, qword ptr [rax + 0x158]
    rdx = v2059;

    // 0x142ac9b14: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x142ac9b22: mov rax, qword ptr [rax + 0x198]
    rax = v2729;

    // 0x142ac9b4f: mov rcx, r15
    rcx = v2887;

    // 0x142ac9b52: sub rcx, rax
    rcx = t13;

    // 0x142ac9b5f: add r9, rcx
    r9 = t14;

    // 0x142ac9b62: add rax, r10
    rax = t15;

    // 0x142ac9b6f: add rcx, rax
    rcx = t16;

    // 0x142ac9b72: imul r9, r11
    r9 = v3690;

    // 0x142ac9b76: add rcx, r9
    rcx = t17;

    // 0x142ac9b8f: mov rcx, r15
    rcx = v2887;

    // 0x142ac9b92: mov rbx, r15
    rbx = v2887;

    // 0x142ac9b95: sub rcx, rax
    rcx = t18;

    // 0x142ac9ba2: add r9, rcx
    r9 = t19;

    // 0x142ac9ba5: add rax, r10
    rax = t20;

    // 0x142ac9bb2: add rcx, rax
    rcx = t21;

    // 0x142ac9bb5: imul r9, r11
    r9 = v3774;

    // 0x142ac9bb9: add rcx, r9
    rcx = t22;

    // 0x142ac9bbc: mov rsi, r13
    rsi = v2853;

    // 0x142ac9bd5: mov rcx, r15
    rcx = v2887;

    // 0x142ac9bd8: sub rcx, rax
    rcx = t23;

    // 0x142ac9be5: add r9, rcx
    r9 = t24;

    // 0x142ac9be8: add rax, r10
    rax = t25;

    // 0x142ac9bf5: add rcx, rax
    rcx = t26;

    // 0x142ac9bf8: imul r9, r11
    r9 = v3858;

    // 0x142ac9bfc: add rcx, r9
    rcx = t27;

    // 0x142ac9c33: lea rax, [r15 + rbx]
    rax = t28;

    // 0x142ac9c37: mov rcx, r11
    rcx = v3276;

    // 0x142ac9c3a: imul rax, r11
    rax = v3959;

    // 0x142ac9c3e: add rax, rdi
    rax = t29;

    // 0x142ac9c41: add rax, r10
    rax = t30;

    // 0x142ac9c5a: mov r9, rbx
    r9 = v3762;

    // 0x142ac9c61: sub r9, rax
    r9 = t31;

    // 0x142ac9c6e: add r11, r9
    r11 = t32;

    // 0x142ac9c71: add rax, r10
    rax = t33;

    // 0x142ac9c7e: add r9, rax
    r9 = t34;

    // 0x142ac9c81: imul r11, rcx
    r11 = v4038;

    // 0x142ac9c85: mov rdi, rcx
    rdi = v3961;

    // 0x142ac9c88: add r9, r11
    r9 = t35;

    // 0x142ac9ca2: mov r9, rbx
    r9 = v3762;

    // 0x142ac9ca5: sub r9, rax
    r9 = t36;

    // 0x142ac9cb2: add r11, r9
    r11 = t37;

    // 0x142ac9cc9: imul r11, rdi
    r11 = v4122;

    // 0x142ac9ccd: add r11, rcx
    r11 = t38;

    // 0x142ac9cd0: add r11, r10
    r11 = t39;

    // 0x142ac9d04: lea rax, [r8 + 0x30]
    rax = t40;

    // 0x142ac9d08: shr r8, 0x25
    r8 = t41;

    // 0x142ac9d16: and rax, rcx
    rax = t42;

    // 0x142ac9d1d: adc r8d, 0
    r8 = t43;

    // 0x142ac9d21: shl r8, 0x25
    r8 = t44;

    // 0x142ac9d25: or r8, rax
    r8 = t45;

    // 0x142ac9d2f: mov r9, rax
    r9 = v4271;

    // 0x142ac9d32: sub r9, r8
    r9 = t46;

    // 0x142ac9d35: sub r8, rdx
    r8 = t47;

    // 0x142ac9d38: mov rcx, rdx
    rcx = v3625;

    // 0x142ac9d3b: imul r9, rdi
    r9 = v4275;

    // 0x142ac9d3f: add r9, r8
    r9 = t48;

    // 0x142ac9d4f: mov rdx, r12
    rdx = v3519;

    // 0x142ac9d59: mov r8, rax
    r8 = v4327;

    // 0x142ac9d7f: imul r13, rdi
    r13 = v4347;

    // 0x142ac9db3: imul r11, rdi
    r11 = v4412;

    // 0x142ac9dba: mov r12, rsi
    r12 = v3812;

    // 0x142ac9dc9: mov r13, qword ptr [rbp - 0x68]
    r13 = v3491;

    // 0x142ac9dcd: mov rax, r13
    rax = v4464;

    // 0x142ac9dd7: sub rax, rsi
    rax = t49;

    // 0x142ac9dec: mov r11, qword ptr [rbp - 0x38]
    r11 = v3286;

    // 0x142ac9e01: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3762;

    // 0x142ac9e05: sub rbx, rsi
    rbx = t50;

    // 0x142ac9e12: add r11, rbx
    r11 = t51;

    // 0x142ac9e15: add rsi, r10
    rsi = t52;

    // 0x142ac9e18: imul rax, rdx
    rax = v4470;

    // 0x142ac9e1c: mov r10, rdx
    r10 = v4495;

    // 0x142ac9e23: sub rsi, rax
    rsi = t53;

    // 0x142ac9e30: add rdx, rsi
    rdx = t54;

    // 0x142ac9e37: imul r11, rdi
    r11 = v4527;

    // 0x142ac9e3b: add rdx, r11
    rdx = t55;

    // 0x142ac9e63: add rax, rsi
    rax = t56;

    // 0x142ac9e85: mov r8, qword ptr [rbp - 0x28]
    r8 = v3506;

    // 0x142ac9ea3: imul rcx, r10
    rcx = v4703;

    // 0x142ac9eb4: imul r15, rdi
    r15 = v4677;

    // 0x142ac9ebb: mov rbx, r8
    rbx = v4754;

    // 0x142ac9ecf: sub rax, rdx
    rax = v4773;

    // 0x142ac9ed2: mov r10, rdx
    r10 = v4654;

    // 0x142ac9ef0: mov rsi, r13
    rsi = v4464;

    // 0x142ac9ef3: xor rsi, rdx
    rsi = t57;

    // 0x142ac9ef6: imul rsi, rdx
    rsi = t58;

    // 0x142ac9efa: mov rcx, rsi
    rcx = v4823;

    // 0x142ac9efd: shr rcx, 0x3c
    rcx = t59;

    // 0x142ac9f01: mov rax, rsi
    rax = v4823;

    // 0x142ac9f04: shr rax, 0x20
    rax = t60;

    // 0x142ac9f08: shr rax, cl
    rax = t61;

    // 0x142ac9f15: mov r8, r13
    r8 = v4464;

    // 0x142ac9f18: xor r8, rdi
    r8 = t62;

    // 0x142ac9f1b: imul r8, rdi
    r8 = t63;

    // 0x142ac9f1f: mov rcx, r8
    rcx = v4863;

    // 0x142ac9f22: shr rcx, 0x3c
    rcx = t64;

    // 0x142ac9f26: mov r9, r8
    r9 = v4863;

    // 0x142ac9f29: shr r9, 0x20
    r9 = t65;

    // 0x142ac9f2d: shr r9, cl
    r9 = t66;

    // 0x142ac9f30: xor rax, rsi
    rax = t67;

    // 0x142ac9f33: imul rax, rdx
    rax = t68;

    // 0x142ac9f37: xor r9, r8
    r9 = t69;

    // 0x142ac9f3a: imul r9, rdi
    r9 = t70;

    // 0x142ac9f48: mov rdi, r13
    rdi = v4464;

    // 0x142ac9f4b: xor rdi, rsi
    rdi = t71;

    // 0x142ac9f4e: imul rdi, rsi
    rdi = t72;

    // 0x142ac9f52: mov rcx, rdi
    rcx = v4925;

    // 0x142ac9f55: shr rcx, 0x3c
    rcx = t73;

    // 0x142ac9f59: mov rdx, rdi
    rdx = v4925;

    // 0x142ac9f5c: shr rdx, 0x20
    rdx = t74;

    // 0x142ac9f60: shr rdx, cl
    rdx = t75;

    // 0x142ac9f63: xor rdx, rdi
    rdx = t76;

    // 0x142ac9f66: imul rdx, rsi
    rdx = t77;

    // 0x142ac9f6a: xor rdx, rax
    rdx = t78;

    // 0x142ac9f77: mov rdi, r13
    rdi = v4464;

    // 0x142ac9f7a: xor rdi, rsi
    rdi = t79;

    // 0x142ac9f7d: imul rdi, rsi
    rdi = t80;

    // 0x142ac9f81: mov rcx, rdi
    rcx = v4983;

    // 0x142ac9f84: shr rcx, 0x3c
    rcx = t81;

    // 0x142ac9f88: mov r8, rdi
    r8 = v4983;

    // 0x142ac9f8b: shr r8, 0x20
    r8 = t82;

    // 0x142ac9f8f: shr r8, cl
    r8 = t83;

    // 0x142ac9f9c: xor rcx, rdx
    rcx = t84;

    // 0x142ac9f9f: xor r8, rdi
    r8 = t85;

    // 0x142ac9fa2: imul r8, rsi
    r8 = t86;

    // 0x142ac9fa6: xor r8, rax
    r8 = t87;

    // 0x142ac9fb3: xor rdi, r8
    rdi = t88;

    // 0x142ac9fc5: add r15, r10
    r15 = v4789;

    // 0x142ac9fcf: xor r9, rax
    r9 = t89;

    // 0x142ac9fe3: add rdx, r9
    rdx = t90;

    // 0x142ac9fe8: or rdi, rcx
    rdi = t91;

    // 0x142ac9feb: sete sil
    rsi = t92;

    // 0x142ac9ff9: mov r8, r13
    r8 = v4464;

    // 0x142ac9ffc: xor r8, rdi
    r8 = t93;

    // 0x142ac9fff: imul r8, rdi
    r8 = t94;

    // 0x142aca003: mov rcx, r8
    rcx = v5141;

    // 0x142aca006: shr rcx, 0x3c
    rcx = t95;

    // 0x142aca00a: mov r9, r8
    r9 = v5141;

    // 0x142aca00d: shr r9, 0x20
    r9 = t96;

    // 0x142aca011: shr r9, cl
    r9 = t97;

    // 0x142aca014: xor r9, r8
    r9 = t98;

    // 0x142aca017: imul r9, rdi
    r9 = t99;

    // 0x142aca01b: xor r9, rax
    r9 = t100;

    // 0x142aca030: sete al
    rax = t101;

    // 0x142aca033: and eax, esi
    rax = t102;

    // 0x142aca035: mov r11, rax
    r11 = v5203;

    // 0x142aca049: mov r10, qword ptr [rbp - 0x60]
    r10 = v3612;

    // 0x142aca04d: mov rax, r10
    rax = v5225;

    // 0x142aca057: mov rcx, rax
    rcx = v5236;

    // 0x142aca05e: mov rsi, rax
    rsi = v5236;

    // 0x142aca075: mov r9, r10
    r9 = v5225;

    // 0x142aca07f: mov rcx, r9
    rcx = v5283;

    // 0x142aca086: mov rax, r9
    rax = v5283;

    // 0x142aca0a8: mov r8, r10
    r8 = v5225;

    // 0x142aca0b2: mov rcx, r8
    rcx = v5345;

    // 0x142aca0b9: mov r9, r8
    r9 = v5345;

    // 0x142aca0e7: imul rdx, r11
    rdx = t103;

    // 0x142aca0fe: mov r8, r10
    r8 = v5225;

    // 0x142aca108: mov rcx, r8
    rcx = v5441;

    // 0x142aca10f: mov r9, r8
    r9 = v5441;

    // 0x142aca13a: mov r9, rcx
    r9 = v5502;

    // 0x142aca14e: mov rdi, r10
    rdi = v5225;

    // 0x142aca158: mov rcx, rdi
    rcx = v5533;

    // 0x142aca15f: mov r8, rdi
    r8 = v5533;

    // 0x142aca17a: mov rax, r8
    rax = v5573;

    // 0x142aca17d: sub rax, rdx
    rax = t104;

    // 0x142aca18a: add rsi, rax
    rsi = t105;

    // 0x142aca191: add rsi, rdx
    rsi = v5410;

    // 0x142aca19e: mov r11, qword ptr [rbp - 0x10]
    r11 = v3478;

    // 0x142aca1a2: mov rdi, r11
    rdi = v5625;

    // 0x142aca1ac: mov rcx, rdi
    rcx = v5636;

    // 0x142aca1b3: mov rdx, rdi
    rdx = v5636;

    // 0x142aca1c7: mov r9, r11
    r9 = v5625;

    // 0x142aca1d1: mov rcx, r9
    rcx = v5676;

    // 0x142aca1d8: mov r10, r9
    r10 = v5676;

    // 0x142aca20a: mov r8, r11
    r8 = v5625;

    // 0x142aca214: mov rcx, r8
    rcx = v5754;

    // 0x142aca21b: mov r9, r8
    r9 = v5754;

    // 0x142aca246: mov r9, r11
    r9 = v5625;

    // 0x142aca250: mov rcx, r9
    rcx = v5821;

    // 0x142aca257: mov r10, r9
    r10 = v5821;

    // 0x142aca27b: mov r8, qword ptr [rbp - 0x48]
    r8 = v4495;

    // 0x142aca282: mov r10, r14
    r10 = v2820;

    // 0x142aca299: sub r9, rsi
    r9 = t106;

    // 0x142aca2a3: imul r9, rcx
    r9 = v5910;

    // 0x142aca2a7: mov r14, r9
    r14 = v5931;

    // 0x142aca2b8: mov r9, rax
    r9 = v5948;

    // 0x142aca2c9: mov r8, r11
    r8 = v5625;

    // 0x142aca2d3: mov rcx, r8
    rcx = v5979;

    // 0x142aca2da: mov rax, r8
    rax = v5979;

    // 0x142aca2ee: sub rax, rsi
    rax = t107;

    // 0x142aca2f1: sub rax, r14
    rax = t108;

    // 0x142aca2fe: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2966;

    // 0x142aca302: xor rdi, rdx
    rdi = v6042;

    // 0x142aca309: mov rcx, rdi
    rcx = v6053;

    // 0x142aca310: mov r11, rdi
    r11 = v6053;

    // 0x142aca324: add rbx, rax
    rbx = t109;

    // 0x142aca32b: mov rcx, r14
    rcx = v5935;

    // 0x142aca335: lea rax, [r14 + rbx]
    rax = v5935;

    // 0x142aca33d: add rax, rsi
    rax = t110;

    // 0x142aca34a: sub r14, rax
    r14 = t111;

    // 0x142aca35c: mov rdi, r12
    rdi = v4450;

    // 0x142aca36f: mov rax, r11
    rax = v6151;

    // 0x142aca372: sub rax, rsi
    rax = t112;

    // 0x142aca375: sub rax, rcx
    rax = t113;

    // 0x142aca378: sub rax, rbx
    rax = v6207;

    // 0x142aca37b: sub rax, r14
    rax = v6215;

    // 0x142aca388: add r11, rax
    r11 = t114;

    // 0x142aca395: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2805;

    // 0x142aca399: mov r15, rdx
    r15 = v6243;

    // 0x142aca39c: xor r15, r8
    r15 = v6241;

    // 0x142aca3a3: mov rcx, r15
    rcx = v6254;

    // 0x142aca3aa: mov r10, r15
    r10 = v6254;

    // 0x142aca3b1: shr r10, cl
    r10 = v6269;

    // 0x142aca3be: mov rax, rdx
    rax = v6243;

    // 0x142aca3c1: mov r12, rdx
    r12 = v6243;

    // 0x142aca3c4: xor rax, r13
    rax = v6283;

    // 0x142aca3cb: mov rcx, rax
    rcx = v6296;

    // 0x142aca3d2: mov rdx, rax
    rdx = v6296;

    // 0x142aca3ea: mov rax, qword ptr [rbp - 0x40]
    rax = v4068;

    // 0x142aca424: mov r8, r12
    r8 = v6287;

    // 0x142aca427: mov r10, r12
    r10 = v6287;

    // 0x142aca42a: xor r10, rax
    r10 = v6415;

    // 0x142aca431: mov rcx, r10
    rcx = v6428;

    // 0x142aca438: mov r15, r10
    r15 = v6428;

    // 0x142aca470: mov r15, r12
    r15 = v6287;

    // 0x142aca473: xor r15, r9
    r15 = v6510;

    // 0x142aca47a: mov rcx, r15
    rcx = v6521;

    // 0x142aca481: mov r12, r15
    r12 = v6521;

    // 0x142aca48b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4723;

    // 0x142aca492: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5048;

    // 0x142aca499: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5067;

    // 0x142aca4d5: xor r8, rdi
    r8 = v6620;

    // 0x142aca4dc: mov rcx, r8
    rcx = v6629;

    // 0x142aca4e3: mov r13, r8
    r13 = v6629;

    // 0x142aca4f7: sub r13, rsi
    r13 = t115;

    // 0x142aca4fa: sub r13, qword ptr [rbp - 0xa8]
    r13 = t116;

    // 0x142aca501: sub r13, rbx
    r13 = v6684;

    // 0x142aca504: sub r13, r14
    r13 = v6692;

    // 0x142aca507: sub r13, r11
    r13 = v6700;

    // 0x142aca514: add rax, r13
    rax = t117;

    // 0x142aca517: add rsi, qword ptr [rbp - 0x88]
    rsi = t118;

    // 0x142aca51e: add rsi, qword ptr [rbp - 0x10]
    rsi = t119;

    // 0x142aca522: add rsi, r14
    rsi = v6734;

    // 0x142aca525: add rsi, r11
    rsi = v6742;

    // 0x142aca532: add rcx, rsi
    rcx = t120;

    // 0x142aca539: add rcx, rax
    rcx = v6760;

    // 0x142aca53c: mov r10, rcx
    r10 = v6772;

    // 0x142aca543: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3586;

    // 0x142aca547: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3439;

    // 0x142aca54e: sub rcx, rdx
    rcx = t121;

    // 0x142aca551: mov rax, qword ptr [rbp - 0x20]
    rax = v5948;

    // 0x142aca555: or rax, qword ptr [rbp - 0x28]
    rax = v5918;

    // 0x142aca559: imul rax, rcx
    rax = v6797;

    // 0x142aca55d: add rdx, rax
    rdx = t122;

    // 0x142aca560: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2820;

    // 0x142aca570: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4616;

    // 0x142aca577: sub rsi, rdx
    rsi = t123;

    // 0x142aca57a: mov rcx, rsi
    rcx = v6854;

    // 0x142aca57d: mov r8, qword ptr [rbp - 0x18]
    r8 = v6180;

    // 0x142aca585: add rdx, rcx
    rdx = v6818;

    // 0x142aca588: add rax, rcx
    rax = v6814;

    // 0x142aca58b: sub rsi, rcx
    rsi = v6854;

    // 0x142aca58e: neg rax
    rax = t124;

    // 0x142aca596: add rdx, rax
    rdx = v6870;

    // 0x142aca599: sub rsi, rax
    rsi = v6886;

    // 0x142aca5a0: add rsi, rdx
    rsi = v6906;

    // 0x142aca5a3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4654;

    // 0x142aca5a7: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3452;

    // 0x142aca5ae: sub rdi, rdx
    rdi = t125;

    // 0x142aca5b1: mov rax, qword ptr [rbp - 0x150]
    rax = v3225;

    // 0x142aca5b8: or rax, qword ptr [rbp - 0x158]
    rax = v3131;

    // 0x142aca5bf: mov r14, qword ptr [rbp - 0x118]
    r14 = v2673;

    // 0x142aca5e7: add rdi, rdx
    rdi = v6936;

    // 0x142aca5ee: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4603;

    // 0x142aca5f5: mov rsi, r11
    rsi = v7038;

    // 0x142aca605: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3560;

    // 0x142aca60c: lea rdi, [r11 + rdx]
    rdi = t126;

    // 0x142aca610: and rdi, r8
    rdi = t127;

    // 0x142aca613: shr rdx, 0x25
    rdx = t128;

    // 0x142aca61e: adc r11d, edx
    r11 = t129;

    // 0x142aca621: shl r11, 0x25
    r11 = t130;

    // 0x142aca625: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3491;

    // 0x142aca629: sub rdi, rdx
    rdi = t131;

    // 0x142aca62c: add rdi, r11
    rdi = t132;

    // 0x142aca633: add rdi, rdx
    rdi = v7100;

    // 0x142aca636: mov r11, qword ptr [rbp - 0x140]
    r11 = v3321;

    // 0x142aca63d: mov r8, qword ptr [rbp - 0x130]
    r8 = v3534;

    // 0x142aca644: sub r11, r8
    r11 = v7130;

    // 0x142aca647: mov r13, qword ptr [rbp - 0x148]
    r13 = v3342;

    // 0x142aca64e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3521;

    // 0x142aca655: sbb r13, rdx
    r13 = v7142;

    // 0x142aca662: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6169;

    // 0x142aca677: mov rdi, r13
    rdi = v7146;

    // 0x142aca67e: mov rcx, r11
    rcx = v7134;

    // 0x142aca685: add rcx, r8
    rcx = v7132;

    // 0x142aca699: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4616;

    // 0x142aca69d: mov rcx, rdx
    rcx = v7263;

    // 0x142aca6c2: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3547;

    // 0x142aca6c9: sub rdx, rsi
    rdx = t133;

    // 0x142aca6cc: add rdx, rcx
    rdx = t134;

    // 0x142aca6d3: add rdx, rsi
    rdx = v7317;

    // 0x142aca6ea: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2805;

    // 0x142aca6ee: sub rcx, rdi
    rcx = v7360;

    // 0x142aca702: add rsi, rdi
    rsi = v7367;

    // 0x142aca70c: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3573;

    // 0x142aca713: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4654;

    // 0x142aca717: sub rdx, rcx
    rdx = t135;

    // 0x142aca71e: add rdx, rcx
    rdx = v7410;

    // 0x142aca728: mov rcx, qword ptr [rbp - 0x178]
    rcx = v2818;

    // 0x142aca72f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4132;

    // 0x142aca736: add rdx, rcx
    rdx = t136;

    // 0x142aca739: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3586;

    // 0x142aca73d: sub rdx, rsi
    rdx = t137;

    // 0x142aca744: add rdx, rsi
    rdx = v7457;

    // 0x142aca74e: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3599;

    // 0x142aca755: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4629;

    // 0x142aca75c: sub rdx, rsi
    rdx = t138;

    // 0x142aca763: add rdx, rsi
    rdx = v7490;

    // 0x142aca77a: add rax, rcx
    rax = t139;

    // 0x142aca77d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3612;

    // 0x142aca781: sub rsi, rax
    rsi = t140;

    // 0x142aca78e: add rcx, rsi
    rcx = t141;

    // 0x142aca79b: add rsi, qword ptr [rbp - 0xf8]
    rsi = t142;

    // 0x142aca7a2: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5203;

    // 0x142aca7a9: imul rsi, rdx
    rsi = t143;

    // 0x142aca7ad: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3519;

    // 0x142aca7b1: add rsi, rbx
    rsi = t144;

    // 0x142aca7b4: mov r10, qword ptr [rbp - 0xd8]
    r10 = v5573;

    // 0x142aca7bb: sub r10, rsi
    r10 = t145;

    // 0x142aca7be: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3426;

    // 0x142aca7c5: add rsi, rdi
    rsi = t146;

    // 0x142aca7c8: sub rdi, rax
    rdi = t147;

    // 0x142aca7cb: add rdi, qword ptr [rbp - 0x50]
    rdi = t148;

    // 0x142aca7cf: imul rcx, rdx
    rcx = t149;

    // 0x142aca7d3: add rax, rcx
    rax = t150;

    // 0x142aca7d6: sub rdi, rcx
    rdi = t151;

    // 0x142aca7e3: sub rcx, rax
    rcx = t152;

    // 0x142aca7e6: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5502;

    // 0x142aca7f1: sub rdi, rcx
    rdi = v7636;

    // 0x142aca7fe: add r8, rdi
    r8 = t153;

    // 0x142aca801: add rcx, rax
    rcx = v7628;

    // 0x142aca80e: add rax, rcx
    rax = t154;

    // 0x142aca811: mov r11, qword ptr [rbp - 0x40]
    r11 = v6349;

    // 0x142aca819: add rax, r8
    rax = v7688;

    // 0x142aca82d: add rax, r10
    rax = t155;

    // 0x142aca83a: add rcx, rsi
    rcx = t156;

    // 0x142aca841: add rcx, rax
    rcx = v7733;

    // 0x142aca855: imul rax, rdx
    rax = t157;

    // 0x142aca863: imul rsi, rdx
    rsi = t158;

    // 0x142aca871: add rcx, rsi
    rcx = t159;

    // 0x142aca878: sub rsi, rcx
    rsi = v7772;

    // 0x142aca885: add rdi, rsi
    rdi = t160;

    // 0x142aca888: imul rdi, qword ptr [rbp - 0x28]
    rdi = v7800;

    // 0x142aca88d: sub rsi, rdi
    rsi = t161;

    // 0x142aca89a: add r8, rsi
    r8 = t162;

    // 0x142aca8a2: sub rsi, r8
    rsi = v7812;

    // 0x142aca8af: add r9, rsi
    r9 = t163;

    // 0x142aca8b7: sub rsi, r9
    rsi = v7834;

    // 0x142aca8c4: add r10, rsi
    r10 = t164;

    // 0x142aca8cb: sub rsi, r10
    rsi = v7856;

    // 0x142aca8d8: add r11, rsi
    r11 = t165;

    // 0x142aca8df: add rax, rbx
    rax = t166;

    // 0x142aca8e2: add rax, rcx
    rax = v7900;

    // 0x142aca8e5: add rax, rdi
    rax = t167;

    // 0x142aca8e8: add rax, r8
    rax = v7916;

    // 0x142aca8eb: add rax, r9
    rax = v7924;

    // 0x142aca8ee: add rax, r10
    rax = v7932;

    // 0x142aca8f1: add rax, r11
    rax = v7940;

    // 0x142aca8fe: add rcx, rax
    rcx = t168;

    // 0x142aca901: add rcx, qword ptr [rbp - 0x10]
    rcx = t169;

    // 0x142aca905: mov r12, r14
    r12 = v6955;

    // 0x142aca90f: pop rbp
    rbp = v2057;

    // 0x1403e1c6a: mov rsp, r12
    rsp = v7974;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6926;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7019;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7122;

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
    r9 = v7339;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7391;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7426;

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
    rdi = v7471;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7506;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e1c7a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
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
    *(uint8_t*)0x7fff001fee77 = t177;
    *(uint8_t*)0x7fff001fee76 = t178;
    *(uint8_t*)0x7fff001fee75 = t179;
    *(uint8_t*)0x7fff001fee74 = t180;
    *(uint8_t*)0x7fff001fee73 = t181;
    *(uint8_t*)0x7fff001fee72 = t182;
    *(uint8_t*)0x7fff001fee71 = t183;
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
    *(uint8_t*)0x7fff001fee97 = t184;
    *(uint8_t*)0x7fff001fee96 = t185;
    *(uint8_t*)0x7fff001fee95 = t186;
    *(uint8_t*)0x7fff001fee94 = t187;
    *(uint8_t*)0x7fff001fee93 = t188;
    *(uint8_t*)0x7fff001fee92 = t189;
    *(uint8_t*)0x7fff001fee91 = t190;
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
    *(uint8_t*)0x7fff001feecf = t191;
    *(uint8_t*)0x7fff001feece = t192;
    *(uint8_t*)0x7fff001feecd = t193;
    *(uint8_t*)0x7fff001feecc = t194;
    *(uint8_t*)0x7fff001feecb = t195;
    *(uint8_t*)0x7fff001feeca = t196;
    *(uint8_t*)0x7fff001feec9 = t197;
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
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t205;
    *(uint8_t*)0x7fff001fef2e = t206;
    *(uint8_t*)0x7fff001fef2d = t207;
    *(uint8_t*)0x7fff001fef2c = t208;
    *(uint8_t*)0x7fff001fef2b = t209;
    *(uint8_t*)0x7fff001fef2a = t210;
    *(uint8_t*)0x7fff001fef29 = t211;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t212;
    *(uint8_t*)0x7fff001fef3e = t213;
    *(uint8_t*)0x7fff001fef3d = t214;
    *(uint8_t*)0x7fff001fef3c = t215;
    *(uint8_t*)0x7fff001fef3b = t216;
    *(uint8_t*)0x7fff001fef3a = t217;
    *(uint8_t*)0x7fff001fef39 = t218;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t219;
    *(uint8_t*)0x7fff001fef46 = t220;
    *(uint8_t*)0x7fff001fef45 = t221;
    *(uint8_t*)0x7fff001fef44 = t222;
    *(uint8_t*)0x7fff001fef43 = t223;
    *(uint8_t*)0x7fff001fef42 = t224;
    *(uint8_t*)0x7fff001fef41 = t225;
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
    *(uint8_t*)0x7fff001fef67 = t226;
    *(uint8_t*)0x7fff001fef66 = t227;
    *(uint8_t*)0x7fff001fef65 = t228;
    *(uint8_t*)0x7fff001fef64 = t229;
    *(uint8_t*)0x7fff001fef63 = t230;
    *(uint8_t*)0x7fff001fef62 = t231;
    *(uint8_t*)0x7fff001fef61 = t232;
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
    *(uint8_t*)0x7fff001fef97 = t233;
    *(uint8_t*)0x7fff001fef96 = t234;
    *(uint8_t*)0x7fff001fef95 = t235;
    *(uint8_t*)0x7fff001fef94 = t236;
    *(uint8_t*)0x7fff001fef93 = t237;
    *(uint8_t*)0x7fff001fef92 = t238;
    *(uint8_t*)0x7fff001fef91 = t239;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t240;
    *(uint8_t*)0x7fff001fef9e = t241;
    *(uint8_t*)0x7fff001fef9d = t242;
    *(uint8_t*)0x7fff001fef9c = t243;
    *(uint8_t*)0x7fff001fef9b = t244;
    *(uint8_t*)0x7fff001fef9a = t245;
    *(uint8_t*)0x7fff001fef99 = t246;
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
    *(uint8_t*)0x7fff001fefb7 = t247;
    *(uint8_t*)0x7fff001fefb6 = t248;
    *(uint8_t*)0x7fff001fefb5 = t249;
    *(uint8_t*)0x7fff001fefb4 = t250;
    *(uint8_t*)0x7fff001fefb3 = t251;
    *(uint8_t*)0x7fff001fefb2 = t252;
    *(uint8_t*)0x7fff001fefb1 = t253;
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

    // 0x1403fede9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f0f88: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f0f96: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400f0fab: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142ac9826: push rbp
    *(uint8_t*)0x7fff001fee37 = t226;
    *(uint8_t*)0x7fff001fee36 = t227;
    *(uint8_t*)0x7fff001fee35 = t228;
    *(uint8_t*)0x7fff001fee34 = t229;
    *(uint8_t*)0x7fff001fee33 = t230;
    *(uint8_t*)0x7fff001fee32 = t231;
    *(uint8_t*)0x7fff001fee31 = t232;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ac9839: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x142ac9857: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdebf66649b794529;

    // 0x142ac985a: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142ac986b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdebf66649b79452a;

    // 0x142ac9889: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t254;
    *(uint8_t*)0x7fff001fecbe = t255;
    *(uint8_t*)0x7fff001fecbd = t256;
    *(uint8_t*)0x7fff001fecbc = t257;
    *(uint8_t*)0x7fff001fecbb = t258;
    *(uint8_t*)0x7fff001fecba = t259;
    *(uint8_t*)0x7fff001fecb9 = t260;
    *(uint64_t*)0x7fff001fecb8 = v2818;

    // 0x142ac9928: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142ac9939: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v2966;

    // 0x142ac995f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3034;

    // 0x142ac9970: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3131;

    // 0x142ac99bc: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3225;

    // 0x142ac99ee: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3286;

    // 0x142ac9a11: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x19;
    *(uint8_t*)0x7fff001fecf6 = 0xd3;
    *(uint8_t*)0x7fff001fecf5 = 0x7b;
    *(uint8_t*)0x7fff001fecf4 = 0x60;
    *(uint8_t*)0x7fff001fecf3 = 0xef;
    *(uint8_t*)0x7fff001fecf2 = 0x72;
    *(uint8_t*)0x7fff001fecf1 = 0xc6;
    *(uint64_t*)0x7fff001fecf0 = v3321;

    // 0x142ac9a1c: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3342;

    // 0x142ac9a6c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xc8;
    *(uint8_t*)0x7fff001fedae = 0xec;
    *(uint8_t*)0x7fff001fedad = 0x86;
    *(uint8_t*)0x7fff001fedac = 0x5c;
    *(uint8_t*)0x7fff001fedab = 0x4e;
    *(uint8_t*)0x7fff001fedaa = 0x16;
    *(uint8_t*)0x7fff001feda9 = 0xfa;
    *(uint64_t*)0x7fff001feda8 = v3426;

    // 0x142ac9a78: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t261;
    *(uint8_t*)0x7fff001fed2e = t262;
    *(uint8_t*)0x7fff001fed2d = t263;
    *(uint8_t*)0x7fff001fed2c = t264;
    *(uint8_t*)0x7fff001fed2b = t265;
    *(uint8_t*)0x7fff001fed2a = t266;
    *(uint8_t*)0x7fff001fed29 = t267;
    *(uint64_t*)0x7fff001fed28 = v3439;

    // 0x142ac9a84: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t268;
    *(uint8_t*)0x7fff001fed16 = t269;
    *(uint8_t*)0x7fff001fed15 = t270;
    *(uint8_t*)0x7fff001fed14 = t271;
    *(uint8_t*)0x7fff001fed13 = t272;
    *(uint8_t*)0x7fff001fed12 = t273;
    *(uint8_t*)0x7fff001fed11 = t274;
    *(uint64_t*)0x7fff001fed10 = v3452;

    // 0x142ac9a8e: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x142ac9a9a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3478;

    // 0x142ac9aa3: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t275;
    *(uint8_t*)0x7fff001fedce = t276;
    *(uint8_t*)0x7fff001fedcd = t277;
    *(uint8_t*)0x7fff001fedcc = t278;
    *(uint8_t*)0x7fff001fedcb = t279;
    *(uint8_t*)0x7fff001fedca = t280;
    *(uint8_t*)0x7fff001fedc9 = t281;
    *(uint64_t*)0x7fff001fedc8 = v3491;

    // 0x142ac9ab7: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3506;

    // 0x142ac9aca: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3521;

    // 0x142ac9ad8: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3534;

    // 0x142ac9ae6: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t282;
    *(uint8_t*)0x7fff001fecd6 = t283;
    *(uint8_t*)0x7fff001fecd5 = t284;
    *(uint8_t*)0x7fff001fecd4 = t285;
    *(uint8_t*)0x7fff001fecd3 = t286;
    *(uint8_t*)0x7fff001fecd2 = t287;
    *(uint8_t*)0x7fff001fecd1 = t288;
    *(uint64_t*)0x7fff001fecd0 = v3547;

    // 0x142ac9af4: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t289;
    *(uint8_t*)0x7fff001fed0e = t290;
    *(uint8_t*)0x7fff001fed0d = t291;
    *(uint8_t*)0x7fff001fed0c = t292;
    *(uint8_t*)0x7fff001fed0b = t293;
    *(uint8_t*)0x7fff001fed0a = t294;
    *(uint8_t*)0x7fff001fed09 = t295;
    *(uint64_t*)0x7fff001fed08 = v3560;

    // 0x142ac9b02: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t296;
    *(uint8_t*)0x7fff001fecce = t297;
    *(uint8_t*)0x7fff001feccd = t298;
    *(uint8_t*)0x7fff001feccc = t299;
    *(uint8_t*)0x7fff001feccb = t300;
    *(uint8_t*)0x7fff001fecca = t301;
    *(uint8_t*)0x7fff001fecc9 = t302;
    *(uint64_t*)0x7fff001fecc8 = v3573;

    // 0x142ac9b10: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t303;
    *(uint8_t*)0x7fff001fedbe = t304;
    *(uint8_t*)0x7fff001fedbd = t305;
    *(uint8_t*)0x7fff001fedbc = t306;
    *(uint8_t*)0x7fff001fedbb = t307;
    *(uint8_t*)0x7fff001fedba = t308;
    *(uint8_t*)0x7fff001fedb9 = t309;
    *(uint64_t*)0x7fff001fedb8 = v3586;

    // 0x142ac9b1b: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t310;
    *(uint8_t*)0x7fff001fecc6 = t311;
    *(uint8_t*)0x7fff001fecc5 = t312;
    *(uint8_t*)0x7fff001fecc4 = t313;
    *(uint8_t*)0x7fff001fecc3 = t314;
    *(uint8_t*)0x7fff001fecc2 = t315;
    *(uint8_t*)0x7fff001fecc1 = t316;
    *(uint64_t*)0x7fff001fecc0 = v3599;

    // 0x142ac9b29: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xa6;
    *(uint8_t*)0x7fff001fedd6 = 0x87;
    *(uint8_t*)0x7fff001fedd5 = 0x65;
    *(uint8_t*)0x7fff001fedd4 = 0x4e;
    *(uint8_t*)0x7fff001fedd3 = 0x28;
    *(uint8_t*)0x7fff001fedd2 = 0xbd;
    *(uint8_t*)0x7fff001fedd1 = 0x71;
    *(uint64_t*)0x7fff001fedd0 = v3612;

    // 0x142ac9c2f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3940;

    // 0x142ac9c5d: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t317;
    *(uint8_t*)0x7fff001fee06 = t318;
    *(uint8_t*)0x7fff001fee05 = t319;
    *(uint8_t*)0x7fff001fee04 = t320;
    *(uint8_t*)0x7fff001fee03 = t321;
    *(uint8_t*)0x7fff001fee02 = t322;
    *(uint8_t*)0x7fff001fee01 = t323;
    *(uint64_t*)0x7fff001fee00 = v3762;

    // 0x142ac9c8f: movdqu xmmword ptr [r9 + rdx], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x19d37b60ef72c6ac;

    // 0x142ac9cc2: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x21;
    *(uint8_t*)0x7fff001fed26 = 0xb4;
    *(uint8_t*)0x7fff001fed25 = 0x8a;
    *(uint8_t*)0x7fff001fed24 = 0x9e;
    *(uint8_t*)0x7fff001fed23 = 0xcf;
    *(uint8_t*)0x7fff001fed22 = 0x91;
    *(uint8_t*)0x7fff001fed21 = 0x39;
    *(uint64_t*)0x7fff001fed20 = v4132;

    // 0x142ac9cf1: mov qword ptr [r11 + rdx], r9
    *(uint8_t*)0x7fff001fed97 = 0x1e;
    *(uint8_t*)0x7fff001fed96 = 0x74;
    *(uint8_t*)0x7fff001fed95 = 0x95;
    *(uint8_t*)0x7fff001fed94 = 0xd9;
    *(uint64_t*)0x7fff001fed90 = v4182;

    // 0x142ac9d19: cmp rax, 0x30
    *(bytes<0>*)<sym> = t324;

    // 0x142ac9d1d: adc r8d, 0
    *(bytes<0>*)<sym> = t325;

    // 0x142ac9d52: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3519;

    // 0x142ac9de6: cmp r14, r11
    *(bytes<0>*)<sym> = 0x5cb820e4c1729a32;

    // 0x142ac9df0: mov dword ptr [r11 + rsi], ebx
    *(uint8_t*)0x7fff001fed93 = 0xd0;
    *(uint8_t*)0x7fff001fed92 = 0x6f;
    *(uint8_t*)0x7fff001fed91 = 0xc5;
    *(uint32_t*)0x7fff001fed90 = 0xd06fc5ab;

    // 0x142ac9e1f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4495;

    // 0x142ac9e33: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4068;

    // 0x142ac9e49: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x1e;
    *(uint8_t*)0x7fff001fed46 = 0x74;
    *(uint8_t*)0x7fff001fed45 = 0x95;
    *(uint8_t*)0x7fff001fed44 = 0xd9;
    *(uint8_t*)0x7fff001fed43 = 0xd0;
    *(uint8_t*)0x7fff001fed42 = 0x6f;
    *(uint8_t*)0x7fff001fed41 = 0xc5;
    *(uint64_t*)0x7fff001fed40 = v4603;

    // 0x142ac9e54: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x1e;
    *(uint8_t*)0x7fff001fedfe = 0x74;
    *(uint8_t*)0x7fff001fedfd = 0x95;
    *(uint8_t*)0x7fff001fedfc = 0xd9;
    *(uint8_t*)0x7fff001fedfb = 0xd0;
    *(uint8_t*)0x7fff001fedfa = 0x6f;
    *(uint8_t*)0x7fff001fedf9 = 0xc5;
    *(uint64_t*)0x7fff001fedf8 = v4616;

    // 0x142ac9e5c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x1e;
    *(uint8_t*)0x7fff001fed36 = 0x74;
    *(uint8_t*)0x7fff001fed35 = 0x95;
    *(uint8_t*)0x7fff001fed34 = 0xd9;
    *(uint8_t*)0x7fff001fed33 = 0xd0;
    *(uint8_t*)0x7fff001fed32 = 0x6f;
    *(uint8_t*)0x7fff001fed31 = 0xc5;
    *(uint64_t*)0x7fff001fed30 = v4629;

    // 0x142ac9eaa: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v4723;

    // 0x142ac9ed5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4654;

    // 0x142ac9fba: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5048;

    // 0x142ac9fc8: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5067;

    // 0x142ac9fd2: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t326;
    *(uint8_t*)0x7fff001fed3e = t327;
    *(uint8_t*)0x7fff001fed3d = t328;
    *(uint8_t*)0x7fff001fed3c = t329;
    *(uint8_t*)0x7fff001fed3b = t330;
    *(uint8_t*)0x7fff001fed3a = t331;
    *(uint8_t*)0x7fff001fed39 = t332;
    *(uint64_t*)0x7fff001fed38 = v5086;

    // 0x142aca028: cmp r9, rax
    *(bytes<0>*)<sym> = t333;

    // 0x142aca033: and eax, esi
    *(bytes<0>*)<sym> = t334;

    // 0x142aca038: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t335;
    *(uint8_t*)0x7fff001fed4e = t336;
    *(uint8_t*)0x7fff001fed4d = t337;
    *(uint8_t*)0x7fff001fed4c = t338;
    *(uint8_t*)0x7fff001fed4b = t339;
    *(uint8_t*)0x7fff001fed4a = t340;
    *(uint8_t*)0x7fff001fed49 = t341;
    *(uint64_t*)0x7fff001fed48 = v5203;

    // 0x142aca12d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2edf115683f1d036;

    // 0x142aca13d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5502;

    // 0x142aca173: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x85;
    *(uint8_t*)0x7fff001fed5e = 0xf8;
    *(uint8_t*)0x7fff001fed5d = 0xb1;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0xaf;
    *(uint8_t*)0x7fff001fed5a = 0x7;
    *(uint8_t*)0x7fff001fed59 = 0x22;
    *(uint64_t*)0x7fff001fed58 = v5573;

    // 0x142aca285: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0xdb;
    *(uint8_t*)0x7fff001fed86 = 0x66;
    *(uint8_t*)0x7fff001fed85 = 0xe0;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x95;
    *(uint8_t*)0x7fff001fed82 = 0xae;
    *(uint8_t*)0x7fff001fed81 = 0x21;
    *(uint64_t*)0x7fff001fed80 = v2820;

    // 0x142aca29f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5918;

    // 0x142aca2bb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5948;

    // 0x142aca32e: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t342;
    *(uint8_t*)0x7fff001fed8e = t343;
    *(uint8_t*)0x7fff001fed8d = t344;
    *(uint8_t*)0x7fff001fed8c = t345;
    *(uint8_t*)0x7fff001fed8b = t346;
    *(uint8_t*)0x7fff001fed8a = t347;
    *(uint8_t*)0x7fff001fed89 = t348;
    *(uint64_t*)0x7fff001fed88 = v5935;

    // 0x142aca339: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
    *(uint64_t*)0x7fff001fee20 = v6109;

    // 0x142aca358: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x94;
    *(uint8_t*)0x7fff001fede6 = 0xe6;
    *(uint8_t*)0x7fff001fede5 = 0x4;
    *(uint8_t*)0x7fff001fede4 = 0x5a;
    *(uint8_t*)0x7fff001fede3 = 0x81;
    *(uint8_t*)0x7fff001fede2 = 0x38;
    *(uint8_t*)0x7fff001fede1 = 0x70;
    *(uint64_t*)0x7fff001fede0 = v6151;

    // 0x142aca367: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6180;

    // 0x142aca3f0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6349;

    // 0x142aca3f4: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6169;

    // 0x142aca40f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x588e3cb3c7b15946;

    // 0x142aca416: mov dword ptr [rbp - 0x48], r13d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142aca45b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x61a7c97e536cb541;

    // 0x142aca463: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x142aca4a0: mov qword ptr [rdi + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6554;

    // 0x142aca4bb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfc1e62666ef51a79;

    // 0x142aca53f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
    *(uint64_t*)0x7fff001fee20 = v6772;

    // 0x142aca5c6: mov qword ptr [r14], r10
    *(uint8_t*)0x7fff001fee47 = t363;
    *(uint8_t*)0x7fff001fee46 = t364;
    *(uint8_t*)0x7fff001fee45 = t365;
    *(uint8_t*)0x7fff001fee44 = t366;
    *(uint8_t*)0x7fff001fee43 = t367;
    *(uint8_t*)0x7fff001fee42 = t368;
    *(uint8_t*)0x7fff001fee41 = t369;
    *(uint64_t*)0x7fff001fee40 = v6780;

    // 0x142aca5c9: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t370;
    *(uint8_t*)0x7fff001fee4e = t371;
    *(uint8_t*)0x7fff001fee4d = t372;
    *(uint8_t*)0x7fff001fee4c = t373;
    *(uint8_t*)0x7fff001fee4b = t374;
    *(uint8_t*)0x7fff001fee4a = t375;
    *(uint8_t*)0x7fff001fee49 = t376;
    *(uint64_t*)0x7fff001fee48 = v6926;

    // 0x142aca5ea: mov qword ptr [r14 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t377;
    *(uint8_t*)0x7fff001fee76 = t378;
    *(uint8_t*)0x7fff001fee75 = t379;
    *(uint8_t*)0x7fff001fee74 = t380;
    *(uint8_t*)0x7fff001fee73 = t381;
    *(uint8_t*)0x7fff001fee72 = t382;
    *(uint8_t*)0x7fff001fee71 = t383;
    *(uint64_t*)0x7fff001fee70 = v7019;

    // 0x142aca61b: cmp rdi, rsi
    *(bytes<0>*)<sym> = t384;

    // 0x142aca61e: adc r11d, edx
    *(bytes<0>*)<sym> = t385;

    // 0x142aca658: mov qword ptr [r14 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t386;
    *(uint8_t*)0x7fff001fee96 = t387;
    *(uint8_t*)0x7fff001fee95 = t388;
    *(uint8_t*)0x7fff001fee94 = t389;
    *(uint8_t*)0x7fff001fee93 = t390;
    *(uint8_t*)0x7fff001fee92 = t391;
    *(uint8_t*)0x7fff001fee91 = t392;
    *(uint64_t*)0x7fff001fee90 = v7122;

    // 0x142aca68b: mov qword ptr [r14 + 0xe0], rdi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7233;

    // 0x142aca692: mov qword ptr [r14 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7225;

    // 0x142aca6d6: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t393;
    *(uint8_t*)0x7fff001fef2e = t394;
    *(uint8_t*)0x7fff001fef2d = t395;
    *(uint8_t*)0x7fff001fef2c = t396;
    *(uint8_t*)0x7fff001fef2b = t397;
    *(uint8_t*)0x7fff001fef2a = t398;
    *(uint8_t*)0x7fff001fef29 = t399;
    *(uint64_t*)0x7fff001fef28 = v7339;

    // 0x142aca705: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7391;

    // 0x142aca721: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t400;
    *(uint8_t*)0x7fff001fef46 = t401;
    *(uint8_t*)0x7fff001fef45 = t402;
    *(uint8_t*)0x7fff001fef44 = t403;
    *(uint8_t*)0x7fff001fef43 = t404;
    *(uint8_t*)0x7fff001fef42 = t405;
    *(uint8_t*)0x7fff001fef41 = t406;
    *(uint64_t*)0x7fff001fef40 = v7426;

    // 0x142aca747: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t407;
    *(uint8_t*)0x7fff001fef9e = t408;
    *(uint8_t*)0x7fff001fef9d = t409;
    *(uint8_t*)0x7fff001fef9c = t410;
    *(uint8_t*)0x7fff001fef9b = t411;
    *(uint8_t*)0x7fff001fef9a = t412;
    *(uint8_t*)0x7fff001fef99 = t413;
    *(uint64_t*)0x7fff001fef98 = v7471;

    // 0x142aca766: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t414;
    *(uint8_t*)0x7fff001fefb6 = t415;
    *(uint8_t*)0x7fff001fefb5 = t416;
    *(uint8_t*)0x7fff001fefb4 = t417;
    *(uint8_t*)0x7fff001fefb3 = t418;
    *(uint8_t*)0x7fff001fefb2 = t419;
    *(uint8_t*)0x7fff001fefb1 = t420;
    *(uint64_t*)0x7fff001fefb0 = v7506;

    // 0x142aca81c: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t421;
    *(uint8_t*)0x7fff001fefde = t422;
    *(uint8_t*)0x7fff001fefdd = t423;
    *(uint8_t*)0x7fff001fefdc = t424;
    *(uint8_t*)0x7fff001fefdb = t425;
    *(uint8_t*)0x7fff001fefda = t426;
    *(uint8_t*)0x7fff001fefd9 = t427;
    *(uint64_t*)0x7fff001fefd8 = v7702;

    // 0x142aca844: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t428;
    *(uint8_t*)0x7fff001fefe6 = t429;
    *(uint8_t*)0x7fff001fefe5 = t430;
    *(uint8_t*)0x7fff001fefe4 = t431;
    *(uint8_t*)0x7fff001fefe3 = t432;
    *(uint8_t*)0x7fff001fefe2 = t433;
    *(uint8_t*)0x7fff001fefe1 = t434;
    *(uint64_t*)0x7fff001fefe0 = v7745;

    // 0x1403e1c6d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x1403e1c72;

    // 0x1403e1c7a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x1c;
    *(uint64_t*)0x7fff001feff8 = 0x1403e1c7e;

    // 0x16d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

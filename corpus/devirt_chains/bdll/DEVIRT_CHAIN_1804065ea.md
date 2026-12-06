# Devirtualized pseudocode — chain bdll_1804065ea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804065ea` |
| seed | `0xc39472251128035f` |
| insns_emulated | `900` |
| expected_insns | `808` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 800 |
| raw mem_writes | 1085 |
| stmts after lifting | 1885 |
| constant-only writes before fold | 1054 |
| constant-only writes after fold  | 1054 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 495 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2901 - v2897)
    t2 = (v2928 + v2058)
    t3 = (v3146 - v2973)
    t4 = (v3276 + v2943)
    t5 = (v3578 - v3042)
    t6 = (v3580 - v3596)
    t7 = (v3611 + v3603)
    t8 = (v3596 + v3042)
    t9 = (v3634 + v3642)
   t10 = (v3763 ^ v3759)
   t11 = (v3765 * v3759)
   t12 = (v3776 >> 0x3c)
   t13 = (v3785 >> 0x20)
   t14 = (v3787 >> (zext<64>(extract<7:0>(v3778)) & 0x3f))
   t15 = (v3794 ^ v3772)
   t16 = (v3810 ^ v3808)
   t17 = (v3812 * v3808)
   t18 = (v3823 >> 0x3c)
   t19 = (v3832 >> 0x20)
   t20 = (v3834 >> (zext<64>(extract<7:0>(v3825)) & 0x3f))
   t21 = (v3801 * v3759)
   t22 = (v3841 ^ v3819)
   t23 = (v3852 * v3808)
   t24 = (v3848 ^ v3859)
   t25 = (v3872 ^ v3870)
   t26 = (v3874 * v3870)
   t27 = (v3885 >> 0x3c)
   t28 = (v3894 >> 0x20)
   t29 = (v3896 >> (zext<64>(extract<7:0>(v3887)) & 0x3f))
   t30 = (v3910 + v3863)
   t31 = (v3903 ^ v3881)
   t32 = (v3920 * v3870)
   t33 = (v3927 ^ v3859)
   t34 = (v3938 ^ v3931)
   t35 = (v3949 ^ v3947)
   t36 = (v3962 * v3947)
   t37 = (v3973 >> 0x3c)
   t38 = (v3982 >> 0x20)
   t39 = (v3984 >> (zext<64>(extract<7:0>(v3975)) & 0x3f))
   t40 = (v3991 ^ v3969)
   t41 = (v3998 * v3947)
   t42 = (v4005 ^ v3859)
   t43 = (v4016 ^ v4009)
   t44 = (v4018 | v3940)
   t45 = concat(0x0, ((v4052 == 1) ? 0x1 : 0x0))
   t46 = (v4058 ^ v4056)
   t47 = (v4060 * v4056)
   t48 = (v4071 >> 0x3c)
   t49 = (v4080 >> 0x20)
   t50 = (v4082 >> (zext<64>(extract<7:0>(v4073)) & 0x3f))
   t51 = (v4089 ^ v4067)
   t52 = (v4096 * v4056)
   t53 = (v4103 ^ v3859)
   t54 = concat(0x0, ((v4122 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4128)
   t56 = (v3912 * v4129)
   t57 = (v4356 - v4332)
   t58 = (v4366 + v4332)
   t59 = (v4557 - v4549)
   t60 = (v4567 + v4559)
   t61 = (v4796 - v4621)
   t62 = (v4984 - v4621)
   t63 = (v4991 - v4819)
   t64 = (v5007 + v4999)
   t65 = (v5215 + v4621)
   t66 = (v5225 - v5217)
   t67 = (v5444 - v4621)
   t68 = (v5446 - v4819)
   t69 = (v5462 - v5248)
   t70 = (v5478 + v5470)
   t71 = (v5217 + v2792)
   t72 = (v5488 + v5248)
   t73 = (v5504 + v5496)
   t74 = (v5539 - v5541)
   t75 = (v5553 + v5541)
   t76 = (v5565 - v5557)
   t77 = (v5583 - v5557)
   t78 = (v5639 * v4129)
   t79 = (v5645 + v5641)
   t80 = (v5641 - v5655)
   t81 = (v5678 + v5670)
   t82 = (v5713 + v5705)
   t83 = (v5705 - v5725)
   t84 = (v5748 + v5740)
   t85 = (v5783 + v5775)
   t86 = (v5775 - v5795)
   t87 = (v5818 + v5810)
   t88 = (v5593 + v5869)
   t89 = (v5611 - v5869)
   t90 = (v5865 - v5869)
   t91 = (v5919 + v5903)
   t92 = (v6024 - v6006)
   t93 = (v6026 - v5970)
   t94 = (v6042 + v6034)
   t95 = (v6082 + v6016)
   t96 = (v6016 - v6094)
   t97 = (v6108 - v6094)
   t98 = (v6110 - v6104)
   t99 = (v6094 + v6132)
  t100 = -(v6132)
  t101 = (v6148 + v6166)
  t102 = (v6140 - v6166)
  t103 = (v6156 - v6166)
  t104 = (v6214 + v6198)
  t105 = (v6237 - v6249)
  t106 = (v6259 + v6251)
  t107 = (v6249 + v6269)
  t108 = (v6281 - v6273)
  t109 = -(v6273)
  t110 = (v6283 + v6301)
  t111 = (v6317 + v6301)
  t112 = (v6269 + v3278)
  t113 = (v6341 - v6359)
  t114 = (v6325 - v6359)
  t115 = (v6349 + v6359)
  t116 = (v6399 + v6407)
  t117 = (v6432 - v2988)
  t118 = (v6434 - v5979)
  t119 = (v6452 + v6450)
  t120 = (v6241 + v6462)
  t121 = (v6487 - v6489)
  t122 = (v6499 + v6489)
  t123 = (v6541 - v6503)
  t124 = (v6555 - v6503)
  t125 = (v6587 - v6575)
  t126 = (v6579 + v6575)
  t127 = (v6565 - v6575)
  t128 = (v6639 + v6623)
  t129 = (v6755 * v4129)
  t130 = (v6757 + v3242)
  t131 = (v6761 + v5655)
  t132 = (v6777 + v5725)
  t133 = (v6793 + v5795)
  t134 = (v6817 + v6809)
  t135 = (v6819 + v5518)
  t136 = (v6983 * v6981)
  t137 = (v6989 >> 0x20)
  t138 = (v6998 >> 0x3c)
  t139 = (v6991 >> (zext<64>(extract<7:0>(v7000)) & 0x3f))
  t140 = (v7007 ^ v6985)
  t141 = (v7014 * v6981)
  t142 = (v7021 ^ v6979)
  t143 = (v7032 * v7025)
  t144 = (v7038 ^ v7034)
  t145 = (v7025 * v7055)
  t146 = (v7061 ^ v7057)
  t147 = (v7080 * v6977)
  t148 = extract<127:64>((zext<?>(v7080) * zext<?>(v6977)))
  t149 = extract<63:0>(bvudiv(concat(v7083, v7082), zext<?>(v6869)))
  t150 = extract<63:0>(bvurem(concat(v7083, v7082), zext<?>(v6869)))
  t151 = extract<63:56>(v2059)
  t152 = extract<55:48>(v2059)
  t153 = extract<47:40>(v2059)
  t154 = extract<39:32>(v2059)
  t155 = extract<31:24>(v2059)
  t156 = extract<23:16>(v2059)
  t157 = extract<15:8>(v2059)
  t158 = extract<63:56>(v2050)
  t159 = extract<55:48>(v2050)
  t160 = extract<47:40>(v2050)
  t161 = extract<39:32>(v2050)
  t162 = extract<31:24>(v2050)
  t163 = extract<23:16>(v2050)
  t164 = extract<15:8>(v2050)
  t165 = extract<63:56>(v2056)
  t166 = extract<55:48>(v2056)
  t167 = extract<47:40>(v2056)
  t168 = extract<39:32>(v2056)
  t169 = extract<31:24>(v2056)
  t170 = extract<23:16>(v2056)
  t171 = extract<15:8>(v2056)
  t172 = extract<63:56>(v2048)
  t173 = extract<55:48>(v2048)
  t174 = extract<47:40>(v2048)
  t175 = extract<39:32>(v2048)
  t176 = extract<31:24>(v2048)
  t177 = extract<23:16>(v2048)
  t178 = extract<15:8>(v2048)
  t179 = extract<63:56>(v2049)
  t180 = extract<55:48>(v2049)
  t181 = extract<47:40>(v2049)
  t182 = extract<39:32>(v2049)
  t183 = extract<31:24>(v2049)
  t184 = extract<23:16>(v2049)
  t185 = extract<15:8>(v2049)
  t186 = extract<63:56>(v2055)
  t187 = extract<55:48>(v2055)
  t188 = extract<47:40>(v2055)
  t189 = extract<39:32>(v2055)
  t190 = extract<31:24>(v2055)
  t191 = extract<23:16>(v2055)
  t192 = extract<15:8>(v2055)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2051)
  t201 = extract<55:48>(v2051)
  t202 = extract<47:40>(v2051)
  t203 = extract<39:32>(v2051)
  t204 = extract<31:24>(v2051)
  t205 = extract<23:16>(v2051)
  t206 = extract<15:8>(v2051)
  t207 = extract<63:56>(v2247)
  t208 = extract<55:48>(v2247)
  t209 = extract<47:40>(v2247)
  t210 = extract<39:32>(v2247)
  t211 = extract<31:24>(v2247)
  t212 = extract<23:16>(v2247)
  t213 = extract<15:8>(v2247)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2057)
  t229 = extract<55:48>(v2057)
  t230 = extract<47:40>(v2057)
  t231 = extract<39:32>(v2057)
  t232 = extract<31:24>(v2057)
  t233 = extract<23:16>(v2057)
  t234 = extract<15:8>(v2057)
  t235 = extract<63:56>(v2805)
  t236 = extract<55:48>(v2805)
  t237 = extract<47:40>(v2805)
  t238 = extract<39:32>(v2805)
  t239 = extract<31:24>(v2805)
  t240 = extract<23:16>(v2805)
  t241 = extract<15:8>(v2805)
  t242 = extract<63:56>(v2818)
  t243 = extract<55:48>(v2818)
  t244 = extract<47:40>(v2818)
  t245 = extract<39:32>(v2818)
  t246 = extract<31:24>(v2818)
  t247 = extract<23:16>(v2818)
  t248 = extract<15:8>(v2818)
  t249 = extract<63:56>(v2833)
  t250 = extract<55:48>(v2833)
  t251 = extract<47:40>(v2833)
  t252 = extract<39:32>(v2833)
  t253 = extract<31:24>(v2833)
  t254 = extract<23:16>(v2833)
  t255 = extract<15:8>(v2833)
  t256 = extract<63:56>(v2897)
  t257 = extract<55:48>(v2897)
  t258 = extract<47:40>(v2897)
  t259 = extract<39:32>(v2897)
  t260 = extract<31:24>(v2897)
  t261 = extract<23:16>(v2897)
  t262 = extract<15:8>(v2897)
  t263 = extract<63:56>(v2935)
  t264 = extract<55:48>(v2935)
  t265 = extract<47:40>(v2935)
  t266 = extract<39:32>(v2935)
  t267 = extract<31:24>(v2935)
  t268 = extract<23:16>(v2935)
  t269 = extract<15:8>(v2935)
  t270 = extract<63:56>(v2960)
  t271 = extract<55:48>(v2960)
  t272 = extract<47:40>(v2960)
  t273 = extract<39:32>(v2960)
  t274 = extract<31:24>(v2960)
  t275 = extract<23:16>(v2960)
  t276 = extract<15:8>(v2960)
  t277 = extract<63:56>(v2975)
  t278 = extract<55:48>(v2975)
  t279 = extract<47:40>(v2975)
  t280 = extract<39:32>(v2975)
  t281 = extract<31:24>(v2975)
  t282 = extract<23:16>(v2975)
  t283 = extract<15:8>(v2975)
  t284 = extract<63:56>(v3001)
  t285 = extract<55:48>(v3001)
  t286 = extract<47:40>(v3001)
  t287 = extract<39:32>(v3001)
  t288 = extract<31:24>(v3001)
  t289 = extract<23:16>(v3001)
  t290 = extract<15:8>(v3001)
  t291 = extract<63:56>(v3027)
  t292 = extract<55:48>(v3027)
  t293 = extract<47:40>(v3027)
  t294 = extract<39:32>(v3027)
  t295 = extract<31:24>(v3027)
  t296 = extract<23:16>(v3027)
  t297 = extract<15:8>(v3027)
  t298 = extract<63:56>(v2973)
  t299 = extract<55:48>(v2973)
  t300 = extract<47:40>(v2973)
  t301 = extract<39:32>(v2973)
  t302 = extract<31:24>(v2973)
  t303 = extract<23:16>(v2973)
  t304 = extract<15:8>(v2973)
  t305 = extract<63:56>(v3278)
  t306 = extract<55:48>(v3278)
  t307 = extract<47:40>(v3278)
  t308 = extract<39:32>(v3278)
  t309 = extract<31:24>(v3278)
  t310 = extract<23:16>(v3278)
  t311 = extract<15:8>(v3278)
  t312 = extract<63:56>(v3621)
  t313 = extract<55:48>(v3621)
  t314 = extract<47:40>(v3621)
  t315 = extract<39:32>(v3621)
  t316 = extract<31:24>(v3621)
  t317 = extract<23:16>(v3621)
  t318 = extract<15:8>(v3621)
  t319 = extract<63:56>(v3761)
  t320 = extract<55:48>(v3761)
  t321 = extract<47:40>(v3761)
  t322 = extract<39:32>(v3761)
  t323 = extract<31:24>(v3761)
  t324 = extract<23:16>(v3761)
  t325 = extract<15:8>(v3761)
  t326 = (v4107 - v4114)
  t327 = (extract<31:0>(v4126) & extract<31:0>(v4054))
  t328 = extract<63:56>(v4129)
  t329 = extract<55:48>(v4129)
  t330 = extract<47:40>(v4129)
  t331 = extract<39:32>(v4129)
  t332 = extract<31:24>(v4128)
  t333 = extract<23:16>(v4128)
  t334 = extract<15:8>(v4128)
  t335 = extract<63:56>(v5518)
  t336 = extract<55:48>(v5518)
  t337 = extract<47:40>(v5518)
  t338 = extract<39:32>(v5518)
  t339 = extract<31:24>(v5518)
  t340 = extract<23:16>(v5518)
  t341 = extract<15:8>(v5518)
  t342 = extract<63:56>(v5655)
  t343 = extract<55:48>(v5655)
  t344 = extract<47:40>(v5655)
  t345 = extract<39:32>(v5655)
  t346 = extract<31:24>(v5655)
  t347 = extract<23:16>(v5655)
  t348 = extract<15:8>(v5655)
  t349 = extract<63:56>(v5725)
  t350 = extract<55:48>(v5725)
  t351 = extract<47:40>(v5725)
  t352 = extract<39:32>(v5725)
  t353 = extract<31:24>(v5725)
  t354 = extract<23:16>(v5725)
  t355 = extract<15:8>(v5725)
  t356 = extract<63:56>(v5795)
  t357 = extract<55:48>(v5795)
  t358 = extract<47:40>(v5795)
  t359 = extract<39:32>(v5795)
  t360 = extract<31:24>(v5795)
  t361 = extract<23:16>(v5795)
  t362 = extract<15:8>(v5795)
  t363 = extract<63:56>(v5526)
  t364 = extract<55:48>(v5526)
  t365 = extract<47:40>(v5526)
  t366 = extract<39:32>(v5526)
  t367 = extract<31:24>(v5526)
  t368 = extract<23:16>(v5526)
  t369 = extract<15:8>(v5526)
  t370 = extract<63:56>(v5923)
  t371 = extract<55:48>(v5923)
  t372 = extract<47:40>(v5923)
  t373 = extract<39:32>(v5923)
  t374 = extract<31:24>(v5923)
  t375 = extract<23:16>(v5923)
  t376 = extract<15:8>(v5923)
  t377 = extract<63:56>(v6218)
  t378 = extract<55:48>(v6218)
  t379 = extract<47:40>(v6218)
  t380 = extract<39:32>(v6218)
  t381 = extract<31:24>(v6218)
  t382 = extract<23:16>(v6218)
  t383 = extract<15:8>(v6218)
  t384 = extract<63:56>(v6411)
  t385 = extract<55:48>(v6411)
  t386 = extract<47:40>(v6411)
  t387 = extract<39:32>(v6411)
  t388 = extract<31:24>(v6411)
  t389 = extract<23:16>(v6411)
  t390 = extract<15:8>(v6411)
  t391 = extract<63:56>(v6466)
  t392 = extract<55:48>(v6466)
  t393 = extract<47:40>(v6466)
  t394 = extract<39:32>(v6466)
  t395 = extract<31:24>(v6466)
  t396 = extract<23:16>(v6466)
  t397 = extract<15:8>(v6466)
  t398 = extract<63:56>(v6643)
  t399 = extract<55:48>(v6643)
  t400 = extract<47:40>(v6643)
  t401 = extract<39:32>(v6643)
  t402 = extract<31:24>(v6643)
  t403 = extract<23:16>(v6643)
  t404 = extract<15:8>(v6643)
  t405 = extract<63:56>(v6086)
  t406 = extract<55:48>(v6086)
  t407 = extract<47:40>(v6086)
  t408 = extract<39:32>(v6086)
  t409 = extract<31:24>(v6086)
  t410 = extract<23:16>(v6086)
  t411 = extract<15:8>(v6086)
  t412 = extract<63:56>(v6905)
  t413 = extract<55:48>(v6905)
  t414 = extract<47:40>(v6905)
  t415 = extract<39:32>(v6905)
  t416 = extract<31:24>(v6905)
  t417 = extract<23:16>(v6905)
  t418 = extract<15:8>(v6905)
  t419 = extract<63:56>(v6863)
  t420 = extract<55:48>(v6863)
  t421 = extract<47:40>(v6863)
  t422 = extract<39:32>(v6863)
  t423 = extract<31:24>(v6863)
  t424 = extract<23:16>(v6863)
  t425 = extract<15:8>(v6863)
  t426 = extract<63:56>(v6897)
  t427 = extract<55:48>(v6897)
  t428 = extract<47:40>(v6897)
  t429 = extract<39:32>(v6897)
  t430 = extract<31:24>(v6897)
  t431 = extract<23:16>(v6897)
  t432 = extract<15:8>(v6897)
  t433 = (v6891 & v7040)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800f2671: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814fd52d: mov rbp, rsp
    rbp = v2770;

    // 0x1814fd537: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1814fd53f: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1814fd54b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1814fd554: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1814fd559: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1814fd565: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1814fd598: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1814fd5a7: mov rdx, rsi
    rdx = v2899;

    // 0x1814fd5aa: mov r10, rsi
    r10 = v2899;

    // 0x1814fd5ad: sub rdx, rcx
    rdx = t1;

    // 0x1814fd5b0: mov rsi, rcx
    rsi = v2897;

    // 0x1814fd5c7: add rcx, qword ptr [r12 + 0x120]
    rcx = t2;

    // 0x1814fd5cf: mov r11, rcx
    r11 = v2935;

    // 0x1814fd5d9: imul rdx, rax
    rdx = v2905;

    // 0x1814fd5dd: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1814fd5ec: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x1814fd5f4: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1814fd600: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1814fd60c: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1814fd627: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1814fd636: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x1814fd63e: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1814fd66a: or rdx, rdi
    rdx = v3050;

    // 0x1814fd68a: mov rsi, r10
    rsi = v2903;

    // 0x1814fd690: imul rsi, rax
    rsi = v3123;

    // 0x1814fd698: mov rdx, r10
    rdx = v2903;

    // 0x1814fd69b: mov r13, r10
    r13 = v2903;

    // 0x1814fd6a5: sub rdx, r9
    rdx = t3;

    // 0x1814fd6a8: imul rdx, rax
    rdx = v3161;

    // 0x1814fd6e8: mov r10, r8
    r10 = v2831;

    // 0x1814fd6eb: mov rsi, r13
    rsi = v3148;

    // 0x1814fd6fe: imul rdi, rax
    rdi = v3256;

    // 0x1814fd70f: add rsi, r11
    rsi = t4;

    // 0x1814fd751: imul rdx, rax
    rdx = v3338;

    // 0x1814fd788: imul r8, rdi
    r8 = v3396;

    // 0x1814fd78c: mov r11, rdi
    r11 = v3367;

    // 0x1814fd7d2: imul r9, rbx
    r9 = v3467;

    // 0x1814fd7e6: mov r8, r15
    r8 = v3040;

    // 0x1814fd806: imul r9, rax
    r9 = v3535;

    // 0x1814fd81b: mov rdx, r13
    rdx = v3148;

    // 0x1814fd81e: sub rdx, rcx
    rdx = t5;

    // 0x1814fd821: mov rsi, rax
    rsi = v2895;

    // 0x1814fd824: imul rsi, rdx
    rsi = v3580;

    // 0x1814fd835: sub rdx, r8
    rdx = t6;

    // 0x1814fd842: add r9, rdx
    r9 = t7;

    // 0x1814fd845: mov rdx, qword ptr [rsi + rcx]
    rdx = v3278;

    // 0x1814fd850: add r8, rcx
    r8 = t8;

    // 0x1814fd853: imul r9, rax
    r9 = v3613;

    // 0x1814fd857: add r8, r9
    r8 = t9;

    // 0x1814fd864: mov r8, qword ptr [rcx + r8]
    r8 = v3278;

    // 0x1814fd875: mov rdx, r10
    rdx = v3242;

    // 0x1814fd878: mov rdi, r13
    rdi = v3148;

    // 0x1814fd89b: mov r13, r14
    r13 = v2846;

    // 0x1814fd8a1: imul rsi, r11
    rsi = v3689;

    // 0x1814fd8bc: mov r14, rdx
    r14 = v3749;

    // 0x1814fd8c9: mov rdi, r8
    rdi = v3656;

    // 0x1814fd8cc: mov rsi, r8
    rsi = v3656;

    // 0x1814fd8cf: xor rsi, rdx
    rsi = t10;

    // 0x1814fd8d2: imul rsi, rdx
    rsi = t11;

    // 0x1814fd8d6: mov rcx, rsi
    rcx = v3772;

    // 0x1814fd8d9: shr rcx, 0x3c
    rcx = t12;

    // 0x1814fd8dd: mov r8, rsi
    r8 = v3772;

    // 0x1814fd8e0: shr r8, 0x20
    r8 = t13;

    // 0x1814fd8e4: shr r8, cl
    r8 = t14;

    // 0x1814fd8e7: xor r8, rsi
    r8 = t15;

    // 0x1814fd8f4: mov r10, rdi
    r10 = v3761;

    // 0x1814fd8f7: xor r10, r9
    r10 = t16;

    // 0x1814fd8fa: imul r10, r9
    r10 = t17;

    // 0x1814fd8fe: mov rcx, r10
    rcx = v3819;

    // 0x1814fd901: shr rcx, 0x3c
    rcx = t18;

    // 0x1814fd905: mov rsi, r10
    rsi = v3819;

    // 0x1814fd908: shr rsi, 0x20
    rsi = t19;

    // 0x1814fd90c: shr rsi, cl
    rsi = t20;

    // 0x1814fd90f: imul r8, rdx
    r8 = t21;

    // 0x1814fd913: xor rsi, r10
    rsi = t22;

    // 0x1814fd916: imul rsi, r9
    rsi = t23;

    // 0x1814fd91a: xor r8, rsi
    r8 = t24;

    // 0x1814fd927: mov r10, rdi
    r10 = v3761;

    // 0x1814fd92a: xor r10, r9
    r10 = t25;

    // 0x1814fd92d: imul r10, r9
    r10 = t26;

    // 0x1814fd931: mov rcx, r10
    rcx = v3881;

    // 0x1814fd934: shr rcx, 0x3c
    rcx = t27;

    // 0x1814fd938: mov r11, r10
    r11 = v3881;

    // 0x1814fd93b: shr r11, 0x20
    r11 = t28;

    // 0x1814fd93f: shr r11, cl
    r11 = t29;

    // 0x1814fd94c: add rdx, r8
    rdx = t30;

    // 0x1814fd94f: xor r11, r10
    r11 = t31;

    // 0x1814fd952: imul r11, r9
    r11 = t32;

    // 0x1814fd956: xor r11, rsi
    r11 = t33;

    // 0x1814fd963: xor r9, r11
    r9 = t34;

    // 0x1814fd970: mov r10, rdi
    r10 = v3761;

    // 0x1814fd977: xor r10, r8
    r10 = t35;

    // 0x1814fd97a: imul r10, r8
    r10 = t36;

    // 0x1814fd97e: mov rcx, r10
    rcx = v3969;

    // 0x1814fd981: shr rcx, 0x3c
    rcx = t37;

    // 0x1814fd985: mov r11, r10
    r11 = v3969;

    // 0x1814fd988: shr r11, 0x20
    r11 = t38;

    // 0x1814fd98c: shr r11, cl
    r11 = t39;

    // 0x1814fd98f: xor r11, r10
    r11 = t40;

    // 0x1814fd992: imul r11, r8
    r11 = t41;

    // 0x1814fd996: xor r11, rsi
    r11 = t42;

    // 0x1814fd9a3: xor rcx, r11
    rcx = t43;

    // 0x1814fd9a6: imul r14, rbx
    r14 = v3757;

    // 0x1814fd9b1: or rcx, r9
    rcx = t44;

    // 0x1814fd9b4: sete r8b
    r8 = t45;

    // 0x1814fd9c2: mov r10, rdi
    r10 = v3761;

    // 0x1814fd9c5: xor r10, r9
    r10 = t46;

    // 0x1814fd9c8: imul r10, r9
    r10 = t47;

    // 0x1814fd9cc: mov rcx, r10
    rcx = v4067;

    // 0x1814fd9cf: shr rcx, 0x3c
    rcx = t48;

    // 0x1814fd9d3: mov r11, r10
    r11 = v4067;

    // 0x1814fd9d6: shr r11, 0x20
    r11 = t49;

    // 0x1814fd9da: shr r11, cl
    r11 = t50;

    // 0x1814fd9dd: xor r11, r10
    r11 = t51;

    // 0x1814fd9e0: imul r11, r9
    r11 = t52;

    // 0x1814fd9e4: xor r11, rsi
    r11 = t53;

    // 0x1814fd9f9: sete dil
    rdi = t54;

    // 0x1814fd9fd: and edi, r8d
    rdi = t55;

    // 0x1814fda0e: mov r9, r15
    r9 = v3040;

    // 0x1814fda11: xor r9, r8
    r9 = v4147;

    // 0x1814fda18: mov rcx, r9
    rcx = v4158;

    // 0x1814fda1f: mov rsi, r9
    rsi = v4158;

    // 0x1814fda33: mov r11, r15
    r11 = v3040;

    // 0x1814fda36: xor r11, r10
    r11 = v4187;

    // 0x1814fda3d: mov rcx, r11
    rcx = v4198;

    // 0x1814fda44: mov r14, r11
    r14 = v4198;

    // 0x1814fda76: mov r10, r15
    r10 = v3040;

    // 0x1814fda79: xor r10, r8
    r10 = v4265;

    // 0x1814fda80: mov rcx, r10
    rcx = v4276;

    // 0x1814fda87: mov r11, r10
    r11 = v4276;

    // 0x1814fdaa8: imul rdx, rdi
    rdx = t56;

    // 0x1814fdac2: sub r8, rdx
    r8 = t57;

    // 0x1814fdac5: imul r8, rdi
    r8 = v4358;

    // 0x1814fdada: mov r11, r15
    r11 = v3040;

    // 0x1814fdadd: xor r11, r10
    r11 = v4379;

    // 0x1814fdae4: mov rcx, r11
    rcx = v4390;

    // 0x1814fdaeb: mov r14, r11
    r14 = v4390;

    // 0x1814fdb1c: mov r10, rcx
    r10 = v4460;

    // 0x1814fdb30: mov r9, r15
    r9 = v3040;

    // 0x1814fdb33: xor r9, rax
    r9 = v4480;

    // 0x1814fdb3a: mov rcx, r9
    rcx = v4491;

    // 0x1814fdb41: mov rdi, r9
    rdi = v4491;

    // 0x1814fdb59: add r8, rdx
    r8 = t58;

    // 0x1814fdb5c: mov rax, rdi
    rax = v4531;

    // 0x1814fdb5f: sub rax, r8
    rax = t59;

    // 0x1814fdb6c: add r14, rax
    r14 = t60;

    // 0x1814fdb79: mov rsi, r15
    rsi = v3040;

    // 0x1814fdb7c: xor rsi, rdx
    rsi = v4577;

    // 0x1814fdb83: mov rcx, rsi
    rcx = v4588;

    // 0x1814fdb8a: mov rax, rsi
    rax = v4588;

    // 0x1814fdb98: add r14, r8
    r14 = v4549;

    // 0x1814fdbac: mov r8, r15
    r8 = v3040;

    // 0x1814fdbaf: xor r8, rsi
    r8 = v4640;

    // 0x1814fdbb6: mov rcx, r8
    rcx = v4651;

    // 0x1814fdbbd: mov rdx, r8
    rdx = v4651;

    // 0x1814fdbdb: mov r8, r15
    r8 = v3040;

    // 0x1814fdbde: xor r8, rsi
    r8 = v4698;

    // 0x1814fdbe5: mov rcx, r8
    rcx = v4709;

    // 0x1814fdbec: mov r9, r8
    r9 = v4709;

    // 0x1814fdc24: mov r9, qword ptr [rbp - 8]
    r9 = v3367;

    // 0x1814fdc35: sub rdx, r14
    rdx = t61;

    // 0x1814fdc43: imul rdx, rdi
    rdx = v4798;

    // 0x1814fdc5b: mov r8, r15
    r8 = v3040;

    // 0x1814fdc5e: xor r8, rdi
    r8 = v4839;

    // 0x1814fdc65: mov rcx, r8
    rcx = v4850;

    // 0x1814fdc6c: mov r9, r8
    r9 = v4850;

    // 0x1814fdc9c: mov r11, rdi
    r11 = v4913;

    // 0x1814fdcad: mov rdi, r15
    rdi = v3040;

    // 0x1814fdcb0: xor rdi, rsi
    rdi = v4933;

    // 0x1814fdcb7: mov rcx, rdi
    rcx = v4944;

    // 0x1814fdcbe: mov r8, rdi
    r8 = v4944;

    // 0x1814fdcd2: sub r8, r14
    r8 = t62;

    // 0x1814fdcd5: sub r8, rdx
    r8 = t63;

    // 0x1814fdce2: add rsi, r8
    rsi = t64;

    // 0x1814fdcef: mov rdi, r15
    rdi = v3040;

    // 0x1814fdcf2: xor rdi, r8
    rdi = v5017;

    // 0x1814fdcf9: mov rcx, rdi
    rcx = v5028;

    // 0x1814fdd00: mov rax, rdi
    rax = v5028;

    // 0x1814fdd17: mov r10, r15
    r10 = v3040;

    // 0x1814fdd1a: xor r10, r9
    r10 = v5064;

    // 0x1814fdd21: mov rcx, r10
    rcx = v5075;

    // 0x1814fdd28: mov rdi, r10
    rdi = v5075;

    // 0x1814fdd2f: shr rdi, cl
    rdi = v5090;

    // 0x1814fdd4a: mov r9, r15
    r9 = v3040;

    // 0x1814fdd4d: xor r9, r8
    r9 = v5126;

    // 0x1814fdd54: mov rcx, r9
    rcx = v5137;

    // 0x1814fdd5b: mov r10, r9
    r10 = v5137;

    // 0x1814fdd93: lea r8, [rdx + rsi]
    r8 = v4819;

    // 0x1814fdd97: add r8, r14
    r8 = t65;

    // 0x1814fdda4: sub r9, r8
    r9 = t66;

    // 0x1814fddb2: imul r9, r10
    r9 = v5227;

    // 0x1814fddca: mov r10, r15
    r10 = v3040;

    // 0x1814fddcd: mov r13, r15
    r13 = v3040;

    // 0x1814fddd7: xor r10, rax
    r10 = v5268;

    // 0x1814fddde: mov rcx, r10
    rcx = v5292;

    // 0x1814fdde5: mov r15, r10
    r15 = v5292;

    // 0x1814fde09: mov rax, qword ptr [rbp - 0x20]
    rax = v3720;

    // 0x1814fde0d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4025;

    // 0x1814fde26: mov r15, r12
    r15 = v2673;

    // 0x1814fde29: mov r12, r13
    r12 = v5272;

    // 0x1814fde2c: xor r12, rbx
    r12 = v5375;

    // 0x1814fde33: mov rcx, r12
    rcx = v5388;

    // 0x1814fde3a: mov rax, r12
    rax = v5388;

    // 0x1814fde55: mov rcx, rax
    rcx = v5437;

    // 0x1814fde58: sub rcx, r14
    rcx = t67;

    // 0x1814fde5b: sub rcx, rdx
    rcx = t68;

    // 0x1814fde5e: sub rcx, rsi
    rcx = v5454;

    // 0x1814fde61: sub rcx, r9
    rcx = t69;

    // 0x1814fde6e: add rdx, rcx
    rdx = t70;

    // 0x1814fde71: add r8, qword ptr [rbp - 0x58]
    r8 = t71;

    // 0x1814fde75: add r8, r9
    r8 = t72;

    // 0x1814fde82: add rcx, r8
    rcx = t73;

    // 0x1814fde89: add rcx, rdx
    rcx = v5506;

    // 0x1814fde8c: mov rsi, rcx
    rsi = v5518;

    // 0x1814fde93: mov r14, qword ptr [rbp - 0x50]
    r14 = v3014;

    // 0x1814fde97: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3761;

    // 0x1814fde9b: sub r14, rcx
    r14 = t74;

    // 0x1814fde9e: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4338;

    // 0x1814fdea5: imul r14, rbx
    r14 = v5543;

    // 0x1814fdea9: add r14, rcx
    r14 = t75;

    // 0x1814fdeac: mov r13, qword ptr [rbp - 0x30]
    r13 = v2818;

    // 0x1814fdeb0: sub r13, r14
    r13 = t76;

    // 0x1814fdeb3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4460;

    // 0x1814fdeba: mov rcx, rdi
    rcx = v5575;

    // 0x1814fdec1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2975;

    // 0x1814fdec5: sub rdx, r14
    rdx = t77;

    // 0x1814fdec8: add r14, rcx
    r14 = v5557;

    // 0x1814fdecb: sub rdx, rcx
    rdx = v5585;

    // 0x1814fdece: mov r8, rdx
    r8 = v5601;

    // 0x1814fded1: sub r13, rcx
    r13 = v5567;

    // 0x1814fdee5: mov r12, rcx
    r12 = v5629;

    // 0x1814fdef2: imul rax, qword ptr [rbp - 0x40]
    rax = t78;

    // 0x1814fdf01: add rcx, rax
    rcx = t79;

    // 0x1814fdf04: imul rcx, rbx
    rcx = v5647;

    // 0x1814fdf0c: sub rax, rcx
    rax = t80;

    // 0x1814fdf19: add rcx, rax
    rcx = t81;

    // 0x1814fdf1c: mov rdx, rdi
    rdx = v5575;

    // 0x1814fdf27: sub rax, rcx
    rax = v5670;

    // 0x1814fdf34: add rcx, rax
    rcx = t82;

    // 0x1814fdf37: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4806;

    // 0x1814fdf3e: imul rcx, r9
    rcx = v5715;

    // 0x1814fdf46: sub rax, rcx
    rax = t83;

    // 0x1814fdf53: add rcx, rax
    rcx = t84;

    // 0x1814fdf56: mov r11, qword ptr [rbp - 8]
    r11 = v4913;

    // 0x1814fdf62: sub rax, rcx
    rax = v5740;

    // 0x1814fdf6f: add rdi, rax
    rdi = t85;

    // 0x1814fdf72: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5235;

    // 0x1814fdf79: imul rdi, rcx
    rdi = v5785;

    // 0x1814fdf81: sub rax, rdi
    rax = t86;

    // 0x1814fdf8e: add rdi, rax
    rdi = t87;

    // 0x1814fdfa1: or r10, rcx
    r10 = v5793;

    // 0x1814fdfa4: mov rcx, r8
    rcx = v5609;

    // 0x1814fdfa7: mov rax, r8
    rax = v5609;

    // 0x1814fdfaa: imul rax, r9
    rax = v5867;

    // 0x1814fdfae: mov r12, r9
    r12 = v5723;

    // 0x1814fdfb1: add r14, rax
    r14 = t88;

    // 0x1814fdfb4: sub r13, rax
    r13 = t89;

    // 0x1814fdfb7: sub rcx, rax
    rcx = t90;

    // 0x1814fdfbe: add r14, r13
    r14 = v5875;

    // 0x1814fdfc1: sub rcx, r13
    rcx = v5891;

    // 0x1814fdfc4: imul rcx, r10
    rcx = v5911;

    // 0x1814fdfc8: add rcx, r14
    rcx = t91;

    // 0x1814fdfd2: mov rsi, r15
    rsi = v5377;

    // 0x1814fdfe3: mov rax, qword ptr [rbp - 0xa0]
    rax = v3706;

    // 0x1814fe002: or rdi, qword ptr [rbp - 0xf0]
    rdi = v2865;

    // 0x1814fe013: mov r8, qword ptr [rbp - 0x48]
    r8 = v2988;

    // 0x1814fe01d: mov rax, qword ptr [rbp - 0xd8]
    rax = v2897;

    // 0x1814fe024: sub rax, r8
    rax = t92;

    // 0x1814fe027: sub rax, rcx
    rax = t93;

    // 0x1814fe034: add r14, rax
    r14 = t94;

    // 0x1814fe037: or rdi, r12
    rdi = v5873;

    // 0x1814fe03a: or rdi, r11
    rdi = v6052;

    // 0x1814fe040: mov r15, rdx
    r15 = v5688;

    // 0x1814fe043: or rdi, rdx
    rdi = v6066;

    // 0x1814fe046: imul r14, rdi
    r14 = v6044;

    // 0x1814fe04a: add r14, r13
    r14 = t95;

    // 0x1814fe04d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3027;

    // 0x1814fe054: sub r13, rdx
    r13 = t96;

    // 0x1814fe057: imul r13, rbx
    r13 = v6096;

    // 0x1814fe05b: mov rax, qword ptr [rbp - 0x108]
    rax = v2833;

    // 0x1814fe062: sub rax, rdx
    rax = t97;

    // 0x1814fe065: sub rax, r13
    rax = t98;

    // 0x1814fe068: mov rcx, r15
    rcx = v6073;

    // 0x1814fe06f: add r13, rcx
    r13 = v6104;

    // 0x1814fe072: sub rax, rcx
    rax = v6118;

    // 0x1814fe075: add rdx, r13
    rdx = t99;

    // 0x1814fe078: neg r13
    r13 = t100;

    // 0x1814fe07b: mov rcx, r13
    rcx = v6156;

    // 0x1814fe07e: imul rcx, r12
    rcx = v6164;

    // 0x1814fe082: add rdx, rcx
    rdx = t101;

    // 0x1814fe085: sub rax, rcx
    rax = t102;

    // 0x1814fe088: sub r13, rcx
    r13 = t103;

    // 0x1814fe08f: add rdx, rax
    rdx = v6170;

    // 0x1814fe092: sub r13, rax
    r13 = v6186;

    // 0x1814fe095: imul r13, r10
    r13 = v6206;

    // 0x1814fe099: add r13, rdx
    r13 = t104;

    // 0x1814fe0b1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2935;

    // 0x1814fe0b8: sub r13, rsi
    r13 = t105;

    // 0x1814fe0c5: add rax, r13
    rax = t106;

    // 0x1814fe0c8: imul rax, rbx
    rax = v6261;

    // 0x1814fe0cc: add rsi, rax
    rsi = t107;

    // 0x1814fe0cf: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2960;

    // 0x1814fe0d6: sub rcx, rsi
    rcx = t108;

    // 0x1814fe0d9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5360;

    // 0x1814fe0dd: sub rdx, rsi
    rdx = t109;

    // 0x1814fe0ea: add rcx, r13
    rcx = t110;

    // 0x1814fe0ed: mov rsi, r15
    rsi = v6073;

    // 0x1814fe0f4: sub rdx, rsi
    rdx = v6293;

    // 0x1814fe0f7: add rdx, r13
    rdx = t111;

    // 0x1814fe0fa: add rax, qword ptr [rbp - 0xd0]
    rax = t112;

    // 0x1814fe101: sub rcx, rsi
    rcx = v6303;

    // 0x1814fe104: add rax, rsi
    rax = v6333;

    // 0x1814fe107: mov rsi, rdx
    rsi = v6325;

    // 0x1814fe10a: imul rsi, r12
    rsi = v6357;

    // 0x1814fe10e: sub rcx, rsi
    rcx = t113;

    // 0x1814fe111: sub rdx, rsi
    rdx = t114;

    // 0x1814fe114: add rax, rsi
    rax = t115;

    // 0x1814fe11b: sub rdx, rcx
    rdx = v6371;

    // 0x1814fe11e: add rax, rcx
    rax = v6379;

    // 0x1814fe121: imul rdx, r10
    rdx = v6391;

    // 0x1814fe125: add rax, rdx
    rax = t116;

    // 0x1814fe128: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5377;

    // 0x1814fe133: mov rax, qword ptr [rbp - 0xe8]
    rax = v2973;

    // 0x1814fe13a: sub rax, qword ptr [rbp - 0x48]
    rax = t117;

    // 0x1814fe13e: sub rax, r9
    rax = t118;

    // 0x1814fe141: mov rcx, rax
    rcx = v6442;

    // 0x1814fe14e: add rax, rcx
    rax = t119;

    // 0x1814fe151: imul rax, rdi
    rax = v6454;

    // 0x1814fe155: add r8, rax
    r8 = t120;

    // 0x1814fe15f: mov r9, rdx
    r9 = v6419;

    // 0x1814fe162: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2805;

    // 0x1814fe169: mov rax, qword ptr [rbp - 0xb8]
    rax = v3621;

    // 0x1814fe170: sub rsi, rax
    rsi = t121;

    // 0x1814fe173: imul rsi, rbx
    rsi = v6491;

    // 0x1814fe177: add rsi, rax
    rsi = t122;

    // 0x1814fe17a: mov rax, rbx
    rax = v5551;

    // 0x1814fe17d: or rax, r12
    rax = v6511;

    // 0x1814fe180: or rax, r11
    rax = v6513;

    // 0x1814fe186: or rax, r15
    rax = v6527;

    // 0x1814fe189: mov r13, qword ptr [rbp - 0x118]
    r13 = v3001;

    // 0x1814fe190: sub r13, rsi
    r13 = t123;

    // 0x1814fe197: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3014;

    // 0x1814fe19b: sub rdi, rsi
    rdi = t124;

    // 0x1814fe19e: sub rdi, r15
    rdi = v6557;

    // 0x1814fe1a1: mov rdx, rdi
    rdx = v6565;

    // 0x1814fe1a4: imul rdx, r12
    rdx = v6573;

    // 0x1814fe1a8: add rsi, r15
    rsi = v6503;

    // 0x1814fe1ab: sub r13, r15
    r13 = v6543;

    // 0x1814fe1ae: sub r13, rdx
    r13 = t125;

    // 0x1814fe1b5: add rsi, rdx
    rsi = t126;

    // 0x1814fe1b8: sub rdi, rdx
    rdi = t127;

    // 0x1814fe1bb: add rsi, r13
    rsi = v6607;

    // 0x1814fe1be: sub rdi, r13
    rdi = v6615;

    // 0x1814fe1c1: imul rdi, r10
    rdi = v6631;

    // 0x1814fe1c5: add rdi, rsi
    rdi = t128;

    // 0x1814fe1d6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3040;

    // 0x1814fe1f1: imul rax, rcx
    rax = v6685;

    // 0x1814fe203: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4531;

    // 0x1814fe218: add rax, qword ptr [rbp - 0x68]
    rax = v6728;

    // 0x1814fe22d: imul rax, qword ptr [rbp - 0x40]
    rax = t129;

    // 0x1814fe232: add rax, qword ptr [rbp - 0xc0]
    rax = t130;

    // 0x1814fe239: add rax, qword ptr [rbp - 0x30]
    rax = t131;

    // 0x1814fe23d: add rax, qword ptr [rbp - 0x28]
    rax = v6769;

    // 0x1814fe241: add rax, qword ptr [rbp - 0x18]
    rax = t132;

    // 0x1814fe245: add rax, qword ptr [rbp - 0x10]
    rax = v6785;

    // 0x1814fe249: add rax, qword ptr [rbp - 0x80]
    rax = t133;

    // 0x1814fe24d: add rax, qword ptr [rbp - 0x78]
    rax = v6801;

    // 0x1814fe25b: add rcx, rax
    rcx = t134;

    // 0x1814fe25e: add rcx, qword ptr [rbp - 0x70]
    rcx = t135;

    // 0x1814fe262: mov r12, r9
    r12 = v6485;

    // 0x1814fe26c: pop rbp
    rbp = v2057;

    // 0x1803998df: mov rsp, r12
    rsp = v6835;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5923;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6218;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6411;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6466;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6643;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6086;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6697;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6879;

    // 0x18014a178: mov rax, rcx
    rax = v6877;

    // 0x18014a185: mov rsi, rcx
    rsi = v6877;

    // 0x18014a188: imul rsi, r11
    rsi = t136;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6985;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t137;

    // 0x18014a193: mov rcx, rsi
    rcx = v6985;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t138;

    // 0x18014a19a: shr rdx, cl
    rdx = t139;

    // 0x18014a19d: xor rdx, rsi
    rdx = t140;

    // 0x18014a1a0: imul rdx, r11
    rdx = t141;

    // 0x18014a1a4: xor rdx, rax
    rdx = t142;

    // 0x18014a1b1: imul rax, rdx
    rax = t143;

    // 0x18014a1bf: xor rcx, rax
    rcx = t144;

    // 0x18014a1d1: imul rdx, rax
    rdx = t145;

    // 0x18014a1df: xor rsi, rdx
    rsi = t146;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7040;

    // 0x18014a1ea: mov rax, r11
    rax = v7070;

    // 0x18014a1ed: mul r10
    rax = t147;
    rdx = t148;

    // 0x18014a1f0: div r8
    rax = t149;
    rdx = t150;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t151;
    *(uint8_t*)0x7fff001fee4e = t152;
    *(uint8_t*)0x7fff001fee4d = t153;
    *(uint8_t*)0x7fff001fee4c = t154;
    *(uint8_t*)0x7fff001fee4b = t155;
    *(uint8_t*)0x7fff001fee4a = t156;
    *(uint8_t*)0x7fff001fee49 = t157;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t158;
    *(uint8_t*)0x7fff001fee7e = t159;
    *(uint8_t*)0x7fff001fee7d = t160;
    *(uint8_t*)0x7fff001fee7c = t161;
    *(uint8_t*)0x7fff001fee7b = t162;
    *(uint8_t*)0x7fff001fee7a = t163;
    *(uint8_t*)0x7fff001fee79 = t164;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t165;
    *(uint8_t*)0x7fff001fee26 = t166;
    *(uint8_t*)0x7fff001fee25 = t167;
    *(uint8_t*)0x7fff001fee24 = t168;
    *(uint8_t*)0x7fff001fee23 = t169;
    *(uint8_t*)0x7fff001fee22 = t170;
    *(uint8_t*)0x7fff001fee21 = t171;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t172;
    *(uint8_t*)0x7fff001feebe = t173;
    *(uint8_t*)0x7fff001feebd = t174;
    *(uint8_t*)0x7fff001feebc = t175;
    *(uint8_t*)0x7fff001feebb = t176;
    *(uint8_t*)0x7fff001feeba = t177;
    *(uint8_t*)0x7fff001feeb9 = t178;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t179;
    *(uint8_t*)0x7fff001feec6 = t180;
    *(uint8_t*)0x7fff001feec5 = t181;
    *(uint8_t*)0x7fff001feec4 = t182;
    *(uint8_t*)0x7fff001feec3 = t183;
    *(uint8_t*)0x7fff001feec2 = t184;
    *(uint8_t*)0x7fff001feec1 = t185;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t186;
    *(uint8_t*)0x7fff001feee6 = t187;
    *(uint8_t*)0x7fff001feee5 = t188;
    *(uint8_t*)0x7fff001feee4 = t189;
    *(uint8_t*)0x7fff001feee3 = t190;
    *(uint8_t*)0x7fff001feee2 = t191;
    *(uint8_t*)0x7fff001feee1 = t192;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t193;
    *(uint8_t*)0x7fff001feefe = t194;
    *(uint8_t*)0x7fff001feefd = t195;
    *(uint8_t*)0x7fff001feefc = t196;
    *(uint8_t*)0x7fff001feefb = t197;
    *(uint8_t*)0x7fff001feefa = t198;
    *(uint8_t*)0x7fff001feef9 = t199;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t200;
    *(uint8_t*)0x7fff001fef0e = t201;
    *(uint8_t*)0x7fff001fef0d = t202;
    *(uint8_t*)0x7fff001fef0c = t203;
    *(uint8_t*)0x7fff001fef0b = t204;
    *(uint8_t*)0x7fff001fef0a = t205;
    *(uint8_t*)0x7fff001fef09 = t206;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t207;
    *(uint8_t*)0x7fff001fef36 = t208;
    *(uint8_t*)0x7fff001fef35 = t209;
    *(uint8_t*)0x7fff001fef34 = t210;
    *(uint8_t*)0x7fff001fef33 = t211;
    *(uint8_t*)0x7fff001fef32 = t212;
    *(uint8_t*)0x7fff001fef31 = t213;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t221;
    *(uint8_t*)0x7fff001fef7e = t222;
    *(uint8_t*)0x7fff001fef7d = t223;
    *(uint8_t*)0x7fff001fef7c = t224;
    *(uint8_t*)0x7fff001fef7b = t225;
    *(uint8_t*)0x7fff001fef7a = t226;
    *(uint8_t*)0x7fff001fef79 = t227;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t228;
    *(uint8_t*)0x7fff001fefbe = t229;
    *(uint8_t*)0x7fff001fefbd = t230;
    *(uint8_t*)0x7fff001fefbc = t231;
    *(uint8_t*)0x7fff001fefbb = t232;
    *(uint8_t*)0x7fff001fefba = t233;
    *(uint8_t*)0x7fff001fefb9 = t234;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x180406601: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800f2682: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800f2693: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814fd52c: push rbp
    *(uint8_t*)0x7fff001fee37 = t228;
    *(uint8_t*)0x7fff001fee36 = t229;
    *(uint8_t*)0x7fff001fee35 = t230;
    *(uint8_t*)0x7fff001fee34 = t231;
    *(uint8_t*)0x7fff001fee33 = t232;
    *(uint8_t*)0x7fff001fee32 = t233;
    *(uint8_t*)0x7fff001fee31 = t234;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814fd53b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x93;
    *(uint8_t*)0x7fff001fedde = 0x18;
    *(uint8_t*)0x7fff001feddd = 0x8e;
    *(uint8_t*)0x7fff001feddc = 0x2d;
    *(uint8_t*)0x7fff001feddb = 0xa3;
    *(uint8_t*)0x7fff001fedda = 0x45;
    *(uint8_t*)0x7fff001fedd9 = 0xd3;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1814fd544: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t235;
    *(uint8_t*)0x7fff001fed16 = t236;
    *(uint8_t*)0x7fff001fed15 = t237;
    *(uint8_t*)0x7fff001fed14 = t238;
    *(uint8_t*)0x7fff001fed13 = t239;
    *(uint8_t*)0x7fff001fed12 = t240;
    *(uint8_t*)0x7fff001fed11 = t241;
    *(uint64_t*)0x7fff001fed10 = v2805;

    // 0x1814fd550: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t242;
    *(uint8_t*)0x7fff001fee06 = t243;
    *(uint8_t*)0x7fff001fee05 = t244;
    *(uint8_t*)0x7fff001fee04 = t245;
    *(uint8_t*)0x7fff001fee03 = t246;
    *(uint8_t*)0x7fff001fee02 = t247;
    *(uint8_t*)0x7fff001fee01 = t248;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1814fd55e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t249;
    *(uint8_t*)0x7fff001fed2e = t250;
    *(uint8_t*)0x7fff001fed2d = t251;
    *(uint8_t*)0x7fff001fed2c = t252;
    *(uint8_t*)0x7fff001fed2b = t253;
    *(uint8_t*)0x7fff001fed2a = t254;
    *(uint8_t*)0x7fff001fed29 = t255;
    *(uint64_t*)0x7fff001fed28 = v2833;

    // 0x1814fd579: cmp r14, rax
    *(bytes<0>*)<sym> = 0x62ba00130ef9efd1;

    // 0x1814fd57f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2865;

    // 0x1814fd592: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x62ba00130ef9efd2;

    // 0x1814fd5b3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t256;
    *(uint8_t*)0x7fff001fed5e = t257;
    *(uint8_t*)0x7fff001fed5d = t258;
    *(uint8_t*)0x7fff001fed5c = t259;
    *(uint8_t*)0x7fff001fed5b = t260;
    *(uint8_t*)0x7fff001fed5a = t261;
    *(uint8_t*)0x7fff001fed59 = t262;
    *(uint64_t*)0x7fff001fed58 = v2897;

    // 0x1814fd5d2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t263;
    *(uint8_t*)0x7fff001fed6e = t264;
    *(uint8_t*)0x7fff001fed6d = t265;
    *(uint8_t*)0x7fff001fed6c = t266;
    *(uint8_t*)0x7fff001fed6b = t267;
    *(uint8_t*)0x7fff001fed6a = t268;
    *(uint8_t*)0x7fff001fed69 = t269;
    *(uint64_t*)0x7fff001fed68 = v2935;

    // 0x1814fd5e5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t270;
    *(uint8_t*)0x7fff001fed3e = t271;
    *(uint8_t*)0x7fff001fed3d = t272;
    *(uint8_t*)0x7fff001fed3c = t273;
    *(uint8_t*)0x7fff001fed3b = t274;
    *(uint8_t*)0x7fff001fed3a = t275;
    *(uint8_t*)0x7fff001fed39 = t276;
    *(uint64_t*)0x7fff001fed38 = v2960;

    // 0x1814fd5fc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t277;
    *(uint8_t*)0x7fff001fee0e = t278;
    *(uint8_t*)0x7fff001fee0d = t279;
    *(uint8_t*)0x7fff001fee0c = t280;
    *(uint8_t*)0x7fff001fee0b = t281;
    *(uint8_t*)0x7fff001fee0a = t282;
    *(uint8_t*)0x7fff001fee09 = t283;
    *(uint64_t*)0x7fff001fee08 = v2975;

    // 0x1814fd608: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v2988;

    // 0x1814fd614: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t284;
    *(uint8_t*)0x7fff001fed1e = t285;
    *(uint8_t*)0x7fff001fed1d = t286;
    *(uint8_t*)0x7fff001fed1c = t287;
    *(uint8_t*)0x7fff001fed1b = t288;
    *(uint8_t*)0x7fff001fed1a = t289;
    *(uint8_t*)0x7fff001fed19 = t290;
    *(uint64_t*)0x7fff001fed18 = v3001;

    // 0x1814fd623: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v3014;

    // 0x1814fd62f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t291;
    *(uint8_t*)0x7fff001fed56 = t292;
    *(uint8_t*)0x7fff001fed55 = t293;
    *(uint8_t*)0x7fff001fed54 = t294;
    *(uint8_t*)0x7fff001fed53 = t295;
    *(uint8_t*)0x7fff001fed52 = t296;
    *(uint8_t*)0x7fff001fed51 = t297;
    *(uint64_t*)0x7fff001fed50 = v3027;

    // 0x1814fd65f: cmp rdi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814fd694: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed08 = v3113;

    // 0x1814fd69e: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t298;
    *(uint8_t*)0x7fff001fed4e = t299;
    *(uint8_t*)0x7fff001fed4d = t300;
    *(uint8_t*)0x7fff001fed4c = t301;
    *(uint8_t*)0x7fff001fed4b = t302;
    *(uint8_t*)0x7fff001fed4a = t303;
    *(uint8_t*)0x7fff001fed49 = t304;
    *(uint64_t*)0x7fff001fed48 = v2973;

    // 0x1814fd6b9: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x3;
    *(uint8_t*)0x7fff001fed36 = 0xad;
    *(uint8_t*)0x7fff001fed35 = 0xd2;
    *(uint8_t*)0x7fff001fed34 = 0x42;
    *(uint8_t*)0x7fff001fed33 = 0xb8;
    *(uint8_t*)0x7fff001fed32 = 0x3b;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3175;

    // 0x1814fd6cd: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xf8;
    *(uint8_t*)0x7fff001fed26 = 0x34;
    *(uint8_t*)0x7fff001fed25 = 0xaf;
    *(uint8_t*)0x7fff001fed24 = 0xd0;
    *(uint8_t*)0x7fff001fed23 = 0x92;
    *(uint8_t*)0x7fff001fed22 = 0xc9;
    *(uint8_t*)0x7fff001fed21 = 0x56;
    *(uint64_t*)0x7fff001fed20 = v3195;

    // 0x1814fd6d4: mov qword ptr [rdx + r9], rsi
    *(uint64_t*)0x7fff001fed08 = v3195;

    // 0x1814fd712: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t305;
    *(uint8_t*)0x7fff001fed66 = t306;
    *(uint8_t*)0x7fff001fed65 = t307;
    *(uint8_t*)0x7fff001fed64 = t308;
    *(uint8_t*)0x7fff001fed63 = t309;
    *(uint8_t*)0x7fff001fed62 = t310;
    *(uint8_t*)0x7fff001fed61 = t311;
    *(uint64_t*)0x7fff001fed60 = v3278;

    // 0x1814fd723: mov qword ptr [rdx + rdi], rsi
    *(uint8_t*)0x7fff001fed0f = t305;
    *(uint8_t*)0x7fff001fed0e = t306;
    *(uint8_t*)0x7fff001fed0d = t307;
    *(uint8_t*)0x7fff001fed0c = t308;
    *(uint8_t*)0x7fff001fed0b = t309;
    *(uint8_t*)0x7fff001fed0a = t310;
    *(uint8_t*)0x7fff001fed09 = t311;
    *(uint64_t*)0x7fff001fed08 = v3278;

    // 0x1814fd761: cmp r14, r8
    *(bytes<0>*)<sym> = 0x1ee4a673a895dbe8;

    // 0x1814fd78f: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3367;

    // 0x1814fd79f: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xea880c0ebc46e6c;

    // 0x1814fd7c5: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v3242;

    // 0x1814fd817: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x180320d1f = 0x0;
    *(uint8_t*)0x180320d1e = 0x0;
    *(uint8_t*)0x180320d1d = 0x0;
    *(uint8_t*)0x180320d1c = 0x0;
    *(uint8_t*)0x180320d1b = 0x0;
    *(uint8_t*)0x180320d1a = 0x0;
    *(uint8_t*)0x180320d19 = 0x0;
    *(uint64_t*)0x180320d18 = v3557;

    // 0x1814fd849: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t312;
    *(uint8_t*)0x7fff001fed7e = t313;
    *(uint8_t*)0x7fff001fed7d = t314;
    *(uint8_t*)0x7fff001fed7c = t315;
    *(uint8_t*)0x7fff001fed7b = t316;
    *(uint8_t*)0x7fff001fed7a = t317;
    *(uint8_t*)0x7fff001fed79 = t318;
    *(uint64_t*)0x7fff001fed78 = v3621;

    // 0x1814fd8a8: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3720;

    // 0x1814fd973: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t319;
    *(uint8_t*)0x7fff001fee1e = t320;
    *(uint8_t*)0x7fff001fee1d = t321;
    *(uint8_t*)0x7fff001fee1c = t322;
    *(uint8_t*)0x7fff001fee1b = t323;
    *(uint8_t*)0x7fff001fee1a = t324;
    *(uint8_t*)0x7fff001fee19 = t325;
    *(uint64_t*)0x7fff001fee18 = v3761;

    // 0x1814fd9aa: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4025;

    // 0x1814fd9f1: cmp r11, rcx
    *(bytes<0>*)<sym> = t326;

    // 0x1814fd9fd: and edi, r8d
    *(bytes<0>*)<sym> = t327;

    // 0x1814fda00: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t328;
    *(uint8_t*)0x7fff001fedf6 = t329;
    *(uint8_t*)0x7fff001fedf5 = t330;
    *(uint8_t*)0x7fff001fedf4 = t331;
    *(uint8_t*)0x7fff001fedf3 = t332;
    *(uint8_t*)0x7fff001fedf2 = t333;
    *(uint8_t*)0x7fff001fedf1 = t334;
    *(uint64_t*)0x7fff001fedf0 = v4129;

    // 0x1814fdab1: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4338;

    // 0x1814fdb0c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf8d03937d4af0307;

    // 0x1814fdb1f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4460;

    // 0x1814fdb55: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x87;
    *(uint8_t*)0x7fff001fedfe = 0x61;
    *(uint8_t*)0x7fff001fedfd = 0xab;
    *(uint8_t*)0x7fff001fedfc = 0x68;
    *(uint8_t*)0x7fff001fedfb = 0xd5;
    *(uint8_t*)0x7fff001fedfa = 0x4e;
    *(uint8_t*)0x7fff001fedf9 = 0x8b;
    *(uint64_t*)0x7fff001fedf8 = v4531;

    // 0x1814fdc1a: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0xed;
    *(uint8_t*)0x7fff001fed96 = 0xfb;
    *(uint8_t*)0x7fff001fed95 = 0x5a;
    *(uint8_t*)0x7fff001fed94 = 0x9f;
    *(uint8_t*)0x7fff001fed93 = 0xb;
    *(uint8_t*)0x7fff001fed92 = 0x90;
    *(uint8_t*)0x7fff001fed91 = 0x38;
    *(uint64_t*)0x7fff001fed90 = v3706;

    // 0x1814fdc3c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4806;

    // 0x1814fdc8a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd959f5b366cc37af;

    // 0x1814fdc9f: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4913;

    // 0x1814fddab: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5235;

    // 0x1814fddd0: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3040;

    // 0x1814fde06: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbebaff0393e56330;

    // 0x1814fde14: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5360;

    // 0x1814fde8f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t335;
    *(uint8_t*)0x7fff001fedc6 = t336;
    *(uint8_t*)0x7fff001fedc5 = t337;
    *(uint8_t*)0x7fff001fedc4 = t338;
    *(uint8_t*)0x7fff001fedc3 = t339;
    *(uint8_t*)0x7fff001fedc2 = t340;
    *(uint8_t*)0x7fff001fedc1 = t341;
    *(uint64_t*)0x7fff001fedc0 = v5518;

    // 0x1814fdf08: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t342;
    *(uint8_t*)0x7fff001fee06 = t343;
    *(uint8_t*)0x7fff001fee05 = t344;
    *(uint8_t*)0x7fff001fee04 = t345;
    *(uint8_t*)0x7fff001fee03 = t346;
    *(uint8_t*)0x7fff001fee02 = t347;
    *(uint8_t*)0x7fff001fee01 = t348;
    *(uint64_t*)0x7fff001fee00 = v5655;

    // 0x1814fdf23: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5690;

    // 0x1814fdf42: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t349;
    *(uint8_t*)0x7fff001fee1e = t350;
    *(uint8_t*)0x7fff001fee1d = t351;
    *(uint8_t*)0x7fff001fee1c = t352;
    *(uint8_t*)0x7fff001fee1b = t353;
    *(uint8_t*)0x7fff001fee1a = t354;
    *(uint8_t*)0x7fff001fee19 = t355;
    *(uint64_t*)0x7fff001fee18 = v5725;

    // 0x1814fdf5e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5760;

    // 0x1814fdf7d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t356;
    *(uint8_t*)0x7fff001fedb6 = t357;
    *(uint8_t*)0x7fff001fedb5 = t358;
    *(uint8_t*)0x7fff001fedb4 = t359;
    *(uint8_t*)0x7fff001fedb3 = t360;
    *(uint8_t*)0x7fff001fedb2 = t361;
    *(uint8_t*)0x7fff001fedb1 = t362;
    *(uint64_t*)0x7fff001fedb0 = v5795;

    // 0x1814fdf95: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5828;

    // 0x1814fdf9d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5843;

    // 0x1814fdfcb: mov qword ptr [r15], rsi
    *(uint8_t*)0x7fff001fee47 = t363;
    *(uint8_t*)0x7fff001fee46 = t364;
    *(uint8_t*)0x7fff001fee45 = t365;
    *(uint8_t*)0x7fff001fee44 = t366;
    *(uint8_t*)0x7fff001fee43 = t367;
    *(uint8_t*)0x7fff001fee42 = t368;
    *(uint8_t*)0x7fff001fee41 = t369;
    *(uint64_t*)0x7fff001fee40 = v5526;

    // 0x1814fdfce: mov qword ptr [r15 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t370;
    *(uint8_t*)0x7fff001fee7e = t371;
    *(uint8_t*)0x7fff001fee7d = t372;
    *(uint8_t*)0x7fff001fee7c = t373;
    *(uint8_t*)0x7fff001fee7b = t374;
    *(uint8_t*)0x7fff001fee7a = t375;
    *(uint8_t*)0x7fff001fee79 = t376;
    *(uint64_t*)0x7fff001fee78 = v5923;

    // 0x1814fdfd5: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v5377;

    // 0x1814fe09c: mov qword ptr [rsi + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t377;
    *(uint8_t*)0x7fff001feebe = t378;
    *(uint8_t*)0x7fff001feebd = t379;
    *(uint8_t*)0x7fff001feebc = t380;
    *(uint8_t*)0x7fff001feebb = t381;
    *(uint8_t*)0x7fff001feeba = t382;
    *(uint8_t*)0x7fff001feeb9 = t383;
    *(uint64_t*)0x7fff001feeb8 = v6218;

    // 0x1814fe12c: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t384;
    *(uint8_t*)0x7fff001feec6 = t385;
    *(uint8_t*)0x7fff001feec5 = t386;
    *(uint8_t*)0x7fff001feec4 = t387;
    *(uint8_t*)0x7fff001feec3 = t388;
    *(uint8_t*)0x7fff001feec2 = t389;
    *(uint8_t*)0x7fff001feec1 = t390;
    *(uint64_t*)0x7fff001feec0 = v6411;

    // 0x1814fe158: mov qword ptr [rdx + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t391;
    *(uint8_t*)0x7fff001feee6 = t392;
    *(uint8_t*)0x7fff001feee5 = t393;
    *(uint8_t*)0x7fff001feee4 = t394;
    *(uint8_t*)0x7fff001feee3 = t395;
    *(uint8_t*)0x7fff001feee2 = t396;
    *(uint8_t*)0x7fff001feee1 = t397;
    *(uint64_t*)0x7fff001feee0 = v6466;

    // 0x1814fe1c8: mov qword ptr [r9 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t398;
    *(uint8_t*)0x7fff001fef0e = t399;
    *(uint8_t*)0x7fff001fef0d = t400;
    *(uint8_t*)0x7fff001fef0c = t401;
    *(uint8_t*)0x7fff001fef0b = t402;
    *(uint8_t*)0x7fff001fef0a = t403;
    *(uint8_t*)0x7fff001fef09 = t404;
    *(uint64_t*)0x7fff001fef08 = v6643;

    // 0x1814fe1cf: mov qword ptr [r9 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t405;
    *(uint8_t*)0x7fff001fef36 = t406;
    *(uint8_t*)0x7fff001fef35 = t407;
    *(uint8_t*)0x7fff001fef34 = t408;
    *(uint8_t*)0x7fff001fef33 = t409;
    *(uint8_t*)0x7fff001fef32 = t410;
    *(uint8_t*)0x7fff001fef31 = t411;
    *(uint64_t*)0x7fff001fef30 = v6086;

    // 0x1814fe1fc: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6697;

    // 0x1814fe21c: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x4;
    *(uint8_t*)0x7fff001fefde = 0x71;
    *(uint8_t*)0x7fff001fefdd = 0x78;
    *(uint8_t*)0x7fff001fefdc = 0x86;
    *(uint8_t*)0x7fff001fefdb = 0xda;
    *(uint8_t*)0x7fff001fefda = 0x8d;
    *(uint8_t*)0x7fff001fefd9 = 0xa4;
    *(uint64_t*)0x7fff001fefd8 = v6736;

    // 0x1803998e2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x98;
    *(uint64_t*)0x7fff001fee38 = 0x1803998e7;

    // 0x1803998ef: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x98;
    *(uint64_t*)0x7fff001feff8 = 0x1803998f4;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t412;
    *(uint8_t*)0x7fff001feff6 = t413;
    *(uint8_t*)0x7fff001feff5 = t414;
    *(uint8_t*)0x7fff001feff4 = t415;
    *(uint8_t*)0x7fff001feff3 = t416;
    *(uint8_t*)0x7fff001feff2 = t417;
    *(uint8_t*)0x7fff001feff1 = t418;
    *(uint64_t*)0x7fff001feff0 = v6905;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t419;
    *(uint8_t*)0x7fff001fefee = t420;
    *(uint8_t*)0x7fff001fefed = t421;
    *(uint8_t*)0x7fff001fefec = t422;
    *(uint8_t*)0x7fff001fefeb = t423;
    *(uint8_t*)0x7fff001fefea = t424;
    *(uint8_t*)0x7fff001fefe9 = t425;
    *(uint64_t*)0x7fff001fefe8 = v6863;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t426;
    *(uint8_t*)0x7fff001fefe6 = t427;
    *(uint8_t*)0x7fff001fefe5 = t428;
    *(uint8_t*)0x7fff001fefe4 = t429;
    *(uint8_t*)0x7fff001fefe3 = t430;
    *(uint8_t*)0x7fff001fefe2 = t431;
    *(uint8_t*)0x7fff001fefe1 = t432;
    *(uint64_t*)0x7fff001fefe0 = v6897;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6891;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t433;
```

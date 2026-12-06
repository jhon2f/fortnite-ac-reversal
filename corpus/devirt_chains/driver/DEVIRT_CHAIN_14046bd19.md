# Devirtualized pseudocode — chain driver_14046bd19

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046bd19` |
| seed | `0x49c43e5233cbbff0` |
| insns_emulated | `4000` |
| expected_insns | `829` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x184a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 801 |
| raw mem_writes | 7189 |
| stmts after lifting | 7990 |
| constant-only writes before fold | 7255 |
| constant-only writes after fold  | 7255 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 6718 |
| CSE duplicate RHS avoided | 15 |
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
   rip = 0x184c
```

## CSE common sub-expressions

```
    t1 = (v3321 * v3031)
    t2 = (v3353 >> 0x26)
    t3 = zext<?>(v3362)
    t4 = (v3349 + v3260)
    t5 = (v3382 & v3371)
    t6 = (0xffffffffffffffff + (v3349 + v3260))
    t7 = concat(0x0, (((~(v3400) & ~(v3404)) == 1) ? 0x1 : 0x0))
    t8 = (v3406 & v3371)
    t9 = zext<?>(v3425)
   t10 = zext<?>(v3428)
   t11 = (v3446 + v3031)
   t12 = (v3448 + v3439)
   t13 = zext<?>(v3464)
   t14 = zext<?>(v3472)
   t15 = zext<?>(v3480)
   t16 = (v3456 >> 0x3f)
   t17 = zext<?>(v3502)
   t18 = concat(0x0, (0x1 ^ extract<7:0>(v3480)))
   t19 = concat(0x0, ((0x1 ^ extract<7:0>(v3480)) & extract<7:0>(v3502)))
   t20 = concat(0x0, (((0x1 ^ extract<7:0>(v3480)) & extract<7:0>(v3502)) ^ extract<7:0>(v3480)))
   t21 = (v3426 << 0x26)
   t22 = (v3533 | v3384)
   t23 = (v3549 ^ v3547)
   t24 = (v3551 * v3547)
   t25 = (v3562 >> 0x3c)
   t26 = (v3571 >> 0x20)
   t27 = (v3573 >> (zext<64>(extract<7:0>(v3564)) & 0x3f))
   t28 = (v3589 ^ v3587)
   t29 = (v3591 * v3587)
   t30 = (v3602 >> 0x3c)
   t31 = (v3611 >> 0x20)
   t32 = (v3613 >> (zext<64>(extract<7:0>(v3604)) & 0x3f))
   t33 = (v3580 ^ v3558)
   t34 = (v3627 * v3547)
   t35 = (v3620 ^ v3598)
   t36 = (v3638 * v3587)
   t37 = (v3645 ^ v3634)
   t38 = (v3656 ^ v3649)
   t39 = (v3667 ^ v3665)
   t40 = (v3669 * v3665)
   t41 = (v3680 >> 0x3c)
   t42 = (v3689 >> 0x20)
   t43 = (v3691 >> (zext<64>(extract<7:0>(v3682)) & 0x3f))
   t44 = (v3698 ^ v3676)
   t45 = (v3705 * v3665)
   t46 = (v3712 ^ v3634)
   t47 = (v3723 ^ v3716)
   t48 = (v3725 | v3658)
   t49 = (v3540 ^ v3739)
   t50 = (v3741 * v3739)
   t51 = (v3752 >> 0x3c)
   t52 = (v3761 >> 0x20)
   t53 = (v3763 >> (zext<64>(extract<7:0>(v3754)) & 0x3f))
   t54 = (v3770 ^ v3748)
   t55 = (v3777 * v3739)
   t56 = (v3784 ^ v3634)
   t57 = (v3795 ^ v3788)
   t58 = (v3797 | v3732)
   t59 = concat(0x0, ~((((0x1 ^ extract<7:0>(v3480)) & extract<7:0>(v3502)) ^ extract<7:0>(v3480))))
   t60 = concat(extract<63:8>(v3804), ((v3809 == 0) ? 0x1 : 0x0))
   t61 = concat(extract<63:8>(v3804), (((v3809 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v3480)) & extract<7:0>(v3502)) ^ extract<7:0>(v3480)))))
   t62 = concat(0x0, (0x1 ^ (((v3809 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v3480)) & extract<7:0>(v3502)) ^ extract<7:0>(v3480))))))
   t63 = concat(0x0, ((0x1 ^ (((v3809 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v3480)) & extract<7:0>(v3502)) ^ extract<7:0>(v3480))))) & extract<7:0>(v3502)))
   t64 = concat(0x0, (((0x1 ^ (((v3809 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v3480)) & extract<7:0>(v3502)) ^ extract<7:0>(v3480))))) & extract<7:0>(v3502)) ^ (((v3809 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v3480)) & extract<7:0>(v3502)) ^ extract<7:0>(v3480))))))
   t65 = zext<?>(v3874)
   t66 = (v3302 * v3875)
   t67 = (v3858 + v3877)
   t68 = (v3912 - v3922)
   t69 = (v3934 + v3926)
   t70 = (v3944 + v3922)
   t71 = (v3948 + v2782)
   t72 = (v4290 + 0xffffffffffffffa0)
   t73 = -(v3948)
   t74 = concat(extract<63:8>(v3875), v3873)
   t75 = zext<?>(v4809)
   t76 = zext<?>(v4852)
   t77 = (v5018 * v4860)
   t78 = (v4791 + v5020)
   t79 = (v5061 - v5035)
   t80 = -(v5035)
   t81 = (v5273 - v5048)
   t82 = (v5281 - v5092)
   t83 = (v5297 + v5289)
   t84 = (v5071 - v5324)
   t85 = (v5345 + v5337)
   t86 = (v5359 ^ v5355)
   t87 = (v5361 * v5355)
   t88 = (v5372 >> 0x3c)
   t89 = (v5381 >> 0x20)
   t90 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t91 = (v5399 ^ v5397)
   t92 = (v5401 * v5397)
   t93 = (v5412 >> 0x3c)
   t94 = (v5421 >> 0x20)
   t95 = (v5423 >> (zext<64>(extract<7:0>(v5414)) & 0x3f))
   t96 = (v5390 ^ v5368)
   t97 = (v5437 * v5355)
   t98 = (v5430 ^ v5408)
   t99 = (v5448 * v5397)
  t100 = (v5444 ^ v5455)
  t101 = (v5466 ^ v5459)
  t102 = (v5477 ^ v5475)
  t103 = (v5479 * v5475)
  t104 = (v5490 >> 0x3c)
  t105 = (v5499 >> 0x20)
  t106 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
  t107 = (v5508 ^ v5486)
  t108 = (v5515 * v5475)
  t109 = (v5522 ^ v5455)
  t110 = (v5533 ^ v5526)
  t111 = (v5544 ^ v5542)
  t112 = (v5546 * v5542)
  t113 = (v5557 >> 0x3c)
  t114 = (v5566 >> 0x20)
  t115 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
  t116 = (v5535 | v5468)
  t117 = (v5575 ^ v5553)
  t118 = (v5589 * v5542)
  t119 = (v5596 ^ v5455)
  t120 = (v5607 ^ v5600)
  t121 = (v5609 | v5582)
  t122 = concat(0x0, ((v5649 == 1) ? 0x1 : 0x0))
  t123 = (v5664 - v5357)
  t124 = (v5676 ^ v5674)
  t125 = (v5678 * v5674)
  t126 = (v5689 >> 0x3c)
  t127 = (v5698 >> 0x20)
  t128 = (v5700 >> (zext<64>(extract<7:0>(v5691)) & 0x3f))
  t129 = (v5707 ^ v5685)
  t130 = (v5795 * v5674)
  t131 = (v5802 ^ v5455)
  t132 = (v5806 - v5813)
  t133 = (v5815 - v5823)
  t134 = (v5825 - v5092)
  t135 = (v5857 + v5849)
  t136 = (v5871 + v5823)
  t137 = (v5879 + v5324)
  t138 = (v5895 + v5907)
  t139 = (v5960 * v5962)
  t140 = (v5968 + v5964)
  t141 = (v5984 * v5962)
  t142 = (v5986 - v5980)
  t143 = (v5998 + v5990)
  t144 = (v6000 * v6008)
  t145 = (v6010 + v5980)
  t146 = (v5962 + v6014)
  t147 = (v6091 * v6008)
  t148 = (v6081 - v6101)
  t149 = (v6113 + v6105)
  t150 = -(v6014)
  t151 = (v6153 + v6031)
  t152 = (v6183 | v6099)
  t153 = (v6199 * v6190)
  t154 = (v6205 + v6201)
  t155 = (v6207 * v3005)
  t156 = (v6230 * v6190)
  t157 = (v6236 + v6232)
  t158 = (v6265 * v6261)
  t159 = (v6261 + v6267)
  t160 = (v6271 + 0x1)
  t161 = (v6292 * v6290)
  t162 = (v6294 - v6286)
  t163 = (v6290 + v6298)
  t164 = (v6306 + 0x1)
  t165 = (v6314 * v6197)
  t166 = (v6321 + v6286)
  t167 = (v6263 + v6325)
  t168 = -(v6325)
  t169 = (v6349 + v6333)
  t170 = (v6376 * v6190)
  t171 = (v6485 * v6197)
  t172 = (v6507 - v6493)
  t173 = (v6523 + v6515)
  t174 = (v6549 - v6493)
  t175 = (v6573 + v6565)
  t176 = (v6583 + v6493)
  t177 = (v6607 + v6599)
  t178 = (v6105 - v6123)
  t179 = (v6694 + v6686)
  t180 = (v6696 + 0xaaf29)
  t181 = (v6724 + v6716)
  t182 = (v6746 + v6738)
  t183 = (v6768 + v6101)
  t184 = (v6776 + v6123)
  t185 = (v6816 + v6808)
  t186 = (v6818 + v5917)
  t187 = extract<63:56>(v2048)
  t188 = extract<55:48>(v2048)
  t189 = extract<47:40>(v2048)
  t190 = extract<39:32>(v2048)
  t191 = extract<31:24>(v2048)
  t192 = extract<23:16>(v2048)
  t193 = extract<15:8>(v2048)
  t194 = extract<63:56>(v2050)
  t195 = extract<55:48>(v2050)
  t196 = extract<47:40>(v2050)
  t197 = extract<39:32>(v2050)
  t198 = extract<31:24>(v2050)
  t199 = extract<23:16>(v2050)
  t200 = extract<15:8>(v2050)
  t201 = extract<63:56>(v2054)
  t202 = extract<55:48>(v2054)
  t203 = extract<47:40>(v2054)
  t204 = extract<39:32>(v2054)
  t205 = extract<31:24>(v2054)
  t206 = extract<23:16>(v2054)
  t207 = extract<15:8>(v2054)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2056)
  t216 = extract<55:48>(v2056)
  t217 = extract<47:40>(v2056)
  t218 = extract<39:32>(v2056)
  t219 = extract<31:24>(v2056)
  t220 = extract<23:16>(v2056)
  t221 = extract<15:8>(v2056)
  t222 = extract<63:56>(v2051)
  t223 = extract<55:48>(v2051)
  t224 = extract<47:40>(v2051)
  t225 = extract<39:32>(v2051)
  t226 = extract<31:24>(v2051)
  t227 = extract<23:16>(v2051)
  t228 = extract<15:8>(v2051)
  t229 = extract<63:56>(v2053)
  t230 = extract<55:48>(v2053)
  t231 = extract<47:40>(v2053)
  t232 = extract<39:32>(v2053)
  t233 = extract<31:24>(v2053)
  t234 = extract<23:16>(v2053)
  t235 = extract<15:8>(v2053)
  t236 = extract<63:56>(v2055)
  t237 = extract<55:48>(v2055)
  t238 = extract<47:40>(v2055)
  t239 = extract<39:32>(v2055)
  t240 = extract<31:24>(v2055)
  t241 = extract<23:16>(v2055)
  t242 = extract<15:8>(v2055)
  t243 = extract<63:56>(v2057)
  t244 = extract<55:48>(v2057)
  t245 = extract<47:40>(v2057)
  t246 = extract<39:32>(v2057)
  t247 = extract<31:24>(v2057)
  t248 = extract<23:16>(v2057)
  t249 = extract<15:8>(v2057)
  t250 = extract<63:56>(v2403)
  t251 = extract<55:48>(v2403)
  t252 = extract<47:40>(v2403)
  t253 = extract<39:32>(v2403)
  t254 = extract<31:24>(v2403)
  t255 = extract<23:16>(v2403)
  t256 = extract<15:8>(v2403)
  t257 = extract<63:56>(v2059)
  t258 = extract<55:48>(v2059)
  t259 = extract<47:40>(v2059)
  t260 = extract<39:32>(v2059)
  t261 = extract<31:24>(v2059)
  t262 = extract<23:16>(v2059)
  t263 = extract<15:8>(v2059)
  t264 = extract<63:56>(v2049)
  t265 = extract<55:48>(v2049)
  t266 = extract<47:40>(v2049)
  t267 = extract<39:32>(v2049)
  t268 = extract<31:24>(v2049)
  t269 = extract<23:16>(v2049)
  t270 = extract<15:8>(v2049)
  t271 = extract<63:56>(v2805)
  t272 = extract<55:48>(v2805)
  t273 = extract<47:40>(v2805)
  t274 = extract<39:32>(v2805)
  t275 = extract<31:24>(v2805)
  t276 = extract<23:16>(v2805)
  t277 = extract<15:8>(v2805)
  t278 = extract<63:56>(v2818)
  t279 = extract<55:48>(v2818)
  t280 = extract<47:40>(v2818)
  t281 = extract<39:32>(v2818)
  t282 = extract<31:24>(v2818)
  t283 = extract<23:16>(v2818)
  t284 = extract<15:8>(v2818)
  t285 = extract<63:56>(v2979)
  t286 = extract<55:48>(v2979)
  t287 = extract<47:40>(v2979)
  t288 = extract<39:32>(v2979)
  t289 = extract<31:24>(v2979)
  t290 = extract<23:16>(v2979)
  t291 = extract<15:8>(v2979)
  t292 = extract<63:56>(v3005)
  t293 = extract<55:48>(v3005)
  t294 = extract<47:40>(v3005)
  t295 = extract<39:32>(v3005)
  t296 = extract<31:24>(v3005)
  t297 = extract<23:16>(v3005)
  t298 = extract<15:8>(v3005)
  t299 = extract<63:56>(v3033)
  t300 = extract<55:48>(v3033)
  t301 = extract<47:40>(v3033)
  t302 = extract<39:32>(v3033)
  t303 = extract<31:24>(v3033)
  t304 = extract<23:16>(v3033)
  t305 = extract<15:8>(v3033)
  t306 = extract<63:56>(v3031)
  t307 = extract<55:48>(v3031)
  t308 = extract<47:40>(v3031)
  t309 = extract<39:32>(v3031)
  t310 = extract<31:24>(v3031)
  t311 = extract<23:16>(v3031)
  t312 = extract<15:8>(v3031)
  t313 = (extract<31:0>(v3355) + 0x347edb6)
  t314 = (v3375 - v3384)
  t315 = (v3410 - v3384)
  t316 = extract<31:0>((v3363 + v3408))
  t317 = ((v3362 + extract<31:0>(v3408)) + zext<?>(v3419))
  t318 = (v3428 - 0x1)
  t319 = (v3464 >> 0x19)
  t320 = (v3472 & 0x1)
  t321 = (extract<31:0>(v3495) ^ 0x1)
  t322 = (((0x1 ^ (((v3809 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v3480)) & extract<7:0>(v3502)) ^ extract<7:0>(v3480))))) & extract<7:0>(v3502)) ^ (((v3809 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v3480)) & extract<7:0>(v3502)) ^ extract<7:0>(v3480)))))
  t323 = zext<?>(v3873)
  t324 = (v4809 & 0x1)
  t325 = extract<63:56>(v4853)
  t326 = extract<55:48>(v4853)
  t327 = extract<47:40>(v4853)
  t328 = extract<39:32>(v4853)
  t329 = extract<31:24>(v4852)
  t330 = extract<23:16>(v4852)
  t331 = extract<15:8>(v4852)
  t332 = extract<63:56>(v5020)
  t333 = extract<55:48>(v5020)
  t334 = extract<47:40>(v5020)
  t335 = extract<39:32>(v5020)
  t336 = extract<31:24>(v5020)
  t337 = extract<23:16>(v5020)
  t338 = extract<15:8>(v5020)
  t339 = extract<63:56>(v5324)
  t340 = extract<55:48>(v5324)
  t341 = extract<47:40>(v5324)
  t342 = extract<39:32>(v5324)
  t343 = extract<31:24>(v5324)
  t344 = extract<23:16>(v5324)
  t345 = extract<15:8>(v5324)
  t346 = extract<63:56>(v5917)
  t347 = extract<55:48>(v5917)
  t348 = extract<47:40>(v5917)
  t349 = extract<39:32>(v5917)
  t350 = extract<31:24>(v5917)
  t351 = extract<23:16>(v5917)
  t352 = extract<15:8>(v5917)
  t353 = extract<63:56>(v5793)
  t354 = extract<55:48>(v5793)
  t355 = extract<47:40>(v5793)
  t356 = extract<39:32>(v5793)
  t357 = extract<31:24>(v5793)
  t358 = extract<23:16>(v5793)
  t359 = extract<15:8>(v5793)
  t360 = extract<63:56>(v6157)
  t361 = extract<55:48>(v6157)
  t362 = extract<47:40>(v6157)
  t363 = extract<39:32>(v6157)
  t364 = extract<31:24>(v6157)
  t365 = extract<23:16>(v6157)
  t366 = extract<15:8>(v6157)
  t367 = extract<63:56>(v6215)
  t368 = extract<55:48>(v6215)
  t369 = extract<47:40>(v6215)
  t370 = extract<39:32>(v6215)
  t371 = extract<31:24>(v6215)
  t372 = extract<23:16>(v6215)
  t373 = extract<15:8>(v6215)
  t374 = extract<63:56>(v6353)
  t375 = extract<55:48>(v6353)
  t376 = extract<47:40>(v6353)
  t377 = extract<39:32>(v6353)
  t378 = extract<31:24>(v6353)
  t379 = extract<23:16>(v6353)
  t380 = extract<15:8>(v6353)
  t381 = extract<63:56>(v6388)
  t382 = extract<55:48>(v6388)
  t383 = extract<47:40>(v6388)
  t384 = extract<39:32>(v6388)
  t385 = extract<31:24>(v6388)
  t386 = extract<23:16>(v6388)
  t387 = extract<15:8>(v6388)
  t388 = extract<63:56>(v6623)
  t389 = extract<55:48>(v6623)
  t390 = extract<47:40>(v6623)
  t391 = extract<39:32>(v6623)
  t392 = extract<31:24>(v6623)
  t393 = extract<23:16>(v6623)
  t394 = extract<15:8>(v6623)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413f7ecd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14226a9e4: mov rbp, rsp
    rbp = v2770;

    // 0x14226a9ee: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14226a9f9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14226aa02: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14226aa0e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14226aa16: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14226aa3e: mov r9, rsi
    r9 = v2861;

    // 0x14226aa5b: mov r8, rsi
    r8 = v2893;

    // 0x14226aa65: mov rsi, rax
    rsi = v2899;

    // 0x14226aa78: imul rdi, r8
    rdi = v2919;

    // 0x14226aa7c: mov r10, r8
    r10 = v2895;

    // 0x14226aaa3: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14226aab2: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14226aabe: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14226aacd: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14226aad9: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14226aae1: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14226ab0b: mov rcx, rax
    rcx = v2899;

    // 0x14226ab1e: imul rdi, r10
    rdi = v3080;

    // 0x14226ab8b: mov rax, r9
    rax = v2863;

    // 0x14226ab8e: or rax, r10
    rax = v3181;

    // 0x14226ab91: imul rsi, rax
    rsi = v3210;

    // 0x14226abf2: mov rcx, rdi
    rcx = v3260;

    // 0x14226ac00: imul r9, r8
    r9 = t1;

    // 0x14226ac04: mov rax, r9
    rax = v3349;

    // 0x14226ac07: shr rax, 0x26
    rax = t2;

    // 0x14226ac0b: add eax, ecx
    rax = t3;

    // 0x14226ac17: mov r11, rdi
    r11 = v3260;

    // 0x14226ac1d: lea rcx, [r9 + rdi]
    rcx = t4;

    // 0x14226ac21: and rcx, r10
    rcx = t5;

    // 0x14226ac29: lea r9, [r9 + rdi - 1]
    r9 = t6;

    // 0x14226ac2e: seta bl
    rbx = t7;

    // 0x14226ac31: and r9, r10
    r9 = t8;

    // 0x14226ac37: lea esi, [rax + rbx]
    rsi = t9;

    // 0x14226ac3a: adc eax, ebx
    rax = t10;

    // 0x14226ac53: add r9, r8
    r9 = t11;

    // 0x14226ac56: add r9, r10
    r9 = t12;

    // 0x14226ac59: dec eax
    rax = t13;

    // 0x14226ac5b: shr eax, 0x19
    rax = t14;

    // 0x14226ac5e: and eax, 1
    rax = t15;

    // 0x14226ac65: shr r9, 0x3f
    r9 = t16;

    // 0x14226ac69: xor r9d, edi
    r9 = t17;

    // 0x14226ac6e: xor bl, al
    rbx = t18;

    // 0x14226ac70: and bl, r9b
    rbx = t19;

    // 0x14226ac73: xor bl, al
    rbx = t20;

    // 0x14226ac75: shl rsi, 0x26
    rsi = t21;

    // 0x14226ac79: or rsi, rcx
    rsi = t22;

    // 0x14226ac86: mov r15, rsi
    r15 = v3540;

    // 0x14226ac89: xor r15, r10
    r15 = t23;

    // 0x14226ac8c: imul r15, r10
    r15 = t24;

    // 0x14226ac90: mov rcx, r15
    rcx = v3558;

    // 0x14226ac93: shr rcx, 0x3c
    rcx = t25;

    // 0x14226ac97: mov rax, r15
    rax = v3558;

    // 0x14226ac9a: shr rax, 0x20
    rax = t26;

    // 0x14226ac9e: shr rax, cl
    rax = t27;

    // 0x14226acab: mov rdx, rsi
    rdx = v3540;

    // 0x14226acae: xor rdx, r8
    rdx = t28;

    // 0x14226acb1: imul rdx, r8
    rdx = t29;

    // 0x14226acb5: mov rcx, rdx
    rcx = v3598;

    // 0x14226acb8: shr rcx, 0x3c
    rcx = t30;

    // 0x14226acbc: mov r11, rdx
    r11 = v3598;

    // 0x14226acbf: shr r11, 0x20
    r11 = t31;

    // 0x14226acc3: shr r11, cl
    r11 = t32;

    // 0x14226acc6: xor rax, r15
    rax = t33;

    // 0x14226acc9: imul rax, r10
    rax = t34;

    // 0x14226accd: xor r11, rdx
    r11 = t35;

    // 0x14226acd0: imul r11, r8
    r11 = t36;

    // 0x14226acd4: xor r11, rax
    r11 = t37;

    // 0x14226ace1: xor rdx, r11
    rdx = t38;

    // 0x14226acee: mov r10, rsi
    r10 = v3540;

    // 0x14226acf1: xor r10, r8
    r10 = t39;

    // 0x14226acf4: imul r10, r8
    r10 = t40;

    // 0x14226acf8: mov rcx, r10
    rcx = v3676;

    // 0x14226acfb: shr rcx, 0x3c
    rcx = t41;

    // 0x14226acff: mov r11, r10
    r11 = v3676;

    // 0x14226ad02: shr r11, 0x20
    r11 = t42;

    // 0x14226ad06: shr r11, cl
    r11 = t43;

    // 0x14226ad09: xor r11, r10
    r11 = t44;

    // 0x14226ad0c: imul r11, r8
    r11 = t45;

    // 0x14226ad10: xor r11, rax
    r11 = t46;

    // 0x14226ad1d: xor r8, r11
    r8 = t47;

    // 0x14226ad20: or r8, rdx
    r8 = t48;

    // 0x14226ad2d: xor rsi, rdx
    rsi = t49;

    // 0x14226ad30: imul rsi, rdx
    rsi = t50;

    // 0x14226ad34: mov rcx, rsi
    rcx = v3748;

    // 0x14226ad37: shr rcx, 0x3c
    rcx = t51;

    // 0x14226ad3b: mov r10, rsi
    r10 = v3748;

    // 0x14226ad3e: shr r10, 0x20
    r10 = t52;

    // 0x14226ad42: shr r10, cl
    r10 = t53;

    // 0x14226ad45: xor r10, rsi
    r10 = t54;

    // 0x14226ad48: imul r10, rdx
    r10 = t55;

    // 0x14226ad4c: xor r10, rax
    r10 = t56;

    // 0x14226ad59: xor rax, r10
    rax = t57;

    // 0x14226ad5c: or rax, r8
    rax = t58;

    // 0x14226ad5f: not bl
    rbx = t59;

    // 0x14226ad61: setne al
    rax = t60;

    // 0x14226ad64: and al, bl
    rax = t61;

    // 0x14226ad66: xor dil, al
    rdi = t62;

    // 0x14226ad69: and dil, r9b
    rdi = t63;

    // 0x14226ad6c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2831;

    // 0x14226ad87: xor dil, al
    rdi = t64;

    // 0x14226ad8a: movzx r12d, dil
    r12 = t65;

    // 0x14226ad8e: imul r14, r12
    r14 = t66;

    // 0x14226ad92: add rdx, r14
    rdx = t67;

    // 0x14226ada2: mov r9, qword ptr [rbp - 0x10]
    r9 = v2992;

    // 0x14226ada6: mov rcx, r9
    rcx = v3898;

    // 0x14226adac: mov rdi, rsi
    rdi = v3838;

    // 0x14226adb2: mov r15, qword ptr [rbp - 0x28]
    r15 = v2895;

    // 0x14226adb6: imul rdx, r15
    rdx = v3881;

    // 0x14226adba: sub rcx, rdx
    rcx = t68;

    // 0x14226adc7: add rsi, rcx
    rsi = t69;

    // 0x14226adca: imul rsi, qword ptr [rbp - 8]
    rsi = v3936;

    // 0x14226adcf: add rsi, rdx
    rsi = t70;

    // 0x14226ade4: mov r8, rcx
    r8 = v3973;

    // 0x14226adf7: mov rax, rdi
    rax = v3910;

    // 0x14226ae0a: mov rax, qword ptr [rbp - 0x18]
    rax = v3151;

    // 0x14226ae0e: or rax, r8
    rax = v3975;

    // 0x14226ae11: mov rdi, r8
    rdi = v3975;

    // 0x14226ae1c: add rax, rcx
    rax = v3986;

    // 0x14226ae29: mov r11, qword ptr [rbp - 0x38]
    r11 = v3018;

    // 0x14226ae2d: mov rdx, r11
    rdx = v4050;

    // 0x14226ae30: xor rdx, r8
    rdx = v4048;

    // 0x14226ae37: mov rcx, rdx
    rcx = v4061;

    // 0x14226ae3e: mov r9, rdx
    r9 = v4061;

    // 0x14226ae4b: mov rbx, r9
    rbx = v4090;

    // 0x14226ae58: mov r10, r11
    r10 = v4050;

    // 0x14226ae5b: mov r14, r11
    r14 = v4050;

    // 0x14226ae5e: xor r10, r9
    r10 = v4099;

    // 0x14226ae65: mov rcx, r10
    rcx = v4112;

    // 0x14226ae6c: mov rdx, r10
    rdx = v4112;

    // 0x14226ae8b: mov r9, r11
    r9 = v4050;

    // 0x14226ae8e: xor r9, r8
    r9 = v4156;

    // 0x14226ae95: mov rcx, r9
    rcx = v4167;

    // 0x14226ae9c: mov r11, r9
    r11 = v4167;

    // 0x14226aec7: mov r9, r14
    r9 = v4103;

    // 0x14226aeca: xor r9, r8
    r9 = v4223;

    // 0x14226aed1: mov rcx, r9
    rcx = v4234;

    // 0x14226aed8: mov r11, r9
    r11 = v4234;

    // 0x14226aef9: lea r11, [rsi + rbp]
    r11 = t71;

    // 0x14226aefd: add r11, -0x60
    r11 = t72;

    // 0x14226af01: neg rsi
    rsi = t73;

    // 0x14226af3e: mov r10, r14
    r10 = v4103;

    // 0x14226af41: xor r10, rsi
    r10 = v4369;

    // 0x14226af48: mov rcx, r10
    rcx = v4380;

    // 0x14226af4f: mov r11, r10
    r11 = v4380;

    // 0x14226af9b: mov r10, r15
    r10 = v3920;

    // 0x14226afa8: sub rcx, r8
    rcx = v4498;

    // 0x14226afab: imul rcx, rax
    rcx = v4500;

    // 0x14226afaf: add rcx, r8
    rcx = v4508;

    // 0x14226afb2: mov rdi, rcx
    rdi = v4512;

    // 0x14226afbf: mov rsi, r14
    rsi = v4103;

    // 0x14226afc2: xor rsi, rdx
    rsi = v4522;

    // 0x14226afc9: mov rcx, rsi
    rcx = v4533;

    // 0x14226afd0: mov rax, rsi
    rax = v4533;

    // 0x14226afe4: mov r9, r14
    r9 = v4103;

    // 0x14226afe7: xor r9, r8
    r9 = v4562;

    // 0x14226afee: mov rcx, r9
    rcx = v4573;

    // 0x14226aff5: mov r11, r9
    r11 = v4573;

    // 0x14226b027: mov r8, r14
    r8 = v4103;

    // 0x14226b02a: xor r8, rsi
    r8 = v4640;

    // 0x14226b031: mov rcx, r8
    rcx = v4651;

    // 0x14226b038: mov r9, r8
    r9 = v4651;

    // 0x14226b063: mov r9, r14
    r9 = v4103;

    // 0x14226b066: xor r9, r8
    r9 = v4707;

    // 0x14226b06d: mov rcx, r9
    rcx = v4718;

    // 0x14226b074: mov r11, r9
    r11 = v4718;

    // 0x14226b0a5: mov rbx, rdi
    rbx = v4520;

    // 0x14226b0ae: or r12b, al
    r12 = t74;

    // 0x14226b0b1: movzx edi, r12b
    rdi = t75;

    // 0x14226b0bf: mov rsi, r14
    rsi = v4103;

    // 0x14226b0c2: xor rsi, rdx
    rsi = v4812;

    // 0x14226b0c9: mov rcx, rsi
    rcx = v4823;

    // 0x14226b0d0: mov rax, rsi
    rax = v4823;

    // 0x14226b0da: and edi, r10d
    rdi = t76;

    // 0x14226b0dd: mov r9, rdi
    r9 = v4853;

    // 0x14226b0f5: mov rsi, r14
    rsi = v4103;

    // 0x14226b0f8: xor rsi, rdx
    rsi = v4884;

    // 0x14226b0ff: mov rcx, rsi
    rcx = v4895;

    // 0x14226b106: mov rdi, rsi
    rdi = v4895;

    // 0x14226b131: mov rdi, r14
    rdi = v4103;

    // 0x14226b134: xor rdi, rsi
    rdi = v4951;

    // 0x14226b13b: mov rcx, rdi
    rcx = v4962;

    // 0x14226b142: mov r8, rdi
    r8 = v4962;

    // 0x14226b163: mov rdi, r11
    rdi = v4783;

    // 0x14226b166: imul rdi, r9
    rdi = t77;

    // 0x14226b16d: mov r9, qword ptr [rbp - 8]
    r9 = v3181;

    // 0x14226b174: lea r11, [rbx + rdi]
    r11 = t78;

    // 0x14226b17c: mov r10, rdi
    r10 = v5020;

    // 0x14226b18d: sub r15, r11
    r15 = t79;

    // 0x14226b190: neg r11
    r11 = t80;

    // 0x14226b19e: imul r15, rsi
    r15 = v5063;

    // 0x14226b1b2: mov rdi, r14
    rdi = v4103;

    // 0x14226b1b5: xor rdi, rsi
    rdi = v5105;

    // 0x14226b1bc: mov rcx, rdi
    rcx = v5116;

    // 0x14226b1c3: mov r8, rdi
    r8 = v5116;

    // 0x14226b1ed: mov r9, rsi
    r9 = v5187;

    // 0x14226b1fa: mov rdi, r14
    rdi = v4103;

    // 0x14226b1fd: xor rdi, rsi
    rdi = v5191;

    // 0x14226b204: mov rcx, rdi
    rcx = v5202;

    // 0x14226b20b: mov r8, rdi
    r8 = v5202;

    // 0x14226b21b: mov rcx, r9
    rcx = v5233;

    // 0x14226b22c: mov rax, r8
    rax = v5253;

    // 0x14226b232: sub rax, r10
    rax = t81;

    // 0x14226b235: sub rax, r15
    rax = t82;

    // 0x14226b242: add r9, rax
    r9 = t83;

    // 0x14226b249: mov r14, rcx
    r14 = v5240;

    // 0x14226b250: lea rax, [r15 + r9]
    rax = v5092;

    // 0x14226b258: sub r11, rax
    r11 = t84;

    // 0x14226b265: add r8, r11
    r8 = t85;

    // 0x14226b272: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2818;

    // 0x14226b279: mov rsi, r10
    rsi = v5357;

    // 0x14226b27c: xor rsi, r11
    rsi = t86;

    // 0x14226b27f: imul rsi, r11
    rsi = t87;

    // 0x14226b283: mov rcx, rsi
    rcx = v5368;

    // 0x14226b286: shr rcx, 0x3c
    rcx = t88;

    // 0x14226b28a: mov rax, rsi
    rax = v5368;

    // 0x14226b28d: shr rax, 0x20
    rax = t89;

    // 0x14226b291: shr rax, cl
    rax = t90;

    // 0x14226b29e: mov rdx, r10
    rdx = v5357;

    // 0x14226b2a1: xor rdx, r12
    rdx = t91;

    // 0x14226b2a4: imul rdx, r12
    rdx = t92;

    // 0x14226b2a8: mov rcx, rdx
    rcx = v5408;

    // 0x14226b2ab: shr rcx, 0x3c
    rcx = t93;

    // 0x14226b2af: mov rdi, rdx
    rdi = v5408;

    // 0x14226b2b2: shr rdi, 0x20
    rdi = t94;

    // 0x14226b2b6: shr rdi, cl
    rdi = t95;

    // 0x14226b2b9: xor rax, rsi
    rax = t96;

    // 0x14226b2bc: imul rax, r11
    rax = t97;

    // 0x14226b2c0: xor rdi, rdx
    rdi = t98;

    // 0x14226b2c3: imul rdi, r12
    rdi = t99;

    // 0x14226b2c7: xor rax, rdi
    rax = t100;

    // 0x14226b2d4: xor r11, rax
    r11 = t101;

    // 0x14226b2e1: mov rdx, r10
    rdx = v5357;

    // 0x14226b2e4: xor rdx, rax
    rdx = t102;

    // 0x14226b2e7: imul rdx, rax
    rdx = t103;

    // 0x14226b2eb: mov rcx, rdx
    rcx = v5486;

    // 0x14226b2ee: shr rcx, 0x3c
    rcx = t104;

    // 0x14226b2f2: mov rsi, rdx
    rsi = v5486;

    // 0x14226b2f5: shr rsi, 0x20
    rsi = t105;

    // 0x14226b2f9: shr rsi, cl
    rsi = t106;

    // 0x14226b2fc: xor rsi, rdx
    rsi = t107;

    // 0x14226b2ff: imul rsi, rax
    rsi = t108;

    // 0x14226b303: xor rsi, rdi
    rsi = t109;

    // 0x14226b310: xor rax, rsi
    rax = t110;

    // 0x14226b31d: mov rsi, r10
    rsi = v5357;

    // 0x14226b320: xor rsi, rdx
    rsi = t111;

    // 0x14226b323: imul rsi, rdx
    rsi = t112;

    // 0x14226b327: mov rcx, rsi
    rcx = v5553;

    // 0x14226b32a: shr rcx, 0x3c
    rcx = t113;

    // 0x14226b32e: mov r12, rsi
    r12 = v5553;

    // 0x14226b331: shr r12, 0x20
    r12 = t114;

    // 0x14226b335: shr r12, cl
    r12 = t115;

    // 0x14226b338: or rax, r11
    rax = t116;

    // 0x14226b33b: xor r12, rsi
    r12 = t117;

    // 0x14226b33e: imul r12, rdx
    r12 = t118;

    // 0x14226b342: xor r12, rdi
    r12 = t119;

    // 0x14226b34f: xor rcx, r12
    rcx = t120;

    // 0x14226b352: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3975;

    // 0x14226b366: or rcx, rax
    rcx = t121;

    // 0x14226b36e: sete al
    rax = t122;

    // 0x14226b373: mov r12, rax
    r12 = v5655;

    // 0x14226b376: mov r11, qword ptr [rbp - 0x30]
    r11 = v2805;

    // 0x14226b37a: sub r11, r10
    r11 = t123;

    // 0x14226b387: mov rdx, r10
    rdx = v5357;

    // 0x14226b38a: xor rdx, rsi
    rdx = t124;

    // 0x14226b38d: imul rdx, rsi
    rdx = t125;

    // 0x14226b391: mov rcx, rdx
    rcx = v5685;

    // 0x14226b394: shr rcx, 0x3c
    rcx = t126;

    // 0x14226b398: mov rax, rdx
    rax = v5685;

    // 0x14226b39b: shr rax, 0x20
    rax = t127;

    // 0x14226b39f: shr rax, cl
    rax = t128;

    // 0x14226b3ac: mov r13, r12
    r13 = v5662;

    // 0x14226b3b3: or r12, rbx
    r12 = v5627;

    // 0x14226b3b6: mov rbx, r12
    rbx = v5738;

    // 0x14226b3bd: mov r12, qword ptr [rbp - 0x18]
    r12 = v3151;

    // 0x14226b3c1: or r12, rcx
    r12 = v5718;

    // 0x14226b3c4: or r12, r14
    r12 = v5311;

    // 0x14226b3c7: or r12, rbx
    r12 = v5745;

    // 0x14226b3ce: add r12, r10
    r12 = v5357;

    // 0x14226b3d1: mov r10, r12
    r10 = v5785;

    // 0x14226b3d4: xor rax, rdx
    rax = t129;

    // 0x14226b3d7: imul rax, rsi
    rax = t130;

    // 0x14226b3db: xor rax, rdi
    rax = t131;

    // 0x14226b3de: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4791;

    // 0x14226b3e2: sub rax, rsi
    rax = t132;

    // 0x14226b3e5: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5020;

    // 0x14226b3e9: sub rax, rdi
    rax = t133;

    // 0x14226b3ec: sub rax, r15
    rax = t134;

    // 0x14226b3ef: sub rax, r9
    rax = v5833;

    // 0x14226b3f2: sub rax, r8
    rax = v5841;

    // 0x14226b3ff: add rdx, rax
    rdx = t135;

    // 0x14226b402: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2792;

    // 0x14226b409: mov rax, rsi
    rax = v5813;

    // 0x14226b40f: add rax, rdi
    rax = t136;

    // 0x14226b412: add rax, qword ptr [rbp - 0x68]
    rax = t137;

    // 0x14226b416: add rax, r8
    rax = v5887;

    // 0x14226b427: add rax, rsi
    rax = t138;

    // 0x14226b42a: add rax, rdx
    rax = v5909;

    // 0x14226b431: mov r13, qword ptr [rbp - 0x50]
    r13 = v2673;

    // 0x14226b447: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2979;

    // 0x14226b44e: imul rax, rbx
    rax = t139;

    // 0x14226b45c: add rdx, rax
    rdx = t140;

    // 0x14226b45f: mov r9, qword ptr [rbp - 0x40]
    r9 = v4478;

    // 0x14226b463: imul rdx, r9
    rdx = v5970;

    // 0x14226b471: imul rsi, rbx
    rsi = t141;

    // 0x14226b475: sub rsi, rdx
    rsi = t142;

    // 0x14226b482: add r8, rsi
    r8 = t143;

    // 0x14226b485: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4853;

    // 0x14226b489: imul r8, rsi
    r8 = t144;

    // 0x14226b48d: add r8, rdx
    r8 = t145;

    // 0x14226b490: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2861;

    // 0x14226b497: or r15, rcx
    r15 = v5718;

    // 0x14226b49a: add rbx, r8
    rbx = t146;

    // 0x14226b49d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5079;

    // 0x14226b4a4: or r15, rcx
    r15 = v6039;

    // 0x14226b4b1: mov r14, qword ptr [rbp - 0x48]
    r14 = v4454;

    // 0x14226b4c3: add rdx, rdi
    rdx = v6056;

    // 0x14226b4c6: imul rdx, r9
    rdx = v6058;

    // 0x14226b4de: mov rdx, rsi
    rdx = v6008;

    // 0x14226b4e1: imul r11, rsi
    r11 = t147;

    // 0x14226b4e5: sub rdi, r11
    rdi = t148;

    // 0x14226b4f2: add r10, rdi
    r10 = t149;

    // 0x14226b4f5: imul r10, rcx
    r10 = v6115;

    // 0x14226b4f9: mov rsi, qword ptr [rbp - 8]
    rsi = v5240;

    // 0x14226b4fd: or rcx, rsi
    rcx = v6039;

    // 0x14226b500: mov rax, qword ptr [rbp - 0x30]
    rax = v5738;

    // 0x14226b504: or rcx, rax
    rcx = v6129;

    // 0x14226b507: neg r8
    r8 = t150;

    // 0x14226b50a: imul r8, rcx
    r8 = v6145;

    // 0x14226b50e: add r8, rbx
    r8 = t151;

    // 0x14226b518: or r15, rsi
    r15 = v6041;

    // 0x14226b51b: or r15, rax
    r15 = v6176;

    // 0x14226b51e: or r15, rdx
    r15 = t152;

    // 0x14226b521: mov r8, rdx
    r8 = v6099;

    // 0x14226b52e: imul rax, r15
    rax = t153;

    // 0x14226b53c: add rsi, rax
    rsi = t154;

    // 0x14226b53f: imul rsi, qword ptr [rbp - 0xc8]
    rsi = t155;

    // 0x14226b558: imul rax, r15
    rax = t156;

    // 0x14226b566: add rsi, rax
    rsi = t157;

    // 0x14226b57f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3031;

    // 0x14226b586: mov rsi, rdx
    rsi = v6263;

    // 0x14226b589: imul rsi, rax
    rsi = t158;

    // 0x14226b58d: add rax, rsi
    rax = t159;

    // 0x14226b590: inc rax
    rax = t160;

    // 0x14226b593: imul rax, r9
    rax = v6279;

    // 0x14226b5a1: mov rbx, rdx
    rbx = v6263;

    // 0x14226b5a4: imul rbx, rsi
    rbx = t161;

    // 0x14226b5a8: sub rbx, rax
    rbx = t162;

    // 0x14226b5ab: add rsi, rbx
    rsi = t163;

    // 0x14226b5ae: inc rsi
    rsi = t164;

    // 0x14226b5b1: imul rsi, r8
    rsi = t165;

    // 0x14226b5b5: add rsi, rax
    rsi = t166;

    // 0x14226b5b8: add rdx, rsi
    rdx = t167;

    // 0x14226b5bb: neg rsi
    rsi = t168;

    // 0x14226b5be: imul rsi, rcx
    rsi = v6341;

    // 0x14226b5c2: add rsi, rdx
    rsi = t169;

    // 0x14226b5cc: mov rax, qword ptr [rbp - 0xd0]
    rax = v3033;

    // 0x14226b5d3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4354;

    // 0x14226b5da: sub rax, rcx
    rax = v6372;

    // 0x14226b5dd: imul rax, r15
    rax = t170;

    // 0x14226b5e1: add rax, rcx
    rax = v6384;

    // 0x14226b5f5: mov r15, r12
    r15 = v5867;

    // 0x14226b610: sub rbx, rsi
    rbx = v6431;

    // 0x14226b613: imul rbx, r9
    rbx = v6433;

    // 0x14226b631: sub r15, rsi
    r15 = v6409;

    // 0x14226b634: mov r12, r15
    r12 = v6465;

    // 0x14226b647: imul r13, r8
    r13 = t171;

    // 0x14226b64b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5253;

    // 0x14226b655: sub rdx, r13
    rdx = t172;

    // 0x14226b662: add r12, rdx
    r12 = t173;

    // 0x14226b665: mov r9, qword ptr [rbp - 8]
    r9 = v5240;

    // 0x14226b66d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2831;

    // 0x14226b677: sub r15, r13
    r15 = t174;

    // 0x14226b67a: sub r15, r12
    r15 = v6557;

    // 0x14226b687: add r14, r15
    r14 = t175;

    // 0x14226b68a: add rbx, rsi
    rbx = v6441;

    // 0x14226b68d: add rbx, r13
    rbx = t176;

    // 0x14226b690: add rbx, r12
    rbx = v6591;

    // 0x14226b69d: add rsi, rbx
    rsi = t177;

    // 0x14226b6a0: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5627;

    // 0x14226b6a8: add rsi, r14
    rsi = v6609;

    // 0x14226b6ab: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x14226b6b7: imul rax, qword ptr [rbp - 0x40]
    rax = v6447;

    // 0x14226b6e8: sub rdi, r10
    rdi = t178;

    // 0x14226b6f5: add rcx, rdi
    rcx = t179;

    // 0x14226b6f8: add rcx, 0xaaf29
    rcx = t180;

    // 0x14226b703: sub rdi, rcx
    rdi = v6686;

    // 0x14226b710: add rsi, rdi
    rsi = t181;

    // 0x14226b717: sub rdi, rsi
    rdi = v6716;

    // 0x14226b724: add rbx, rdi
    rbx = t182;

    // 0x14226b72c: add rax, rdx
    rax = v6539;

    // 0x14226b733: add rax, r11
    rax = t183;

    // 0x14226b736: add rax, r10
    rax = t184;

    // 0x14226b739: add rax, rcx
    rax = v6784;

    // 0x14226b73c: add rax, rsi
    rax = v6792;

    // 0x14226b73f: add rax, rbx
    rax = v6800;

    // 0x14226b74c: add rcx, rax
    rcx = t185;

    // 0x14226b74f: add rcx, qword ptr [rbp - 0x10]
    rcx = t186;

    // 0x14226b75a: pop rbp
    rbp = v2057;

    // 0x1403be10d: mov rsp, r12
    rsp = v6631;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5793;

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
    rsi = v6157;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6215;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6246;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6353;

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
    rdx = v6388;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403be11d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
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
    *(uint8_t*)0x7fff001fee77 = t194;
    *(uint8_t*)0x7fff001fee76 = t195;
    *(uint8_t*)0x7fff001fee75 = t196;
    *(uint8_t*)0x7fff001fee74 = t197;
    *(uint8_t*)0x7fff001fee73 = t198;
    *(uint8_t*)0x7fff001fee72 = t199;
    *(uint8_t*)0x7fff001fee71 = t200;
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
    *(uint8_t*)0x7fff001fee97 = t201;
    *(uint8_t*)0x7fff001fee96 = t202;
    *(uint8_t*)0x7fff001fee95 = t203;
    *(uint8_t*)0x7fff001fee94 = t204;
    *(uint8_t*)0x7fff001fee93 = t205;
    *(uint8_t*)0x7fff001fee92 = t206;
    *(uint8_t*)0x7fff001fee91 = t207;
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
    *(uint8_t*)0x7fff001feecf = t208;
    *(uint8_t*)0x7fff001feece = t209;
    *(uint8_t*)0x7fff001feecd = t210;
    *(uint8_t*)0x7fff001feecc = t211;
    *(uint8_t*)0x7fff001feecb = t212;
    *(uint8_t*)0x7fff001feeca = t213;
    *(uint8_t*)0x7fff001feec9 = t214;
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
    *(uint8_t*)0x7fff001fee27 = t215;
    *(uint8_t*)0x7fff001fee26 = t216;
    *(uint8_t*)0x7fff001fee25 = t217;
    *(uint8_t*)0x7fff001fee24 = t218;
    *(uint8_t*)0x7fff001fee23 = t219;
    *(uint8_t*)0x7fff001fee22 = t220;
    *(uint8_t*)0x7fff001fee21 = t221;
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
    *(uint8_t*)0x7fff001fef2f = t222;
    *(uint8_t*)0x7fff001fef2e = t223;
    *(uint8_t*)0x7fff001fef2d = t224;
    *(uint8_t*)0x7fff001fef2c = t225;
    *(uint8_t*)0x7fff001fef2b = t226;
    *(uint8_t*)0x7fff001fef2a = t227;
    *(uint8_t*)0x7fff001fef29 = t228;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t229;
    *(uint8_t*)0x7fff001fef3e = t230;
    *(uint8_t*)0x7fff001fef3d = t231;
    *(uint8_t*)0x7fff001fef3c = t232;
    *(uint8_t*)0x7fff001fef3b = t233;
    *(uint8_t*)0x7fff001fef3a = t234;
    *(uint8_t*)0x7fff001fef39 = t235;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t236;
    *(uint8_t*)0x7fff001fef46 = t237;
    *(uint8_t*)0x7fff001fef45 = t238;
    *(uint8_t*)0x7fff001fef44 = t239;
    *(uint8_t*)0x7fff001fef43 = t240;
    *(uint8_t*)0x7fff001fef42 = t241;
    *(uint8_t*)0x7fff001fef41 = t242;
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
    *(uint8_t*)0x7fff001fef67 = t243;
    *(uint8_t*)0x7fff001fef66 = t244;
    *(uint8_t*)0x7fff001fef65 = t245;
    *(uint8_t*)0x7fff001fef64 = t246;
    *(uint8_t*)0x7fff001fef63 = t247;
    *(uint8_t*)0x7fff001fef62 = t248;
    *(uint8_t*)0x7fff001fef61 = t249;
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
    *(uint8_t*)0x7fff001fef97 = t250;
    *(uint8_t*)0x7fff001fef96 = t251;
    *(uint8_t*)0x7fff001fef95 = t252;
    *(uint8_t*)0x7fff001fef94 = t253;
    *(uint8_t*)0x7fff001fef93 = t254;
    *(uint8_t*)0x7fff001fef92 = t255;
    *(uint8_t*)0x7fff001fef91 = t256;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t257;
    *(uint8_t*)0x7fff001fef9e = t258;
    *(uint8_t*)0x7fff001fef9d = t259;
    *(uint8_t*)0x7fff001fef9c = t260;
    *(uint8_t*)0x7fff001fef9b = t261;
    *(uint8_t*)0x7fff001fef9a = t262;
    *(uint8_t*)0x7fff001fef99 = t263;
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
    *(uint8_t*)0x7fff001fefb7 = t264;
    *(uint8_t*)0x7fff001fefb6 = t265;
    *(uint8_t*)0x7fff001fefb5 = t266;
    *(uint8_t*)0x7fff001fefb4 = t267;
    *(uint8_t*)0x7fff001fefb3 = t268;
    *(uint8_t*)0x7fff001fefb2 = t269;
    *(uint8_t*)0x7fff001fefb1 = t270;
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

    // 0x14046bd30: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413f7ede: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413f7eef: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14226a9e3: push rbp
    *(uint8_t*)0x7fff001fee37 = t243;
    *(uint8_t*)0x7fff001fee36 = t244;
    *(uint8_t*)0x7fff001fee35 = t245;
    *(uint8_t*)0x7fff001fee34 = t246;
    *(uint8_t*)0x7fff001fee33 = t247;
    *(uint8_t*)0x7fff001fee32 = t248;
    *(uint8_t*)0x7fff001fee31 = t249;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14226a9f2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xea;
    *(uint8_t*)0x7fff001fed7e = 0x72;
    *(uint8_t*)0x7fff001fed7d = 0x31;
    *(uint8_t*)0x7fff001fed7c = 0xdd;
    *(uint8_t*)0x7fff001fed7b = 0xc0;
    *(uint8_t*)0x7fff001fed7a = 0x23;
    *(uint8_t*)0x7fff001fed79 = 0xc7;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14226a9fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t271;
    *(uint8_t*)0x7fff001fee06 = t272;
    *(uint8_t*)0x7fff001fee05 = t273;
    *(uint8_t*)0x7fff001fee04 = t274;
    *(uint8_t*)0x7fff001fee03 = t275;
    *(uint8_t*)0x7fff001fee02 = t276;
    *(uint8_t*)0x7fff001fee01 = t277;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x14226aa07: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t278;
    *(uint8_t*)0x7fff001fed96 = t279;
    *(uint8_t*)0x7fff001fed95 = t280;
    *(uint8_t*)0x7fff001fed94 = t281;
    *(uint8_t*)0x7fff001fed93 = t282;
    *(uint8_t*)0x7fff001fed92 = t283;
    *(uint8_t*)0x7fff001fed91 = t284;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x14226aa37: cmp r13, rax
    *(bytes<0>*)<sym> = 0x23ff5271b43f3c43;

    // 0x14226aa41: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2861;

    // 0x14226aa54: cmp r13, rax
    *(bytes<0>*)<sym> = 0x23ff5271b43f3c44;

    // 0x14226aa7f: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2895;

    // 0x14226aaab: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t285;
    *(uint8_t*)0x7fff001fed86 = t286;
    *(uint8_t*)0x7fff001fed85 = t287;
    *(uint8_t*)0x7fff001fed84 = t288;
    *(uint8_t*)0x7fff001fed83 = t289;
    *(uint8_t*)0x7fff001fed82 = t290;
    *(uint8_t*)0x7fff001fed81 = t291;
    *(uint64_t*)0x7fff001fed80 = v2979;

    // 0x14226aaba: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2992;

    // 0x14226aac6: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t292;
    *(uint8_t*)0x7fff001fed6e = t293;
    *(uint8_t*)0x7fff001fed6d = t294;
    *(uint8_t*)0x7fff001fed6c = t295;
    *(uint8_t*)0x7fff001fed6b = t296;
    *(uint8_t*)0x7fff001fed6a = t297;
    *(uint8_t*)0x7fff001fed69 = t298;
    *(uint64_t*)0x7fff001fed68 = v3005;

    // 0x14226aad5: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3018;

    // 0x14226aae9: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t299;
    *(uint8_t*)0x7fff001fed66 = t300;
    *(uint8_t*)0x7fff001fed65 = t301;
    *(uint8_t*)0x7fff001fed64 = t302;
    *(uint8_t*)0x7fff001fed63 = t303;
    *(uint8_t*)0x7fff001fed62 = t304;
    *(uint8_t*)0x7fff001fed61 = t305;
    *(uint64_t*)0x7fff001fed60 = v3033;

    // 0x14226aafa: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xd1;
    *(uint8_t*)0x7fff001fedd6 = 0xfb;
    *(uint8_t*)0x7fff001fedd5 = 0x6d;
    *(uint8_t*)0x7fff001fedd4 = 0x88;
    *(uint8_t*)0x7fff001fedd3 = 0xd0;
    *(uint8_t*)0x7fff001fedd2 = 0x78;
    *(uint8_t*)0x7fff001fedd1 = 0x54;
    *(uint64_t*)0x7fff001fedd0 = v2971;

    // 0x14226ab4b: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x1096a1866d7fe665;

    // 0x14226ab52: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3151;

    // 0x14226ab63: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x1096a1866d7fe666;

    // 0x14226ab6a: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3181;

    // 0x14226ab95: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x14226abad: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14226abf9: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t306;
    *(uint8_t*)0x7fff001fed76 = t307;
    *(uint8_t*)0x7fff001fed75 = t308;
    *(uint8_t*)0x7fff001fed74 = t309;
    *(uint8_t*)0x7fff001fed73 = t310;
    *(uint8_t*)0x7fff001fed72 = t311;
    *(uint8_t*)0x7fff001fed71 = t312;
    *(uint64_t*)0x7fff001fed70 = v3031;

    // 0x14226ac0b: add eax, ecx
    *(bytes<0>*)<sym> = t313;

    // 0x14226ac26: cmp r11, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x14226ac34: cmp r9, rcx
    *(bytes<0>*)<sym> = t315;

    // 0x14226ac37: lea esi, [rax + rbx]
    *(bytes<0>*)<sym> = t316;

    // 0x14226ac3a: adc eax, ebx
    *(bytes<0>*)<sym> = t317;

    // 0x14226ac59: dec eax
    *(bytes<0>*)<sym> = t318;

    // 0x14226ac5b: shr eax, 0x19
    *(bytes<0>*)<sym> = t319;

    // 0x14226ac5e: and eax, 1
    *(bytes<0>*)<sym> = t320;

    // 0x14226ac69: xor r9d, edi
    *(bytes<0>*)<sym> = t321;

    // 0x14226ad8a: movzx r12d, dil
    *(bytes<0>*)<sym> = t322;
    *(bytes<0>*)<sym> = t323;

    // 0x14226adde: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf736a7ee1685204c;

    // 0x14226ae14: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3975;

    // 0x14226af0b: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0xe2;
    *(uint8_t*)0x7fff001fed9e = 0xb3;
    *(uint8_t*)0x7fff001fed9d = 0x39;
    *(uint8_t*)0x7fff001fed9c = 0xc;
    *(uint8_t*)0x7fff001fed9b = 0x99;
    *(uint8_t*)0x7fff001fed9a = 0xf4;
    *(uint8_t*)0x7fff001fed99 = 0x3e;
    *(uint64_t*)0x7fff001fed98 = v4312;

    // 0x14226af29: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4354;

    // 0x14226af63: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4354;

    // 0x14226af7b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6ff0f1da6ef5704e;

    // 0x14226af89: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4454;

    // 0x14226af97: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4478;

    // 0x14226b0b1: movzx edi, r12b
    *(bytes<0>*)<sym> = t323;

    // 0x14226b0da: and edi, r10d
    *(bytes<0>*)<sym> = t324;

    // 0x14226b0e0: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t325;
    *(uint8_t*)0x7fff001fedb6 = t326;
    *(uint8_t*)0x7fff001fedb5 = t327;
    *(uint8_t*)0x7fff001fedb4 = t328;
    *(uint8_t*)0x7fff001fedb3 = t329;
    *(uint8_t*)0x7fff001fedb2 = t330;
    *(uint8_t*)0x7fff001fedb1 = t331;
    *(uint64_t*)0x7fff001fedb0 = v4853;

    // 0x14226b178: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4791;

    // 0x14226b17f: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t332;
    *(uint8_t*)0x7fff001fedc6 = t333;
    *(uint8_t*)0x7fff001fedc5 = t334;
    *(uint8_t*)0x7fff001fedc4 = t335;
    *(uint8_t*)0x7fff001fedc3 = t336;
    *(uint8_t*)0x7fff001fedc2 = t337;
    *(uint8_t*)0x7fff001fedc1 = t338;
    *(uint64_t*)0x7fff001fedc0 = v5020;

    // 0x14226b197: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5079;

    // 0x14226b1e6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x67b5763e79d05414;

    // 0x14226b228: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x15;
    *(uint8_t*)0x7fff001fee0e = 0xc8;
    *(uint8_t*)0x7fff001fee0d = 0x8e;
    *(uint8_t*)0x7fff001fee0c = 0x48;
    *(uint8_t*)0x7fff001fee0b = 0xf7;
    *(uint8_t*)0x7fff001fee0a = 0x39;
    *(uint8_t*)0x7fff001fee09 = 0xec;
    *(uint64_t*)0x7fff001fee08 = v5253;

    // 0x14226b24c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5240;

    // 0x14226b254: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t339;
    *(uint8_t*)0x7fff001fedce = t340;
    *(uint8_t*)0x7fff001fedcd = t341;
    *(uint8_t*)0x7fff001fedcc = t342;
    *(uint8_t*)0x7fff001fedcb = t343;
    *(uint8_t*)0x7fff001fedca = t344;
    *(uint8_t*)0x7fff001fedc9 = t345;
    *(uint64_t*)0x7fff001fedc8 = v5324;

    // 0x14226b362: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5627;

    // 0x14226b3af: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5662;

    // 0x14226b3b9: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5738;

    // 0x14226b42d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
    *(uint64_t*)0x7fff001fee20 = v5917;

    // 0x14226b435: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t346;
    *(uint8_t*)0x7fff001fee46 = t347;
    *(uint8_t*)0x7fff001fee45 = t348;
    *(uint8_t*)0x7fff001fee44 = t349;
    *(uint8_t*)0x7fff001fee43 = t350;
    *(uint8_t*)0x7fff001fee42 = t351;
    *(uint8_t*)0x7fff001fee41 = t352;
    *(uint64_t*)0x7fff001fee40 = v5917;

    // 0x14226b439: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t353;
    *(uint8_t*)0x7fff001fee4e = t354;
    *(uint8_t*)0x7fff001fee4d = t355;
    *(uint8_t*)0x7fff001fee4c = t356;
    *(uint8_t*)0x7fff001fee4b = t357;
    *(uint8_t*)0x7fff001fee4a = t358;
    *(uint8_t*)0x7fff001fee49 = t359;
    *(uint64_t*)0x7fff001fee48 = v5793;

    // 0x14226b4ca: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x70;
    *(uint8_t*)0x7fff001fee1e = 0x60;
    *(uint8_t*)0x7fff001fee1d = 0xb0;
    *(uint8_t*)0x7fff001fee1c = 0x98;
    *(uint8_t*)0x7fff001fee1b = 0x4a;
    *(uint8_t*)0x7fff001fee1a = 0xa5;
    *(uint8_t*)0x7fff001fee19 = 0xc8;
    *(uint64_t*)0x7fff001fee18 = v6066;

    // 0x14226b511: mov qword ptr [r13 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t360;
    *(uint8_t*)0x7fff001feece = t361;
    *(uint8_t*)0x7fff001feecd = t362;
    *(uint8_t*)0x7fff001feecc = t363;
    *(uint8_t*)0x7fff001feecb = t364;
    *(uint8_t*)0x7fff001feeca = t365;
    *(uint8_t*)0x7fff001feec9 = t366;
    *(uint64_t*)0x7fff001feec8 = v6157;

    // 0x14226b547: mov qword ptr [r13 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t367;
    *(uint8_t*)0x7fff001fef2e = t368;
    *(uint8_t*)0x7fff001fef2d = t369;
    *(uint8_t*)0x7fff001fef2c = t370;
    *(uint8_t*)0x7fff001fef2b = t371;
    *(uint8_t*)0x7fff001fef2a = t372;
    *(uint8_t*)0x7fff001fef29 = t373;
    *(uint64_t*)0x7fff001fef28 = v6215;

    // 0x14226b56e: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6246;

    // 0x14226b5c5: mov qword ptr [r13 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t374;
    *(uint8_t*)0x7fff001fef46 = t375;
    *(uint8_t*)0x7fff001fef45 = t376;
    *(uint8_t*)0x7fff001fef44 = t377;
    *(uint8_t*)0x7fff001fef43 = t378;
    *(uint8_t*)0x7fff001fef42 = t379;
    *(uint8_t*)0x7fff001fef41 = t380;
    *(uint64_t*)0x7fff001fef40 = v6353;

    // 0x14226b5e4: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
    *(uint64_t*)0x7fff001fefb0 = v6388;

    // 0x14226b6af: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t388;
    *(uint8_t*)0x7fff001fefde = t389;
    *(uint8_t*)0x7fff001fefdd = t390;
    *(uint8_t*)0x7fff001fefdc = t391;
    *(uint8_t*)0x7fff001fefdb = t392;
    *(uint8_t*)0x7fff001fefda = t393;
    *(uint8_t*)0x7fff001fefd9 = t394;
    *(uint64_t*)0x7fff001fefd8 = v6623;

    // 0x14226b6c9: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x42;
    *(uint8_t*)0x7fff001fefe6 = 0x3d;
    *(uint8_t*)0x7fff001fefe5 = 0xae;
    *(uint8_t*)0x7fff001fefe4 = 0x32;
    *(uint8_t*)0x7fff001fefe3 = 0x20;
    *(uint8_t*)0x7fff001fefe2 = 0x6e;
    *(uint8_t*)0x7fff001fefe1 = 0x7a;
    *(uint64_t*)0x7fff001fefe0 = v6650;

    // 0x14226b6d1: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xfe;
    *(uint8_t*)0x7fff001fefee = 0x71;
    *(uint8_t*)0x7fff001fefed = 0x85;
    *(uint8_t*)0x7fff001fefec = 0x46;
    *(uint8_t*)0x7fff001fefeb = 0xe2;
    *(uint8_t*)0x7fff001fefea = 0xe9;
    *(uint8_t*)0x7fff001fefe9 = 0x53;
    *(uint64_t*)0x7fff001fefe8 = v6457;

    // 0x1403be110: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x1403be115;

    // 0x1403be11d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x1403be121;

    // 0x184a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```

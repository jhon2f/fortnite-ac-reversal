# Devirtualized pseudocode — chain driver_1404890a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404890a8` |
| seed | `0x902ba44257b335db` |
| insns_emulated | `3496` |
| expected_insns | `821` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x146a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 791 |
| raw mem_writes | 6193 |
| stmts after lifting | 1842 |
| constant-only writes before fold | 1016 |
| constant-only writes after fold  | 1016 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 498 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x20019
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x146c
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = (v3229 - v2792)
    t3 = (v3242 - v2916)
    t4 = (v2960 ^ v2059)
    t5 = (v2916 + v3606)
    t6 = (v4725 ^ v4721)
    t7 = (v4727 * v4721)
    t8 = (v4738 >> 0x3c)
    t9 = (v4747 >> 0x20)
   t10 = (v4749 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
   t11 = (v4756 ^ v4734)
   t12 = (v4775 * v4721)
   t13 = (v4788 ^ v4786)
   t14 = (v4790 * v4786)
   t15 = (v4801 >> 0x3c)
   t16 = (v4810 >> 0x20)
   t17 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
   t18 = (v4819 ^ v4797)
   t19 = (v4826 * v4786)
   t20 = (v4833 ^ v4782)
   t21 = (v4723 ^ v4844)
   t22 = (v4848 * v4844)
   t23 = (v4859 >> 0x3c)
   t24 = (v4868 >> 0x20)
   t25 = (v4870 >> (zext<64>(extract<7:0>(v4861)) & 0x3f))
   t26 = (v4884 ^ v4837)
   t27 = (v4877 ^ v4855)
   t28 = (v4906 * v4844)
   t29 = (v4913 ^ v4782)
   t30 = (v4926 ^ v4924)
   t31 = (v4930 * v4924)
   t32 = (v4941 >> 0x3c)
   t33 = (v4950 >> 0x20)
   t34 = (v4952 >> (zext<64>(extract<7:0>(v4943)) & 0x3f))
   t35 = (v4966 ^ v4917)
   t36 = (v4959 ^ v4937)
   t37 = (v4988 * v4924)
   t38 = (v4995 ^ v4782)
   t39 = (v5006 ^ v4999)
   t40 = (v5066 | v4893)
   t41 = (v5068 | v5015)
   t42 = concat(0x0, ((v5080 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v5086)
   t44 = (v5109 ^ v5107)
   t45 = (v5111 * v5107)
   t46 = (v5122 >> 0x3c)
   t47 = (v5131 >> 0x20)
   t48 = (v5133 >> (zext<64>(extract<7:0>(v5124)) & 0x3f))
   t49 = (v5140 ^ v5118)
   t50 = (v5147 * v5107)
   t51 = (v5154 ^ v4782)
   t52 = (v5176 - v4767)
   t53 = (v5178 - v5062)
   t54 = (v5194 + v5186)
   t55 = (v5196 * v5094)
   t56 = (v5062 + v5389)
   t57 = (v5404 + v4767)
   t58 = (v5414 - v5406)
   t59 = (v5615 - v5389)
   t60 = (v5623 - v5437)
   t61 = (v5639 + v5631)
   t62 = (v5406 + v3620)
   t63 = (v5649 + v5437)
   t64 = (v5679 - v5677)
   t65 = (v5691 + v5677)
   t66 = (v5703 - v5695)
   t67 = (v5721 - v5695)
   t68 = (v5705 - v5747)
   t69 = (v5747 + v5731)
   t70 = (v5767 - v5731)
   t71 = (v5777 - v5749)
   t72 = (v5793 * v5795)
   t73 = (v5759 + v5797)
   t74 = (v5785 - v5797)
   t75 = (v5751 - v5797)
   t76 = (v5801 + v5827)
   t77 = (v5839 - v5827)
   t78 = (v5883 - v5876)
   t79 = (v5885 + v5893)
   t80 = (v5905 | v5795)
   t81 = (v5932 | v5919)
   t82 = (v5946 * v5895)
   t83 = (v5954 - v5950)
   t84 = (v5956 - v5876)
   t85 = (v5964 + v5893)
   t86 = (v5948 - v5980)
   t87 = (v5984 - v5950)
   t88 = (v5950 + v5876)
   t89 = (v6002 + v5980)
   t90 = (v6018 + v6010)
   t91 = (v6068 - v6060)
   t92 = (v6078 + v6070)
   t93 = (v6080 * v5939)
   t94 = (v6090 + v6098)
   t95 = (v6116 * v5939)
   t96 = (v6124 + v6114)
   t97 = (v6136 | v4886)
   t98 = (v6138 | v4968)
   t99 = (0xfffffffffffe2390 + (v6177 + v5669))
  t100 = concat(extract<63:8>(v6205), ((v6175 == 0) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v6205), (((v6175 == 0) ? 0x1 : 0x0) & 0xdc))
  t102 = zext<?>(v6268)
  t103 = (v6269 | v5926)
  t104 = (v6278 * v6153)
  t105 = (v6363 - v6361)
  t106 = (v6373 + v6365)
  t107 = (v6375 * v6383)
  t108 = (v6423 * v6383)
  t109 = (v6383 | v6407)
  t110 = (v6453 - v6446)
  t111 = (v6455 + v6463)
  t112 = (v6446 + v6473)
  t113 = (v6485 - v6477)
  t114 = (v6487 + v6463)
  t115 = (v6495 * v6435)
  t116 = (v6509 - v6477)
  t117 = (v6516 - v6503)
  t118 = (v6532 + v6524)
  t119 = (v6465 - v6503)
  t120 = (v6542 - v6473)
  t121 = (v6503 + v6477)
  t122 = (v6550 - v6568)
  t123 = (v6558 + v6568)
  t124 = (v6588 + v6580)
  t125 = (v6385 + v6361)
  t126 = (v6633 - v6625)
  t127 = (v6643 + v6635)
  t128 = (v6625 + v3620)
  t129 = (v6661 + v6653)
  t130 = (v6413 - v6431)
  t131 = (v6702 + v6694)
  t132 = (v6694 - v6712)
  t133 = (v6724 + v6718)
  t134 = (v6768 + v6431)
  t135 = (v6776 + v6712)
  t136 = (v6800 + v6792)
  t137 = (v6802 + v6179)
  t138 = extract<63:56>(v2048)
  t139 = extract<55:48>(v2048)
  t140 = extract<47:40>(v2048)
  t141 = extract<39:32>(v2048)
  t142 = extract<31:24>(v2048)
  t143 = extract<23:16>(v2048)
  t144 = extract<15:8>(v2048)
  t145 = extract<63:56>(v2050)
  t146 = extract<55:48>(v2050)
  t147 = extract<47:40>(v2050)
  t148 = extract<39:32>(v2050)
  t149 = extract<31:24>(v2050)
  t150 = extract<23:16>(v2050)
  t151 = extract<15:8>(v2050)
  t152 = extract<63:56>(v2054)
  t153 = extract<55:48>(v2054)
  t154 = extract<47:40>(v2054)
  t155 = extract<39:32>(v2054)
  t156 = extract<31:24>(v2054)
  t157 = extract<23:16>(v2054)
  t158 = extract<15:8>(v2054)
  t159 = extract<63:56>(v2058)
  t160 = extract<55:48>(v2058)
  t161 = extract<47:40>(v2058)
  t162 = extract<39:32>(v2058)
  t163 = extract<31:24>(v2058)
  t164 = extract<23:16>(v2058)
  t165 = extract<15:8>(v2058)
  t166 = extract<63:56>(v2056)
  t167 = extract<55:48>(v2056)
  t168 = extract<47:40>(v2056)
  t169 = extract<39:32>(v2056)
  t170 = extract<31:24>(v2056)
  t171 = extract<23:16>(v2056)
  t172 = extract<15:8>(v2056)
  t173 = extract<63:56>(v2051)
  t174 = extract<55:48>(v2051)
  t175 = extract<47:40>(v2051)
  t176 = extract<39:32>(v2051)
  t177 = extract<31:24>(v2051)
  t178 = extract<23:16>(v2051)
  t179 = extract<15:8>(v2051)
  t180 = extract<63:56>(v2053)
  t181 = extract<55:48>(v2053)
  t182 = extract<47:40>(v2053)
  t183 = extract<39:32>(v2053)
  t184 = extract<31:24>(v2053)
  t185 = extract<23:16>(v2053)
  t186 = extract<15:8>(v2053)
  t187 = extract<63:56>(v2055)
  t188 = extract<55:48>(v2055)
  t189 = extract<47:40>(v2055)
  t190 = extract<39:32>(v2055)
  t191 = extract<31:24>(v2055)
  t192 = extract<23:16>(v2055)
  t193 = extract<15:8>(v2055)
  t194 = extract<63:56>(v2057)
  t195 = extract<55:48>(v2057)
  t196 = extract<47:40>(v2057)
  t197 = extract<39:32>(v2057)
  t198 = extract<31:24>(v2057)
  t199 = extract<23:16>(v2057)
  t200 = extract<15:8>(v2057)
  t201 = extract<63:56>(v2403)
  t202 = extract<55:48>(v2403)
  t203 = extract<47:40>(v2403)
  t204 = extract<39:32>(v2403)
  t205 = extract<31:24>(v2403)
  t206 = extract<23:16>(v2403)
  t207 = extract<15:8>(v2403)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2049)
  t216 = extract<55:48>(v2049)
  t217 = extract<47:40>(v2049)
  t218 = extract<39:32>(v2049)
  t219 = extract<31:24>(v2049)
  t220 = extract<23:16>(v2049)
  t221 = extract<15:8>(v2049)
  t222 = extract<63:56>(v2792)
  t223 = extract<55:48>(v2792)
  t224 = extract<47:40>(v2792)
  t225 = extract<39:32>(v2792)
  t226 = extract<31:24>(v2792)
  t227 = extract<23:16>(v2792)
  t228 = extract<15:8>(v2792)
  t229 = extract<63:56>(v3229)
  t230 = extract<55:48>(v3229)
  t231 = extract<47:40>(v3229)
  t232 = extract<39:32>(v3229)
  t233 = extract<31:24>(v3229)
  t234 = extract<23:16>(v3229)
  t235 = extract<15:8>(v3229)
  t236 = extract<63:56>(v3262)
  t237 = extract<55:48>(v3262)
  t238 = extract<47:40>(v3262)
  t239 = extract<39:32>(v3262)
  t240 = extract<31:24>(v3262)
  t241 = extract<23:16>(v3262)
  t242 = extract<15:8>(v3262)
  t243 = extract<63:56>(v3633)
  t244 = extract<55:48>(v3633)
  t245 = extract<47:40>(v3633)
  t246 = extract<39:32>(v3633)
  t247 = extract<31:24>(v3633)
  t248 = extract<23:16>(v3633)
  t249 = extract<15:8>(v3633)
  t250 = extract<63:56>(v3646)
  t251 = extract<55:48>(v3646)
  t252 = extract<47:40>(v3646)
  t253 = extract<39:32>(v3646)
  t254 = extract<31:24>(v3646)
  t255 = extract<23:16>(v3646)
  t256 = extract<15:8>(v3646)
  t257 = extract<63:56>(v3672)
  t258 = extract<55:48>(v3672)
  t259 = extract<47:40>(v3672)
  t260 = extract<39:32>(v3672)
  t261 = extract<31:24>(v3672)
  t262 = extract<23:16>(v3672)
  t263 = extract<15:8>(v3672)
  t264 = extract<63:56>(v3698)
  t265 = extract<55:48>(v3698)
  t266 = extract<47:40>(v3698)
  t267 = extract<39:32>(v3698)
  t268 = extract<31:24>(v3698)
  t269 = extract<23:16>(v3698)
  t270 = extract<15:8>(v3698)
  t271 = extract<63:56>(v3711)
  t272 = extract<55:48>(v3711)
  t273 = extract<47:40>(v3711)
  t274 = extract<39:32>(v3711)
  t275 = extract<31:24>(v3711)
  t276 = extract<23:16>(v3711)
  t277 = extract<15:8>(v3711)
  t278 = extract<63:56>(v3724)
  t279 = extract<55:48>(v3724)
  t280 = extract<47:40>(v3724)
  t281 = extract<39:32>(v3724)
  t282 = extract<31:24>(v3724)
  t283 = extract<23:16>(v3724)
  t284 = extract<15:8>(v3724)
  t285 = extract<63:56>(v4886)
  t286 = extract<55:48>(v4886)
  t287 = extract<47:40>(v4886)
  t288 = extract<39:32>(v4886)
  t289 = extract<31:24>(v4886)
  t290 = extract<23:16>(v4886)
  t291 = extract<15:8>(v4886)
  t292 = extract<63:56>(v4968)
  t293 = extract<55:48>(v4968)
  t294 = extract<47:40>(v4968)
  t295 = extract<39:32>(v4968)
  t296 = extract<31:24>(v4968)
  t297 = extract<23:16>(v4968)
  t298 = extract<15:8>(v4968)
  t299 = extract<63:56>(v5008)
  t300 = extract<55:48>(v5008)
  t301 = extract<47:40>(v5008)
  t302 = extract<39:32>(v5008)
  t303 = extract<31:24>(v5008)
  t304 = extract<23:16>(v5008)
  t305 = extract<15:8>(v5008)
  t306 = (extract<31:0>(v5084) & 0x1)
  t307 = extract<63:56>(v5087)
  t308 = extract<55:48>(v5087)
  t309 = extract<47:40>(v5087)
  t310 = extract<39:32>(v5087)
  t311 = extract<31:24>(v5086)
  t312 = extract<23:16>(v5086)
  t313 = extract<15:8>(v5086)
  t314 = extract<63:56>(v5158)
  t315 = extract<55:48>(v5158)
  t316 = extract<47:40>(v5158)
  t317 = extract<39:32>(v5158)
  t318 = extract<31:24>(v5158)
  t319 = extract<23:16>(v5158)
  t320 = extract<15:8>(v5158)
  t321 = extract<63:56>(v5853)
  t322 = extract<55:48>(v5853)
  t323 = extract<47:40>(v5853)
  t324 = extract<39:32>(v5853)
  t325 = extract<31:24>(v5853)
  t326 = extract<23:16>(v5853)
  t327 = extract<15:8>(v5853)
  t328 = extract<63:56>(v6179)
  t329 = extract<55:48>(v6179)
  t330 = extract<47:40>(v6179)
  t331 = extract<39:32>(v6179)
  t332 = extract<31:24>(v6179)
  t333 = extract<23:16>(v6179)
  t334 = extract<15:8>(v6179)
  t335 = extract<63:56>(v6205)
  t336 = extract<55:48>(v6205)
  t337 = extract<47:40>(v6205)
  t338 = extract<39:32>(v6205)
  t339 = extract<31:24>(v6205)
  t340 = extract<23:16>(v6205)
  t341 = extract<15:8>(v6205)
  t342 = extract<63:56>(v6043)
  t343 = extract<55:48>(v6043)
  t344 = extract<47:40>(v6043)
  t345 = extract<39:32>(v6043)
  t346 = extract<31:24>(v6043)
  t347 = extract<23:16>(v6043)
  t348 = extract<15:8>(v6043)
  t349 = extract<63:56>(v6102)
  t350 = extract<55:48>(v6102)
  t351 = extract<47:40>(v6102)
  t352 = extract<39:32>(v6102)
  t353 = extract<31:24>(v6102)
  t354 = extract<23:16>(v6102)
  t355 = extract<15:8>(v6102)
  t356 = extract<63:56>(v6128)
  t357 = extract<55:48>(v6128)
  t358 = extract<47:40>(v6128)
  t359 = extract<39:32>(v6128)
  t360 = extract<31:24>(v6128)
  t361 = extract<23:16>(v6128)
  t362 = extract<15:8>(v6128)
  t363 = (((v6175 == 0) ? 0x1 : 0x0) & 0xdc)
  t364 = zext<?>(v6267)
  t365 = extract<63:56>(v6289)
  t366 = extract<55:48>(v6289)
  t367 = extract<47:40>(v6289)
  t368 = extract<39:32>(v6289)
  t369 = extract<31:24>(v6289)
  t370 = extract<23:16>(v6289)
  t371 = extract<15:8>(v6289)
  t372 = extract<63:56>(v6604)
  t373 = extract<55:48>(v6604)
  t374 = extract<47:40>(v6604)
  t375 = extract<39:32>(v6604)
  t376 = extract<31:24>(v6604)
  t377 = extract<23:16>(v6604)
  t378 = extract<15:8>(v6604)
  t379 = extract<63:56>(v6675)
  t380 = extract<55:48>(v6675)
  t381 = extract<47:40>(v6675)
  t382 = extract<39:32>(v6675)
  t383 = extract<31:24>(v6675)
  t384 = extract<23:16>(v6675)
  t385 = extract<15:8>(v6675)
  t386 = extract<7:0>(v6876)
  t387 = (0x2 * extract<7:0>(v6876))
  t388 = (0x3 * extract<7:0>(v6876))
  t389 = (0x4 * extract<7:0>(v6876))
  t390 = (0x5 * extract<7:0>(v6876))
  t391 = (0x6 * extract<7:0>(v6876))
  t392 = (0x7 * extract<7:0>(v6876))
  t393 = (0x8 * extract<7:0>(v6876))
  t394 = (0x9 * extract<7:0>(v6876))
  t395 = (0xa * extract<7:0>(v6876))
  t396 = (0xb * extract<7:0>(v6876))
  t397 = (0xc * extract<7:0>(v6876))
  t398 = (0xd * extract<7:0>(v6876))
  t399 = (0xe * extract<7:0>(v6876))
  t400 = (0xf * extract<7:0>(v6876))
  t401 = (0x10 * extract<7:0>(v6876))
  t402 = (0x11 * extract<7:0>(v6876))
  t403 = (0x12 * extract<7:0>(v6876))
  t404 = (0x13 * extract<7:0>(v6876))
  t405 = (0x14 * extract<7:0>(v6876))
  t406 = (0x15 * extract<7:0>(v6876))
  t407 = (0x16 * extract<7:0>(v6876))
  t408 = (0x17 * extract<7:0>(v6876))
  t409 = (0x18 * extract<7:0>(v6876))
  t410 = (0x19 * extract<7:0>(v6876))
  t411 = (0x1a * extract<7:0>(v6876))
  t412 = (0x1b * extract<7:0>(v6876))
  t413 = (0x1c * extract<7:0>(v6876))
  t414 = (0x1d * extract<7:0>(v6876))
  t415 = (0x1e * extract<7:0>(v6876))
  t416 = (0x1f * extract<7:0>(v6876))
  t417 = (0x20 * extract<7:0>(v6876))
  t418 = (0x21 * extract<7:0>(v6876))
  t419 = (0x22 * extract<7:0>(v6876))
  t420 = (0x23 * extract<7:0>(v6876))
  t421 = (0x24 * extract<7:0>(v6876))
  t422 = (0x25 * extract<7:0>(v6876))
  t423 = (0x26 * extract<7:0>(v6876))
  t424 = (0x27 * extract<7:0>(v6876))
  t425 = (0x28 * extract<7:0>(v6876))
  t426 = (0x29 * extract<7:0>(v6876))
  t427 = (0x2a * extract<7:0>(v6876))
  t428 = (0x2b * extract<7:0>(v6876))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421b9e78: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cc2b04: mov rbp, rsp
    rbp = v2770;

    // 0x140cc2b0e: mov r14, qword ptr [r12 + 0x100]
    r14 = v2055;

    // 0x140cc2b16: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140cc2b25: sub rax, r14
    rax = t1;

    // 0x140cc2b63: mov r10, rdi
    r10 = v2867;

    // 0x140cc2b7d: mov rdi, rsi
    rdi = v2848;

    // 0x140cc2b88: imul r9, rax
    r9 = v2798;

    // 0x140cc2b9e: mov rsi, rcx
    rsi = v2937;

    // 0x140cc2bbb: mov r8, rcx
    r8 = v2952;

    // 0x140cc2be8: imul r11, r10
    r11 = v2990;

    // 0x140cc2c10: imul rax, rdi
    rax = v3040;

    // 0x140cc2c34: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140cc2c49: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140cc2c51: imul rdx, rsi
    rdx = v3079;

    // 0x140cc2c55: mov r10, rsi
    r10 = v2939;

    // 0x140cc2c5f: mov rsi, rdi
    rsi = v3116;

    // 0x140cc2c70: mov rax, rsi
    rax = v3145;

    // 0x140cc2c76: mov rcx, rax
    rcx = v3156;

    // 0x140cc2ca6: mov rdi, rdx
    rdi = v3215;

    // 0x140cc2cab: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140cc2cba: sub rsi, r14
    rsi = t2;

    // 0x140cc2cbd: sub rsi, r9
    rsi = t3;

    // 0x140cc2cc0: imul rsi, r10
    rsi = v3250;

    // 0x140cc2cc4: xor r8, qword ptr [r12 + 0x158]
    r8 = t4;

    // 0x140cc2cd3: add rax, rcx
    rax = v3161;

    // 0x140cc2d11: mov r10, rax
    r10 = v3280;

    // 0x140cc2d1e: mov r15, rax
    r15 = v3280;

    // 0x140cc2d55: mov r12, rax
    r12 = v3280;

    // 0x140cc2d92: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x140cc2d96: lea rax, [r9 + rax]
    rax = t5;

    // 0x140cc2d9e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x140cc2da2: mov rdi, qword ptr [rdx]
    rdi = v2710;

    // 0x140cc2da9: mov rdi, qword ptr [rdx + 8]
    rdi = v2048;

    // 0x140cc2db1: mov rdi, qword ptr [rdx + 0x30]
    rdi = v2050;

    // 0x140cc2dc7: mov rdi, qword ptr [rdx + 0x50]
    rdi = v2054;

    // 0x140cc2dcf: mov rdi, qword ptr [rdx + 0xc0]
    rdi = v2390;

    // 0x140cc2ddd: mov r9, qword ptr [rdx + 0xe8]
    r9 = v2051;

    // 0x140cc2deb: mov r9, qword ptr [rdx + 0xf8]
    r9 = v2053;

    // 0x140cc2df6: mov r9, qword ptr [rdx + 0x170]
    r9 = v2049;

    // 0x140cc2e26: mov rax, rbx
    rax = v3737;

    // 0x140cc2e2c: mov r8, rcx
    r8 = v3771;

    // 0x140cc2e36: mov rcx, rax
    rcx = v3780;

    // 0x140cc2e39: mov r15, qword ptr [rbp - 0x20]
    r15 = v2867;

    // 0x140cc2e3d: imul rcx, r15
    rcx = v3801;

    // 0x140cc2e4b: mov r14, qword ptr [rbp - 0x48]
    r14 = v2794;

    // 0x140cc2e6e: mov r13, qword ptr [rbp - 0x18]
    r13 = v2848;

    // 0x140cc2e72: imul rsi, r13
    rsi = v3846;

    // 0x140cc2e76: add rcx, rsi
    rcx = v3872;

    // 0x140cc2e7c: imul rax, qword ptr [rbp - 0x28]
    rax = v3884;

    // 0x140cc2e92: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3116;

    // 0x140cc2e96: mov rsi, rdi
    rsi = v3917;

    // 0x140cc2ea3: xor rsi, rax
    rsi = v3921;

    // 0x140cc2eaa: mov rcx, rsi
    rcx = v3930;

    // 0x140cc2eb1: mov rdx, rsi
    rdx = v3930;

    // 0x140cc2ebe: mov rsi, rdi
    rsi = v3917;

    // 0x140cc2ec1: mov r10, rdi
    r10 = v3917;

    // 0x140cc2ece: xor rsi, rdi
    rsi = v3970;

    // 0x140cc2ed5: mov rcx, rsi
    rcx = v3979;

    // 0x140cc2edc: mov r8, rsi
    r8 = v3979;

    // 0x140cc2ee3: shr r8, cl
    r8 = v3994;

    // 0x140cc2ef1: mov r9, r8
    r9 = v4019;

    // 0x140cc2ef4: mov rax, r10
    rax = v3968;

    // 0x140cc2f01: xor rax, rsi
    rax = v4027;

    // 0x140cc2f08: mov rcx, rax
    rcx = v4036;

    // 0x140cc2f0f: mov rdi, rax
    rdi = v4036;

    // 0x140cc2f30: mov rax, r10
    rax = v3968;

    // 0x140cc2f3d: xor rax, rsi
    rax = v4094;

    // 0x140cc2f44: mov rcx, rax
    rcx = v4103;

    // 0x140cc2f4b: mov rdi, rax
    rdi = v4103;

    // 0x140cc2f8c: mov rdi, r10
    rdi = v3968;

    // 0x140cc2f99: xor rdi, r8
    rdi = v4205;

    // 0x140cc2fa0: mov rcx, rdi
    rcx = v4214;

    // 0x140cc2fa7: mov r9, rdi
    r9 = v4214;

    // 0x140cc2fd2: mov r10, rcx
    r10 = v4275;

    // 0x140cc2fe3: mov r12, rbx
    r12 = v3737;

    // 0x140cc2fe6: mov rdx, rbx
    rdx = v3737;

    // 0x140cc2fe9: xor rdx, r8
    rdx = v4295;

    // 0x140cc2ff0: mov rcx, rdx
    rcx = v4308;

    // 0x140cc2ff7: mov rsi, rdx
    rsi = v4308;

    // 0x140cc2ffe: shr rsi, cl
    rsi = v4323;

    // 0x140cc300e: mov r9, rbx
    r9 = v3737;

    // 0x140cc3011: xor r9, rdi
    r9 = v4344;

    // 0x140cc3018: mov rcx, r9
    rcx = v4355;

    // 0x140cc301f: mov rdx, r9
    rdx = v4355;

    // 0x140cc3041: mov r8, rbx
    r8 = v3737;

    // 0x140cc3044: xor r8, rdi
    r8 = v4406;

    // 0x140cc304b: mov rcx, r8
    rcx = v4417;

    // 0x140cc3052: mov r9, r8
    r9 = v4417;

    // 0x140cc3084: mov r11, r14
    r11 = v3811;

    // 0x140cc309b: sub rsi, rax
    rsi = v4508;

    // 0x140cc309e: imul rsi, r8
    rsi = v4510;

    // 0x140cc30b2: mov r8, r12
    r8 = v4297;

    // 0x140cc30b5: xor r8, rdi
    r8 = v4531;

    // 0x140cc30bc: mov rcx, r8
    rcx = v4542;

    // 0x140cc30c3: mov r9, r8
    r9 = v4542;

    // 0x140cc30ed: mov rbx, rdi
    rbx = v4613;

    // 0x140cc30fe: mov r9, r12
    r9 = v4297;

    // 0x140cc3101: xor r9, r8
    r9 = v4619;

    // 0x140cc3108: mov rcx, r9
    rcx = v4630;

    // 0x140cc310f: mov r10, r9
    r10 = v4630;

    // 0x140cc3129: add rsi, rax
    rsi = v4518;

    // 0x140cc3146: mov r9, qword ptr [rbp - 0x50]
    r9 = v3672;

    // 0x140cc314a: mov rdi, r9
    rdi = v4723;

    // 0x140cc314d: xor rdi, rdx
    rdi = t6;

    // 0x140cc3150: imul rdi, rdx
    rdi = t7;

    // 0x140cc3154: mov rcx, rdi
    rcx = v4734;

    // 0x140cc3157: shr rcx, 0x3c
    rcx = t8;

    // 0x140cc315b: mov rax, rdi
    rax = v4734;

    // 0x140cc315e: shr rax, 0x20
    rax = t9;

    // 0x140cc3162: shr rax, cl
    rax = t10;

    // 0x140cc3169: add r8, rsi
    r8 = v4695;

    // 0x140cc316c: xor rax, rdi
    rax = t11;

    // 0x140cc316f: imul rax, rdx
    rax = t12;

    // 0x140cc317d: mov rdi, r9
    rdi = v4723;

    // 0x140cc3180: xor rdi, rdx
    rdi = t13;

    // 0x140cc3183: imul rdi, rdx
    rdi = t14;

    // 0x140cc3187: mov rcx, rdi
    rcx = v4797;

    // 0x140cc318a: shr rcx, 0x3c
    rcx = t15;

    // 0x140cc318e: mov rsi, rdi
    rsi = v4797;

    // 0x140cc3191: shr rsi, 0x20
    rsi = t16;

    // 0x140cc3195: shr rsi, cl
    rsi = t17;

    // 0x140cc3198: xor rsi, rdi
    rsi = t18;

    // 0x140cc319b: imul rsi, rdx
    rsi = t19;

    // 0x140cc319f: xor rsi, rax
    rsi = t20;

    // 0x140cc31ac: mov rbx, r9
    rbx = v4723;

    // 0x140cc31af: xor r9, rdi
    r9 = t21;

    // 0x140cc31b2: imul r9, rdi
    r9 = t22;

    // 0x140cc31b6: mov rcx, r9
    rcx = v4855;

    // 0x140cc31b9: shr rcx, 0x3c
    rcx = t23;

    // 0x140cc31bd: mov rdx, r9
    rdx = v4855;

    // 0x140cc31c0: shr rdx, 0x20
    rdx = t24;

    // 0x140cc31c4: shr rdx, cl
    rdx = t25;

    // 0x140cc31d1: xor rcx, rsi
    rcx = t26;

    // 0x140cc31d4: mov r10, rcx
    r10 = v4886;

    // 0x140cc31de: xor rdx, r9
    rdx = t27;

    // 0x140cc31e1: imul rdx, rdi
    rdx = t28;

    // 0x140cc31e5: xor rdx, rax
    rdx = t29;

    // 0x140cc31f2: mov rdi, rbx
    rdi = v4846;

    // 0x140cc31f5: mov r14, rbx
    r14 = v4846;

    // 0x140cc31f8: xor rdi, rsi
    rdi = t30;

    // 0x140cc31fb: imul rdi, rsi
    rdi = t31;

    // 0x140cc31ff: mov rcx, rdi
    rcx = v4937;

    // 0x140cc3202: shr rcx, 0x3c
    rcx = t32;

    // 0x140cc3206: mov r9, rdi
    r9 = v4937;

    // 0x140cc3209: shr r9, 0x20
    r9 = t33;

    // 0x140cc320d: shr r9, cl
    r9 = t34;

    // 0x140cc321a: xor rcx, rdx
    rcx = t35;

    // 0x140cc321d: mov rbx, rcx
    rbx = v4968;

    // 0x140cc3227: xor r9, rdi
    r9 = t36;

    // 0x140cc322a: imul r9, rsi
    r9 = t37;

    // 0x140cc322e: xor r9, rax
    r9 = t38;

    // 0x140cc323b: xor rcx, r9
    rcx = t39;

    // 0x140cc323e: mov rsi, rcx
    rsi = v5008;

    // 0x140cc324b: mov rdx, r13
    rdx = v3870;

    // 0x140cc3264: imul rdi, rcx
    rdi = v5041;

    // 0x140cc3268: mov rcx, rbx
    rcx = v4975;

    // 0x140cc326b: or rcx, r10
    rcx = t40;

    // 0x140cc326e: or rcx, rsi
    rcx = t41;

    // 0x140cc3276: sete cl
    rcx = t42;

    // 0x140cc3279: and ecx, edx
    rcx = t43;

    // 0x140cc327b: mov r15, rcx
    r15 = v5087;

    // 0x140cc328c: mov rsi, r14
    rsi = v4928;

    // 0x140cc328f: xor rsi, rdx
    rsi = t44;

    // 0x140cc3292: imul rsi, rdx
    rsi = t45;

    // 0x140cc3296: mov rcx, rsi
    rcx = v5118;

    // 0x140cc3299: shr rcx, 0x3c
    rcx = t46;

    // 0x140cc329d: mov r9, rsi
    r9 = v5118;

    // 0x140cc32a0: shr r9, 0x20
    r9 = t47;

    // 0x140cc32a4: shr r9, cl
    r9 = t48;

    // 0x140cc32a7: xor r9, rsi
    r9 = t49;

    // 0x140cc32aa: imul r9, rdx
    r9 = t50;

    // 0x140cc32ae: xor r9, rax
    r9 = t51;

    // 0x140cc32b8: mov rax, r9
    rax = v5158;

    // 0x140cc32bb: sub rax, r8
    rax = t52;

    // 0x140cc32be: sub rax, rdi
    rax = t53;

    // 0x140cc32cb: add rsi, rax
    rsi = t54;

    // 0x140cc32d8: mov rax, r12
    rax = v4297;

    // 0x140cc32db: xor rax, r10
    rax = v5204;

    // 0x140cc32e2: mov rcx, rax
    rcx = v5215;

    // 0x140cc32e9: mov rdx, rax
    rdx = v5215;

    // 0x140cc3300: mov r13, r12
    r13 = v4297;

    // 0x140cc3303: xor r13, rbx
    r13 = v5251;

    // 0x140cc330a: mov rcx, r13
    rcx = v5262;

    // 0x140cc3311: mov rax, r13
    rax = v5262;

    // 0x140cc3333: mov rbx, r12
    rbx = v4297;

    // 0x140cc3336: xor rbx, r10
    rbx = v5313;

    // 0x140cc333d: mov rcx, rbx
    rcx = v5324;

    // 0x140cc3344: mov r13, rbx
    r13 = v5324;

    // 0x140cc3372: imul rsi, r15
    rsi = t55;

    // 0x140cc3379: mov r14, qword ptr [rbp - 0x28]
    r14 = v2939;

    // 0x140cc3380: lea r11, [rdi + rsi]
    r11 = t56;

    // 0x140cc3384: add r11, r8
    r11 = t57;

    // 0x140cc3391: sub r13, r11
    r13 = t58;

    // 0x140cc339b: imul r13, rdx
    r13 = v5416;

    // 0x140cc33b2: mov r15, r12
    r15 = v4297;

    // 0x140cc33b5: xor r15, r10
    r15 = v5457;

    // 0x140cc33bc: mov rcx, r15
    rcx = v5468;

    // 0x140cc33c3: mov r14, r15
    r14 = v5468;

    // 0x140cc33fe: xor r12, r14
    r12 = v5538;

    // 0x140cc3405: mov rcx, r12
    rcx = v5547;

    // 0x140cc340c: mov r9, r12
    r9 = v5547;

    // 0x140cc3424: mov rax, r9
    rax = v5587;

    // 0x140cc342d: sub rax, rsi
    rax = t59;

    // 0x140cc3430: sub rax, r13
    rax = t60;

    // 0x140cc343d: add rcx, rax
    rcx = t61;

    // 0x140cc3440: add r11, qword ptr [rbp - 0x70]
    r11 = t62;

    // 0x140cc3444: add r11, r13
    r11 = t63;

    // 0x140cc344b: add r11, rcx
    r11 = v5657;

    // 0x140cc344e: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3659;

    // 0x140cc3455: mov rax, qword ptr [rbp - 0x50]
    rax = v3672;

    // 0x140cc3459: sub rax, r15
    rax = t64;

    // 0x140cc345c: mov r9, qword ptr [rbp - 0x58]
    r9 = v4490;

    // 0x140cc3460: imul rax, r9
    rax = v5681;

    // 0x140cc3464: add rax, r15
    rax = t65;

    // 0x140cc3467: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3633;

    // 0x140cc346b: sub rbx, rax
    rbx = t66;

    // 0x140cc346e: mov r12, qword ptr [rbp - 0x80]
    r12 = v4659;

    // 0x140cc3472: mov rcx, r12
    rcx = v5713;

    // 0x140cc3479: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3262;

    // 0x140cc3480: sub rsi, rax
    rsi = t67;

    // 0x140cc3483: mov r8, rax
    r8 = v5695;

    // 0x140cc3486: sub rsi, rcx
    rsi = v5723;

    // 0x140cc3489: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5049;

    // 0x140cc348d: imul rsi, rdx
    rsi = v5733;

    // 0x140cc3491: lea rax, [rcx + rsi]
    rax = v5743;

    // 0x140cc3495: mov rdi, rsi
    rdi = v5743;

    // 0x140cc3498: sub rbx, rax
    rbx = t68;

    // 0x140cc349b: add rax, r8
    rax = t69;

    // 0x140cc349e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3711;

    // 0x140cc34a2: sub rsi, r8
    rsi = t70;

    // 0x140cc34a5: sub rsi, rcx
    rsi = v5769;

    // 0x140cc34a8: sub rsi, rdi
    rsi = t71;

    // 0x140cc34ab: mov rcx, rbx
    rcx = v5751;

    // 0x140cc34ae: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5087;

    // 0x140cc34b2: imul rcx, rdi
    rcx = t72;

    // 0x140cc34b6: add rax, rcx
    rax = t73;

    // 0x140cc34b9: sub rsi, rcx
    rsi = t74;

    // 0x140cc34bc: sub rbx, rcx
    rbx = t75;

    // 0x140cc34bf: mov r8, qword ptr [rbp - 0x40]
    r8 = v5424;

    // 0x140cc34c3: imul rsi, r8
    rsi = v5809;

    // 0x140cc34c7: add rax, rsi
    rax = t76;

    // 0x140cc34ca: mov rcx, rbx
    rcx = v5817;

    // 0x140cc34cd: sub rcx, rsi
    rcx = t77;

    // 0x140cc34d4: add rcx, rax
    rcx = v5831;

    // 0x140cc34e5: mov r13, qword ptr [rbp - 0x48]
    r13 = v2794;

    // 0x140cc34ec: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3646;

    // 0x140cc34f3: sub r14, rax
    r14 = t78;

    // 0x140cc3500: add r14, rcx
    r14 = t79;

    // 0x140cc3503: mov rsi, rdx
    rsi = v5741;

    // 0x140cc3509: or rsi, rdi
    rsi = t80;

    // 0x140cc350c: or rsi, r12
    rsi = v5912;

    // 0x140cc350f: mov rbx, r8
    rbx = v5825;

    // 0x140cc3512: mov rdi, r8
    rdi = v5825;

    // 0x140cc3515: mov r9, r10
    r9 = v5531;

    // 0x140cc3518: or rdi, r10
    rdi = v5928;

    // 0x140cc351b: or rdi, rsi
    rdi = t81;

    // 0x140cc351e: mov r8, rsi
    r8 = v5919;

    // 0x140cc3521: mov rsi, r14
    rsi = v5895;

    // 0x140cc3524: imul r8, r14
    r8 = t82;

    // 0x140cc3528: mov r14, r15
    r14 = v5677;

    // 0x140cc352b: sub r14, r8
    r14 = t83;

    // 0x140cc352e: sub r14, rax
    r14 = t84;

    // 0x140cc3531: add r14, rcx
    r14 = t85;

    // 0x140cc3534: imul r14, rbx
    r14 = v5972;

    // 0x140cc3538: sub rsi, r14
    rsi = t86;

    // 0x140cc353b: sub rsi, r8
    rsi = t87;

    // 0x140cc353e: mov rcx, rsi
    rcx = v5992;

    // 0x140cc3541: add r8, rax
    r8 = t88;

    // 0x140cc3544: add r8, r14
    r8 = t89;

    // 0x140cc3551: add rsi, r8
    rsi = t90;

    // 0x140cc355c: add rsi, rcx
    rsi = v6020;

    // 0x140cc3573: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3698;

    // 0x140cc357a: sub r8, rax
    r8 = t91;

    // 0x140cc3587: add rcx, r8
    rcx = t92;

    // 0x140cc3597: imul rcx, rdi
    rcx = t93;

    // 0x140cc359b: add r8, rcx
    r8 = t94;

    // 0x140cc359e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3116;

    // 0x140cc35a2: mov r14, rcx
    r14 = v6110;

    // 0x140cc35a5: mov rax, qword ptr [rbp - 0xb8]
    rax = v3771;

    // 0x140cc35af: imul r14, rdi
    r14 = t95;

    // 0x140cc35b3: add r14, rax
    r14 = t96;

    // 0x140cc35b6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5008;

    // 0x140cc35bd: or rdx, qword ptr [rbp - 0x90]
    rdx = t97;

    // 0x140cc35cc: mov r10, qword ptr [rbp - 0x30]
    r10 = v3711;

    // 0x140cc35d0: sub r10, rdi
    r10 = v6151;

    // 0x140cc35d9: or rdx, qword ptr [rbp - 0x98]
    rdx = t98;

    // 0x140cc35ea: lea rdx, [rcx + r11 - 0x1dc70]
    rdx = t99;

    // 0x140cc35f6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x140cc35fd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5853;

    // 0x140cc3617: setne dl
    rdx = t100;

    // 0x140cc361a: or dl, al
    rdx = t100;

    // 0x140cc361c: and dl, r15b
    rdx = t101;

    // 0x140cc361f: movzx edx, dl
    rdx = t102;

    // 0x140cc3622: or rdx, rbx
    rdx = t103;

    // 0x140cc3625: or rdx, r9
    rdx = v6271;

    // 0x140cc3628: imul rdx, r10
    rdx = t104;

    // 0x140cc362c: add rdx, rdi
    rdx = v6285;

    // 0x140cc364f: add r10, rdx
    r10 = v6314;

    // 0x140cc3652: mov rax, qword ptr [rbp - 0x58]
    rax = v4490;

    // 0x140cc3656: imul r10, rax
    r10 = v6316;

    // 0x140cc366a: mov r15, r12
    r15 = v5713;

    // 0x140cc3671: or r15, rax
    r15 = v6324;

    // 0x140cc3674: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4159;

    // 0x140cc367b: mov rax, qword ptr [rbp - 0xa0]
    rax = v5158;

    // 0x140cc3682: sub rax, rbx
    rax = t105;

    // 0x140cc368f: add r14, rax
    r14 = t106;

    // 0x140cc3692: mov r11, qword ptr [rbp - 0x18]
    r11 = v5087;

    // 0x140cc3696: imul r14, r11
    r14 = t107;

    // 0x140cc369a: sub rdx, rdi
    rdx = v6330;

    // 0x140cc36aa: mov rax, qword ptr [rbp - 0x20]
    rax = v5049;

    // 0x140cc36ae: imul r8, rax
    r8 = v6399;

    // 0x140cc36c2: imul r9, r11
    r9 = t108;

    // 0x140cc36c6: or r11, rax
    r11 = t109;

    // 0x140cc36d3: mov rsi, r13
    rsi = v5874;

    // 0x140cc36d9: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3724;

    // 0x140cc36e0: sub rcx, r12
    rcx = t110;

    // 0x140cc36ed: add rcx, r13
    rcx = t111;

    // 0x140cc36f0: imul r15, rcx
    r15 = v6465;

    // 0x140cc36f4: add r12, r15
    r12 = t112;

    // 0x140cc36f7: mov rax, qword ptr [rbp - 0xf0]
    rax = v3229;

    // 0x140cc36fe: sub rax, r12
    rax = t113;

    // 0x140cc3701: add rax, r13
    rax = t114;

    // 0x140cc3704: imul rax, r11
    rax = t115;

    // 0x140cc3715: sub r11, r12
    r11 = t116;

    // 0x140cc3718: sub r11, rax
    r11 = t117;

    // 0x140cc3725: add r13, r11
    r13 = t118;

    // 0x140cc3728: sub rcx, rax
    rcx = t119;

    // 0x140cc372b: sub rcx, r15
    rcx = t120;

    // 0x140cc372e: add rax, r12
    rax = t121;

    // 0x140cc3731: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5424;

    // 0x140cc3735: imul r13, rsi
    r13 = v6534;

    // 0x140cc3739: sub rcx, r13
    rcx = t122;

    // 0x140cc373c: add rax, r13
    rax = t123;

    // 0x140cc3749: add r11, rax
    r11 = t124;

    // 0x140cc374c: mov rax, qword ptr [rbp - 0x78]
    rax = v5531;

    // 0x140cc3754: add r11, rcx
    r11 = v6590;

    // 0x140cc3757: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x140cc3763: add r14, rbx
    r14 = t125;

    // 0x140cc3766: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5587;

    // 0x140cc376a: sub rcx, r14
    rcx = t126;

    // 0x140cc3777: add r11, rcx
    r11 = t127;

    // 0x140cc377a: add r14, qword ptr [rbp - 0x70]
    r14 = t128;

    // 0x140cc3788: add rbx, r14
    rbx = t129;

    // 0x140cc378f: add rbx, r11
    rbx = v6663;

    // 0x140cc379a: sub rdx, r9
    rdx = t130;

    // 0x140cc37a7: add r11, rdx
    r11 = t131;

    // 0x140cc37aa: imul r11, rsi
    r11 = v6704;

    // 0x140cc37ae: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4275;

    // 0x140cc37c0: sub rdx, r11
    rdx = t132;

    // 0x140cc37c3: add rdx, rcx
    rdx = t133;

    // 0x140cc37ca: add rbx, qword ptr [rbp - 0xe8]
    rbx = v3685;

    // 0x140cc37d4: add rbx, rdi
    rbx = v6752;

    // 0x140cc37da: add rbx, r9
    rbx = t134;

    // 0x140cc37dd: add rbx, r11
    rbx = t135;

    // 0x140cc37e0: add rbx, rdx
    rbx = v6784;

    // 0x140cc37ed: add rcx, rbx
    rcx = t136;

    // 0x140cc37f0: add rcx, qword ptr [rbp - 0x30]
    rcx = t137;

    // 0x140cc37fb: pop rbp
    rbp = v2057;

    // 0x14049e1e0: mov rsp, r12
    rsp = v6612;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6205;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6043;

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
    r9 = v6102;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6128;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6289;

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
    rdx = v6604;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049e1f0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t138;
    *(uint8_t*)0x7fff001fee4e = t139;
    *(uint8_t*)0x7fff001fee4d = t140;
    *(uint8_t*)0x7fff001fee4c = t141;
    *(uint8_t*)0x7fff001fee4b = t142;
    *(uint8_t*)0x7fff001fee4a = t143;
    *(uint8_t*)0x7fff001fee49 = t144;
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
    *(uint8_t*)0x7fff001fee77 = t145;
    *(uint8_t*)0x7fff001fee76 = t146;
    *(uint8_t*)0x7fff001fee75 = t147;
    *(uint8_t*)0x7fff001fee74 = t148;
    *(uint8_t*)0x7fff001fee73 = t149;
    *(uint8_t*)0x7fff001fee72 = t150;
    *(uint8_t*)0x7fff001fee71 = t151;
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
    *(uint8_t*)0x7fff001fee97 = t152;
    *(uint8_t*)0x7fff001fee96 = t153;
    *(uint8_t*)0x7fff001fee95 = t154;
    *(uint8_t*)0x7fff001fee94 = t155;
    *(uint8_t*)0x7fff001fee93 = t156;
    *(uint8_t*)0x7fff001fee92 = t157;
    *(uint8_t*)0x7fff001fee91 = t158;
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
    *(uint8_t*)0x7fff001feecf = t159;
    *(uint8_t*)0x7fff001feece = t160;
    *(uint8_t*)0x7fff001feecd = t161;
    *(uint8_t*)0x7fff001feecc = t162;
    *(uint8_t*)0x7fff001feecb = t163;
    *(uint8_t*)0x7fff001feeca = t164;
    *(uint8_t*)0x7fff001feec9 = t165;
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
    *(uint8_t*)0x7fff001fee27 = t166;
    *(uint8_t*)0x7fff001fee26 = t167;
    *(uint8_t*)0x7fff001fee25 = t168;
    *(uint8_t*)0x7fff001fee24 = t169;
    *(uint8_t*)0x7fff001fee23 = t170;
    *(uint8_t*)0x7fff001fee22 = t171;
    *(uint8_t*)0x7fff001fee21 = t172;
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
    *(uint8_t*)0x7fff001fef2f = t173;
    *(uint8_t*)0x7fff001fef2e = t174;
    *(uint8_t*)0x7fff001fef2d = t175;
    *(uint8_t*)0x7fff001fef2c = t176;
    *(uint8_t*)0x7fff001fef2b = t177;
    *(uint8_t*)0x7fff001fef2a = t178;
    *(uint8_t*)0x7fff001fef29 = t179;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t180;
    *(uint8_t*)0x7fff001fef3e = t181;
    *(uint8_t*)0x7fff001fef3d = t182;
    *(uint8_t*)0x7fff001fef3c = t183;
    *(uint8_t*)0x7fff001fef3b = t184;
    *(uint8_t*)0x7fff001fef3a = t185;
    *(uint8_t*)0x7fff001fef39 = t186;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t187;
    *(uint8_t*)0x7fff001fef46 = t188;
    *(uint8_t*)0x7fff001fef45 = t189;
    *(uint8_t*)0x7fff001fef44 = t190;
    *(uint8_t*)0x7fff001fef43 = t191;
    *(uint8_t*)0x7fff001fef42 = t192;
    *(uint8_t*)0x7fff001fef41 = t193;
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
    *(uint8_t*)0x7fff001fef67 = t194;
    *(uint8_t*)0x7fff001fef66 = t195;
    *(uint8_t*)0x7fff001fef65 = t196;
    *(uint8_t*)0x7fff001fef64 = t197;
    *(uint8_t*)0x7fff001fef63 = t198;
    *(uint8_t*)0x7fff001fef62 = t199;
    *(uint8_t*)0x7fff001fef61 = t200;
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
    *(uint8_t*)0x7fff001fef97 = t201;
    *(uint8_t*)0x7fff001fef96 = t202;
    *(uint8_t*)0x7fff001fef95 = t203;
    *(uint8_t*)0x7fff001fef94 = t204;
    *(uint8_t*)0x7fff001fef93 = t205;
    *(uint8_t*)0x7fff001fef92 = t206;
    *(uint8_t*)0x7fff001fef91 = t207;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t208;
    *(uint8_t*)0x7fff001fef9e = t209;
    *(uint8_t*)0x7fff001fef9d = t210;
    *(uint8_t*)0x7fff001fef9c = t211;
    *(uint8_t*)0x7fff001fef9b = t212;
    *(uint8_t*)0x7fff001fef9a = t213;
    *(uint8_t*)0x7fff001fef99 = t214;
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
    *(uint8_t*)0x7fff001fefb7 = t215;
    *(uint8_t*)0x7fff001fefb6 = t216;
    *(uint8_t*)0x7fff001fefb5 = t217;
    *(uint8_t*)0x7fff001fefb4 = t218;
    *(uint8_t*)0x7fff001fefb3 = t219;
    *(uint8_t*)0x7fff001fefb2 = t220;
    *(uint8_t*)0x7fff001fefb1 = t221;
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

    // 0x1404890bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421b9e89: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421b9e9a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cc2b03: push rbp
    *(uint8_t*)0x7fff001fee37 = t194;
    *(uint8_t*)0x7fff001fee36 = t195;
    *(uint8_t*)0x7fff001fee35 = t196;
    *(uint8_t*)0x7fff001fee34 = t197;
    *(uint8_t*)0x7fff001fee33 = t198;
    *(uint8_t*)0x7fff001fee32 = t199;
    *(uint8_t*)0x7fff001fee31 = t200;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cc2b28: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t222;
    *(uint8_t*)0x7fff001fee26 = t223;
    *(uint8_t*)0x7fff001fee25 = t224;
    *(uint8_t*)0x7fff001fee24 = t225;
    *(uint8_t*)0x7fff001fee23 = t226;
    *(uint8_t*)0x7fff001fee22 = t227;
    *(uint8_t*)0x7fff001fee21 = t228;
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x140cc2b36: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x6b9c066daec8c29d;

    // 0x140cc2b39: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140cc2b49: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x6b9c066daec8c29e;

    // 0x140cc2b5c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x88e1d04663323fe0;

    // 0x140cc2b66: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2867;

    // 0x140cc2b74: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x88e1d04663323fdf;

    // 0x140cc2b80: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2848;

    // 0x140cc2b98: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x35be94cfad7fd946;

    // 0x140cc2bf9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xca;
    *(uint8_t*)0x7fff001fedee = 0x5b;
    *(uint8_t*)0x7fff001feded = 0x21;
    *(uint8_t*)0x7fff001fedec = 0xbc;
    *(uint8_t*)0x7fff001fedeb = 0x17;
    *(uint8_t*)0x7fff001fedea = 0x49;
    *(uint8_t*)0x7fff001fede9 = 0xfc;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x140cc2c3c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v3087;

    // 0x140cc2c58: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2939;

    // 0x140cc2c8b: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3116;

    // 0x140cc2cb3: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t229;
    *(uint8_t*)0x7fff001fed46 = t230;
    *(uint8_t*)0x7fff001fed45 = t231;
    *(uint8_t*)0x7fff001fed44 = t232;
    *(uint8_t*)0x7fff001fed43 = t233;
    *(uint8_t*)0x7fff001fed42 = t234;
    *(uint8_t*)0x7fff001fed41 = t235;
    *(uint64_t*)0x7fff001fed40 = v3229;

    // 0x140cc2ccc: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t236;
    *(uint8_t*)0x7fff001fed76 = t237;
    *(uint8_t*)0x7fff001fed75 = t238;
    *(uint8_t*)0x7fff001fed74 = t239;
    *(uint8_t*)0x7fff001fed73 = t240;
    *(uint8_t*)0x7fff001fed72 = t241;
    *(uint8_t*)0x7fff001fed71 = t242;
    *(uint64_t*)0x7fff001fed70 = v3262;

    // 0x140cc2ce4: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x140cc2d2f: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc2d36: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x5a151d;

    // 0x140cc2d70: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc2d7e: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc2d8f: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x30a128;

    // 0x140cc2da5: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xf7;
    *(uint8_t*)0x7fff001fedc6 = 0xbd;
    *(uint8_t*)0x7fff001fedc5 = 0x93;
    *(uint8_t*)0x7fff001fedc4 = 0x8e;
    *(uint8_t*)0x7fff001fedc3 = 0x80;
    *(uint8_t*)0x7fff001fedc2 = 0xcc;
    *(uint8_t*)0x7fff001fedc1 = 0xd9;
    *(uint64_t*)0x7fff001fedc0 = v3620;

    // 0x140cc2dad: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
    *(uint64_t*)0x7fff001fee20 = v3633;

    // 0x140cc2db5: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t250;
    *(uint8_t*)0x7fff001fed86 = t251;
    *(uint8_t*)0x7fff001fed85 = t252;
    *(uint8_t*)0x7fff001fed84 = t253;
    *(uint8_t*)0x7fff001fed83 = t254;
    *(uint8_t*)0x7fff001fed82 = t255;
    *(uint8_t*)0x7fff001fed81 = t256;
    *(uint64_t*)0x7fff001fed80 = v3646;

    // 0x140cc2dc0: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v3659;

    // 0x140cc2dcb: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t257;
    *(uint8_t*)0x7fff001fede6 = t258;
    *(uint8_t*)0x7fff001fede5 = t259;
    *(uint8_t*)0x7fff001fede4 = t260;
    *(uint8_t*)0x7fff001fede3 = t261;
    *(uint8_t*)0x7fff001fede2 = t262;
    *(uint8_t*)0x7fff001fede1 = t263;
    *(uint64_t*)0x7fff001fede0 = v3672;

    // 0x140cc2dd6: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3685;

    // 0x140cc2de4: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t264;
    *(uint8_t*)0x7fff001fed6e = t265;
    *(uint8_t*)0x7fff001fed6d = t266;
    *(uint8_t*)0x7fff001fed6c = t267;
    *(uint8_t*)0x7fff001fed6b = t268;
    *(uint8_t*)0x7fff001fed6a = t269;
    *(uint8_t*)0x7fff001fed69 = t270;
    *(uint64_t*)0x7fff001fed68 = v3698;

    // 0x140cc2df2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t271;
    *(uint8_t*)0x7fff001fee06 = t272;
    *(uint8_t*)0x7fff001fee05 = t273;
    *(uint8_t*)0x7fff001fee04 = t274;
    *(uint8_t*)0x7fff001fee03 = t275;
    *(uint8_t*)0x7fff001fee02 = t276;
    *(uint8_t*)0x7fff001fee01 = t277;
    *(uint64_t*)0x7fff001fee00 = v3711;

    // 0x140cc2dfd: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t278;
    *(uint8_t*)0x7fff001fed56 = t279;
    *(uint8_t*)0x7fff001fed55 = t280;
    *(uint8_t*)0x7fff001fed54 = t281;
    *(uint8_t*)0x7fff001fed53 = t282;
    *(uint8_t*)0x7fff001fed52 = t283;
    *(uint8_t*)0x7fff001fed51 = t284;
    *(uint64_t*)0x7fff001fed50 = v3724;

    // 0x140cc2e2f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xcd;
    *(uint8_t*)0x7fff001fed7e = 0x6b;
    *(uint8_t*)0x7fff001fed7d = 0x18;
    *(uint8_t*)0x7fff001fed7c = 0x50;
    *(uint8_t*)0x7fff001fed7b = 0x94;
    *(uint8_t*)0x7fff001fed7a = 0x5a;
    *(uint8_t*)0x7fff001fed79 = 0x15;
    *(uint64_t*)0x7fff001fed78 = v3771;

    // 0x140cc2e8e: mov qword ptr [rcx + r11], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3896;

    // 0x140cc2f6f: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xbe;
    *(uint8_t*)0x7fff001fed66 = 0xa7;
    *(uint8_t*)0x7fff001fed65 = 0x6d;
    *(uint8_t*)0x7fff001fed64 = 0x45;
    *(uint8_t*)0x7fff001fed63 = 0x79;
    *(uint8_t*)0x7fff001fed62 = 0x40;
    *(uint8_t*)0x7fff001fed61 = 0xc6;
    *(uint64_t*)0x7fff001fed60 = v4159;

    // 0x140cc2fc5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x85ee862d035232a;

    // 0x140cc2fd5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4275;

    // 0x140cc308d: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4490;

    // 0x140cc30e6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdc5cbf322a0608cf;

    // 0x140cc311b: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4659;

    // 0x140cc31d7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t285;
    *(uint8_t*)0x7fff001feda6 = t286;
    *(uint8_t*)0x7fff001feda5 = t287;
    *(uint8_t*)0x7fff001feda4 = t288;
    *(uint8_t*)0x7fff001feda3 = t289;
    *(uint8_t*)0x7fff001feda2 = t290;
    *(uint8_t*)0x7fff001feda1 = t291;
    *(uint64_t*)0x7fff001feda0 = v4886;

    // 0x140cc3220: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t292;
    *(uint8_t*)0x7fff001fed9e = t293;
    *(uint8_t*)0x7fff001fed9d = t294;
    *(uint8_t*)0x7fff001fed9c = t295;
    *(uint8_t*)0x7fff001fed9b = t296;
    *(uint8_t*)0x7fff001fed9a = t297;
    *(uint8_t*)0x7fff001fed99 = t298;
    *(uint64_t*)0x7fff001fed98 = v4968;

    // 0x140cc3241: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t299;
    *(uint8_t*)0x7fff001fedae = t300;
    *(uint8_t*)0x7fff001fedad = t301;
    *(uint8_t*)0x7fff001fedac = t302;
    *(uint8_t*)0x7fff001fedab = t303;
    *(uint8_t*)0x7fff001fedaa = t304;
    *(uint8_t*)0x7fff001feda9 = t305;
    *(uint64_t*)0x7fff001feda8 = v5008;

    // 0x140cc3260: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5049;

    // 0x140cc3279: and ecx, edx
    *(bytes<0>*)<sym> = t306;

    // 0x140cc327e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t307;
    *(uint8_t*)0x7fff001fee1e = t308;
    *(uint8_t*)0x7fff001fee1d = t309;
    *(uint8_t*)0x7fff001fee1c = t310;
    *(uint8_t*)0x7fff001fee1b = t311;
    *(uint8_t*)0x7fff001fee1a = t312;
    *(uint8_t*)0x7fff001fee19 = t313;
    *(uint64_t*)0x7fff001fee18 = v5087;

    // 0x140cc32b1: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t314;
    *(uint8_t*)0x7fff001fed96 = t315;
    *(uint8_t*)0x7fff001fed95 = t316;
    *(uint8_t*)0x7fff001fed94 = t317;
    *(uint8_t*)0x7fff001fed93 = t318;
    *(uint8_t*)0x7fff001fed92 = t319;
    *(uint8_t*)0x7fff001fed91 = t320;
    *(uint64_t*)0x7fff001fed90 = v5158;

    // 0x140cc3397: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5424;

    // 0x140cc33e1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdc3e17b5aa4b2242;

    // 0x140cc3420: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x9b;
    *(uint8_t*)0x7fff001fee0e = 0x37;
    *(uint8_t*)0x7fff001fee0d = 0xae;
    *(uint8_t*)0x7fff001fee0c = 0x3;
    *(uint8_t*)0x7fff001fee0b = 0xd4;
    *(uint8_t*)0x7fff001fee0a = 0xea;
    *(uint8_t*)0x7fff001fee09 = 0x68;
    *(uint64_t*)0x7fff001fee08 = v5587;

    // 0x140cc34d7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t321;
    *(uint8_t*)0x7fff001fee26 = t322;
    *(uint8_t*)0x7fff001fee25 = t323;
    *(uint8_t*)0x7fff001fee24 = t324;
    *(uint8_t*)0x7fff001fee23 = t325;
    *(uint8_t*)0x7fff001fee22 = t326;
    *(uint8_t*)0x7fff001fee21 = t327;
    *(uint64_t*)0x7fff001fee20 = v5853;

    // 0x140cc3558: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5531;

    // 0x140cc35f2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t328;
    *(uint8_t*)0x7fff001fee06 = t329;
    *(uint8_t*)0x7fff001fee05 = t330;
    *(uint8_t*)0x7fff001fee04 = t331;
    *(uint8_t*)0x7fff001fee03 = t332;
    *(uint8_t*)0x7fff001fee02 = t333;
    *(uint8_t*)0x7fff001fee01 = t334;
    *(uint64_t*)0x7fff001fee00 = v6179;

    // 0x140cc35fa: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t328;
    *(uint8_t*)0x7fff001fee46 = t329;
    *(uint8_t*)0x7fff001fee45 = t330;
    *(uint8_t*)0x7fff001fee44 = t331;
    *(uint8_t*)0x7fff001fee43 = t332;
    *(uint8_t*)0x7fff001fee42 = t333;
    *(uint8_t*)0x7fff001fee41 = t334;
    *(uint64_t*)0x7fff001fee40 = v6179;

    // 0x140cc3601: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
    *(uint64_t*)0x7fff001fee48 = v6205;

    // 0x140cc3605: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t342;
    *(uint8_t*)0x7fff001fee76 = t343;
    *(uint8_t*)0x7fff001fee75 = t344;
    *(uint8_t*)0x7fff001fee74 = t345;
    *(uint8_t*)0x7fff001fee73 = t346;
    *(uint8_t*)0x7fff001fee72 = t347;
    *(uint8_t*)0x7fff001fee71 = t348;
    *(uint64_t*)0x7fff001fee70 = v6043;

    // 0x140cc3609: mov qword ptr [rcx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v6102;

    // 0x140cc3610: mov qword ptr [rcx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t356;
    *(uint8_t*)0x7fff001fef36 = t357;
    *(uint8_t*)0x7fff001fef35 = t358;
    *(uint8_t*)0x7fff001fef34 = t359;
    *(uint8_t*)0x7fff001fef33 = t360;
    *(uint8_t*)0x7fff001fef32 = t361;
    *(uint8_t*)0x7fff001fef31 = t362;
    *(uint64_t*)0x7fff001fef30 = v6128;

    // 0x140cc361f: movzx edx, dl
    *(bytes<0>*)<sym> = t363;
    *(bytes<0>*)<sym> = t364;

    // 0x140cc362f: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t365;
    *(uint8_t*)0x7fff001fef3e = t366;
    *(uint8_t*)0x7fff001fef3d = t367;
    *(uint8_t*)0x7fff001fef3c = t368;
    *(uint8_t*)0x7fff001fef3b = t369;
    *(uint8_t*)0x7fff001fef3a = t370;
    *(uint8_t*)0x7fff001fef39 = t371;
    *(uint64_t*)0x7fff001fef38 = v6289;

    // 0x140cc375b: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
    *(uint64_t*)0x7fff001fefb0 = v6604;

    // 0x140cc3792: mov qword ptr [r12 + 0x198], rbx
    *(uint8_t*)0x7fff001fefdf = t379;
    *(uint8_t*)0x7fff001fefde = t380;
    *(uint8_t*)0x7fff001fefdd = t381;
    *(uint8_t*)0x7fff001fefdc = t382;
    *(uint8_t*)0x7fff001fefdb = t383;
    *(uint8_t*)0x7fff001fefda = t384;
    *(uint8_t*)0x7fff001fefd9 = t385;
    *(uint64_t*)0x7fff001fefd8 = v6675;

    // 0x14049e1e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x14049e1e8;

    // 0x14049e1f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x14049e1f4;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;
```

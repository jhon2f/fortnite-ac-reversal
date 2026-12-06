# Devirtualized pseudocode — chain adll_182222abc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182222abc` |
| seed | `0x29cabea7649b827a` |
| insns_emulated | `1184` |
| expected_insns | `1093` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1033 |
| raw mem_writes | 1520 |
| stmts after lifting | 2553 |
| constant-only writes before fold | 1332 |
| constant-only writes after fold  | 1332 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 715 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x182a36666e41c89f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2839)
    t2 = (v2962 + v2943)
    t3 = (v2983 + v2904)
    t4 = (v3800 - v2839)
    t5 = (v3969 + v3069)
    t6 = (v3976 - v3960)
    t7 = (v4014 + v3995)
    t8 = (v4048 - v4024)
    t9 = (v4064 + v4056)
   t10 = (v4024 + v3960)
   t11 = (v4082 + v4074)
   t12 = (v4084 + v4092)
   t13 = (v4469 - v2839)
   t14 = (v4481 + v4471)
   t15 = (v4496 + v4488)
   t16 = (v2839 + v4527)
   t17 = (v4471 - v4527)
   t18 = (v4558 + v4539)
   t19 = (v4576 + v4539)
   t20 = (v4531 + v4591)
   t21 = (v4583 - v4591)
   t22 = (v4615 ^ v4611)
   t23 = (v4617 * v4611)
   t24 = (v4628 >> 0x3c)
   t25 = (v4637 >> 0x20)
   t26 = (v4639 >> (zext<64>(extract<7:0>(v4630)) & 0x3f))
   t27 = (v4653 + v4603)
   t28 = (v4646 ^ v4624)
   t29 = (v4663 * v4611)
   t30 = (v4676 ^ v4674)
   t31 = (v4680 * v4674)
   t32 = (v4691 >> 0x3c)
   t33 = (v4700 >> 0x20)
   t34 = (v4702 >> (zext<64>(extract<7:0>(v4693)) & 0x3f))
   t35 = (v4613 ^ v4716)
   t36 = (v4718 * v4716)
   t37 = (v4729 >> 0x3c)
   t38 = (v4738 >> 0x20)
   t39 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t40 = (v4709 ^ v4687)
   t41 = (v4754 * v4674)
   t42 = (v4747 ^ v4725)
   t43 = (v4765 * v4716)
   t44 = (v4772 ^ v4670)
   t45 = (v4783 ^ v4776)
   t46 = (v4794 ^ v4792)
   t47 = (v4796 * v4792)
   t48 = (v4807 >> 0x3c)
   t49 = (v4816 >> 0x20)
   t50 = (v4818 >> (zext<64>(extract<7:0>(v4809)) & 0x3f))
   t51 = (v4825 ^ v4803)
   t52 = (v4832 * v4792)
   t53 = (v4839 ^ v4670)
   t54 = (v4850 ^ v4843)
   t55 = (v4761 ^ v4670)
   t56 = (v4881 + v4863)
   t57 = (v4852 | v4785)
   t58 = concat(0x0, ((v4903 == 1) ? 0x1 : 0x0))
   t59 = (v4909 ^ v4907)
   t60 = (v4911 * v4907)
   t61 = (v4922 >> 0x3c)
   t62 = (v4931 >> 0x20)
   t63 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
   t64 = (v4940 ^ v4918)
   t65 = (v4947 * v4907)
   t66 = (v4954 ^ v4670)
   t67 = concat(0x0, ((v4973 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4981)
   t69 = (v4883 * v4982)
   t70 = (v5209 - v5185)
   t71 = (v5219 + v5185)
   t72 = (v5415 - v5407)
   t73 = (v5425 + v5417)
   t74 = (v5643 - v5439)
   t75 = (v5869 - v5439)
   t76 = (v5871 - v5666)
   t77 = (v5929 + v5879)
   t78 = (v6110 + v5439)
   t79 = (v6120 - v6112)
   t80 = (v6313 - v5439)
   t81 = (v6315 - v5666)
   t82 = (v6331 - v6130)
   t83 = (v6347 + v6339)
   t84 = (v6112 + v3004)
   t85 = (v6357 + v6130)
   t86 = (v6373 + v6365)
   t87 = (v6406 * v6408)
   t88 = (v6408 + v6414)
   t89 = (v6410 + v6414)
   t90 = (v6456 * v2985)
   t91 = (v6466 - v6458)
   t92 = (v6495 + v6474)
   t93 = (v6533 + v6462)
   t94 = (v6535 - v6482)
   t95 = (v6543 - v6518)
   t96 = (v6559 + v6551)
   t97 = (v6594 - v6596)
   t98 = (v6617 * v6598)
   t99 = (v6596 + v6619)
  t100 = (v5889 - v6634)
  t101 = (v6573 - v6634)
  t102 = (v6680 - v6663)
  t103 = (v6653 - v6713)
  t104 = (v6792 * v6454)
  t105 = (v6798 + v6794)
  t106 = (v6794 - v6810)
  t107 = (v6833 + v6825)
  t108 = (v6866 + v6858)
  t109 = (v6907 + v6905)
  t110 = (v6909 * v6454)
  t111 = (v6921 - v6911)
  t112 = (v6929 + v6905)
  t113 = (v6973 | v6454)
  t114 = (v6984 - v6982)
  t115 = (v6994 * v6454)
  t116 = (v6454 * v6986)
  t117 = (v7000 + v6982)
  t118 = (v7006 - v7012)
  t119 = (v7008 - v7012)
  t120 = (v7048 - v7044)
  t121 = (v7044 + v7000)
  t122 = (v6986 - v7083)
  t123 = (v7124 * v7126)
  t124 = (v7126 + v6917)
  t125 = (v7128 + v6917)
  t126 = (v6917 - v6911)
  t127 = (v6905 - v6956)
  t128 = (v7186 + v2964)
  t129 = (v7219 * v3069)
  t130 = (v7221 + v7225)
  t131 = (v7227 - v7235)
  t132 = (v7237 - v7245)
  t133 = (v7247 - v7255)
  t134 = (v7265 + v7257)
  t135 = (v7277 - v7235)
  t136 = (v7302 - v7245)
  t137 = (v7310 - v7255)
  t138 = (v7334 + v7326)
  t139 = (v7245 + v7235)
  t140 = (v7363 - v7365)
  t141 = (v7367 - v7375)
  t142 = (v7377 - v7385)
  t143 = (v7365 + v7375)
  t144 = (v7375 + v6619)
  t145 = (v7591 - v7589)
  t146 = (v7601 + v7593)
  t147 = (v7623 - v7615)
  t148 = (v7633 + v7625)
  t149 = (v7660 - v7615)
  t150 = (v7678 + v7670)
  t151 = (v6858 - v6876)
  t152 = (v7707 + v7699)
  t153 = (v7740 + v7732)
  t154 = (v7732 - v7752)
  t155 = (v7775 + v7767)
  t156 = (v7785 - v7070)
  t157 = (v7810 - v7795)
  t158 = (v7178 - v6956)
  t159 = (v6929 + v7186)
  t160 = (v7211 - v6911)
  t161 = (v7882 - v7859)
  t162 = (v7917 - v7344)
  t163 = (v7919 - v6742)
  t164 = (v7935 - v7902)
  t165 = (v6721 - v7418)
  t166 = (v6598 - v7456)
  t167 = (v7983 - v6757)
  t168 = (v7985 - v7968)
  t169 = (v8138 * v8140)
  t170 = (v8146 - v8142)
  t171 = (v8140 - v8142)
  t172 = (v8142 + v8130)
  t173 = (v8184 + v8192)
  t174 = (v8230 + v7070)
  t175 = (v8232 + v7795)
  t176 = (v6975 * v8269)
  t177 = (v8275 - v8271)
  t178 = (v8269 - v8271)
  t179 = (v8271 + v8319)
  t180 = (v8335 + v8305)
  t181 = (v6911 + v8319)
  t182 = (v8362 + v6956)
  t183 = (v8378 + v7859)
  t184 = (v8413 + v8130)
  t185 = (v8415 + v6742)
  t186 = (v8431 + v7902)
  t187 = (v8466 + v7443)
  t188 = (v8484 + v7968)
  t189 = (v7615 + v3004)
  t190 = (v8572 + v8564)
  t191 = (v6996 + v3121)
  t192 = (v8601 + v6810)
  t193 = (v8617 + v6876)
  t194 = (v8633 + v7752)
  t195 = (v8657 + v8649)
  t196 = (v8659 + v6387)
  t197 = (v8819 * v8817)
  t198 = (v8825 >> 0x20)
  t199 = (v8834 >> 0x3c)
  t200 = (v8827 >> (zext<64>(extract<7:0>(v8836)) & 0x3f))
  t201 = (v8843 ^ v8821)
  t202 = (v8850 * v8817)
  t203 = (v8857 ^ v8709)
  t204 = (v8868 * v8861)
  t205 = (v8874 ^ v8870)
  t206 = (v8861 * v8891)
  t207 = (v8897 ^ v8893)
  t208 = (v8916 * v8815)
  t209 = extract<127:64>((zext<?>(v8916) * zext<?>(v8815)))
  t210 = extract<63:0>(bvudiv(concat(v8919, v8918), zext<?>(v8719)))
  t211 = extract<63:0>(bvurem(concat(v8919, v8918), zext<?>(v8719)))
  t212 = extract<63:56>(v2056)
  t213 = extract<55:48>(v2056)
  t214 = extract<47:40>(v2056)
  t215 = extract<39:32>(v2056)
  t216 = extract<31:24>(v2056)
  t217 = extract<23:16>(v2056)
  t218 = extract<15:8>(v2056)
  t219 = extract<63:56>(v2055)
  t220 = extract<55:48>(v2055)
  t221 = extract<47:40>(v2055)
  t222 = extract<39:32>(v2055)
  t223 = extract<31:24>(v2055)
  t224 = extract<23:16>(v2055)
  t225 = extract<15:8>(v2055)
  t226 = extract<63:56>(v2049)
  t227 = extract<55:48>(v2049)
  t228 = extract<47:40>(v2049)
  t229 = extract<39:32>(v2049)
  t230 = extract<31:24>(v2049)
  t231 = extract<23:16>(v2049)
  t232 = extract<15:8>(v2049)
  t233 = extract<63:56>(v2053)
  t234 = extract<55:48>(v2053)
  t235 = extract<47:40>(v2053)
  t236 = extract<39:32>(v2053)
  t237 = extract<31:24>(v2053)
  t238 = extract<23:16>(v2053)
  t239 = extract<15:8>(v2053)
  t240 = extract<63:56>(v2054)
  t241 = extract<55:48>(v2054)
  t242 = extract<47:40>(v2054)
  t243 = extract<39:32>(v2054)
  t244 = extract<31:24>(v2054)
  t245 = extract<23:16>(v2054)
  t246 = extract<15:8>(v2054)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2059)
  t255 = extract<55:48>(v2059)
  t256 = extract<47:40>(v2059)
  t257 = extract<39:32>(v2059)
  t258 = extract<31:24>(v2059)
  t259 = extract<23:16>(v2059)
  t260 = extract<15:8>(v2059)
  t261 = extract<63:56>(v2058)
  t262 = extract<55:48>(v2058)
  t263 = extract<47:40>(v2058)
  t264 = extract<39:32>(v2058)
  t265 = extract<31:24>(v2058)
  t266 = extract<23:16>(v2058)
  t267 = extract<15:8>(v2058)
  t268 = extract<63:56>(v2057)
  t269 = extract<55:48>(v2057)
  t270 = extract<47:40>(v2057)
  t271 = extract<39:32>(v2057)
  t272 = extract<31:24>(v2057)
  t273 = extract<23:16>(v2057)
  t274 = extract<15:8>(v2057)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2792)
  t290 = extract<55:48>(v2792)
  t291 = extract<47:40>(v2792)
  t292 = extract<39:32>(v2792)
  t293 = extract<31:24>(v2792)
  t294 = extract<23:16>(v2792)
  t295 = extract<15:8>(v2792)
  t296 = extract<63:56>(v2964)
  t297 = extract<55:48>(v2964)
  t298 = extract<47:40>(v2964)
  t299 = extract<39:32>(v2964)
  t300 = extract<31:24>(v2964)
  t301 = extract<23:16>(v2964)
  t302 = extract<15:8>(v2964)
  t303 = extract<63:56>(v2985)
  t304 = extract<55:48>(v2985)
  t305 = extract<47:40>(v2985)
  t306 = extract<39:32>(v2985)
  t307 = extract<31:24>(v2985)
  t308 = extract<23:16>(v2985)
  t309 = extract<15:8>(v2985)
  t310 = extract<63:56>(v3017)
  t311 = extract<55:48>(v3017)
  t312 = extract<47:40>(v3017)
  t313 = extract<39:32>(v3017)
  t314 = extract<31:24>(v3017)
  t315 = extract<23:16>(v3017)
  t316 = extract<15:8>(v3017)
  t317 = extract<63:56>(v3043)
  t318 = extract<55:48>(v3043)
  t319 = extract<47:40>(v3043)
  t320 = extract<39:32>(v3043)
  t321 = extract<31:24>(v3043)
  t322 = extract<23:16>(v3043)
  t323 = extract<15:8>(v3043)
  t324 = extract<63:56>(v3056)
  t325 = extract<55:48>(v3056)
  t326 = extract<47:40>(v3056)
  t327 = extract<39:32>(v3056)
  t328 = extract<31:24>(v3056)
  t329 = extract<23:16>(v3056)
  t330 = extract<15:8>(v3056)
  t331 = extract<63:56>(v3069)
  t332 = extract<55:48>(v3069)
  t333 = extract<47:40>(v3069)
  t334 = extract<39:32>(v3069)
  t335 = extract<31:24>(v3069)
  t336 = extract<23:16>(v3069)
  t337 = extract<15:8>(v3069)
  t338 = extract<63:56>(v3082)
  t339 = extract<55:48>(v3082)
  t340 = extract<47:40>(v3082)
  t341 = extract<39:32>(v3082)
  t342 = extract<31:24>(v3082)
  t343 = extract<23:16>(v3082)
  t344 = extract<15:8>(v3082)
  t345 = extract<63:56>(v3095)
  t346 = extract<55:48>(v3095)
  t347 = extract<47:40>(v3095)
  t348 = extract<39:32>(v3095)
  t349 = extract<31:24>(v3095)
  t350 = extract<23:16>(v3095)
  t351 = extract<15:8>(v3095)
  t352 = extract<63:56>(v3976)
  t353 = extract<55:48>(v3976)
  t354 = extract<47:40>(v3976)
  t355 = extract<39:32>(v3976)
  t356 = extract<31:24>(v3976)
  t357 = extract<23:16>(v3976)
  t358 = extract<15:8>(v3976)
  t359 = extract<63:56>(v4096)
  t360 = extract<55:48>(v4096)
  t361 = extract<47:40>(v4096)
  t362 = extract<39:32>(v4096)
  t363 = extract<31:24>(v4096)
  t364 = extract<23:16>(v4096)
  t365 = extract<15:8>(v4096)
  t366 = extract<63:56>(v4863)
  t367 = extract<55:48>(v4863)
  t368 = extract<47:40>(v4863)
  t369 = extract<39:32>(v4863)
  t370 = extract<31:24>(v4863)
  t371 = extract<23:16>(v4863)
  t372 = extract<15:8>(v4863)
  t373 = (v4958 - v4965)
  t374 = (extract<31:0>(v4979) & extract<31:0>(v4905))
  t375 = extract<63:56>(v4982)
  t376 = extract<55:48>(v4982)
  t377 = extract<47:40>(v4982)
  t378 = extract<39:32>(v4982)
  t379 = extract<31:24>(v4981)
  t380 = extract<23:16>(v4981)
  t381 = extract<15:8>(v4981)
  t382 = extract<63:56>(v6387)
  t383 = extract<55:48>(v6387)
  t384 = extract<47:40>(v6387)
  t385 = extract<39:32>(v6387)
  t386 = extract<31:24>(v6387)
  t387 = extract<23:16>(v6387)
  t388 = extract<15:8>(v6387)
  t389 = extract<63:56>(v6416)
  t390 = extract<55:48>(v6416)
  t391 = extract<47:40>(v6416)
  t392 = extract<39:32>(v6416)
  t393 = extract<31:24>(v6416)
  t394 = extract<23:16>(v6416)
  t395 = extract<15:8>(v6416)
  t396 = extract<63:56>(v6435)
  t397 = extract<55:48>(v6435)
  t398 = extract<47:40>(v6435)
  t399 = extract<39:32>(v6435)
  t400 = extract<31:24>(v6435)
  t401 = extract<23:16>(v6435)
  t402 = extract<15:8>(v6435)
  t403 = extract<63:56>(v6458)
  t404 = extract<55:48>(v6458)
  t405 = extract<47:40>(v6458)
  t406 = extract<39:32>(v6458)
  t407 = extract<31:24>(v6458)
  t408 = extract<23:16>(v6458)
  t409 = extract<15:8>(v6458)
  t410 = extract<63:56>(v6518)
  t411 = extract<55:48>(v6518)
  t412 = extract<47:40>(v6518)
  t413 = extract<39:32>(v6518)
  t414 = extract<31:24>(v6518)
  t415 = extract<23:16>(v6518)
  t416 = extract<15:8>(v6518)
  t417 = extract<63:56>(v6598)
  t418 = extract<55:48>(v6598)
  t419 = extract<47:40>(v6598)
  t420 = extract<39:32>(v6598)
  t421 = extract<31:24>(v6598)
  t422 = extract<23:16>(v6598)
  t423 = extract<15:8>(v6598)
  t424 = extract<63:56>(v6619)
  t425 = extract<55:48>(v6619)
  t426 = extract<47:40>(v6619)
  t427 = extract<39:32>(v6619)
  t428 = extract<31:24>(v6619)
  t429 = extract<23:16>(v6619)
  t430 = extract<15:8>(v6619)
  t431 = extract<63:56>(v6634)
  t432 = extract<55:48>(v6634)
  t433 = extract<47:40>(v6634)
  t434 = extract<39:32>(v6634)
  t435 = extract<31:24>(v6634)
  t436 = extract<23:16>(v6634)
  t437 = extract<15:8>(v6634)
  t438 = extract<63:56>(v6663)
  t439 = extract<55:48>(v6663)
  t440 = extract<47:40>(v6663)
  t441 = extract<39:32>(v6663)
  t442 = extract<31:24>(v6663)
  t443 = extract<23:16>(v6663)
  t444 = extract<15:8>(v6663)
  t445 = extract<63:56>(v6721)
  t446 = extract<55:48>(v6721)
  t447 = extract<47:40>(v6721)
  t448 = extract<39:32>(v6721)
  t449 = extract<31:24>(v6721)
  t450 = extract<23:16>(v6721)
  t451 = extract<15:8>(v6721)
  t452 = extract<63:56>(v6742)
  t453 = extract<55:48>(v6742)
  t454 = extract<47:40>(v6742)
  t455 = extract<39:32>(v6742)
  t456 = extract<31:24>(v6742)
  t457 = extract<23:16>(v6742)
  t458 = extract<15:8>(v6742)
  t459 = extract<63:56>(v6757)
  t460 = extract<55:48>(v6757)
  t461 = extract<47:40>(v6757)
  t462 = extract<39:32>(v6757)
  t463 = extract<31:24>(v6757)
  t464 = extract<23:16>(v6757)
  t465 = extract<15:8>(v6757)
  t466 = extract<63:56>(v6810)
  t467 = extract<55:48>(v6810)
  t468 = extract<47:40>(v6810)
  t469 = extract<39:32>(v6810)
  t470 = extract<31:24>(v6810)
  t471 = extract<23:16>(v6810)
  t472 = extract<15:8>(v6810)
  t473 = extract<63:56>(v6876)
  t474 = extract<55:48>(v6876)
  t475 = extract<47:40>(v6876)
  t476 = extract<39:32>(v6876)
  t477 = extract<31:24>(v6876)
  t478 = extract<23:16>(v6876)
  t479 = extract<15:8>(v6876)
  t480 = extract<63:56>(v6929)
  t481 = extract<55:48>(v6929)
  t482 = extract<47:40>(v6929)
  t483 = extract<39:32>(v6929)
  t484 = extract<31:24>(v6929)
  t485 = extract<23:16>(v6929)
  t486 = extract<15:8>(v6929)
  t487 = extract<63:56>(v6956)
  t488 = extract<55:48>(v6956)
  t489 = extract<47:40>(v6956)
  t490 = extract<39:32>(v6956)
  t491 = extract<31:24>(v6956)
  t492 = extract<23:16>(v6956)
  t493 = extract<15:8>(v6956)
  t494 = extract<63:56>(v7012)
  t495 = extract<55:48>(v7012)
  t496 = extract<47:40>(v7012)
  t497 = extract<39:32>(v7012)
  t498 = extract<31:24>(v7012)
  t499 = extract<23:16>(v7012)
  t500 = extract<15:8>(v7012)
  t501 = extract<63:56>(v7025)
  t502 = extract<55:48>(v7025)
  t503 = extract<47:40>(v7025)
  t504 = extract<39:32>(v7025)
  t505 = extract<31:24>(v7025)
  t506 = extract<23:16>(v7025)
  t507 = extract<15:8>(v7025)
  t508 = extract<63:56>(v7070)
  t509 = extract<55:48>(v7070)
  t510 = extract<47:40>(v7070)
  t511 = extract<39:32>(v7070)
  t512 = extract<31:24>(v7070)
  t513 = extract<23:16>(v7070)
  t514 = extract<15:8>(v7070)
  t515 = extract<63:56>(v7099)
  t516 = extract<55:48>(v7099)
  t517 = extract<47:40>(v7099)
  t518 = extract<39:32>(v7099)
  t519 = extract<31:24>(v7099)
  t520 = extract<23:16>(v7099)
  t521 = extract<15:8>(v7099)
  t522 = extract<63:56>(v7132)
  t523 = extract<55:48>(v7132)
  t524 = extract<47:40>(v7132)
  t525 = extract<39:32>(v7132)
  t526 = extract<31:24>(v7132)
  t527 = extract<23:16>(v7132)
  t528 = extract<15:8>(v7132)
  t529 = extract<63:56>(v7151)
  t530 = extract<55:48>(v7151)
  t531 = extract<47:40>(v7151)
  t532 = extract<39:32>(v7151)
  t533 = extract<31:24>(v7151)
  t534 = extract<23:16>(v7151)
  t535 = extract<15:8>(v7151)
  t536 = extract<63:56>((v6929 + v7186))
  t537 = extract<55:48>((v6929 + v7186))
  t538 = extract<47:40>((v6929 + v7186))
  t539 = extract<39:32>((v6929 + v7186))
  t540 = extract<31:24>((v6929 + v7186))
  t541 = extract<23:16>((v6929 + v7186))
  t542 = extract<15:8>((v6929 + v7186))
  t543 = extract<63:56>(v7344)
  t544 = extract<55:48>(v7344)
  t545 = extract<47:40>(v7344)
  t546 = extract<39:32>(v7344)
  t547 = extract<31:24>(v7344)
  t548 = extract<23:16>(v7344)
  t549 = extract<15:8>(v7344)
  t550 = extract<63:56>((v6721 - v7418))
  t551 = extract<55:48>((v6721 - v7418))
  t552 = extract<47:40>((v6721 - v7418))
  t553 = extract<39:32>((v6721 - v7418))
  t554 = extract<31:24>((v6721 - v7418))
  t555 = extract<23:16>((v6721 - v7418))
  t556 = extract<15:8>((v6721 - v7418))
  t557 = extract<63:56>(v7443)
  t558 = extract<55:48>(v7443)
  t559 = extract<47:40>(v7443)
  t560 = extract<39:32>(v7443)
  t561 = extract<31:24>(v7443)
  t562 = extract<23:16>(v7443)
  t563 = extract<15:8>(v7443)
  t564 = extract<63:56>((v6598 - v7456))
  t565 = extract<55:48>((v6598 - v7456))
  t566 = extract<47:40>((v6598 - v7456))
  t567 = extract<39:32>((v6598 - v7456))
  t568 = extract<31:24>((v6598 - v7456))
  t569 = extract<23:16>((v6598 - v7456))
  t570 = extract<15:8>((v6598 - v7456))
  t571 = extract<63:56>(v7680)
  t572 = extract<55:48>(v7680)
  t573 = extract<47:40>(v7680)
  t574 = extract<39:32>(v7680)
  t575 = extract<31:24>(v7680)
  t576 = extract<23:16>(v7680)
  t577 = extract<15:8>(v7680)
  t578 = extract<63:56>(v7752)
  t579 = extract<55:48>(v7752)
  t580 = extract<47:40>(v7752)
  t581 = extract<39:32>(v7752)
  t582 = extract<31:24>(v7752)
  t583 = extract<23:16>(v7752)
  t584 = extract<15:8>(v7752)
  t585 = extract<63:56>(v7795)
  t586 = extract<55:48>(v7795)
  t587 = extract<47:40>(v7795)
  t588 = extract<39:32>(v7795)
  t589 = extract<31:24>(v7795)
  t590 = extract<23:16>(v7795)
  t591 = extract<15:8>(v7795)
  t592 = extract<63:56>(v7859)
  t593 = extract<55:48>(v7859)
  t594 = extract<47:40>(v7859)
  t595 = extract<39:32>(v7859)
  t596 = extract<31:24>(v7859)
  t597 = extract<23:16>(v7859)
  t598 = extract<15:8>(v7859)
  t599 = extract<63:56>(v7902)
  t600 = extract<55:48>(v7902)
  t601 = extract<47:40>(v7902)
  t602 = extract<39:32>(v7902)
  t603 = extract<31:24>(v7902)
  t604 = extract<23:16>(v7902)
  t605 = extract<15:8>(v7902)
  t606 = extract<63:56>(v7968)
  t607 = extract<55:48>(v7968)
  t608 = extract<47:40>(v7968)
  t609 = extract<39:32>(v7968)
  t610 = extract<31:24>(v7968)
  t611 = extract<23:16>(v7968)
  t612 = extract<15:8>(v7968)
  t613 = extract<63:56>(v8206)
  t614 = extract<55:48>(v8206)
  t615 = extract<47:40>(v8206)
  t616 = extract<39:32>(v8206)
  t617 = extract<31:24>(v8206)
  t618 = extract<23:16>(v8206)
  t619 = extract<15:8>(v8206)
  t620 = extract<63:56>(v8196)
  t621 = extract<55:48>(v8196)
  t622 = extract<47:40>(v8196)
  t623 = extract<39:32>(v8196)
  t624 = extract<31:24>(v8196)
  t625 = extract<23:16>(v8196)
  t626 = extract<15:8>(v8196)
  t627 = extract<63:56>(v8250)
  t628 = extract<55:48>(v8250)
  t629 = extract<47:40>(v8250)
  t630 = extract<39:32>(v8250)
  t631 = extract<31:24>(v8250)
  t632 = extract<23:16>(v8250)
  t633 = extract<15:8>(v8250)
  t634 = extract<63:56>(v8343)
  t635 = extract<55:48>(v8343)
  t636 = extract<47:40>(v8343)
  t637 = extract<39:32>(v8343)
  t638 = extract<31:24>(v8343)
  t639 = extract<23:16>(v8343)
  t640 = extract<15:8>(v8343)
  t641 = extract<63:56>(v8394)
  t642 = extract<55:48>(v8394)
  t643 = extract<47:40>(v8394)
  t644 = extract<39:32>(v8394)
  t645 = extract<31:24>(v8394)
  t646 = extract<23:16>(v8394)
  t647 = extract<15:8>(v8394)
  t648 = extract<63:56>(v8447)
  t649 = extract<55:48>(v8447)
  t650 = extract<47:40>(v8447)
  t651 = extract<39:32>(v8447)
  t652 = extract<31:24>(v8447)
  t653 = extract<23:16>(v8447)
  t654 = extract<15:8>(v8447)
  t655 = extract<63:56>(v8500)
  t656 = extract<55:48>(v8500)
  t657 = extract<47:40>(v8500)
  t658 = extract<39:32>(v8500)
  t659 = extract<31:24>(v8500)
  t660 = extract<23:16>(v8500)
  t661 = extract<15:8>(v8500)
  t662 = extract<63:56>(v8582)
  t663 = extract<55:48>(v8582)
  t664 = extract<47:40>(v8582)
  t665 = extract<39:32>(v8582)
  t666 = extract<31:24>(v8582)
  t667 = extract<23:16>(v8582)
  t668 = extract<15:8>(v8582)
  t669 = extract<63:56>(v8745)
  t670 = extract<55:48>(v8745)
  t671 = extract<47:40>(v8745)
  t672 = extract<39:32>(v8745)
  t673 = extract<31:24>(v8745)
  t674 = extract<23:16>(v8745)
  t675 = extract<15:8>(v8745)
  t676 = extract<63:56>(v8735)
  t677 = extract<55:48>(v8735)
  t678 = extract<47:40>(v8735)
  t679 = extract<39:32>(v8735)
  t680 = extract<31:24>(v8735)
  t681 = extract<23:16>(v8735)
  t682 = extract<15:8>(v8735)
  t683 = extract<63:56>(v8701)
  t684 = extract<55:48>(v8701)
  t685 = extract<47:40>(v8701)
  t686 = extract<39:32>(v8701)
  t687 = extract<31:24>(v8701)
  t688 = extract<23:16>(v8701)
  t689 = extract<15:8>(v8701)
  t690 = (v8757 & v8876)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18226ea73: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182267f3a: mov rbp, rsp
    rbp = v2770;

    // 0x182267f44: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x182267f50: mov r9, qword ptr [r12 + 0x148]
    r9 = v2484;

    // 0x182267f5f: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x182267f82: sub rdi, rsi
    rdi = t1;

    // 0x182267f85: imul rdi, r13
    rdi = v2841;

    // 0x182267fa0: mov r8, r9
    r8 = v2873;

    // 0x182267fd9: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x182267fde: add rcx, r9
    rcx = t2;

    // 0x182267fe5: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x182267fed: add rcx, rax
    rcx = t3;

    // 0x182267ff7: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x182268002: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x182268014: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2049;

    // 0x18226801d: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x182268026: mov r8, qword ptr [r12 + 0xd8]
    r8 = v2059;

    // 0x182268032: mov rcx, qword ptr [r12 + 0x130]
    rcx = v2057;

    // 0x18226803e: mov r8, qword ptr [r12 + 0x168]
    r8 = v2051;

    // 0x18226804a: mov rcx, qword ptr [r12 + 0x188]
    rcx = v2598;

    // 0x182268059: mov rcx, qword ptr [r12 + 0x190]
    rcx = v2652;

    // 0x182268080: mov r11, r10
    r11 = v3134;

    // 0x18226809b: or rdi, r11
    rdi = v3151;

    // 0x18226809e: mov r11, r10
    r11 = v3134;

    // 0x1822680c4: add r8, rdi
    r8 = v3256;

    // 0x1822680c7: imul r8, r13
    r8 = v3264;

    // 0x1822680dd: mov rdi, rcx
    rdi = v3293;

    // 0x1822680ea: mov r14, r10
    r14 = v3134;

    // 0x1822680f7: mov r15, r10
    r15 = v3134;

    // 0x182268117: add r11, r15
    r11 = v3342;

    // 0x182268137: mov r14, r10
    r14 = v3134;

    // 0x182268153: mov r12, r14
    r12 = v3431;

    // 0x18226815a: or r9, r12
    r9 = v3398;

    // 0x182268189: add r10, r12
    r10 = v3513;

    // 0x18226818c: sub r10, r11
    r10 = v3528;

    // 0x18226818f: add r11, rbx
    r11 = v3351;

    // 0x1822681ac: mov r8, rdx
    r8 = v2818;

    // 0x1822681bf: imul r14, rdi
    r14 = v3582;

    // 0x1822681e3: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3121;

    // 0x1822681fd: imul r15, rcx
    r15 = v3621;

    // 0x18226823d: imul r11, rdi
    r11 = v3723;

    // 0x182268271: imul rbx, rcx
    rbx = v3762;

    // 0x182268278: mov r10, rax
    r10 = v3017;

    // 0x18226827b: sub r10, rsi
    r10 = t4;

    // 0x18226827e: imul r10, r13
    r10 = v3802;

    // 0x182268286: mov r9, r12
    r9 = v3629;

    // 0x1822682a9: imul r11, r13
    r11 = v3854;

    // 0x1822682e4: imul rbx, rdi
    rbx = v3893;

    // 0x182268315: add rbx, qword ptr [rbp - 0x18]
    rbx = t5;

    // 0x18226831d: sub rbx, rax
    rbx = t6;

    // 0x18226832e: add r14, rbx
    r14 = t7;

    // 0x182268331: imul r14, rdi
    r14 = v4016;

    // 0x18226834c: sub rbx, r14
    rbx = t8;

    // 0x182268359: add r15, rbx
    r15 = t9;

    // 0x18226835c: add r14, rax
    r14 = t10;

    // 0x182268369: add rbx, r14
    rbx = t11;

    // 0x18226836c: imul r15, rcx
    r15 = v4066;

    // 0x182268370: add rbx, r15
    rbx = t12;

    // 0x182268373: imul r11, rcx
    r11 = v3950;

    // 0x1822683a5: imul r9, r13
    r9 = v4147;

    // 0x1822683c9: imul rbx, rdi
    rbx = v4186;

    // 0x1822683f3: imul r14, rcx
    r14 = v4225;

    // 0x182268407: mov r15, qword ptr [rbp - 0x98]
    r15 = v3108;

    // 0x18226840e: sub r11, r15
    r11 = v4263;

    // 0x182268425: mov r11, rbx
    r11 = v4282;

    // 0x182268428: imul r11, r13
    r11 = v4301;

    // 0x182268439: sub rbx, r15
    rbx = v4309;

    // 0x182268459: sub rbx, r15
    rbx = v4344;

    // 0x182268470: mov rbx, r12
    rbx = v4361;

    // 0x182268476: add r11, r15
    r11 = v4303;

    // 0x182268479: mov rdx, rdi
    rdx = v3295;

    // 0x182268483: imul r14, rdi
    r14 = v4334;

    // 0x18226848d: imul rbx, rcx
    rbx = v4423;

    // 0x182268491: mov rdi, rcx
    rdi = v3396;

    // 0x1822684a9: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3056;

    // 0x1822684ad: sub rbx, rsi
    rbx = t13;

    // 0x1822684bd: add r9, rbx
    r9 = t14;

    // 0x1822684ca: add r11, r9
    r11 = t15;

    // 0x1822684cd: mov r10, r13
    r10 = v2837;

    // 0x1822684d0: mov r9, r13
    r9 = v2837;

    // 0x1822684d3: imul r9, rbx
    r9 = v4471;

    // 0x1822684d7: mov rcx, qword ptr [r9 + rsi]
    rcx = v3792;

    // 0x1822684df: imul r11, r13
    r11 = v4498;

    // 0x1822684e3: add rsi, r11
    rsi = t16;

    // 0x1822684e6: sub rbx, r11
    rbx = t17;

    // 0x182268503: add r11, rbx
    r11 = t18;

    // 0x182268513: add r9, rbx
    r9 = t19;

    // 0x182268516: imul r11, rdx
    r11 = v4566;

    // 0x18226851a: add rsi, r11
    rsi = t20;

    // 0x18226851d: sub r9, r11
    r9 = t21;

    // 0x18226852a: mov r12, qword ptr [rbp - 8]
    r12 = v3082;

    // 0x18226852e: mov r15, r12
    r15 = v4613;

    // 0x182268531: xor r15, r14
    r15 = t22;

    // 0x182268534: imul r15, r14
    r15 = t23;

    // 0x182268538: mov rcx, r15
    rcx = v4624;

    // 0x18226853b: shr rcx, 0x3c
    rcx = t24;

    // 0x18226853f: mov r11, r15
    r11 = v4624;

    // 0x182268542: shr r11, 0x20
    r11 = t25;

    // 0x182268546: shr r11, cl
    r11 = t26;

    // 0x182268553: add rbx, r9
    rbx = t27;

    // 0x182268556: xor r11, r15
    r11 = t28;

    // 0x182268559: imul r11, r14
    r11 = t29;

    // 0x182268567: mov r14, r12
    r14 = v4613;

    // 0x18226856a: mov rdx, r12
    rdx = v4613;

    // 0x18226856d: xor r14, r9
    r14 = t30;

    // 0x182268570: imul r14, r9
    r14 = t31;

    // 0x182268574: mov rcx, r14
    rcx = v4687;

    // 0x182268577: shr rcx, 0x3c
    rcx = t32;

    // 0x18226857b: mov rax, r14
    rax = v4687;

    // 0x18226857e: shr rax, 0x20
    rax = t33;

    // 0x182268582: shr rax, cl
    rax = t34;

    // 0x18226858f: xor r12, r15
    r12 = t35;

    // 0x182268592: imul r12, r15
    r12 = t36;

    // 0x182268596: mov rcx, r12
    rcx = v4725;

    // 0x182268599: shr rcx, 0x3c
    rcx = t37;

    // 0x18226859d: mov r13, r12
    r13 = v4725;

    // 0x1822685a0: shr r13, 0x20
    r13 = t38;

    // 0x1822685a4: shr r13, cl
    r13 = t39;

    // 0x1822685a7: xor rax, r14
    rax = t40;

    // 0x1822685aa: imul rax, r9
    rax = t41;

    // 0x1822685ae: xor r13, r12
    r13 = t42;

    // 0x1822685b1: imul r13, r15
    r13 = t43;

    // 0x1822685b5: xor r13, r11
    r13 = t44;

    // 0x1822685c2: xor r15, r13
    r15 = t45;

    // 0x1822685cf: mov r14, rdx
    r14 = v4678;

    // 0x1822685d2: xor r14, r9
    r14 = t46;

    // 0x1822685d5: imul r14, r9
    r14 = t47;

    // 0x1822685d9: mov rcx, r14
    rcx = v4803;

    // 0x1822685dc: shr rcx, 0x3c
    rcx = t48;

    // 0x1822685e0: mov r12, r14
    r12 = v4803;

    // 0x1822685e3: shr r12, 0x20
    r12 = t49;

    // 0x1822685e7: shr r12, cl
    r12 = t50;

    // 0x1822685ea: xor r12, r14
    r12 = t51;

    // 0x1822685ed: imul r12, r9
    r12 = t52;

    // 0x1822685f1: xor r12, r11
    r12 = t53;

    // 0x1822685fe: xor rcx, r12
    rcx = t54;

    // 0x182268601: imul rbx, rdi
    rbx = v4655;

    // 0x182268605: xor rax, r11
    rax = t55;

    // 0x182268619: add r9, rax
    r9 = t56;

    // 0x18226861f: or rcx, r15
    rcx = t57;

    // 0x182268622: sete r14b
    r14 = t58;

    // 0x182268630: mov r12, rdx
    r12 = v4678;

    // 0x182268633: xor r12, r15
    r12 = t59;

    // 0x182268636: imul r12, r15
    r12 = t60;

    // 0x18226863a: mov rcx, r12
    rcx = v4918;

    // 0x18226863d: shr rcx, 0x3c
    rcx = t61;

    // 0x182268641: mov r13, r12
    r13 = v4918;

    // 0x182268644: shr r13, 0x20
    r13 = t62;

    // 0x182268648: shr r13, cl
    r13 = t63;

    // 0x18226864b: xor r13, r12
    r13 = t64;

    // 0x18226864e: imul r13, r15
    r13 = t65;

    // 0x182268652: xor r13, r11
    r13 = t66;

    // 0x18226866c: sete r13b
    r13 = t67;

    // 0x182268670: and r13d, r14d
    r13 = t68;

    // 0x182268681: mov r14, rax
    r14 = v4975;

    // 0x182268684: xor r14, rbx
    r14 = v5000;

    // 0x18226868b: mov rcx, r14
    rcx = v5011;

    // 0x182268692: mov r11, r14
    r11 = v5011;

    // 0x1822686a6: mov r12, rax
    r12 = v4975;

    // 0x1822686a9: xor r12, r15
    r12 = v5040;

    // 0x1822686b0: mov rcx, r12
    rcx = v5051;

    // 0x1822686b7: mov rsi, r12
    rsi = v5051;

    // 0x1822686e9: mov r14, rax
    r14 = v4975;

    // 0x1822686ec: xor r14, r11
    r14 = v5118;

    // 0x1822686f3: mov rcx, r14
    rcx = v5129;

    // 0x1822686fa: mov r15, r14
    r15 = v5129;

    // 0x18226871b: imul r9, r13
    r9 = t69;

    // 0x182268736: sub r11, r9
    r11 = t70;

    // 0x182268739: imul r11, rdx
    r11 = v5211;

    // 0x18226874d: mov r15, rax
    r15 = v4975;

    // 0x182268750: xor r15, r14
    r15 = v5232;

    // 0x182268757: mov rcx, r15
    rcx = v5243;

    // 0x18226875e: mov r12, r15
    r12 = v5243;

    // 0x182268787: mov rdi, rdx
    rdi = v5314;

    // 0x182268794: mov r14, rax
    r14 = v4975;

    // 0x182268797: xor r14, rbx
    r14 = v5318;

    // 0x18226879e: mov rcx, r14
    rcx = v5329;

    // 0x1822687a5: mov rdx, r14
    rdx = v5329;

    // 0x1822687ca: add r11, r9
    r11 = t71;

    // 0x1822687cd: mov rcx, rdx
    rcx = v5389;

    // 0x1822687d0: sub rcx, r11
    rcx = t72;

    // 0x1822687dd: add rdx, rcx
    rdx = t73;

    // 0x1822687e4: add rdx, r11
    rdx = v5407;

    // 0x1822687f1: mov rbx, rax
    rbx = v4975;

    // 0x1822687f4: xor rbx, r11
    rbx = v5447;

    // 0x1822687fb: mov rcx, rbx
    rcx = v5458;

    // 0x182268802: mov rsi, rbx
    rsi = v5458;

    // 0x182268816: mov r15, rax
    r15 = v4975;

    // 0x182268819: xor r15, r14
    r15 = v5487;

    // 0x182268820: mov rcx, r15
    rcx = v5498;

    // 0x182268827: mov r9, r15
    r9 = v5498;

    // 0x182268859: mov rbx, rax
    rbx = v4975;

    // 0x18226885c: xor rbx, rsi
    rbx = v5565;

    // 0x182268863: mov rcx, rbx
    rcx = v5576;

    // 0x18226886a: mov r14, rbx
    r14 = v5576;

    // 0x18226888e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3295;

    // 0x1822688a2: sub rsi, rdx
    rsi = t74;

    // 0x1822688ad: imul rsi, r10
    rsi = v5645;

    // 0x1822688c1: mov r14, rax
    r14 = v4975;

    // 0x1822688c4: mov r10, rax
    r10 = v4975;

    // 0x1822688ce: xor r14, r11
    r14 = v5679;

    // 0x1822688d5: mov rcx, r14
    rcx = v5703;

    // 0x1822688dc: mov r15, r14
    r15 = v5703;

    // 0x182268905: mov r14, rax
    r14 = v5774;

    // 0x182268912: mov r11, r10
    r11 = v5683;

    // 0x182268915: xor r11, rdi
    r11 = v5778;

    // 0x18226891c: mov rcx, r11
    rcx = v5789;

    // 0x182268923: mov rax, r11
    rax = v5789;

    // 0x182268933: mov r10, r14
    r10 = v5820;

    // 0x18226894e: mov r9, rax
    r9 = v5851;

    // 0x182268951: sub r9, rdx
    r9 = t75;

    // 0x182268954: sub r9, rsi
    r9 = t76;

    // 0x182268961: mov r13, qword ptr [rbp - 0x10]
    r13 = v4514;

    // 0x182268965: mov r14, r13
    r14 = v5889;

    // 0x18226896f: mov rcx, r14
    rcx = v5900;

    // 0x182268976: mov r11, r14
    r11 = v5900;

    // 0x18226898a: add rdi, r9
    rdi = t77;

    // 0x18226899e: mov r14, r13
    r14 = v5889;

    // 0x1822689a8: mov rcx, r14
    rcx = v5961;

    // 0x1822689af: mov r9, r14
    r9 = v5961;

    // 0x1822689b6: shr r9, cl
    r9 = v5976;

    // 0x1822689cd: mov r14, r13
    r14 = v5889;

    // 0x1822689d7: mov rcx, r14
    rcx = v6019;

    // 0x1822689de: mov r15, r14
    r15 = v6019;

    // 0x182268a10: mov r10, qword ptr [rbp - 0x60]
    r10 = v3396;

    // 0x182268a22: lea rax, [rsi + rdi]
    rax = v5666;

    // 0x182268a26: add rax, rdx
    rax = t78;

    // 0x182268a33: sub r11, rax
    r11 = t79;

    // 0x182268a36: imul r11, r8
    r11 = v6122;

    // 0x182268a4a: mov r15, r13
    r15 = v5889;

    // 0x182268a54: mov rcx, r15
    rcx = v6154;

    // 0x182268a5b: mov r12, r15
    r12 = v6154;

    // 0x182268a8f: mov r10, r8
    r10 = v6224;

    // 0x182268aa3: mov rbx, r13
    rbx = v5889;

    // 0x182268aad: mov rcx, rbx
    rcx = v6255;

    // 0x182268ab4: mov r14, rbx
    r14 = v6255;

    // 0x182268acf: mov rcx, r14
    rcx = v6295;

    // 0x182268ad2: sub rcx, rdx
    rcx = t80;

    // 0x182268ad5: sub rcx, rsi
    rcx = t81;

    // 0x182268ad8: sub rcx, rdi
    rcx = v6323;

    // 0x182268adb: sub rcx, r11
    rcx = t82;

    // 0x182268ae8: add rdx, rcx
    rdx = t83;

    // 0x182268aeb: add rax, qword ptr [rbp - 0x100]
    rax = t84;

    // 0x182268af2: add rax, r11
    rax = t85;

    // 0x182268aff: add rcx, rax
    rcx = t86;

    // 0x182268b06: add rcx, rdx
    rcx = v6375;

    // 0x182268b1a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3017;

    // 0x182268b1e: imul rdx, rcx
    rdx = t87;

    // 0x182268b22: mov rax, qword ptr [rbp - 0x30]
    rax = v2904;

    // 0x182268b26: add rcx, rax
    rcx = t88;

    // 0x182268b30: add rdx, rax
    rdx = t89;

    // 0x182268b3a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4982;

    // 0x182268b3e: mov rcx, rdx
    rcx = v6454;

    // 0x182268b41: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t90;

    // 0x182268b49: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2883;

    // 0x182268b50: mov rax, qword ptr [rbp - 0x28]
    rax = v3960;

    // 0x182268b57: sub rax, rcx
    rax = t91;

    // 0x182268b5a: mov r9, rcx
    r9 = v6458;

    // 0x182268b6e: add r8, rax
    r8 = t92;

    // 0x182268b71: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5360;

    // 0x182268b75: mov rax, rcx
    rax = v6505;

    // 0x182268b78: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5191;

    // 0x182268b7f: or rax, rdi
    rax = v6509;

    // 0x182268b82: imul r8, rax
    r8 = v6497;

    // 0x182268b8a: mov rax, qword ptr [rbp - 0x68]
    rax = v3976;

    // 0x182268b8e: add rax, rsi
    rax = t93;

    // 0x182268b91: sub rax, r9
    rax = t94;

    // 0x182268b94: sub rax, r8
    rax = t95;

    // 0x182268ba1: add rsi, rax
    rsi = t96;

    // 0x182268ba4: mov r10, rsi
    r10 = v6561;

    // 0x182268bc7: mov rax, qword ptr [rbp - 0x38]
    rax = v3095;

    // 0x182268bcb: mov rbx, qword ptr [rbp - 8]
    rbx = v3082;

    // 0x182268bcf: sub rax, rbx
    rax = t97;

    // 0x182268bd6: mov rsi, rdx
    rsi = v6454;

    // 0x182268bd9: imul rsi, rax
    rsi = t98;

    // 0x182268be4: add rbx, rsi
    rbx = t99;

    // 0x182268beb: sub r13, rbx
    r13 = t100;

    // 0x182268bee: mov rax, r13
    rax = v6653;

    // 0x182268bf1: imul rax, rdi
    rax = v6661;

    // 0x182268bfc: mov rsi, rdi
    rsi = v6509;

    // 0x182268bff: sub r8, rbx
    r8 = t101;

    // 0x182268c02: sub r8, rax
    r8 = t102;

    // 0x182268c0d: mov rbx, rcx
    rbx = v6505;

    // 0x182268c10: add rax, r8
    rax = v6663;

    // 0x182268c13: sub r13, rax
    r13 = t103;

    // 0x182268c1a: mov r8, qword ptr [rbp - 0x58]
    r8 = v5653;

    // 0x182268c1e: imul r10, r8
    r10 = v6569;

    // 0x182268c26: imul r13, r8
    r13 = v6721;

    // 0x182268c2e: mov rax, qword ptr [rbp - 0xe8]
    rax = v5820;

    // 0x182268c35: or rax, r8
    rax = v6740;

    // 0x182268c49: imul rcx, rdx
    rcx = t104;

    // 0x182268c57: add rdi, rcx
    rdi = t105;

    // 0x182268c5a: mov rax, rsi
    rax = v6678;

    // 0x182268c5d: imul rdi, rsi
    rdi = v6800;

    // 0x182268c68: sub rcx, rdi
    rcx = t106;

    // 0x182268c75: add rsi, rcx
    rsi = t107;

    // 0x182268c83: sub rcx, rsi
    rcx = v6825;

    // 0x182268c90: add rsi, rcx
    rsi = t108;

    // 0x182268c93: imul rsi, r8
    rsi = v6868;

    // 0x182268ca1: or r8, rbx
    r8 = v6891;

    // 0x182268cae: mov rax, qword ptr [rbp - 0x48]
    rax = v2964;

    // 0x182268cb2: lea r10, [rax + r9]
    r10 = t109;

    // 0x182268cb6: imul r10, rdx
    r10 = t110;

    // 0x182268cba: mov rax, qword ptr [rbp - 0x40]
    rax = v2943;

    // 0x182268cc2: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4975;

    // 0x182268cc9: add rax, rdi
    rax = v6915;

    // 0x182268ccc: sub rax, r10
    rax = t111;

    // 0x182268cd3: add rax, r9
    rax = t112;

    // 0x182268cd6: imul rax, r8
    rax = v6948;

    // 0x182268cde: mov rax, r8
    rax = v6898;

    // 0x182268ce1: mov rbx, r8
    rbx = v6898;

    // 0x182268ce4: or rbx, rdx
    rbx = t113;

    // 0x182268ce7: mov r8, qword ptr [rbp - 0x18]
    r8 = v3069;

    // 0x182268ceb: mov r12, qword ptr [rbp - 0x70]
    r12 = v3043;

    // 0x182268cef: sub r12, r8
    r12 = t114;

    // 0x182268cfc: imul r14, rdx
    r14 = t115;

    // 0x182268d00: imul rdx, r12
    rdx = t116;

    // 0x182268d0e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3030;

    // 0x182268d16: lea r13, [rdx + r8]
    r13 = t117;

    // 0x182268d21: sub rsi, r13
    rsi = t118;

    // 0x182268d28: imul rax, rsi
    rax = v7025;

    // 0x182268d2c: sub r11, r13
    r11 = t119;

    // 0x182268d2f: sub r11, rax
    r11 = t120;

    // 0x182268d32: mov r13, qword ptr [rbp - 0xe8]
    r13 = v5820;

    // 0x182268d3d: lea r8, [rax + r11]
    r8 = v7044;

    // 0x182268d45: add rax, rdx
    rax = t121;

    // 0x182268d48: sub r12, rax
    r12 = t122;

    // 0x182268d4b: sub r12, r11
    r12 = v7091;

    // 0x182268d6a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2792;

    // 0x182268d71: imul rsi, rdx
    rsi = t123;

    // 0x182268d75: add rdx, r15
    rdx = t124;

    // 0x182268d7f: add rsi, r15
    rsi = t125;

    // 0x182268d89: sub r15, r10
    r15 = t126;

    // 0x182268d8c: add r15, rax
    r15 = v7170;

    // 0x182268d8f: sub r9, qword ptr [rbp - 0x58]
    r9 = t127;

    // 0x182268d97: add r9, qword ptr [rbp - 0x48]
    r9 = t128;

    // 0x182268da5: imul rax, qword ptr [rbp - 0x18]
    rax = t129;

    // 0x182268daa: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2883;

    // 0x182268db1: add rax, r8
    rax = t130;

    // 0x182268db4: mov rdi, qword ptr [rbp - 0x138]
    rdi = v6458;

    // 0x182268dbb: sub rax, rdi
    rax = t131;

    // 0x182268dbe: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6518;

    // 0x182268dc2: sub rax, rsi
    rax = t132;

    // 0x182268dc5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6742;

    // 0x182268dc9: sub rax, rdx
    rax = t133;

    // 0x182268dd6: add r12, rax
    r12 = t134;

    // 0x182268dd9: mov rax, qword ptr [rbp - 0xc0]
    rax = v4030;

    // 0x182268de3: mov r8, r13
    r8 = v7064;

    // 0x182268dee: sub rax, rdi
    rax = t135;

    // 0x182268df1: sub rax, rsi
    rax = t136;

    // 0x182268df4: sub rax, rdx
    rax = t137;

    // 0x182268df7: sub rax, r12
    rax = v7318;

    // 0x182268e04: add r13, rax
    r13 = t138;

    // 0x182268e07: add rsi, rdi
    rsi = t139;

    // 0x182268e0e: mov rax, qword ptr [rbp - 0x20]
    rax = v6579;

    // 0x182268e12: mov rdi, qword ptr [rbp - 8]
    rdi = v6634;

    // 0x182268e16: sub rax, rdi
    rax = t140;

    // 0x182268e19: mov r12, qword ptr [rbp - 0x118]
    r12 = v6663;

    // 0x182268e20: sub rax, r12
    rax = t141;

    // 0x182268e23: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6757;

    // 0x182268e27: sub rax, rdx
    rax = t142;

    // 0x182268e2a: sub rax, qword ptr [rbp - 0x68]
    rax = v7387;

    // 0x182268e36: add rax, rdx
    rax = v7385;

    // 0x182268e3d: lea rax, [rdi + r12]
    rax = t143;

    // 0x182268e48: add r12, qword ptr [rbp - 0x128]
    r12 = t144;

    // 0x182268e53: mov rax, qword ptr [rbp - 0xb8]
    rax = v4282;

    // 0x182268e5a: imul rax, qword ptr [rbp - 0x88]
    rax = v7481;

    // 0x182268e62: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3108;

    // 0x182268e69: lea r12, [rax + rdi]
    r12 = v7483;

    // 0x182268e6d: mov rdx, rax
    rdx = v7483;

    // 0x182268e7a: mov rax, r12
    rax = v7489;

    // 0x182268e80: mov r12, qword ptr [rbp - 0x80]
    r12 = v5360;

    // 0x182268e88: add rax, rsi
    rax = v7495;

    // 0x182268e92: add rsi, rdx
    rsi = v7491;

    // 0x182268e98: mov rdx, rsi
    rdx = v7538;

    // 0x182268e9b: sub rdx, rdi
    rdx = v7546;

    // 0x182268eb2: imul rax, qword ptr [rbp - 0x110]
    rax = v7566;

    // 0x182268ebe: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4863;

    // 0x182268ec5: mov rax, qword ptr [rbp - 0x170]
    rax = v5389;

    // 0x182268ecc: sub rax, rdx
    rax = t145;

    // 0x182268ed9: add rdi, rax
    rdi = t146;

    // 0x182268ee0: add rdi, rdx
    rdi = v7589;

    // 0x182268ee3: mov rax, qword ptr [rbp - 0x168]
    rax = v5851;

    // 0x182268eea: sub rax, rdi
    rax = t147;

    // 0x182268ef7: add r12, rax
    r12 = t148;

    // 0x182268efa: mov rax, r8
    rax = v7285;

    // 0x182268f05: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6295;

    // 0x182268f0c: sub rdx, rdi
    rdx = t149;

    // 0x182268f0f: sub rdx, r12
    rdx = v7662;

    // 0x182268f1c: add r8, rdx
    r8 = t150;

    // 0x182268f23: sub rcx, qword ptr [rbp - 0xe0]
    rcx = t151;

    // 0x182268f34: add rdx, rcx
    rdx = t152;

    // 0x182268f42: sub rcx, rdx
    rcx = v7699;

    // 0x182268f4f: add r8, rcx
    r8 = t153;

    // 0x182268f52: mov rdx, qword ptr [rbp - 0x160]
    rdx = v6097;

    // 0x182268f59: imul r8, rdx
    r8 = v7742;

    // 0x182268f64: sub rcx, r8
    rcx = t154;

    // 0x182268f71: add r11, rcx
    r11 = t155;

    // 0x182268f74: mov r8, qword ptr [rbp - 0x50]
    r8 = v7025;

    // 0x182268f78: sub r8, qword ptr [rbp - 0x78]
    r8 = t156;

    // 0x182268f7c: imul r8, rdx
    r8 = v7787;

    // 0x182268f84: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7099;

    // 0x182268f88: sub rcx, r8
    rcx = t157;

    // 0x182268f8b: mov r12, qword ptr [rbp - 0x148]
    r12 = v6224;

    // 0x182268f9a: sub r15, qword ptr [rbp - 0x58]
    r15 = t158;

    // 0x182268fa2: mov rcx, qword ptr [rbp - 0x40]
    rcx = t159;

    // 0x182268fa6: sub rcx, r15
    rcx = v7849;

    // 0x182268fa9: imul rcx, rdx
    rcx = v7851;

    // 0x182268fb1: sub r9, r10
    r9 = t160;

    // 0x182268fb4: sub r9, r15
    r9 = v7874;

    // 0x182268fb7: sub r9, rcx
    r9 = t161;

    // 0x182268fbe: imul r13, rdx
    r13 = v7336;

    // 0x182268fc9: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2985;

    // 0x182268fd0: sub rcx, qword ptr [rbp - 0x30]
    rcx = t162;

    // 0x182268fd4: sub rcx, qword ptr [rbp - 0x60]
    rcx = t163;

    // 0x182268fd8: sub rcx, qword ptr [rbp - 0x18]
    rcx = v7927;

    // 0x182268fdc: sub rcx, r13
    rcx = t164;

    // 0x182268fea: mov r8, qword ptr [rbp - 0x28]
    r8 = t165;

    // 0x182268fee: imul r8, rdx
    r8 = v7966;

    // 0x182268ff6: mov rcx, qword ptr [rbp - 0x38]
    rcx = t166;

    // 0x182268ffa: sub rcx, qword ptr [rbp - 0x10]
    rcx = t167;

    // 0x182268ffe: sub rcx, r8
    rcx = t168;

    // 0x182269001: sub rcx, qword ptr [rbp - 0x68]
    rcx = v7993;

    // 0x182269005: sub rcx, qword ptr [rbp - 0x20]
    rcx = v8001;

    // 0x182269015: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4361;

    // 0x18226901f: imul rcx, rdx
    rcx = v8042;

    // 0x18226902a: mov r8, rdx
    r8 = v7750;

    // 0x182269034: mov rcx, qword ptr [rbp - 8]
    rcx = v7680;

    // 0x18226904b: mov rdx, r12
    rdx = v7820;

    // 0x18226904e: or rdx, r8
    rdx = v8065;

    // 0x182269069: mov r8, rbx
    r8 = v6975;

    // 0x18226906c: mov r13, qword ptr [rbp - 0x158]
    r13 = v6416;

    // 0x182269073: imul r8, r13
    r8 = t169;

    // 0x182269077: mov r12, qword ptr [rbp - 0x150]
    r12 = v6435;

    // 0x18226907e: sub r12, r8
    r12 = t170;

    // 0x182269085: sub r13, r8
    r13 = t171;

    // 0x182269088: sub r13, r12
    r13 = v8160;

    // 0x18226908b: add r8, rcx
    r8 = t172;

    // 0x18226908e: add r8, r12
    r8 = v8176;

    // 0x182269091: imul r13, rdx
    r13 = v8168;

    // 0x182269095: add r8, r13
    r8 = t173;

    // 0x182269098: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x18226909f: mov r13, qword ptr [rbp - 0x90]
    r13 = v6387;

    // 0x1822690af: mov r8, qword ptr [rbp - 0x108]
    r8 = v7012;

    // 0x1822690b6: add r8, qword ptr [rbp - 0x78]
    r8 = t174;

    // 0x1822690ba: add r8, qword ptr [rbp - 0x50]
    r8 = t175;

    // 0x1822690be: mov r11, qword ptr [rbp - 0x70]
    r11 = v7822;

    // 0x1822690c2: add r11, r8
    r11 = v8240;

    // 0x1822690ca: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7132;

    // 0x1822690d1: imul rbx, r8
    rbx = t176;

    // 0x1822690d5: mov r11, qword ptr [rbp - 0xb0]
    r11 = v7151;

    // 0x1822690dc: sub r11, rbx
    r11 = t177;

    // 0x1822690e3: sub r8, rbx
    r8 = t178;

    // 0x1822690e6: sub r8, r11
    r8 = v8289;

    // 0x1822690e9: imul r8, rdx
    r8 = v8297;

    // 0x182269105: add rbx, rdx
    rbx = t179;

    // 0x182269108: add rbx, r11
    rbx = v8327;

    // 0x18226910b: add rbx, r8
    rbx = t180;

    // 0x182269113: add r10, rdx
    r10 = t181;

    // 0x182269116: add r10, qword ptr [rbp - 0x58]
    r10 = t182;

    // 0x18226911a: add r10, r15
    r10 = v8370;

    // 0x18226911d: add r10, qword ptr [rbp - 0x40]
    r10 = t183;

    // 0x182269121: add r10, r9
    r10 = v8386;

    // 0x182269129: mov rax, qword ptr [rbp - 0x30]
    rax = v7344;

    // 0x18226912d: add rax, rcx
    rax = t184;

    // 0x182269130: add rax, qword ptr [rbp - 0x60]
    rax = t185;

    // 0x182269134: add rax, qword ptr [rbp - 0x18]
    rax = v8423;

    // 0x182269138: add rax, qword ptr [rbp - 0xb8]
    rax = t186;

    // 0x18226913f: add rax, qword ptr [rbp - 0xa8]
    rax = v8439;

    // 0x18226914e: mov rax, qword ptr [rbp - 0x10]
    rax = v6757;

    // 0x182269152: add rax, qword ptr [rbp - 0xa0]
    rax = t187;

    // 0x182269159: add rax, qword ptr [rbp - 0x68]
    rax = v8468;

    // 0x18226915d: add rax, qword ptr [rbp - 0x20]
    rax = v8476;

    // 0x182269161: add rax, qword ptr [rbp - 0x28]
    rax = t188;

    // 0x182269165: add rax, qword ptr [rbp - 0x38]
    rax = v8492;

    // 0x182269171: mov rax, qword ptr [rbp - 0x88]
    rax = v7511;

    // 0x182269183: add rsi, rax
    rsi = v8529;

    // 0x18226918e: add rdi, qword ptr [rbp - 0x100]
    rdi = t189;

    // 0x182269195: add rdi, qword ptr [rbp - 0x80]
    rdi = v8556;

    // 0x1822691a3: add rax, rdi
    rax = t190;

    // 0x1822691a6: add rax, qword ptr [rbp - 8]
    rax = v8574;

    // 0x1822691b2: add r14, qword ptr [rbp - 0xf0]
    r14 = t191;

    // 0x1822691b9: add r14, qword ptr [rbp - 0x130]
    r14 = t192;

    // 0x1822691c0: add r14, qword ptr [rbp - 0x120]
    r14 = v8609;

    // 0x1822691c7: add r14, qword ptr [rbp - 0xe0]
    r14 = t193;

    // 0x1822691ce: add r14, qword ptr [rbp - 0x98]
    r14 = v8625;

    // 0x1822691d5: add r14, qword ptr [rbp - 0xc8]
    r14 = t194;

    // 0x1822691dc: add r14, qword ptr [rbp - 0xc0]
    r14 = v8641;

    // 0x1822691ed: add rax, r14
    rax = t195;

    // 0x1822691f0: add rax, qword ptr [rbp - 0x90]
    rax = t196;

    // 0x1822691fe: pop rbp
    rbp = v2057;

    // 0x1822202db: mov rsp, r12
    rsp = v8204;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v8196;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v8250;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v8343;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v8394;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v8447;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v8500;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v8537;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v8755;

    // 0x18005c632: mov rsi, rdx
    rsi = v8709;

    // 0x18005c635: imul rsi, r11
    rsi = t197;

    // 0x18005c639: mov rax, rsi
    rax = v8821;

    // 0x18005c63c: shr rax, 0x20
    rax = t198;

    // 0x18005c640: mov rcx, rsi
    rcx = v8821;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t199;

    // 0x18005c647: shr rax, cl
    rax = t200;

    // 0x18005c64a: xor rax, rsi
    rax = t201;

    // 0x18005c64d: imul rax, r11
    rax = t202;

    // 0x18005c651: xor rax, rdx
    rax = t203;

    // 0x18005c65e: imul rdx, rax
    rdx = t204;

    // 0x18005c66c: xor rcx, rdx
    rcx = t205;

    // 0x18005c67e: imul rax, rdx
    rax = t206;

    // 0x18005c68c: xor rsi, rax
    rsi = t207;

    // 0x18005c68f: mov r11, rcx
    r11 = v8876;

    // 0x18005c697: mov rax, r11
    rax = v8906;

    // 0x18005c69a: mul r10
    rax = t208;
    rdx = t209;

    // 0x18005c69d: div r8
    rax = t210;
    rdx = t211;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t219;
    *(uint8_t*)0x7fff001fee6e = t220;
    *(uint8_t*)0x7fff001fee6d = t221;
    *(uint8_t*)0x7fff001fee6c = t222;
    *(uint8_t*)0x7fff001fee6b = t223;
    *(uint8_t*)0x7fff001fee6a = t224;
    *(uint8_t*)0x7fff001fee69 = t225;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t226;
    *(uint8_t*)0x7fff001fee76 = t227;
    *(uint8_t*)0x7fff001fee75 = t228;
    *(uint8_t*)0x7fff001fee74 = t229;
    *(uint8_t*)0x7fff001fee73 = t230;
    *(uint8_t*)0x7fff001fee72 = t231;
    *(uint8_t*)0x7fff001fee71 = t232;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t233;
    *(uint8_t*)0x7fff001fee7e = t234;
    *(uint8_t*)0x7fff001fee7d = t235;
    *(uint8_t*)0x7fff001fee7c = t236;
    *(uint8_t*)0x7fff001fee7b = t237;
    *(uint8_t*)0x7fff001fee7a = t238;
    *(uint8_t*)0x7fff001fee79 = t239;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t240;
    *(uint8_t*)0x7fff001fee96 = t241;
    *(uint8_t*)0x7fff001fee95 = t242;
    *(uint8_t*)0x7fff001fee94 = t243;
    *(uint8_t*)0x7fff001fee93 = t244;
    *(uint8_t*)0x7fff001fee92 = t245;
    *(uint8_t*)0x7fff001fee91 = t246;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t247;
    *(uint8_t*)0x7fff001feeae = t248;
    *(uint8_t*)0x7fff001feead = t249;
    *(uint8_t*)0x7fff001feeac = t250;
    *(uint8_t*)0x7fff001feeab = t251;
    *(uint8_t*)0x7fff001feeaa = t252;
    *(uint8_t*)0x7fff001feea9 = t253;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t254;
    *(uint8_t*)0x7fff001fef1e = t255;
    *(uint8_t*)0x7fff001fef1d = t256;
    *(uint8_t*)0x7fff001fef1c = t257;
    *(uint8_t*)0x7fff001fef1b = t258;
    *(uint8_t*)0x7fff001fef1a = t259;
    *(uint8_t*)0x7fff001fef19 = t260;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t261;
    *(uint8_t*)0x7fff001fef5e = t262;
    *(uint8_t*)0x7fff001fef5d = t263;
    *(uint8_t*)0x7fff001fef5c = t264;
    *(uint8_t*)0x7fff001fef5b = t265;
    *(uint8_t*)0x7fff001fef5a = t266;
    *(uint8_t*)0x7fff001fef59 = t267;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t268;
    *(uint8_t*)0x7fff001fef76 = t269;
    *(uint8_t*)0x7fff001fef75 = t270;
    *(uint8_t*)0x7fff001fef74 = t271;
    *(uint8_t*)0x7fff001fef73 = t272;
    *(uint8_t*)0x7fff001fef72 = t273;
    *(uint8_t*)0x7fff001fef71 = t274;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t275;
    *(uint8_t*)0x7fff001fefa6 = t276;
    *(uint8_t*)0x7fff001fefa5 = t277;
    *(uint8_t*)0x7fff001fefa4 = t278;
    *(uint8_t*)0x7fff001fefa3 = t279;
    *(uint8_t*)0x7fff001fefa2 = t280;
    *(uint8_t*)0x7fff001fefa1 = t281;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t282;
    *(uint8_t*)0x7fff001fefae = t283;
    *(uint8_t*)0x7fff001fefad = t284;
    *(uint8_t*)0x7fff001fefac = t285;
    *(uint8_t*)0x7fff001fefab = t286;
    *(uint8_t*)0x7fff001fefaa = t287;
    *(uint8_t*)0x7fff001fefa9 = t288;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t212;
    *(uint8_t*)0x7fff001fee26 = t213;
    *(uint8_t*)0x7fff001fee25 = t214;
    *(uint8_t*)0x7fff001fee24 = t215;
    *(uint8_t*)0x7fff001fee23 = t216;
    *(uint8_t*)0x7fff001fee22 = t217;
    *(uint8_t*)0x7fff001fee21 = t218;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182222ad3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18226ea84: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18226ea95: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182267f39: push rbp
    *(uint8_t*)0x7fff001fee37 = t268;
    *(uint8_t*)0x7fff001fee36 = t269;
    *(uint8_t*)0x7fff001fee35 = t270;
    *(uint8_t*)0x7fff001fee34 = t271;
    *(uint8_t*)0x7fff001fee33 = t272;
    *(uint8_t*)0x7fff001fee32 = t273;
    *(uint8_t*)0x7fff001fee31 = t274;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182267f49: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t289;
    *(uint8_t*)0x7fff001fed66 = t290;
    *(uint8_t*)0x7fff001fed65 = t291;
    *(uint8_t*)0x7fff001fed64 = t292;
    *(uint8_t*)0x7fff001fed63 = t293;
    *(uint8_t*)0x7fff001fed62 = t294;
    *(uint8_t*)0x7fff001fed61 = t295;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x182267f58: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x182267f74: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x60d2ef0a95a17808;

    // 0x182267f96: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xab;
    *(uint8_t*)0x7fff001fecae = 0xf0;
    *(uint8_t*)0x7fff001fecad = 0xdc;
    *(uint8_t*)0x7fff001fecac = 0xf1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x7a;
    *(uint8_t*)0x7fff001feca9 = 0x22;
    *(uint64_t*)0x7fff001feca8 = v2855;

    // 0x182267fa6: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v2883;

    // 0x182267fba: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2904;

    // 0x182267fcb: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x56;
    *(uint8_t*)0x7fff001feca6 = 0xe2;
    *(uint8_t*)0x7fff001feca5 = 0xb4;
    *(uint8_t*)0x7fff001feca4 = 0x86;
    *(uint8_t*)0x7fff001feca3 = 0x3c;
    *(uint8_t*)0x7fff001feca2 = 0x6;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v2925;

    // 0x182267fd5: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2943;

    // 0x182267fe1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t296;
    *(uint8_t*)0x7fff001fedee = t297;
    *(uint8_t*)0x7fff001feded = t298;
    *(uint8_t*)0x7fff001fedec = t299;
    *(uint8_t*)0x7fff001fedeb = t300;
    *(uint8_t*)0x7fff001fedea = t301;
    *(uint8_t*)0x7fff001fede9 = t302;
    *(uint64_t*)0x7fff001fede8 = v2964;

    // 0x182267ff0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t303;
    *(uint8_t*)0x7fff001fed8e = t304;
    *(uint8_t*)0x7fff001fed8d = t305;
    *(uint8_t*)0x7fff001fed8c = t306;
    *(uint8_t*)0x7fff001fed8b = t307;
    *(uint8_t*)0x7fff001fed8a = t308;
    *(uint8_t*)0x7fff001fed89 = t309;
    *(uint64_t*)0x7fff001fed88 = v2985;

    // 0x182267ffb: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xa7;
    *(uint8_t*)0x7fff001fed36 = 0x16;
    *(uint8_t*)0x7fff001fed35 = 0x55;
    *(uint8_t*)0x7fff001fed34 = 0xbd;
    *(uint8_t*)0x7fff001fed33 = 0x18;
    *(uint8_t*)0x7fff001fed32 = 0xdf;
    *(uint8_t*)0x7fff001fed31 = 0x4b;
    *(uint64_t*)0x7fff001fed30 = v3004;

    // 0x182268007: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t310;
    *(uint8_t*)0x7fff001fee16 = t311;
    *(uint8_t*)0x7fff001fee15 = t312;
    *(uint8_t*)0x7fff001fee14 = t313;
    *(uint8_t*)0x7fff001fee13 = t314;
    *(uint8_t*)0x7fff001fee12 = t315;
    *(uint8_t*)0x7fff001fee11 = t316;
    *(uint64_t*)0x7fff001fee10 = v3017;

    // 0x182268010: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3030;

    // 0x182268019: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t317;
    *(uint8_t*)0x7fff001fedc6 = t318;
    *(uint8_t*)0x7fff001fedc5 = t319;
    *(uint8_t*)0x7fff001fedc4 = t320;
    *(uint8_t*)0x7fff001fedc3 = t321;
    *(uint8_t*)0x7fff001fedc2 = t322;
    *(uint8_t*)0x7fff001fedc1 = t323;
    *(uint64_t*)0x7fff001fedc0 = v3043;

    // 0x182268022: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
    *(uint64_t*)0x7fff001fee20 = v3056;

    // 0x18226802e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t331;
    *(uint8_t*)0x7fff001fee1e = t332;
    *(uint8_t*)0x7fff001fee1d = t333;
    *(uint8_t*)0x7fff001fee1c = t334;
    *(uint8_t*)0x7fff001fee1b = t335;
    *(uint8_t*)0x7fff001fee1a = t336;
    *(uint8_t*)0x7fff001fee19 = t337;
    *(uint64_t*)0x7fff001fee18 = v3069;

    // 0x18226803a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t338;
    *(uint8_t*)0x7fff001fee2e = t339;
    *(uint8_t*)0x7fff001fee2d = t340;
    *(uint8_t*)0x7fff001fee2c = t341;
    *(uint8_t*)0x7fff001fee2b = t342;
    *(uint8_t*)0x7fff001fee2a = t343;
    *(uint8_t*)0x7fff001fee29 = t344;
    *(uint64_t*)0x7fff001fee28 = v3082;

    // 0x182268046: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t345;
    *(uint8_t*)0x7fff001fedfe = t346;
    *(uint8_t*)0x7fff001fedfd = t347;
    *(uint8_t*)0x7fff001fedfc = t348;
    *(uint8_t*)0x7fff001fedfb = t349;
    *(uint8_t*)0x7fff001fedfa = t350;
    *(uint8_t*)0x7fff001fedf9 = t351;
    *(uint64_t*)0x7fff001fedf8 = v3095;

    // 0x182268052: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3108;

    // 0x182268061: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xbd;
    *(uint64_t*)0x7fff001fed40 = v3121;

    // 0x18226808d: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822680a5: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822680d7: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x4095a11b45af348a;

    // 0x1822680fe: cmp r11, r14
    *(bytes<0>*)<sym> = v3310;

    // 0x18226812a: cmp rdx, r14
    *(bytes<0>*)<sym> = 0x4cc0d159bec7d5a;

    // 0x182268141: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18226814c: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x182268164: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x182268208: mov qword ptr [r10 + r11], rbx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x37;
    *(uint64_t*)0x18 = v3661;

    // 0x182268226: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3695;

    // 0x182268282: mov qword ptr [r10 + rsi], r9
    *(uint8_t*)0x7 = 0xa4;
    *(uint8_t*)0x6 = 0x64;
    *(uint8_t*)0x5 = 0x1;
    *(uint8_t*)0x4 = 0x8;
    *(uint8_t*)0x3 = 0x9c;
    *(uint8_t*)0x2 = 0x21;
    *(uint8_t*)0x1 = 0xf8;
    *(uint64_t*)0x0 = v3792;

    // 0x182268319: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t352;
    *(uint8_t*)0x7fff001fedce = t353;
    *(uint8_t*)0x7fff001fedcd = t354;
    *(uint8_t*)0x7fff001fedcc = t355;
    *(uint8_t*)0x7fff001fedcb = t356;
    *(uint8_t*)0x7fff001fedca = t357;
    *(uint8_t*)0x7fff001fedc9 = t358;
    *(uint64_t*)0x7fff001fedc8 = v3976;

    // 0x182268320: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3960;

    // 0x182268342: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v4030;

    // 0x182268377: mov qword ptr [r11 + r9], rbx
    *(uint8_t*)0x1821d37d7 = t359;
    *(uint8_t*)0x1821d37d6 = t360;
    *(uint8_t*)0x1821d37d5 = t361;
    *(uint8_t*)0x1821d37d4 = t362;
    *(uint8_t*)0x1821d37d3 = t363;
    *(uint8_t*)0x1821d37d2 = t364;
    *(uint8_t*)0x1821d37d1 = t365;
    *(uint64_t*)0x1821d37d0 = v4096;

    // 0x18226841e: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v4282;

    // 0x182268469: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v4361;

    // 0x18226847c: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3295;

    // 0x182268494: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3396;

    // 0x1822684a5: mov qword ptr [r11 + r9], rbx
    *(uint8_t*)0x1821d37df = 0x0;
    *(uint8_t*)0x1821d37de = 0x0;
    *(uint8_t*)0x1821d37dd = 0x0;
    *(uint8_t*)0x1821d37dc = 0x0;
    *(uint8_t*)0x1821d37db = 0x98;
    *(uint8_t*)0x1821d37da = 0x3c;
    *(uint8_t*)0x1821d37d9 = 0x5e;
    *(uint64_t*)0x1821d37d8 = v4448;

    // 0x1822684db: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4514;

    // 0x182268608: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t366;
    *(uint8_t*)0x7fff001fecbe = t367;
    *(uint8_t*)0x7fff001fecbd = t368;
    *(uint8_t*)0x7fff001fecbc = t369;
    *(uint8_t*)0x7fff001fecbb = t370;
    *(uint8_t*)0x7fff001fecba = t371;
    *(uint8_t*)0x7fff001fecb9 = t372;
    *(uint64_t*)0x7fff001fecb8 = v4863;

    // 0x18226865f: cmp r13, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x182268670: and r13d, r14d
    *(bytes<0>*)<sym> = t374;

    // 0x182268673: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t375;
    *(uint8_t*)0x7fff001fedbe = t376;
    *(uint8_t*)0x7fff001fedbd = t377;
    *(uint8_t*)0x7fff001fedbc = t378;
    *(uint8_t*)0x7fff001fedbb = t379;
    *(uint8_t*)0x7fff001fedba = t380;
    *(uint8_t*)0x7fff001fedb9 = t381;
    *(uint64_t*)0x7fff001fedb8 = v4982;

    // 0x182268725: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5191;

    // 0x182268781: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8bc07427e4216c03;

    // 0x1822687b5: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5360;

    // 0x1822687c3: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x7b;
    *(uint8_t*)0x7fff001fecc6 = 0x42;
    *(uint8_t*)0x7fff001fecc5 = 0x17;
    *(uint8_t*)0x7fff001fecc4 = 0x99;
    *(uint8_t*)0x7fff001fecc3 = 0x33;
    *(uint8_t*)0x7fff001fecc2 = 0xe8;
    *(uint8_t*)0x7fff001fecc1 = 0xe1;
    *(uint64_t*)0x7fff001fecc0 = v5389;

    // 0x1822688a9: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v5653;

    // 0x1822688c7: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4975;

    // 0x1822688ff: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe1e9047e4cd734fb;

    // 0x182268936: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5820;

    // 0x182268947: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xf1;
    *(uint8_t*)0x7fff001fecce = 0x5d;
    *(uint8_t*)0x7fff001feccd = 0x55;
    *(uint8_t*)0x7fff001feccc = 0xee;
    *(uint8_t*)0x7fff001feccb = 0x27;
    *(uint8_t*)0x7fff001fecca = 0x2a;
    *(uint8_t*)0x7fff001fecc9 = 0xeb;
    *(uint64_t*)0x7fff001fecc8 = v5851;

    // 0x182268a1b: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6097;

    // 0x182268a7c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbc88a153c6bbdc76;

    // 0x182268a92: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6224;

    // 0x182268ac8: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x92;
    *(uint8_t*)0x7fff001fecf6 = 0x27;
    *(uint8_t*)0x7fff001fecf5 = 0xb8;
    *(uint8_t*)0x7fff001fecf4 = 0x98;
    *(uint8_t*)0x7fff001fecf3 = 0xcb;
    *(uint8_t*)0x7fff001fecf2 = 0xdc;
    *(uint8_t*)0x7fff001fecf1 = 0x4e;
    *(uint64_t*)0x7fff001fecf0 = v6295;

    // 0x182268b09: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t382;
    *(uint8_t*)0x7fff001feda6 = t383;
    *(uint8_t*)0x7fff001feda5 = t384;
    *(uint8_t*)0x7fff001feda4 = t385;
    *(uint8_t*)0x7fff001feda3 = t386;
    *(uint8_t*)0x7fff001feda2 = t387;
    *(uint8_t*)0x7fff001feda1 = t388;
    *(uint64_t*)0x7fff001feda0 = v6387;

    // 0x182268b29: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t389;
    *(uint8_t*)0x7fff001fecde = t390;
    *(uint8_t*)0x7fff001fecdd = t391;
    *(uint8_t*)0x7fff001fecdc = t392;
    *(uint8_t*)0x7fff001fecdb = t393;
    *(uint8_t*)0x7fff001fecda = t394;
    *(uint8_t*)0x7fff001fecd9 = t395;
    *(uint64_t*)0x7fff001fecd8 = v6416;

    // 0x182268b33: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t396;
    *(uint8_t*)0x7fff001fece6 = t397;
    *(uint8_t*)0x7fff001fece5 = t398;
    *(uint8_t*)0x7fff001fece4 = t399;
    *(uint8_t*)0x7fff001fece3 = t400;
    *(uint8_t*)0x7fff001fece2 = t401;
    *(uint8_t*)0x7fff001fece1 = t402;
    *(uint64_t*)0x7fff001fece0 = v6435;

    // 0x182268b5d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t403;
    *(uint8_t*)0x7fff001fecfe = t404;
    *(uint8_t*)0x7fff001fecfd = t405;
    *(uint8_t*)0x7fff001fecfc = t406;
    *(uint8_t*)0x7fff001fecfb = t407;
    *(uint8_t*)0x7fff001fecfa = t408;
    *(uint8_t*)0x7fff001fecf9 = t409;
    *(uint64_t*)0x7fff001fecf8 = v6458;

    // 0x182268b86: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t410;
    *(uint8_t*)0x7fff001fee06 = t411;
    *(uint8_t*)0x7fff001fee05 = t412;
    *(uint8_t*)0x7fff001fee04 = t413;
    *(uint8_t*)0x7fff001fee03 = t414;
    *(uint8_t*)0x7fff001fee02 = t415;
    *(uint8_t*)0x7fff001fee01 = t416;
    *(uint64_t*)0x7fff001fee00 = v6518;

    // 0x182268bc3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6579;

    // 0x182268bd2: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t417;
    *(uint8_t*)0x7fff001fedfe = t418;
    *(uint8_t*)0x7fff001fedfd = t419;
    *(uint8_t*)0x7fff001fedfc = t420;
    *(uint8_t*)0x7fff001fedfb = t421;
    *(uint8_t*)0x7fff001fedfa = t422;
    *(uint8_t*)0x7fff001fedf9 = t423;
    *(uint64_t*)0x7fff001fedf8 = v6598;

    // 0x182268bdd: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t424;
    *(uint8_t*)0x7fff001fed0e = t425;
    *(uint8_t*)0x7fff001fed0d = t426;
    *(uint8_t*)0x7fff001fed0c = t427;
    *(uint8_t*)0x7fff001fed0b = t428;
    *(uint8_t*)0x7fff001fed0a = t429;
    *(uint8_t*)0x7fff001fed09 = t430;
    *(uint64_t*)0x7fff001fed08 = v6619;

    // 0x182268be7: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t431;
    *(uint8_t*)0x7fff001fee2e = t432;
    *(uint8_t*)0x7fff001fee2d = t433;
    *(uint8_t*)0x7fff001fee2c = t434;
    *(uint8_t*)0x7fff001fee2b = t435;
    *(uint8_t*)0x7fff001fee2a = t436;
    *(uint8_t*)0x7fff001fee29 = t437;
    *(uint64_t*)0x7fff001fee28 = v6634;

    // 0x182268bf5: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t438;
    *(uint8_t*)0x7fff001fed1e = t439;
    *(uint8_t*)0x7fff001fed1d = t440;
    *(uint8_t*)0x7fff001fed1c = t441;
    *(uint8_t*)0x7fff001fed1b = t442;
    *(uint8_t*)0x7fff001fed1a = t443;
    *(uint8_t*)0x7fff001fed19 = t444;
    *(uint64_t*)0x7fff001fed18 = v6663;

    // 0x182268c09: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6696;

    // 0x182268c16: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t445;
    *(uint8_t*)0x7fff001fee0e = t446;
    *(uint8_t*)0x7fff001fee0d = t447;
    *(uint8_t*)0x7fff001fee0c = t448;
    *(uint8_t*)0x7fff001fee0b = t449;
    *(uint8_t*)0x7fff001fee0a = t450;
    *(uint8_t*)0x7fff001fee09 = t451;
    *(uint64_t*)0x7fff001fee08 = v6721;

    // 0x182268c22: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t452;
    *(uint8_t*)0x7fff001fedd6 = t453;
    *(uint8_t*)0x7fff001fedd5 = t454;
    *(uint8_t*)0x7fff001fedd4 = t455;
    *(uint8_t*)0x7fff001fedd3 = t456;
    *(uint8_t*)0x7fff001fedd2 = t457;
    *(uint8_t*)0x7fff001fedd1 = t458;
    *(uint64_t*)0x7fff001fedd0 = v6742;

    // 0x182268c2a: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t459;
    *(uint8_t*)0x7fff001fee26 = t460;
    *(uint8_t*)0x7fff001fee25 = t461;
    *(uint8_t*)0x7fff001fee24 = t462;
    *(uint8_t*)0x7fff001fee23 = t463;
    *(uint8_t*)0x7fff001fee22 = t464;
    *(uint8_t*)0x7fff001fee21 = t465;
    *(uint64_t*)0x7fff001fee20 = v6757;

    // 0x182268c38: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6774;

    // 0x182268c61: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t466;
    *(uint8_t*)0x7fff001fed06 = t467;
    *(uint8_t*)0x7fff001fed05 = t468;
    *(uint8_t*)0x7fff001fed04 = t469;
    *(uint8_t*)0x7fff001fed03 = t470;
    *(uint8_t*)0x7fff001fed02 = t471;
    *(uint8_t*)0x7fff001fed01 = t472;
    *(uint64_t*)0x7fff001fed00 = v6810;

    // 0x182268c7c: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6843;

    // 0x182268c97: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t473;
    *(uint8_t*)0x7fff001fed56 = t474;
    *(uint8_t*)0x7fff001fed55 = t475;
    *(uint8_t*)0x7fff001fed54 = t476;
    *(uint8_t*)0x7fff001fed53 = t477;
    *(uint8_t*)0x7fff001fed52 = t478;
    *(uint8_t*)0x7fff001fed51 = t479;
    *(uint64_t*)0x7fff001fed50 = v6876;

    // 0x182268ccf: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t480;
    *(uint8_t*)0x7fff001fedf6 = t481;
    *(uint8_t*)0x7fff001fedf5 = t482;
    *(uint8_t*)0x7fff001fedf4 = t483;
    *(uint8_t*)0x7fff001fedf3 = t484;
    *(uint8_t*)0x7fff001fedf2 = t485;
    *(uint8_t*)0x7fff001fedf1 = t486;
    *(uint64_t*)0x7fff001fedf0 = v6929;

    // 0x182268cda: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t487;
    *(uint8_t*)0x7fff001fedde = t488;
    *(uint8_t*)0x7fff001feddd = t489;
    *(uint8_t*)0x7fff001feddc = t490;
    *(uint8_t*)0x7fff001feddb = t491;
    *(uint8_t*)0x7fff001fedda = t492;
    *(uint8_t*)0x7fff001fedd9 = t493;
    *(uint64_t*)0x7fff001fedd8 = v6956;

    // 0x182268d1a: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t494;
    *(uint8_t*)0x7fff001fed2e = t495;
    *(uint8_t*)0x7fff001fed2d = t496;
    *(uint8_t*)0x7fff001fed2c = t497;
    *(uint8_t*)0x7fff001fed2b = t498;
    *(uint8_t*)0x7fff001fed2a = t499;
    *(uint8_t*)0x7fff001fed29 = t500;
    *(uint64_t*)0x7fff001fed28 = v7012;

    // 0x182268d24: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t501;
    *(uint8_t*)0x7fff001fede6 = t502;
    *(uint8_t*)0x7fff001fede5 = t503;
    *(uint8_t*)0x7fff001fede4 = t504;
    *(uint8_t*)0x7fff001fede3 = t505;
    *(uint8_t*)0x7fff001fede2 = t506;
    *(uint8_t*)0x7fff001fede1 = t507;
    *(uint64_t*)0x7fff001fede0 = v7025;

    // 0x182268d41: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t508;
    *(uint8_t*)0x7fff001fedbe = t509;
    *(uint8_t*)0x7fff001fedbd = t510;
    *(uint8_t*)0x7fff001fedbc = t511;
    *(uint8_t*)0x7fff001fedbb = t512;
    *(uint8_t*)0x7fff001fedba = t513;
    *(uint8_t*)0x7fff001fedb9 = t514;
    *(uint64_t*)0x7fff001fedb8 = v7070;

    // 0x182268d4e: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t515;
    *(uint8_t*)0x7fff001fedc6 = t516;
    *(uint8_t*)0x7fff001fedc5 = t517;
    *(uint8_t*)0x7fff001fedc4 = t518;
    *(uint8_t*)0x7fff001fedc3 = t519;
    *(uint8_t*)0x7fff001fedc2 = t520;
    *(uint8_t*)0x7fff001fedc1 = t521;
    *(uint64_t*)0x7fff001fedc0 = v7099;

    // 0x182268d78: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t522;
    *(uint8_t*)0x7fff001fed66 = t523;
    *(uint8_t*)0x7fff001fed65 = t524;
    *(uint8_t*)0x7fff001fed64 = t525;
    *(uint8_t*)0x7fff001fed63 = t526;
    *(uint8_t*)0x7fff001fed62 = t527;
    *(uint8_t*)0x7fff001fed61 = t528;
    *(uint64_t*)0x7fff001fed60 = v7132;

    // 0x182268d82: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t529;
    *(uint8_t*)0x7fff001fed86 = t530;
    *(uint8_t*)0x7fff001fed85 = t531;
    *(uint8_t*)0x7fff001fed84 = t532;
    *(uint8_t*)0x7fff001fed83 = t533;
    *(uint8_t*)0x7fff001fed82 = t534;
    *(uint8_t*)0x7fff001fed81 = t535;
    *(uint64_t*)0x7fff001fed80 = v7151;

    // 0x182268d93: add qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t536;
    *(uint8_t*)0x7fff001fedf6 = t537;
    *(uint8_t*)0x7fff001fedf5 = t538;
    *(uint8_t*)0x7fff001fedf4 = t539;
    *(uint8_t*)0x7fff001fedf3 = t540;
    *(uint8_t*)0x7fff001fedf2 = t541;
    *(uint8_t*)0x7fff001fedf1 = t542;
    *(uint64_t*)0x7fff001fedf0 = t159;

    // 0x182268dea: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7287;

    // 0x182268e0a: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t543;
    *(uint8_t*)0x7fff001fee06 = t544;
    *(uint8_t*)0x7fff001fee05 = t545;
    *(uint8_t*)0x7fff001fee04 = t546;
    *(uint8_t*)0x7fff001fee03 = t547;
    *(uint8_t*)0x7fff001fee02 = t548;
    *(uint8_t*)0x7fff001fee01 = t549;
    *(uint64_t*)0x7fff001fee00 = v7344;

    // 0x182268e32: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7403;

    // 0x182268e39: sub qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t550;
    *(uint8_t*)0x7fff001fee0e = t551;
    *(uint8_t*)0x7fff001fee0d = t552;
    *(uint8_t*)0x7fff001fee0c = t553;
    *(uint8_t*)0x7fff001fee0b = t554;
    *(uint8_t*)0x7fff001fee0a = t555;
    *(uint8_t*)0x7fff001fee09 = t556;
    *(uint64_t*)0x7fff001fee08 = t165;

    // 0x182268e41: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t557;
    *(uint8_t*)0x7fff001fed96 = t558;
    *(uint8_t*)0x7fff001fed95 = t559;
    *(uint8_t*)0x7fff001fed94 = t560;
    *(uint8_t*)0x7fff001fed93 = t561;
    *(uint8_t*)0x7fff001fed92 = t562;
    *(uint8_t*)0x7fff001fed91 = t563;
    *(uint64_t*)0x7fff001fed90 = v7443;

    // 0x182268e4f: sub qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t564;
    *(uint8_t*)0x7fff001fedfe = t565;
    *(uint8_t*)0x7fff001fedfd = t566;
    *(uint8_t*)0x7fff001fedfc = t567;
    *(uint8_t*)0x7fff001fedfb = t568;
    *(uint8_t*)0x7fff001fedfa = t569;
    *(uint8_t*)0x7fff001fedf9 = t570;
    *(uint64_t*)0x7fff001fedf8 = t166;

    // 0x182268e8b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x20;
    *(uint8_t*)0x7fff001fedae = 0x62;
    *(uint8_t*)0x7fff001fedad = 0x86;
    *(uint8_t*)0x7fff001fedac = 0xcd;
    *(uint8_t*)0x7fff001fedab = 0xa6;
    *(uint8_t*)0x7fff001fedaa = 0x70;
    *(uint8_t*)0x7fff001feda9 = 0x14;
    *(uint64_t*)0x7fff001feda8 = v7511;

    // 0x182268eba: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xe8;
    *(uint8_t*)0x7fff001fedee = 0x47;
    *(uint8_t*)0x7fff001feded = 0xf0;
    *(uint8_t*)0x7fff001fedec = 0xeb;
    *(uint8_t*)0x7fff001fedeb = 0x92;
    *(uint8_t*)0x7fff001fedea = 0xcc;
    *(uint8_t*)0x7fff001fede9 = 0xb3;
    *(uint64_t*)0x7fff001fede8 = v7574;

    // 0x182268f01: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7645;

    // 0x182268f1f: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t571;
    *(uint8_t*)0x7fff001fee2e = t572;
    *(uint8_t*)0x7fff001fee2d = t573;
    *(uint8_t*)0x7fff001fee2c = t574;
    *(uint8_t*)0x7fff001fee2b = t575;
    *(uint8_t*)0x7fff001fee2a = t576;
    *(uint8_t*)0x7fff001fee29 = t577;
    *(uint64_t*)0x7fff001fee28 = v7680;

    // 0x182268f3b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7717;

    // 0x182268f5d: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t578;
    *(uint8_t*)0x7fff001fed6e = t579;
    *(uint8_t*)0x7fff001fed6d = t580;
    *(uint8_t*)0x7fff001fed6c = t581;
    *(uint8_t*)0x7fff001fed6b = t582;
    *(uint8_t*)0x7fff001fed6a = t583;
    *(uint8_t*)0x7fff001fed69 = t584;
    *(uint64_t*)0x7fff001fed68 = v7752;

    // 0x182268f80: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t585;
    *(uint8_t*)0x7fff001fede6 = t586;
    *(uint8_t*)0x7fff001fede5 = t587;
    *(uint8_t*)0x7fff001fede4 = t588;
    *(uint8_t*)0x7fff001fede3 = t589;
    *(uint8_t*)0x7fff001fede2 = t590;
    *(uint8_t*)0x7fff001fede1 = t591;
    *(uint64_t*)0x7fff001fede0 = v7795;

    // 0x182268f96: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7822;

    // 0x182268fad: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t592;
    *(uint8_t*)0x7fff001fedf6 = t593;
    *(uint8_t*)0x7fff001fedf5 = t594;
    *(uint8_t*)0x7fff001fedf4 = t595;
    *(uint8_t*)0x7fff001fedf3 = t596;
    *(uint8_t*)0x7fff001fedf2 = t597;
    *(uint8_t*)0x7fff001fedf1 = t598;
    *(uint64_t*)0x7fff001fedf0 = v7859;

    // 0x182268fc2: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t599;
    *(uint8_t*)0x7fff001fed7e = t600;
    *(uint8_t*)0x7fff001fed7d = t601;
    *(uint8_t*)0x7fff001fed7c = t602;
    *(uint8_t*)0x7fff001fed7b = t603;
    *(uint8_t*)0x7fff001fed7a = t604;
    *(uint8_t*)0x7fff001fed79 = t605;
    *(uint64_t*)0x7fff001fed78 = v7902;

    // 0x182268fe3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7951;

    // 0x182268ff2: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t606;
    *(uint8_t*)0x7fff001fee0e = t607;
    *(uint8_t*)0x7fff001fee0d = t608;
    *(uint8_t*)0x7fff001fee0c = t609;
    *(uint8_t*)0x7fff001fee0b = t610;
    *(uint8_t*)0x7fff001fee0a = t611;
    *(uint8_t*)0x7fff001fee09 = t612;
    *(uint64_t*)0x7fff001fee08 = v7968;

    // 0x18226900d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8017;

    // 0x182269023: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xf7;
    *(uint8_t*)0x7fff001fed5e = 0x55;
    *(uint8_t*)0x7fff001fed5d = 0x88;
    *(uint8_t*)0x7fff001fed5c = 0x47;
    *(uint8_t*)0x7fff001fed5b = 0x5e;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0x96;
    *(uint64_t*)0x7fff001fed58 = v8050;

    // 0x18226903c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8081;

    // 0x182269044: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8096;

    // 0x1822690a6: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t613;
    *(uint8_t*)0x7fff001fee46 = t614;
    *(uint8_t*)0x7fff001fee45 = t615;
    *(uint8_t*)0x7fff001fee44 = t616;
    *(uint8_t*)0x7fff001fee43 = t617;
    *(uint8_t*)0x7fff001fee42 = t618;
    *(uint8_t*)0x7fff001fee41 = t619;
    *(uint64_t*)0x7fff001fee40 = v8206;

    // 0x1822690aa: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t620;
    *(uint8_t*)0x7fff001fee4e = t621;
    *(uint8_t*)0x7fff001fee4d = t622;
    *(uint8_t*)0x7fff001fee4c = t623;
    *(uint8_t*)0x7fff001fee4b = t624;
    *(uint8_t*)0x7fff001fee4a = t625;
    *(uint8_t*)0x7fff001fee49 = t626;
    *(uint64_t*)0x7fff001fee48 = v8196;

    // 0x1822690c5: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t627;
    *(uint8_t*)0x7fff001fee76 = t628;
    *(uint8_t*)0x7fff001fee75 = t629;
    *(uint8_t*)0x7fff001fee74 = t630;
    *(uint8_t*)0x7fff001fee73 = t631;
    *(uint8_t*)0x7fff001fee72 = t632;
    *(uint8_t*)0x7fff001fee71 = t633;
    *(uint64_t*)0x7fff001fee70 = v8250;

    // 0x18226910e: mov qword ptr [r12 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t634;
    *(uint8_t*)0x7fff001fee96 = t635;
    *(uint8_t*)0x7fff001fee95 = t636;
    *(uint8_t*)0x7fff001fee94 = t637;
    *(uint8_t*)0x7fff001fee93 = t638;
    *(uint8_t*)0x7fff001fee92 = t639;
    *(uint8_t*)0x7fff001fee91 = t640;
    *(uint64_t*)0x7fff001fee90 = v8343;

    // 0x182269124: mov qword ptr [r12 + 0x68], r10
    *(uint8_t*)0x7fff001feeaf = t641;
    *(uint8_t*)0x7fff001feeae = t642;
    *(uint8_t*)0x7fff001feead = t643;
    *(uint8_t*)0x7fff001feeac = t644;
    *(uint8_t*)0x7fff001feeab = t645;
    *(uint8_t*)0x7fff001feeaa = t646;
    *(uint8_t*)0x7fff001feea9 = t647;
    *(uint64_t*)0x7fff001feea8 = v8394;

    // 0x182269146: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t648;
    *(uint8_t*)0x7fff001fefa6 = t649;
    *(uint8_t*)0x7fff001fefa5 = t650;
    *(uint8_t*)0x7fff001fefa4 = t651;
    *(uint8_t*)0x7fff001fefa3 = t652;
    *(uint8_t*)0x7fff001fefa2 = t653;
    *(uint8_t*)0x7fff001fefa1 = t654;
    *(uint64_t*)0x7fff001fefa0 = v8447;

    // 0x182269169: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = t655;
    *(uint8_t*)0x7fff001fefae = t656;
    *(uint8_t*)0x7fff001fefad = t657;
    *(uint8_t*)0x7fff001fefac = t658;
    *(uint8_t*)0x7fff001fefab = t659;
    *(uint8_t*)0x7fff001fefaa = t660;
    *(uint8_t*)0x7fff001fefa9 = t661;
    *(uint64_t*)0x7fff001fefa8 = v8500;

    // 0x182269186: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x98;
    *(uint8_t*)0x7fff001fefca = 0x3c;
    *(uint8_t*)0x7fff001fefc9 = 0x5e;
    *(uint64_t*)0x7fff001fefc8 = v8537;

    // 0x1822691aa: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t662;
    *(uint8_t*)0x7fff001fefde = t663;
    *(uint8_t*)0x7fff001fefdd = t664;
    *(uint8_t*)0x7fff001fefdc = t665;
    *(uint8_t*)0x7fff001fefdb = t666;
    *(uint8_t*)0x7fff001fefda = t667;
    *(uint8_t*)0x7fff001fefd9 = t668;
    *(uint64_t*)0x7fff001fefd8 = v8582;

    // 0x1822202de: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x1822202e3;

    // 0x1822202eb: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x1822202f0;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t669;
    *(uint8_t*)0x7fff001feff6 = t670;
    *(uint8_t*)0x7fff001feff5 = t671;
    *(uint8_t*)0x7fff001feff4 = t672;
    *(uint8_t*)0x7fff001feff3 = t673;
    *(uint8_t*)0x7fff001feff2 = t674;
    *(uint8_t*)0x7fff001feff1 = t675;
    *(uint64_t*)0x7fff001feff0 = v8745;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t676;
    *(uint8_t*)0x7fff001fefee = t677;
    *(uint8_t*)0x7fff001fefed = t678;
    *(uint8_t*)0x7fff001fefec = t679;
    *(uint8_t*)0x7fff001fefeb = t680;
    *(uint8_t*)0x7fff001fefea = t681;
    *(uint8_t*)0x7fff001fefe9 = t682;
    *(uint64_t*)0x7fff001fefe8 = v8735;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t683;
    *(uint8_t*)0x7fff001fefe6 = t684;
    *(uint8_t*)0x7fff001fefe5 = t685;
    *(uint8_t*)0x7fff001fefe4 = t686;
    *(uint8_t*)0x7fff001fefe3 = t687;
    *(uint8_t*)0x7fff001fefe2 = t688;
    *(uint8_t*)0x7fff001fefe1 = t689;
    *(uint64_t*)0x7fff001fefe0 = v8701;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v8757;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t690;
```

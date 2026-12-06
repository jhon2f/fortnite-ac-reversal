# Devirtualized pseudocode — chain driver_140479678

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140479678` |
| seed | `0x870a1624455af35f` |
| insns_emulated | `1136` |
| expected_insns | `920` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1026 |
| raw mem_writes | 1382 |
| stmts after lifting | 2408 |
| constant-only writes before fold | 1286 |
| constant-only writes after fold  | 1286 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 749 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2967 ^ v2965)
    t2 = (v2969 * v2965)
    t3 = (v2980 >> 0x3c)
    t4 = (v2989 >> 0x20)
    t5 = (v2991 >> (zext<64>(extract<7:0>(v2982)) & 0x3f))
    t6 = (v2998 ^ v2976)
    t7 = (v3005 * v2965)
    t8 = (v3018 ^ v3016)
    t9 = (v3020 * v3016)
   t10 = (v3031 >> 0x3c)
   t11 = (v3040 >> 0x20)
   t12 = (v3042 >> (zext<64>(extract<7:0>(v3033)) & 0x3f))
   t13 = (v3058 ^ v3056)
   t14 = (v3071 * v3056)
   t15 = (v3082 >> 0x3c)
   t16 = (v3091 >> 0x20)
   t17 = (v3093 >> (zext<64>(extract<7:0>(v3084)) & 0x3f))
   t18 = (v3049 ^ v3027)
   t19 = (v3107 * v3016)
   t20 = (v3100 ^ v3078)
   t21 = (v3118 * v3056)
   t22 = (v3131 ^ v3129)
   t23 = (v3133 * v3129)
   t24 = (v3144 >> 0x3c)
   t25 = (v3153 >> 0x20)
   t26 = (v3155 >> (zext<64>(extract<7:0>(v3146)) & 0x3f))
   t27 = (v3162 ^ v3140)
   t28 = (v3169 * v3129)
   t29 = (v3114 ^ v3012)
   t30 = (v3125 ^ v3012)
   t31 = (v3176 ^ v3012)
   t32 = concat(0x0, ((v3234 == 0) ? 0x1 : 0x0))
   t33 = concat(0x0, ((v3234 == 1) ? 0x1 : 0x0))
   t34 = (v3251 ^ v3198)
   t35 = concat(0x0, ((v3265 == 0) ? 0x1 : 0x0))
   t36 = (v3280 ^ v3191)
   t37 = concat(0x0, ((v3294 == 0) ? 0x1 : 0x0))
   t38 = (v3289 | v3260)
   t39 = concat(0x0, ((v3321 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3325)
   t41 = (v3982 * v3990)
   t42 = (v4016 - v3992)
   t43 = (v4018 + v4037)
   t44 = (v4037 - v4051)
   t45 = (v3776 + v4220)
   t46 = (v4633 ^ v4629)
   t47 = (v4635 * v4629)
   t48 = (v4646 >> 0x3c)
   t49 = (v4655 >> 0x20)
   t50 = (v4657 >> (zext<64>(extract<7:0>(v4648)) & 0x3f))
   t51 = (v4664 ^ v4642)
   t52 = (v4671 * v4629)
   t53 = (v4678 ^ v3012)
   t54 = (v4758 + v4682)
   t55 = (v4760 * v3326)
   t56 = (v4772 - v4768)
   t57 = (v4782 + v4768)
   t58 = (v4751 - v4786)
   t59 = (v4802 + v4794)
   t60 = (v4814 ^ v4812)
   t61 = (v4816 * v4812)
   t62 = (v4827 >> 0x3c)
   t63 = (v4836 >> 0x20)
   t64 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t65 = (v4845 ^ v4823)
   t66 = (v4864 * v4812)
   t67 = (v4877 ^ v4875)
   t68 = (v4879 * v4875)
   t69 = (v4890 >> 0x3c)
   t70 = (v4899 >> 0x20)
   t71 = (v4901 >> (zext<64>(extract<7:0>(v4892)) & 0x3f))
   t72 = (v4908 ^ v4886)
   t73 = (v4915 * v4875)
   t74 = (v4957 - v4856)
   t75 = (v4871 ^ v4922)
   t76 = concat(extract<63:8>(v4642), ((v4999 == 1) ? 0x1 : 0x0))
   t77 = (v5009 ^ v5007)
   t78 = (v5011 * v5007)
   t79 = (v5022 >> 0x3c)
   t80 = (v5031 >> 0x20)
   t81 = (v5033 >> (zext<64>(extract<7:0>(v5024)) & 0x3f))
   t82 = (v5040 ^ v5018)
   t83 = (v5068 * v5007)
   t84 = (v5075 ^ v4922)
   t85 = concat(0x0, ((v5101 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5105)
   t87 = (v5117 ^ v5115)
   t88 = (v5121 * v5115)
   t89 = (v5132 >> 0x3c)
   t90 = (v5141 >> 0x20)
   t91 = (v5143 >> (zext<64>(extract<7:0>(v5134)) & 0x3f))
   t92 = (v5150 ^ v5128)
   t93 = (v5174 * v5115)
   t94 = zext<?>(v5185)
   t95 = concat(extract<63:8>(v5186), (((v4999 == 1) ? 0x1 : 0x0) & ((v5101 == 1) ? 0x1 : 0x0)))
   t96 = concat(extract<63:8>(v5186), ((((v4999 == 1) ? 0x1 : 0x0) & ((v5101 == 1) ? 0x1 : 0x0)) & 0x1))
   t97 = (v5181 ^ v4922)
   t98 = concat(0x0, ((v5224 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v5228)
  t100 = (v5240 ^ v5238)
  t101 = (v5242 * v5238)
  t102 = (v5253 >> 0x3c)
  t103 = (v5262 >> 0x20)
  t104 = (v5264 >> (zext<64>(extract<7:0>(v5255)) & 0x3f))
  t105 = (v5271 ^ v5249)
  t106 = (v5278 * v5238)
  t107 = (v5285 ^ v4922)
  t108 = (v5289 - v4856)
  t109 = (v5296 - v4980)
  t110 = (v5312 + v5304)
  t111 = zext<?>(v5514)
  t112 = zext<?>(v5517)
  t113 = (v5314 * v5518)
  t114 = (v4980 + v5536)
  t115 = (v5553 + v4856)
  t116 = (v5563 - v5555)
  t117 = concat(extract<63:8>(v5106), 0x0)
  t118 = (v5738 - v4856)
  t119 = (v5745 - v4980)
  t120 = (v5753 - v5536)
  t121 = (v5761 - v5586)
  t122 = (v5777 + v5769)
  t123 = (v5555 + v3661)
  t124 = (v5796 + v5586)
  t125 = (v5812 + v5804)
  t126 = (v5869 * v5871)
  t127 = (v5873 - v5862)
  t128 = (v5877 + v5885)
  t129 = (v5897 + v5862)
  t130 = (v5871 - v5901)
  t131 = (v5909 + v5885)
  t132 = (v5933 - v5901)
  t133 = (v5956 + v5948)
  t134 = (v5972 - v5966)
  t135 = (v5980 * v5518)
  t136 = (v5996 - v5901)
  t137 = (v6011 - v5966)
  t138 = (v6019 - v5992)
  t139 = (v6035 + v6027)
  t140 = (v6045 + v5966)
  t141 = (v6053 + v5992)
  t142 = (v6069 + v6061)
  t143 = (v6071 + v6097)
  t144 = (v6412 * v3326)
  t145 = (v6426 - v6420)
  t146 = (v6438 + v6430)
  t147 = (v6470 | v6472)
  t148 = (v6440 - v6464)
  t149 = (v6498 * v6483)
  t150 = (v6490 - v6506)
  t151 = (v6510 + v6395)
  t152 = (v6395 - v6526)
  t153 = (v6538 + v6526)
  t154 = (v6561 | v3236)
  t155 = (v6570 | v6563)
  t156 = (v6572 | v5895)
  t157 = (v6579 | v6472)
  t158 = (v6586 | v6536)
  t159 = (v6608 | v6602)
  t160 = (v6622 * v6615)
  t161 = (v6628 + v6624)
  t162 = (v6630 * v2792)
  t163 = (v6696 & v6692)
  t164 = (v6698 | v6705)
  t165 = (v6694 - v6707)
  t166 = (v6722 | v6600)
  t167 = (v6729 * v6714)
  t168 = (v6736 + v6707)
  t169 = (v6420 + v6761)
  t170 = (v6765 + v6464)
  t171 = (v6773 + v6506)
  t172 = (v6789 + v6781)
  t173 = (v6791 + v6799)
  t174 = zext<?>(v6907)
  t175 = concat(extract<63:8>(v6908), (((v5224 == 1) ? 0x1 : 0x0) & ((v4999 == 1) ? 0x1 : 0x0)))
  t176 = concat(extract<63:8>(v6908), ((((v5224 == 1) ? 0x1 : 0x0) & ((v4999 == 1) ? 0x1 : 0x0)) & 0x1))
  t177 = zext<?>(v6925)
  t178 = zext<?>(v6928)
  t179 = zext<?>(v6931)
  t180 = zext<?>(v6941)
  t181 = zext<?>(v6949)
  t182 = (v6843 * v6970)
  t183 = (v6970 * v6835)
  t184 = extract<127:64>((zext<?>(v6970) * 0x423d52848494aebc))
  t185 = (v6982 + v6977)
  t186 = (v6981 + v2927)
  t187 = (v6986 + zext<?>(v6996))
  t188 = (v7032 & v6692)
  t189 = (v7034 + v6705)
  t190 = (v7041 + v7049)
  t191 = (v7049 + v4018)
  t192 = (v7051 - v7067)
  t193 = (v7059 - v7079)
  t194 = (v7083 * v6604)
  t195 = (v7095 - v7067)
  t196 = (v7097 - v7079)
  t197 = (v7105 - v7091)
  t198 = (v7127 + v7067)
  t199 = (v7129 + v7079)
  t200 = (v7137 + v7121)
  t201 = (v7153 + v7145)
  t202 = (v7155 + v7123)
  t203 = (v7182 + v4682)
  t204 = (v7184 * v6939)
  t205 = (v7198 - v7192)
  t206 = (v7192 + v3661)
  t207 = (v7216 + v7208)
  t208 = (v7218 + v7228)
  t209 = (v7251 * v7196)
  t210 = (v7257 * v7196)
  t211 = (v7263 + v7259)
  t212 = (v7259 - v7273)
  t213 = (v7285 + v7277)
  t214 = (v7307 + v7299)
  t215 = (v7299 - v7317)
  t216 = (v7329 + v7321)
  t217 = (v7331 * v6604)
  t218 = (v7321 - v7339)
  t219 = (v7351 + v7343)
  t220 = (v7343 - v7361)
  t221 = (v7373 + v7365)
  t222 = (v7253 + v3713)
  t223 = (v7387 + v7273)
  t224 = (v7403 + v7317)
  t225 = (v7411 + v7339)
  t226 = (v7419 + v7361)
  t227 = (v7443 + v7435)
  t228 = (v7445 + v5837)
  t229 = zext<?>(v7541)
  t230 = (v7630 * v7628)
  t231 = (v7636 >> 0x20)
  t232 = (v7645 >> 0x3c)
  t233 = (v7638 >> (zext<64>(extract<7:0>(v7647)) & 0x3f))
  t234 = (v7654 ^ v7632)
  t235 = (v7661 * v7628)
  t236 = (v7668 ^ v7624)
  t237 = (v7692 * v7672)
  t238 = (v7698 ^ v7624)
  t239 = (v7700 ^ v7694)
  t240 = (v7672 * v7626)
  t241 = (v7718 - v7714)
  t242 = (v7850 * v7848)
  t243 = (v7856 >> 0x20)
  t244 = (v7865 >> 0x3c)
  t245 = (v7858 >> (zext<64>(extract<7:0>(v7867)) & 0x3f))
  t246 = (v7874 ^ v7852)
  t247 = (v7883 * v7848)
  t248 = (v7890 ^ v7846)
  t249 = (v7881 * v7894)
  t250 = -(v7901)
  t251 = zext<?>(v7917)
  t252 = zext<?>(v7924)
  t253 = (v7941 * v7894)
  t254 = -(v7943)
  t255 = (v7959 * v7894)
  t256 = -(v7961)
  t257 = (v7977 * v7894)
  t258 = (v7983 ^ v7846)
  t259 = (v7985 ^ v7979)
  t260 = (v8015 * v7894)
  t261 = (v8021 - v8017)
  t262 = (v8105 * v8103)
  t263 = (v8111 >> 0x20)
  t264 = (v8120 >> 0x3c)
  t265 = (v8113 >> (zext<64>(extract<7:0>(v8122)) & 0x3f))
  t266 = (v8129 ^ v8107)
  t267 = (v8138 * v8103)
  t268 = (v8145 ^ v8099)
  t269 = (v8170 * v8149)
  t270 = -(v8172)
  t271 = (v8188 * v8149)
  t272 = (v8194 ^ v8099)
  t273 = (v8196 ^ v8190)
  t274 = (v8210 * v8149)
  t275 = (v8216 - v8212)
  t276 = (v8282 * v8280)
  t277 = (v8288 >> 0x20)
  t278 = (v8297 >> 0x3c)
  t279 = (v8290 >> (zext<64>(extract<7:0>(v8299)) & 0x3f))
  t280 = (v8306 ^ v8284)
  t281 = (v8313 * v8280)
  t282 = (v8320 ^ v8278)
  t283 = (v8331 * v8324)
  t284 = (v8337 ^ v8333)
  t285 = (v8346 * v8324)
  t286 = (v8352 ^ v8348)
  t287 = (v8361 * v8324)
  t288 = (v8367 ^ v8363)
  t289 = extract<63:56>(v2048)
  t290 = extract<55:48>(v2048)
  t291 = extract<47:40>(v2048)
  t292 = extract<39:32>(v2048)
  t293 = extract<31:24>(v2048)
  t294 = extract<23:16>(v2048)
  t295 = extract<15:8>(v2048)
  t296 = extract<63:56>(v2050)
  t297 = extract<55:48>(v2050)
  t298 = extract<47:40>(v2050)
  t299 = extract<39:32>(v2050)
  t300 = extract<31:24>(v2050)
  t301 = extract<23:16>(v2050)
  t302 = extract<15:8>(v2050)
  t303 = extract<63:56>(v2054)
  t304 = extract<55:48>(v2054)
  t305 = extract<47:40>(v2054)
  t306 = extract<39:32>(v2054)
  t307 = extract<31:24>(v2054)
  t308 = extract<23:16>(v2054)
  t309 = extract<15:8>(v2054)
  t310 = extract<63:56>(v2058)
  t311 = extract<55:48>(v2058)
  t312 = extract<47:40>(v2058)
  t313 = extract<39:32>(v2058)
  t314 = extract<31:24>(v2058)
  t315 = extract<23:16>(v2058)
  t316 = extract<15:8>(v2058)
  t317 = extract<63:56>(v2056)
  t318 = extract<55:48>(v2056)
  t319 = extract<47:40>(v2056)
  t320 = extract<39:32>(v2056)
  t321 = extract<31:24>(v2056)
  t322 = extract<23:16>(v2056)
  t323 = extract<15:8>(v2056)
  t324 = extract<63:56>(v2051)
  t325 = extract<55:48>(v2051)
  t326 = extract<47:40>(v2051)
  t327 = extract<39:32>(v2051)
  t328 = extract<31:24>(v2051)
  t329 = extract<23:16>(v2051)
  t330 = extract<15:8>(v2051)
  t331 = extract<63:56>(v2053)
  t332 = extract<55:48>(v2053)
  t333 = extract<47:40>(v2053)
  t334 = extract<39:32>(v2053)
  t335 = extract<31:24>(v2053)
  t336 = extract<23:16>(v2053)
  t337 = extract<15:8>(v2053)
  t338 = extract<63:56>(v2055)
  t339 = extract<55:48>(v2055)
  t340 = extract<47:40>(v2055)
  t341 = extract<39:32>(v2055)
  t342 = extract<31:24>(v2055)
  t343 = extract<23:16>(v2055)
  t344 = extract<15:8>(v2055)
  t345 = extract<63:56>(v2057)
  t346 = extract<55:48>(v2057)
  t347 = extract<47:40>(v2057)
  t348 = extract<39:32>(v2057)
  t349 = extract<31:24>(v2057)
  t350 = extract<23:16>(v2057)
  t351 = extract<15:8>(v2057)
  t352 = extract<63:56>(v2403)
  t353 = extract<55:48>(v2403)
  t354 = extract<47:40>(v2403)
  t355 = extract<39:32>(v2403)
  t356 = extract<31:24>(v2403)
  t357 = extract<23:16>(v2403)
  t358 = extract<15:8>(v2403)
  t359 = extract<63:56>(v2059)
  t360 = extract<55:48>(v2059)
  t361 = extract<47:40>(v2059)
  t362 = extract<39:32>(v2059)
  t363 = extract<31:24>(v2059)
  t364 = extract<23:16>(v2059)
  t365 = extract<15:8>(v2059)
  t366 = extract<63:56>(v2049)
  t367 = extract<55:48>(v2049)
  t368 = extract<47:40>(v2049)
  t369 = extract<39:32>(v2049)
  t370 = extract<31:24>(v2049)
  t371 = extract<23:16>(v2049)
  t372 = extract<15:8>(v2049)
  t373 = extract<63:56>(v2792)
  t374 = extract<55:48>(v2792)
  t375 = extract<47:40>(v2792)
  t376 = extract<39:32>(v2792)
  t377 = extract<31:24>(v2792)
  t378 = extract<23:16>(v2792)
  t379 = extract<15:8>(v2792)
  t380 = extract<63:56>(v3012)
  t381 = extract<55:48>(v3012)
  t382 = extract<47:40>(v3012)
  t383 = extract<39:32>(v3012)
  t384 = extract<31:24>(v3012)
  t385 = extract<23:16>(v3012)
  t386 = extract<15:8>(v3012)
  t387 = (v3205 - v3212)
  t388 = (extract<31:0>(v3249) & extract<31:0>(v3323))
  t389 = extract<63:56>(v3326)
  t390 = extract<55:48>(v3326)
  t391 = extract<47:40>(v3326)
  t392 = extract<39:32>(v3326)
  t393 = extract<31:24>(v3325)
  t394 = extract<23:16>(v3325)
  t395 = extract<15:8>(v3325)
  t396 = extract<63:56>(v3674)
  t397 = extract<55:48>(v3674)
  t398 = extract<47:40>(v3674)
  t399 = extract<39:32>(v3674)
  t400 = extract<31:24>(v3674)
  t401 = extract<23:16>(v3674)
  t402 = extract<15:8>(v3674)
  t403 = extract<63:56>(v3687)
  t404 = extract<55:48>(v3687)
  t405 = extract<47:40>(v3687)
  t406 = extract<39:32>(v3687)
  t407 = extract<31:24>(v3687)
  t408 = extract<23:16>(v3687)
  t409 = extract<15:8>(v3687)
  t410 = extract<63:56>(v3700)
  t411 = extract<55:48>(v3700)
  t412 = extract<47:40>(v3700)
  t413 = extract<39:32>(v3700)
  t414 = extract<31:24>(v3700)
  t415 = extract<23:16>(v3700)
  t416 = extract<15:8>(v3700)
  t417 = extract<63:56>(v3752)
  t418 = extract<55:48>(v3752)
  t419 = extract<47:40>(v3752)
  t420 = extract<39:32>(v3752)
  t421 = extract<31:24>(v3752)
  t422 = extract<23:16>(v3752)
  t423 = extract<15:8>(v3752)
  t424 = extract<63:56>(v3992)
  t425 = extract<55:48>(v3992)
  t426 = extract<47:40>(v3992)
  t427 = extract<39:32>(v3992)
  t428 = extract<31:24>(v3992)
  t429 = extract<23:16>(v3992)
  t430 = extract<15:8>(v3992)
  t431 = extract<63:56>(v4018)
  t432 = extract<55:48>(v4018)
  t433 = extract<47:40>(v4018)
  t434 = extract<39:32>(v4018)
  t435 = extract<31:24>(v4018)
  t436 = extract<23:16>(v4018)
  t437 = extract<15:8>(v4018)
  t438 = extract<63:56>(v4047)
  t439 = extract<55:48>(v4047)
  t440 = extract<47:40>(v4047)
  t441 = extract<39:32>(v4047)
  t442 = extract<31:24>(v4047)
  t443 = extract<23:16>(v4047)
  t444 = extract<15:8>(v4047)
  t445 = extract<63:56>(v4220)
  t446 = extract<55:48>(v4220)
  t447 = extract<47:40>(v4220)
  t448 = extract<39:32>(v4220)
  t449 = extract<31:24>(v4220)
  t450 = extract<23:16>(v4220)
  t451 = extract<15:8>(v4220)
  t452 = extract<63:56>(v4239)
  t453 = extract<55:48>(v4239)
  t454 = extract<47:40>(v4239)
  t455 = extract<39:32>(v4239)
  t456 = extract<31:24>(v4239)
  t457 = extract<23:16>(v4239)
  t458 = extract<15:8>(v4239)
  t459 = extract<63:56>(v4682)
  t460 = extract<55:48>(v4682)
  t461 = extract<47:40>(v4682)
  t462 = extract<39:32>(v4682)
  t463 = extract<31:24>(v4682)
  t464 = extract<23:16>(v4682)
  t465 = extract<15:8>(v4682)
  t466 = (v4984 - v4991)
  t467 = ((v4999 == 1) ? 0x1 : 0x0)
  t468 = (v5079 - v5086)
  t469 = extract<31:0>(v5103)
  t470 = extract<31:0>(v5001)
  t471 = (v5202 - v5209)
  t472 = extract<31:0>(v5226)
  t473 = ((v5224 == 1) ? 0x1 : 0x0)
  t474 = ((((v4999 == 1) ? 0x1 : 0x0) & ((v5101 == 1) ? 0x1 : 0x0)) & 0x1)
  t475 = zext<?>(v5513)
  t476 = (v5514 & v5228)
  t477 = extract<63:56>(v5518)
  t478 = extract<55:48>(v5518)
  t479 = extract<47:40>(v5518)
  t480 = extract<39:32>(v5518)
  t481 = extract<31:24>(v5517)
  t482 = extract<23:16>(v5517)
  t483 = extract<15:8>(v5517)
  t484 = extract<63:56>(v5837)
  t485 = extract<55:48>(v5837)
  t486 = extract<47:40>(v5837)
  t487 = extract<39:32>(v5837)
  t488 = extract<31:24>(v5837)
  t489 = extract<23:16>(v5837)
  t490 = extract<15:8>(v5837)
  t491 = extract<63:56>(v5845)
  t492 = extract<55:48>(v5845)
  t493 = extract<47:40>(v5845)
  t494 = extract<39:32>(v5845)
  t495 = extract<31:24>(v5845)
  t496 = extract<23:16>(v5845)
  t497 = extract<15:8>(v5845)
  t498 = extract<63:56>(v6101)
  t499 = extract<55:48>(v6101)
  t500 = extract<47:40>(v6101)
  t501 = extract<39:32>(v6101)
  t502 = extract<31:24>(v6101)
  t503 = extract<23:16>(v6101)
  t504 = extract<15:8>(v6101)
  t505 = extract<63:56>(v6542)
  t506 = extract<55:48>(v6542)
  t507 = extract<47:40>(v6542)
  t508 = extract<39:32>(v6542)
  t509 = extract<31:24>(v6542)
  t510 = extract<23:16>(v6542)
  t511 = extract<15:8>(v6542)
  t512 = extract<63:56>(v6638)
  t513 = extract<55:48>(v6638)
  t514 = extract<47:40>(v6638)
  t515 = extract<39:32>(v6638)
  t516 = extract<31:24>(v6638)
  t517 = extract<23:16>(v6638)
  t518 = extract<15:8>(v6638)
  t519 = extract<63:56>(v6740)
  t520 = extract<55:48>(v6740)
  t521 = extract<47:40>(v6740)
  t522 = extract<39:32>(v6740)
  t523 = extract<31:24>(v6740)
  t524 = extract<23:16>(v6740)
  t525 = extract<15:8>(v6740)
  t526 = extract<63:56>(v6803)
  t527 = extract<55:48>(v6803)
  t528 = extract<47:40>(v6803)
  t529 = extract<39:32>(v6803)
  t530 = extract<31:24>(v6803)
  t531 = extract<23:16>(v6803)
  t532 = extract<15:8>(v6803)
  t533 = ((((v5224 == 1) ? 0x1 : 0x0) & ((v4999 == 1) ? 0x1 : 0x0)) & 0x1)
  t534 = zext<?>(v6924)
  t535 = (v6928 & v6925)
  t536 = (0x1 | v3325)
  t537 = (v6931 | v6941)
  t538 = extract<63:56>(v7002)
  t539 = extract<55:48>(v7002)
  t540 = extract<47:40>(v7002)
  t541 = extract<39:32>(v7002)
  t542 = extract<31:24>(v7002)
  t543 = extract<23:16>(v7002)
  t544 = extract<15:8>(v7002)
  t545 = extract<63:56>(v6994)
  t546 = extract<55:48>(v6994)
  t547 = extract<47:40>(v6994)
  t548 = extract<39:32>(v6994)
  t549 = extract<31:24>(v6994)
  t550 = extract<23:16>(v6994)
  t551 = extract<15:8>(v6994)
  t552 = extract<63:56>(v7163)
  t553 = extract<55:48>(v7163)
  t554 = extract<47:40>(v7163)
  t555 = extract<39:32>(v7163)
  t556 = extract<31:24>(v7163)
  t557 = extract<23:16>(v7163)
  t558 = extract<15:8>(v7163)
  t559 = extract<63:56>(v7232)
  t560 = extract<55:48>(v7232)
  t561 = extract<47:40>(v7232)
  t562 = extract<39:32>(v7232)
  t563 = extract<31:24>(v7232)
  t564 = extract<23:16>(v7232)
  t565 = extract<15:8>(v7232)
  t566 = concat(v7011, v7012, v7013, v7014, v7015, v7016, v7017, v7018, v7022, v7023, v7024, v7025, v7026, v7027, v7028, v7029)
  t567 = extract<63:56>(v7499)
  t568 = extract<55:48>(v7499)
  t569 = extract<47:40>(v7499)
  t570 = extract<39:32>(v7499)
  t571 = extract<31:24>(v7499)
  t572 = extract<23:16>(v7499)
  t573 = extract<15:8>(v7499)
  t574 = extract<63:56>(v7507)
  t575 = extract<55:48>(v7507)
  t576 = extract<47:40>(v7507)
  t577 = extract<39:32>(v7507)
  t578 = extract<31:24>(v7507)
  t579 = extract<23:16>(v7507)
  t580 = extract<15:8>(v7507)
  t581 = extract<63:56>(v7539)
  t582 = extract<55:48>(v7539)
  t583 = extract<47:40>(v7539)
  t584 = extract<39:32>(v7539)
  t585 = extract<31:24>(v7539)
  t586 = extract<23:16>(v7539)
  t587 = extract<15:8>(v7539)
  t588 = extract<63:56>(v7537)
  t589 = extract<55:48>(v7537)
  t590 = extract<47:40>(v7537)
  t591 = extract<39:32>(v7537)
  t592 = extract<31:24>(v7537)
  t593 = extract<23:16>(v7537)
  t594 = extract<15:8>(v7537)
  t595 = extract<63:56>(v7493)
  t596 = extract<55:48>(v7493)
  t597 = extract<47:40>(v7493)
  t598 = extract<39:32>(v7493)
  t599 = extract<31:24>(v7493)
  t600 = extract<23:16>(v7493)
  t601 = extract<15:8>(v7493)
  t602 = extract<63:56>(v7523)
  t603 = extract<55:48>(v7523)
  t604 = extract<47:40>(v7523)
  t605 = extract<39:32>(v7523)
  t606 = extract<31:24>(v7523)
  t607 = extract<23:16>(v7523)
  t608 = extract<15:8>(v7523)
  t609 = extract<63:56>(v7521)
  t610 = extract<55:48>(v7521)
  t611 = extract<47:40>(v7521)
  t612 = extract<39:32>(v7521)
  t613 = extract<31:24>(v7521)
  t614 = extract<23:16>(v7521)
  t615 = extract<15:8>(v7521)
  t616 = extract<63:56>(v7622)
  t617 = extract<55:48>(v7622)
  t618 = extract<47:40>(v7622)
  t619 = extract<39:32>(v7622)
  t620 = extract<31:24>(v7622)
  t621 = extract<23:16>(v7622)
  t622 = extract<15:8>(v7622)
  t623 = extract<63:56>(v7707)
  t624 = extract<55:48>(v7707)
  t625 = extract<47:40>(v7707)
  t626 = extract<39:32>(v7707)
  t627 = extract<31:24>(v7707)
  t628 = extract<23:16>(v7707)
  t629 = extract<15:8>(v7707)
  t630 = extract<63:56>(v7529)
  t631 = extract<55:48>(v7529)
  t632 = extract<47:40>(v7529)
  t633 = extract<39:32>(v7529)
  t634 = extract<31:24>(v7529)
  t635 = extract<23:16>(v7529)
  t636 = extract<15:8>(v7529)
  t637 = extract<63:56>(v7714)
  t638 = extract<55:48>(v7714)
  t639 = extract<47:40>(v7714)
  t640 = extract<39:32>(v7714)
  t641 = extract<31:24>(v7714)
  t642 = extract<23:16>(v7714)
  t643 = extract<15:8>(v7714)
  t644 = (extract<31:0>(v7894) * 0xcdddc476)
  t645 = (v7917 ^ 0xffffffff)
  t646 = (v7924 - 0xe2eaae55)
  t647 = extract<63:56>(v7907)
  t648 = extract<55:48>(v7907)
  t649 = extract<47:40>(v7907)
  t650 = extract<39:32>(v7907)
  t651 = extract<31:24>(v7907)
  t652 = extract<23:16>(v7907)
  t653 = extract<15:8>(v7907)
  t654 = extract<63:56>(v7846)
  t655 = extract<55:48>(v7846)
  t656 = extract<47:40>(v7846)
  t657 = extract<39:32>(v7846)
  t658 = extract<31:24>(v7846)
  t659 = extract<23:16>(v7846)
  t660 = extract<15:8>(v7846)
  t661 = extract<63:56>(v7918)
  t662 = extract<55:48>(v7918)
  t663 = extract<47:40>(v7918)
  t664 = extract<39:32>(v7918)
  t665 = extract<31:24>(v7917)
  t666 = extract<23:16>(v7917)
  t667 = extract<15:8>(v7917)
  t668 = extract<63:56>(v8099)
  t669 = extract<55:48>(v8099)
  t670 = extract<47:40>(v8099)
  t671 = extract<39:32>(v8099)
  t672 = extract<31:24>(v8099)
  t673 = extract<23:16>(v8099)
  t674 = extract<15:8>(v8099)
  t675 = extract<63:56>(v8149)
  t676 = extract<55:48>(v8149)
  t677 = extract<47:40>(v8149)
  t678 = extract<39:32>(v8149)
  t679 = extract<31:24>(v8149)
  t680 = extract<23:16>(v8149)
  t681 = extract<15:8>(v8149)
  t682 = (v8354 & v8339)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b4fa5b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a7adf7: mov rbp, rsp
    rbp = v2770;

    // 0x142a7ae01: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142a7ae06: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142a7ae0e: mov r9, r12
    r9 = v2673;

    // 0x142a7ae11: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x142a7ae5c: imul rcx, r13
    rcx = v2870;

    // 0x142a7aea5: mov rdi, rsi
    rdi = v2792;

    // 0x142a7aea8: xor rdi, rax
    rdi = t1;

    // 0x142a7aeab: imul rdi, rax
    rdi = t2;

    // 0x142a7aeaf: mov rcx, rdi
    rcx = v2976;

    // 0x142a7aeb2: shr rcx, 0x3c
    rcx = t3;

    // 0x142a7aeb6: mov rdx, rdi
    rdx = v2976;

    // 0x142a7aeb9: shr rdx, 0x20
    rdx = t4;

    // 0x142a7aebd: shr rdx, cl
    rdx = t5;

    // 0x142a7aec0: xor rdx, rdi
    rdx = t6;

    // 0x142a7aec3: imul rdx, rax
    rdx = t7;

    // 0x142a7aed1: mov r11, rsi
    r11 = v2792;

    // 0x142a7aed4: xor r11, r10
    r11 = t8;

    // 0x142a7aed7: imul r11, r10
    r11 = t9;

    // 0x142a7aedb: mov rcx, r11
    rcx = v3027;

    // 0x142a7aede: shr rcx, 0x3c
    rcx = t10;

    // 0x142a7aee2: mov rax, r11
    rax = v3027;

    // 0x142a7aee5: shr rax, 0x20
    rax = t11;

    // 0x142a7aee9: shr rax, cl
    rax = t12;

    // 0x142a7aef6: mov r14, rsi
    r14 = v2792;

    // 0x142a7aefd: xor r14, rbx
    r14 = t13;

    // 0x142a7af00: imul r14, rbx
    r14 = t14;

    // 0x142a7af04: mov rcx, r14
    rcx = v3078;

    // 0x142a7af07: shr rcx, 0x3c
    rcx = t15;

    // 0x142a7af0b: mov rdi, r14
    rdi = v3078;

    // 0x142a7af0e: shr rdi, 0x20
    rdi = t16;

    // 0x142a7af12: shr rdi, cl
    rdi = t17;

    // 0x142a7af15: xor rax, r11
    rax = t18;

    // 0x142a7af18: imul rax, r10
    rax = t19;

    // 0x142a7af1c: xor rdi, r14
    rdi = t20;

    // 0x142a7af1f: imul rdi, rbx
    rdi = t21;

    // 0x142a7af2d: mov r11, rsi
    r11 = v2792;

    // 0x142a7af30: xor r11, r10
    r11 = t22;

    // 0x142a7af33: imul r11, r10
    r11 = t23;

    // 0x142a7af37: mov rcx, r11
    rcx = v3140;

    // 0x142a7af3a: shr rcx, 0x3c
    rcx = t24;

    // 0x142a7af3e: mov rbx, r11
    rbx = v3140;

    // 0x142a7af41: shr rbx, 0x20
    rbx = t25;

    // 0x142a7af45: shr rbx, cl
    rbx = t26;

    // 0x142a7af48: xor rbx, r11
    rbx = t27;

    // 0x142a7af4b: imul rbx, r10
    rbx = t28;

    // 0x142a7af53: xor rax, rdx
    rax = t29;

    // 0x142a7af56: xor rdi, rdx
    rdi = t30;

    // 0x142a7af59: xor rbx, rdx
    rbx = t31;

    // 0x142a7af6f: setne r11b
    r11 = t32;

    // 0x142a7af7a: sete r10b
    r10 = t33;

    // 0x142a7af8b: xor rcx, rdi
    rcx = t34;

    // 0x142a7af8e: setne r11b
    r11 = t35;

    // 0x142a7afa6: xor rdi, rax
    rdi = t36;

    // 0x142a7afa9: setne r11b
    r11 = t37;

    // 0x142a7afb6: or rdi, rcx
    rdi = t38;

    // 0x142a7afb9: sete al
    rax = t39;

    // 0x142a7afbc: and r10d, eax
    r10 = t40;

    // 0x142a7afc3: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142a7afd5: mov r10, rax
    r10 = v3344;

    // 0x142a7afd8: mov rsi, rax
    rsi = v3344;

    // 0x142a7afdb: xor r10, rdi
    r10 = v3346;

    // 0x142a7afe2: mov rcx, r10
    rcx = v3359;

    // 0x142a7afe9: mov rax, r10
    rax = v3359;

    // 0x142a7affd: mov r14, rsi
    r14 = v3350;

    // 0x142a7b000: xor r14, rbx
    r14 = v3388;

    // 0x142a7b007: mov rcx, r14
    rcx = v3399;

    // 0x142a7b00e: mov r12, r14
    r12 = v3399;

    // 0x142a7b015: shr r12, cl
    r12 = v3414;

    // 0x142a7b044: mov r10, rsi
    r10 = v3350;

    // 0x142a7b047: xor r10, rax
    r10 = v3466;

    // 0x142a7b04e: mov rcx, r10
    rcx = v3488;

    // 0x142a7b055: mov rbx, r10
    rbx = v3488;

    // 0x142a7b090: mov r10, rsi
    r10 = v3350;

    // 0x142a7b093: xor r10, rdi
    r10 = v3573;

    // 0x142a7b09a: mov rcx, r10
    rcx = v3584;

    // 0x142a7b0a1: mov rbx, r10
    rbx = v3584;

    // 0x142a7b0db: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x142a7b0e5: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x142a7b0ed: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x142a7b0f8: mov rcx, qword ptr [r9 + 0x88]
    rcx = v2058;

    // 0x142a7b106: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2390;

    // 0x142a7b12d: mov r11, qword ptr [r9 + 0x170]
    r11 = v2049;

    // 0x142a7b163: mov rdx, r15
    rdx = v2798;

    // 0x142a7b169: mov r10, qword ptr [rbp - 0x20]
    r10 = v2841;

    // 0x142a7b16d: mov rdi, r10
    rdi = v3812;

    // 0x142a7b180: mov r15, r13
    r15 = v2826;

    // 0x142a7b183: imul r8, r13
    r8 = v3826;

    // 0x142a7b187: mov r13, qword ptr [rbp - 0x78]
    r13 = v2794;

    // 0x142a7b1ac: mov rdi, r10
    rdi = v3812;

    // 0x142a7b1bf: imul r8, r15
    r8 = v3900;

    // 0x142a7b1da: mov rcx, r14
    rcx = v3799;

    // 0x142a7b1fd: mov rax, qword ptr [rbp - 0x30]
    rax = v3326;

    // 0x142a7b201: imul rdi, rax
    rdi = t41;

    // 0x142a7b20c: mov rax, rcx
    rax = v3953;

    // 0x142a7b20f: or rax, qword ptr [rbp - 0x38]
    rax = v3546;

    // 0x142a7b213: mov rcx, r11
    rcx = v3752;

    // 0x142a7b216: sub rcx, rdi
    rcx = t42;

    // 0x142a7b22a: add rcx, r14
    rcx = t43;

    // 0x142a7b22d: imul rcx, rax
    rcx = v4039;

    // 0x142a7b231: mov r8, rcx
    r8 = v4047;

    // 0x142a7b248: mov rax, r10
    rax = v3812;

    // 0x142a7b268: mov rax, r10
    rax = v3812;

    // 0x142a7b27b: imul rdi, r15
    rdi = v4114;

    // 0x142a7b2a0: mov r11, qword ptr [rbp - 0x80]
    r11 = v3713;

    // 0x142a7b2cb: sub r14, r8
    r14 = t44;

    // 0x142a7b2d5: add rbx, r14
    rbx = t45;

    // 0x142a7b2e6: imul rsi, r15
    rsi = v4085;

    // 0x142a7b2fe: mov r14, rax
    r14 = v4294;

    // 0x142a7b301: imul rcx, r15
    rcx = v4212;

    // 0x142a7b350: imul rdi, rax
    rdi = v4384;

    // 0x142a7b354: mov r15, rax
    r15 = v4355;

    // 0x142a7b369: mov r10, rax
    r10 = v4415;

    // 0x142a7b392: imul r8, rax
    r8 = v4446;

    // 0x142a7b3d4: mov rbx, rdx
    rbx = v3803;

    // 0x142a7b3dd: imul rax, r15
    rax = v4539;

    // 0x142a7b3f1: imul rcx, r10
    rcx = v4588;

    // 0x142a7b3f8: mov r9, r14
    r9 = v4302;

    // 0x142a7b40f: mov r10, qword ptr [rbp - 0x70]
    r10 = v2792;

    // 0x142a7b413: mov rdi, r10
    rdi = v4631;

    // 0x142a7b416: xor rdi, rsi
    rdi = t46;

    // 0x142a7b419: imul rdi, rsi
    rdi = t47;

    // 0x142a7b41d: mov rcx, rdi
    rcx = v4642;

    // 0x142a7b420: shr rcx, 0x3c
    rcx = t48;

    // 0x142a7b424: mov rax, rdi
    rax = v4642;

    // 0x142a7b427: shr rax, 0x20
    rax = t49;

    // 0x142a7b42b: shr rax, cl
    rax = t50;

    // 0x142a7b42e: xor rax, rdi
    rax = t51;

    // 0x142a7b431: imul rax, rsi
    rax = t52;

    // 0x142a7b435: xor rax, qword ptr [rbp - 0x10]
    rax = t53;

    // 0x142a7b44a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3350;

    // 0x142a7b44e: xor rsi, rdx
    rsi = v4700;

    // 0x142a7b455: mov rcx, rsi
    rcx = v4711;

    // 0x142a7b45c: mov r8, rsi
    r8 = v4711;

    // 0x142a7b463: shr r8, cl
    r8 = v4726;

    // 0x142a7b47a: add rcx, rax
    rcx = t54;

    // 0x142a7b47d: imul rcx, qword ptr [rbp - 0x30]
    rcx = t55;

    // 0x142a7b48c: sub rdx, rcx
    rdx = t56;

    // 0x142a7b48f: imul rdx, qword ptr [rbp - 0x38]
    rdx = v4774;

    // 0x142a7b494: add rdx, rcx
    rdx = t57;

    // 0x142a7b497: sub r8, rdx
    r8 = t58;

    // 0x142a7b4a4: add r14, r8
    r14 = t59;

    // 0x142a7b4b1: mov r11, r10
    r11 = v4631;

    // 0x142a7b4b4: xor r11, r8
    r11 = t60;

    // 0x142a7b4b7: imul r11, r8
    r11 = t61;

    // 0x142a7b4bb: mov rcx, r11
    rcx = v4823;

    // 0x142a7b4be: shr rcx, 0x3c
    rcx = t62;

    // 0x142a7b4c2: mov rsi, r11
    rsi = v4823;

    // 0x142a7b4c5: shr rsi, 0x20
    rsi = t63;

    // 0x142a7b4c9: shr rsi, cl
    rsi = t64;

    // 0x142a7b4d1: add r14, rdx
    r14 = v4786;

    // 0x142a7b4d4: xor rsi, r11
    rsi = t65;

    // 0x142a7b4d7: imul rsi, r8
    rsi = t66;

    // 0x142a7b4e5: mov r8, r10
    r8 = v4631;

    // 0x142a7b4e8: xor r8, rdx
    r8 = t67;

    // 0x142a7b4eb: imul r8, rdx
    r8 = t68;

    // 0x142a7b4ef: mov rcx, r8
    rcx = v4886;

    // 0x142a7b4f2: shr rcx, 0x3c
    rcx = t69;

    // 0x142a7b4f6: mov r11, r8
    r11 = v4886;

    // 0x142a7b4f9: shr r11, 0x20
    r11 = t70;

    // 0x142a7b4fd: shr r11, cl
    r11 = t71;

    // 0x142a7b500: xor r11, r8
    r11 = t72;

    // 0x142a7b503: imul r11, rdx
    r11 = t73;

    // 0x142a7b521: sub r12, r14
    r12 = t74;

    // 0x142a7b52b: imul r12, rax
    r12 = v4959;

    // 0x142a7b52f: xor rsi, r11
    rsi = t75;

    // 0x142a7b53f: sete dil
    rdi = t76;

    // 0x142a7b551: mov rax, r10
    rax = v4631;

    // 0x142a7b554: xor rax, rdx
    rax = t77;

    // 0x142a7b557: imul rax, rdx
    rax = t78;

    // 0x142a7b55b: mov rcx, rax
    rcx = v5018;

    // 0x142a7b55e: shr rcx, 0x3c
    rcx = t79;

    // 0x142a7b562: mov rsi, rax
    rsi = v5018;

    // 0x142a7b565: shr rsi, 0x20
    rsi = t80;

    // 0x142a7b569: shr rsi, cl
    rsi = t81;

    // 0x142a7b56c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4269;

    // 0x142a7b575: xor rsi, rax
    rsi = t82;

    // 0x142a7b578: imul rsi, rdx
    rsi = t83;

    // 0x142a7b57c: xor rsi, r11
    rsi = t84;

    // 0x142a7b58e: sete cl
    rcx = t85;

    // 0x142a7b591: mov r8d, ecx
    r8 = t86;

    // 0x142a7b5a1: mov rdx, r10
    rdx = v4631;

    // 0x142a7b5a4: mov r13, r10
    r13 = v4631;

    // 0x142a7b5a7: xor rdx, rax
    rdx = t87;

    // 0x142a7b5aa: imul rdx, rax
    rdx = t88;

    // 0x142a7b5ae: mov rcx, rdx
    rcx = v5128;

    // 0x142a7b5b1: shr rcx, 0x3c
    rcx = t89;

    // 0x142a7b5b5: mov rsi, rdx
    rsi = v5128;

    // 0x142a7b5b8: shr rsi, 0x20
    rsi = t90;

    // 0x142a7b5bc: shr rsi, cl
    rsi = t91;

    // 0x142a7b5c9: mov r10, qword ptr [rbp - 0x28]
    r10 = v4134;

    // 0x142a7b5cd: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4174;

    // 0x142a7b5d5: xor rsi, rdx
    rsi = t92;

    // 0x142a7b5d8: imul rsi, rax
    rsi = t93;

    // 0x142a7b5dc: mov ebx, edi
    rbx = t94;

    // 0x142a7b5de: and bl, r8b
    rbx = t95;

    // 0x142a7b5e1: and bl, r15b
    rbx = t96;

    // 0x142a7b5e4: xor rsi, r11
    rsi = t97;

    // 0x142a7b5f6: sete cl
    rcx = t98;

    // 0x142a7b5f9: mov edi, ecx
    rdi = t99;

    // 0x142a7b608: mov rdx, r13
    rdx = v5119;

    // 0x142a7b60b: xor rdx, rax
    rdx = t100;

    // 0x142a7b60e: imul rdx, rax
    rdx = t101;

    // 0x142a7b612: mov rcx, rdx
    rcx = v5249;

    // 0x142a7b615: shr rcx, 0x3c
    rcx = t102;

    // 0x142a7b619: mov r10, rdx
    r10 = v5249;

    // 0x142a7b61c: shr r10, 0x20
    r10 = t103;

    // 0x142a7b620: shr r10, cl
    r10 = t104;

    // 0x142a7b623: xor r10, rdx
    r10 = t105;

    // 0x142a7b626: imul r10, rax
    r10 = t106;

    // 0x142a7b62a: xor r10, r11
    r10 = t107;

    // 0x142a7b62d: sub r10, r14
    r10 = t108;

    // 0x142a7b630: sub r10, r12
    r10 = t109;

    // 0x142a7b63d: add r9, r10
    r9 = t110;

    // 0x142a7b64a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3350;

    // 0x142a7b64e: mov rax, rsi
    rax = v5324;

    // 0x142a7b651: xor rax, r11
    rax = v5322;

    // 0x142a7b658: mov rcx, rax
    rcx = v5335;

    // 0x142a7b65f: mov rdx, rax
    rdx = v5335;

    // 0x142a7b676: mov r15, rsi
    r15 = v5324;

    // 0x142a7b679: mov rax, rsi
    rax = v5324;

    // 0x142a7b67c: xor r15, r10
    r15 = v5371;

    // 0x142a7b683: mov rcx, r15
    rcx = v5384;

    // 0x142a7b68a: mov rsi, r15
    rsi = v5384;

    // 0x142a7b6ac: mov r11, rax
    r11 = v5375;

    // 0x142a7b6af: mov r13, rax
    r13 = v5375;

    // 0x142a7b6b2: xor r11, r10
    r11 = v5435;

    // 0x142a7b6b9: mov rcx, r11
    rcx = v5448;

    // 0x142a7b6c0: mov r15, r11
    r15 = v5448;

    // 0x142a7b6ee: movzx eax, bl
    rax = t111;

    // 0x142a7b6f1: and eax, edi
    rax = t112;

    // 0x142a7b6f7: imul r9, rax
    r9 = t113;

    // 0x142a7b6fb: mov rax, qword ptr [rbp - 0x58]
    rax = v4556;

    // 0x142a7b702: mov r11, qword ptr [rbp - 0x20]
    r11 = v4415;

    // 0x142a7b709: lea rbx, [r12 + r9]
    rbx = t114;

    // 0x142a7b70d: add rbx, r14
    rbx = t115;

    // 0x142a7b71a: sub r15, rbx
    r15 = t116;

    // 0x142a7b725: imul r15, rax
    r15 = v5565;

    // 0x142a7b72c: sete r8b
    r8 = t117;

    // 0x142a7b73a: mov rax, r13
    rax = v5439;

    // 0x142a7b73d: mov rdx, r13
    rdx = v5439;

    // 0x142a7b740: xor rax, r10
    rax = v5599;

    // 0x142a7b747: mov rcx, rax
    rcx = v5612;

    // 0x142a7b74e: mov r13, rax
    r13 = v5612;

    // 0x142a7b75f: and r8b, r11b
    r8 = t117;

    // 0x142a7b783: mov rax, rdx
    rax = v5603;

    // 0x142a7b786: mov r11, rdx
    r11 = v5603;

    // 0x142a7b789: xor rax, rdi
    rax = v5685;

    // 0x142a7b790: mov rcx, rax
    rcx = v5698;

    // 0x142a7b797: mov r13, rax
    r13 = v5698;

    // 0x142a7b7ab: sub r13, r14
    r13 = t118;

    // 0x142a7b7ae: sub r13, r12
    r13 = t119;

    // 0x142a7b7b1: sub r13, r9
    r13 = t120;

    // 0x142a7b7b4: sub r13, r15
    r13 = t121;

    // 0x142a7b7c1: add rax, r13
    rax = t122;

    // 0x142a7b7cb: add rbx, qword ptr [rbp - 0x90]
    rbx = t123;

    // 0x142a7b7d2: add rbx, r15
    rbx = t124;

    // 0x142a7b7df: add rcx, rbx
    rcx = t125;

    // 0x142a7b7ed: add rcx, rax
    rcx = v5814;

    // 0x142a7b7f0: mov r13, rcx
    r13 = v5837;

    // 0x142a7b804: mov r12, qword ptr [rbp - 0x58]
    r12 = v4556;

    // 0x142a7b815: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3674;

    // 0x142a7b819: imul rax, rdi
    rax = t126;

    // 0x142a7b81d: sub rax, rcx
    rax = t127;

    // 0x142a7b82a: add rax, rdx
    rax = t128;

    // 0x142a7b82d: mov r15, qword ptr [rbp - 0x38]
    r15 = v3546;

    // 0x142a7b831: imul rax, r15
    rax = v5887;

    // 0x142a7b835: add rax, rcx
    rax = t129;

    // 0x142a7b838: sub rdi, rax
    rdi = t130;

    // 0x142a7b83b: add rdi, rdx
    rdi = t131;

    // 0x142a7b83e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3953;

    // 0x142a7b853: sub rsi, rax
    rsi = t132;

    // 0x142a7b856: sub rsi, rcx
    rsi = v5940;

    // 0x142a7b863: add rdx, rsi
    rdx = t133;

    // 0x142a7b866: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5958;

    // 0x142a7b86b: mov rsi, rdi
    rsi = v5917;

    // 0x142a7b86e: sub rsi, rcx
    rsi = v5970;

    // 0x142a7b871: sub rsi, rdx
    rsi = t134;

    // 0x142a7b874: imul rsi, qword ptr [rbp - 0x18]
    rsi = t135;

    // 0x142a7b879: mov rdi, rsi
    rdi = v5988;

    // 0x142a7b889: sub rsi, rax
    rsi = t136;

    // 0x142a7b88c: sub rsi, rcx
    rsi = v6003;

    // 0x142a7b88f: sub rsi, rdx
    rsi = t137;

    // 0x142a7b892: sub rsi, rdi
    rsi = t138;

    // 0x142a7b89f: add r8, rsi
    r8 = t139;

    // 0x142a7b8a2: add rcx, rax
    rcx = v5901;

    // 0x142a7b8a5: add rcx, rdx
    rcx = t140;

    // 0x142a7b8a8: add rcx, rdi
    rcx = t141;

    // 0x142a7b8b5: add rdi, rcx
    rdi = t142;

    // 0x142a7b8b8: or r10, qword ptr [rbp - 0x28]
    r10 = v5573;

    // 0x142a7b8c0: imul r8, r10
    r8 = v6037;

    // 0x142a7b8c4: add rdi, r8
    rdi = t143;

    // 0x142a7b8c7: mov r10, r11
    r10 = v5689;

    // 0x142a7b8ca: mov rsi, r11
    rsi = v5689;

    // 0x142a7b8db: mov rax, rsi
    rax = v6113;

    // 0x142a7b8e1: mov rcx, rax
    rcx = v6124;

    // 0x142a7b8f8: mov rax, r11
    rax = v5689;

    // 0x142a7b918: add rax, rcx
    rax = v6129;

    // 0x142a7b928: lea r8, [rax + rcx]
    r8 = v6202;

    // 0x142a7b92f: add rcx, rcx
    rcx = v6206;

    // 0x142a7b932: mov r14, r8
    r14 = v6204;

    // 0x142a7b935: sub r8, rcx
    r8 = v6204;

    // 0x142a7b93b: mov rcx, rax
    rcx = v6186;

    // 0x142a7b944: mov rdx, rax
    rdx = v6186;

    // 0x142a7b96c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4485;

    // 0x142a7b973: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4610;

    // 0x142a7b983: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2796;

    // 0x142a7b9af: mov r13, qword ptr [rbp - 0x78]
    r13 = v2794;

    // 0x142a7b9c4: imul r11, qword ptr [rbp - 0x30]
    r11 = t144;

    // 0x142a7b9d7: sub rsi, r11
    rsi = t145;

    // 0x142a7b9e4: add rdx, rsi
    rdx = t146;

    // 0x142a7b9f1: mov r14, r10
    r14 = v6109;

    // 0x142a7b9f8: add rdi, rdx
    rdi = v6440;

    // 0x142a7b9fb: imul rdi, r15
    rdi = v6456;

    // 0x142a7b9ff: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5518;

    // 0x142a7ba03: mov rsi, rbx
    rsi = v6468;

    // 0x142a7ba06: mov r9, qword ptr [rbp - 0x10]
    r9 = v4967;

    // 0x142a7ba0a: or rsi, r9
    rsi = t147;

    // 0x142a7ba0d: mov r8, qword ptr [rbp - 0x40]
    r8 = v3953;

    // 0x142a7ba11: or rsi, r8
    rsi = v6474;

    // 0x142a7ba14: sub rdx, rdi
    rdx = t148;

    // 0x142a7ba17: add r14, rdx
    r14 = v6490;

    // 0x142a7ba1a: imul r14, rsi
    r14 = t149;

    // 0x142a7ba1e: sub rdx, r14
    rdx = t150;

    // 0x142a7ba21: add rdx, rcx
    rdx = t151;

    // 0x142a7ba24: mov rax, qword ptr [rbp - 0xf0]
    rax = v3687;

    // 0x142a7ba2b: sub rcx, rax
    rcx = t152;

    // 0x142a7ba2e: mov r10, qword ptr [rbp - 0x50]
    r10 = v6079;

    // 0x142a7ba32: imul rcx, r10
    rcx = v6528;

    // 0x142a7ba36: add rcx, rax
    rcx = t153;

    // 0x142a7ba3e: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3267;

    // 0x142a7ba45: or rsi, qword ptr [rbp - 0x148]
    rsi = t154;

    // 0x142a7ba4c: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3296;

    // 0x142a7ba53: or rcx, rsi
    rcx = t155;

    // 0x142a7ba56: or rcx, r15
    rcx = t156;

    // 0x142a7ba59: or rcx, r9
    rcx = t157;

    // 0x142a7ba5c: or rcx, r10
    rcx = t158;

    // 0x142a7ba5f: mov r15, r10
    r15 = v6536;

    // 0x142a7ba62: mov rsi, rcx
    rsi = v6593;

    // 0x142a7ba65: mov r10, rbx
    r10 = v6468;

    // 0x142a7ba68: mov rcx, rbx
    rcx = v6468;

    // 0x142a7ba6b: or rcx, r8
    rcx = v6606;

    // 0x142a7ba6e: or rcx, rsi
    rcx = t159;

    // 0x142a7ba7b: imul rsi, rcx
    rsi = t160;

    // 0x142a7ba89: add rcx, rsi
    rcx = t161;

    // 0x142a7ba8c: imul rcx, qword ptr [rbp - 0x70]
    rcx = t162;

    // 0x142a7ba96: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4556;

    // 0x142a7baa6: or r8, qword ptr [rbp - 0xd0]
    r8 = v4325;

    // 0x142a7babe: mov rax, qword ptr [rbp - 0x108]
    rax = v3700;

    // 0x142a7bac5: mov r9, rax
    r9 = v6694;

    // 0x142a7bac8: and r9, rcx
    r9 = t163;

    // 0x142a7bacf: or r9, rsi
    r9 = t164;

    // 0x142a7bad2: sub rax, r9
    rax = t165;

    // 0x142a7bad5: or r8, r10
    r8 = v6604;

    // 0x142a7bad8: or r8, r15
    r8 = t166;

    // 0x142a7badb: imul r8, rax
    r8 = t167;

    // 0x142a7badf: add r8, r9
    r8 = t168;

    // 0x142a7baf8: add r11, r8
    r11 = t169;

    // 0x142a7bafb: add r11, rdi
    r11 = t170;

    // 0x142a7bafe: add r11, r14
    r11 = t171;

    // 0x142a7bb0b: add rdi, r11
    rdi = t172;

    // 0x142a7bb0e: imul rdx, r15
    rdx = v6518;

    // 0x142a7bb12: add rdi, rdx
    rdi = t173;

    // 0x142a7bb15: mov r9, qword ptr [rbp - 0x128]
    r9 = v3739;

    // 0x142a7bb2d: mov r8, qword ptr [rbp - 0x130]
    r8 = v3726;

    // 0x142a7bb4f: mov rax, qword ptr [rbp - 0xe0]
    rax = v3834;

    // 0x142a7bb59: mov r9, rbx
    r9 = v6653;

    // 0x142a7bb66: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4396;

    // 0x142a7bb73: mov r11, r9
    r11 = v6898;

    // 0x142a7bb76: mov eax, dword ptr [rbp - 0x5c]
    rax = t174;

    // 0x142a7bb79: and al, byte ptr [rbp - 1]
    rax = t175;

    // 0x142a7bb7c: and al, dil
    rax = t176;

    // 0x142a7bb7f: movzx eax, al
    rax = t177;

    // 0x142a7bb82: mov r9d, dword ptr [rbp - 0x48]
    r9 = t178;

    // 0x142a7bb86: and r9d, eax
    r9 = t179;

    // 0x142a7bb89: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3326;

    // 0x142a7bb8d: or r11d, edi
    r11 = t180;

    // 0x142a7bb90: or r9d, r11d
    r9 = t181;

    // 0x142a7bb93: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5789;

    // 0x142a7bb9c: mov r11, qword ptr [rbp - 0x40]
    r11 = v3953;

    // 0x142a7bba3: or eax, r9d
    rax = t181;

    // 0x142a7bba6: imul r8, rax
    r8 = t182;

    // 0x142a7bbaa: mul rdx
    rax = t183;
    rdx = t184;

    // 0x142a7bbad: add rdx, r8
    rdx = t185;

    // 0x142a7bbb0: add rax, qword ptr [rbp - 0x98]
    rax = t186;

    // 0x142a7bbb7: adc rdx, qword ptr [rbp - 0x88]
    rdx = t187;

    // 0x142a7bbce: mov rax, qword ptr [rbp - 0x110]
    rax = v3752;

    // 0x142a7bbd5: and rax, rcx
    rax = t188;

    // 0x142a7bbd8: add rax, rsi
    rax = t189;

    // 0x142a7bbdb: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4220;

    // 0x142a7bbe2: add rax, rdx
    rax = t190;

    // 0x142a7bbe5: add rdx, qword ptr [rbp - 0x118]
    rdx = t191;

    // 0x142a7bbec: mov r8, qword ptr [rbp - 0x120]
    r8 = v3992;

    // 0x142a7bbf3: sub rax, r8
    rax = t192;

    // 0x142a7bbf6: mov r9, qword ptr [rbp - 0x10]
    r9 = v4967;

    // 0x142a7bbfa: imul rax, r9
    rax = v7069;

    // 0x142a7bbfe: sub rdx, rax
    rdx = t193;

    // 0x142a7bc01: imul rdx, r10
    rdx = t194;

    // 0x142a7bc05: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4239;

    // 0x142a7bc0c: sub rcx, r8
    rcx = t195;

    // 0x142a7bc0f: sub rcx, rax
    rcx = t196;

    // 0x142a7bc12: sub rcx, rdx
    rcx = t197;

    // 0x142a7bc15: mov rsi, rdx
    rsi = v7091;

    // 0x142a7bc18: imul rcx, r15
    rcx = v7113;

    // 0x142a7bc1c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4047;

    // 0x142a7bc23: add rdx, r8
    rdx = t198;

    // 0x142a7bc26: add rdx, rax
    rdx = t199;

    // 0x142a7bc29: add rdx, rsi
    rdx = t200;

    // 0x142a7bc36: add rax, rdx
    rax = t201;

    // 0x142a7bc39: add rax, rcx
    rax = t202;

    // 0x142a7bc4e: add rax, qword ptr [rbp - 0xd8]
    rax = t203;

    // 0x142a7bc55: imul rax, rdi
    rax = t204;

    // 0x142a7bc59: mov rsi, rdi
    rsi = v6939;

    // 0x142a7bc66: sub rcx, rax
    rcx = t205;

    // 0x142a7bc69: add rax, qword ptr [rbp - 0x90]
    rax = t206;

    // 0x142a7bc7a: add rdx, rax
    rdx = t207;

    // 0x142a7bc7d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3546;

    // 0x142a7bc81: imul rcx, rdi
    rcx = v7200;

    // 0x142a7bc85: add rdx, rcx
    rdx = t208;

    // 0x142a7bc9a: imul rax, rsi
    rax = t209;

    // 0x142a7bca8: imul rdx, rsi
    rdx = t210;

    // 0x142a7bcb6: add rcx, rdx
    rcx = t211;

    // 0x142a7bcb9: imul rcx, rdi
    rcx = v7265;

    // 0x142a7bcbd: sub rdx, rcx
    rdx = t212;

    // 0x142a7bcca: add rsi, rdx
    rsi = t213;

    // 0x142a7bcd1: sub rdx, rsi
    rdx = v7277;

    // 0x142a7bcde: add rdi, rdx
    rdi = t214;

    // 0x142a7bce1: imul rdi, r9
    rdi = v7309;

    // 0x142a7bce5: sub rdx, rdi
    rdx = t215;

    // 0x142a7bcf2: add r8, rdx
    r8 = t216;

    // 0x142a7bcf5: imul r8, r10
    r8 = t217;

    // 0x142a7bcf9: sub rdx, r8
    rdx = t218;

    // 0x142a7bd06: add r9, rdx
    r9 = t219;

    // 0x142a7bd09: imul r9, qword ptr [rbp - 0x28]
    r9 = v7353;

    // 0x142a7bd0e: sub rdx, r9
    rdx = t220;

    // 0x142a7bd1b: add r11, rdx
    r11 = t221;

    // 0x142a7bd22: add rax, qword ptr [rbp - 0x80]
    rax = t222;

    // 0x142a7bd26: add rax, rcx
    rax = t223;

    // 0x142a7bd29: add rax, rsi
    rax = v7395;

    // 0x142a7bd2c: add rax, rdi
    rax = t224;

    // 0x142a7bd2f: add rax, r8
    rax = t225;

    // 0x142a7bd32: add rax, r9
    rax = t226;

    // 0x142a7bd35: add rax, r11
    rax = v7427;

    // 0x142a7bd42: add rcx, rax
    rcx = t227;

    // 0x142a7bd45: add rcx, qword ptr [rbp - 0xa8]
    rcx = t228;

    // 0x142a7bd53: pop rbp
    rbp = v2057;

    // 0x14046bd05: mov rsp, r12
    rsp = v6340;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6101;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6542;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6638;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6740;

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
    rax = v6803;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t229;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7163;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v7544;

    // 0x14001603c: mov rax, rcx
    rax = v7487;

    // 0x140016053: mov r10, rcx
    r10 = v7487;

    // 0x140016056: imul r10, r9
    r10 = t230;

    // 0x14001605a: mov rbx, r10
    rbx = v7632;

    // 0x14001605d: shr rbx, 0x20
    rbx = t231;

    // 0x140016061: mov rcx, r10
    rcx = v7632;

    // 0x140016064: shr rcx, 0x3c
    rcx = t232;

    // 0x140016068: shr rbx, cl
    rbx = t233;

    // 0x14001606b: xor rbx, r10
    rbx = t234;

    // 0x14001606e: imul rbx, r9
    rbx = t235;

    // 0x140016072: xor rbx, rax
    rbx = t236;

    // 0x14001608b: imul rcx, rbx
    rcx = t237;

    // 0x140016099: xor rdi, rax
    rdi = t238;

    // 0x14001609c: xor rdi, rcx
    rdi = t239;

    // 0x14001609f: imul rbx, rdx
    rbx = t240;

    // 0x1400160aa: sub rax, rbx
    rax = t241;

    // 0x1400160ad: mov rcx, rdi
    rcx = v7707;

    // 0x1400bd968: mov rsi, rcx
    rsi = v7728;

    // 0x1400bd975: mov rdx, rcx
    rdx = v7728;

    // 0x1400bd978: imul rdx, rax
    rdx = t242;

    // 0x1400bd97c: mov r15, rdx
    r15 = v7852;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t243;

    // 0x1400bd983: mov rcx, rdx
    rcx = v7852;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t244;

    // 0x1400bd98a: shr r15, cl
    r15 = t245;

    // 0x1400bd997: xor r15, rdx
    r15 = t246;

    // 0x1400bd99a: imul r15, rax
    r15 = t247;

    // 0x1400bd99e: xor r15, rsi
    r15 = t248;

    // 0x1400bd9a1: imul r14, r15
    r14 = t249;

    // 0x1400bd9ac: neg r14
    r14 = t250;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t251;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t251;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t252;

    // 0x1400bd9d4: imul rax, r15
    rax = t253;

    // 0x1400bd9df: neg rax
    rax = t254;

    // 0x1400bd9f0: imul rax, r15
    rax = t255;

    // 0x1400bd9fb: neg rax
    rax = t256;

    // 0x1400bda0c: imul rax, r15
    rax = t257;

    // 0x1400bda1a: xor r8, rsi
    r8 = t258;

    // 0x1400bda1d: xor r8, rax
    r8 = t259;

    // 0x1400bda3b: imul rax, r15
    rax = t260;

    // 0x1400bda46: sub r10, rax
    r10 = t261;

    // 0x14014ff78: mov rsi, r8
    rsi = v7992;

    // 0x14014ff7b: mov rax, rcx
    rax = v8008;

    // 0x14014ff88: mov r10, rsi
    r10 = v8099;

    // 0x14014ff8b: imul r10, r8
    r10 = t262;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8107;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t263;

    // 0x14014ff96: mov rcx, r10
    rcx = v8107;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t264;

    // 0x14014ff9d: shr rbx, cl
    rbx = t265;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7975;

    // 0x14014ffa3: xor rbx, r10
    rbx = t266;

    // 0x14014ffa6: imul rbx, r8
    rbx = t267;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t268;

    // 0x14014ffb1: or rax, r9
    rax = v8001;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t269;

    // 0x14014ffc9: neg rcx
    rcx = t270;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t271;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t272;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t273;

    // 0x14014fff8: imul rdx, rbx
    rdx = t274;

    // 0x140150003: sub r9, rdx
    r9 = t275;

    // 0x140150006: mov rdx, rax
    rdx = v8163;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feea0;

    // 0x140097d91: mov r9, rdx
    r9 = v8226;

    // 0x140097d94: mov rax, rcx
    rax = v8203;

    // 0x140097da1: mov r10, rcx
    r10 = v8203;

    // 0x140097da4: imul r10, rdx
    r10 = t276;

    // 0x140097da8: mov rsi, r10
    rsi = v8284;

    // 0x140097dab: shr rsi, 0x20
    rsi = t277;

    // 0x140097daf: mov rcx, r10
    rcx = v8284;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t278;

    // 0x140097db6: shr rsi, cl
    rsi = t279;

    // 0x140097db9: xor rsi, r10
    rsi = t280;

    // 0x140097dbc: imul rsi, rdx
    rsi = t281;

    // 0x140097dc0: xor rsi, rax
    rsi = t282;

    // 0x140097dcd: imul rax, rsi
    rax = t283;

    // 0x140097ddb: xor rcx, rax
    rcx = t284;

    // 0x140097de8: imul rax, rsi
    rax = t285;

    // 0x140097df6: xor r11, rax
    r11 = t286;

    // 0x140097e03: imul rax, rsi
    rax = t287;

    // 0x140097e11: xor rsi, rax
    rsi = t288;

    // 0x140097e14: mov r10, rcx
    r10 = v8339;

    // 0x140097e1c: mov rax, r10
    rax = v8376;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t289;
    *(uint8_t*)0x7fff001fee4e = t290;
    *(uint8_t*)0x7fff001fee4d = t291;
    *(uint8_t*)0x7fff001fee4c = t292;
    *(uint8_t*)0x7fff001fee4b = t293;
    *(uint8_t*)0x7fff001fee4a = t294;
    *(uint8_t*)0x7fff001fee49 = t295;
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
    *(uint8_t*)0x7fff001fee77 = t296;
    *(uint8_t*)0x7fff001fee76 = t297;
    *(uint8_t*)0x7fff001fee75 = t298;
    *(uint8_t*)0x7fff001fee74 = t299;
    *(uint8_t*)0x7fff001fee73 = t300;
    *(uint8_t*)0x7fff001fee72 = t301;
    *(uint8_t*)0x7fff001fee71 = t302;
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
    *(uint8_t*)0x7fff001fee97 = t303;
    *(uint8_t*)0x7fff001fee96 = t304;
    *(uint8_t*)0x7fff001fee95 = t305;
    *(uint8_t*)0x7fff001fee94 = t306;
    *(uint8_t*)0x7fff001fee93 = t307;
    *(uint8_t*)0x7fff001fee92 = t308;
    *(uint8_t*)0x7fff001fee91 = t309;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t310;
    *(uint8_t*)0x7fff001feece = t311;
    *(uint8_t*)0x7fff001feecd = t312;
    *(uint8_t*)0x7fff001feecc = t313;
    *(uint8_t*)0x7fff001feecb = t314;
    *(uint8_t*)0x7fff001feeca = t315;
    *(uint8_t*)0x7fff001feec9 = t316;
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
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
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
    *(uint8_t*)0x7fff001fee27 = t317;
    *(uint8_t*)0x7fff001fee26 = t318;
    *(uint8_t*)0x7fff001fee25 = t319;
    *(uint8_t*)0x7fff001fee24 = t320;
    *(uint8_t*)0x7fff001fee23 = t321;
    *(uint8_t*)0x7fff001fee22 = t322;
    *(uint8_t*)0x7fff001fee21 = t323;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t324;
    *(uint8_t*)0x7fff001fef2e = t325;
    *(uint8_t*)0x7fff001fef2d = t326;
    *(uint8_t*)0x7fff001fef2c = t327;
    *(uint8_t*)0x7fff001fef2b = t328;
    *(uint8_t*)0x7fff001fef2a = t329;
    *(uint8_t*)0x7fff001fef29 = t330;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t331;
    *(uint8_t*)0x7fff001fef3e = t332;
    *(uint8_t*)0x7fff001fef3d = t333;
    *(uint8_t*)0x7fff001fef3c = t334;
    *(uint8_t*)0x7fff001fef3b = t335;
    *(uint8_t*)0x7fff001fef3a = t336;
    *(uint8_t*)0x7fff001fef39 = t337;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t338;
    *(uint8_t*)0x7fff001fef46 = t339;
    *(uint8_t*)0x7fff001fef45 = t340;
    *(uint8_t*)0x7fff001fef44 = t341;
    *(uint8_t*)0x7fff001fef43 = t342;
    *(uint8_t*)0x7fff001fef42 = t343;
    *(uint8_t*)0x7fff001fef41 = t344;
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
    *(uint8_t*)0x7fff001fef67 = t345;
    *(uint8_t*)0x7fff001fef66 = t346;
    *(uint8_t*)0x7fff001fef65 = t347;
    *(uint8_t*)0x7fff001fef64 = t348;
    *(uint8_t*)0x7fff001fef63 = t349;
    *(uint8_t*)0x7fff001fef62 = t350;
    *(uint8_t*)0x7fff001fef61 = t351;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t352;
    *(uint8_t*)0x7fff001fef96 = t353;
    *(uint8_t*)0x7fff001fef95 = t354;
    *(uint8_t*)0x7fff001fef94 = t355;
    *(uint8_t*)0x7fff001fef93 = t356;
    *(uint8_t*)0x7fff001fef92 = t357;
    *(uint8_t*)0x7fff001fef91 = t358;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t359;
    *(uint8_t*)0x7fff001fef9e = t360;
    *(uint8_t*)0x7fff001fef9d = t361;
    *(uint8_t*)0x7fff001fef9c = t362;
    *(uint8_t*)0x7fff001fef9b = t363;
    *(uint8_t*)0x7fff001fef9a = t364;
    *(uint8_t*)0x7fff001fef99 = t365;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t366;
    *(uint8_t*)0x7fff001fefb6 = t367;
    *(uint8_t*)0x7fff001fefb5 = t368;
    *(uint8_t*)0x7fff001fefb4 = t369;
    *(uint8_t*)0x7fff001fefb3 = t370;
    *(uint8_t*)0x7fff001fefb2 = t371;
    *(uint8_t*)0x7fff001fefb1 = t372;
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

    // 0x14047968f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b4fa6c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b4fa7d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a7adf6: push rbp
    *(uint8_t*)0x7fff001fee37 = t345;
    *(uint8_t*)0x7fff001fee36 = t346;
    *(uint8_t*)0x7fff001fee35 = t347;
    *(uint8_t*)0x7fff001fee34 = t348;
    *(uint8_t*)0x7fff001fee33 = t349;
    *(uint8_t*)0x7fff001fee32 = t350;
    *(uint8_t*)0x7fff001fee31 = t351;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a7ae33: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7884d99bac3c7b94;

    // 0x142a7ae41: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x142a7ae48: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2841;

    // 0x142a7ae73: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xcb;
    *(uint8_t*)0x7fff001fece6 = 0x1c;
    *(uint8_t*)0x7fff001fece5 = 0xcb;
    *(uint8_t*)0x7fff001fece4 = 0x3;
    *(uint8_t*)0x7fff001fece3 = 0x8b;
    *(uint8_t*)0x7fff001fece2 = 0x1;
    *(uint8_t*)0x7fff001fece1 = 0x91;
    *(uint64_t*)0x7fff001fece0 = v2900;

    // 0x142a7ae89: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xbd;
    *(uint8_t*)0x7fff001fed9e = 0xc2;
    *(uint8_t*)0x7fff001fed9d = 0xad;
    *(uint8_t*)0x7fff001fed9c = 0x7b;
    *(uint8_t*)0x7fff001fed9b = 0x7b;
    *(uint8_t*)0x7fff001fed9a = 0x6b;
    *(uint8_t*)0x7fff001fed99 = 0x51;
    *(uint64_t*)0x7fff001fed98 = v2927;

    // 0x142a7ae94: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2946;

    // 0x142a7aef9: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t373;
    *(uint8_t*)0x7fff001fedc6 = t374;
    *(uint8_t*)0x7fff001fedc5 = t375;
    *(uint8_t*)0x7fff001fedc4 = t376;
    *(uint8_t*)0x7fff001fedc3 = t377;
    *(uint8_t*)0x7fff001fedc2 = t378;
    *(uint8_t*)0x7fff001fedc1 = t379;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x142a7af4f: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t380;
    *(uint8_t*)0x7fff001fee26 = t381;
    *(uint8_t*)0x7fff001fee25 = t382;
    *(uint8_t*)0x7fff001fee24 = t383;
    *(uint8_t*)0x7fff001fee23 = t384;
    *(uint8_t*)0x7fff001fee22 = t385;
    *(uint8_t*)0x7fff001fee21 = t386;
    *(uint64_t*)0x7fff001fee20 = v3012;

    // 0x142a7af6c: cmp rbx, rcx
    *(bytes<0>*)<sym> = t387;

    // 0x142a7af73: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3236;

    // 0x142a7af92: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3267;

    // 0x142a7afad: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3296;

    // 0x142a7afbc: and r10d, eax
    *(bytes<0>*)<sym> = t388;

    // 0x142a7afbf: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t389;
    *(uint8_t*)0x7fff001fee06 = t390;
    *(uint8_t*)0x7fff001fee05 = t391;
    *(uint8_t*)0x7fff001fee04 = t392;
    *(uint8_t*)0x7fff001fee03 = t393;
    *(uint8_t*)0x7fff001fee02 = t394;
    *(uint8_t*)0x7fff001fee01 = t395;
    *(uint64_t*)0x7fff001fee00 = v3326;

    // 0x142a7b040: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3350;

    // 0x142a7b07c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3546;

    // 0x142a7b0c5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf711c013b0c52249;

    // 0x142a7b0de: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x58;
    *(uint8_t*)0x7fff001feda6 = 0x4b;
    *(uint8_t*)0x7fff001feda5 = 0x88;
    *(uint8_t*)0x7fff001feda4 = 0xd3;
    *(uint8_t*)0x7fff001feda3 = 0xd;
    *(uint8_t*)0x7fff001feda2 = 0x97;
    *(uint8_t*)0x7fff001feda1 = 0xa0;
    *(uint64_t*)0x7fff001feda0 = v3661;

    // 0x142a7b0e9: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t396;
    *(uint8_t*)0x7fff001fede6 = t397;
    *(uint8_t*)0x7fff001fede5 = t398;
    *(uint8_t*)0x7fff001fede4 = t399;
    *(uint8_t*)0x7fff001fede3 = t400;
    *(uint8_t*)0x7fff001fede2 = t401;
    *(uint8_t*)0x7fff001fede1 = t402;
    *(uint64_t*)0x7fff001fede0 = v3674;

    // 0x142a7b0f1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t403;
    *(uint8_t*)0x7fff001fed46 = t404;
    *(uint8_t*)0x7fff001fed45 = t405;
    *(uint8_t*)0x7fff001fed44 = t406;
    *(uint8_t*)0x7fff001fed43 = t407;
    *(uint8_t*)0x7fff001fed42 = t408;
    *(uint8_t*)0x7fff001fed41 = t409;
    *(uint64_t*)0x7fff001fed40 = v3687;

    // 0x142a7b0ff: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t410;
    *(uint8_t*)0x7fff001fed2e = t411;
    *(uint8_t*)0x7fff001fed2d = t412;
    *(uint8_t*)0x7fff001fed2c = t413;
    *(uint8_t*)0x7fff001fed2b = t414;
    *(uint8_t*)0x7fff001fed2a = t415;
    *(uint8_t*)0x7fff001fed29 = t416;
    *(uint64_t*)0x7fff001fed28 = v3700;

    // 0x142a7b10d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3713;

    // 0x142a7b118: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3726;

    // 0x142a7b126: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3739;

    // 0x142a7b134: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t417;
    *(uint8_t*)0x7fff001fed26 = t418;
    *(uint8_t*)0x7fff001fed25 = t419;
    *(uint8_t*)0x7fff001fed24 = t420;
    *(uint8_t*)0x7fff001fed23 = t421;
    *(uint8_t*)0x7fff001fed22 = t422;
    *(uint8_t*)0x7fff001fed21 = t423;
    *(uint64_t*)0x7fff001fed20 = v3752;

    // 0x142a7b13b: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2796;

    // 0x142a7b1df: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3953;

    // 0x142a7b205: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t424;
    *(uint8_t*)0x7fff001fed16 = t425;
    *(uint8_t*)0x7fff001fed15 = t426;
    *(uint8_t*)0x7fff001fed14 = t427;
    *(uint8_t*)0x7fff001fed13 = t428;
    *(uint8_t*)0x7fff001fed12 = t429;
    *(uint8_t*)0x7fff001fed11 = t430;
    *(uint64_t*)0x7fff001fed10 = v3992;

    // 0x142a7b219: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t431;
    *(uint8_t*)0x7fff001fed1e = t432;
    *(uint8_t*)0x7fff001fed1d = t433;
    *(uint8_t*)0x7fff001fed1c = t434;
    *(uint8_t*)0x7fff001fed1b = t435;
    *(uint8_t*)0x7fff001fed1a = t436;
    *(uint8_t*)0x7fff001fed19 = t437;
    *(uint64_t*)0x7fff001fed18 = v4018;

    // 0x142a7b234: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t438;
    *(uint8_t*)0x7fff001fed36 = t439;
    *(uint8_t*)0x7fff001fed35 = t440;
    *(uint8_t*)0x7fff001fed34 = t441;
    *(uint8_t*)0x7fff001fed33 = t442;
    *(uint8_t*)0x7fff001fed32 = t443;
    *(uint8_t*)0x7fff001fed31 = t444;
    *(uint64_t*)0x7fff001fed30 = v4047;

    // 0x142a7b285: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4134;

    // 0x142a7b2aa: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4174;

    // 0x142a7b2ce: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t445;
    *(uint8_t*)0x7fff001fed4e = t446;
    *(uint8_t*)0x7fff001fed4d = t447;
    *(uint8_t*)0x7fff001fed4c = t448;
    *(uint8_t*)0x7fff001fed4b = t449;
    *(uint8_t*)0x7fff001fed4a = t450;
    *(uint8_t*)0x7fff001fed49 = t451;
    *(uint64_t*)0x7fff001fed48 = v4220;

    // 0x142a7b2d8: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t452;
    *(uint8_t*)0x7fff001fed3e = t453;
    *(uint8_t*)0x7fff001fed3d = t454;
    *(uint8_t*)0x7fff001fed3c = t455;
    *(uint8_t*)0x7fff001fed3b = t456;
    *(uint8_t*)0x7fff001fed3a = t457;
    *(uint8_t*)0x7fff001fed39 = t458;
    *(uint64_t*)0x7fff001fed38 = v4239;

    // 0x142a7b2df: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3834;

    // 0x142a7b2ea: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xbd;
    *(uint8_t*)0x7fff001fedee = 0xc2;
    *(uint8_t*)0x7fff001feded = 0xca;
    *(uint8_t*)0x7fff001fedec = 0x89;
    *(uint64_t*)0x7fff001fede8 = v4269;

    // 0x142a7b311: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x406687877f779639;

    // 0x142a7b317: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4325;

    // 0x142a7b32a: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x406687877f77963a;

    // 0x142a7b363: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x2fc0c711ba7247c4;

    // 0x142a7b396: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4415;

    // 0x142a7b39d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x75;
    *(uint8_t*)0x7fff001fed76 = 0xe0;
    *(uint8_t*)0x7fff001fed75 = 0xa6;
    *(uint8_t*)0x7fff001fed74 = 0x2;
    *(uint8_t*)0x7fff001fed73 = 0x85;
    *(uint8_t*)0x7fff001fed72 = 0xf;
    *(uint8_t*)0x7fff001fed71 = 0xe7;
    *(uint64_t*)0x7fff001fed70 = v4485;

    // 0x142a7b3fe: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x1;
    *(uint8_t*)0x7fff001fed81 = 0x60;
    *(uint64_t*)0x7fff001fed80 = v4610;

    // 0x142a7b439: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t459;
    *(uint8_t*)0x7fff001fed5e = t460;
    *(uint8_t*)0x7fff001fed5d = t461;
    *(uint8_t*)0x7fff001fed5c = t462;
    *(uint8_t*)0x7fff001fed5b = t463;
    *(uint8_t*)0x7fff001fed5a = t464;
    *(uint8_t*)0x7fff001fed59 = t465;
    *(uint64_t*)0x7fff001fed58 = v4682;

    // 0x142a7b507: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0xdb;
    *(uint8_t*)0x7fff001fedde = 0xb1;
    *(uint8_t*)0x7fff001feddd = 0xc8;
    *(uint8_t*)0x7fff001feddc = 0xbb;
    *(uint8_t*)0x7fff001feddb = 0xb8;
    *(uint8_t*)0x7fff001fedda = 0xb1;
    *(uint8_t*)0x7fff001fedd9 = 0xe8;
    *(uint64_t*)0x7fff001fedd8 = v4556;

    // 0x142a7b50d: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4396;

    // 0x142a7b527: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4967;

    // 0x142a7b53c: cmp rsi, rcx
    *(bytes<0>*)<sym> = t466;

    // 0x142a7b543: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = t467;
    *(uint8_t*)0x7fff001fee2f = t467;

    // 0x142a7b570: movups xmmword ptr [rcx + r9], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0xbdc2ad7b7b6b5144;

    // 0x142a7b58b: cmp rsi, rax
    *(bytes<0>*)<sym> = t468;

    // 0x142a7b591: mov r8d, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x142a7b594: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t469;

    // 0x142a7b5d1: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x41;
    *(uint8_t*)0x7fff001fecd6 = 0xbd;
    *(uint8_t*)0x7fff001fecd5 = 0xd1;
    *(uint8_t*)0x7fff001fecd4 = 0x76;
    *(uint8_t*)0x7fff001fecd3 = 0xc3;
    *(uint8_t*)0x7fff001fecd2 = 0xa1;
    *(uint8_t*)0x7fff001fecd1 = 0x59;
    *(uint64_t*)0x7fff001fecd0 = v5161;

    // 0x142a7b5dc: mov ebx, edi
    *(bytes<0>*)<sym> = t470;

    // 0x142a7b5f3: cmp rsi, rax
    *(bytes<0>*)<sym> = t471;

    // 0x142a7b5f9: mov edi, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x142a7b5fb: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t473;
    *(uint32_t*)0x7fff001fedd4 = t472;

    // 0x142a7b6ee: movzx eax, bl
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x142a7b6f1: and eax, edi
    *(bytes<0>*)<sym> = t476;

    // 0x142a7b6f3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t477;
    *(uint8_t*)0x7fff001fee1e = t478;
    *(uint8_t*)0x7fff001fee1d = t479;
    *(uint8_t*)0x7fff001fee1c = t480;
    *(uint8_t*)0x7fff001fee1b = t481;
    *(uint8_t*)0x7fff001fee1a = t482;
    *(uint8_t*)0x7fff001fee19 = t483;
    *(uint64_t*)0x7fff001fee18 = v5518;

    // 0x142a7b721: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5573;

    // 0x142a7b772: cmp r13, rax
    *(bytes<0>*)<sym> = 0x931aeded942d4cc7;

    // 0x142a7b7e6: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5789;

    // 0x142a7b7f3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t484;
    *(uint8_t*)0x7fff001fed8e = t485;
    *(uint8_t*)0x7fff001fed8d = t486;
    *(uint8_t*)0x7fff001fed8c = t487;
    *(uint8_t*)0x7fff001fed8b = t488;
    *(uint8_t*)0x7fff001fed8a = t489;
    *(uint8_t*)0x7fff001fed89 = t490;
    *(uint64_t*)0x7fff001fed88 = v5837;

    // 0x142a7b8bc: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6079;

    // 0x142a7b95b: cmp r8, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a7b97a: mov qword ptr [r9 + r11], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6312;

    // 0x142a7b980: cmp r14, rdx
    *(bytes<0>*)<sym> = v6263;

    // 0x142a7b98a: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t491;
    *(uint8_t*)0x7fff001fee46 = t492;
    *(uint8_t*)0x7fff001fee45 = t493;
    *(uint8_t*)0x7fff001fee44 = t494;
    *(uint8_t*)0x7fff001fee43 = t495;
    *(uint8_t*)0x7fff001fee42 = t496;
    *(uint8_t*)0x7fff001fee41 = t497;
    *(uint64_t*)0x7fff001fee40 = v5845;

    // 0x142a7b98e: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t498;
    *(uint8_t*)0x7fff001fee4e = t499;
    *(uint8_t*)0x7fff001fee4d = t500;
    *(uint8_t*)0x7fff001fee4c = t501;
    *(uint8_t*)0x7fff001fee4b = t502;
    *(uint8_t*)0x7fff001fee4a = t503;
    *(uint8_t*)0x7fff001fee49 = t504;
    *(uint64_t*)0x7fff001fee48 = v6101;

    // 0x142a7ba39: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t505;
    *(uint8_t*)0x7fff001fee76 = t506;
    *(uint8_t*)0x7fff001fee75 = t507;
    *(uint8_t*)0x7fff001fee74 = t508;
    *(uint8_t*)0x7fff001fee73 = t509;
    *(uint8_t*)0x7fff001fee72 = t510;
    *(uint8_t*)0x7fff001fee71 = t511;
    *(uint64_t*)0x7fff001fee70 = v6542;

    // 0x142a7ba91: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t512;
    *(uint8_t*)0x7fff001fee96 = t513;
    *(uint8_t*)0x7fff001fee95 = t514;
    *(uint8_t*)0x7fff001fee94 = t515;
    *(uint8_t*)0x7fff001fee93 = t516;
    *(uint8_t*)0x7fff001fee92 = t517;
    *(uint8_t*)0x7fff001fee91 = t518;
    *(uint64_t*)0x7fff001fee90 = v6638;

    // 0x142a7bae2: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t519;
    *(uint8_t*)0x7fff001feece = t520;
    *(uint8_t*)0x7fff001feecd = t521;
    *(uint8_t*)0x7fff001feecc = t522;
    *(uint8_t*)0x7fff001feecb = t523;
    *(uint8_t*)0x7fff001feeca = t524;
    *(uint8_t*)0x7fff001feec9 = t525;
    *(uint64_t*)0x7fff001feec8 = v6740;

    // 0x142a7bb47: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t526;
    *(uint8_t*)0x7fff001fef36 = t527;
    *(uint8_t*)0x7fff001fef35 = t528;
    *(uint8_t*)0x7fff001fef34 = t529;
    *(uint8_t*)0x7fff001fef33 = t530;
    *(uint8_t*)0x7fff001fef32 = t531;
    *(uint8_t*)0x7fff001fef31 = t532;
    *(uint64_t*)0x7fff001fef30 = v6803;

    // 0x142a7bb76: mov eax, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t472;

    // 0x142a7bb7f: movzx eax, al
    *(bytes<0>*)<sym> = t533;
    *(bytes<0>*)<sym> = t534;

    // 0x142a7bb82: mov r9d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t469;

    // 0x142a7bb86: and r9d, eax
    *(bytes<0>*)<sym> = t535;

    // 0x142a7bb8d: or r11d, edi
    *(bytes<0>*)<sym> = t536;

    // 0x142a7bb90: or r9d, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x142a7bbbe: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t538;
    *(uint8_t*)0x7fff001fefae = t539;
    *(uint8_t*)0x7fff001fefad = t540;
    *(uint8_t*)0x7fff001fefac = t541;
    *(uint8_t*)0x7fff001fefab = t542;
    *(uint8_t*)0x7fff001fefaa = t543;
    *(uint8_t*)0x7fff001fefa9 = t544;
    *(uint64_t*)0x7fff001fefa8 = v7002;

    // 0x142a7bbc6: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t545;
    *(uint8_t*)0x7fff001fefa6 = t546;
    *(uint8_t*)0x7fff001fefa5 = t547;
    *(uint8_t*)0x7fff001fefa4 = t548;
    *(uint8_t*)0x7fff001fefa3 = t549;
    *(uint8_t*)0x7fff001fefa2 = t550;
    *(uint8_t*)0x7fff001fefa1 = t551;
    *(uint64_t*)0x7fff001fefa0 = v6994;

    // 0x142a7bc3c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t552;
    *(uint8_t*)0x7fff001fefb6 = t553;
    *(uint8_t*)0x7fff001fefb5 = t554;
    *(uint8_t*)0x7fff001fefb4 = t555;
    *(uint8_t*)0x7fff001fefb3 = t556;
    *(uint8_t*)0x7fff001fefb2 = t557;
    *(uint8_t*)0x7fff001fefb1 = t558;
    *(uint64_t*)0x7fff001fefb0 = v7163;

    // 0x142a7bc88: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t559;
    *(uint8_t*)0x7fff001fefde = t560;
    *(uint8_t*)0x7fff001fefdd = t561;
    *(uint8_t*)0x7fff001fefdc = t562;
    *(uint8_t*)0x7fff001fefdb = t563;
    *(uint8_t*)0x7fff001fefda = t564;
    *(uint8_t*)0x7fff001fefd9 = t565;
    *(uint64_t*)0x7fff001fefd8 = v7232;

    // 0x14046bd08: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xbd;
    *(uint64_t*)0x7fff001fee38 = 0x14046bd0d;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t566;

    // 0x14046bd15: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x14046bd19;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t567;
    *(uint8_t*)0x7fff001feff6 = t568;
    *(uint8_t*)0x7fff001feff5 = t569;
    *(uint8_t*)0x7fff001feff4 = t570;
    *(uint8_t*)0x7fff001feff3 = t571;
    *(uint8_t*)0x7fff001feff2 = t572;
    *(uint8_t*)0x7fff001feff1 = t573;
    *(uint64_t*)0x7fff001feff0 = v7499;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t574;
    *(uint8_t*)0x7fff001fefee = t575;
    *(uint8_t*)0x7fff001fefed = t576;
    *(uint8_t*)0x7fff001fefec = t577;
    *(uint8_t*)0x7fff001fefeb = t578;
    *(uint8_t*)0x7fff001fefea = t579;
    *(uint8_t*)0x7fff001fefe9 = t580;
    *(uint64_t*)0x7fff001fefe8 = v7507;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t581;
    *(uint8_t*)0x7fff001fefe6 = t582;
    *(uint8_t*)0x7fff001fefe5 = t583;
    *(uint8_t*)0x7fff001fefe4 = t584;
    *(uint8_t*)0x7fff001fefe3 = t585;
    *(uint8_t*)0x7fff001fefe2 = t586;
    *(uint8_t*)0x7fff001fefe1 = t587;
    *(uint64_t*)0x7fff001fefe0 = v7539;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t588;
    *(uint8_t*)0x7fff001fefde = t589;
    *(uint8_t*)0x7fff001fefdd = t590;
    *(uint8_t*)0x7fff001fefdc = t591;
    *(uint8_t*)0x7fff001fefdb = t592;
    *(uint8_t*)0x7fff001fefda = t593;
    *(uint8_t*)0x7fff001fefd9 = t594;
    *(uint64_t*)0x7fff001fefd8 = v7537;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x600000000407 = t595;
    *(uint8_t*)0x600000000406 = t596;
    *(uint8_t*)0x600000000405 = t597;
    *(uint8_t*)0x600000000404 = t598;
    *(uint8_t*)0x600000000403 = t599;
    *(uint8_t*)0x600000000402 = t600;
    *(uint8_t*)0x600000000401 = t601;
    *(uint64_t*)0x600000000400 = v7493;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefa7 = t602;
    *(uint8_t*)0x7fff001fefa6 = t603;
    *(uint8_t*)0x7fff001fefa5 = t604;
    *(uint8_t*)0x7fff001fefa4 = t605;
    *(uint8_t*)0x7fff001fefa3 = t606;
    *(uint8_t*)0x7fff001fefa2 = t607;
    *(uint8_t*)0x7fff001fefa1 = t608;
    *(uint64_t*)0x7fff001fefa0 = v7523;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7690;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fef97 = t609;
    *(uint8_t*)0x7fff001fef96 = t610;
    *(uint8_t*)0x7fff001fef95 = t611;
    *(uint8_t*)0x7fff001fef94 = t612;
    *(uint8_t*)0x7fff001fef93 = t613;
    *(uint8_t*)0x7fff001fef92 = t614;
    *(uint8_t*)0x7fff001fef91 = t615;
    *(uint64_t*)0x7fff001fef90 = v7521;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x60;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x4;
    *(uint64_t*)0x7fff001fef88 = v7497;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef87 = t616;
    *(uint8_t*)0x7fff001fef86 = t617;
    *(uint8_t*)0x7fff001fef85 = t618;
    *(uint8_t*)0x7fff001fef84 = t619;
    *(uint8_t*)0x7fff001fef83 = t620;
    *(uint8_t*)0x7fff001fef82 = t621;
    *(uint8_t*)0x7fff001fef81 = t622;
    *(uint64_t*)0x7fff001fef80 = v7622;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef7f = t623;
    *(uint8_t*)0x7fff001fef7e = t624;
    *(uint8_t*)0x7fff001fef7d = t625;
    *(uint8_t*)0x7fff001fef7c = t626;
    *(uint8_t*)0x7fff001fef7b = t627;
    *(uint8_t*)0x7fff001fef7a = t628;
    *(uint8_t*)0x7fff001fef79 = t629;
    *(uint64_t*)0x7fff001fef78 = v7707;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef77 = t630;
    *(uint8_t*)0x7fff001fef76 = t631;
    *(uint8_t*)0x7fff001fef75 = t632;
    *(uint8_t*)0x7fff001fef74 = t633;
    *(uint8_t*)0x7fff001fef73 = t634;
    *(uint8_t*)0x7fff001fef72 = t635;
    *(uint8_t*)0x7fff001fef71 = t636;
    *(uint64_t*)0x7fff001fef70 = v7529;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef6f = t637;
    *(uint8_t*)0x7fff001fef6e = t638;
    *(uint8_t*)0x7fff001fef6d = t639;
    *(uint8_t*)0x7fff001fef6c = t640;
    *(uint8_t*)0x7fff001fef6b = t641;
    *(uint8_t*)0x7fff001fef6a = t642;
    *(uint8_t*)0x7fff001fef69 = t643;
    *(uint64_t*)0x7fff001fef68 = v7714;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t644;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t645;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t646;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0xb;
    *(uint8_t*)0x7fff001fef09 = 0xda;
    *(uint64_t*)0x7fff001fef08 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef07 = t647;
    *(uint8_t*)0x7fff001fef06 = t648;
    *(uint8_t*)0x7fff001fef05 = t649;
    *(uint8_t*)0x7fff001fef04 = t650;
    *(uint8_t*)0x7fff001fef03 = t651;
    *(uint8_t*)0x7fff001fef02 = t652;
    *(uint8_t*)0x7fff001fef01 = t653;
    *(uint64_t*)0x7fff001fef00 = v7907;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feeff = t654;
    *(uint8_t*)0x7fff001feefe = t655;
    *(uint8_t*)0x7fff001feefd = t656;
    *(uint8_t*)0x7fff001feefc = t657;
    *(uint8_t*)0x7fff001feefb = t658;
    *(uint8_t*)0x7fff001feefa = t659;
    *(uint8_t*)0x7fff001feef9 = t660;
    *(uint64_t*)0x7fff001feef8 = v7846;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feef7 = t623;
    *(uint8_t*)0x7fff001feef6 = t624;
    *(uint8_t*)0x7fff001feef5 = t625;
    *(uint8_t*)0x7fff001feef4 = t626;
    *(uint8_t*)0x7fff001feef3 = t627;
    *(uint8_t*)0x7fff001feef2 = t628;
    *(uint8_t*)0x7fff001feef1 = t629;
    *(uint64_t*)0x7fff001feef0 = v7707;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeef = t661;
    *(uint8_t*)0x7fff001feeee = t662;
    *(uint8_t*)0x7fff001feeed = t663;
    *(uint8_t*)0x7fff001feeec = t664;
    *(uint8_t*)0x7fff001feeeb = t665;
    *(uint8_t*)0x7fff001feeea = t666;
    *(uint8_t*)0x7fff001feee9 = t667;
    *(uint64_t*)0x7fff001feee8 = v7918;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x15;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feeb7 = t668;
    *(uint8_t*)0x7fff001feeb6 = t669;
    *(uint8_t*)0x7fff001feeb5 = t670;
    *(uint8_t*)0x7fff001feeb4 = t671;
    *(uint8_t*)0x7fff001feeb3 = t672;
    *(uint8_t*)0x7fff001feeb2 = t673;
    *(uint8_t*)0x7fff001feeb1 = t674;
    *(uint64_t*)0x7fff001feeb0 = v8099;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8136;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feea7 = t675;
    *(uint8_t*)0x7fff001feea6 = t676;
    *(uint8_t*)0x7fff001feea5 = t677;
    *(uint8_t*)0x7fff001feea4 = t678;
    *(uint8_t*)0x7fff001feea3 = t679;
    *(uint8_t*)0x7fff001feea2 = t680;
    *(uint8_t*)0x7fff001feea1 = t681;
    *(uint64_t*)0x7fff001feea0 = v8149;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t682;
```

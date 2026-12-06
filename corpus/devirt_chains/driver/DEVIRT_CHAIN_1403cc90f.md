# Devirtualized pseudocode — chain driver_1403cc90f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cc90f` |
| seed | `0x3870fe51aa0b37bb` |
| insns_emulated | `4000` |
| expected_insns | `1251` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb884b3eae5369f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1168 |
| raw mem_writes | 6778 |
| stmts after lifting | 7946 |
| constant-only writes before fold | 6946 |
| constant-only writes after fold  | 6946 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 6220 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xeb884b3eae5354f6
   rcx = 0x0
   rdx = 0xc0000001
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb884b3eae5369f6
```

## CSE common sub-expressions

```
    t1 = (v4589 ^ v4585)
    t2 = (v4591 * v4585)
    t3 = (v4602 >> 0x3c)
    t4 = (v4611 >> 0x20)
    t5 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
    t6 = (v4629 ^ v4627)
    t7 = (v4631 * v4627)
    t8 = (v4642 >> 0x3c)
    t9 = (v4651 >> 0x20)
   t10 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
   t11 = (v4620 ^ v4598)
   t12 = (v4667 * v4585)
   t13 = (v4660 ^ v4638)
   t14 = (v4678 * v4627)
   t15 = (v4685 ^ v4674)
   t16 = (v4696 + v4689)
   t17 = (v4708 ^ v4706)
   t18 = (v4710 * v4706)
   t19 = (v4721 >> 0x3c)
   t20 = (v4730 >> 0x20)
   t21 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t22 = (v4739 ^ v4717)
   t23 = (v4746 * v4706)
   t24 = (v4753 ^ v4674)
   t25 = (v4764 ^ v4757)
   t26 = (v4775 ^ v4773)
   t27 = (v4777 * v4773)
   t28 = (v4788 >> 0x3c)
   t29 = (v4797 >> 0x20)
   t30 = (v4799 >> (zext<64>(extract<7:0>(v4790)) & 0x3f))
   t31 = (v4806 ^ v4784)
   t32 = (v4813 * v4773)
   t33 = (v4820 ^ v4674)
   t34 = (v4831 ^ v4824)
   t35 = (v4833 | v4766)
   t36 = concat(0x0, ((v4952 == 1) ? 0x1 : 0x0))
   t37 = (v4587 ^ v4956)
   t38 = (v4958 * v4956)
   t39 = (v4969 >> 0x3c)
   t40 = (v4978 >> 0x20)
   t41 = (v4980 >> (zext<64>(extract<7:0>(v4971)) & 0x3f))
   t42 = (v4987 ^ v4965)
   t43 = (v4994 * v4956)
   t44 = (v5001 ^ v4674)
   t45 = concat(0x0, ((v5020 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5077)
   t47 = (v4698 * v5078)
   t48 = (v5122 - v5096)
   t49 = (v5202 - v5144)
   t50 = (v5669 ^ v5665)
   t51 = (v5671 * v5665)
   t52 = (v5682 >> 0x3c)
   t53 = (v5691 >> 0x20)
   t54 = (v5693 >> (zext<64>(extract<7:0>(v5684)) & 0x3f))
   t55 = (v5700 ^ v5678)
   t56 = (v5716 ^ v5714)
   t57 = (v5720 * v5714)
   t58 = (v5731 >> 0x3c)
   t59 = (v5740 >> 0x20)
   t60 = (v5742 >> (zext<64>(extract<7:0>(v5733)) & 0x3f))
   t61 = (v5707 * v5665)
   t62 = (v5749 ^ v5727)
   t63 = (v5760 * v5714)
   t64 = (v5767 ^ v5756)
   t65 = concat(0x0, ((v5826 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5830)
   t67 = (v5844 ^ v5840)
   t68 = (v5846 * v5840)
   t69 = (v5857 >> 0x3c)
   t70 = (v5866 >> 0x20)
   t71 = (v5868 >> (zext<64>(extract<7:0>(v5859)) & 0x3f))
   t72 = (v5875 ^ v5853)
   t73 = (v5882 * v5840)
   t74 = (v5889 ^ v5756)
   t75 = concat(0x0, ((v5915 == 1) ? 0x1 : 0x0))
   t76 = (v5934 ^ v5932)
   t77 = (v5936 * v5932)
   t78 = (v5947 >> 0x3c)
   t79 = (v5956 >> 0x20)
   t80 = (v5958 >> (zext<64>(extract<7:0>(v5949)) & 0x3f))
   t81 = (v5965 ^ v5943)
   t82 = (v5972 * v5932)
   t83 = concat(extract<63:8>(v5983), (((v5826 == 1) ? 0x1 : 0x0) & ((v5915 == 1) ? 0x1 : 0x0)))
   t84 = (v5979 ^ v5756)
   t85 = concat(0x0, ((v6023 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v6027)
   t87 = (v5842 ^ v6037)
   t88 = (v6039 * v6037)
   t89 = (v6050 >> 0x3c)
   t90 = (v6059 >> 0x20)
   t91 = (v6061 >> (zext<64>(extract<7:0>(v6052)) & 0x3f))
   t92 = (v6068 ^ v6046)
   t93 = (v6075 * v6037)
   t94 = (v6082 ^ v5756)
   t95 = (v6086 - v6093)
   t96 = (v6164 + v6114)
   t97 = (v6296 - v6288)
   t98 = (v6643 - v6650)
   t99 = (v6724 + v6678)
  t100 = (v6763 - v6650)
  t101 = (v6829 + v6821)
  t102 = (v6288 + v3266)
  t103 = (v6863 + v6855)
  t104 = (v6920 * v6922)
  t105 = (v6924 - v6928)
  t106 = -(v6944)
  t107 = (v6922 - v6944)
  t108 = zext<?>(v7131)
  t109 = zext<?>(v7143)
  t110 = concat(extract<63:8>(v7060), 0x42)
  t111 = -(v7370)
  t112 = (v7516 - v7514)
  t113 = (v7540 + v7514)
  t114 = (v7546 - v7553)
  t115 = (v7569 + v7561)
  t116 = (v7699 - v7553)
  t117 = (v7723 + v7715)
  t118 = zext<?>(v7778)
  t119 = concat(extract<63:8>(v7779), 0x43)
  t120 = (v7932 * v7934)
  t121 = (v7946 * v7944)
  t122 = (v7948 + v7936)
  t123 = (v7962 * v3424)
  t124 = (v7991 * v7934)
  t125 = (v7997 & v7999)
  t126 = (v7981 & v7999)
  t127 = (v7964 >> 0x23)
  t128 = zext<?>(v8031)
  t129 = zext<?>(v8047)
  t130 = zext<?>(v8071)
  t131 = (v7940 * v8080)
  t132 = (v8072 << 0x23)
  t133 = (v8086 + v8094)
  t134 = (v7934 * v8109)
  t135 = (v8101 + v8082)
  t136 = (v8111 + v8082)
  t137 = -(v8257)
  t138 = -(v8275)
  t139 = (v7960 * v8289)
  t140 = (v8354 - v8361)
  t141 = (v8371 + v8363)
  t142 = (v8392 - v8361)
  t143 = (v8418 + v8410)
  t144 = (v8652 & 0xffffffffffffff00)
  t145 = (v8661 | v8654)
  t146 = (v8670 * v8663)
  t147 = (v8672 + v8680)
  t148 = (v8702 * v8650)
  t149 = (v8704 + v8680)
  t150 = (v8650 - v8730)
  t151 = (v8746 + v8676)
  t152 = (v8950 * v8952)
  t153 = (v8958 * v8952)
  t154 = (v8964 + v8960)
  t155 = (v8986 + v8978)
  t156 = (v9008 + v9000)
  t157 = (v9030 + v9022)
  t158 = (v9052 + v9044)
  t159 = (v9074 + v9066)
  t160 = (v8954 + v3357)
  t161 = (v9144 + v9136)
  t162 = (v9146 + v6901)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2403)
  t227 = extract<55:48>(v2403)
  t228 = extract<47:40>(v2403)
  t229 = extract<39:32>(v2403)
  t230 = extract<31:24>(v2403)
  t231 = extract<23:16>(v2403)
  t232 = extract<15:8>(v2403)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v3279)
  t248 = extract<55:48>(v3279)
  t249 = extract<47:40>(v3279)
  t250 = extract<39:32>(v3279)
  t251 = extract<31:24>(v3279)
  t252 = extract<23:16>(v3279)
  t253 = extract<15:8>(v3279)
  t254 = extract<63:56>(v3318)
  t255 = extract<55:48>(v3318)
  t256 = extract<47:40>(v3318)
  t257 = extract<39:32>(v3318)
  t258 = extract<31:24>(v3318)
  t259 = extract<23:16>(v3318)
  t260 = extract<15:8>(v3318)
  t261 = extract<63:56>(v3331)
  t262 = extract<55:48>(v3331)
  t263 = extract<47:40>(v3331)
  t264 = extract<39:32>(v3331)
  t265 = extract<31:24>(v3331)
  t266 = extract<23:16>(v3331)
  t267 = extract<15:8>(v3331)
  t268 = extract<63:56>(v3344)
  t269 = extract<55:48>(v3344)
  t270 = extract<47:40>(v3344)
  t271 = extract<39:32>(v3344)
  t272 = extract<31:24>(v3344)
  t273 = extract<23:16>(v3344)
  t274 = extract<15:8>(v3344)
  t275 = extract<63:56>(v3359)
  t276 = extract<55:48>(v3359)
  t277 = extract<47:40>(v3359)
  t278 = extract<39:32>(v3359)
  t279 = extract<31:24>(v3359)
  t280 = extract<23:16>(v3359)
  t281 = extract<15:8>(v3359)
  t282 = extract<63:56>(v3372)
  t283 = extract<55:48>(v3372)
  t284 = extract<47:40>(v3372)
  t285 = extract<39:32>(v3372)
  t286 = extract<31:24>(v3372)
  t287 = extract<23:16>(v3372)
  t288 = extract<15:8>(v3372)
  t289 = extract<63:56>(v3385)
  t290 = extract<55:48>(v3385)
  t291 = extract<47:40>(v3385)
  t292 = extract<39:32>(v3385)
  t293 = extract<31:24>(v3385)
  t294 = extract<23:16>(v3385)
  t295 = extract<15:8>(v3385)
  t296 = extract<63:56>(v3398)
  t297 = extract<55:48>(v3398)
  t298 = extract<47:40>(v3398)
  t299 = extract<39:32>(v3398)
  t300 = extract<31:24>(v3398)
  t301 = extract<23:16>(v3398)
  t302 = extract<15:8>(v3398)
  t303 = extract<63:56>(v3411)
  t304 = extract<55:48>(v3411)
  t305 = extract<47:40>(v3411)
  t306 = extract<39:32>(v3411)
  t307 = extract<31:24>(v3411)
  t308 = extract<23:16>(v3411)
  t309 = extract<15:8>(v3411)
  t310 = extract<63:56>(v3424)
  t311 = extract<55:48>(v3424)
  t312 = extract<47:40>(v3424)
  t313 = extract<39:32>(v3424)
  t314 = extract<31:24>(v3424)
  t315 = extract<23:16>(v3424)
  t316 = extract<15:8>(v3424)
  t317 = extract<63:56>(v3463)
  t318 = extract<55:48>(v3463)
  t319 = extract<47:40>(v3463)
  t320 = extract<39:32>(v3463)
  t321 = extract<31:24>(v3463)
  t322 = extract<23:16>(v3463)
  t323 = extract<15:8>(v3463)
  t324 = (v5005 - v5012)
  t325 = (extract<31:0>(v5075) & extract<31:0>(v4954))
  t326 = extract<63:56>(v5078)
  t327 = extract<55:48>(v5078)
  t328 = extract<47:40>(v5078)
  t329 = extract<39:32>(v5078)
  t330 = extract<31:24>(v5077)
  t331 = extract<23:16>(v5077)
  t332 = extract<15:8>(v5077)
  t333 = extract<63:56>(v5136)
  t334 = extract<55:48>(v5136)
  t335 = extract<47:40>(v5136)
  t336 = extract<39:32>(v5136)
  t337 = extract<31:24>(v5136)
  t338 = extract<23:16>(v5136)
  t339 = extract<15:8>(v5136)
  t340 = (v5804 - v5811)
  t341 = extract<31:0>(v5828)
  t342 = ((v5826 == 1) ? 0x1 : 0x0)
  t343 = (v5893 - v5900)
  t344 = (v6001 - v6008)
  t345 = extract<31:0>(v6025)
  t346 = ((v6023 == 1) ? 0x1 : 0x0)
  t347 = extract<63:56>(v6901)
  t348 = extract<55:48>(v6901)
  t349 = extract<47:40>(v6901)
  t350 = extract<39:32>(v6901)
  t351 = extract<31:24>(v6901)
  t352 = extract<23:16>(v6901)
  t353 = extract<15:8>(v6901)
  t354 = extract<63:56>(v7112)
  t355 = extract<55:48>(v7112)
  t356 = extract<47:40>(v7112)
  t357 = extract<39:32>(v7112)
  t358 = extract<31:24>(v7112)
  t359 = extract<23:16>(v7112)
  t360 = extract<15:8>(v7112)
  t361 = (extract<31:0>(v7141) & extract<31:0>(v6025))
  t362 = extract<31:0>(v7171)
  t363 = extract<63:56>(v7797)
  t364 = extract<55:48>(v7797)
  t365 = extract<47:40>(v7797)
  t366 = extract<39:32>(v7797)
  t367 = extract<31:24>(v7797)
  t368 = extract<23:16>(v7797)
  t369 = extract<15:8>(v7797)
  t370 = extract<63:56>(v7810)
  t371 = extract<55:48>(v7810)
  t372 = extract<47:40>(v7810)
  t373 = extract<39:32>(v7810)
  t374 = extract<31:24>(v7810)
  t375 = extract<23:16>(v7810)
  t376 = extract<15:8>(v7810)
  t377 = extract<63:56>(v7506)
  t378 = extract<55:48>(v7506)
  t379 = extract<47:40>(v7506)
  t380 = extract<39:32>(v7506)
  t381 = extract<31:24>(v7506)
  t382 = extract<23:16>(v7506)
  t383 = extract<15:8>(v7506)
  t384 = extract<63:56>(v7747)
  t385 = extract<55:48>(v7747)
  t386 = extract<47:40>(v7747)
  t387 = extract<39:32>(v7747)
  t388 = extract<31:24>(v7747)
  t389 = extract<23:16>(v7747)
  t390 = extract<15:8>(v7747)
  t391 = extract<63:56>(v7911)
  t392 = extract<55:48>(v7911)
  t393 = extract<47:40>(v7911)
  t394 = extract<39:32>(v7911)
  t395 = extract<31:24>(v7911)
  t396 = extract<23:16>(v7911)
  t397 = extract<15:8>(v7911)
  t398 = extract<31:0>(v8022)
  t399 = (v8008 - v8001)
  t400 = (extract<31:0>(v8022) + zext<?>(v8041))
  t401 = (v8047 - (v8031 + zext<?>(v8065)))
  t402 = extract<63:56>(v8159)
  t403 = extract<55:48>(v8159)
  t404 = extract<47:40>(v8159)
  t405 = extract<39:32>(v8159)
  t406 = extract<31:24>(v8159)
  t407 = extract<23:16>(v8159)
  t408 = extract<15:8>(v8159)
  t409 = extract<63:56>(v8331)
  t410 = extract<55:48>(v8331)
  t411 = extract<47:40>(v8331)
  t412 = extract<39:32>(v8331)
  t413 = extract<31:24>(v8331)
  t414 = extract<23:16>(v8331)
  t415 = extract<15:8>(v8331)
  t416 = extract<63:56>(v8432)
  t417 = extract<55:48>(v8432)
  t418 = extract<47:40>(v8432)
  t419 = extract<39:32>(v8432)
  t420 = extract<31:24>(v8432)
  t421 = extract<23:16>(v8432)
  t422 = extract<15:8>(v8432)
  t423 = extract<63:56>(v8451)
  t424 = extract<55:48>(v8451)
  t425 = extract<47:40>(v8451)
  t426 = extract<39:32>(v8451)
  t427 = extract<31:24>(v8451)
  t428 = extract<23:16>(v8451)
  t429 = extract<15:8>(v8451)
  t430 = extract<63:56>(v8486)
  t431 = extract<55:48>(v8486)
  t432 = extract<47:40>(v8486)
  t433 = extract<39:32>(v8486)
  t434 = extract<31:24>(v8486)
  t435 = extract<23:16>(v8486)
  t436 = extract<15:8>(v8486)
  t437 = extract<63:56>(v8505)
  t438 = extract<55:48>(v8505)
  t439 = extract<47:40>(v8505)
  t440 = extract<39:32>(v8505)
  t441 = extract<31:24>(v8505)
  t442 = extract<23:16>(v8505)
  t443 = extract<15:8>(v8505)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14221ec50: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140f726df: mov rbp, rsp
    rbp = v2770;

    // 0x140f726e9: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x140f726f1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140f72729: mov rsi, rdx
    rsi = v2836;

    // 0x140f72733: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140f72742: mov rax, rcx
    rax = v2853;

    // 0x140f72745: mov r11, rcx
    r11 = v2853;

    // 0x140f72766: add r8, rcx
    r8 = v2889;

    // 0x140f72776: mov rcx, rdx
    rcx = v2851;

    // 0x140f72779: mov r9, rdx
    r9 = v2851;

    // 0x140f72791: mov rax, rcx
    rax = v2940;

    // 0x140f72797: mov rdi, rax
    rdi = v2951;

    // 0x140f727aa: mov rax, rsi
    rax = v2918;

    // 0x140f727b2: add rax, rdi
    rax = v2956;

    // 0x140f727c1: mov r9, rax
    r9 = v2985;

    // 0x140f727c7: add r9, r9
    r9 = v3005;

    // 0x140f727ca: lea rsi, [rax + rcx]
    rsi = v3001;

    // 0x140f727ce: mov rdi, rsi
    rdi = v3020;

    // 0x140f727d1: sub rsi, r9
    rsi = v3020;

    // 0x140f727da: mov r9, rax
    r9 = v2985;

    // 0x140f7285a: mov rsi, rcx
    rsi = v3124;

    // 0x140f72867: mov rax, rcx
    rax = v3124;

    // 0x140f7287d: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x140f72888: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140f728a9: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140f728b5: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140f728c1: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x140f728d0: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x140f728d8: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140f728e7: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x140f728f6: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140f72905: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x140f72914: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140f72923: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140f7294d: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140f72981: mov rdi, r15
    rdi = v2792;

    // 0x140f72987: mov r12, r11
    r12 = v2857;

    // 0x140f7298d: mov r8, rdi
    r8 = v3523;

    // 0x140f729fa: mov rsi, r9
    rsi = v3681;

    // 0x140f729fd: xor rsi, rdx
    rsi = v3683;

    // 0x140f72a04: mov rcx, rsi
    rcx = v3694;

    // 0x140f72a0b: mov rdi, rsi
    rdi = v3694;

    // 0x140f72a22: mov r10, r9
    r10 = v3681;

    // 0x140f72a25: xor r10, rsi
    r10 = v3730;

    // 0x140f72a2c: mov rcx, r10
    rcx = v3741;

    // 0x140f72a33: mov r11, r10
    r11 = v3741;

    // 0x140f72a4f: mov rsi, r8
    rsi = v3785;

    // 0x140f72a5b: mov rdx, r11
    rdx = v3781;

    // 0x140f72a86: mov r10, r9
    r10 = v3681;

    // 0x140f72a90: xor r10, rdi
    r10 = v3842;

    // 0x140f72a97: mov rcx, r10
    rcx = v3864;

    // 0x140f72a9e: mov r11, r10
    r11 = v3864;

    // 0x140f72adf: xor r9, rdi
    r9 = v3950;

    // 0x140f72ae6: mov rcx, r9
    rcx = v3959;

    // 0x140f72aed: mov r11, r9
    r11 = v3959;

    // 0x140f72b25: imul rsi, rdi
    rsi = v3789;

    // 0x140f72b29: mov rdx, rdi
    rdx = v4040;

    // 0x140f72b50: mov rsi, rcx
    rsi = v4091;

    // 0x140f72b60: mov r9, r13
    r9 = v2794;

    // 0x140f72b63: mov rax, r8
    rax = v3785;

    // 0x140f72b69: mov rcx, rax
    rcx = v4114;

    // 0x140f72b7c: mov r13, qword ptr [rbp - 0x90]
    r13 = v2836;

    // 0x140f72b8b: mov rcx, rbx
    rcx = v3357;

    // 0x140f72b9b: sub r10, rsi
    r10 = v4180;

    // 0x140f72bab: imul r11, rdi
    r11 = v4134;

    // 0x140f72bc3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3523;

    // 0x140f72bfb: sub r10, rdi
    r10 = v4285;

    // 0x140f72c0b: imul r11, rdx
    r11 = v4277;

    // 0x140f72c24: mov rax, r9
    rax = v4110;

    // 0x140f72c4b: mov r10, r8
    r10 = v4378;

    // 0x140f72c69: sub rcx, r9
    rcx = v4430;

    // 0x140f72c79: imul r11, rdx
    r11 = v4407;

    // 0x140f72cb5: imul r10, rdx
    r10 = v4509;

    // 0x140f72ce7: mov r14, qword ptr [rbp - 0x78]
    r14 = v3424;

    // 0x140f72ceb: mov r10, r14
    r10 = v4587;

    // 0x140f72cee: xor r10, r8
    r10 = t1;

    // 0x140f72cf1: imul r10, r8
    r10 = t2;

    // 0x140f72cf5: mov rcx, r10
    rcx = v4598;

    // 0x140f72cf8: shr rcx, 0x3c
    rcx = t3;

    // 0x140f72cfc: mov rsi, r10
    rsi = v4598;

    // 0x140f72cff: shr rsi, 0x20
    rsi = t4;

    // 0x140f72d03: shr rsi, cl
    rsi = t5;

    // 0x140f72d10: mov r15, r14
    r15 = v4587;

    // 0x140f72d13: xor r15, r11
    r15 = t6;

    // 0x140f72d16: imul r15, r11
    r15 = t7;

    // 0x140f72d1a: mov rcx, r15
    rcx = v4638;

    // 0x140f72d1d: shr rcx, 0x3c
    rcx = t8;

    // 0x140f72d21: mov r13, r15
    r13 = v4638;

    // 0x140f72d24: shr r13, 0x20
    r13 = t9;

    // 0x140f72d28: shr r13, cl
    r13 = t10;

    // 0x140f72d2b: xor rsi, r10
    rsi = t11;

    // 0x140f72d2e: imul rsi, r8
    rsi = t12;

    // 0x140f72d32: xor r13, r15
    r13 = t13;

    // 0x140f72d35: imul r13, r11
    r13 = t14;

    // 0x140f72d39: xor r13, rsi
    r13 = t15;

    // 0x140f72d46: add r15, r13
    r15 = t16;

    // 0x140f72d53: mov r10, r14
    r10 = v4587;

    // 0x140f72d56: xor r10, r8
    r10 = t17;

    // 0x140f72d59: imul r10, r8
    r10 = t18;

    // 0x140f72d5d: mov rcx, r10
    rcx = v4717;

    // 0x140f72d60: shr rcx, 0x3c
    rcx = t19;

    // 0x140f72d64: mov r11, r10
    r11 = v4717;

    // 0x140f72d67: shr r11, 0x20
    r11 = t20;

    // 0x140f72d6b: shr r11, cl
    r11 = t21;

    // 0x140f72d6e: xor r11, r10
    r11 = t22;

    // 0x140f72d71: imul r11, r8
    r11 = t23;

    // 0x140f72d75: xor r11, rsi
    r11 = t24;

    // 0x140f72d82: xor r10, r11
    r10 = t25;

    // 0x140f72d8f: mov r11, r14
    r11 = v4587;

    // 0x140f72d92: xor r11, r8
    r11 = t26;

    // 0x140f72d95: imul r11, r8
    r11 = t27;

    // 0x140f72d99: mov rcx, r11
    rcx = v4784;

    // 0x140f72d9c: shr rcx, 0x3c
    rcx = t28;

    // 0x140f72da0: mov r13, r11
    r13 = v4784;

    // 0x140f72da3: shr r13, 0x20
    r13 = t29;

    // 0x140f72da7: shr r13, cl
    r13 = t30;

    // 0x140f72daa: xor r13, r11
    r13 = t31;

    // 0x140f72dad: imul r13, r8
    r13 = t32;

    // 0x140f72db1: xor r13, rsi
    r13 = t33;

    // 0x140f72dbe: xor rcx, r13
    rcx = t34;

    // 0x140f72dc1: mov rax, qword ptr [rbp - 0x38]
    rax = v3206;

    // 0x140f72dc5: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4053;

    // 0x140f72dd4: mov r9, qword ptr [rbp - 0x20]
    r9 = v4144;

    // 0x140f72dd8: add r9, rdx
    r9 = v4848;

    // 0x140f72ddb: mov r8, qword ptr [rbp - 0x60]
    r8 = v4210;

    // 0x140f72de3: add rdi, rdx
    rdi = v4848;

    // 0x140f72dea: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4330;

    // 0x140f72df6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4460;

    // 0x140f72e10: or rcx, r10
    rcx = t35;

    // 0x140f72e13: sete r12b
    r12 = t36;

    // 0x140f72e21: xor r14, r10
    r14 = t37;

    // 0x140f72e24: imul r14, r10
    r14 = t38;

    // 0x140f72e28: mov rcx, r14
    rcx = v4965;

    // 0x140f72e2b: shr rcx, 0x3c
    rcx = t39;

    // 0x140f72e2f: mov r13, r14
    r13 = v4965;

    // 0x140f72e32: shr r13, 0x20
    r13 = t40;

    // 0x140f72e36: shr r13, cl
    r13 = t41;

    // 0x140f72e39: xor r13, r14
    r13 = t42;

    // 0x140f72e3c: imul r13, r10
    r13 = t43;

    // 0x140f72e40: xor r13, rsi
    r13 = t44;

    // 0x140f72e57: mov rax, qword ptr [rbp - 0x40]
    rax = v3606;

    // 0x140f72e66: mov rax, qword ptr [rbp - 0x30]
    rax = v3621;

    // 0x140f72e84: mov rax, qword ptr [rbp - 0x20]
    rax = v4866;

    // 0x140f72e91: sete al
    rax = t45;

    // 0x140f72e94: and eax, r12d
    rax = t46;

    // 0x140f72e9e: imul r15, rax
    r15 = t47;

    // 0x140f72ea2: mov rax, qword ptr [rbp - 0x68]
    rax = v4351;

    // 0x140f72ea6: mov r12, qword ptr [rbp - 0x90]
    r12 = v2836;

    // 0x140f72ebe: sub rcx, r15
    rcx = t48;

    // 0x140f72ec5: add rcx, r15
    rcx = v5096;

    // 0x140f72ec8: mov r8, rcx
    r8 = v5136;

    // 0x140f72ecf: mov rax, r9
    rax = v5067;

    // 0x140f72ee2: mov rsi, rdi
    rsi = v5071;

    // 0x140f72ee8: mov rcx, rdi
    rcx = v5071;

    // 0x140f72eeb: sub rcx, r9
    rcx = v5185;

    // 0x140f72efb: sub rdx, r8
    rdx = t49;

    // 0x140f72efe: mov r13, rdx
    r13 = v5204;

    // 0x140f72f01: mov rdx, rdi
    rdx = v5071;

    // 0x140f72f04: mov r8, rdi
    r8 = v5071;

    // 0x140f72f12: mov rdi, r9
    rdi = v5067;

    // 0x140f72f2c: mov rax, r8
    rax = v5216;

    // 0x140f72f33: mov rdi, r9
    rdi = v5067;

    // 0x140f72f55: or rdx, rcx
    rdx = v5195;

    // 0x140f72f62: mov r10, rdx
    r10 = v5369;

    // 0x140f72f65: xor r10, r9
    r10 = v5376;

    // 0x140f72f6c: mov rcx, r10
    rcx = v5387;

    // 0x140f72f73: mov rdi, r10
    rdi = v5387;

    // 0x140f72f87: mov r14, rdx
    r14 = v5369;

    // 0x140f72f8a: xor r14, r11
    r14 = v5416;

    // 0x140f72f91: mov rcx, r14
    rcx = v5427;

    // 0x140f72f98: mov r15, r14
    r15 = v5427;

    // 0x140f72fca: mov r11, rdx
    r11 = v5369;

    // 0x140f72fcd: xor r11, r10
    r11 = v5494;

    // 0x140f72fd4: mov rcx, r11
    rcx = v5505;

    // 0x140f72fdb: mov r14, r11
    r14 = v5505;

    // 0x140f72ffc: or r10, r9
    r10 = v5487;

    // 0x140f73009: xor rdx, r9
    rdx = v5568;

    // 0x140f73010: mov rcx, rdx
    rcx = v5577;

    // 0x140f73017: mov r11, rdx
    r11 = v5577;

    // 0x140f73038: or rcx, r10
    rcx = v5561;

    // 0x140f73054: mov r8, qword ptr [rbp - 0x78]
    r8 = v3424;

    // 0x140f73058: mov r9, r8
    r9 = v5667;

    // 0x140f7305b: xor r9, rsi
    r9 = t50;

    // 0x140f7305e: imul r9, rsi
    r9 = t51;

    // 0x140f73062: mov rcx, r9
    rcx = v5678;

    // 0x140f73065: shr rcx, 0x3c
    rcx = t52;

    // 0x140f73069: mov rdx, r9
    rdx = v5678;

    // 0x140f7306c: shr rdx, 0x20
    rdx = t53;

    // 0x140f73070: shr rdx, cl
    rdx = t54;

    // 0x140f73073: xor rdx, r9
    rdx = t55;

    // 0x140f73080: mov r10, r8
    r10 = v5667;

    // 0x140f73083: mov rbx, r8
    rbx = v5667;

    // 0x140f73086: xor r10, r9
    r10 = t56;

    // 0x140f73089: imul r10, r9
    r10 = t57;

    // 0x140f7308d: mov rcx, r10
    rcx = v5727;

    // 0x140f73090: shr rcx, 0x3c
    rcx = t58;

    // 0x140f73094: mov r11, r10
    r11 = v5727;

    // 0x140f73097: shr r11, 0x20
    r11 = t59;

    // 0x140f7309b: shr r11, cl
    r11 = t60;

    // 0x140f7309e: imul rdx, rsi
    rdx = t61;

    // 0x140f730a2: xor r11, r10
    r11 = t62;

    // 0x140f730a5: imul r11, r9
    r11 = t63;

    // 0x140f730af: mov r8, r12
    r8 = v5102;

    // 0x140f730bd: xor r11, rdx
    r11 = t64;

    // 0x140f730cf: sete cl
    rcx = t65;

    // 0x140f730d2: mov r10d, ecx
    r10 = t66;

    // 0x140f730e5: mov r9, rbx
    r9 = v5718;

    // 0x140f730e8: mov rsi, rbx
    rsi = v5718;

    // 0x140f730eb: xor rsi, rax
    rsi = t67;

    // 0x140f730ee: imul rsi, rax
    rsi = t68;

    // 0x140f730f2: mov rcx, rsi
    rcx = v5853;

    // 0x140f730f5: shr rcx, 0x3c
    rcx = t69;

    // 0x140f730f9: mov rdi, rsi
    rdi = v5853;

    // 0x140f730fc: shr rdi, 0x20
    rdi = t70;

    // 0x140f73100: shr rdi, cl
    rdi = t71;

    // 0x140f73103: xor rdi, rsi
    rdi = t72;

    // 0x140f73106: imul rdi, rax
    rdi = t73;

    // 0x140f7310a: xor rdi, rdx
    rdi = t74;

    // 0x140f7311c: sete cl
    rcx = t75;

    // 0x140f7311f: mov r11, rcx
    r11 = v5917;

    // 0x140f73133: mov rsi, rbx
    rsi = v5718;

    // 0x140f73136: xor rsi, rax
    rsi = t76;

    // 0x140f73139: imul rsi, rax
    rsi = t77;

    // 0x140f7313d: mov rcx, rsi
    rcx = v5943;

    // 0x140f73140: shr rcx, 0x3c
    rcx = t78;

    // 0x140f73144: mov rdi, rsi
    rdi = v5943;

    // 0x140f73147: shr rdi, 0x20
    rdi = t79;

    // 0x140f7314b: shr rdi, cl
    rdi = t80;

    // 0x140f7314e: xor rdi, rsi
    rdi = t81;

    // 0x140f73151: imul rdi, rax
    rdi = t82;

    // 0x140f73155: mov ecx, r10d
    rcx = t66;

    // 0x140f73158: and cl, r11b
    rcx = t83;

    // 0x140f73160: xor rdi, rdx
    rdi = t84;

    // 0x140f73172: sete sil
    rsi = t85;

    // 0x140f73176: mov ebx, esi
    rbx = t86;

    // 0x140f73188: xor r9, rdi
    r9 = t87;

    // 0x140f7318b: imul r9, rdi
    r9 = t88;

    // 0x140f7318f: mov rcx, r9
    rcx = v6046;

    // 0x140f73192: shr rcx, 0x3c
    rcx = t89;

    // 0x140f73196: mov rsi, r9
    rsi = v6046;

    // 0x140f73199: shr rsi, 0x20
    rsi = t90;

    // 0x140f7319d: shr rsi, cl
    rsi = t91;

    // 0x140f731a0: xor rsi, r9
    rsi = t92;

    // 0x140f731a3: imul rsi, rdi
    rsi = t93;

    // 0x140f731a7: xor rsi, rdx
    rsi = t94;

    // 0x140f731aa: mov r8, qword ptr [rbp - 0x18]
    r8 = v5136;

    // 0x140f731ae: sub rsi, r8
    rsi = t95;

    // 0x140f731b8: sub rsi, r13
    rsi = v6095;

    // 0x140f731c5: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3681;

    // 0x140f731cc: mov r9, rdi
    r9 = v6124;

    // 0x140f731cf: xor r9, rdx
    r9 = v6122;

    // 0x140f731d6: mov rcx, r9
    rcx = v6135;

    // 0x140f731dd: mov r14, r9
    r14 = v6135;

    // 0x140f731e4: shr r14, cl
    r14 = v6150;

    // 0x140f731f1: add r11, rsi
    r11 = t96;

    // 0x140f73205: mov rsi, rdi
    rsi = v6124;

    // 0x140f73208: xor rsi, rdx
    rsi = v6185;

    // 0x140f7320f: mov rcx, rsi
    rcx = v6196;

    // 0x140f73216: mov r10, rsi
    r10 = v6196;

    // 0x140f73234: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4351;

    // 0x140f73241: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3206;

    // 0x140f7324b: add rsi, r8
    rsi = v6093;

    // 0x140f73258: sub r9, rsi
    r9 = t97;

    // 0x140f7328e: mov r8, rdi
    r8 = v6124;

    // 0x140f73291: mov r10, rdi
    r10 = v6124;

    // 0x140f73294: xor r10, rax
    r10 = v6359;

    // 0x140f7329b: mov rcx, r10
    rcx = v6372;

    // 0x140f732a2: mov rbx, r10
    rbx = v6372;

    // 0x140f732db: mov r15, rdi
    r15 = v6124;

    // 0x140f732de: xor r15, rax
    r15 = v6448;

    // 0x140f732e5: mov rcx, r15
    rcx = v6459;

    // 0x140f732ec: mov rbx, r15
    rbx = v6459;

    // 0x140f732f6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4848;

    // 0x140f732fa: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4910;

    // 0x140f7333f: mov rdx, r8
    rdx = v6361;

    // 0x140f73342: xor rdx, rbx
    rdx = v6575;

    // 0x140f73349: mov rcx, rdx
    rcx = v6586;

    // 0x140f73350: mov rax, rdx
    rax = v6586;

    // 0x140f7335a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4566;

    // 0x140f7335e: mov r15, qword ptr [rbp - 0x100]
    r15 = v4925;

    // 0x140f7337a: mov r13, qword ptr [rbp - 0x18]
    r13 = v5136;

    // 0x140f7337e: sub rax, r13
    rax = t98;

    // 0x140f73381: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5800;

    // 0x140f73388: sub rax, r15
    rax = v6652;

    // 0x140f7338b: sub rax, r11
    rax = v6662;

    // 0x140f7338e: sub rax, r9
    rax = v6670;

    // 0x140f7339b: xor r8, rdx
    r8 = v6686;

    // 0x140f733a2: mov rcx, r8
    rcx = v6695;

    // 0x140f733a9: mov r14, r8
    r14 = v6695;

    // 0x140f733bd: add rcx, rax
    rcx = t99;

    // 0x140f733d5: mov rax, r14
    rax = v6745;

    // 0x140f733d8: sub rax, r13
    rax = t100;

    // 0x140f733db: sub rax, r15
    rax = v6765;

    // 0x140f733de: sub rax, r11
    rax = v6773;

    // 0x140f733f0: sub rax, r9
    rax = v6781;

    // 0x140f733f3: sub rax, rcx
    rax = v6813;

    // 0x140f73400: add rdx, rax
    rdx = t101;

    // 0x140f73403: add rsi, qword ptr [rbp - 0xd0]
    rsi = t102;

    // 0x140f7340a: add rsi, r9
    rsi = v6839;

    // 0x140f7340d: add rsi, rcx
    rsi = v6847;

    // 0x140f7341a: add rcx, rsi
    rcx = t103;

    // 0x140f7341d: mov rax, qword ptr [rbp - 0x70]
    rax = v4051;

    // 0x140f73421: mov r11, qword ptr [rbp - 0x38]
    r11 = v3206;

    // 0x140f7342c: mov r9, rax
    r9 = v6877;

    // 0x140f73433: add rcx, rdx
    rcx = v6865;

    // 0x140f73444: mov r8, qword ptr [rbp - 0x48]
    r8 = v3279;

    // 0x140f73448: imul rax, r8
    rax = t104;

    // 0x140f7344c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3344;

    // 0x140f73453: sub rax, rcx
    rax = t105;

    // 0x140f73456: mov r13, qword ptr [rbp - 0x40]
    r13 = v5104;

    // 0x140f7345e: add rax, rcx
    rax = v6928;

    // 0x140f73461: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5067;

    // 0x140f73465: mov rdx, rsi
    rdx = v6952;

    // 0x140f73468: sub rdx, rax
    rdx = t106;

    // 0x140f7346b: mov r15, qword ptr [rbp - 0x20]
    r15 = v5782;

    // 0x140f73473: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4351;

    // 0x140f73482: sub r8, rax
    r8 = t107;

    // 0x140f73485: sub rsi, rax
    rsi = t106;

    // 0x140f73488: add rax, rdx
    rax = v6944;

    // 0x140f7348b: sub r8, rdx
    r8 = v6996;

    // 0x140f7348e: sub rsi, rdx
    rsi = v7004;

    // 0x140f73491: mov rcx, r8
    rcx = v7020;

    // 0x140f73494: mov r14, r8
    r14 = v7020;

    // 0x140f7349c: add rax, rcx
    rax = v7012;

    // 0x140f7349f: sub rsi, rcx
    rsi = v7028;

    // 0x140f734a2: sub r14, rcx
    r14 = v7038;

    // 0x140f734a5: or rdi, qword ptr [rbp - 0x60]
    rdi = v6306;

    // 0x140f734b1: add rax, rsi
    rax = v7044;

    // 0x140f734b4: mov rcx, r14
    rcx = v7060;

    // 0x140f734b7: sub rcx, rsi
    rcx = v7098;

    // 0x140f734be: add rcx, rax
    rcx = v7090;

    // 0x140f734c5: mov eax, dword ptr [rbp - 0xa8]
    rax = t108;

    // 0x140f734d1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5917;

    // 0x140f734d8: and ecx, dword ptr [rbp - 0xa4]
    rcx = t109;

    // 0x140f734e0: mov rsi, rcx
    rsi = v7151;

    // 0x140f734eb: mov r14b, byte ptr [rbp - 1]
    r14 = t110;

    // 0x140f734fa: or rax, r8
    rax = v7182;

    // 0x140f734fd: or rsi, rax
    rsi = v7189;

    // 0x140f7350a: or r12, rsi
    r12 = v7196;

    // 0x140f73516: mov rax, qword ptr [rbp - 0x98]
    rax = v4027;

    // 0x140f73525: or rax, r12
    rax = v7224;

    // 0x140f73528: or rax, r15
    rax = v7256;

    // 0x140f7353c: imul rcx, rax
    rcx = v7281;

    // 0x140f7354a: mul rdx
    rax = v7287;

    // 0x140f7354d: add rdx, rcx
    rdx = v7283;

    // 0x140f7356a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3305;

    // 0x140f73575: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3292;

    // 0x140f73587: add rdx, rsi
    rdx = v7330;

    // 0x140f7358a: add rdx, rcx
    rdx = v7324;

    // 0x140f7358d: mov r10, qword ptr [rbp - 0x28]
    r10 = v6492;

    // 0x140f73591: mov rcx, r10
    rcx = v7366;

    // 0x140f73594: mov r9, qword ptr [rbp - 0x140]
    r9 = v3318;

    // 0x140f7359b: sub rcx, r9
    rcx = t111;

    // 0x140f7359e: mov rsi, rcx
    rsi = v7372;

    // 0x140f735b3: sub rdi, r9
    rdi = t111;

    // 0x140f735b6: sub rdi, rsi
    rdi = v7392;

    // 0x140f735b9: mov r10, r15
    r10 = v6964;

    // 0x140f735c0: add rdi, rsi
    rdi = v7382;

    // 0x140f735c3: add r9, rdi
    r9 = v7370;

    // 0x140f735c6: sub rcx, rdi
    rcx = v7372;

    // 0x140f735cc: mov rsi, rdi
    rsi = v7438;

    // 0x140f735cf: mov r11, qword ptr [rbp - 0x30]
    r11 = v6238;

    // 0x140f735d7: add r9, rsi
    r9 = v7422;

    // 0x140f735da: sub rcx, rsi
    rcx = v7430;

    // 0x140f735dd: sub rdi, rsi
    rdi = v7438;

    // 0x140f735e0: mov r13, qword ptr [rbp - 0x18]
    r13 = v7068;

    // 0x140f735e8: add r9, rcx
    r9 = v7454;

    // 0x140f735eb: sub rdi, rcx
    rdi = v7470;

    // 0x140f735ee: mov rax, qword ptr [rbp - 0x70]
    rax = v6877;

    // 0x140f735f6: add rdi, r9
    rdi = v7484;

    // 0x140f735f9: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3398;

    // 0x140f73600: mov r15, qword ptr [rbp - 0x150]
    r15 = v3331;

    // 0x140f73607: sub r15, rsi
    r15 = t112;

    // 0x140f7360a: or r8, r11
    r8 = v7182;

    // 0x140f7360d: or r8, r10
    r8 = v7526;

    // 0x140f73610: imul r15, r8
    r15 = v7518;

    // 0x140f73621: add r15, rsi
    r15 = t113;

    // 0x140f73624: sub rcx, r15
    rcx = t114;

    // 0x140f73631: add r9, rcx
    r9 = t115;

    // 0x140f7363e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3681;

    // 0x140f73645: mov r10, r12
    r10 = v7581;

    // 0x140f73648: xor r10, rsi
    r10 = v7579;

    // 0x140f7364f: mov rcx, r10
    rcx = v7592;

    // 0x140f73656: mov r11, r10
    r11 = v7592;

    // 0x140f73671: xor r12, r10
    r12 = v7632;

    // 0x140f73678: mov rcx, r12
    rcx = v7641;

    // 0x140f7367f: mov rsi, r12
    rsi = v7641;

    // 0x140f736b2: sub r10, r15
    r10 = t116;

    // 0x140f736b5: sub r10, r9
    r10 = v7707;

    // 0x140f736c2: add rcx, r10
    rcx = t117;

    // 0x140f736c5: add r9, r15
    r9 = v7553;

    // 0x140f736c8: mov r12, rax
    r12 = v7500;

    // 0x140f736cf: add r9, rcx
    r9 = v7733;

    // 0x140f736d2: mov r11, qword ptr [rbp - 0xe8]
    r11 = v6548;

    // 0x140f736e0: mov r10, qword ptr [rbp - 0x110]
    r10 = v5054;

    // 0x140f736e7: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3344;

    // 0x140f736ee: sub r13, r10
    r13 = v7766;

    // 0x140f736f4: mov r15d, r14d
    r15 = t118;

    // 0x140f736f7: or r15b, cl
    r15 = t119;

    // 0x140f73701: mov r14, qword ptr [rbp - 0x108]
    r14 = v2673;

    // 0x140f73708: mov r11, qword ptr [rbp - 0x10]
    r11 = v6901;

    // 0x140f7370f: mov r11, qword ptr [rbp - 0x48]
    r11 = v7112;

    // 0x140f73717: mov rax, qword ptr [rbp - 0x38]
    rax = v7334;

    // 0x140f7373d: mov rax, r13
    rax = v7768;

    // 0x140f73740: imul rax, rcx
    rax = v7905;

    // 0x140f73744: add rax, r10
    rax = v7907;

    // 0x140f7375c: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3359;

    // 0x140f73763: imul rcx, rdi
    rcx = t120;

    // 0x140f73767: imul r8, rdi
    r8 = v7934;

    // 0x140f73775: mov rdx, r8
    rdx = v7940;

    // 0x140f73778: imul rdx, r9
    rdx = t121;

    // 0x140f7377c: add rdx, rcx
    rdx = t122;

    // 0x140f7378d: imul r11, qword ptr [rbp - 0x78]
    r11 = t123;

    // 0x140f73792: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5067;

    // 0x140f73796: mov r15, rcx
    r15 = v7968;

    // 0x140f73799: or r15, r11
    r15 = v7964;

    // 0x140f7379c: lea r10, [rcx + r11]
    r10 = v7964;

    // 0x140f737a0: mov r12, r10
    r12 = v7979;

    // 0x140f737aa: imul r15, rdi
    r15 = t124;

    // 0x140f737ae: mov r13, r11
    r13 = v7964;

    // 0x140f737bb: and r13, r9
    r13 = t125;

    // 0x140f737be: and r12, r9
    r12 = t126;

    // 0x140f737c5: shr r11, 0x23
    r11 = t127;

    // 0x140f737cb: or eax, r11d
    rax = t128;

    // 0x140f737d1: adc ecx, r11d
    rcx = t129;

    // 0x140f737da: sbb ecx, eax
    rcx = t130;

    // 0x140f737e6: imul r8, rax
    r8 = t131;

    // 0x140f737ea: add r10, r15
    r10 = v7993;

    // 0x140f737ed: shl rcx, 0x23
    rcx = t132;

    // 0x140f737f1: add r10, rcx
    r10 = t133;

    // 0x140f737fe: imul rdi, rcx
    rdi = t134;

    // 0x140f73802: add r10, r8
    r10 = t135;

    // 0x140f73805: add rdi, r8
    rdi = t136;

    // 0x140f73808: mov r15, qword ptr [rbp - 0x18]
    r15 = v7068;

    // 0x140f73810: add rdx, r10
    rdx = v7952;

    // 0x140f73813: sub rdi, r10
    rdi = v8123;

    // 0x140f73816: mov r12, qword ptr [rbp - 0x70]
    r12 = v6877;

    // 0x140f7381e: add rdi, rdx
    rdi = v8137;

    // 0x140f73832: mov rax, qword ptr [rbp - 0x168]
    rax = v3157;

    // 0x140f73841: add rdx, rax
    rdx = v8180;

    // 0x140f7384e: mov rdi, qword ptr [rbp - 0x188]
    rdi = v2851;

    // 0x140f73864: add rdx, rax
    rdx = v8194;

    // 0x140f73867: sub rdi, rax
    rdi = v8222;

    // 0x140f7386a: mov rax, rdi
    rax = v8238;

    // 0x140f7386d: mov rdi, r15
    rdi = v8131;

    // 0x140f73870: or rdi, r12
    rdi = v8153;

    // 0x140f73873: mov r11, qword ptr [rbp - 0x170]
    r11 = v3372;

    // 0x140f7387a: mov r10, qword ptr [rbp - 0x118]
    r10 = v5026;

    // 0x140f73881: sub r10, r11
    r10 = t137;

    // 0x140f73888: mov r9, qword ptr [rbp - 0x120]
    r9 = v5041;

    // 0x140f7388f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3398;

    // 0x140f73896: sub r9, r8
    r9 = t138;

    // 0x140f7389d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3424;

    // 0x140f738a1: imul rbx, rcx
    rbx = t139;

    // 0x140f738a9: mov r13, qword ptr [rbp - 0x30]
    r13 = v6238;

    // 0x140f738ad: or rdi, r13
    rdi = v8299;

    // 0x140f738b4: add rax, rdx
    rax = v8230;

    // 0x140f738be: add r10, r11
    r10 = v8257;

    // 0x140f738d2: mov r10, qword ptr [rbp - 0x68]
    r10 = v4351;

    // 0x140f738d9: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3385;

    // 0x140f738e0: sub rax, rdi
    rax = t140;

    // 0x140f738ed: add rdx, rax
    rdx = t141;

    // 0x140f7390f: sub rsi, rdi
    rsi = t142;

    // 0x140f73912: lea rax, [rdx + rdi]
    rax = v8361;

    // 0x140f73916: sub rsi, rdx
    rsi = v8400;

    // 0x140f73923: add rdx, rsi
    rdx = t143;

    // 0x140f7392a: add rdx, rax
    rdx = v8408;

    // 0x140f73934: add r9, r8
    r9 = v8275;

    // 0x140f7393e: mov rax, qword ptr [rbp - 0x180]
    rax = v3411;

    // 0x140f73945: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6492;

    // 0x140f73949: sub rax, rdx
    rax = v8470;

    // 0x140f7394c: imul rax, qword ptr [rbp - 0x48]
    rax = v8474;

    // 0x140f73951: add rax, rdx
    rax = v8482;

    // 0x140f7395b: add rbx, rcx
    rbx = v8289;

    // 0x140f73968: mov rax, qword ptr [rbp - 0x98]
    rax = v7263;

    // 0x140f7396f: imul rsi, rax
    rsi = v8513;

    // 0x140f7397d: mul rdx
    rax = v8521;

    // 0x140f73980: add rdx, rsi
    rdx = v8517;

    // 0x140f739a4: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3450;

    // 0x140f739af: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3437;

    // 0x140f739bd: add rdx, rcx
    rdx = v8575;

    // 0x140f739c0: add rdx, rsi
    rdx = v8569;

    // 0x140f739db: mov rcx, r10
    rcx = v8352;

    // 0x140f739e7: mov rdx, rcx
    rdx = v8640;

    // 0x140f739ea: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3463;

    // 0x140f739f1: mov rcx, r8
    rcx = v8650;

    // 0x140f739f4: and rcx, 0xffffffffffffff00
    rcx = t144;

    // 0x140f739fe: or rdx, rcx
    rdx = t145;

    // 0x140f73a0b: imul rsi, rdx
    rsi = t146;

    // 0x140f73a19: mov rcx, rdi
    rcx = v8676;

    // 0x140f73a1f: add rsi, rcx
    rsi = t147;

    // 0x140f73a22: mov r9, qword ptr [rbp - 0x40]
    r9 = v5104;

    // 0x140f73a34: imul rdx, r8
    rdx = t148;

    // 0x140f73a38: add rdx, rcx
    rdx = t149;

    // 0x140f73a3b: sub rdx, rsi
    rdx = v8708;

    // 0x140f73a3e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5782;

    // 0x140f73a46: add rax, rsi
    rax = v8626;

    // 0x140f73a49: sub r8, rax
    r8 = t150;

    // 0x140f73a4c: sub r8, rdx
    r8 = v8738;

    // 0x140f73a4f: add r8, rdi
    r8 = t151;

    // 0x140f73a52: add rcx, qword ptr [rbp - 0x128]
    rcx = v8680;

    // 0x140f73a59: sub rcx, rsi
    rcx = v8762;

    // 0x140f73a5c: mov rsi, r8
    rsi = v8754;

    // 0x140f73a63: sub rcx, rdx
    rcx = v8770;

    // 0x140f73a66: sub rcx, rsi
    rcx = v8784;

    // 0x140f73a6d: add rax, rdx
    rax = v8730;

    // 0x140f73a70: mov rdx, r8
    rdx = v8754;

    // 0x140f73a73: sub rdx, rsi
    rdx = v8812;

    // 0x140f73a76: add rax, rsi
    rax = v8804;

    // 0x140f73a79: sub rdx, rcx
    rdx = v8814;

    // 0x140f73a7c: add rax, rcx
    rax = v8822;

    // 0x140f73a90: add rcx, rdx
    rcx = v8848;

    // 0x140f73ab9: add rax, rcx
    rax = v8881;

    // 0x140f73aca: add rcx, qword ptr [rbp - 0xd0]
    rcx = v3266;

    // 0x140f73ae2: add rdx, rax
    rdx = v8919;

    // 0x140f73af6: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5078;

    // 0x140f73afd: imul rax, rcx
    rax = t152;

    // 0x140f73b0b: imul rdx, rcx
    rdx = t153;

    // 0x140f73b19: add rcx, rdx
    rcx = t154;

    // 0x140f73b20: sub rdx, rcx
    rdx = v8960;

    // 0x140f73b2d: add rsi, rdx
    rsi = t155;

    // 0x140f73b34: sub rdx, rsi
    rdx = v8978;

    // 0x140f73b41: add rdi, rdx
    rdi = t156;

    // 0x140f73b48: sub rdx, rdi
    rdx = v9000;

    // 0x140f73b55: add r8, rdx
    r8 = t157;

    // 0x140f73b5d: sub rdx, r8
    rdx = v9022;

    // 0x140f73b6a: add r9, rdx
    r9 = t158;

    // 0x140f73b72: sub rdx, r9
    rdx = v9044;

    // 0x140f73b7f: add r10, rdx
    r10 = t159;

    // 0x140f73b86: add rax, qword ptr [rbp - 0x160]
    rax = t160;

    // 0x140f73b8d: add rax, rcx
    rax = v9088;

    // 0x140f73b90: add rax, rsi
    rax = v9096;

    // 0x140f73b93: add rax, rdi
    rax = v9104;

    // 0x140f73b96: add rax, r8
    rax = v9112;

    // 0x140f73b99: add rax, r9
    rax = v9120;

    // 0x140f73b9c: add rax, r10
    rax = v9128;

    // 0x140f73ba9: add rcx, rax
    rcx = t161;

    // 0x140f73bac: add rcx, qword ptr [rbp - 0x10]
    rcx = t162;

    // 0x140f73bb0: mov r12, r14
    r12 = v7795;

    // 0x140f73bba: pop rbp
    rbp = v2057;

    // 0x14042a170: mov rsp, r12
    rsp = v9162;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7810;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7506;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7747;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7911;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8159;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8312;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8331;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8432;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8451;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8486;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8505;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8860;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042a180: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t170;
    *(uint8_t*)0x7fff001fee76 = t171;
    *(uint8_t*)0x7fff001fee75 = t172;
    *(uint8_t*)0x7fff001fee74 = t173;
    *(uint8_t*)0x7fff001fee73 = t174;
    *(uint8_t*)0x7fff001fee72 = t175;
    *(uint8_t*)0x7fff001fee71 = t176;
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
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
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
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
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
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t205;
    *(uint8_t*)0x7fff001fef3e = t206;
    *(uint8_t*)0x7fff001fef3d = t207;
    *(uint8_t*)0x7fff001fef3c = t208;
    *(uint8_t*)0x7fff001fef3b = t209;
    *(uint8_t*)0x7fff001fef3a = t210;
    *(uint8_t*)0x7fff001fef39 = t211;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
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
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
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
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t233;
    *(uint8_t*)0x7fff001fef9e = t234;
    *(uint8_t*)0x7fff001fef9d = t235;
    *(uint8_t*)0x7fff001fef9c = t236;
    *(uint8_t*)0x7fff001fef9b = t237;
    *(uint8_t*)0x7fff001fef9a = t238;
    *(uint8_t*)0x7fff001fef99 = t239;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t240;
    *(uint8_t*)0x7fff001fefb6 = t241;
    *(uint8_t*)0x7fff001fefb5 = t242;
    *(uint8_t*)0x7fff001fefb4 = t243;
    *(uint8_t*)0x7fff001fefb3 = t244;
    *(uint8_t*)0x7fff001fefb2 = t245;
    *(uint8_t*)0x7fff001fefb1 = t246;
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

    // 0x1403cc926: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14221ec61: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14221ec72: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140f726de: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140f72710: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf106c7800e9bd809;

    // 0x140f72713: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140f72723: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf106c7800e9bd80a;

    // 0x140f7272c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2836;

    // 0x140f72762: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x140f7277c: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v2851;

    // 0x140f727ff: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f72807: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f72824: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0xeb;
    *(uint8_t*)0x7fff001fecce = 0x88;
    *(uint8_t*)0x7fff001feccd = 0x4b;
    *(uint8_t*)0x7fff001feccc = 0x3e;
    *(uint8_t*)0x7fff001feccb = 0xae;
    *(uint8_t*)0x7fff001fecca = 0x53;
    *(uint8_t*)0x7fff001fecc9 = 0x54;
    *(uint64_t*)0x7fff001fecc8 = v3157;

    // 0x140f72835: cmp r13, rax
    *(bytes<0>*)<sym> = 0x55b74bd8a5da5811;

    // 0x140f72838: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140f72849: cmp r13, rax
    *(bytes<0>*)<sym> = 0x55b74bd8a5da5812;

    // 0x140f7286e: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x30;

    // 0x140f72876: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x140f72881: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x24;
    *(uint8_t*)0x7fff001fed66 = 0xd7;
    *(uint8_t*)0x7fff001fed65 = 0x41;
    *(uint8_t*)0x7fff001fed64 = 0x30;
    *(uint8_t*)0x7fff001fed63 = 0xaf;
    *(uint8_t*)0x7fff001fed62 = 0x67;
    *(uint8_t*)0x7fff001fed61 = 0x96;
    *(uint64_t*)0x7fff001fed60 = v3266;

    // 0x140f7288d: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t247;
    *(uint8_t*)0x7fff001fedee = t248;
    *(uint8_t*)0x7fff001feded = t249;
    *(uint8_t*)0x7fff001fedec = t250;
    *(uint8_t*)0x7fff001fedeb = t251;
    *(uint8_t*)0x7fff001fedea = t252;
    *(uint8_t*)0x7fff001fede9 = t253;
    *(uint64_t*)0x7fff001fede8 = v3279;

    // 0x140f72896: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3292;

    // 0x140f728a2: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3305;

    // 0x140f728ae: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t254;
    *(uint8_t*)0x7fff001fecf6 = t255;
    *(uint8_t*)0x7fff001fecf5 = t256;
    *(uint8_t*)0x7fff001fecf4 = t257;
    *(uint8_t*)0x7fff001fecf3 = t258;
    *(uint8_t*)0x7fff001fecf2 = t259;
    *(uint8_t*)0x7fff001fecf1 = t260;
    *(uint64_t*)0x7fff001fecf0 = v3318;

    // 0x140f728ba: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t261;
    *(uint8_t*)0x7fff001fece6 = t262;
    *(uint8_t*)0x7fff001fece5 = t263;
    *(uint8_t*)0x7fff001fece4 = t264;
    *(uint8_t*)0x7fff001fece3 = t265;
    *(uint8_t*)0x7fff001fece2 = t266;
    *(uint8_t*)0x7fff001fece1 = t267;
    *(uint64_t*)0x7fff001fece0 = v3331;

    // 0x140f728c9: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t268;
    *(uint8_t*)0x7fff001fed76 = t269;
    *(uint8_t*)0x7fff001fed75 = t270;
    *(uint8_t*)0x7fff001fed74 = t271;
    *(uint8_t*)0x7fff001fed73 = t272;
    *(uint8_t*)0x7fff001fed72 = t273;
    *(uint8_t*)0x7fff001fed71 = t274;
    *(uint64_t*)0x7fff001fed70 = v3344;

    // 0x140f728e0: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t275;
    *(uint8_t*)0x7fff001fecde = t276;
    *(uint8_t*)0x7fff001fecdd = t277;
    *(uint8_t*)0x7fff001fecdc = t278;
    *(uint8_t*)0x7fff001fecdb = t279;
    *(uint8_t*)0x7fff001fecda = t280;
    *(uint8_t*)0x7fff001fecd9 = t281;
    *(uint64_t*)0x7fff001fecd8 = v3359;

    // 0x140f728ef: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t282;
    *(uint8_t*)0x7fff001fecc6 = t283;
    *(uint8_t*)0x7fff001fecc5 = t284;
    *(uint8_t*)0x7fff001fecc4 = t285;
    *(uint8_t*)0x7fff001fecc3 = t286;
    *(uint8_t*)0x7fff001fecc2 = t287;
    *(uint8_t*)0x7fff001fecc1 = t288;
    *(uint64_t*)0x7fff001fecc0 = v3372;

    // 0x140f728fe: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t289;
    *(uint8_t*)0x7fff001fecbe = t290;
    *(uint8_t*)0x7fff001fecbd = t291;
    *(uint8_t*)0x7fff001fecbc = t292;
    *(uint8_t*)0x7fff001fecbb = t293;
    *(uint8_t*)0x7fff001fecba = t294;
    *(uint8_t*)0x7fff001fecb9 = t295;
    *(uint64_t*)0x7fff001fecb8 = v3385;

    // 0x140f7290d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t296;
    *(uint8_t*)0x7fff001fed6e = t297;
    *(uint8_t*)0x7fff001fed6d = t298;
    *(uint8_t*)0x7fff001fed6c = t299;
    *(uint8_t*)0x7fff001fed6b = t300;
    *(uint8_t*)0x7fff001fed6a = t301;
    *(uint8_t*)0x7fff001fed69 = t302;
    *(uint64_t*)0x7fff001fed68 = v3398;

    // 0x140f7291c: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t303;
    *(uint8_t*)0x7fff001fecb6 = t304;
    *(uint8_t*)0x7fff001fecb5 = t305;
    *(uint8_t*)0x7fff001fecb4 = t306;
    *(uint8_t*)0x7fff001fecb3 = t307;
    *(uint8_t*)0x7fff001fecb2 = t308;
    *(uint8_t*)0x7fff001fecb1 = t309;
    *(uint64_t*)0x7fff001fecb0 = v3411;

    // 0x140f7292b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t310;
    *(uint8_t*)0x7fff001fedbe = t311;
    *(uint8_t*)0x7fff001fedbd = t312;
    *(uint8_t*)0x7fff001fedbc = t313;
    *(uint8_t*)0x7fff001fedbb = t314;
    *(uint8_t*)0x7fff001fedba = t315;
    *(uint8_t*)0x7fff001fedb9 = t316;
    *(uint64_t*)0x7fff001fedb8 = v3424;

    // 0x140f72937: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3437;

    // 0x140f72946: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3450;

    // 0x140f72955: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t317;
    *(uint8_t*)0x7fff001fec96 = t318;
    *(uint8_t*)0x7fff001fec95 = t319;
    *(uint8_t*)0x7fff001fec94 = t320;
    *(uint8_t*)0x7fff001fec93 = t321;
    *(uint8_t*)0x7fff001fec92 = t322;
    *(uint8_t*)0x7fff001fec91 = t323;
    *(uint64_t*)0x7fff001fec90 = v3463;

    // 0x140f72966: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x88;
    *(uint8_t*)0x7fff001ff00d = 0x4b;
    *(uint8_t*)0x7fff001ff00c = 0x3e;
    *(uint8_t*)0x7fff001ff00b = 0xae;
    *(uint8_t*)0x7fff001ff00a = 0x53;
    *(uint8_t*)0x7fff001ff009 = 0x54;
    *(uint64_t*)0x7fff001ff008 = v3157;

    // 0x140f72990: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3523;

    // 0x140f729be: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3206;

    // 0x140f729ca: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3606;

    // 0x140f729d2: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3621;

    // 0x140f729dd: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x400;

    // 0x140f72a6b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f72a75: mov dword ptr [rbp - 0xb0], r10d
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x1;
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x140f72a89: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3681;

    // 0x140f72ab2: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3812;

    // 0x140f72ac5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f72acf: mov dword ptr [rbp - 0xac], edi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x140f72b11: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f72b1c: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4027;

    // 0x140f72b2f: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4053;

    // 0x140f72b87: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4144;

    // 0x140f72b8e: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3d;
    *(uint64_t*)0x7fff001fecd0 = v3357;

    // 0x140f72bb2: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4210;

    // 0x140f72c0f: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4051;

    // 0x140f72c16: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xff;
    *(uint8_t*)0x7fff001fede6 = 0xff;
    *(uint8_t*)0x7fff001fede5 = 0xff;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint64_t*)0x7fff001fede0 = v4330;

    // 0x140f72c62: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4415;

    // 0x140f72c80: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4460;

    // 0x140f72c8e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x40;
    *(uint8_t*)0x7fff001fedce = 0x3d;
    *(uint8_t*)0x7fff001fedcd = 0xef;
    *(uint8_t*)0x7fff001fedcc = 0xb2;
    *(uint8_t*)0x7fff001fedcb = 0x57;
    *(uint8_t*)0x7fff001fedca = 0x7d;
    *(uint8_t*)0x7fff001fedc9 = 0xd8;
    *(uint64_t*)0x7fff001fedc8 = v4351;

    // 0x140f72cd9: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4566;

    // 0x140f72de6: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4866;

    // 0x140f72df2: add qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4848;

    // 0x140f72dfe: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4910;

    // 0x140f72e06: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4925;

    // 0x140f72e4d: cmp r13, rcx
    *(bytes<0>*)<sym> = t324;

    // 0x140f72e5f: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5026;

    // 0x140f72e6e: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5041;

    // 0x140f72e79: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5054;

    // 0x140f72e94: and eax, r12d
    *(bytes<0>*)<sym> = t325;

    // 0x140f72e97: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t326;
    *(uint8_t*)0x7fff001fecee = t327;
    *(uint8_t*)0x7fff001feced = t328;
    *(uint8_t*)0x7fff001fecec = t329;
    *(uint8_t*)0x7fff001feceb = t330;
    *(uint8_t*)0x7fff001fecea = t331;
    *(uint8_t*)0x7fff001fece9 = t332;
    *(uint64_t*)0x7fff001fece8 = v5078;

    // 0x140f72eb0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5104;

    // 0x140f72ecb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t333;
    *(uint8_t*)0x7fff001fee1e = t334;
    *(uint8_t*)0x7fff001fee1d = t335;
    *(uint8_t*)0x7fff001fee1c = t336;
    *(uint8_t*)0x7fff001fee1b = t337;
    *(uint8_t*)0x7fff001fee1a = t338;
    *(uint8_t*)0x7fff001fee19 = t339;
    *(uint64_t*)0x7fff001fee18 = v5136;

    // 0x140f72f07: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5071;

    // 0x140f72f15: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5067;

    // 0x140f72f1d: cmp rcx, rsi
    *(bytes<0>*)<sym> = v5195;

    // 0x140f72f23: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140f730b5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5782;

    // 0x140f730cc: cmp r11, rax
    *(bytes<0>*)<sym> = t340;

    // 0x140f730d2: mov r10d, ecx
    *(bytes<0>*)<sym> = t341;

    // 0x140f730d5: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = t342;
    *(uint32_t*)0x7fff001fed88 = t341;

    // 0x140f73119: cmp rdi, rax
    *(bytes<0>*)<sym> = t343;

    // 0x140f73122: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5917;

    // 0x140f7316f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t344;

    // 0x140f73176: mov ebx, esi
    *(bytes<0>*)<sym> = t345;

    // 0x140f73178: mov dword ptr [rbp - 0xa4], esi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t346;
    *(uint32_t*)0x7fff001fed8c = t345;

    // 0x140f731b1: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5800;

    // 0x140f7322c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6238;

    // 0x140f7323c: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x42;

    // 0x140f7325e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6306;

    // 0x140f73279: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xc0;
    *(uint8_t*)0x7fff001fed3e = 0xc1;
    *(uint8_t*)0x7fff001fed3d = 0x76;
    *(uint8_t*)0x7fff001fed3c = 0x39;
    *(uint8_t*)0x7fff001fed3b = 0xe6;
    *(uint8_t*)0x7fff001fed3a = 0x40;
    *(uint8_t*)0x7fff001fed39 = 0xaf;
    *(uint64_t*)0x7fff001fed38 = v6339;

    // 0x140f732c6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x15;
    *(uint8_t*)0x7fff001fed46 = 0xdd;
    *(uint8_t*)0x7fff001fed45 = 0x92;
    *(uint8_t*)0x7fff001fed44 = 0x2e;
    *(uint8_t*)0x7fff001fed43 = 0x1e;
    *(uint8_t*)0x7fff001fed42 = 0xb7;
    *(uint8_t*)0x7fff001fed41 = 0x5c;
    *(uint64_t*)0x7fff001fed40 = v6428;

    // 0x140f73302: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6492;

    // 0x140f73328: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x89;
    *(uint8_t*)0x7fff001fed4e = 0x61;
    *(uint8_t*)0x7fff001fed4d = 0xef;
    *(uint8_t*)0x7fff001fed4c = 0xdc;
    *(uint8_t*)0x7fff001fed4b = 0x3d;
    *(uint8_t*)0x7fff001fed4a = 0x7f;
    *(uint8_t*)0x7fff001fed49 = 0xcd;
    *(uint64_t*)0x7fff001fed48 = v6548;

    // 0x140f73332: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140f7336c: mov qword ptr [r15 + r13], rcx
    *(uint8_t*)0x7fff001fed97 = 0x4c;
    *(uint8_t*)0x7fff001fed96 = 0x97;
    *(uint8_t*)0x7fff001fed95 = 0x92;
    *(uint8_t*)0x7fff001fed94 = 0x9a;
    *(uint8_t*)0x7fff001fed93 = 0x23;
    *(uint8_t*)0x7fff001fed92 = 0x45;
    *(uint8_t*)0x7fff001fed91 = 0xfb;
    *(uint64_t*)0x7fff001fed90 = v6615;

    // 0x140f733ce: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x4f;
    *(uint8_t*)0x7fff001fedae = 0x71;
    *(uint8_t*)0x7fff001fedad = 0xe1;
    *(uint8_t*)0x7fff001fedac = 0x74;
    *(uint8_t*)0x7fff001fedab = 0x29;
    *(uint8_t*)0x7fff001fedaa = 0x6d;
    *(uint8_t*)0x7fff001feda9 = 0x52;
    *(uint64_t*)0x7fff001feda8 = v6745;

    // 0x140f733ec: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6791;

    // 0x140f7342f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6877;

    // 0x140f73436: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
    *(uint64_t*)0x7fff001fee20 = v6901;

    // 0x140f734a9: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7068;

    // 0x140f734c1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t354;
    *(uint8_t*)0x7fff001fedee = t355;
    *(uint8_t*)0x7fff001feded = t356;
    *(uint8_t*)0x7fff001fedec = t357;
    *(uint8_t*)0x7fff001fedeb = t358;
    *(uint8_t*)0x7fff001fedea = t359;
    *(uint8_t*)0x7fff001fede9 = t360;
    *(uint64_t*)0x7fff001fede8 = v7112;

    // 0x140f734c5: mov eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t341;

    // 0x140f734d8: and ecx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t361;

    // 0x140f7352b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7263;

    // 0x140f73583: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7334;

    // 0x140f736f4: mov r15d, r14d
    *(bytes<0>*)<sym> = t362;

    // 0x140f7370c: mov qword ptr [r14], r11
    *(uint8_t*)0x7fff001fee47 = t363;
    *(uint8_t*)0x7fff001fee46 = t364;
    *(uint8_t*)0x7fff001fee45 = t365;
    *(uint8_t*)0x7fff001fee44 = t366;
    *(uint8_t*)0x7fff001fee43 = t367;
    *(uint8_t*)0x7fff001fee42 = t368;
    *(uint8_t*)0x7fff001fee41 = t369;
    *(uint64_t*)0x7fff001fee40 = v7797;

    // 0x140f73713: mov qword ptr [r14 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t370;
    *(uint8_t*)0x7fff001fee4e = t371;
    *(uint8_t*)0x7fff001fee4d = t372;
    *(uint8_t*)0x7fff001fee4c = t373;
    *(uint8_t*)0x7fff001fee4b = t374;
    *(uint8_t*)0x7fff001fee4a = t375;
    *(uint8_t*)0x7fff001fee49 = t376;
    *(uint64_t*)0x7fff001fee48 = v7810;

    // 0x140f7371b: mov qword ptr [r14 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7823;

    // 0x140f7371f: mov qword ptr [r14 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7358;

    // 0x140f73723: mov qword ptr [r14 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t377;
    *(uint8_t*)0x7fff001fee76 = t378;
    *(uint8_t*)0x7fff001fee75 = t379;
    *(uint8_t*)0x7fff001fee74 = t380;
    *(uint8_t*)0x7fff001fee73 = t381;
    *(uint8_t*)0x7fff001fee72 = t382;
    *(uint8_t*)0x7fff001fee71 = t383;
    *(uint64_t*)0x7fff001fee70 = v7506;

    // 0x140f73727: mov qword ptr [r14 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t384;
    *(uint8_t*)0x7fff001fee96 = t385;
    *(uint8_t*)0x7fff001fee95 = t386;
    *(uint8_t*)0x7fff001fee94 = t387;
    *(uint8_t*)0x7fff001fee93 = t388;
    *(uint8_t*)0x7fff001fee92 = t389;
    *(uint8_t*)0x7fff001fee91 = t390;
    *(uint64_t*)0x7fff001fee90 = v7747;

    // 0x140f73739: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7887;

    // 0x140f73747: mov qword ptr [r14 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t391;
    *(uint8_t*)0x7fff001feece = t392;
    *(uint8_t*)0x7fff001feecd = t393;
    *(uint8_t*)0x7fff001feecc = t394;
    *(uint8_t*)0x7fff001feecb = t395;
    *(uint8_t*)0x7fff001feeca = t396;
    *(uint8_t*)0x7fff001feec9 = t397;
    *(uint64_t*)0x7fff001feec8 = v7911;

    // 0x140f737cb: or eax, r11d
    *(bytes<0>*)<sym> = t398;

    // 0x140f737ce: cmp r12, r13
    *(bytes<0>*)<sym> = t399;

    // 0x140f737d1: adc ecx, r11d
    *(bytes<0>*)<sym> = t400;

    // 0x140f737d7: cmp r12, r10
    *(bytes<0>*)<sym> = v8008;

    // 0x140f737da: sbb ecx, eax
    *(bytes<0>*)<sym> = t401;

    // 0x140f73821: mov qword ptr [r14 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t402;
    *(uint8_t*)0x7fff001fef2e = t403;
    *(uint8_t*)0x7fff001fef2d = t404;
    *(uint8_t*)0x7fff001fef2c = t405;
    *(uint8_t*)0x7fff001fef2b = t406;
    *(uint8_t*)0x7fff001fef2a = t407;
    *(uint8_t*)0x7fff001fef29 = t408;
    *(uint64_t*)0x7fff001fef28 = v8159;

    // 0x140f738b7: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xeb;
    *(uint8_t*)0x7fff001fef36 = 0x88;
    *(uint8_t*)0x7fff001fef35 = 0x4b;
    *(uint8_t*)0x7fff001fef34 = 0x3e;
    *(uint8_t*)0x7fff001fef33 = 0xae;
    *(uint8_t*)0x7fff001fef32 = 0x53;
    *(uint8_t*)0x7fff001fef31 = 0x54;
    *(uint64_t*)0x7fff001fef30 = v8312;

    // 0x140f738c1: mov qword ptr [r14 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t409;
    *(uint8_t*)0x7fff001fef3e = t410;
    *(uint8_t*)0x7fff001fef3d = t411;
    *(uint8_t*)0x7fff001fef3c = t412;
    *(uint8_t*)0x7fff001fef3b = t413;
    *(uint8_t*)0x7fff001fef3a = t414;
    *(uint8_t*)0x7fff001fef39 = t415;
    *(uint64_t*)0x7fff001fef38 = v8331;

    // 0x140f7392d: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t416;
    *(uint8_t*)0x7fff001fef46 = t417;
    *(uint8_t*)0x7fff001fef45 = t418;
    *(uint8_t*)0x7fff001fef44 = t419;
    *(uint8_t*)0x7fff001fef43 = t420;
    *(uint8_t*)0x7fff001fef42 = t421;
    *(uint8_t*)0x7fff001fef41 = t422;
    *(uint64_t*)0x7fff001fef40 = v8432;

    // 0x140f73937: mov qword ptr [r14 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t423;
    *(uint8_t*)0x7fff001fef66 = t424;
    *(uint8_t*)0x7fff001fef65 = t425;
    *(uint8_t*)0x7fff001fef64 = t426;
    *(uint8_t*)0x7fff001fef63 = t427;
    *(uint8_t*)0x7fff001fef62 = t428;
    *(uint8_t*)0x7fff001fef61 = t429;
    *(uint64_t*)0x7fff001fef60 = v8451;

    // 0x140f73954: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t430;
    *(uint8_t*)0x7fff001fef96 = t431;
    *(uint8_t*)0x7fff001fef95 = t432;
    *(uint8_t*)0x7fff001fef94 = t433;
    *(uint8_t*)0x7fff001fef93 = t434;
    *(uint8_t*)0x7fff001fef92 = t435;
    *(uint8_t*)0x7fff001fef91 = t436;
    *(uint64_t*)0x7fff001fef90 = v8486;

    // 0x140f7399d: mov qword ptr [r14 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t437;
    *(uint8_t*)0x7fff001fef9e = t438;
    *(uint8_t*)0x7fff001fef9d = t439;
    *(uint8_t*)0x7fff001fef9c = t440;
    *(uint8_t*)0x7fff001fef9b = t441;
    *(uint8_t*)0x7fff001fef9a = t442;
    *(uint8_t*)0x7fff001fef99 = t443;
    *(uint64_t*)0x7fff001fef98 = v8505;

    // 0x140f739c3: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8579;

    // 0x140f739ca: mov qword ptr [r14 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8592;

    // 0x140f73a93: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xc0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8860;

    // 0x140f73ae5: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa1;
    *(uint8_t*)0x7fff001fefde = 0xfa;
    *(uint8_t*)0x7fff001fefdd = 0xcc;
    *(uint8_t*)0x7fff001fefdc = 0x3d;
    *(uint8_t*)0x7fff001fefdb = 0x36;
    *(uint8_t*)0x7fff001fefda = 0x39;
    *(uint8_t*)0x7fff001fefd9 = 0x16;
    *(uint64_t*)0x7fff001fefd8 = v8931;

    // 0x14042a173: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xa1;
    *(uint64_t*)0x7fff001fee38 = 0x14042a178;

    // 0x14042a180: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xa1;
    *(uint64_t*)0x7fff001feff8 = 0x14042a184;

    // 0xeb884b3eae5369f4: add byte ptr [rax], al
    *(uint8_t*)0xeb884b3eae5354f6 = 0x0;
```

# Devirtualized pseudocode — chain adll_18221bb3d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221bb3d` |
| seed | `0xbdb6b100ea59ba0a` |
| insns_emulated | `938` |
| expected_insns | `847` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 836 |
| raw mem_writes | 1087 |
| stmts after lifting | 1923 |
| constant-only writes before fold | 1142 |
| constant-only writes after fold  | 1142 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 559 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.03 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xf3331b9066b2283f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2833 - v2848)
    t2 = concat(extract<63:8>(v2665), 0x0)
    t3 = concat(extract<63:8>(v2665), 0x1)
    t4 = (v3278 - v2848)
    t5 = (v3756 + v2940)
    t6 = (v3763 - v3714)
    t7 = (v3779 + v3771)
    t8 = (v3827 - v3823)
    t9 = (v3883 - v2848)
   t10 = (v2848 - v2877)
   t11 = (v3919 - v3912)
   t12 = (v3935 + v3927)
   t13 = (v3958 - v3945)
   t14 = (v3974 + v3966)
   t15 = (v3912 + v2877)
   t16 = (v3984 + v3945)
   t17 = (v3992 + v4000)
   t18 = (v4874 ^ v4870)
   t19 = (v4876 * v4870)
   t20 = (v4887 >> 0x3c)
   t21 = (v4896 >> 0x20)
   t22 = (v4898 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
   t23 = (v4905 ^ v4883)
   t24 = (v4924 * v4870)
   t25 = (v4937 ^ v4935)
   t26 = (v4939 * v4935)
   t27 = (v4950 >> 0x3c)
   t28 = (v4959 >> 0x20)
   t29 = (v4961 >> (zext<64>(extract<7:0>(v4952)) & 0x3f))
   t30 = (v4968 ^ v4946)
   t31 = (v4975 * v4935)
   t32 = (v4982 ^ v4931)
   t33 = (v4995 ^ v4993)
   t34 = (v4999 * v4993)
   t35 = (v5010 >> 0x3c)
   t36 = (v5019 >> 0x20)
   t37 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
   t38 = (v5035 ^ v4986)
   t39 = (v5028 ^ v5006)
   t40 = (v5044 * v4993)
   t41 = (v5051 ^ v4931)
   t42 = (v5062 ^ v5055)
   t43 = (v5064 | v5037)
   t44 = concat(0x0, ((v5114 == 1) ? 0x1 : 0x0))
   t45 = concat(0x0, (((v5114 == 1) ? 0x1 : 0x0) & 0x1))
   t46 = (v5138 ^ v5136)
   t47 = (v5142 * v5136)
   t48 = (v5153 >> 0x3c)
   t49 = (v5162 >> 0x20)
   t50 = (v5164 >> (zext<64>(extract<7:0>(v5155)) & 0x3f))
   t51 = (v5171 ^ v5149)
   t52 = (v5178 * v5136)
   t53 = (v5185 ^ v4931)
   t54 = (v5196 ^ v5189)
   t55 = concat(0x0, ((v5203 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v5221)
   t57 = zext<?>(v5224)
   t58 = (v5245 ^ v5243)
   t59 = (v5247 * v5243)
   t60 = (v5258 >> 0x3c)
   t61 = (v5267 >> 0x20)
   t62 = (v5269 >> (zext<64>(extract<7:0>(v5260)) & 0x3f))
   t63 = (v5276 ^ v5254)
   t64 = (v5283 * v5243)
   t65 = (v5290 ^ v4931)
   t66 = (v5312 - v4916)
   t67 = (v5314 - v5105)
   t68 = (v5330 + v5322)
   t69 = (v5332 * v5225)
   t70 = (v5105 + v5527)
   t71 = (v5542 + v4916)
   t72 = (v5552 - v5544)
   t73 = (v5766 - v5527)
   t74 = (v5774 - v5575)
   t75 = (v5790 + v5782)
   t76 = (v5544 + v2794)
   t77 = (v5800 + v5575)
   t78 = (v5816 + v5808)
   t79 = (v5879 - v5881)
   t80 = (v5891 + v5883)
   t81 = (v5933 - v5881)
   t82 = (v5935 - v5910)
   t83 = (v5951 + v5943)
   t84 = (v5961 | v5963)
   t85 = (v5953 * v5965)
   t86 = (v5972 + v5910)
   t87 = (v5881 + v5976)
   t88 = -(v5976)
   t89 = (v6007 + v5984)
   t90 = (v6080 - v6048)
   t91 = (v6082 - v6076)
   t92 = (v6090 * v5965)
   t93 = (v6098 + v6076)
   t94 = (v6048 + v6102)
   t95 = -(v6102)
   t96 = (v6126 + v6110)
   t97 = (v6183 - v6185)
   t98 = (v6199 - v6185)
   t99 = (v6201 - v6195)
  t100 = (v6217 + v6195)
  t101 = (v6185 + v6221)
  t102 = (v6237 | v5225)
  t103 = -(v6221)
  t104 = (v6246 * v6239)
  t105 = (v6254 + v6229)
  t106 = (v6299 * v5965)
  t107 = (v6307 + v6276)
  t108 = -(v6311)
  t109 = (v6335 + v6319)
  t110 = (v6389 * v5965)
  t111 = (v6399 - v6415)
  t112 = (v6407 + v6415)
  t113 = (v6427 + v6435)
  t114 = concat(extract<63:8>(v6435), 0x0)
  t115 = concat(extract<63:8>(v6415), 0x0)
  t116 = (v6478 - v6480)
  t117 = (v6490 | v5109)
  t118 = concat(extract<63:8>(v6492), ((v6497 == 0) ? 0x1 : 0x0))
  t119 = concat(extract<63:8>(v6492), (((v6497 == 0) ? 0x1 : 0x0) & 0xd0))
  t120 = concat(extract<63:8>(v6557), 0x1)
  t121 = zext<?>(v6615)
  t122 = zext<?>(v6618)
  t123 = (v6619 | v5992)
  t124 = (v6626 * v6482)
  t125 = (v6633 + v6480)
  t126 = (v5965 | v5914)
  t127 = (v6656 * v3735)
  t128 = (v6667 - v6663)
  t129 = (v6663 + v3802)
  t130 = (v6681 + v6677)
  t131 = (v6730 * v6738)
  t132 = (v6710 - v6740)
  t133 = (v6752 + v6744)
  t134 = (v6740 + v6720)
  t135 = (v6770 + v6762)
  t136 = (v6833 + v5294)
  t137 = (v6942 * v6738)
  t138 = (v6932 - v6950)
  t139 = (v6962 + v6954)
  t140 = (v6954 - v6972)
  t141 = (v6984 + v6976)
  t142 = (v7022 + v6950)
  t143 = (v7030 + v6972)
  t144 = (v7054 + v7046)
  t145 = (v7056 + v6533)
  t146 = (v7216 * v7214)
  t147 = (v7222 >> 0x20)
  t148 = (v7231 >> 0x3c)
  t149 = (v7224 >> (zext<64>(extract<7:0>(v7233)) & 0x3f))
  t150 = (v7240 ^ v7218)
  t151 = (v7247 * v7214)
  t152 = (v7254 ^ v7106)
  t153 = (v7265 * v7258)
  t154 = (v7271 ^ v7267)
  t155 = (v7258 * v7288)
  t156 = (v7294 ^ v7290)
  t157 = (v7313 * v7212)
  t158 = extract<127:64>((zext<?>(v7313) * zext<?>(v7212)))
  t159 = extract<63:0>(bvudiv(concat(v7316, v7315), zext<?>(v7116)))
  t160 = extract<63:0>(bvurem(concat(v7316, v7315), zext<?>(v7116)))
  t161 = extract<63:56>(v2056)
  t162 = extract<55:48>(v2056)
  t163 = extract<47:40>(v2056)
  t164 = extract<39:32>(v2056)
  t165 = extract<31:24>(v2056)
  t166 = extract<23:16>(v2056)
  t167 = extract<15:8>(v2056)
  t168 = extract<63:56>(v2055)
  t169 = extract<55:48>(v2055)
  t170 = extract<47:40>(v2055)
  t171 = extract<39:32>(v2055)
  t172 = extract<31:24>(v2055)
  t173 = extract<23:16>(v2055)
  t174 = extract<15:8>(v2055)
  t175 = extract<63:56>(v2049)
  t176 = extract<55:48>(v2049)
  t177 = extract<47:40>(v2049)
  t178 = extract<39:32>(v2049)
  t179 = extract<31:24>(v2049)
  t180 = extract<23:16>(v2049)
  t181 = extract<15:8>(v2049)
  t182 = extract<63:56>(v2053)
  t183 = extract<55:48>(v2053)
  t184 = extract<47:40>(v2053)
  t185 = extract<39:32>(v2053)
  t186 = extract<31:24>(v2053)
  t187 = extract<23:16>(v2053)
  t188 = extract<15:8>(v2053)
  t189 = extract<63:56>(v2054)
  t190 = extract<55:48>(v2054)
  t191 = extract<47:40>(v2054)
  t192 = extract<39:32>(v2054)
  t193 = extract<31:24>(v2054)
  t194 = extract<23:16>(v2054)
  t195 = extract<15:8>(v2054)
  t196 = extract<63:56>(v2050)
  t197 = extract<55:48>(v2050)
  t198 = extract<47:40>(v2050)
  t199 = extract<39:32>(v2050)
  t200 = extract<31:24>(v2050)
  t201 = extract<23:16>(v2050)
  t202 = extract<15:8>(v2050)
  t203 = extract<63:56>(v2059)
  t204 = extract<55:48>(v2059)
  t205 = extract<47:40>(v2059)
  t206 = extract<39:32>(v2059)
  t207 = extract<31:24>(v2059)
  t208 = extract<23:16>(v2059)
  t209 = extract<15:8>(v2059)
  t210 = extract<63:56>(v2058)
  t211 = extract<55:48>(v2058)
  t212 = extract<47:40>(v2058)
  t213 = extract<39:32>(v2058)
  t214 = extract<31:24>(v2058)
  t215 = extract<23:16>(v2058)
  t216 = extract<15:8>(v2058)
  t217 = extract<63:56>(v2057)
  t218 = extract<55:48>(v2057)
  t219 = extract<47:40>(v2057)
  t220 = extract<39:32>(v2057)
  t221 = extract<31:24>(v2057)
  t222 = extract<23:16>(v2057)
  t223 = extract<15:8>(v2057)
  t224 = extract<63:56>(v2048)
  t225 = extract<55:48>(v2048)
  t226 = extract<47:40>(v2048)
  t227 = extract<39:32>(v2048)
  t228 = extract<31:24>(v2048)
  t229 = extract<23:16>(v2048)
  t230 = extract<15:8>(v2048)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2807)
  t239 = extract<55:48>(v2807)
  t240 = extract<47:40>(v2807)
  t241 = extract<39:32>(v2807)
  t242 = extract<31:24>(v2807)
  t243 = extract<23:16>(v2807)
  t244 = extract<15:8>(v2807)
  t245 = extract<63:56>(v2833)
  t246 = extract<55:48>(v2833)
  t247 = extract<47:40>(v2833)
  t248 = extract<39:32>(v2833)
  t249 = extract<31:24>(v2833)
  t250 = extract<23:16>(v2833)
  t251 = extract<15:8>(v2833)
  t252 = extract<63:56>(v2940)
  t253 = extract<55:48>(v2940)
  t254 = extract<47:40>(v2940)
  t255 = extract<39:32>(v2940)
  t256 = extract<31:24>(v2940)
  t257 = extract<23:16>(v2940)
  t258 = extract<15:8>(v2940)
  t259 = extract<63:56>(v2953)
  t260 = extract<55:48>(v2953)
  t261 = extract<47:40>(v2953)
  t262 = extract<39:32>(v2953)
  t263 = extract<31:24>(v2953)
  t264 = extract<23:16>(v2953)
  t265 = extract<15:8>(v2953)
  t266 = extract<63:56>(v3781)
  t267 = extract<55:48>(v3781)
  t268 = extract<47:40>(v3781)
  t269 = extract<39:32>(v3781)
  t270 = extract<31:24>(v3781)
  t271 = extract<23:16>(v3781)
  t272 = extract<15:8>(v3781)
  t273 = extract<63:56>(v3862)
  t274 = extract<55:48>(v3862)
  t275 = extract<47:40>(v3862)
  t276 = extract<39:32>(v3862)
  t277 = extract<31:24>(v3862)
  t278 = extract<23:16>(v3862)
  t279 = extract<15:8>(v3862)
  t280 = extract<63:56>(v4004)
  t281 = extract<55:48>(v4004)
  t282 = extract<47:40>(v4004)
  t283 = extract<39:32>(v4004)
  t284 = extract<31:24>(v4004)
  t285 = extract<23:16>(v4004)
  t286 = extract<15:8>(v4004)
  t287 = extract<63:56>(v5109)
  t288 = extract<55:48>(v5109)
  t289 = extract<47:40>(v5109)
  t290 = extract<39:32>(v5109)
  t291 = extract<31:24>(v5109)
  t292 = extract<23:16>(v5109)
  t293 = extract<15:8>(v5109)
  t294 = extract<63:56>(v5198)
  t295 = extract<55:48>(v5198)
  t296 = extract<47:40>(v5198)
  t297 = extract<39:32>(v5198)
  t298 = extract<31:24>(v5198)
  t299 = extract<23:16>(v5198)
  t300 = extract<15:8>(v5198)
  t301 = (((v5114 == 1) ? 0x1 : 0x0) & 0x1)
  t302 = zext<?>(v5220)
  t303 = (extract<31:0>(v5218) & v5221)
  t304 = extract<63:56>(v5225)
  t305 = extract<55:48>(v5225)
  t306 = extract<47:40>(v5225)
  t307 = extract<39:32>(v5225)
  t308 = extract<31:24>(v5224)
  t309 = extract<23:16>(v5224)
  t310 = extract<15:8>(v5224)
  t311 = extract<63:56>(v5294)
  t312 = extract<55:48>(v5294)
  t313 = extract<47:40>(v5294)
  t314 = extract<39:32>(v5294)
  t315 = extract<31:24>(v5294)
  t316 = extract<23:16>(v5294)
  t317 = extract<15:8>(v5294)
  t318 = extract<63:56>(v5841)
  t319 = extract<55:48>(v5841)
  t320 = extract<47:40>(v5841)
  t321 = extract<39:32>(v5841)
  t322 = extract<31:24>(v5841)
  t323 = extract<23:16>(v5841)
  t324 = extract<15:8>(v5841)
  t325 = extract<63:56>(v6130)
  t326 = extract<55:48>(v6130)
  t327 = extract<47:40>(v6130)
  t328 = extract<39:32>(v6130)
  t329 = extract<31:24>(v6130)
  t330 = extract<23:16>(v6130)
  t331 = extract<15:8>(v6130)
  t332 = extract<63:56>(v6533)
  t333 = extract<55:48>(v6533)
  t334 = extract<47:40>(v6533)
  t335 = extract<39:32>(v6533)
  t336 = extract<31:24>(v6533)
  t337 = extract<23:16>(v6533)
  t338 = extract<15:8>(v6533)
  t339 = extract<63:56>(v6011)
  t340 = extract<55:48>(v6011)
  t341 = extract<47:40>(v6011)
  t342 = extract<39:32>(v6011)
  t343 = extract<31:24>(v6011)
  t344 = extract<23:16>(v6011)
  t345 = extract<15:8>(v6011)
  t346 = extract<63:56>(v6557)
  t347 = extract<55:48>(v6557)
  t348 = extract<47:40>(v6557)
  t349 = extract<39:32>(v6557)
  t350 = extract<31:24>(v6557)
  t351 = extract<23:16>(v6557)
  t352 = extract<15:8>(v6557)
  t353 = extract<63:56>(v6258)
  t354 = extract<55:48>(v6258)
  t355 = extract<47:40>(v6258)
  t356 = extract<39:32>(v6258)
  t357 = extract<31:24>(v6258)
  t358 = extract<23:16>(v6258)
  t359 = extract<15:8>(v6258)
  t360 = extract<63:56>(v6339)
  t361 = extract<55:48>(v6339)
  t362 = extract<47:40>(v6339)
  t363 = extract<39:32>(v6339)
  t364 = extract<31:24>(v6339)
  t365 = extract<23:16>(v6339)
  t366 = extract<15:8>(v6339)
  t367 = extract<63:56>(v6439)
  t368 = extract<55:48>(v6439)
  t369 = extract<47:40>(v6439)
  t370 = extract<39:32>(v6439)
  t371 = extract<31:24>(v6439)
  t372 = extract<23:16>(v6439)
  t373 = extract<15:8>(v6439)
  t374 = (((v6497 == 0) ? 0x1 : 0x0) & 0xd0)
  t375 = zext<?>(v6614)
  t376 = (v6615 & 0x1)
  t377 = extract<63:56>(v6637)
  t378 = extract<55:48>(v6637)
  t379 = extract<47:40>(v6637)
  t380 = extract<39:32>(v6637)
  t381 = extract<31:24>(v6637)
  t382 = extract<23:16>(v6637)
  t383 = extract<15:8>(v6637)
  t384 = extract<63:56>(v6689)
  t385 = extract<55:48>(v6689)
  t386 = extract<47:40>(v6689)
  t387 = extract<39:32>(v6689)
  t388 = extract<31:24>(v6689)
  t389 = extract<23:16>(v6689)
  t390 = extract<15:8>(v6689)
  t391 = extract<63:56>(v6786)
  t392 = extract<55:48>(v6786)
  t393 = extract<47:40>(v6786)
  t394 = extract<39:32>(v6786)
  t395 = extract<31:24>(v6786)
  t396 = extract<23:16>(v6786)
  t397 = extract<15:8>(v6786)
  t398 = extract<63:56>(v6841)
  t399 = extract<55:48>(v6841)
  t400 = extract<47:40>(v6841)
  t401 = extract<39:32>(v6841)
  t402 = extract<31:24>(v6841)
  t403 = extract<23:16>(v6841)
  t404 = extract<15:8>(v6841)
  t405 = extract<63:56>(v7142)
  t406 = extract<55:48>(v7142)
  t407 = extract<47:40>(v7142)
  t408 = extract<39:32>(v7142)
  t409 = extract<31:24>(v7142)
  t410 = extract<23:16>(v7142)
  t411 = extract<15:8>(v7142)
  t412 = extract<63:56>(v7132)
  t413 = extract<55:48>(v7132)
  t414 = extract<47:40>(v7132)
  t415 = extract<39:32>(v7132)
  t416 = extract<31:24>(v7132)
  t417 = extract<23:16>(v7132)
  t418 = extract<15:8>(v7132)
  t419 = extract<63:56>(v7098)
  t420 = extract<55:48>(v7098)
  t421 = extract<47:40>(v7098)
  t422 = extract<39:32>(v7098)
  t423 = extract<31:24>(v7098)
  t424 = extract<23:16>(v7098)
  t425 = extract<15:8>(v7098)
  t426 = (v7154 & v7273)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822d521c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18223b07b: mov rbp, rsp
    rbp = v2770;

    // 0x18223b085: mov r8, r12
    r8 = v2673;

    // 0x18223b088: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18223b090: mov r13, qword ptr [r12 + 8]
    r13 = v2056;

    // 0x18223b0a5: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x18223b0b1: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x18223b0c0: sub rdx, rsi
    rdx = t1;

    // 0x18223b0d7: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x18223b0fd: setb bl
    rbx = t2;

    // 0x18223b103: or bl, r14b
    rbx = t3;

    // 0x18223b109: imul rdx, rdi
    rdx = v2850;

    // 0x18223b10d: mov rax, r8
    rax = v2792;

    // 0x18223b117: mov r8, qword ptr [r8 + 0xd8]
    r8 = v2059;

    // 0x18223b122: mov r8, qword ptr [rax + 0x130]
    r8 = v2057;

    // 0x18223b12d: mov r8, qword ptr [rax + 0x148]
    r8 = v2484;

    // 0x18223b13b: mov r8, qword ptr [rax + 0x188]
    r8 = v2598;

    // 0x18223b146: mov rbx, qword ptr [rax + 0x190]
    rbx = v2652;

    // 0x18223b151: mov r8, rdx
    r8 = v2994;

    // 0x18223b175: or r8, r10
    r8 = v3009;

    // 0x18223b182: mov r11, rdx
    r11 = v2994;

    // 0x18223b18b: mov r10, rsi
    r10 = v2848;

    // 0x18223b191: imul r10, r12
    r10 = v3066;

    // 0x18223b1a3: or rdx, r9
    rdx = v3057;

    // 0x18223b1e9: imul r11, r14
    r11 = v3167;

    // 0x18223b1f0: imul rdx, r14
    rdx = v3131;

    // 0x18223b22f: imul r9, r14
    r9 = v3248;

    // 0x18223b236: mov rdx, r13
    rdx = v2807;

    // 0x18223b239: sub rdx, rsi
    rdx = t4;

    // 0x18223b23c: imul rdx, rdi
    rdx = v3280;

    // 0x18223b251: mov r8, rsi
    r8 = v2848;

    // 0x18223b267: imul r9, r12
    r9 = v3332;

    // 0x18223b298: imul r10, r14
    r10 = v3371;

    // 0x18223b2d7: mov r8, r9
    r8 = v3457;

    // 0x18223b2da: imul r8, r14
    r8 = v3476;

    // 0x18223b32d: imul rdx, r12
    rdx = v3552;

    // 0x18223b378: imul r9, rax
    r9 = v3635;

    // 0x18223b3a2: mov rax, r14
    rax = v2875;

    // 0x18223b3a5: imul r10, r14
    r10 = v3674;

    // 0x18223b3b9: mov r14, qword ptr [rbp - 0x20]
    r14 = v2979;

    // 0x18223b3bd: mov r9, r14
    r9 = v3721;

    // 0x18223b3e4: add r9, qword ptr [rbp - 0x18]
    r9 = t5;

    // 0x18223b3e8: sub r9, r8
    r9 = t6;

    // 0x18223b3f5: add r11, r9
    r11 = t7;

    // 0x18223b413: mov r8, r10
    r8 = v3735;

    // 0x18223b416: imul r8, r12
    r8 = v3821;

    // 0x18223b41a: mov r9, r11
    r9 = v3781;

    // 0x18223b41d: sub r9, r8
    r9 = t8;

    // 0x18223b420: imul r9, rax
    r9 = v3829;

    // 0x18223b424: mov r10, rax
    r10 = v3698;

    // 0x18223b42e: add r8, r9
    r8 = v3837;

    // 0x18223b43f: mov rdx, rcx
    rdx = v2877;

    // 0x18223b442: sub rdx, rsi
    rdx = t9;

    // 0x18223b445: imul rdx, rdi
    rdx = v3885;

    // 0x18223b449: mov rdx, qword ptr [rdx + rsi]
    rdx = v3270;

    // 0x18223b461: sub rsi, rcx
    rsi = t10;

    // 0x18223b464: sub rsi, rax
    rsi = t11;

    // 0x18223b471: add rdx, rsi
    rdx = t12;

    // 0x18223b474: imul rdx, r12
    rdx = v3937;

    // 0x18223b488: sub rsi, rdx
    rsi = t13;

    // 0x18223b495: add r8, rsi
    r8 = t14;

    // 0x18223b498: add rax, rcx
    rax = t15;

    // 0x18223b49b: add rax, rdx
    rax = t16;

    // 0x18223b49e: imul r8, r10
    r8 = v3976;

    // 0x18223b4a2: add rax, r8
    rax = t17;

    // 0x18223b4b3: mov r11, qword ptr [rbp - 0x50]
    r11 = v2820;

    // 0x18223b4b7: mov r8, r11
    r8 = v4025;

    // 0x18223b4c1: mov rcx, r8
    rcx = v4036;

    // 0x18223b4c8: mov rdx, r8
    rdx = v4036;

    // 0x18223b4dc: mov r10, r11
    r10 = v4025;

    // 0x18223b4df: mov r13, r11
    r13 = v4025;

    // 0x18223b4e9: mov rcx, r10
    rcx = v4078;

    // 0x18223b4f0: mov rbx, r10
    rbx = v4078;

    // 0x18223b522: mov r8, r13
    r8 = v4069;

    // 0x18223b52c: mov rcx, r8
    rcx = v4157;

    // 0x18223b533: mov r9, r8
    r9 = v4157;

    // 0x18223b55e: mov r9, r13
    r9 = v4069;

    // 0x18223b568: mov rcx, r9
    rcx = v4224;

    // 0x18223b56f: mov r10, r9
    r10 = v4224;

    // 0x18223b5a3: mov r9, r13
    r9 = v4069;

    // 0x18223b5ad: mov rcx, r9
    rcx = v4307;

    // 0x18223b5b4: mov r10, r9
    r10 = v4307;

    // 0x18223b5da: mov r10, rdx
    r10 = v4371;

    // 0x18223b5e7: mov r9, r14
    r9 = v3721;

    // 0x18223b5ea: xor r9, rdx
    r9 = v4375;

    // 0x18223b5f1: mov rcx, r9
    rcx = v4386;

    // 0x18223b5f8: mov r8, r9
    r8 = v4386;

    // 0x18223b61d: mov r9, r14
    r9 = v3721;

    // 0x18223b620: xor r9, rsi
    r9 = v4444;

    // 0x18223b627: mov rcx, r9
    rcx = v4455;

    // 0x18223b62e: mov rdx, r9
    rdx = v4455;

    // 0x18223b660: mov r8, r14
    r8 = v3721;

    // 0x18223b663: xor r8, rsi
    r8 = v4522;

    // 0x18223b66a: mov rcx, r8
    rcx = v4533;

    // 0x18223b671: mov r9, r8
    r9 = v4533;

    // 0x18223b692: mov rsi, rcx
    rsi = v4582;

    // 0x18223b6bd: sub rbx, r11
    rbx = v4639;

    // 0x18223b6c0: imul rbx, rcx
    rbx = v4641;

    // 0x18223b6d5: mov r9, r14
    r9 = v3721;

    // 0x18223b6d8: xor r9, r8
    r9 = v4662;

    // 0x18223b6df: mov rcx, r9
    rcx = v4673;

    // 0x18223b6e6: mov r10, r9
    r10 = v4673;

    // 0x18223b71f: mov r9, rcx
    r9 = v4753;

    // 0x18223b730: mov rsi, r14
    rsi = v3721;

    // 0x18223b733: xor rsi, rax
    rsi = v4773;

    // 0x18223b73a: mov rcx, rsi
    rcx = v4784;

    // 0x18223b741: mov r8, rsi
    r8 = v4784;

    // 0x18223b748: shr r8, cl
    r8 = v4799;

    // 0x18223b75c: add rbx, r11
    rbx = v4649;

    // 0x18223b75f: mov rax, r8
    rax = v4824;

    // 0x18223b77c: mov r10, qword ptr [rbp - 0x48]
    r10 = v2953;

    // 0x18223b780: mov rdx, r10
    rdx = v4872;

    // 0x18223b783: xor rdx, rax
    rdx = t18;

    // 0x18223b786: imul rdx, rax
    rdx = t19;

    // 0x18223b78a: mov rcx, rdx
    rcx = v4883;

    // 0x18223b78d: shr rcx, 0x3c
    rcx = t20;

    // 0x18223b791: mov rsi, rdx
    rsi = v4883;

    // 0x18223b794: shr rsi, 0x20
    rsi = t21;

    // 0x18223b798: shr rsi, cl
    rsi = t22;

    // 0x18223b79f: add r8, rbx
    r8 = v4842;

    // 0x18223b7a2: xor rsi, rdx
    rsi = t23;

    // 0x18223b7a5: imul rsi, rax
    rsi = t24;

    // 0x18223b7b3: mov r9, r10
    r9 = v4872;

    // 0x18223b7b6: xor r9, rdx
    r9 = t25;

    // 0x18223b7b9: imul r9, rdx
    r9 = t26;

    // 0x18223b7bd: mov rcx, r9
    rcx = v4946;

    // 0x18223b7c0: shr rcx, 0x3c
    rcx = t27;

    // 0x18223b7c4: mov rax, r9
    rax = v4946;

    // 0x18223b7c7: shr rax, 0x20
    rax = t28;

    // 0x18223b7cb: shr rax, cl
    rax = t29;

    // 0x18223b7ce: xor rax, r9
    rax = t30;

    // 0x18223b7d1: imul rax, rdx
    rax = t31;

    // 0x18223b7d5: xor rax, rsi
    rax = t32;

    // 0x18223b7e2: mov r9, r10
    r9 = v4872;

    // 0x18223b7e5: mov r11, r10
    r11 = v4872;

    // 0x18223b7e8: xor r9, rdx
    r9 = t33;

    // 0x18223b7eb: imul r9, rdx
    r9 = t34;

    // 0x18223b7ef: mov rcx, r9
    rcx = v5006;

    // 0x18223b7f2: shr rcx, 0x3c
    rcx = t35;

    // 0x18223b7f6: mov r10, r9
    r10 = v5006;

    // 0x18223b7f9: shr r10, 0x20
    r10 = t36;

    // 0x18223b7fd: shr r10, cl
    r10 = t37;

    // 0x18223b80a: xor rcx, rax
    rcx = t38;

    // 0x18223b80d: xor r10, r9
    r10 = t39;

    // 0x18223b810: imul r10, rdx
    r10 = t40;

    // 0x18223b814: xor r10, rsi
    r10 = t41;

    // 0x18223b821: xor rdi, r10
    rdi = t42;

    // 0x18223b824: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3595;

    // 0x18223b841: imul r10, rax
    r10 = v5084;

    // 0x18223b845: or rdi, rcx
    rdi = t43;

    // 0x18223b84c: sete al
    rax = t44;

    // 0x18223b84f: and al, dl
    rax = t45;

    // 0x18223b85b: mov r9, r11
    r9 = v4997;

    // 0x18223b85e: mov rbx, r11
    rbx = v4997;

    // 0x18223b861: xor r9, rdx
    r9 = t46;

    // 0x18223b864: imul r9, rdx
    r9 = t47;

    // 0x18223b868: mov rcx, r9
    rcx = v5149;

    // 0x18223b86b: shr rcx, 0x3c
    rcx = t48;

    // 0x18223b86f: mov r11, r9
    r11 = v5149;

    // 0x18223b872: shr r11, 0x20
    r11 = t49;

    // 0x18223b876: shr r11, cl
    r11 = t50;

    // 0x18223b879: xor r11, r9
    r11 = t51;

    // 0x18223b87c: imul r11, rdx
    r11 = t52;

    // 0x18223b880: xor r11, rsi
    r11 = t53;

    // 0x18223b88d: xor rcx, r11
    rcx = t54;

    // 0x18223b899: sete dil
    rdi = t55;

    // 0x18223b89d: movzx eax, al
    rax = t56;

    // 0x18223b8a0: and edi, eax
    rdi = t57;

    // 0x18223b8b0: mov rdx, rbx
    rdx = v5140;

    // 0x18223b8b3: xor rdx, rax
    rdx = t58;

    // 0x18223b8b6: imul rdx, rax
    rdx = t59;

    // 0x18223b8ba: mov rcx, rdx
    rcx = v5254;

    // 0x18223b8bd: shr rcx, 0x3c
    rcx = t60;

    // 0x18223b8c1: mov r9, rdx
    r9 = v5254;

    // 0x18223b8c4: shr r9, 0x20
    r9 = t61;

    // 0x18223b8c8: shr r9, cl
    r9 = t62;

    // 0x18223b8cb: xor r9, rdx
    r9 = t63;

    // 0x18223b8ce: imul r9, rax
    r9 = t64;

    // 0x18223b8d2: xor r9, rsi
    r9 = t65;

    // 0x18223b8dc: mov rax, r9
    rax = v5294;

    // 0x18223b8df: sub rax, r8
    rax = t66;

    // 0x18223b8e2: sub rax, r10
    rax = t67;

    // 0x18223b8ef: add rsi, rax
    rsi = t68;

    // 0x18223b8fc: mov rdx, r14
    rdx = v3721;

    // 0x18223b8ff: xor rdx, rax
    rdx = v5340;

    // 0x18223b906: mov rcx, rdx
    rcx = v5351;

    // 0x18223b90d: mov r11, rdx
    r11 = v5351;

    // 0x18223b921: mov r12, r14
    r12 = v3721;

    // 0x18223b924: mov r13, r14
    r13 = v3721;

    // 0x18223b927: xor r12, r9
    r12 = v5380;

    // 0x18223b92e: mov rcx, r12
    rcx = v5393;

    // 0x18223b935: mov rbx, r12
    rbx = v5393;

    // 0x18223b967: mov r9, r14
    r9 = v3721;

    // 0x18223b96a: xor r9, rax
    r9 = v5460;

    // 0x18223b971: mov rcx, r9
    rcx = v5471;

    // 0x18223b978: mov rbx, r9
    rbx = v5471;

    // 0x18223b999: imul rsi, rdi
    rsi = t69;

    // 0x18223b99d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3698;

    // 0x18223b9a6: lea r9, [r10 + rsi]
    r9 = t70;

    // 0x18223b9aa: add r9, r8
    r9 = t71;

    // 0x18223b9b7: sub rax, r9
    rax = t72;

    // 0x18223b9c1: imul rax, rbx
    rax = v5554;

    // 0x18223b9d8: xor r14, rbx
    r14 = v5595;

    // 0x18223b9df: mov rcx, r14
    rcx = v5604;

    // 0x18223b9e6: mov r12, r14
    r12 = v5604;

    // 0x18223ba13: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4004;

    // 0x18223ba2c: xor r13, rdi
    r13 = v5687;

    // 0x18223ba33: mov rcx, r13
    rcx = v5696;

    // 0x18223ba3a: mov r14, r13
    r14 = v5696;

    // 0x18223ba3d: mov r12, r13
    r12 = v5696;

    // 0x18223ba4c: mov r13, rbx
    r13 = v5729;

    // 0x18223ba59: mov rcx, r14
    rcx = v5749;

    // 0x18223ba62: sub rcx, rsi
    rcx = t73;

    // 0x18223ba65: sub rcx, rax
    rcx = t74;

    // 0x18223ba72: add rdx, rcx
    rdx = t75;

    // 0x18223ba75: add r9, qword ptr [rbp - 0x68]
    r9 = t76;

    // 0x18223ba79: add r9, rax
    r9 = t77;

    // 0x18223ba86: add rax, r9
    rax = t78;

    // 0x18223ba91: add rax, rdx
    rax = v5818;

    // 0x18223baa5: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2966;

    // 0x18223baaf: mov rax, r9
    rax = v5871;

    // 0x18223bab2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2807;

    // 0x18223bab9: sub rax, rcx
    rax = t79;

    // 0x18223bac6: add rsi, rax
    rsi = t80;

    // 0x18223bac9: mov rax, qword ptr [rbp - 0x58]
    rax = v4753;

    // 0x18223bacd: or rax, qword ptr [rbp - 0x60]
    rax = v4621;

    // 0x18223bad1: imul rsi, rax
    rsi = v5893;

    // 0x18223bad5: mov r11, rax
    r11 = v5903;

    // 0x18223bae8: mov rax, rdx
    rax = v5925;

    // 0x18223baeb: sub rax, rcx
    rax = t81;

    // 0x18223baee: sub rax, rsi
    rax = t82;

    // 0x18223bafb: add rdi, rax
    rdi = t83;

    // 0x18223bafe: mov r8, qword ptr [rbp - 0x10]
    r8 = v5225;

    // 0x18223bb02: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5092;

    // 0x18223bb06: or r8, rbx
    r8 = t84;

    // 0x18223bb09: imul rdi, r8
    rdi = t85;

    // 0x18223bb0d: add rdi, rsi
    rdi = t86;

    // 0x18223bb10: add rcx, rdi
    rcx = t87;

    // 0x18223bb13: or r13, qword ptr [rbp - 0x40]
    r13 = v5562;

    // 0x18223bb17: neg rdi
    rdi = t88;

    // 0x18223bb1a: imul rdi, r13
    rdi = v5999;

    // 0x18223bb1e: add rdi, rcx
    rdi = t89;

    // 0x18223bb48: mov rax, qword ptr [rbp - 0x50]
    rax = v2820;

    // 0x18223bb5f: imul rsi, r11
    rsi = v6068;

    // 0x18223bb63: mov r10, qword ptr [rbp - 0x18]
    r10 = v2940;

    // 0x18223bb67: sub r10, rax
    r10 = t90;

    // 0x18223bb6a: sub r10, rsi
    r10 = t91;

    // 0x18223bb6d: imul r10, r8
    r10 = t92;

    // 0x18223bb71: add r10, rsi
    r10 = t93;

    // 0x18223bb74: add rax, r10
    rax = t94;

    // 0x18223bb77: neg r10
    r10 = t95;

    // 0x18223bb7a: imul r10, r13
    r10 = v6118;

    // 0x18223bb7e: add r10, rax
    r10 = t96;

    // 0x18223bba5: mov rsi, r12
    rsi = v6158;

    // 0x18223bba8: mov r15, qword ptr [rbp - 0x110]
    r15 = v2833;

    // 0x18223bbaf: sub rsi, r15
    rsi = t97;

    // 0x18223bbb2: imul rsi, r11
    rsi = v6187;

    // 0x18223bbb6: mov r10, rcx
    r10 = v6175;

    // 0x18223bbb9: sub r10, r15
    r10 = t98;

    // 0x18223bbbc: sub r10, rsi
    r10 = t99;

    // 0x18223bbbf: imul r10, rbx
    r10 = v6209;

    // 0x18223bbc3: add r10, rsi
    r10 = t100;

    // 0x18223bbc6: add r15, r10
    r15 = t101;

    // 0x18223bbc9: mov rsi, r13
    rsi = v5992;

    // 0x18223bbcc: or rsi, qword ptr [rbp - 0x10]
    rsi = t102;

    // 0x18223bbd0: neg r10
    r10 = t103;

    // 0x18223bbd3: imul r10, rsi
    r10 = t104;

    // 0x18223bbd7: add r10, r15
    r10 = t105;

    // 0x18223bbda: mov rax, qword ptr [rbp - 0x70]
    rax = v5672;

    // 0x18223bbde: sub r12, rax
    r12 = v6158;

    // 0x18223bbe1: imul r12, r11
    r12 = v6268;

    // 0x18223bbe9: sub rcx, rax
    rcx = v6175;

    // 0x18223bbef: imul rcx, r8
    rcx = t106;

    // 0x18223bbf3: add rcx, r12
    rcx = t107;

    // 0x18223bbf6: add rax, rcx
    rax = v6311;

    // 0x18223bbf9: neg rcx
    rcx = t108;

    // 0x18223bbfc: imul rcx, r13
    rcx = v6327;

    // 0x18223bc00: add rcx, rax
    rcx = t109;

    // 0x18223bc03: mov rax, qword ptr [rbp - 0xf0]
    rax = v3420;

    // 0x18223bc1d: imul rbx, r11
    rbx = v6359;

    // 0x18223bc31: mov rax, qword ptr [rbp - 0xf8]
    rax = v3457;

    // 0x18223bc42: imul rsi, r8
    rsi = t110;

    // 0x18223bc46: sub rax, rsi
    rax = t111;

    // 0x18223bc49: add rbx, rsi
    rbx = t112;

    // 0x18223bc4c: imul rax, r13
    rax = v6419;

    // 0x18223bc50: add rbx, rax
    rbx = t113;

    // 0x18223bc5a: mov al, byte ptr [rbp - 2]
    rax = t114;

    // 0x18223bc5f: mov sil, byte ptr [rbp - 3]
    rsi = t115;

    // 0x18223bc6c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3897;

    // 0x18223bc73: mov r11, qword ptr [rbp - 0x48]
    r11 = v2953;

    // 0x18223bc77: sub r9, r11
    r9 = t116;

    // 0x18223bc7a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5198;

    // 0x18223bc7e: or rdx, qword ptr [rbp - 0x80]
    rdx = t117;

    // 0x18223bc82: setne dl
    rdx = t118;

    // 0x18223bc85: mov r12, qword ptr [rbp - 0x90]
    r12 = v4729;

    // 0x18223bc93: or dl, al
    rdx = t118;

    // 0x18223bc95: and dl, r15b
    rdx = t119;

    // 0x18223bc9f: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2792;

    // 0x18223bca6: mov r15, qword ptr [rbp - 0x28]
    r15 = v5841;

    // 0x18223bcb3: mov rax, qword ptr [rbp - 0x18]
    rax = v6130;

    // 0x18223bcce: setne al
    rax = t120;

    // 0x18223bcd1: or al, sil
    rax = t120;

    // 0x18223bcd7: movzx ecx, dl
    rcx = t121;

    // 0x18223bcda: and ecx, eax
    rcx = t122;

    // 0x18223bcdc: or rcx, r13
    rcx = t123;

    // 0x18223bcdf: imul rcx, r9
    rcx = t124;

    // 0x18223bce3: add rcx, r11
    rcx = t125;

    // 0x18223bcee: or r8, qword ptr [rbp - 0x20]
    r8 = t126;

    // 0x18223bcf2: imul r8, qword ptr [rbp - 0xe0]
    r8 = t127;

    // 0x18223bcfa: mov rax, qword ptr [rbp - 0xd0]
    rax = v3781;

    // 0x18223bd01: sub rax, r8
    rax = t128;

    // 0x18223bd04: imul rax, r13
    rax = v6669;

    // 0x18223bd08: add r8, qword ptr [rbp - 0xd8]
    r8 = t129;

    // 0x18223bd0f: add r8, rax
    r8 = t130;

    // 0x18223bd1a: mov rax, qword ptr [rbp - 0x98]
    rax = v4824;

    // 0x18223bd24: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2794;

    // 0x18223bd38: mov r9, qword ptr [rbp - 0x10]
    r9 = v5225;

    // 0x18223bd3c: imul rcx, r9
    rcx = t131;

    // 0x18223bd40: sub r14, rcx
    r14 = t132;

    // 0x18223bd4d: add rdx, r14
    rdx = t133;

    // 0x18223bd50: add rcx, rax
    rcx = t134;

    // 0x18223bd5d: add rax, rcx
    rax = t135;

    // 0x18223bd60: mov r11, qword ptr [rbp - 0x30]
    r11 = v5729;

    // 0x18223bd68: add rax, rdx
    rax = v6772;

    // 0x18223bda4: add rax, qword ptr [rbp - 0x88]
    rax = t136;

    // 0x18223bdbd: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4415;

    // 0x18223bde0: add rcx, rdx
    rcx = v6874;

    // 0x18223bde3: imul rcx, qword ptr [rbp - 0x60]
    rcx = v6876;

    // 0x18223bdfd: sub rdx, rsi
    rdx = v6888;

    // 0x18223be0d: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6920;

    // 0x18223be22: imul r8, r9
    r8 = t137;

    // 0x18223be26: sub rdx, r8
    rdx = t138;

    // 0x18223be33: add r9, rdx
    r9 = t139;

    // 0x18223be36: imul r9, qword ptr [rbp - 0x40]
    r9 = v6964;

    // 0x18223be3b: sub rdx, r9
    rdx = t140;

    // 0x18223be48: add r10, rdx
    r10 = t141;

    // 0x18223be4f: add rax, qword ptr [rbp - 0x108]
    rax = v2992;

    // 0x18223be59: add rax, rsi
    rax = v7006;

    // 0x18223be5f: add rax, r8
    rax = t142;

    // 0x18223be62: add rax, r9
    rax = t143;

    // 0x18223be65: add rax, r10
    rax = v7038;

    // 0x18223be72: add rcx, rax
    rcx = t144;

    // 0x18223be75: add rcx, r15
    rcx = t145;

    // 0x18223be7f: pop rbp
    rbp = v2057;

    // 0x18221e2fb: mov rsp, r12
    rsp = v6531;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6011;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6557;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6258;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6339;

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
    rcx = v6439;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6637;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6689;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7152;

    // 0x18005c632: mov rsi, rdx
    rsi = v7106;

    // 0x18005c635: imul rsi, r11
    rsi = t146;

    // 0x18005c639: mov rax, rsi
    rax = v7218;

    // 0x18005c63c: shr rax, 0x20
    rax = t147;

    // 0x18005c640: mov rcx, rsi
    rcx = v7218;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t148;

    // 0x18005c647: shr rax, cl
    rax = t149;

    // 0x18005c64a: xor rax, rsi
    rax = t150;

    // 0x18005c64d: imul rax, r11
    rax = t151;

    // 0x18005c651: xor rax, rdx
    rax = t152;

    // 0x18005c65e: imul rdx, rax
    rdx = t153;

    // 0x18005c66c: xor rcx, rdx
    rcx = t154;

    // 0x18005c67e: imul rax, rdx
    rax = t155;

    // 0x18005c68c: xor rsi, rax
    rsi = t156;

    // 0x18005c68f: mov r11, rcx
    r11 = v7273;

    // 0x18005c697: mov rax, r11
    rax = v7303;

    // 0x18005c69a: mul r10
    rax = t157;
    rdx = t158;

    // 0x18005c69d: div r8
    rax = t159;
    rdx = t160;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t161;
    *(uint8_t*)0x7fff001fee4e = t162;
    *(uint8_t*)0x7fff001fee4d = t163;
    *(uint8_t*)0x7fff001fee4c = t164;
    *(uint8_t*)0x7fff001fee4b = t165;
    *(uint8_t*)0x7fff001fee4a = t166;
    *(uint8_t*)0x7fff001fee49 = t167;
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
    *(uint8_t*)0x7fff001fee6f = t168;
    *(uint8_t*)0x7fff001fee6e = t169;
    *(uint8_t*)0x7fff001fee6d = t170;
    *(uint8_t*)0x7fff001fee6c = t171;
    *(uint8_t*)0x7fff001fee6b = t172;
    *(uint8_t*)0x7fff001fee6a = t173;
    *(uint8_t*)0x7fff001fee69 = t174;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t175;
    *(uint8_t*)0x7fff001fee76 = t176;
    *(uint8_t*)0x7fff001fee75 = t177;
    *(uint8_t*)0x7fff001fee74 = t178;
    *(uint8_t*)0x7fff001fee73 = t179;
    *(uint8_t*)0x7fff001fee72 = t180;
    *(uint8_t*)0x7fff001fee71 = t181;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t182;
    *(uint8_t*)0x7fff001fee7e = t183;
    *(uint8_t*)0x7fff001fee7d = t184;
    *(uint8_t*)0x7fff001fee7c = t185;
    *(uint8_t*)0x7fff001fee7b = t186;
    *(uint8_t*)0x7fff001fee7a = t187;
    *(uint8_t*)0x7fff001fee79 = t188;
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
    *(uint8_t*)0x7fff001fee97 = t189;
    *(uint8_t*)0x7fff001fee96 = t190;
    *(uint8_t*)0x7fff001fee95 = t191;
    *(uint8_t*)0x7fff001fee94 = t192;
    *(uint8_t*)0x7fff001fee93 = t193;
    *(uint8_t*)0x7fff001fee92 = t194;
    *(uint8_t*)0x7fff001fee91 = t195;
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
    *(uint8_t*)0x7fff001feeaf = t196;
    *(uint8_t*)0x7fff001feeae = t197;
    *(uint8_t*)0x7fff001feead = t198;
    *(uint8_t*)0x7fff001feeac = t199;
    *(uint8_t*)0x7fff001feeab = t200;
    *(uint8_t*)0x7fff001feeaa = t201;
    *(uint8_t*)0x7fff001feea9 = t202;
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
    *(uint8_t*)0x7fff001fef1f = t203;
    *(uint8_t*)0x7fff001fef1e = t204;
    *(uint8_t*)0x7fff001fef1d = t205;
    *(uint8_t*)0x7fff001fef1c = t206;
    *(uint8_t*)0x7fff001fef1b = t207;
    *(uint8_t*)0x7fff001fef1a = t208;
    *(uint8_t*)0x7fff001fef19 = t209;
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
    *(uint8_t*)0x7fff001fef5f = t210;
    *(uint8_t*)0x7fff001fef5e = t211;
    *(uint8_t*)0x7fff001fef5d = t212;
    *(uint8_t*)0x7fff001fef5c = t213;
    *(uint8_t*)0x7fff001fef5b = t214;
    *(uint8_t*)0x7fff001fef5a = t215;
    *(uint8_t*)0x7fff001fef59 = t216;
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
    *(uint8_t*)0x7fff001fef77 = t217;
    *(uint8_t*)0x7fff001fef76 = t218;
    *(uint8_t*)0x7fff001fef75 = t219;
    *(uint8_t*)0x7fff001fef74 = t220;
    *(uint8_t*)0x7fff001fef73 = t221;
    *(uint8_t*)0x7fff001fef72 = t222;
    *(uint8_t*)0x7fff001fef71 = t223;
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
    *(uint8_t*)0x7fff001fefa7 = t224;
    *(uint8_t*)0x7fff001fefa6 = t225;
    *(uint8_t*)0x7fff001fefa5 = t226;
    *(uint8_t*)0x7fff001fefa4 = t227;
    *(uint8_t*)0x7fff001fefa3 = t228;
    *(uint8_t*)0x7fff001fefa2 = t229;
    *(uint8_t*)0x7fff001fefa1 = t230;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t231;
    *(uint8_t*)0x7fff001fefae = t232;
    *(uint8_t*)0x7fff001fefad = t233;
    *(uint8_t*)0x7fff001fefac = t234;
    *(uint8_t*)0x7fff001fefab = t235;
    *(uint8_t*)0x7fff001fefaa = t236;
    *(uint8_t*)0x7fff001fefa9 = t237;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t161;
    *(uint8_t*)0x7fff001fee26 = t162;
    *(uint8_t*)0x7fff001fee25 = t163;
    *(uint8_t*)0x7fff001fee24 = t164;
    *(uint8_t*)0x7fff001fee23 = t165;
    *(uint8_t*)0x7fff001fee22 = t166;
    *(uint8_t*)0x7fff001fee21 = t167;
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

    // 0x18221bb54: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822d522d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822d523e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18223b07a: push rbp
    *(uint8_t*)0x7fff001fee37 = t217;
    *(uint8_t*)0x7fff001fee36 = t218;
    *(uint8_t*)0x7fff001fee35 = t219;
    *(uint8_t*)0x7fff001fee34 = t220;
    *(uint8_t*)0x7fff001fee33 = t221;
    *(uint8_t*)0x7fff001fee32 = t222;
    *(uint8_t*)0x7fff001fee31 = t223;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18223b08c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xf7;
    *(uint8_t*)0x7fff001fedce = 0x9e;
    *(uint8_t*)0x7fff001fedcd = 0x3a;
    *(uint8_t*)0x7fff001fedcc = 0x1f;
    *(uint8_t*)0x7fff001fedcb = 0xbd;
    *(uint8_t*)0x7fff001fedca = 0xbc;
    *(uint8_t*)0x7fff001fedc9 = 0xf6;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x18223b095: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t238;
    *(uint8_t*)0x7fff001fed76 = t239;
    *(uint8_t*)0x7fff001fed75 = t240;
    *(uint8_t*)0x7fff001fed74 = t241;
    *(uint8_t*)0x7fff001fed73 = t242;
    *(uint8_t*)0x7fff001fed72 = t243;
    *(uint8_t*)0x7fff001fed71 = t244;
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x18223b0a1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v2820;

    // 0x18223b0aa: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t245;
    *(uint8_t*)0x7fff001fed26 = t246;
    *(uint8_t*)0x7fff001fed25 = t247;
    *(uint8_t*)0x7fff001fed24 = t248;
    *(uint8_t*)0x7fff001fed23 = t249;
    *(uint8_t*)0x7fff001fed22 = t250;
    *(uint8_t*)0x7fff001fed21 = t251;
    *(uint64_t*)0x7fff001fed20 = v2833;

    // 0x18223b0d0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x123cd7dd047a26fe;

    // 0x18223b0e9: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x69ea11a2b678d1c6;

    // 0x18223b0fa: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x69ea11a2b678d1c5;

    // 0x18223b100: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18223b110: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x18223b11e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t252;
    *(uint8_t*)0x7fff001fee1e = t253;
    *(uint8_t*)0x7fff001fee1d = t254;
    *(uint8_t*)0x7fff001fee1c = t255;
    *(uint8_t*)0x7fff001fee1b = t256;
    *(uint8_t*)0x7fff001fee1a = t257;
    *(uint8_t*)0x7fff001fee19 = t258;
    *(uint64_t*)0x7fff001fee18 = v2940;

    // 0x18223b129: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t259;
    *(uint8_t*)0x7fff001fedee = t260;
    *(uint8_t*)0x7fff001feded = t261;
    *(uint8_t*)0x7fff001fedec = t262;
    *(uint8_t*)0x7fff001fedeb = t263;
    *(uint8_t*)0x7fff001fedea = t264;
    *(uint8_t*)0x7fff001fede9 = t265;
    *(uint64_t*)0x7fff001fede8 = v2953;

    // 0x18223b134: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2966;

    // 0x18223b142: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2979;

    // 0x18223b169: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223b199: cmp r9, r11
    *(bytes<0>*)<sym> = v3057;

    // 0x18223b1f4: mov qword ptr [rdx + r8], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3c;
    *(uint64_t*)0x18 = v3197;

    // 0x18223b240: mov qword ptr [rdx + rsi], r8
    *(uint8_t*)0x7 = 0xc6;
    *(uint8_t*)0x6 = 0xf6;
    *(uint8_t*)0x5 = 0xc8;
    *(uint8_t*)0x4 = 0xae;
    *(uint8_t*)0x3 = 0xeb;
    *(uint8_t*)0x2 = 0x28;
    *(uint8_t*)0x1 = 0x8;
    *(uint64_t*)0x0 = v3270;

    // 0x18223b28e: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xbd;
    *(uint64_t*)0x7fff001fed28 = v2992;

    // 0x18223b2ac: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xab;
    *(uint8_t*)0x7fff001fed46 = 0xe1;
    *(uint8_t*)0x7fff001fed45 = 0x36;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x6e;
    *(uint8_t*)0x7fff001fed42 = 0x4;
    *(uint8_t*)0x7fff001fed41 = 0xd9;
    *(uint64_t*)0x7fff001fed40 = v3420;

    // 0x18223b2d0: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x18;
    *(uint8_t*)0x7fff001fed3e = 0x47;
    *(uint8_t*)0x7fff001fed3d = 0x81;
    *(uint8_t*)0x7fff001fed3c = 0x9b;
    *(uint8_t*)0x7fff001fed3b = 0x18;
    *(uint8_t*)0x7fff001fed3a = 0x87;
    *(uint8_t*)0x7fff001fed39 = 0x30;
    *(uint64_t*)0x7fff001fed38 = v3457;

    // 0x18223b2eb: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xe7;
    *(uint8_t*)0x7fff001fed36 = 0xb8;
    *(uint8_t*)0x7fff001fed35 = 0x7e;
    *(uint8_t*)0x7fff001fed34 = 0x65;
    *(uint8_t*)0x7fff001fed33 = 0x20;
    *(uint8_t*)0x7fff001fed32 = 0xba;
    *(uint8_t*)0x7fff001fed31 = 0x3;
    *(uint64_t*)0x7fff001fed30 = v3484;

    // 0x18223b2ff: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x1821d3cb7 = 0x0;
    *(uint8_t*)0x1821d3cb6 = 0x0;
    *(uint8_t*)0x1821d3cb5 = 0x0;
    *(uint8_t*)0x1821d3cb4 = 0x0;
    *(uint8_t*)0x1821d3cb3 = 0x39;
    *(uint8_t*)0x1821d3cb2 = 0x41;
    *(uint8_t*)0x1821d3cb1 = 0x33;
    *(uint64_t*)0x1821d3cb0 = v3503;

    // 0x18223b33b: cmp r15, r9
    *(bytes<0>*)<sym> = 0x3dfbc05114c93cb3;

    // 0x18223b33e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18223b34e: cmp r15, r9
    *(bytes<0>*)<sym> = 0x3dfbc05114c93cb4;

    // 0x18223b354: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3595;

    // 0x18223b3d0: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x54;
    *(uint8_t*)0x7fff001fed56 = 0xc9;
    *(uint8_t*)0x7fff001fed55 = 0x72;
    *(uint8_t*)0x7fff001fed54 = 0x22;
    *(uint8_t*)0x7fff001fed53 = 0xc;
    *(uint8_t*)0x7fff001fed52 = 0x59;
    *(uint8_t*)0x7fff001fed51 = 0xe9;
    *(uint64_t*)0x7fff001fed50 = v3735;

    // 0x18223b3f8: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t266;
    *(uint8_t*)0x7fff001fed66 = t267;
    *(uint8_t*)0x7fff001fed65 = t268;
    *(uint8_t*)0x7fff001fed64 = t269;
    *(uint8_t*)0x7fff001fed63 = t270;
    *(uint8_t*)0x7fff001fed62 = t271;
    *(uint8_t*)0x7fff001fed61 = t272;
    *(uint64_t*)0x7fff001fed60 = v3781;

    // 0x18223b40c: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0xab;
    *(uint8_t*)0x7fff001fed5e = 0x36;
    *(uint8_t*)0x7fff001fed5d = 0x8d;
    *(uint8_t*)0x7fff001fed5c = 0xdd;
    *(uint8_t*)0x7fff001fed5b = 0xf3;
    *(uint8_t*)0x7fff001fed5a = 0xa6;
    *(uint8_t*)0x7fff001fed59 = 0x16;
    *(uint64_t*)0x7fff001fed58 = v3802;

    // 0x18223b427: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3698;

    // 0x18223b43b: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x1821d3cbf = t273;
    *(uint8_t*)0x1821d3cbe = t274;
    *(uint8_t*)0x1821d3cbd = t275;
    *(uint8_t*)0x1821d3cbc = t276;
    *(uint8_t*)0x1821d3cbb = t277;
    *(uint8_t*)0x1821d3cba = t278;
    *(uint8_t*)0x1821d3cb9 = t279;
    *(uint64_t*)0x1821d3cb8 = v3862;

    // 0x18223b44d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xc6;
    *(uint8_t*)0x7fff001fed6e = 0xf6;
    *(uint8_t*)0x7fff001fed6d = 0xc8;
    *(uint8_t*)0x7fff001fed6c = 0xae;
    *(uint8_t*)0x7fff001fed6b = 0xeb;
    *(uint8_t*)0x7fff001fed6a = 0x28;
    *(uint8_t*)0x7fff001fed69 = 0x8;
    *(uint64_t*)0x7fff001fed68 = v3897;

    // 0x18223b4a5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t280;
    *(uint8_t*)0x7fff001fee06 = t281;
    *(uint8_t*)0x7fff001fee05 = t282;
    *(uint8_t*)0x7fff001fee04 = t283;
    *(uint8_t*)0x7fff001fee03 = t284;
    *(uint8_t*)0x7fff001fee02 = t285;
    *(uint8_t*)0x7fff001fee01 = t286;
    *(uint64_t*)0x7fff001fee00 = v4004;

    // 0x18223b5d4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x49efb1f93f70be41;

    // 0x18223b605: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4415;

    // 0x18223b64f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x49;
    *(uint8_t*)0x7fff001fed96 = 0x3;
    *(uint8_t*)0x7fff001fed95 = 0x90;
    *(uint8_t*)0x7fff001fed94 = 0x77;
    *(uint8_t*)0x7fff001fed93 = 0x7d;
    *(uint8_t*)0x7fff001fed92 = 0xe2;
    *(uint8_t*)0x7fff001fed91 = 0x57;
    *(uint64_t*)0x7fff001fed90 = v4504;

    // 0x18223b695: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x91;
    *(uint8_t*)0x7fff001fed8e = 0xb6;
    *(uint8_t*)0x7fff001fed8d = 0xf3;
    *(uint8_t*)0x7fff001fed8c = 0x69;
    *(uint8_t*)0x7fff001fed8b = 0x94;
    *(uint8_t*)0x7fff001fed8a = 0x89;
    *(uint8_t*)0x7fff001fed89 = 0x4b;
    *(uint64_t*)0x7fff001fed88 = v4582;

    // 0x18223b6a6: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xd0;

    // 0x18223b6af: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4621;

    // 0x18223b70a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xc4;
    *(uint8_t*)0x7fff001feda6 = 0xe;
    *(uint8_t*)0x7fff001feda5 = 0x34;
    *(uint8_t*)0x7fff001feda4 = 0x58;
    *(uint8_t*)0x7fff001feda3 = 0xa0;
    *(uint8_t*)0x7fff001feda2 = 0x34;
    *(uint8_t*)0x7fff001feda1 = 0x1d;
    *(uint64_t*)0x7fff001feda0 = v4729;

    // 0x18223b722: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4753;

    // 0x18223b755: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xe2;
    *(uint8_t*)0x7fff001fed9e = 0x8;
    *(uint8_t*)0x7fff001fed9d = 0x97;
    *(uint8_t*)0x7fff001fed9c = 0xa0;
    *(uint8_t*)0x7fff001fed9b = 0xe;
    *(uint8_t*)0x7fff001fed9a = 0x4d;
    *(uint8_t*)0x7fff001fed99 = 0xd0;
    *(uint64_t*)0x7fff001fed98 = v4824;

    // 0x18223b83d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5092;

    // 0x18223b848: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t287;
    *(uint8_t*)0x7fff001fedb6 = t288;
    *(uint8_t*)0x7fff001fedb5 = t289;
    *(uint8_t*)0x7fff001fedb4 = t290;
    *(uint8_t*)0x7fff001fedb3 = t291;
    *(uint8_t*)0x7fff001fedb2 = t292;
    *(uint8_t*)0x7fff001fedb1 = t293;
    *(uint64_t*)0x7fff001fedb0 = v5109;

    // 0x18223b890: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t294;
    *(uint8_t*)0x7fff001fedbe = t295;
    *(uint8_t*)0x7fff001fedbd = t296;
    *(uint8_t*)0x7fff001fedbc = t297;
    *(uint8_t*)0x7fff001fedbb = t298;
    *(uint8_t*)0x7fff001fedba = t299;
    *(uint8_t*)0x7fff001fedb9 = t300;
    *(uint64_t*)0x7fff001fedb8 = v5198;

    // 0x18223b89d: movzx eax, al
    *(bytes<0>*)<sym> = t301;
    *(bytes<0>*)<sym> = t302;

    // 0x18223b8a0: and edi, eax
    *(bytes<0>*)<sym> = t303;

    // 0x18223b8a2: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t304;
    *(uint8_t*)0x7fff001fee26 = t305;
    *(uint8_t*)0x7fff001fee25 = t306;
    *(uint8_t*)0x7fff001fee24 = t307;
    *(uint8_t*)0x7fff001fee23 = t308;
    *(uint8_t*)0x7fff001fee22 = t309;
    *(uint8_t*)0x7fff001fee21 = t310;
    *(uint64_t*)0x7fff001fee20 = v5225;

    // 0x18223b8d5: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t311;
    *(uint8_t*)0x7fff001fedae = t312;
    *(uint8_t*)0x7fff001fedad = t313;
    *(uint8_t*)0x7fff001fedac = t314;
    *(uint8_t*)0x7fff001fedab = t315;
    *(uint8_t*)0x7fff001fedaa = t316;
    *(uint8_t*)0x7fff001feda9 = t317;
    *(uint64_t*)0x7fff001feda8 = v5294;

    // 0x18223b9bd: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5562;

    // 0x18223ba06: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd05f2c956bd03f30;

    // 0x18223ba1b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5672;

    // 0x18223ba89: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5729;

    // 0x18223ba94: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t318;
    *(uint8_t*)0x7fff001fee0e = t319;
    *(uint8_t*)0x7fff001fee0d = t320;
    *(uint8_t*)0x7fff001fee0c = t321;
    *(uint8_t*)0x7fff001fee0b = t322;
    *(uint8_t*)0x7fff001fee0a = t323;
    *(uint8_t*)0x7fff001fee09 = t324;
    *(uint64_t*)0x7fff001fee08 = v5841;

    // 0x18223bb81: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t325;
    *(uint8_t*)0x7fff001fee1e = t326;
    *(uint8_t*)0x7fff001fee1d = t327;
    *(uint8_t*)0x7fff001fee1c = t328;
    *(uint8_t*)0x7fff001fee1b = t329;
    *(uint8_t*)0x7fff001fee1a = t330;
    *(uint8_t*)0x7fff001fee19 = t331;
    *(uint64_t*)0x7fff001fee18 = v6130;

    // 0x18223bbe5: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5914;

    // 0x18223bcaa: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t332;
    *(uint8_t*)0x7fff001fee46 = t333;
    *(uint8_t*)0x7fff001fee45 = t334;
    *(uint8_t*)0x7fff001fee44 = t335;
    *(uint8_t*)0x7fff001fee43 = t336;
    *(uint8_t*)0x7fff001fee42 = t337;
    *(uint8_t*)0x7fff001fee41 = t338;
    *(uint64_t*)0x7fff001fee40 = v6533;

    // 0x18223bcae: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
    *(uint64_t*)0x7fff001fee48 = v6011;

    // 0x18223bcb7: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t346;
    *(uint8_t*)0x7fff001fee76 = t347;
    *(uint8_t*)0x7fff001fee75 = t348;
    *(uint8_t*)0x7fff001fee74 = t349;
    *(uint8_t*)0x7fff001fee73 = t350;
    *(uint8_t*)0x7fff001fee72 = t351;
    *(uint8_t*)0x7fff001fee71 = t352;
    *(uint64_t*)0x7fff001fee70 = v6557;

    // 0x18223bcbc: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t353;
    *(uint8_t*)0x7fff001fee96 = t354;
    *(uint8_t*)0x7fff001fee95 = t355;
    *(uint8_t*)0x7fff001fee94 = t356;
    *(uint8_t*)0x7fff001fee93 = t357;
    *(uint8_t*)0x7fff001fee92 = t358;
    *(uint8_t*)0x7fff001fee91 = t359;
    *(uint64_t*)0x7fff001fee90 = v6258;

    // 0x18223bcc1: mov qword ptr [r12 + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = t360;
    *(uint8_t*)0x7fff001feeae = t361;
    *(uint8_t*)0x7fff001feead = t362;
    *(uint8_t*)0x7fff001feeac = t363;
    *(uint8_t*)0x7fff001feeab = t364;
    *(uint8_t*)0x7fff001feeaa = t365;
    *(uint8_t*)0x7fff001feea9 = t366;
    *(uint64_t*)0x7fff001feea8 = v6339;

    // 0x18223bcc6: mov qword ptr [r12 + 0x160], rbx
    *(uint8_t*)0x7fff001fefa7 = t367;
    *(uint8_t*)0x7fff001fefa6 = t368;
    *(uint8_t*)0x7fff001fefa5 = t369;
    *(uint8_t*)0x7fff001fefa4 = t370;
    *(uint8_t*)0x7fff001fefa3 = t371;
    *(uint8_t*)0x7fff001fefa2 = t372;
    *(uint8_t*)0x7fff001fefa1 = t373;
    *(uint64_t*)0x7fff001fefa0 = v6439;

    // 0x18223bcd7: movzx ecx, dl
    *(bytes<0>*)<sym> = t374;
    *(bytes<0>*)<sym> = t375;

    // 0x18223bcda: and ecx, eax
    *(bytes<0>*)<sym> = t376;

    // 0x18223bce6: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t377;
    *(uint8_t*)0x7fff001fefae = t378;
    *(uint8_t*)0x7fff001fefad = t379;
    *(uint8_t*)0x7fff001fefac = t380;
    *(uint8_t*)0x7fff001fefab = t381;
    *(uint8_t*)0x7fff001fefaa = t382;
    *(uint8_t*)0x7fff001fefa9 = t383;
    *(uint64_t*)0x7fff001fefa8 = v6637;

    // 0x18223bd12: mov qword ptr [r12 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = t384;
    *(uint8_t*)0x7fff001fefce = t385;
    *(uint8_t*)0x7fff001fefcd = t386;
    *(uint8_t*)0x7fff001fefcc = t387;
    *(uint8_t*)0x7fff001fefcb = t388;
    *(uint8_t*)0x7fff001fefca = t389;
    *(uint8_t*)0x7fff001fefc9 = t390;
    *(uint64_t*)0x7fff001fefc8 = v6689;

    // 0x18223bd6b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t391;
    *(uint8_t*)0x7fff001fefde = t392;
    *(uint8_t*)0x7fff001fefdd = t393;
    *(uint8_t*)0x7fff001fefdc = t394;
    *(uint8_t*)0x7fff001fefdb = t395;
    *(uint8_t*)0x7fff001fefda = t396;
    *(uint8_t*)0x7fff001fefd9 = t397;
    *(uint64_t*)0x7fff001fefd8 = v6786;

    // 0x18223bd7d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6805;

    // 0x18223bd8f: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6818;

    // 0x18223bdab: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t398;
    *(uint8_t*)0x7fff001feff6 = t399;
    *(uint8_t*)0x7fff001feff5 = t400;
    *(uint8_t*)0x7fff001feff4 = t401;
    *(uint8_t*)0x7fff001feff3 = t402;
    *(uint8_t*)0x7fff001feff2 = t403;
    *(uint8_t*)0x7fff001feff1 = t404;
    *(uint64_t*)0x7fff001feff0 = v6841;

    // 0x18221e2fe: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xe3;
    *(uint64_t*)0x7fff001fee38 = 0x18221e303;

    // 0x18221e30b: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xe3;
    *(uint64_t*)0x7fff001feff8 = 0x18221e310;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t405;
    *(uint8_t*)0x7fff001feff6 = t406;
    *(uint8_t*)0x7fff001feff5 = t407;
    *(uint8_t*)0x7fff001feff4 = t408;
    *(uint8_t*)0x7fff001feff3 = t409;
    *(uint8_t*)0x7fff001feff2 = t410;
    *(uint8_t*)0x7fff001feff1 = t411;
    *(uint64_t*)0x7fff001feff0 = v7142;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t412;
    *(uint8_t*)0x7fff001fefee = t413;
    *(uint8_t*)0x7fff001fefed = t414;
    *(uint8_t*)0x7fff001fefec = t415;
    *(uint8_t*)0x7fff001fefeb = t416;
    *(uint8_t*)0x7fff001fefea = t417;
    *(uint8_t*)0x7fff001fefe9 = t418;
    *(uint64_t*)0x7fff001fefe8 = v7132;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t419;
    *(uint8_t*)0x7fff001fefe6 = t420;
    *(uint8_t*)0x7fff001fefe5 = t421;
    *(uint8_t*)0x7fff001fefe4 = t422;
    *(uint8_t*)0x7fff001fefe3 = t423;
    *(uint8_t*)0x7fff001fefe2 = t424;
    *(uint8_t*)0x7fff001fefe1 = t425;
    *(uint64_t*)0x7fff001fefe0 = v7098;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7154;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t426;
```

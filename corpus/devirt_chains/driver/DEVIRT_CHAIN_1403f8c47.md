# Devirtualized pseudocode — chain driver_1403f8c47

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f8c47` |
| seed | `0x40243765c07fc79c` |
| insns_emulated | `4000` |
| expected_insns | `1265` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef498` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1160 |
| raw mem_writes | 6759 |
| stmts after lifting | 7919 |
| constant-only writes before fold | 6995 |
| constant-only writes after fold  | 6995 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 6252 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef49a
```

## CSE common sub-expressions

```
    t1 = (v3802 * v3683)
    t2 = (v3821 & v3819)
    t3 = (0xc + v3804)
    t4 = (v3830 & v3819)
    t5 = (v3839 >> 0x26)
    t6 = zext<?>(v3867)
    t7 = zext<?>(v3870)
    t8 = (v3871 << 0x26)
    t9 = (v3832 - v3886)
   t10 = (v3888 + v3879)
   t11 = (v3906 + v3735)
   t12 = -(v3913)
   t13 = (v3928 + v2808)
   t14 = (v3936 + 0xfffffffffffffe44)
   t15 = (v3952 + v3944)
   t16 = (v4314 - v3886)
   t17 = (v4316 + v3906)
   t18 = (v4332 + v4324)
   t19 = (v4334 + v4360)
   t20 = (v4794 ^ v4790)
   t21 = (v4796 * v4790)
   t22 = (v4807 >> 0x3c)
   t23 = (v4816 >> 0x20)
   t24 = (v4818 >> (zext<64>(extract<7:0>(v4809)) & 0x3f))
   t25 = (v4834 ^ v4832)
   t26 = (v4836 * v4832)
   t27 = (v4847 >> 0x3c)
   t28 = (v4856 >> 0x20)
   t29 = (v4858 >> (zext<64>(extract<7:0>(v4849)) & 0x3f))
   t30 = (v4825 ^ v4803)
   t31 = (v4872 * v4790)
   t32 = (v4865 ^ v4843)
   t33 = (v4883 * v4832)
   t34 = (v4890 ^ v4879)
   t35 = concat(extract<63:8>(v4894), ((v4909 == 0) ? 0x1 : 0x0))
   t36 = (v4919 ^ v4917)
   t37 = (v4921 * v4917)
   t38 = (v4932 >> 0x3c)
   t39 = (v4941 >> 0x20)
   t40 = (v4943 >> (zext<64>(extract<7:0>(v4934)) & 0x3f))
   t41 = (v4950 ^ v4928)
   t42 = (v4957 * v4917)
   t43 = (v4964 ^ v4879)
   t44 = concat(extract<63:8>(v4843), ((v4983 == 0) ? 0x1 : 0x0))
   t45 = (v4993 ^ v4991)
   t46 = (v4995 * v4991)
   t47 = (v5006 >> 0x3c)
   t48 = (v5015 >> 0x20)
   t49 = (v5017 >> (zext<64>(extract<7:0>(v5008)) & 0x3f))
   t50 = (v5024 ^ v5002)
   t51 = (v5031 * v4991)
   t52 = (v5038 ^ v4879)
   t53 = zext<?>(v5049)
   t54 = concat(extract<63:8>(v5050), (((v4983 == 0) ? 0x1 : 0x0) | ((v4909 == 0) ? 0x1 : 0x0)))
   t55 = concat(extract<63:8>(v4894), ((v5067 == 0) ? 0x1 : 0x0))
   t56 = concat(extract<63:8>(v5050), ((((v4983 == 0) ? 0x1 : 0x0) | ((v4909 == 0) ? 0x1 : 0x0)) | ((v5067 == 0) ? 0x1 : 0x0)))
   t57 = concat(extract<63:8>(v5050), 0x0)
   t58 = (v6412 * v6414)
   t59 = (v6420 * v6414)
   t60 = (v6414 - v6426)
   t61 = -(v6482)
   t62 = (v6416 - v6482)
   t63 = (v6422 - v6482)
   t64 = (v6598 & v6426)
   t65 = (v6606 + v6606)
   t66 = (v6621 + v6426)
   t67 = (v6623 - v6613)
   t68 = (v6631 & v6663)
   t69 = (v6672 >> 0x24)
   t70 = (v6681 >> 0x23)
   t71 = zext<?>(v6690)
   t72 = (v6698 >> 0x5)
   t73 = zext<?>(v6715)
   t74 = (v6633 & v6663)
   t75 = zext<?>(v6739)
   t76 = (v6724 - v6643)
   t77 = zext<?>(v6775)
   t78 = (v6776 << 0x24)
   t79 = (v6767 + v6784)
   t80 = (v7058 * v6426)
   t81 = (v7075 * v7071)
   t82 = (v7077 + v7060)
   t83 = (v7089 * v6426)
   t84 = (v7071 * v7056)
   t85 = (v7095 + v7091)
   t86 = (v7139 - v7132)
   t87 = (v7149 + v7141)
   t88 = (v7161 + v7169)
   t89 = (v7428 * v7430)
   t90 = (v7479 + 0x10)
   t91 = (v7481 & v7489)
   t92 = (v7506 * v7461)
   t93 = zext<?>(v7544)
   t94 = (v7545 << 0x26)
   t95 = (v7553 | v7540)
   t96 = (v7569 * v7567)
   t97 = (v7583 * v7461)
   t98 = -(v7461)
   t99 = (v7597 + v7571)
  t100 = (v7658 * v7660)
  t101 = (v7660 - v7461)
  t102 = (v7662 - v7680)
  t103 = (v7842 - v7700)
  t104 = (v7868 + v7860)
  t105 = concat(0xead6e2d68e2b5b, ((v5067 == 0) ? 0x1 : 0x0))
  t106 = concat(0xead6e2d68e2b5b, (((v5067 == 0) ? 0x1 : 0x0) | ((v4983 == 0) ? 0x1 : 0x0)))
  t107 = concat(0xead6e2d68e2b5b, ((((v5067 == 0) ? 0x1 : 0x0) | ((v4983 == 0) ? 0x1 : 0x0)) | ((v4909 == 0) ? 0x1 : 0x0)))
  t108 = (v8050 + v8268)
  t109 = (v8257 & v8270)
  t110 = zext<?>(v8279)
  t111 = (v8455 >> 0x20)
  t112 = (v8268 >> 0x21)
  t113 = zext<?>(v8644)
  t114 = zext<?>(v8660)
  t115 = zext<?>(v8669)
  t116 = extract<63:56>(v2048)
  t117 = extract<55:48>(v2048)
  t118 = extract<47:40>(v2048)
  t119 = extract<39:32>(v2048)
  t120 = extract<31:24>(v2048)
  t121 = extract<23:16>(v2048)
  t122 = extract<15:8>(v2048)
  t123 = extract<63:56>(v2050)
  t124 = extract<55:48>(v2050)
  t125 = extract<47:40>(v2050)
  t126 = extract<39:32>(v2050)
  t127 = extract<31:24>(v2050)
  t128 = extract<23:16>(v2050)
  t129 = extract<15:8>(v2050)
  t130 = extract<63:56>(v2054)
  t131 = extract<55:48>(v2054)
  t132 = extract<47:40>(v2054)
  t133 = extract<39:32>(v2054)
  t134 = extract<31:24>(v2054)
  t135 = extract<23:16>(v2054)
  t136 = extract<15:8>(v2054)
  t137 = extract<63:56>(v2058)
  t138 = extract<55:48>(v2058)
  t139 = extract<47:40>(v2058)
  t140 = extract<39:32>(v2058)
  t141 = extract<31:24>(v2058)
  t142 = extract<23:16>(v2058)
  t143 = extract<15:8>(v2058)
  t144 = extract<63:56>(v2056)
  t145 = extract<55:48>(v2056)
  t146 = extract<47:40>(v2056)
  t147 = extract<39:32>(v2056)
  t148 = extract<31:24>(v2056)
  t149 = extract<23:16>(v2056)
  t150 = extract<15:8>(v2056)
  t151 = extract<63:56>(v2051)
  t152 = extract<55:48>(v2051)
  t153 = extract<47:40>(v2051)
  t154 = extract<39:32>(v2051)
  t155 = extract<31:24>(v2051)
  t156 = extract<23:16>(v2051)
  t157 = extract<15:8>(v2051)
  t158 = extract<63:56>(v2053)
  t159 = extract<55:48>(v2053)
  t160 = extract<47:40>(v2053)
  t161 = extract<39:32>(v2053)
  t162 = extract<31:24>(v2053)
  t163 = extract<23:16>(v2053)
  t164 = extract<15:8>(v2053)
  t165 = extract<63:56>(v2055)
  t166 = extract<55:48>(v2055)
  t167 = extract<47:40>(v2055)
  t168 = extract<39:32>(v2055)
  t169 = extract<31:24>(v2055)
  t170 = extract<23:16>(v2055)
  t171 = extract<15:8>(v2055)
  t172 = extract<63:56>(v2057)
  t173 = extract<55:48>(v2057)
  t174 = extract<47:40>(v2057)
  t175 = extract<39:32>(v2057)
  t176 = extract<31:24>(v2057)
  t177 = extract<23:16>(v2057)
  t178 = extract<15:8>(v2057)
  t179 = extract<63:56>(v2403)
  t180 = extract<55:48>(v2403)
  t181 = extract<47:40>(v2403)
  t182 = extract<39:32>(v2403)
  t183 = extract<31:24>(v2403)
  t184 = extract<23:16>(v2403)
  t185 = extract<15:8>(v2403)
  t186 = extract<63:56>(v2059)
  t187 = extract<55:48>(v2059)
  t188 = extract<47:40>(v2059)
  t189 = extract<39:32>(v2059)
  t190 = extract<31:24>(v2059)
  t191 = extract<23:16>(v2059)
  t192 = extract<15:8>(v2059)
  t193 = extract<63:56>(v2049)
  t194 = extract<55:48>(v2049)
  t195 = extract<47:40>(v2049)
  t196 = extract<39:32>(v2049)
  t197 = extract<31:24>(v2049)
  t198 = extract<23:16>(v2049)
  t199 = extract<15:8>(v2049)
  t200 = extract<63:56>(v3631)
  t201 = extract<55:48>(v3631)
  t202 = extract<47:40>(v3631)
  t203 = extract<39:32>(v3631)
  t204 = extract<31:24>(v3631)
  t205 = extract<23:16>(v3631)
  t206 = extract<15:8>(v3631)
  t207 = extract<63:56>(v3644)
  t208 = extract<55:48>(v3644)
  t209 = extract<47:40>(v3644)
  t210 = extract<39:32>(v3644)
  t211 = extract<31:24>(v3644)
  t212 = extract<23:16>(v3644)
  t213 = extract<15:8>(v3644)
  t214 = extract<63:56>(v3670)
  t215 = extract<55:48>(v3670)
  t216 = extract<47:40>(v3670)
  t217 = extract<39:32>(v3670)
  t218 = extract<31:24>(v3670)
  t219 = extract<23:16>(v3670)
  t220 = extract<15:8>(v3670)
  t221 = extract<63:56>(v3683)
  t222 = extract<55:48>(v3683)
  t223 = extract<47:40>(v3683)
  t224 = extract<39:32>(v3683)
  t225 = extract<31:24>(v3683)
  t226 = extract<23:16>(v3683)
  t227 = extract<15:8>(v3683)
  t228 = extract<63:56>(v3696)
  t229 = extract<55:48>(v3696)
  t230 = extract<47:40>(v3696)
  t231 = extract<39:32>(v3696)
  t232 = extract<31:24>(v3696)
  t233 = extract<23:16>(v3696)
  t234 = extract<15:8>(v3696)
  t235 = extract<63:56>(v3709)
  t236 = extract<55:48>(v3709)
  t237 = extract<47:40>(v3709)
  t238 = extract<39:32>(v3709)
  t239 = extract<31:24>(v3709)
  t240 = extract<23:16>(v3709)
  t241 = extract<15:8>(v3709)
  t242 = extract<63:56>(v3722)
  t243 = extract<55:48>(v3722)
  t244 = extract<47:40>(v3722)
  t245 = extract<39:32>(v3722)
  t246 = extract<31:24>(v3722)
  t247 = extract<23:16>(v3722)
  t248 = extract<15:8>(v3722)
  t249 = extract<63:56>(v3737)
  t250 = extract<55:48>(v3737)
  t251 = extract<47:40>(v3737)
  t252 = extract<39:32>(v3737)
  t253 = extract<31:24>(v3737)
  t254 = extract<23:16>(v3737)
  t255 = extract<15:8>(v3737)
  t256 = extract<63:56>(v3750)
  t257 = extract<55:48>(v3750)
  t258 = extract<47:40>(v3750)
  t259 = extract<39:32>(v3750)
  t260 = extract<31:24>(v3750)
  t261 = extract<23:16>(v3750)
  t262 = extract<15:8>(v3750)
  t263 = extract<63:56>(v3804)
  t264 = extract<55:48>(v3804)
  t265 = extract<47:40>(v3804)
  t266 = extract<39:32>(v3804)
  t267 = extract<31:24>(v3804)
  t268 = extract<23:16>(v3804)
  t269 = extract<15:8>(v3804)
  t270 = extract<63:56>(v3841)
  t271 = extract<55:48>(v3841)
  t272 = extract<47:40>(v3841)
  t273 = extract<39:32>(v3841)
  t274 = extract<31:24>(v3841)
  t275 = extract<23:16>(v3841)
  t276 = extract<15:8>(v3841)
  t277 = (v3832 - v3823)
  t278 = extract<31:0>(v3841)
  t279 = (v3867 + zext<?>(v3861))
  t280 = extract<63:56>(v3735)
  t281 = extract<55:48>(v3735)
  t282 = extract<47:40>(v3735)
  t283 = extract<39:32>(v3735)
  t284 = extract<31:24>(v3735)
  t285 = extract<23:16>(v3735)
  t286 = extract<15:8>(v3735)
  t287 = (v4894 - v4901)
  t288 = ((v4909 == 0) ? 0x1 : 0x0)
  t289 = (v4968 - v4975)
  t290 = ((v4983 == 0) ? 0x1 : 0x0)
  t291 = extract<31:0>(v4985)
  t292 = (v5042 - v5059)
  t293 = ((v5067 == 0) ? 0x1 : 0x0)
  t294 = extract<63:56>(v6575)
  t295 = extract<55:48>(v6575)
  t296 = extract<47:40>(v6575)
  t297 = extract<39:32>(v6575)
  t298 = extract<31:24>(v6575)
  t299 = extract<23:16>(v6575)
  t300 = extract<15:8>(v6575)
  t301 = (extract<31:0>(v6683) & 0x38c883)
  t302 = (extract<31:0>(v6700) - 0x5425c473)
  t303 = (extract<31:0>(v6674) + zext<?>(v6709))
  t304 = (v6665 - v6724)
  t305 = (v6715 - (v6690 + zext<?>(v6733)))
  t306 = (v6739 + 0x1c6441)
  t307 = extract<63:56>(v6853)
  t308 = extract<55:48>(v6853)
  t309 = extract<47:40>(v6853)
  t310 = extract<39:32>(v6853)
  t311 = extract<31:24>(v6853)
  t312 = extract<23:16>(v6853)
  t313 = extract<15:8>(v6853)
  t314 = extract<63:56>(v7016)
  t315 = extract<55:48>(v7016)
  t316 = extract<47:40>(v7016)
  t317 = extract<39:32>(v7016)
  t318 = extract<31:24>(v7016)
  t319 = extract<23:16>(v7016)
  t320 = extract<15:8>(v7016)
  t321 = extract<63:56>(v7111)
  t322 = extract<55:48>(v7111)
  t323 = extract<47:40>(v7111)
  t324 = extract<39:32>(v7111)
  t325 = extract<31:24>(v7111)
  t326 = extract<23:16>(v7111)
  t327 = extract<15:8>(v7111)
  t328 = extract<63:56>(v7173)
  t329 = extract<55:48>(v7173)
  t330 = extract<47:40>(v7173)
  t331 = extract<39:32>(v7173)
  t332 = extract<31:24>(v7173)
  t333 = extract<23:16>(v7173)
  t334 = extract<15:8>(v7173)
  t335 = extract<63:56>(v7413)
  t336 = extract<55:48>(v7413)
  t337 = extract<47:40>(v7413)
  t338 = extract<39:32>(v7413)
  t339 = extract<31:24>(v7413)
  t340 = extract<23:16>(v7413)
  t341 = extract<15:8>(v7413)
  t342 = extract<63:56>(v7440)
  t343 = extract<55:48>(v7440)
  t344 = extract<47:40>(v7440)
  t345 = extract<39:32>(v7440)
  t346 = extract<31:24>(v7440)
  t347 = extract<23:16>(v7440)
  t348 = extract<15:8>(v7440)
  t349 = (v7491 - 0x10)
  t350 = (extract<31:0>(v7542) + zext<?>(v7534))
  t351 = extract<63:56>(v7639)
  t352 = extract<55:48>(v7639)
  t353 = extract<47:40>(v7639)
  t354 = extract<39:32>(v7639)
  t355 = extract<31:24>(v7639)
  t356 = extract<23:16>(v7639)
  t357 = extract<15:8>(v7639)
  t358 = extract<63:56>(v7882)
  t359 = extract<55:48>(v7882)
  t360 = extract<47:40>(v7882)
  t361 = extract<39:32>(v7882)
  t362 = extract<31:24>(v7882)
  t363 = extract<23:16>(v7882)
  t364 = extract<15:8>(v7882)
  t365 = (extract<31:0>(v8270) - 0xb680cd86)
  t366 = (v8272 - v8261)
  t367 = extract<63:56>(v8501)
  t368 = extract<55:48>(v8501)
  t369 = extract<47:40>(v8501)
  t370 = extract<39:32>(v8501)
  t371 = extract<31:24>(v8501)
  t372 = extract<23:16>(v8501)
  t373 = extract<15:8>(v8501)
  t374 = extract<63:56>(v8514)
  t375 = extract<55:48>(v8514)
  t376 = extract<47:40>(v8514)
  t377 = extract<39:32>(v8514)
  t378 = extract<31:24>(v8514)
  t379 = extract<23:16>(v8514)
  t380 = extract<15:8>(v8514)
  t381 = extract<63:56>(v8540)
  t382 = extract<55:48>(v8540)
  t383 = extract<47:40>(v8540)
  t384 = extract<39:32>(v8540)
  t385 = extract<31:24>(v8540)
  t386 = extract<23:16>(v8540)
  t387 = extract<15:8>(v8540)
  t388 = extract<63:56>(v8553)
  t389 = extract<55:48>(v8553)
  t390 = extract<47:40>(v8553)
  t391 = extract<39:32>(v8553)
  t392 = extract<31:24>(v8553)
  t393 = extract<23:16>(v8553)
  t394 = extract<15:8>(v8553)
  t395 = extract<63:56>(v8566)
  t396 = extract<55:48>(v8566)
  t397 = extract<47:40>(v8566)
  t398 = extract<39:32>(v8566)
  t399 = extract<31:24>(v8566)
  t400 = extract<23:16>(v8566)
  t401 = extract<15:8>(v8566)
  t402 = extract<63:56>(v8592)
  t403 = extract<55:48>(v8592)
  t404 = extract<47:40>(v8592)
  t405 = extract<39:32>(v8592)
  t406 = extract<31:24>(v8592)
  t407 = extract<23:16>(v8592)
  t408 = extract<15:8>(v8592)
  t409 = extract<63:56>(v8605)
  t410 = extract<55:48>(v8605)
  t411 = extract<47:40>(v8605)
  t412 = extract<39:32>(v8605)
  t413 = extract<31:24>(v8605)
  t414 = extract<23:16>(v8605)
  t415 = extract<15:8>(v8605)
  t416 = extract<63:56>(v8618)
  t417 = extract<55:48>(v8618)
  t418 = extract<47:40>(v8618)
  t419 = extract<39:32>(v8618)
  t420 = extract<31:24>(v8618)
  t421 = extract<23:16>(v8618)
  t422 = extract<15:8>(v8618)
  t423 = extract<63:56>(v8631)
  t424 = extract<55:48>(v8631)
  t425 = extract<47:40>(v8631)
  t426 = extract<39:32>(v8631)
  t427 = extract<31:24>(v8631)
  t428 = extract<23:16>(v8631)
  t429 = extract<15:8>(v8631)
  t430 = ((0x66bfe810 + extract<31:0>(v8464)) + zext<?>(v8480))
  t431 = (extract<31:0>(v8457) - 0xf7eb8df8)
  t432 = extract<31:0>((v8661 + (v8645 * 0x2)))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140180cb7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c6eefe: mov rbp, rsp
    rbp = v2796;

    // 0x140c6ef08: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140c6ef17: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140c6ef1f: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v2757;

    // 0x140c6ef4f: mov rsi, rcx
    rsi = v2882;

    // 0x140c6ef60: mov rax, rdx
    rax = v2818;

    // 0x140c6ef83: imul rdx, rsi
    rdx = v2928;

    // 0x140c6efab: mov rcx, rsi
    rcx = v2971;

    // 0x140c6efdd: add rdi, rdx
    rdi = v2936;

    // 0x140c6eff2: mov r14, rcx
    r14 = v3061;

    // 0x140c6f001: mov rdx, r8
    rdx = v2831;

    // 0x140c6f004: mov r13, r8
    r13 = v2831;

    // 0x140c6f00a: mov rbx, r8
    rbx = v2831;

    // 0x140c6f01f: mov rsi, r11
    rsi = v3116;

    // 0x140c6f02d: mov rax, r8
    rax = v3129;

    // 0x140c6f03f: add rax, rcx
    rax = v3142;

    // 0x140c6f042: mov r15, rax
    r15 = v3157;

    // 0x140c6f045: add rax, rsi
    rax = v3122;

    // 0x140c6f062: mov r10, rax
    r10 = v3167;

    // 0x140c6f068: add r10, r10
    r10 = v3195;

    // 0x140c6f072: mov r12, rax
    r12 = v3167;

    // 0x140c6f075: add rax, rcx
    rax = v3191;

    // 0x140c6f078: mov r9, rax
    r9 = v3223;

    // 0x140c6f07b: sub rax, r10
    rax = v3223;

    // 0x140c6f0a4: mov r10, rsi
    r10 = v3184;

    // 0x140c6f151: mov r11, qword ptr [rbp - 0x20]
    r11 = v2833;

    // 0x140c6f158: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2673;

    // 0x140c6f15f: mov rcx, qword ptr [rdx + 0xc0]
    rcx = v2390;

    // 0x140c6f188: add rcx, r10
    rcx = v3534;

    // 0x140c6f18b: mov rax, rdx
    rax = v3563;

    // 0x140c6f18e: mov rdx, qword ptr [rdx]
    rdx = v2710;

    // 0x140c6f195: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x140c6f19d: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x140c6f1ad: mov rdx, qword ptr [rax + 0x50]
    rdx = v2054;

    // 0x140c6f1b8: mov rsi, qword ptr [rax + 0x88]
    rsi = v2058;

    // 0x140c6f1c6: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x140c6f1d4: mov rdx, qword ptr [rax + 0xf8]
    rdx = v2053;

    // 0x140c6f1e2: mov rdx, qword ptr [rax + 0x100]
    rdx = v2055;

    // 0x140c6f1ed: mov r8, qword ptr [rax + 0x120]
    r8 = v2057;

    // 0x140c6f1f4: mov rdx, qword ptr [rax + 0x158]
    rdx = v2059;

    // 0x140c6f202: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x140c6f210: mov rdx, qword ptr [rax + 0x198]
    rdx = v2729;

    // 0x140c6f21e: mov rax, qword ptr [rax + 0x1a0]
    rax = v2742;

    // 0x140c6f22c: mov rax, qword ptr [rbp - 0x18]
    rax = v3243;

    // 0x140c6f23e: imul rax, rsi
    rax = t1;

    // 0x140c6f253: mov rdx, rax
    rdx = v3804;

    // 0x140c6f256: and rdx, rsi
    rdx = t2;

    // 0x140c6f259: lea rcx, [rax + 0xc]
    rcx = t3;

    // 0x140c6f25d: and rcx, rsi
    rcx = t4;

    // 0x140c6f260: mov rsi, rax
    rsi = v3804;

    // 0x140c6f263: shr rsi, 0x26
    rsi = t5;

    // 0x140c6f26e: mov edx, esi
    rdx = t6;

    // 0x140c6f270: adc edx, 0
    rdx = t7;

    // 0x140c6f273: shl rdx, 0x26
    rdx = t8;

    // 0x140c6f27e: sub rcx, r14
    rcx = t9;

    // 0x140c6f281: add rcx, rdx
    rcx = t10;

    // 0x140c6f291: lea rsi, [rdx + r8]
    rsi = t11;

    // 0x140c6f295: mov rax, r8
    rax = v3735;

    // 0x140c6f29f: neg rsi
    rsi = t12;

    // 0x140c6f2a2: add rsi, rbp
    rsi = t13;

    // 0x140c6f2a5: add rsi, -0x1bc
    rsi = t14;

    // 0x140c6f2b6: add rdi, rsi
    rdi = t15;

    // 0x140c6f2b9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3061;

    // 0x140c6f2d2: mov r9, rcx
    r9 = v3968;

    // 0x140c6f2d5: mov r11, rcx
    r11 = v3968;

    // 0x140c6f2d8: xor r9, r8
    r9 = v3970;

    // 0x140c6f2df: mov rcx, r9
    rcx = v3983;

    // 0x140c6f2e6: mov r10, r9
    r10 = v3983;

    // 0x140c6f2f3: mov rbx, r10
    rbx = v4012;

    // 0x140c6f300: mov r10, r11
    r10 = v3974;

    // 0x140c6f303: mov r12, r11
    r12 = v3974;

    // 0x140c6f306: xor r10, r9
    r10 = v4021;

    // 0x140c6f30d: mov rcx, r10
    rcx = v4034;

    // 0x140c6f314: mov r11, r10
    r11 = v4034;

    // 0x140c6f31b: shr r11, cl
    r11 = v4049;

    // 0x140c6f32c: mov r13, rbx
    r13 = v4063;

    // 0x140c6f351: mov r9, r12
    r9 = v4025;

    // 0x140c6f358: xor r9, r8
    r9 = v4113;

    // 0x140c6f35f: mov rcx, r9
    rcx = v4135;

    // 0x140c6f366: mov r10, r9
    r10 = v4135;

    // 0x140c6f3a6: mov r9, r12
    r9 = v4025;

    // 0x140c6f3a9: xor r9, r8
    r9 = v4221;

    // 0x140c6f3b0: mov rcx, r9
    rcx = v4232;

    // 0x140c6f3b7: mov r10, r9
    r10 = v4232;

    // 0x140c6f3e9: mov rcx, rax
    rcx = v3915;

    // 0x140c6f3ec: sub rcx, r14
    rcx = t16;

    // 0x140c6f3ef: add rcx, rdx
    rcx = t17;

    // 0x140c6f3fc: add rax, rcx
    rax = t18;

    // 0x140c6f406: imul rdi, r8
    rdi = v3954;

    // 0x140c6f40a: add rax, rdi
    rax = t19;

    // 0x140c6f40d: mov rbx, rax
    rbx = v4364;

    // 0x140c6f41a: mov rax, qword ptr [rbp - 0xe8]
    rax = v3776;

    // 0x140c6f421: mov r8, rax
    r8 = v4376;

    // 0x140c6f42b: mov rcx, r8
    rcx = v4387;

    // 0x140c6f432: mov rdi, r8
    rdi = v4387;

    // 0x140c6f446: mov r10, rax
    r10 = v4376;

    // 0x140c6f449: mov r11, rax
    r11 = v4376;

    // 0x140c6f453: mov rcx, r10
    rcx = v4429;

    // 0x140c6f45a: mov rax, r10
    rax = v4429;

    // 0x140c6f461: shr rax, cl
    rax = v4444;

    // 0x140c6f47c: mov r8, r11
    r8 = v4420;

    // 0x140c6f486: mov rcx, r8
    rcx = v4491;

    // 0x140c6f48d: mov r9, r8
    r9 = v4491;

    // 0x140c6f4ef: mov r9, r11
    r9 = v4420;

    // 0x140c6f4f9: mov rcx, r9
    rcx = v4629;

    // 0x140c6f500: mov r10, r9
    r10 = v4629;

    // 0x140c6f539: mov r9, r11
    r9 = v4420;

    // 0x140c6f543: mov rcx, r9
    rcx = v4715;

    // 0x140c6f54a: mov r10, r9
    r10 = v4715;

    // 0x140c6f584: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3631;

    // 0x140c6f588: mov r9, rsi
    r9 = v4792;

    // 0x140c6f58b: xor r9, r8
    r9 = t20;

    // 0x140c6f58e: imul r9, r8
    r9 = t21;

    // 0x140c6f592: mov rcx, r9
    rcx = v4803;

    // 0x140c6f595: shr rcx, 0x3c
    rcx = t22;

    // 0x140c6f599: mov rdi, r9
    rdi = v4803;

    // 0x140c6f59c: shr rdi, 0x20
    rdi = t23;

    // 0x140c6f5a0: shr rdi, cl
    rdi = t24;

    // 0x140c6f5ad: mov r11, rsi
    r11 = v4792;

    // 0x140c6f5b0: xor r11, r10
    r11 = t25;

    // 0x140c6f5b3: imul r11, r10
    r11 = t26;

    // 0x140c6f5b7: mov rcx, r11
    rcx = v4843;

    // 0x140c6f5ba: shr rcx, 0x3c
    rcx = t27;

    // 0x140c6f5be: mov rbx, r11
    rbx = v4843;

    // 0x140c6f5c1: shr rbx, 0x20
    rbx = t28;

    // 0x140c6f5c5: shr rbx, cl
    rbx = t29;

    // 0x140c6f5c8: xor rdi, r9
    rdi = t30;

    // 0x140c6f5cb: imul rdi, r8
    rdi = t31;

    // 0x140c6f5cf: xor rbx, r11
    rbx = t32;

    // 0x140c6f5d2: imul rbx, r10
    rbx = t33;

    // 0x140c6f5d6: xor rbx, rdi
    rbx = t34;

    // 0x140c6f5e6: setne bl
    rbx = t35;

    // 0x140c6f5f6: mov r9, rsi
    r9 = v4792;

    // 0x140c6f5f9: xor r9, r8
    r9 = t36;

    // 0x140c6f5fc: imul r9, r8
    r9 = t37;

    // 0x140c6f600: mov rcx, r9
    rcx = v4928;

    // 0x140c6f603: shr rcx, 0x3c
    rcx = t38;

    // 0x140c6f607: mov r10, r9
    r10 = v4928;

    // 0x140c6f60a: shr r10, 0x20
    r10 = t39;

    // 0x140c6f60e: shr r10, cl
    r10 = t40;

    // 0x140c6f611: xor r10, r9
    r10 = t41;

    // 0x140c6f614: imul r10, r8
    r10 = t42;

    // 0x140c6f618: xor r10, rdi
    r10 = t43;

    // 0x140c6f628: setne r11b
    r11 = t44;

    // 0x140c6f63a: mov r9, rsi
    r9 = v4792;

    // 0x140c6f63d: xor r9, r8
    r9 = t45;

    // 0x140c6f640: imul r9, r8
    r9 = t46;

    // 0x140c6f644: mov rcx, r9
    rcx = v5002;

    // 0x140c6f647: shr rcx, 0x3c
    rcx = t47;

    // 0x140c6f64b: mov r10, r9
    r10 = v5002;

    // 0x140c6f64e: shr r10, 0x20
    r10 = t48;

    // 0x140c6f652: shr r10, cl
    r10 = t49;

    // 0x140c6f655: xor r10, r9
    r10 = t50;

    // 0x140c6f658: imul r10, r8
    r10 = t51;

    // 0x140c6f65c: xor r10, rdi
    r10 = t52;

    // 0x140c6f65f: mov ecx, r11d
    rcx = t53;

    // 0x140c6f662: or cl, bl
    rcx = t54;

    // 0x140c6f671: setne bl
    rbx = t55;

    // 0x140c6f677: or cl, bl
    rcx = t56;

    // 0x140c6f679: and cl, al
    rcx = t57;

    // 0x140c6f697: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2831;

    // 0x140c6f69b: mov r9, rbx
    r9 = v5120;

    // 0x140c6f69e: xor r9, rdi
    r9 = v5118;

    // 0x140c6f6a5: mov rcx, r9
    rcx = v5131;

    // 0x140c6f6ac: mov r8, r9
    r8 = v5131;

    // 0x140c6f6c0: mov r11, rbx
    r11 = v5120;

    // 0x140c6f6c3: mov rsi, rbx
    rsi = v5120;

    // 0x140c6f6c6: xor r11, r10
    r11 = v5160;

    // 0x140c6f6cd: mov rcx, r11
    rcx = v5173;

    // 0x140c6f6d4: mov rbx, r11
    rbx = v5173;

    // 0x140c6f6f0: mov r12, qword ptr [rbp - 0x20]
    r12 = v2833;

    // 0x140c6f700: mov rax, qword ptr [rbp - 0xe0]
    rax = v2882;

    // 0x140c6f71a: sub rdi, rdx
    rdi = v5265;

    // 0x140c6f71d: imul rdi, rcx
    rdi = v5267;

    // 0x140c6f757: mov r10, rsi
    r10 = v5164;

    // 0x140c6f75a: xor r10, r9
    r10 = v5334;

    // 0x140c6f761: mov rcx, r10
    rcx = v5345;

    // 0x140c6f768: mov r11, r10
    r11 = v5345;

    // 0x140c6f7b2: mov r10, rsi
    r10 = v5164;

    // 0x140c6f7b5: xor r10, r9
    r10 = v5440;

    // 0x140c6f7bc: mov rcx, r10
    rcx = v5451;

    // 0x140c6f7c3: mov r11, r10
    r11 = v5451;

    // 0x140c6f811: mov r11, r9
    r11 = v5557;

    // 0x140c6f822: mov r10, rsi
    r10 = v5164;

    // 0x140c6f825: xor r10, r9
    r10 = v5577;

    // 0x140c6f82c: mov rcx, r10
    rcx = v5588;

    // 0x140c6f833: mov rax, r10
    rax = v5588;

    // 0x140c6f84e: add rdi, rdx
    rdi = v5275;

    // 0x140c6f851: mov rcx, rax
    rcx = v5628;

    // 0x140c6f872: mov r10, rsi
    r10 = v5164;

    // 0x140c6f875: xor r10, r9
    r10 = v5678;

    // 0x140c6f87c: mov rcx, r10
    rcx = v5689;

    // 0x140c6f883: mov r8, r10
    r8 = v5689;

    // 0x140c6f88d: add rdx, rdi
    rdx = v5646;

    // 0x140c6f8a1: mov r9, rsi
    r9 = v5164;

    // 0x140c6f8a4: mov rax, rsi
    rax = v5164;

    // 0x140c6f8a7: xor r9, rdi
    r9 = v5737;

    // 0x140c6f8ae: mov rcx, r9
    rcx = v5750;

    // 0x140c6f8b5: mov r10, r9
    r10 = v5750;

    // 0x140c6f8c6: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2971;

    // 0x140c6f91c: mov r10, rax
    r10 = v5741;

    // 0x140c6f91f: xor r10, r9
    r10 = v5871;

    // 0x140c6f926: mov rcx, r10
    rcx = v5882;

    // 0x140c6f92d: mov r11, r10
    r11 = v5882;

    // 0x140c6f969: mov r10, rax
    r10 = v5741;

    // 0x140c6f96c: xor r10, r9
    r10 = v5967;

    // 0x140c6f973: mov rcx, r10
    rcx = v5978;

    // 0x140c6f97a: mov r11, r10
    r11 = v5978;

    // 0x140c6f9b3: mov r10, rax
    r10 = v5741;

    // 0x140c6f9b6: xor r10, r9
    r10 = v6052;

    // 0x140c6f9bd: mov rcx, r10
    rcx = v6063;

    // 0x140c6f9c4: mov rax, r10
    rax = v6063;

    // 0x140c6f9f0: mov r8, rax
    r8 = v6130;

    // 0x140c6f9f6: sub r8, rdi
    r8 = v6150;

    // 0x140c6fa03: mov r10, qword ptr [rbp - 0x48]
    r10 = v4025;

    // 0x140c6fa07: xor r10, r9
    r10 = v6166;

    // 0x140c6fa0e: mov rcx, r10
    rcx = v6177;

    // 0x140c6fa15: mov rax, r10
    rax = v6177;

    // 0x140c6fa4d: add rsi, rdx
    rsi = v5718;

    // 0x140c6fa50: mov r8, rax
    r8 = v6227;

    // 0x140c6fa56: sub r8, rdi
    r8 = v6272;

    // 0x140c6fa59: sub r8, rcx
    r8 = v6280;

    // 0x140c6fa5c: mov rax, qword ptr [rbp - 0x90]
    rax = v3061;

    // 0x140c6fa7c: mov r11, rcx
    r11 = v6317;

    // 0x140c6fa83: sub r8, rdx
    r8 = v6288;

    // 0x140c6fa97: add rsi, rdx
    rsi = v6354;

    // 0x140c6faa7: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4342;

    // 0x140c6fab1: add rdx, rcx
    rdx = v6372;

    // 0x140c6fac5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3631;

    // 0x140c6fac9: imul rsi, rdi
    rsi = t58;

    // 0x140c6fad7: imul r9, rdi
    r9 = t59;

    // 0x140c6fadb: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3683;

    // 0x140c6fae2: sub rdi, rdx
    rdi = t60;

    // 0x140c6fae5: mov rax, qword ptr [rbp - 0x50]
    rax = v2852;

    // 0x140c6faf8: mov r10, qword ptr [rbp - 0x80]
    r10 = v5557;

    // 0x140c6fafc: or rax, r10
    rax = v6458;

    // 0x140c6fb0a: add rdi, rdx
    rdi = v6426;

    // 0x140c6fb0d: or r14, qword ptr [rbp - 0xf0]
    r14 = v5811;

    // 0x140c6fb18: sub r8, rdi
    r8 = t61;

    // 0x140c6fb1f: sub rsi, rdi
    rsi = t62;

    // 0x140c6fb22: sub r9, rdi
    r9 = t63;

    // 0x140c6fb25: add rdi, r8
    rdi = v6482;

    // 0x140c6fb28: sub rsi, r8
    rsi = v6511;

    // 0x140c6fb2b: sub r9, r8
    r9 = v6519;

    // 0x140c6fb32: add rdi, rsi
    rdi = v6527;

    // 0x140c6fb35: sub r9, rsi
    r9 = v6543;

    // 0x140c6fb3c: add r9, rdi
    r9 = v6555;

    // 0x140c6fb5a: and rdi, rdx
    rdi = t64;

    // 0x140c6fb5d: add rdi, rdi
    rdi = t65;

    // 0x140c6fb6a: add rsi, rdx
    rsi = t66;

    // 0x140c6fb6d: mov rax, rsi
    rax = v6623;

    // 0x140c6fb70: sub rsi, rdi
    rsi = t67;

    // 0x140c6fb73: mov r8, r10
    r8 = v6458;

    // 0x140c6fb76: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3644;

    // 0x140c6fb8c: add rdi, rcx
    rdi = v6643;

    // 0x140c6fb99: and rax, r11
    rax = t68;

    // 0x140c6fb9c: mov r9, rdx
    r9 = v6426;

    // 0x140c6fb9f: shr r9, 0x24
    r9 = t69;

    // 0x140c6fba3: mov r12, rdx
    r12 = v6426;

    // 0x140c6fba6: shr r12, 0x23
    r12 = t70;

    // 0x140c6fbaa: and r12d, 0x38c883
    r12 = t71;

    // 0x140c6fbb1: mov r10, rax
    r10 = v6665;

    // 0x140c6fbb4: shr r10, 5
    r10 = t72;

    // 0x140c6fbbf: adc r9d, 0
    r9 = t73;

    // 0x140c6fbc3: and rsi, r11
    rsi = t74;

    // 0x140c6fbc9: sbb r9d, r12d
    r9 = t75;

    // 0x140c6fbd3: mov r10, qword ptr [rbp - 0x138]
    r10 = v4531;

    // 0x140c6fbf3: sub rsi, rcx
    rsi = t76;

    // 0x140c6fbf6: add r9d, 0x1c6441
    r9 = t77;

    // 0x140c6fbfd: shl r9, 0x24
    r9 = t78;

    // 0x140c6fc01: add rsi, r9
    rsi = t79;

    // 0x140c6fc04: add rsi, rax
    rsi = v6791;

    // 0x140c6fc0b: add rdi, rsi
    rdi = v6655;

    // 0x140c6fc0e: sub rax, rsi
    rax = v6763;

    // 0x140c6fc15: mov rsi, rbx
    rsi = v6382;

    // 0x140c6fc18: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6317;

    // 0x140c6fc1c: or rsi, rcx
    rsi = v6840;

    // 0x140c6fc23: add rax, rdi
    rax = v6811;

    // 0x140c6fc34: mov r12, qword ptr [rbp - 0x20]
    r12 = v2833;

    // 0x140c6fc3b: mov r8, qword ptr [rbp - 0x58]
    r8 = v3657;

    // 0x140c6fc61: sub rcx, rdi
    rcx = v6909;

    // 0x140c6fc68: add rcx, rdi
    rcx = v6903;

    // 0x140c6fc6b: add rcx, r8
    rcx = v6883;

    // 0x140c6fc93: or rdi, rsi
    rdi = v6991;

    // 0x140c6fca0: imul rax, rdi
    rax = v7000;

    // 0x140c6fcb1: imul rcx, qword ptr [rbp - 0x168]
    rcx = v3670;

    // 0x140c6fcbd: mov rax, qword ptr [rbp - 0x130]
    rax = v5416;

    // 0x140c6fccb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5310;

    // 0x140c6fcd5: or rcx, qword ptr [rbp - 0x50]
    rcx = v7042;

    // 0x140c6fce7: imul r8, rdx
    r8 = t80;

    // 0x140c6fceb: or rcx, r14
    rcx = v7049;

    // 0x140c6fcee: imul rcx, rdx
    rcx = v6426;

    // 0x140c6fcfc: imul r9, rcx
    r9 = t81;

    // 0x140c6fd00: add r9, r8
    r9 = t82;

    // 0x140c6fd0d: imul r8, rdx
    r8 = t83;

    // 0x140c6fd11: imul rcx, rax
    rcx = t84;

    // 0x140c6fd15: add rcx, r8
    rcx = t85;

    // 0x140c6fd1c: add rcx, r9
    rcx = v7081;

    // 0x140c6fd33: mov r9, qword ptr [rbp - 0x170]
    r9 = v3696;

    // 0x140c6fd3a: sub r9, rax
    r9 = t86;

    // 0x140c6fd47: add r8, r9
    r8 = t87;

    // 0x140c6fd57: imul r8, rdi
    r8 = v7151;

    // 0x140c6fd5b: add rcx, r8
    rcx = t88;

    // 0x140c6fd62: mov r11, qword ptr [rbp - 0x30]
    r11 = v2831;

    // 0x140c6fd66: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3763;

    // 0x140c6fd6d: sub rcx, r11
    rcx = v7194;

    // 0x140c6fd7c: mov rax, qword ptr [rbp - 0xa0]
    rax = v3534;

    // 0x140c6fd83: sub rax, r9
    rax = v7210;

    // 0x140c6fd86: imul rax, qword ptr [rbp - 0x100]
    rax = v7212;

    // 0x140c6fd9c: add rcx, rax
    rcx = v7220;

    // 0x140c6fd9f: mov rbx, rax
    rbx = v7220;

    // 0x140c6fda8: mov r8, rcx
    r8 = v7248;

    // 0x140c6fdab: sub rcx, r11
    rcx = v7248;

    // 0x140c6fdb8: mov r11, qword ptr [rbp - 0x48]
    r11 = v4025;

    // 0x140c6fdc0: add rcx, rax
    rcx = v7258;

    // 0x140c6fdc3: add rbx, r9
    rbx = v7238;

    // 0x140c6fdc6: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5557;

    // 0x140c6fdce: sub r8, r10
    r8 = v7256;

    // 0x140c6fdd1: sub rcx, r10
    rcx = v7274;

    // 0x140c6fdd4: add rbx, r10
    rbx = v7282;

    // 0x140c6fdd7: mov rax, r8
    rax = v7296;

    // 0x140c6fdde: sub rcx, rax
    rcx = v7304;

    // 0x140c6fde1: sub r8, rax
    r8 = v7296;

    // 0x140c6fde4: add rbx, rax
    rbx = v7312;

    // 0x140c6fde7: mov r15, qword ptr [rbp - 0x28]
    r15 = v6317;

    // 0x140c6fdef: sub r8, rcx
    r8 = v7334;

    // 0x140c6fdf2: add rbx, rcx
    rbx = v7342;

    // 0x140c6fdf5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6382;

    // 0x140c6fdfd: add rbx, r8
    rbx = v7364;

    // 0x140c6fe11: imul rax, rdi
    rax = v7397;

    // 0x140c6fe22: imul rdi, qword ptr [rbp - 0x180]
    rdi = v3709;

    // 0x140c6fe38: mov rax, qword ptr [rbp - 0x68]
    rax = v3722;

    // 0x140c6fe3c: imul rdi, rax
    rdi = t89;

    // 0x140c6fe44: add rdi, rax
    rdi = v7430;

    // 0x140c6fe4b: mov rdi, rdx
    rdi = v7290;

    // 0x140c6fe4e: mov r10, qword ptr [rbp - 0x188]
    r10 = v3737;

    // 0x140c6fe75: mov r8, qword ptr [rbp - 0x190]
    r8 = v3804;

    // 0x140c6fe7c: add r8, 0x10
    r8 = t90;

    // 0x140c6fe8a: and r8, rdi
    r8 = t91;

    // 0x140c6fe8d: add rax, r10
    rax = v7461;

    // 0x140c6fe9a: imul rdi, r10
    rdi = t92;

    // 0x140c6fe9e: add rdi, rsi
    rdi = v7508;

    // 0x140c6fea5: add rax, rdi
    rax = v7498;

    // 0x140c6feac: mov r9, r8
    r9 = v7491;

    // 0x140c6feaf: mov r8, qword ptr [rbp - 0x70]
    r8 = v3841;

    // 0x140c6feb3: adc r8d, 0
    r8 = t93;

    // 0x140c6feb7: shl r8, 0x26
    r8 = t94;

    // 0x140c6febb: or r8, r9
    r8 = t95;

    // 0x140c6febe: mov r9, r8
    r9 = v7560;

    // 0x140c6fecb: imul r8, r9
    r8 = t96;

    // 0x140c6fecf: sub rsi, rdi
    rsi = v7475;

    // 0x140c6fedc: imul rdx, r10
    rdx = t97;

    // 0x140c6fee0: add rdx, rsi
    rdx = v7585;

    // 0x140c6fee3: sub rsi, r10
    rsi = t98;

    // 0x140c6fee6: add rsi, r8
    rsi = t99;

    // 0x140c6feed: add rax, rsi
    rax = v7524;

    // 0x140c6fef0: sub rdx, rsi
    rdx = v7589;

    // 0x140c6fef7: mov rbx, rcx
    rbx = v7372;

    // 0x140c6fefa: add rdx, rax
    rdx = v7617;

    // 0x140c6ff0b: mov rax, qword ptr [rbp - 0x198]
    rax = v3750;

    // 0x140c6ff12: imul rsi, rax
    rsi = t100;

    // 0x140c6ff16: sub rax, r10
    rax = t101;

    // 0x140c6ff19: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6460;

    // 0x140c6ff24: add r10, rcx
    r10 = v7461;

    // 0x140c6ff27: sub rsi, r10
    rsi = t102;

    // 0x140c6ff2e: add r10, rsi
    r10 = v7680;

    // 0x140c6ff31: add rsi, rcx
    rsi = v7676;

    // 0x140c6ff3e: mov r8, r11
    r8 = v7268;

    // 0x140c6ff41: xor r8, rdx
    r8 = v7716;

    // 0x140c6ff48: mov rcx, r8
    rcx = v7727;

    // 0x140c6ff4f: mov rdi, r8
    rdi = v7727;

    // 0x140c6ff56: shr rdi, cl
    rdi = v7742;

    // 0x140c6ff59: sub rax, rsi
    rax = v7666;

    // 0x140c6ff66: xor r11, rsi
    r11 = v7764;

    // 0x140c6ff6d: mov rcx, r11
    rcx = v7773;

    // 0x140c6ff74: mov r9, r11
    r9 = v7773;

    // 0x140c6ffae: sub rdx, r10
    rdx = t103;

    // 0x140c6ffb1: lea rcx, [r10 + rax]
    rcx = v7700;

    // 0x140c6ffb5: sub rdx, rax
    rdx = v7850;

    // 0x140c6ffc2: add rax, rdx
    rax = t104;

    // 0x140c6ffc9: add rax, rcx
    rax = v7858;

    // 0x140c6ffeb: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3776;

    // 0x140c6fff2: mov rsi, rdi
    rsi = v7913;

    // 0x140c6fffc: mov rcx, rsi
    rcx = v7924;

    // 0x140c70003: mov rax, rsi
    rax = v7924;

    // 0x140c7002e: mov rsi, rdi
    rsi = v7913;

    // 0x140c70038: mov rcx, rsi
    rcx = v7992;

    // 0x140c7003b: mov rdi, rsi
    rdi = v7992;

    // 0x140c70076: mov dl, byte ptr [rbp - 2]
    rdx = t105;

    // 0x140c70079: or dl, byte ptr [rbp - 3]
    rdx = t106;

    // 0x140c7007c: or dl, byte ptr [rbp - 4]
    rdx = t107;

    // 0x140c700d0: mov rax, qword ptr [rbp - 0x38]
    rax = v3618;

    // 0x140c700de: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3061;

    // 0x140c70123: mov r8, r9
    r8 = v8050;

    // 0x140c70129: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v3735;

    // 0x140c70130: lea rdx, [r9 + r11]
    rdx = t108;

    // 0x140c70134: and rdi, rdx
    rdi = t109;

    // 0x140c70137: sub edx, r13d
    rdx = t110;

    // 0x140c70199: mov rdx, rdi
    rdx = v8272;

    // 0x140c7019c: shr rdx, 0x20
    rdx = t111;

    // 0x140c701a0: shr r11, 0x21
    r11 = t112;

    // 0x140c701ab: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x140c701b2: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6393;

    // 0x140c701bd: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6575;

    // 0x140c701c6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6853;

    // 0x140c701cf: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6933;

    // 0x140c701d8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7016;

    // 0x140c701e1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7111;

    // 0x140c701f0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7173;

    // 0x140c701fc: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7378;

    // 0x140c7020b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7413;

    // 0x140c70217: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7440;

    // 0x140c70223: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7639;

    // 0x140c7022f: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7882;

    // 0x140c7023b: adc r9d, r11d
    r9 = t113;

    // 0x140c70246: sub edx, r13d
    rdx = t114;

    // 0x140c70249: lea eax, [rdx + r9*2]
    rax = t115;

    // 0x140c702a4: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v3565;

    // 0x140c702ab: mov r9, qword ptr [rbp - 0x38]
    r9 = v3618;

    // 0x140c70348: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5100;

    // 0x140c7036b: add rcx, rdx
    rcx = v9044;

    // 0x140c7036e: imul rcx, qword ptr [rbp - 0x100]
    rcx = v9046;

    // 0x140c7038b: sub rdx, rsi
    rdx = v9058;

    // 0x140c703a3: sub rdx, rdi
    rdx = v9080;

    // 0x140c703bb: sub rdx, r8
    rdx = v9102;

    // 0x140c703d0: sub rdx, r9
    rdx = v9124;

    // 0x140c703e5: add rax, r11
    rax = v8846;

    // 0x140c703eb: add rax, rsi
    rax = v9176;

    // 0x140c703ee: add rax, rdi
    rax = v9184;

    // 0x140c703f1: add rax, r8
    rax = v9192;

    // 0x140c703f4: add rax, r9
    rax = v9200;

    // 0x140c703f7: add rax, r10
    rax = v9208;

    // 0x140c70415: pop rbp
    rbp = v2057;

    // 0x1403a7a91: mov rsp, r12
    rsp = v8486;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8501;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8514;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8527;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8540;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8553;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8566;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8579;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8592;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8605;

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
    rdi = v8618;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8631;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a7aa1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t116;
    *(uint8_t*)0x7fff001fee4e = t117;
    *(uint8_t*)0x7fff001fee4d = t118;
    *(uint8_t*)0x7fff001fee4c = t119;
    *(uint8_t*)0x7fff001fee4b = t120;
    *(uint8_t*)0x7fff001fee4a = t121;
    *(uint8_t*)0x7fff001fee49 = t122;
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
    *(uint8_t*)0x7fff001fee77 = t123;
    *(uint8_t*)0x7fff001fee76 = t124;
    *(uint8_t*)0x7fff001fee75 = t125;
    *(uint8_t*)0x7fff001fee74 = t126;
    *(uint8_t*)0x7fff001fee73 = t127;
    *(uint8_t*)0x7fff001fee72 = t128;
    *(uint8_t*)0x7fff001fee71 = t129;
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
    *(uint8_t*)0x7fff001fee97 = t130;
    *(uint8_t*)0x7fff001fee96 = t131;
    *(uint8_t*)0x7fff001fee95 = t132;
    *(uint8_t*)0x7fff001fee94 = t133;
    *(uint8_t*)0x7fff001fee93 = t134;
    *(uint8_t*)0x7fff001fee92 = t135;
    *(uint8_t*)0x7fff001fee91 = t136;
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
    *(uint8_t*)0x7fff001feecf = t137;
    *(uint8_t*)0x7fff001feece = t138;
    *(uint8_t*)0x7fff001feecd = t139;
    *(uint8_t*)0x7fff001feecc = t140;
    *(uint8_t*)0x7fff001feecb = t141;
    *(uint8_t*)0x7fff001feeca = t142;
    *(uint8_t*)0x7fff001feec9 = t143;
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
    *(uint8_t*)0x7fff001fee27 = t144;
    *(uint8_t*)0x7fff001fee26 = t145;
    *(uint8_t*)0x7fff001fee25 = t146;
    *(uint8_t*)0x7fff001fee24 = t147;
    *(uint8_t*)0x7fff001fee23 = t148;
    *(uint8_t*)0x7fff001fee22 = t149;
    *(uint8_t*)0x7fff001fee21 = t150;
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
    *(uint8_t*)0x7fff001fef2f = t151;
    *(uint8_t*)0x7fff001fef2e = t152;
    *(uint8_t*)0x7fff001fef2d = t153;
    *(uint8_t*)0x7fff001fef2c = t154;
    *(uint8_t*)0x7fff001fef2b = t155;
    *(uint8_t*)0x7fff001fef2a = t156;
    *(uint8_t*)0x7fff001fef29 = t157;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t158;
    *(uint8_t*)0x7fff001fef3e = t159;
    *(uint8_t*)0x7fff001fef3d = t160;
    *(uint8_t*)0x7fff001fef3c = t161;
    *(uint8_t*)0x7fff001fef3b = t162;
    *(uint8_t*)0x7fff001fef3a = t163;
    *(uint8_t*)0x7fff001fef39 = t164;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t165;
    *(uint8_t*)0x7fff001fef46 = t166;
    *(uint8_t*)0x7fff001fef45 = t167;
    *(uint8_t*)0x7fff001fef44 = t168;
    *(uint8_t*)0x7fff001fef43 = t169;
    *(uint8_t*)0x7fff001fef42 = t170;
    *(uint8_t*)0x7fff001fef41 = t171;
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
    *(uint8_t*)0x7fff001fef67 = t172;
    *(uint8_t*)0x7fff001fef66 = t173;
    *(uint8_t*)0x7fff001fef65 = t174;
    *(uint8_t*)0x7fff001fef64 = t175;
    *(uint8_t*)0x7fff001fef63 = t176;
    *(uint8_t*)0x7fff001fef62 = t177;
    *(uint8_t*)0x7fff001fef61 = t178;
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
    *(uint8_t*)0x7fff001fef97 = t179;
    *(uint8_t*)0x7fff001fef96 = t180;
    *(uint8_t*)0x7fff001fef95 = t181;
    *(uint8_t*)0x7fff001fef94 = t182;
    *(uint8_t*)0x7fff001fef93 = t183;
    *(uint8_t*)0x7fff001fef92 = t184;
    *(uint8_t*)0x7fff001fef91 = t185;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t186;
    *(uint8_t*)0x7fff001fef9e = t187;
    *(uint8_t*)0x7fff001fef9d = t188;
    *(uint8_t*)0x7fff001fef9c = t189;
    *(uint8_t*)0x7fff001fef9b = t190;
    *(uint8_t*)0x7fff001fef9a = t191;
    *(uint8_t*)0x7fff001fef99 = t192;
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
    *(uint8_t*)0x7fff001fefb7 = t193;
    *(uint8_t*)0x7fff001fefb6 = t194;
    *(uint8_t*)0x7fff001fefb5 = t195;
    *(uint8_t*)0x7fff001fefb4 = t196;
    *(uint8_t*)0x7fff001fefb3 = t197;
    *(uint8_t*)0x7fff001fefb2 = t198;
    *(uint8_t*)0x7fff001fefb1 = t199;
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

    // 0x1403f8c5e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140180cc8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140180cd6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140180ce8: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140180cfd: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140c6eefd: push rbp
    *(uint8_t*)0x7fff001fee37 = t172;
    *(uint8_t*)0x7fff001fee36 = t173;
    *(uint8_t*)0x7fff001fee35 = t174;
    *(uint8_t*)0x7fff001fee34 = t175;
    *(uint8_t*)0x7fff001fee33 = t176;
    *(uint8_t*)0x7fff001fee32 = t177;
    *(uint8_t*)0x7fff001fee31 = t178;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c6ef10: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xf0;
    *(uint64_t*)0x7fff001fec80 = v2818;

    // 0x140c6ef33: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7af704c4ce66cfb;

    // 0x140c6ef39: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2852;

    // 0x140c6ef49: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7af704c4ce66cfc;

    // 0x140c6ef52: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2882;

    // 0x140c6ef91: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd70dc15013616745;

    // 0x140c6efa4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd70dc15013616746;

    // 0x140c6efae: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2971;

    // 0x140c6efc2: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x140c6efec: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6ef76de1443053c0;

    // 0x140c6eff5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3061;

    // 0x140c6f00d: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2831;

    // 0x140c6f03b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3142;

    // 0x140c6f06b: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x140c6f089: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3243;

    // 0x140c6f0d2: cmp qword ptr [rbp - 0x38], r15
    *(bytes<0>*)<sym> = v3142;

    // 0x140c6f0f5: cmp rsi, r15
    *(bytes<0>*)<sym> = v3184;

    // 0x140c6f110: cmp rax, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6f129: cmp r9, r12
    *(bytes<0>*)<sym> = v3283;

    // 0x140c6f140: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v3534;

    // 0x140c6f166: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x3d;
    *(uint64_t*)0x7fff001fec78 = v3565;

    // 0x140c6f191: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x82;
    *(uint8_t*)0x7fff001fedfe = 0xec;
    *(uint8_t*)0x7fff001fedfd = 0x9;
    *(uint8_t*)0x7fff001fedfc = 0xd6;
    *(uint8_t*)0x7fff001fedfb = 0x26;
    *(uint8_t*)0x7fff001fedfa = 0x62;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v3618;

    // 0x140c6f199: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t200;
    *(uint8_t*)0x7fff001fedf6 = t201;
    *(uint8_t*)0x7fff001fedf5 = t202;
    *(uint8_t*)0x7fff001fedf4 = t203;
    *(uint8_t*)0x7fff001fedf3 = t204;
    *(uint8_t*)0x7fff001fedf2 = t205;
    *(uint8_t*)0x7fff001fedf1 = t206;
    *(uint64_t*)0x7fff001fedf0 = v3631;

    // 0x140c6f1a1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t207;
    *(uint8_t*)0x7fff001fedd6 = t208;
    *(uint8_t*)0x7fff001fedd5 = t209;
    *(uint8_t*)0x7fff001fedd4 = t210;
    *(uint8_t*)0x7fff001fedd3 = t211;
    *(uint8_t*)0x7fff001fedd2 = t212;
    *(uint8_t*)0x7fff001fedd1 = t213;
    *(uint64_t*)0x7fff001fedd0 = v3644;

    // 0x140c6f1a9: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3657;

    // 0x140c6f1b1: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t214;
    *(uint8_t*)0x7fff001fecce = t215;
    *(uint8_t*)0x7fff001feccd = t216;
    *(uint8_t*)0x7fff001feccc = t217;
    *(uint8_t*)0x7fff001feccb = t218;
    *(uint8_t*)0x7fff001fecca = t219;
    *(uint8_t*)0x7fff001fecc9 = t220;
    *(uint64_t*)0x7fff001fecc8 = v3670;

    // 0x140c6f1bf: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t221;
    *(uint8_t*)0x7fff001fecde = t222;
    *(uint8_t*)0x7fff001fecdd = t223;
    *(uint8_t*)0x7fff001fecdc = t224;
    *(uint8_t*)0x7fff001fecdb = t225;
    *(uint8_t*)0x7fff001fecda = t226;
    *(uint8_t*)0x7fff001fecd9 = t227;
    *(uint64_t*)0x7fff001fecd8 = v3683;

    // 0x140c6f1cd: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t228;
    *(uint8_t*)0x7fff001fecc6 = t229;
    *(uint8_t*)0x7fff001fecc5 = t230;
    *(uint8_t*)0x7fff001fecc4 = t231;
    *(uint8_t*)0x7fff001fecc3 = t232;
    *(uint8_t*)0x7fff001fecc2 = t233;
    *(uint8_t*)0x7fff001fecc1 = t234;
    *(uint64_t*)0x7fff001fecc0 = v3696;

    // 0x140c6f1db: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t235;
    *(uint8_t*)0x7fff001fecb6 = t236;
    *(uint8_t*)0x7fff001fecb5 = t237;
    *(uint8_t*)0x7fff001fecb4 = t238;
    *(uint8_t*)0x7fff001fecb3 = t239;
    *(uint8_t*)0x7fff001fecb2 = t240;
    *(uint8_t*)0x7fff001fecb1 = t241;
    *(uint64_t*)0x7fff001fecb0 = v3709;

    // 0x140c6f1e9: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t242;
    *(uint8_t*)0x7fff001fedce = t243;
    *(uint8_t*)0x7fff001fedcd = t244;
    *(uint8_t*)0x7fff001fedcc = t245;
    *(uint8_t*)0x7fff001fedcb = t246;
    *(uint8_t*)0x7fff001fedca = t247;
    *(uint8_t*)0x7fff001fedc9 = t248;
    *(uint64_t*)0x7fff001fedc8 = v3722;

    // 0x140c6f1fb: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t249;
    *(uint8_t*)0x7fff001fecae = t250;
    *(uint8_t*)0x7fff001fecad = t251;
    *(uint8_t*)0x7fff001fecac = t252;
    *(uint8_t*)0x7fff001fecab = t253;
    *(uint8_t*)0x7fff001fecaa = t254;
    *(uint8_t*)0x7fff001feca9 = t255;
    *(uint64_t*)0x7fff001feca8 = v3737;

    // 0x140c6f209: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t256;
    *(uint8_t*)0x7fff001fec9e = t257;
    *(uint8_t*)0x7fff001fec9d = t258;
    *(uint8_t*)0x7fff001fec9c = t259;
    *(uint8_t*)0x7fff001fec9b = t260;
    *(uint8_t*)0x7fff001fec9a = t261;
    *(uint8_t*)0x7fff001fec99 = t262;
    *(uint64_t*)0x7fff001fec98 = v3750;

    // 0x140c6f217: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xcd;
    *(uint8_t*)0x7fff001fece6 = 0x68;
    *(uint8_t*)0x7fff001fece5 = 0x1a;
    *(uint8_t*)0x7fff001fece4 = 0xf9;
    *(uint8_t*)0x7fff001fece3 = 0x35;
    *(uint8_t*)0x7fff001fece2 = 0x66;
    *(uint8_t*)0x7fff001fece1 = 0x5f;
    *(uint64_t*)0x7fff001fece0 = v3763;

    // 0x140c6f225: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x5a;
    *(uint8_t*)0x7fff001fed4e = 0x5;
    *(uint8_t*)0x7fff001fed4d = 0xc1;
    *(uint8_t*)0x7fff001fed4c = 0xe;
    *(uint8_t*)0x7fff001fed4b = 0x11;
    *(uint8_t*)0x7fff001fed4a = 0x35;
    *(uint8_t*)0x7fff001fed49 = 0x1d;
    *(uint64_t*)0x7fff001fed48 = v3776;

    // 0x140c6f230: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v3608;

    // 0x140c6f242: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t263;
    *(uint8_t*)0x7fff001feca6 = t264;
    *(uint8_t*)0x7fff001feca5 = t265;
    *(uint8_t*)0x7fff001feca4 = t266;
    *(uint8_t*)0x7fff001feca3 = t267;
    *(uint8_t*)0x7fff001feca2 = t268;
    *(uint8_t*)0x7fff001feca1 = t269;
    *(uint64_t*)0x7fff001feca0 = v3804;

    // 0x140c6f267: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t270;
    *(uint8_t*)0x7fff001fedc6 = t271;
    *(uint8_t*)0x7fff001fedc5 = t272;
    *(uint8_t*)0x7fff001fedc4 = t273;
    *(uint8_t*)0x7fff001fedc3 = t274;
    *(uint8_t*)0x7fff001fedc2 = t275;
    *(uint8_t*)0x7fff001fedc1 = t276;
    *(uint64_t*)0x7fff001fedc0 = v3841;

    // 0x140c6f26b: cmp rcx, rdx
    *(bytes<0>*)<sym> = t277;

    // 0x140c6f26e: mov edx, esi
    *(bytes<0>*)<sym> = t278;

    // 0x140c6f270: adc edx, 0
    *(bytes<0>*)<sym> = t279;

    // 0x140c6f298: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t280;
    *(uint8_t*)0x7fff001fec96 = t281;
    *(uint8_t*)0x7fff001fec95 = t282;
    *(uint8_t*)0x7fff001fec94 = t283;
    *(uint8_t*)0x7fff001fec93 = t284;
    *(uint8_t*)0x7fff001fec92 = t285;
    *(uint8_t*)0x7fff001fec91 = t286;
    *(uint64_t*)0x7fff001fec90 = v3735;

    // 0x140c6f33b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6f341: mov dword ptr [rbp - 0xd0], ebx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x1;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x140c6f354: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v4025;

    // 0x140c6f37a: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4085;

    // 0x140c6f38b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6f395: mov dword ptr [rbp - 0xcc], r8d
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x140c6f3dd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6f3e3: mov dword ptr [rbp - 0xc8], ebx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x1;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x140c6f402: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4342;

    // 0x140c6f4a2: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4531;

    // 0x140c6f4ac: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x56;
    *(uint8_t*)0x7fff001fec8e = 0xc;
    *(uint8_t*)0x7fff001fec8d = 0x2e;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x3c;
    *(uint8_t*)0x7fff001fec8a = 0x82;
    *(uint8_t*)0x7fff001fec89 = 0x4c;
    *(uint64_t*)0x7fff001fec88 = v4546;

    // 0x140c6f4ca: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x2b;
    *(uint8_t*)0x7fff001fed86 = 0x48;
    *(uint8_t*)0x7fff001fed85 = 0x14;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x2b481400;

    // 0x140c6f4dc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xee28b9877404b157;

    // 0x140c6f520: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe2491dc42a33ea2d;

    // 0x140c6f529: mov dword ptr [rbp - 0xc0], ebx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140c6f56a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x67751de0dc972384;

    // 0x140c6f574: mov dword ptr [rbp - 0xc4], edi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140c6f5e3: cmp rbx, rcx
    *(bytes<0>*)<sym> = t287;

    // 0x140c6f5e9: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t288;
    *(uint8_t*)0x7fff001fee2c = t288;

    // 0x140c6f625: cmp r10, rcx
    *(bytes<0>*)<sym> = t289;

    // 0x140c6f62c: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t290;
    *(uint8_t*)0x7fff001fee2d = t290;

    // 0x140c6f65f: mov ecx, r11d
    *(bytes<0>*)<sym> = t291;

    // 0x140c6f66e: cmp r10, rdi
    *(bytes<0>*)<sym> = t292;

    // 0x140c6f674: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t293;
    *(uint8_t*)0x7fff001fee2e = t293;

    // 0x140c6f686: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5100;

    // 0x140c6f6fa: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xaa;

    // 0x140c6f709: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5247;

    // 0x140c6f734: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4482582c792b9ddf;

    // 0x140c6f73b: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v5310;

    // 0x140c6f78c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x49e6eba2a637a41f;

    // 0x140c6f793: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5416;

    // 0x140c6f7a1: mov dword ptr [rbp - 0xbc], r9d
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140c6f7e4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5bb1deec185186fb;

    // 0x140c6f7eb: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5515;

    // 0x140c6f7fc: mov dword ptr [rbp - 0xb8], r9d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x140c6f814: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5557;

    // 0x140c6f847: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x10;
    *(uint8_t*)0x7fff001fecbe = 0xf5;
    *(uint8_t*)0x7fff001fecbd = 0xd6;
    *(uint8_t*)0x7fff001fecbc = 0x5f;
    *(uint8_t*)0x7fff001fecbb = 0xfc;
    *(uint8_t*)0x7fff001fecba = 0x84;
    *(uint8_t*)0x7fff001fecb9 = 0xb2;
    *(uint64_t*)0x7fff001fecb8 = v5628;

    // 0x140c6f8e2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5811;

    // 0x140c6f900: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x63;
    *(uint8_t*)0x7fff001fed1e = 0x58;
    *(uint8_t*)0x7fff001fed1d = 0x9f;
    *(uint8_t*)0x7fff001fed1c = 0x83;
    *(uint8_t*)0x7fff001fed1b = 0x71;
    *(uint8_t*)0x7fff001fed1a = 0x5a;
    *(uint8_t*)0x7fff001fed19 = 0x3;
    *(uint64_t*)0x7fff001fed18 = v5844;

    // 0x140c6f90b: mov dword ptr [rbp - 0xb4], r15d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x140c6f950: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x26;
    *(uint8_t*)0x7fff001fed26 = 0x14;
    *(uint8_t*)0x7fff001fed25 = 0x2;
    *(uint8_t*)0x7fff001fed24 = 0x2e;
    *(uint8_t*)0x7fff001fed23 = 0xa9;
    *(uint8_t*)0x7fff001fed22 = 0x9c;
    *(uint8_t*)0x7fff001fed21 = 0x18;
    *(uint64_t*)0x7fff001fed20 = v5938;

    // 0x140c6f9a3: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140c6f9e9: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x1a;
    *(uint8_t*)0x7fff001fecee = 0x1e;
    *(uint8_t*)0x7fff001feced = 0xed;
    *(uint8_t*)0x7fff001fecec = 0x6b;
    *(uint8_t*)0x7fff001feceb = 0x99;
    *(uint8_t*)0x7fff001fecea = 0xa1;
    *(uint8_t*)0x7fff001fece9 = 0x51;
    *(uint64_t*)0x7fff001fece8 = v6130;

    // 0x140c6fa37: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x14;
    *(uint8_t*)0x7fff001fecf6 = 0x59;
    *(uint8_t*)0x7fff001fecf5 = 0xc7;
    *(uint8_t*)0x7fff001fecf4 = 0x68;
    *(uint8_t*)0x7fff001fecf3 = 0x50;
    *(uint8_t*)0x7fff001fecf2 = 0xea;
    *(uint8_t*)0x7fff001fecf1 = 0x61;
    *(uint64_t*)0x7fff001fecf0 = v6227;

    // 0x140c6fa42: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6112;

    // 0x140c6fa7f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6317;

    // 0x140c6fab4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xbf;
    *(uint8_t*)0x7fff001fed5e = 0xa7;
    *(uint8_t*)0x7fff001fed5d = 0x3c;
    *(uint8_t*)0x7fff001fed5c = 0xc5;
    *(uint8_t*)0x7fff001fed5b = 0xdf;
    *(uint8_t*)0x7fff001fed5a = 0xee;
    *(uint8_t*)0x7fff001fed59 = 0xcf;
    *(uint64_t*)0x7fff001fed58 = v6393;

    // 0x140c6faff: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6460;

    // 0x140c6fb3f: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t294;
    *(uint8_t*)0x7fff001fedf6 = t295;
    *(uint8_t*)0x7fff001fedf5 = t296;
    *(uint8_t*)0x7fff001fedf4 = t297;
    *(uint8_t*)0x7fff001fedf3 = t298;
    *(uint8_t*)0x7fff001fedf2 = t299;
    *(uint8_t*)0x7fff001fedf1 = t300;
    *(uint64_t*)0x7fff001fedf0 = v6575;

    // 0x140c6fbaa: and r12d, 0x38c883
    *(bytes<0>*)<sym> = t301;

    // 0x140c6fbb8: cmp r10d, 0x5425c473
    *(bytes<0>*)<sym> = t302;

    // 0x140c6fbbf: adc r9d, 0
    *(bytes<0>*)<sym> = t303;

    // 0x140c6fbc6: cmp rax, rsi
    *(bytes<0>*)<sym> = t304;

    // 0x140c6fbc9: sbb r9d, r12d
    *(bytes<0>*)<sym> = t305;

    // 0x140c6fbe1: mov dword ptr [r10 + rax], r11d
    *(uint8_t*)0x7fff001fed8b = 0x2b;
    *(uint8_t*)0x7fff001fed8a = 0x48;
    *(uint8_t*)0x7fff001fed89 = 0x14;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x2b481400;

    // 0x140c6fbf6: add r9d, 0x1c6441
    *(bytes<0>*)<sym> = t306;

    // 0x140c6fc11: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6382;

    // 0x140c6fc26: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t307;
    *(uint8_t*)0x7fff001fedd6 = t308;
    *(uint8_t*)0x7fff001fedd5 = t309;
    *(uint8_t*)0x7fff001fedd4 = t310;
    *(uint8_t*)0x7fff001fedd3 = t311;
    *(uint8_t*)0x7fff001fedd2 = t312;
    *(uint8_t*)0x7fff001fedd1 = t313;
    *(uint64_t*)0x7fff001fedd0 = v6853;

    // 0x140c6fc6e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v6933;

    // 0x140c6fcb9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t314;
    *(uint8_t*)0x7fff001fedbe = t315;
    *(uint8_t*)0x7fff001fedbd = t316;
    *(uint8_t*)0x7fff001fedbc = t317;
    *(uint8_t*)0x7fff001fedbb = t318;
    *(uint8_t*)0x7fff001fedba = t319;
    *(uint8_t*)0x7fff001fedb9 = t320;
    *(uint64_t*)0x7fff001fedb8 = v7016;

    // 0x140c6fd1f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t321;
    *(uint8_t*)0x7fff001fedae = t322;
    *(uint8_t*)0x7fff001fedad = t323;
    *(uint8_t*)0x7fff001fedac = t324;
    *(uint8_t*)0x7fff001fedab = t325;
    *(uint8_t*)0x7fff001fedaa = t326;
    *(uint8_t*)0x7fff001feda9 = t327;
    *(uint64_t*)0x7fff001feda8 = v7111;

    // 0x140c6fd5e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t328;
    *(uint8_t*)0x7fff001fede6 = t329;
    *(uint8_t*)0x7fff001fede5 = t330;
    *(uint8_t*)0x7fff001fede4 = t331;
    *(uint8_t*)0x7fff001fede3 = t332;
    *(uint8_t*)0x7fff001fede2 = t333;
    *(uint8_t*)0x7fff001fede1 = t334;
    *(uint64_t*)0x7fff001fede0 = v7173;

    // 0x140c6fe00: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x45;
    *(uint8_t*)0x7fff001fed96 = 0x8b;
    *(uint8_t*)0x7fff001fed95 = 0x65;
    *(uint8_t*)0x7fff001fed94 = 0xc3;
    *(uint8_t*)0x7fff001fed93 = 0x4;
    *(uint8_t*)0x7fff001fed92 = 0x6e;
    *(uint8_t*)0x7fff001fed91 = 0xdf;
    *(uint64_t*)0x7fff001fed90 = v7378;

    // 0x140c6fe2a: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t335;
    *(uint8_t*)0x7fff001fee06 = t336;
    *(uint8_t*)0x7fff001fee05 = t337;
    *(uint8_t*)0x7fff001fee04 = t338;
    *(uint8_t*)0x7fff001fee03 = t339;
    *(uint8_t*)0x7fff001fee02 = t340;
    *(uint8_t*)0x7fff001fee01 = t341;
    *(uint64_t*)0x7fff001fee00 = v7413;

    // 0x140c6fe47: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t342;
    *(uint8_t*)0x7fff001fedce = t343;
    *(uint8_t*)0x7fff001fedcd = t344;
    *(uint8_t*)0x7fff001fedcc = t345;
    *(uint8_t*)0x7fff001fedcb = t346;
    *(uint8_t*)0x7fff001fedca = t347;
    *(uint8_t*)0x7fff001fedc9 = t348;
    *(uint64_t*)0x7fff001fedc8 = v7440;

    // 0x140c6fea8: cmp r8, 0x10
    *(bytes<0>*)<sym> = t349;

    // 0x140c6feb3: adc r8d, 0
    *(bytes<0>*)<sym> = t350;

    // 0x140c6fefd: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t351;
    *(uint8_t*)0x7fff001fedc6 = t352;
    *(uint8_t*)0x7fff001fedc5 = t353;
    *(uint8_t*)0x7fff001fedc4 = t354;
    *(uint8_t*)0x7fff001fedc3 = t355;
    *(uint8_t*)0x7fff001fedc2 = t356;
    *(uint8_t*)0x7fff001fedc1 = t357;
    *(uint64_t*)0x7fff001fedc0 = v7639;

    // 0x140c6ffcc: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t358;
    *(uint8_t*)0x7fff001fedee = t359;
    *(uint8_t*)0x7fff001feded = t360;
    *(uint8_t*)0x7fff001fedec = t361;
    *(uint8_t*)0x7fff001fedeb = t362;
    *(uint8_t*)0x7fff001fedea = t363;
    *(uint8_t*)0x7fff001fede9 = t364;
    *(uint64_t*)0x7fff001fede8 = v7882;

    // 0x140c7008f: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140c700a9: mov dword ptr [rbp - 0xc], ebx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x140c700c3: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140c700e8: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8196;

    // 0x140c70137: sub edx, r13d
    *(bytes<0>*)<sym> = t365;

    // 0x140c701a8: cmp rdi, r8
    *(bytes<0>*)<sym> = t366;

    // 0x140c701b9: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0xbf;
    *(uint8_t*)0x7fff001fee46 = 0xa7;
    *(uint8_t*)0x7fff001fee45 = 0x3c;
    *(uint8_t*)0x7fff001fee44 = 0xc5;
    *(uint8_t*)0x7fff001fee43 = 0xdf;
    *(uint8_t*)0x7fff001fee42 = 0xee;
    *(uint8_t*)0x7fff001fee41 = 0xcf;
    *(uint64_t*)0x7fff001fee40 = v8488;

    // 0x140c701c1: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
    *(uint64_t*)0x7fff001fee48 = v8501;

    // 0x140c701ca: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t374;
    *(uint8_t*)0x7fff001fee76 = t375;
    *(uint8_t*)0x7fff001fee75 = t376;
    *(uint8_t*)0x7fff001fee74 = t377;
    *(uint8_t*)0x7fff001fee73 = t378;
    *(uint8_t*)0x7fff001fee72 = t379;
    *(uint8_t*)0x7fff001fee71 = t380;
    *(uint64_t*)0x7fff001fee70 = v8514;

    // 0x140c701d3: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8527;

    // 0x140c701dc: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t381;
    *(uint8_t*)0x7fff001fee96 = t382;
    *(uint8_t*)0x7fff001fee95 = t383;
    *(uint8_t*)0x7fff001fee94 = t384;
    *(uint8_t*)0x7fff001fee93 = t385;
    *(uint8_t*)0x7fff001fee92 = t386;
    *(uint8_t*)0x7fff001fee91 = t387;
    *(uint64_t*)0x7fff001fee90 = v8540;

    // 0x140c701e8: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t388;
    *(uint8_t*)0x7fff001feece = t389;
    *(uint8_t*)0x7fff001feecd = t390;
    *(uint8_t*)0x7fff001feecc = t391;
    *(uint8_t*)0x7fff001feecb = t392;
    *(uint8_t*)0x7fff001feeca = t393;
    *(uint8_t*)0x7fff001feec9 = t394;
    *(uint64_t*)0x7fff001feec8 = v8553;

    // 0x140c701f4: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t395;
    *(uint8_t*)0x7fff001fef2e = t396;
    *(uint8_t*)0x7fff001fef2d = t397;
    *(uint8_t*)0x7fff001fef2c = t398;
    *(uint8_t*)0x7fff001fef2b = t399;
    *(uint8_t*)0x7fff001fef2a = t400;
    *(uint8_t*)0x7fff001fef29 = t401;
    *(uint64_t*)0x7fff001fef28 = v8566;

    // 0x140c70203: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x45;
    *(uint8_t*)0x7fff001fef36 = 0x8b;
    *(uint8_t*)0x7fff001fef35 = 0x65;
    *(uint8_t*)0x7fff001fef34 = 0xc3;
    *(uint8_t*)0x7fff001fef33 = 0x4;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0xdf;
    *(uint64_t*)0x7fff001fef30 = v8579;

    // 0x140c7020f: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t402;
    *(uint8_t*)0x7fff001fef3e = t403;
    *(uint8_t*)0x7fff001fef3d = t404;
    *(uint8_t*)0x7fff001fef3c = t405;
    *(uint8_t*)0x7fff001fef3b = t406;
    *(uint8_t*)0x7fff001fef3a = t407;
    *(uint8_t*)0x7fff001fef39 = t408;
    *(uint64_t*)0x7fff001fef38 = v8592;

    // 0x140c7021b: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t409;
    *(uint8_t*)0x7fff001fef46 = t410;
    *(uint8_t*)0x7fff001fef45 = t411;
    *(uint8_t*)0x7fff001fef44 = t412;
    *(uint8_t*)0x7fff001fef43 = t413;
    *(uint8_t*)0x7fff001fef42 = t414;
    *(uint8_t*)0x7fff001fef41 = t415;
    *(uint64_t*)0x7fff001fef40 = v8605;

    // 0x140c70227: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t416;
    *(uint8_t*)0x7fff001fef9e = t417;
    *(uint8_t*)0x7fff001fef9d = t418;
    *(uint8_t*)0x7fff001fef9c = t419;
    *(uint8_t*)0x7fff001fef9b = t420;
    *(uint8_t*)0x7fff001fef9a = t421;
    *(uint8_t*)0x7fff001fef99 = t422;
    *(uint64_t*)0x7fff001fef98 = v8618;

    // 0x140c70233: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t423;
    *(uint8_t*)0x7fff001fefb6 = t424;
    *(uint8_t*)0x7fff001fefb5 = t425;
    *(uint8_t*)0x7fff001fefb4 = t426;
    *(uint8_t*)0x7fff001fefb3 = t427;
    *(uint8_t*)0x7fff001fefb2 = t428;
    *(uint8_t*)0x7fff001fefb1 = t429;
    *(uint64_t*)0x7fff001fefb0 = v8631;

    // 0x140c7023b: adc r9d, r11d
    *(bytes<0>*)<sym> = t430;

    // 0x140c7023e: mov dword ptr [r12 + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = 0xb6;
    *(uint8_t*)0x7fff001fefda = 0x80;
    *(uint8_t*)0x7fff001fefd9 = 0xcd;
    *(uint32_t*)0x7fff001fefd8 = 0xb680cd86;

    // 0x140c70246: sub edx, r13d
    *(bytes<0>*)<sym> = t431;

    // 0x140c70249: lea eax, [rdx + r9*2]
    *(bytes<0>*)<sym> = t432;

    // 0x140c7029c: mov dword ptr [r12 + 0x19c], r15d
    *(uint8_t*)0x7fff001fefdf = 0xf7;
    *(uint8_t*)0x7fff001fefde = 0xeb;
    *(uint8_t*)0x7fff001fefdd = 0x8d;
    *(uint8_t*)0x7fff001fefdc = 0xf8;
    *(uint32_t*)0x7fff001fefdc = 0xf7eb8df8;

    // 0x140c702ea: mov dword ptr [r12 + 0x1a0], esi
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0xd6;
    *(uint32_t*)0x7fff001fefe0 = 0x403fd634;

    // 0x140c7030e: mov dword ptr [r12 + 0x1a4], ecx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint32_t*)0x7fff001fefe4 = 0x1;

    // 0x140c70323: mov dword ptr [r12 + 0x1a8], 0xe2ebaa22
    *(uint8_t*)0x7fff001fefeb = 0xe2;
    *(uint8_t*)0x7fff001fefea = 0xeb;
    *(uint8_t*)0x7fff001fefe9 = 0xaa;
    *(uint32_t*)0x7fff001fefe8 = 0xe2ebaa22;

    // 0x140c70336: mov qword ptr [r12 + 0x1ac], rax
    *(uint8_t*)0x7fff001feff3 = 0xf7;
    *(uint8_t*)0x7fff001feff2 = 0x8d;
    *(uint8_t*)0x7fff001feff1 = 0x4c;
    *(uint8_t*)0x7fff001feff0 = 0xb1;
    *(uint8_t*)0x7fff001fefef = 0x72;
    *(uint8_t*)0x7fff001fefee = 0x44;
    *(uint8_t*)0x7fff001fefed = 0xc8;
    *(uint64_t*)0x7fff001fefec = v9011;

    // 0x1403a7a94: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x7a;
    *(uint64_t*)0x7fff001fee38 = 0x1403a7a99;

    // 0x1403a7aa1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x7a;
    *(uint64_t*)0x7fff001feff8 = 0x1403a7aa5;

    // 0x458b65c3046ef498: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = 0xc;
```

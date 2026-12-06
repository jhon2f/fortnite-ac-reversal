# Devirtualized pseudocode — chain bdll_18039a1ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039a1ae` |
| seed | `0x6eefdb04d959fa22` |
| insns_emulated | `1141` |
| expected_insns | `9909` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x1803f081d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f081d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1023 |
| raw mem_writes | 1127 |
| stmts after lifting | 2150 |
| constant-only writes before fold | 1191 |
| constant-only writes after fold  | 1191 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 596 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x1803f080d
   rdx = 0xe5eda20b4adcc5f7
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803f081d
```

## CSE common sub-expressions

```
    t1 = (v2923 - v2921)
    t2 = (v2925 + v2912)
    t3 = (v2941 + v2933)
    t4 = (v3007 - v2921)
    t5 = (v3009 + v2989)
    t6 = (v3017 - v2951)
    t7 = (v3033 + v3025)
    t8 = (v3477 ^ v3475)
    t9 = (v3479 * v3475)
   t10 = (v3490 >> 0x3c)
   t11 = (v3499 >> 0x3a)
   t12 = zext<?>(v3510)
   t13 = (v3503 >> (zext<64>(extract<7:0>(v3492)) & 0x3f))
   t14 = (v3513 ^ v3486)
   t15 = (v3538 * v3475)
   t16 = (v3551 ^ v3549)
   t17 = (v3553 * v3549)
   t18 = (v3564 >> 0x3c)
   t19 = (v3573 >> 0x3a)
   t20 = zext<?>(v3584)
   t21 = (v3577 >> (zext<64>(extract<7:0>(v3566)) & 0x3f))
   t22 = (v3587 ^ v3560)
   t23 = (v3594 * v3549)
   t24 = (v3545 ^ v3601)
   t25 = (v3612 ^ v3605)
   t26 = (v3634 ^ v3632)
   t27 = (v3636 * v3632)
   t28 = (v3647 >> 0x3c)
   t29 = (v3656 >> 0x3a)
   t30 = zext<?>(v3667)
   t31 = (v3660 >> (zext<64>(extract<7:0>(v3649)) & 0x3f))
   t32 = (v3670 ^ v3643)
   t33 = (v3677 * v3632)
   t34 = (v3684 ^ v3601)
   t35 = (v3695 ^ v3688)
   t36 = (v3697 | v3614)
   t37 = concat(0x0, ((v3731 == 1) ? 0x1 : 0x0))
   t38 = (v3750 ^ v3735)
   t39 = (v3752 * v3735)
   t40 = (v3763 >> 0x3c)
   t41 = (v3772 >> 0x3a)
   t42 = zext<?>(v3787)
   t43 = (v3780 >> (zext<64>(extract<7:0>(v3765)) & 0x3f))
   t44 = (v2951 + v3797)
   t45 = (v3790 ^ v3759)
   t46 = (v3807 * v3735)
   t47 = (v3814 ^ v3601)
   t48 = (v3825 ^ v3818)
   t49 = concat(0x0, ((v3839 == 1) ? 0x1 : 0x0))
   t50 = (v3858 ^ v3856)
   t51 = (v3860 * v3856)
   t52 = (v3871 >> 0x3c)
   t53 = (v3880 >> 0x3a)
   t54 = zext<?>(v3891)
   t55 = (v3884 >> (zext<64>(extract<7:0>(v3873)) & 0x3f))
   t56 = zext<?>(v3904)
   t57 = zext<?>(v4024)
   t58 = (v3894 ^ v3867)
   t59 = (v4043 * v3856)
   t60 = (v4050 ^ v3601)
   t61 = (v4069 + v4061)
   t62 = (v4071 * v4025)
   t63 = (v4329 - v4083)
   t64 = (v4539 - v4083)
   t65 = (v4541 - v4339)
   t66 = (v4568 + v4560)
   t67 = (v4593 + v4083)
   t68 = (v4608 - v4606)
   t69 = (v4606 + v4631)
   t70 = (v4764 - v4695)
   t71 = (v5172 - v4083)
   t72 = (v5174 - v4339)
   t73 = (v5190 - v4631)
   t74 = (v5214 + v5206)
   t75 = (v4083 + v3918)
   t76 = (v5224 + v4593)
   t77 = (v5232 + v4631)
   t78 = (v5256 + v5248)
   t79 = zext<?>(v5495)
   t80 = (v5466 * v5505)
   t81 = (v5496 + v5531)
   t82 = (v5539 - v5512)
   t83 = (v5531 + v5590)
   t84 = (v5592 - v5512)
   t85 = (v5594 - v5559)
   t86 = (v5614 * v5590)
   t87 = (v5616 + v5531)
   t88 = (v5620 - v5512)
   t89 = (v5512 + v5429)
   t90 = (v5628 - v5559)
   t91 = (v5636 + v5559)
   t92 = (v5644 - v5610)
   t93 = (v5652 + v5610)
   t94 = (v5676 + v5668)
   t95 = zext<?>(v5732)
   t96 = zext<?>(v5735)
   t97 = zext<?>(v5743)
   t98 = zext<?>(v5746)
   t99 = (v5754 >> 0x1a)
  t100 = zext<?>(v5763)
  t101 = zext<?>(v5766)
  t102 = concat(0x0, (((~(v5792) & ~(v5796)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v5800)
  t104 = zext<?>(v5809)
  t105 = zext<?>(v5818)
  t106 = (v5810 << 0x1a)
  t107 = (v5747 | v5826)
  t108 = (v5840 >> 0x34)
  t109 = zext<?>(v5856)
  t110 = concat(0x0, (((~(v5874) & ~(v5878)) == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, ((v5894 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5898)
  t113 = zext<?>(v5906)
  t114 = zext<?>(v5914)
  t115 = (v5923 & v5833)
  t116 = (v5915 << 0x34)
  t117 = (v5925 - v5939)
  t118 = (v5941 + v5932)
  t119 = (v5949 * v5516)
  t120 = (v5939 + v5957)
  t121 = zext<?>(v6123)
  t122 = zext<?>(v6132)
  t123 = zext<?>(v6149)
  t124 = zext<?>(v6158)
  t125 = zext<?>(v6180)
  t126 = zext<?>(v6188)
  t127 = (v6193 ^ v6191)
  t128 = (v6195 * v6191)
  t129 = (v6206 >> 0x3c)
  t130 = concat(extract<63:8>(v5730), 0xd0)
  t131 = zext<?>(v6219)
  t132 = (v6215 >> 0x10)
  t133 = zext<?>(v6229)
  t134 = (v6222 >> (zext<64>(extract<7:0>(v6208)) & 0x3f))
  t135 = concat(extract<63:8>(v6239), (extract<7:0>(v6132) & extract<7:0>(v6180)))
  t136 = concat(extract<63:8>(v6239), ((extract<7:0>(v6132) & extract<7:0>(v6180)) ^ extract<7:0>(v6132)))
  t137 = (v6232 ^ v6202)
  t138 = (v6255 * v6191)
  t139 = (v6268 ^ v6266)
  t140 = (v6270 * v6266)
  t141 = (v6281 >> 0x3c)
  t142 = zext<?>(v6292)
  t143 = (v6290 >> 0x10)
  t144 = zext<?>(v6302)
  t145 = (v6295 >> (zext<64>(extract<7:0>(v6283)) & 0x3f))
  t146 = (v6305 ^ v6277)
  t147 = (v6312 * v6266)
  t148 = (v6262 ^ v6319)
  t149 = (v6330 ^ v6323)
  t150 = (v6341 ^ v6339)
  t151 = (v6343 * v6339)
  t152 = (v6354 >> 0x3c)
  t153 = zext<?>(v6365)
  t154 = (v6363 >> 0x10)
  t155 = zext<?>(v6375)
  t156 = (v6368 >> (zext<64>(extract<7:0>(v6356)) & 0x3f))
  t157 = (v6378 ^ v6350)
  t158 = (v6385 * v6339)
  t159 = (v6392 ^ v6319)
  t160 = (v6403 ^ v6396)
  t161 = (v6405 | v6332)
  t162 = (v6189 ^ v6419)
  t163 = (v6421 * v6419)
  t164 = (v6432 >> 0x3c)
  t165 = zext<?>(v6443)
  t166 = (v6441 >> 0x10)
  t167 = zext<?>(v6453)
  t168 = (v6446 >> (zext<64>(extract<7:0>(v6434)) & 0x3f))
  t169 = (v6456 ^ v6428)
  t170 = (v6463 * v6419)
  t171 = (v6470 ^ v6319)
  t172 = (v6481 ^ v6474)
  t173 = (v6483 | v6412)
  t174 = concat(extract<63:8>(v6239), ~(((extract<7:0>(v6132) & extract<7:0>(v6180)) ^ extract<7:0>(v6132))))
  t175 = concat(extract<63:8>(v6529), ((v6534 == 0) ? 0x1 : 0x0))
  t176 = concat(extract<63:8>(v6529), (((v6534 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6132) & extract<7:0>(v6180)) ^ extract<7:0>(v6132)))))
  t177 = concat(extract<63:8>(v6181), (extract<7:0>(v6180) & (((v6534 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6132) & extract<7:0>(v6180)) ^ extract<7:0>(v6132))))))
  t178 = concat(extract<63:8>(v6181), ((extract<7:0>(v6180) & (((v6534 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6132) & extract<7:0>(v6180)) ^ extract<7:0>(v6132))))) ^ (((v6534 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6132) & extract<7:0>(v6180)) ^ extract<7:0>(v6132))))))
  t179 = zext<?>(v6562)
  t180 = zext<?>(v6575)
  t181 = zext<?>(v6584)
  t182 = zext<?>(v6592)
  t183 = zext<?>(v6784)
  t184 = zext<?>(v6795)
  t185 = concat(0x0, (((~(v6812) & ~(v6816)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6820)
  t187 = zext<?>(v6829)
  t188 = zext<?>(v6838)
  t189 = (v6830 << 0x17)
  t190 = (v6593 | v6846)
  t191 = concat(extract<63:8>(v6839), (((~(v6923) & ~(v6927)) == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, ((((~(v6812) & ~(v6816)) == 1) ? 0x1 : 0x0) | (((~(v6923) & ~(v6927)) == 1) ? 0x1 : 0x0)))
  t193 = zext<?>(v6954)
  t194 = zext<?>(v6964)
  t195 = zext<?>(v6967)
  t196 = zext<?>(v6970)
  t197 = (v6978 & v6853)
  t198 = (v6971 << 0x2e)
  t199 = (v6980 - v6994)
  t200 = (v6996 + v6987)
  t201 = -(v6994)
  t202 = (v6994 + v7062)
  t203 = (v5957 + v7062)
  t204 = (v7074 - v7062)
  t205 = (v7082 - v7062)
  t206 = -(v7092)
  t207 = (v7090 + v7133)
  t208 = (v7100 - v7133)
  t209 = (v7108 - v7133)
  t210 = (v7216 * v5505)
  t211 = (v7224 + v7204)
  t212 = (v7257 & 0xffffffffffffff00)
  t213 = (v7259 - v7228)
  t214 = (v7266 + v7274)
  t215 = (v7284 + v7228)
  t216 = (v7255 - v7288)
  t217 = (v7304 + v7288)
  t218 = (v7529 - v7515)
  t219 = (v7525 - v7515)
  t220 = (v7605 - v7603)
  t221 = (v7640 + v7603)
  t222 = (v7654 | v3614)
  t223 = (v7656 | v3697)
  t224 = concat(0x0, ((v7689 == 0) ? 0x1 : 0x0))
  t225 = zext<?>(v7772)
  t226 = zext<?>(v7780)
  t227 = (v7781 * v7669)
  t228 = (v7788 + v7667)
  t229 = -(v7798)
  t230 = (v7044 - v7798)
  t231 = (v7820 - v7798)
  t232 = (v7852 - v7840)
  t233 = (v7860 + v7840)
  t234 = (v7909 + v2833)
  t235 = (v7926 - v7916)
  t236 = (v7938 + v7930)
  t237 = (v7940 + v4521)
  t238 = (v7928 - v7916)
  t239 = (v7988 + v7980)
  t240 = (v7930 + v5154)
  t241 = (v7990 - v8010)
  t242 = (v8014 + 0x6cc08)
  t243 = (v8036 - v8010)
  t244 = (v8060 + v8052)
  t245 = (v8070 + v8010)
  t246 = (v8094 + v8086)
  t247 = (v8154 * v4025)
  t248 = -(v8162)
  t249 = (v8174 + v8166)
  t250 = (v8166 - v8184)
  t251 = (v8196 + v8188)
  t252 = (v8218 + v8210)
  t253 = (v8210 - v8228)
  t254 = (v8240 + v8232)
  t255 = (v8262 + v8254)
  t256 = (v8276 + v8162)
  t257 = (v8284 + v8184)
  t258 = (v8300 + v8228)
  t259 = (v8332 + v8324)
  t260 = (v8334 + v5331)
  t261 = extract<63:56>(v2059)
  t262 = extract<55:48>(v2059)
  t263 = extract<47:40>(v2059)
  t264 = extract<39:32>(v2059)
  t265 = extract<31:24>(v2059)
  t266 = extract<23:16>(v2059)
  t267 = extract<15:8>(v2059)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2056)
  t276 = extract<55:48>(v2056)
  t277 = extract<47:40>(v2056)
  t278 = extract<39:32>(v2056)
  t279 = extract<31:24>(v2056)
  t280 = extract<23:16>(v2056)
  t281 = extract<15:8>(v2056)
  t282 = extract<63:56>(v2048)
  t283 = extract<55:48>(v2048)
  t284 = extract<47:40>(v2048)
  t285 = extract<39:32>(v2048)
  t286 = extract<31:24>(v2048)
  t287 = extract<23:16>(v2048)
  t288 = extract<15:8>(v2048)
  t289 = extract<63:56>(v2049)
  t290 = extract<55:48>(v2049)
  t291 = extract<47:40>(v2049)
  t292 = extract<39:32>(v2049)
  t293 = extract<31:24>(v2049)
  t294 = extract<23:16>(v2049)
  t295 = extract<15:8>(v2049)
  t296 = extract<63:56>(v2055)
  t297 = extract<55:48>(v2055)
  t298 = extract<47:40>(v2055)
  t299 = extract<39:32>(v2055)
  t300 = extract<31:24>(v2055)
  t301 = extract<23:16>(v2055)
  t302 = extract<15:8>(v2055)
  t303 = extract<63:56>(v2054)
  t304 = extract<55:48>(v2054)
  t305 = extract<47:40>(v2054)
  t306 = extract<39:32>(v2054)
  t307 = extract<31:24>(v2054)
  t308 = extract<23:16>(v2054)
  t309 = extract<15:8>(v2054)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2247)
  t318 = extract<55:48>(v2247)
  t319 = extract<47:40>(v2247)
  t320 = extract<39:32>(v2247)
  t321 = extract<31:24>(v2247)
  t322 = extract<23:16>(v2247)
  t323 = extract<15:8>(v2247)
  t324 = extract<63:56>(v2058)
  t325 = extract<55:48>(v2058)
  t326 = extract<47:40>(v2058)
  t327 = extract<39:32>(v2058)
  t328 = extract<31:24>(v2058)
  t329 = extract<23:16>(v2058)
  t330 = extract<15:8>(v2058)
  t331 = extract<63:56>(v2053)
  t332 = extract<55:48>(v2053)
  t333 = extract<47:40>(v2053)
  t334 = extract<39:32>(v2053)
  t335 = extract<31:24>(v2053)
  t336 = extract<23:16>(v2053)
  t337 = extract<15:8>(v2053)
  t338 = extract<63:56>(v2057)
  t339 = extract<55:48>(v2057)
  t340 = extract<47:40>(v2057)
  t341 = extract<39:32>(v2057)
  t342 = extract<31:24>(v2057)
  t343 = extract<23:16>(v2057)
  t344 = extract<15:8>(v2057)
  t345 = extract<63:56>(v2833)
  t346 = extract<55:48>(v2833)
  t347 = extract<47:40>(v2833)
  t348 = extract<39:32>(v2833)
  t349 = extract<31:24>(v2833)
  t350 = extract<23:16>(v2833)
  t351 = extract<15:8>(v2833)
  t352 = extract<31:0>(v3492)
  t353 = extract<31:0>(v3566)
  t354 = extract<63:56>(v3614)
  t355 = extract<55:48>(v3614)
  t356 = extract<47:40>(v3614)
  t357 = extract<39:32>(v3614)
  t358 = extract<31:24>(v3614)
  t359 = extract<23:16>(v3614)
  t360 = extract<15:8>(v3614)
  t361 = extract<31:0>(v3649)
  t362 = extract<63:56>(v3697)
  t363 = extract<55:48>(v3697)
  t364 = extract<47:40>(v3697)
  t365 = extract<39:32>(v3697)
  t366 = extract<31:24>(v3697)
  t367 = extract<23:16>(v3697)
  t368 = extract<15:8>(v3697)
  t369 = extract<63:56>(v2831)
  t370 = extract<55:48>(v2831)
  t371 = extract<47:40>(v2831)
  t372 = extract<39:32>(v2831)
  t373 = extract<31:24>(v2831)
  t374 = extract<23:16>(v2831)
  t375 = extract<15:8>(v2831)
  t376 = extract<31:0>(v3765)
  t377 = extract<63:56>(v3834)
  t378 = extract<55:48>(v3834)
  t379 = extract<47:40>(v3834)
  t380 = extract<39:32>(v3834)
  t381 = extract<31:24>(v3834)
  t382 = extract<23:16>(v3834)
  t383 = extract<15:8>(v3834)
  t384 = extract<31:0>(v3873)
  t385 = extract<15:0>(v2059)
  t386 = zext<?>(v3903)
  t387 = extract<63:56>(v3905)
  t388 = extract<55:48>(v3905)
  t389 = extract<47:40>(v3905)
  t390 = extract<39:32>(v3905)
  t391 = extract<31:24>(v3904)
  t392 = extract<23:16>(v3904)
  t393 = extract<63:56>(v3931)
  t394 = extract<55:48>(v3931)
  t395 = extract<47:40>(v3931)
  t396 = extract<39:32>(v3931)
  t397 = extract<31:24>(v3931)
  t398 = extract<23:16>(v3931)
  t399 = extract<15:8>(v3931)
  t400 = extract<63:56>(v3957)
  t401 = extract<55:48>(v3957)
  t402 = extract<47:40>(v3957)
  t403 = extract<39:32>(v3957)
  t404 = extract<31:24>(v3957)
  t405 = extract<23:16>(v3957)
  t406 = extract<15:8>(v3957)
  t407 = extract<63:56>(v3970)
  t408 = extract<55:48>(v3970)
  t409 = extract<47:40>(v3970)
  t410 = extract<39:32>(v3970)
  t411 = extract<31:24>(v3970)
  t412 = extract<23:16>(v3970)
  t413 = extract<15:8>(v3970)
  t414 = (extract<31:0>(v3854) & extract<31:0>(v3733))
  t415 = extract<63:56>(v4025)
  t416 = extract<55:48>(v4025)
  t417 = extract<47:40>(v4025)
  t418 = extract<39:32>(v4025)
  t419 = extract<31:24>(v4024)
  t420 = extract<23:16>(v4024)
  t421 = extract<15:8>(v4024)
  t422 = extract<63:56>(v4339)
  t423 = extract<55:48>(v4339)
  t424 = extract<47:40>(v4339)
  t425 = extract<39:32>(v4339)
  t426 = extract<31:24>(v4339)
  t427 = extract<23:16>(v4339)
  t428 = extract<15:8>(v4339)
  t429 = extract<63:56>(v4593)
  t430 = extract<55:48>(v4593)
  t431 = extract<47:40>(v4593)
  t432 = extract<39:32>(v4593)
  t433 = extract<31:24>(v4593)
  t434 = extract<23:16>(v4593)
  t435 = extract<15:8>(v4593)
  t436 = extract<63:56>(v5331)
  t437 = extract<55:48>(v5331)
  t438 = extract<47:40>(v5331)
  t439 = extract<39:32>(v5331)
  t440 = extract<31:24>(v5331)
  t441 = extract<23:16>(v5331)
  t442 = extract<15:8>(v5331)
  t443 = (v3904 >> 0x13)
  t444 = extract<63:56>(v5505)
  t445 = extract<55:48>(v5505)
  t446 = extract<47:40>(v5505)
  t447 = extract<39:32>(v5505)
  t448 = extract<63:56>(v5690)
  t449 = extract<55:48>(v5690)
  t450 = extract<47:40>(v5690)
  t451 = extract<39:32>(v5690)
  t452 = extract<31:24>(v5690)
  t453 = extract<23:16>(v5690)
  t454 = extract<15:8>(v5690)
  t455 = extract<31:0>(v5730)
  t456 = (v5732 & 0x3ffffff)
  t457 = extract<31:0>((v5720 + v5730))
  t458 = (v5743 & 0x3ffffff)
  t459 = extract<31:0>(v5756)
  t460 = (v5763 & 0x3ffffff)
  t461 = (v5735 - v5746)
  t462 = (0x4ff3eb3f + extract<31:0>(v5798))
  t463 = (extract<31:0>(v5756) + v5800)
  t464 = (0x3ffffff & v5809)
  t465 = (0x793 + extract<31:0>(v5842))
  t466 = (v5766 - v5818)
  t467 = (v5800 & 0x3ffffff)
  t468 = (extract<31:0>(v5896) & extract<31:0>(v5798))
  t469 = (v5898 | extract<31:0>(v5880))
  t470 = (v5906 + v5856)
  t471 = extract<63:56>(v5961)
  t472 = extract<55:48>(v5961)
  t473 = extract<47:40>(v5961)
  t474 = extract<39:32>(v5961)
  t475 = extract<31:24>(v5961)
  t476 = extract<23:16>(v5961)
  t477 = extract<15:8>(v5961)
  t478 = (0x9 - extract<31:0>(v6121))
  t479 = (v6123 >> 0x1f)
  t480 = (0x7c3d3212 + extract<31:0>(v6121))
  t481 = (v6149 + 0xccc08e39)
  t482 = extract<63:56>(v6159)
  t483 = extract<55:48>(v6159)
  t484 = extract<47:40>(v6159)
  t485 = extract<39:32>(v6159)
  t486 = extract<31:24>(v6158)
  t487 = extract<23:16>(v6158)
  t488 = extract<15:8>(v6158)
  t489 = (v6158 >> 0x1f)
  t490 = extract<31:0>(v6121)
  t491 = extract<31:0>(v6217)
  t492 = extract<31:0>(v6208)
  t493 = extract<31:0>(v6283)
  t494 = extract<31:0>(v6356)
  t495 = extract<31:0>(v6434)
  t496 = ((extract<7:0>(v6180) & (((v6534 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6132) & extract<7:0>(v6180)) ^ extract<7:0>(v6132))))) ^ (((v6534 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6132) & extract<7:0>(v6180)) ^ extract<7:0>(v6132)))))
  t497 = zext<?>(v6561)
  t498 = (v6562 + 0x7ffed0)
  t499 = (v6562 & 0x7fffff)
  t500 = (v6575 & 0x7fffff)
  t501 = zext<?>(v6778)
  t502 = (v6784 & 0x7fffff)
  t503 = (v6584 - v6592)
  t504 = (v6784 + 0x7fffff)
  t505 = (v6820 + extract<31:0>(v6818))
  t506 = (0x7fffff & v6829)
  t507 = (v6795 - v6838)
  t508 = zext<?>(v6948)
  t509 = ((((~(v6812) & ~(v6816)) == 1) ? 0x1 : 0x0) | (((~(v6923) & ~(v6927)) == 1) ? 0x1 : 0x0))
  t510 = zext<?>(v6963)
  t511 = extract<31:0>((v6955 + v6965))
  t512 = (v6967 - 0x1)
  t513 = extract<63:56>(v7711)
  t514 = extract<55:48>(v7711)
  t515 = extract<47:40>(v7711)
  t516 = extract<39:32>(v7711)
  t517 = extract<31:24>(v7711)
  t518 = extract<23:16>(v7711)
  t519 = extract<15:8>(v7711)
  t520 = extract<63:56>(v7724)
  t521 = extract<55:48>(v7724)
  t522 = extract<47:40>(v7724)
  t523 = extract<39:32>(v7724)
  t524 = extract<31:24>(v7724)
  t525 = extract<23:16>(v7724)
  t526 = extract<15:8>(v7724)
  t527 = extract<63:56>(v7187)
  t528 = extract<55:48>(v7187)
  t529 = extract<47:40>(v7187)
  t530 = extract<39:32>(v7187)
  t531 = extract<31:24>(v7187)
  t532 = extract<23:16>(v7187)
  t533 = extract<15:8>(v7187)
  t534 = extract<63:56>(v7573)
  t535 = extract<55:48>(v7573)
  t536 = extract<47:40>(v7573)
  t537 = extract<39:32>(v7573)
  t538 = extract<31:24>(v7573)
  t539 = extract<23:16>(v7573)
  t540 = extract<15:8>(v7573)
  t541 = extract<63:56>(v7652)
  t542 = extract<55:48>(v7652)
  t543 = extract<47:40>(v7652)
  t544 = extract<39:32>(v7652)
  t545 = extract<31:24>(v7652)
  t546 = extract<23:16>(v7652)
  t547 = extract<15:8>(v7652)
  t548 = (0x1 & extract<31:0>(v7691))
  t549 = (v7772 | 0x1)
  t550 = extract<63:56>(v7888)
  t551 = extract<55:48>(v7888)
  t552 = extract<47:40>(v7888)
  t553 = extract<39:32>(v7888)
  t554 = extract<31:24>(v7888)
  t555 = extract<23:16>(v7888)
  t556 = extract<15:8>(v7888)
  t557 = extract<63:56>(v8108)
  t558 = extract<55:48>(v8108)
  t559 = extract<47:40>(v8108)
  t560 = extract<39:32>(v8108)
  t561 = extract<31:24>(v8108)
  t562 = extract<23:16>(v8108)
  t563 = extract<15:8>(v8108)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181578932: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809f1ed5: mov rbp, rsp
    rbp = v2809;

    // 0x1809f1edf: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x1809f1ee7: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1809f1ef6: mov rcx, qword ptr [r12 + 0x1b0]
    rcx = v2770;

    // 0x1809f1f29: mov rsi, rdx
    rsi = v2895;

    // 0x1809f1f3d: mov rdx, rcx
    rdx = v2846;

    // 0x1809f1f47: mov rcx, rdi
    rcx = v2833;

    // 0x1809f1f4a: sub rcx, r8
    rcx = t1;

    // 0x1809f1f4d: add rcx, rax
    rcx = t2;

    // 0x1809f1f5a: add r9, rcx
    r9 = t3;

    // 0x1809f1f5d: imul r9, rsi
    r9 = v2943;

    // 0x1809f1f78: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2755;

    // 0x1809f1f91: mov rcx, r10
    rcx = v2831;

    // 0x1809f1f94: sub rcx, r8
    rcx = t4;

    // 0x1809f1f97: add rcx, rax
    rcx = t5;

    // 0x1809f1f9a: sub rcx, r9
    rcx = t6;

    // 0x1809f1fa7: add r13, rcx
    r13 = t7;

    // 0x1809f1fb4: mov r8, r14
    r8 = v2985;

    // 0x1809f1fbe: mov rax, r8
    rax = v3054;

    // 0x1809f1fcd: mov r11, r8
    r11 = v3054;

    // 0x1809f1fda: xor r11, r8
    r11 = v3054;

    // 0x1809f1feb: mov rdx, r14
    rdx = v2985;

    // 0x1809f1ff5: mov rax, r14
    rax = v3126;

    // 0x1809f1ffc: mov rdi, r14
    rdi = v3126;

    // 0x1809f2009: xor rdi, r14
    rdi = v3126;

    // 0x1809f202a: mov r14, rdx
    r14 = v3117;

    // 0x1809f2034: mov rax, r14
    rax = v3198;

    // 0x1809f203b: mov r15, r14
    r15 = v3198;

    // 0x1809f2048: xor r15, r14
    r15 = v3198;

    // 0x1809f2069: mov r15, rdx
    r15 = v3117;

    // 0x1809f2077: mov rax, r15
    rax = v3280;

    // 0x1809f2085: mov r12, r15
    r12 = v3280;

    // 0x1809f2092: xor r12, r15
    r12 = v3280;

    // 0x1809f20a9: imul r13, rsi
    r13 = v3035;

    // 0x1809f20c8: mov r15, rdx
    r15 = v3117;

    // 0x1809f20d2: mov rax, r15
    rax = v3393;

    // 0x1809f20d9: mov r12, r15
    r12 = v3393;

    // 0x1809f20e6: xor r12, r15
    r12 = v3393;

    // 0x1809f2109: mov r12, rax
    r12 = v3471;

    // 0x1809f2116: mov r15, r10
    r15 = v2831;

    // 0x1809f2119: xor r15, rdi
    r15 = t8;

    // 0x1809f211c: imul r15, rdi
    r15 = t9;

    // 0x1809f2120: mov rax, r15
    rax = v3486;

    // 0x1809f2123: shr rax, 0x3c
    rax = t10;

    // 0x1809f2127: mov r14, r15
    r14 = v3486;

    // 0x1809f212c: shr r14, cl
    r14 = t11;

    // 0x1809f212f: mov ecx, eax
    rcx = t12;

    // 0x1809f2131: shr r14, cl
    r14 = t13;

    // 0x1809f213e: xor r14, r15
    r14 = t14;

    // 0x1809f2141: imul r14, rdi
    r14 = t15;

    // 0x1809f214f: mov r15, r10
    r15 = v2831;

    // 0x1809f2152: xor r15, r11
    r15 = t16;

    // 0x1809f2155: imul r15, r11
    r15 = t17;

    // 0x1809f2159: mov rax, r15
    rax = v3560;

    // 0x1809f215c: shr rax, 0x3c
    rax = t18;

    // 0x1809f2160: mov rdi, r15
    rdi = v3560;

    // 0x1809f2165: shr rdi, cl
    rdi = t19;

    // 0x1809f2168: mov ecx, eax
    rcx = t20;

    // 0x1809f216a: shr rdi, cl
    rdi = t21;

    // 0x1809f216d: xor rdi, r15
    rdi = t22;

    // 0x1809f2170: imul rdi, r11
    rdi = t23;

    // 0x1809f2174: xor r14, rdi
    r14 = t24;

    // 0x1809f2181: xor rdx, r14
    rdx = t25;

    // 0x1809f2195: mov r14, r10
    r14 = v2831;

    // 0x1809f2198: xor r14, r11
    r14 = t26;

    // 0x1809f219b: imul r14, r11
    r14 = t27;

    // 0x1809f219f: mov rax, r14
    rax = v3643;

    // 0x1809f21a2: shr rax, 0x3c
    rax = t28;

    // 0x1809f21a6: mov r15, r14
    r15 = v3643;

    // 0x1809f21ab: shr r15, cl
    r15 = t29;

    // 0x1809f21ae: mov ecx, eax
    rcx = t30;

    // 0x1809f21b0: shr r15, cl
    r15 = t31;

    // 0x1809f21b3: xor r15, r14
    r15 = t32;

    // 0x1809f21b6: imul r15, r11
    r15 = t33;

    // 0x1809f21ba: xor r15, rdi
    r15 = t34;

    // 0x1809f21c7: xor rax, r15
    rax = t35;

    // 0x1809f21d8: or rax, rdx
    rax = t36;

    // 0x1809f21db: sete r14b
    r14 = t37;

    // 0x1809f21e9: mov rsi, r10
    rsi = v2831;

    // 0x1809f21f3: mov r15, r10
    r15 = v2831;

    // 0x1809f21f6: xor r15, r11
    r15 = t38;

    // 0x1809f21f9: imul r15, r11
    r15 = t39;

    // 0x1809f21fd: mov rax, r15
    rax = v3759;

    // 0x1809f2200: shr rax, 0x3c
    rax = t40;

    // 0x1809f2204: mov r12, r15
    r12 = v3759;

    // 0x1809f220c: shr r12, cl
    r12 = t41;

    // 0x1809f220f: mov ecx, eax
    rcx = t42;

    // 0x1809f2211: shr r12, cl
    r12 = t43;

    // 0x1809f221b: add r9, rax
    r9 = t44;

    // 0x1809f221e: xor r12, r15
    r12 = t45;

    // 0x1809f2221: imul r12, r11
    r12 = t46;

    // 0x1809f2225: xor r12, rdi
    r12 = t47;

    // 0x1809f2234: xor rcx, r12
    rcx = t48;

    // 0x1809f223e: sete al
    rax = t49;

    // 0x1809f2241: mov r11, rax
    r11 = v3852;

    // 0x1809f224e: mov r15, rsi
    r15 = v3737;

    // 0x1809f2251: xor r15, r10
    r15 = t50;

    // 0x1809f2254: imul r15, r10
    r15 = t51;

    // 0x1809f2258: mov rax, r15
    rax = v3867;

    // 0x1809f225b: shr rax, 0x3c
    rax = t52;

    // 0x1809f225f: mov r12, r15
    r12 = v3867;

    // 0x1809f2264: shr r12, cl
    r12 = t53;

    // 0x1809f2267: mov ecx, eax
    rcx = t54;

    // 0x1809f2269: shr r12, cl
    r12 = t55;

    // 0x1809f226c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x1809f2273: movzx eax, word ptr [rcx + 8]
    rax = t56;

    // 0x1809f227b: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1809f2285: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x1809f228d: mov rax, qword ptr [rcx + 0x50]
    rax = v2234;

    // 0x1809f2298: mov rax, qword ptr [rcx + 0x78]
    rax = v2048;

    // 0x1809f22a0: mov rax, qword ptr [rcx + 0x80]
    rax = v2049;

    // 0x1809f22ae: mov rax, qword ptr [rcx + 0x170]
    rax = v2411;

    // 0x1809f22b9: mov rax, qword ptr [rcx + 0x198]
    rax = v2729;

    // 0x1809f22c7: mov rax, qword ptr [rcx + 0x1a0]
    rax = v2742;

    // 0x1809f22da: and r11d, r14d
    r11 = t57;

    // 0x1809f22e4: xor r12, r15
    r12 = t58;

    // 0x1809f22e7: imul r12, r10
    r12 = t59;

    // 0x1809f22eb: xor r12, rdi
    r12 = t60;

    // 0x1809f22ee: sub r12, r8
    r12 = v4054;

    // 0x1809f22fb: add rax, r12
    rax = t61;

    // 0x1809f22fe: imul rax, r11
    rax = t62;

    // 0x1809f2302: add rax, r8
    rax = v4079;

    // 0x1809f230f: mov rdi, rbx
    rdi = v4022;

    // 0x1809f2312: xor rdi, r9
    rdi = v4091;

    // 0x1809f2319: mov rsi, rdi
    rsi = v4102;

    // 0x1809f2320: mov r11, qword ptr [rbp - 0x20]
    r11 = v2919;

    // 0x1809f232f: mov r8, rdi
    r8 = v4102;

    // 0x1809f233a: shr r8, cl
    r8 = v4138;

    // 0x1809f234a: mov r14, rbx
    r14 = v4022;

    // 0x1809f234d: xor r14, r10
    r14 = v4161;

    // 0x1809f2354: mov rsi, r14
    rsi = v4172;

    // 0x1809f235b: mov rdi, r14
    rdi = v4172;

    // 0x1809f2381: mov r10, rbx
    r10 = v4022;

    // 0x1809f2384: xor r10, r9
    r10 = v4227;

    // 0x1809f238b: mov rsi, r10
    rsi = v4238;

    // 0x1809f2392: mov r14, r10
    r14 = v4238;

    // 0x1809f23c7: mov r8, qword ptr [rbp - 0x18]
    r8 = v2895;

    // 0x1809f23dc: sub r13, rax
    r13 = t63;

    // 0x1809f23df: imul r13, rdx
    r13 = v4331;

    // 0x1809f23f4: mov r14, rbx
    r14 = v4022;

    // 0x1809f23f7: xor r14, r10
    r14 = v4352;

    // 0x1809f23fe: mov rsi, r14
    rsi = v4363;

    // 0x1809f2405: mov r15, r14
    r15 = v4363;

    // 0x1809f2421: mov r11, r8
    r11 = v4411;

    // 0x1809f2443: mov r10, rbx
    r10 = v4022;

    // 0x1809f2446: xor r10, r9
    r10 = v4446;

    // 0x1809f244d: mov rsi, r10
    rsi = v4457;

    // 0x1809f2454: mov r8, r10
    r8 = v4457;

    // 0x1809f247d: mov rcx, r8
    rcx = v4521;

    // 0x1809f2480: sub rcx, rax
    rcx = t64;

    // 0x1809f2487: sub rcx, r13
    rcx = t65;

    // 0x1809f2494: add r15, rcx
    r15 = t66;

    // 0x1809f249b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2919;

    // 0x1809f24a4: lea rdx, [r15 + r13]
    rdx = v4339;

    // 0x1809f24ac: lea r9, [rdx + rax]
    r9 = t67;

    // 0x1809f24ba: sub r10, r9
    r10 = t68;

    // 0x1809f24c4: imul r10, rcx
    r10 = v4610;

    // 0x1809f24c8: mov r11, rbx
    r11 = v4022;

    // 0x1809f24cb: mov r13, rbx
    r13 = v4022;

    // 0x1809f24f9: add r9, r10
    r9 = t69;

    // 0x1809f2506: mov rsi, rbx
    rsi = v4022;

    // 0x1809f2509: xor rsi, r14
    rsi = v4703;

    // 0x1809f2510: mov r12, rsi
    r12 = v4714;

    // 0x1809f251f: mov rdi, rsi
    rdi = v4714;

    // 0x1809f2537: sub r8, r9
    r8 = t70;

    // 0x1809f254b: mov rsi, r11
    rsi = v4635;

    // 0x1809f254e: xor rsi, r9
    rsi = v4785;

    // 0x1809f2555: mov r12, rsi
    r12 = v4796;

    // 0x1809f255c: mov r14, rsi
    r14 = v4796;

    // 0x1809f2567: shr r14, cl
    r14 = v4813;

    // 0x1809f258b: mov rsi, r11
    rsi = v4635;

    // 0x1809f258e: xor rsi, r14
    rsi = v4856;

    // 0x1809f2595: mov rdx, rsi
    rdx = v4867;

    // 0x1809f259c: mov r12, rsi
    r12 = v4867;

    // 0x1809f25dc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2972;

    // 0x1809f2604: mov r14, r11
    r14 = v4635;

    // 0x1809f2607: xor r14, r9
    r14 = v5003;

    // 0x1809f260e: mov rsi, r14
    rsi = v5025;

    // 0x1809f2615: mov r12, r14
    r12 = v5025;

    // 0x1809f2647: mov r12, rsi
    r12 = v5092;

    // 0x1809f2654: xor r11, rdx
    r11 = v5101;

    // 0x1809f265b: mov rsi, r11
    rsi = v5110;

    // 0x1809f2662: mov r14, r11
    r14 = v5110;

    // 0x1809f2680: mov rcx, r14
    rcx = v5154;

    // 0x1809f2683: sub rcx, rax
    rcx = t71;

    // 0x1809f2686: sub rcx, qword ptr [rbp - 0x30]
    rcx = t72;

    // 0x1809f268a: sub rcx, r15
    rcx = v5182;

    // 0x1809f268d: sub rcx, r10
    rcx = t73;

    // 0x1809f2690: sub rcx, r8
    rcx = v5198;

    // 0x1809f269d: add rdi, rcx
    rdi = t74;

    // 0x1809f26a0: add rax, qword ptr [rbp - 0xa8]
    rax = t75;

    // 0x1809f26a7: add rax, qword ptr [rbp - 0x38]
    rax = t76;

    // 0x1809f26ab: add rax, r10
    rax = t77;

    // 0x1809f26ae: add rax, r8
    rax = v5240;

    // 0x1809f26bb: add rcx, rax
    rcx = t78;

    // 0x1809f26be: mov rdx, rcx
    rdx = v5258;

    // 0x1809f26cb: mov r10, qword ptr [rbp - 0x58]
    r10 = v3117;

    // 0x1809f26cf: mov r8, r10
    r8 = v5270;

    // 0x1809f26d9: mov rsi, r8
    rsi = v5281;

    // 0x1809f26e0: mov r9, r8
    r9 = v5281;

    // 0x1809f26fb: add rdx, rdi
    rdx = v5266;

    // 0x1809f270c: mov rcx, r10
    rcx = v5270;

    // 0x1809f2716: mov rsi, rcx
    rsi = v5361;

    // 0x1809f271d: mov r10, rcx
    r10 = v5361;

    // 0x1809f2720: mov rdi, rcx
    rdi = v5361;

    // 0x1809f272d: xor r9, r8
    r9 = v5281;

    // 0x1809f2734: xor r10, rdi
    r10 = v5376;

    // 0x1809f2748: mov r13, qword ptr [rbp - 0x20]
    r13 = v2919;

    // 0x1809f2773: mov r14, r13
    r14 = v5427;

    // 0x1809f277c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3905;

    // 0x1809f2780: shr esi, cl
    rsi = t79;

    // 0x1809f2782: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4025;

    // 0x1809f2789: or rcx, qword ptr [rbp - 0xc0]
    rcx = v5503;

    // 0x1809f2790: imul rax, rcx
    rax = t80;

    // 0x1809f2794: mov r11, rcx
    r11 = v5505;

    // 0x1809f27a8: add rsi, rcx
    rsi = t81;

    // 0x1809f27ab: sub rsi, rax
    rsi = t82;

    // 0x1809f27ae: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5547;

    // 0x1809f27b3: mov r8, rsi
    r8 = v5555;

    // 0x1809f27b6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4965;

    // 0x1809f27ba: or rdi, qword ptr [rbp - 0x78]
    rdi = v4618;

    // 0x1809f27c2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4492;

    // 0x1809f27c6: or rsi, rdi
    rsi = v5563;

    // 0x1809f27c9: mov r9, qword ptr [rbp - 0x50]
    r9 = v3931;

    // 0x1809f27cd: lea rdi, [rcx + r9]
    rdi = t83;

    // 0x1809f27d1: sub rdi, rax
    rdi = t84;

    // 0x1809f27d4: sub rdi, r8
    rdi = t85;

    // 0x1809f27d7: imul rdi, rsi
    rdi = v5602;

    // 0x1809f27e5: imul rsi, r9
    rsi = t86;

    // 0x1809f27e9: add rsi, rcx
    rsi = t87;

    // 0x1809f27ec: sub rsi, rax
    rsi = t88;

    // 0x1809f27ef: add rax, rdx
    rax = t89;

    // 0x1809f27f2: sub rsi, r8
    rsi = t90;

    // 0x1809f27f5: add rax, r8
    rax = t91;

    // 0x1809f27f8: sub rsi, rdi
    rsi = t92;

    // 0x1809f27fb: add rax, rdi
    rax = t93;

    // 0x1809f2808: add rcx, rax
    rcx = t94;

    // 0x1809f280f: add rcx, rsi
    rcx = v5678;

    // 0x1809f2835: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2833;

    // 0x1809f283c: mov r8d, r13d
    r8 = t95;

    // 0x1809f283f: and r8d, edx
    r8 = t96;

    // 0x1809f2842: lea ecx, [rax + r13]
    rcx = t97;

    // 0x1809f2846: and ecx, edx
    rcx = t98;

    // 0x1809f2848: mov r9, r13
    r9 = v5730;

    // 0x1809f284b: shr r9, 0x1a
    r9 = t99;

    // 0x1809f284f: mov ebx, r9d
    rbx = t100;

    // 0x1809f2852: and ebx, edx
    rbx = t101;

    // 0x1809f2854: mov rdi, rax
    rdi = v5720;

    // 0x1809f2860: seta sil
    rsi = t102;

    // 0x1809f2864: add edi, esi
    rdi = t103;

    // 0x1809f2866: add r9d, edi
    r9 = t104;

    // 0x1809f2869: and edx, r9d
    rdx = t105;

    // 0x1809f286c: shl r9, 0x1a
    r9 = t106;

    // 0x1809f2870: or rcx, r9
    rcx = t107;

    // 0x1809f2873: mov r8, r13
    r8 = v5730;

    // 0x1809f2876: shr r8, 0x34
    r8 = t108;

    // 0x1809f287e: add eax, r8d
    rax = t109;

    // 0x1809f2886: seta r8b
    r8 = t110;

    // 0x1809f2892: sete dl
    rdx = t111;

    // 0x1809f2895: and edx, esi
    rdx = t112;

    // 0x1809f2897: or edx, r8d
    rdx = t113;

    // 0x1809f289a: add edx, eax
    rdx = t114;

    // 0x1809f28a6: and r10, rcx
    r10 = t115;

    // 0x1809f28a9: shl rdx, 0x34
    rdx = t116;

    // 0x1809f28ad: mov rax, qword ptr [rbp - 0x60]
    rax = v3957;

    // 0x1809f28b1: sub r10, rax
    r10 = t117;

    // 0x1809f28b4: add r10, rdx
    r10 = t118;

    // 0x1809f28b7: imul r10, r11
    r10 = t119;

    // 0x1809f28bb: add rax, r10
    rax = t120;

    // 0x1809f28c2: mov r15, qword ptr [rbp - 0x68]
    r15 = v3983;

    // 0x1809f2926: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2831;

    // 0x1809f292d: sub eax, edx
    rax = t121;

    // 0x1809f292f: shr eax, 0x1f
    rax = t122;

    // 0x1809f293b: add ecx, edx
    rcx = t123;

    // 0x1809f293d: add ecx, 0xccc08e39
    rcx = t124;

    // 0x1809f2947: mov r12d, ecx
    r12 = t124;

    // 0x1809f294a: shr r12d, 0x1f
    r12 = t125;

    // 0x1809f294e: mov edi, edx
    rdi = t126;

    // 0x1809f295a: mov rdx, rdi
    rdx = v6189;

    // 0x1809f295d: xor rdx, r9
    rdx = t127;

    // 0x1809f2960: imul rdx, r9
    rdx = t128;

    // 0x1809f2964: mov rbx, rdx
    rbx = v6202;

    // 0x1809f2967: shr rbx, 0x3c
    rbx = t129;

    // 0x1809f296b: mov rsi, rdx
    rsi = v6202;

    // 0x1809f296e: mov r13b, byte ptr [rbp - 1]
    r13 = t130;

    // 0x1809f2972: mov ecx, r13d
    rcx = t131;

    // 0x1809f2975: shr rsi, cl
    rsi = t132;

    // 0x1809f2978: mov ecx, ebx
    rcx = t133;

    // 0x1809f297a: shr rsi, cl
    rsi = t134;

    // 0x1809f297d: mov ebx, eax
    rbx = t122;

    // 0x1809f297f: and bl, r12b
    rbx = t135;

    // 0x1809f2982: xor bl, al
    rbx = t136;

    // 0x1809f2984: xor rsi, rdx
    rsi = t137;

    // 0x1809f2987: imul rsi, r9
    rsi = t138;

    // 0x1809f2995: mov rdx, rdi
    rdx = v6189;

    // 0x1809f2998: xor rdx, r11
    rdx = t139;

    // 0x1809f299b: imul rdx, r11
    rdx = t140;

    // 0x1809f299f: mov r9, rdx
    r9 = v6277;

    // 0x1809f29a2: shr r9, 0x3c
    r9 = t141;

    // 0x1809f29a6: mov rax, rdx
    rax = v6277;

    // 0x1809f29a9: mov ecx, r13d
    rcx = t142;

    // 0x1809f29ac: shr rax, cl
    rax = t143;

    // 0x1809f29af: mov ecx, r9d
    rcx = t144;

    // 0x1809f29b2: shr rax, cl
    rax = t145;

    // 0x1809f29b5: xor rax, rdx
    rax = t146;

    // 0x1809f29b8: imul rax, r11
    rax = t147;

    // 0x1809f29bc: xor rsi, rax
    rsi = t148;

    // 0x1809f29c9: xor r9, rsi
    r9 = t149;

    // 0x1809f29d6: mov rdx, rdi
    rdx = v6189;

    // 0x1809f29d9: xor rdx, r14
    rdx = t150;

    // 0x1809f29dc: imul rdx, r14
    rdx = t151;

    // 0x1809f29e0: mov rsi, rdx
    rsi = v6350;

    // 0x1809f29e3: shr rsi, 0x3c
    rsi = t152;

    // 0x1809f29e7: mov r11, rdx
    r11 = v6350;

    // 0x1809f29ea: mov ecx, r13d
    rcx = t153;

    // 0x1809f29ed: shr r11, cl
    r11 = t154;

    // 0x1809f29f0: mov ecx, esi
    rcx = t155;

    // 0x1809f29f2: shr r11, cl
    r11 = t156;

    // 0x1809f29f5: xor r11, rdx
    r11 = t157;

    // 0x1809f29f8: imul r11, r14
    r11 = t158;

    // 0x1809f29fc: xor r11, rax
    r11 = t159;

    // 0x1809f2a09: xor rsi, r11
    rsi = t160;

    // 0x1809f2a0c: or rsi, r9
    rsi = t161;

    // 0x1809f2a19: xor rdi, r9
    rdi = t162;

    // 0x1809f2a1c: imul rdi, r9
    rdi = t163;

    // 0x1809f2a20: mov rdx, rdi
    rdx = v6428;

    // 0x1809f2a23: shr rdx, 0x3c
    rdx = t164;

    // 0x1809f2a27: mov r11, rdi
    r11 = v6428;

    // 0x1809f2a2a: mov ecx, r13d
    rcx = t165;

    // 0x1809f2a2d: shr r11, cl
    r11 = t166;

    // 0x1809f2a30: mov ecx, edx
    rcx = t167;

    // 0x1809f2a32: shr r11, cl
    r11 = t168;

    // 0x1809f2a35: xor r11, rdi
    r11 = t169;

    // 0x1809f2a38: imul r11, r9
    r11 = t170;

    // 0x1809f2a3c: xor r11, rax
    r11 = t171;

    // 0x1809f2a49: xor rdx, r11
    rdx = t172;

    // 0x1809f2a60: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4635;

    // 0x1809f2a74: or rdx, rsi
    rdx = t173;

    // 0x1809f2a77: not bl
    rbx = t174;

    // 0x1809f2a79: setne dl
    rdx = t175;

    // 0x1809f2a7c: and dl, bl
    rdx = t176;

    // 0x1809f2a7e: and r12b, dl
    r12 = t177;

    // 0x1809f2a81: xor r12b, dl
    r12 = t178;

    // 0x1809f2a84: movzx edx, r12b
    rdx = t179;

    // 0x1809f2a88: lea r12d, [rdx + r15]
    r12 = t179;

    // 0x1809f2a8c: add edx, r15d
    rdx = t179;

    // 0x1809f2a8f: add edx, 0x7ffed0
    rdx = t180;

    // 0x1809f2a95: and r12d, ecx
    r12 = t181;

    // 0x1809f2a98: and edx, ecx
    rdx = t182;

    // 0x1809f2a9a: mov rbx, r9
    rbx = v6508;

    // 0x1809f2a9d: mov r13, r9
    r13 = v6508;

    // 0x1809f2aad: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3983;

    // 0x1809f2b0c: adc r14d, ebx
    r14 = t183;

    // 0x1809f2b0f: mov r9d, r14d
    r9 = t183;

    // 0x1809f2b12: and r9d, ecx
    r9 = t184;

    // 0x1809f2b1a: seta al
    rax = t185;

    // 0x1809f2b1d: add r14d, ecx
    r14 = t186;

    // 0x1809f2b20: add r14d, eax
    r14 = t187;

    // 0x1809f2b23: and ecx, r14d
    rcx = t188;

    // 0x1809f2b26: shl r14, 0x17
    r14 = t189;

    // 0x1809f2b2a: or rdx, r14
    rdx = t190;

    // 0x1809f2b52: seta cl
    rcx = t191;

    // 0x1809f2b58: or al, cl
    rax = t192;

    // 0x1809f2b5d: adc esi, ebx
    rsi = t193;

    // 0x1809f2b5f: movzx eax, al
    rax = t194;

    // 0x1809f2b62: lea ecx, [rsi + rax]
    rcx = t195;

    // 0x1809f2b65: dec ecx
    rcx = t196;

    // 0x1809f2b71: and rax, rdx
    rax = t197;

    // 0x1809f2b74: shl rcx, 0x2e
    rcx = t198;

    // 0x1809f2b78: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5961;

    // 0x1809f2b7c: sub rax, rdx
    rax = t199;

    // 0x1809f2b7f: add rax, rcx
    rax = t200;

    // 0x1809f2b82: mov r11, qword ptr [rbp - 0x20]
    r11 = v2919;

    // 0x1809f2b8f: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4687;

    // 0x1809f2b96: mov r15, r13
    r15 = v7031;

    // 0x1809f2b9d: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4661;

    // 0x1809f2ba4: or r15, r12
    r15 = v7042;

    // 0x1809f2ba7: mov rsi, r15
    rsi = v7044;

    // 0x1809f2bad: mov r9, qword ptr [rbp - 0x28]
    r9 = v4311;

    // 0x1809f2bb1: imul rax, r9
    rax = v7004;

    // 0x1809f2bc3: mov rdi, rsi
    rdi = v7053;

    // 0x1809f2bc6: sub rdi, rdx
    rdi = t201;

    // 0x1809f2bc9: sub rcx, rdx
    rcx = t201;

    // 0x1809f2bcc: lea r8, [rdx + rax]
    r8 = t202;

    // 0x1809f2bd0: add r10, rax
    r10 = t203;

    // 0x1809f2bd3: sub rdi, rax
    rdi = t204;

    // 0x1809f2bd6: sub rcx, rax
    rcx = t205;

    // 0x1809f2bd9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4492;

    // 0x1809f2bdd: or rsi, qword ptr [rbp - 0x78]
    rsi = v4618;

    // 0x1809f2be1: neg r10
    r10 = t206;

    // 0x1809f2be4: imul r10, rsi
    r10 = v7125;

    // 0x1809f2be8: add r8, r10
    r8 = t207;

    // 0x1809f2beb: sub rdi, r10
    rdi = t208;

    // 0x1809f2bee: sub rcx, r10
    rcx = t209;

    // 0x1809f2bf1: mov r14, qword ptr [rbp - 0x70]
    r14 = v4965;

    // 0x1809f2bf9: add r8, rdi
    r8 = v7137;

    // 0x1809f2bfc: sub rcx, rdi
    rcx = v7153;

    // 0x1809f2c07: add rcx, r8
    rcx = v7167;

    // 0x1809f2c18: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3996;

    // 0x1809f2c2f: imul rdi, qword ptr [rbp - 0x38]
    rdi = t210;

    // 0x1809f2c34: add rdi, r8
    rdi = t211;

    // 0x1809f2c3a: mov rdx, r11
    rdx = v7012;

    // 0x1809f2c43: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3970;

    // 0x1809f2c4a: mov rax, r11
    rax = v7255;

    // 0x1809f2c4d: and rax, 0xffffffffffffff00
    rax = t212;

    // 0x1809f2c53: sub rax, rdi
    rax = t213;

    // 0x1809f2c5a: add rax, r8
    rax = t214;

    // 0x1809f2c5d: imul rax, r9
    rax = v7276;

    // 0x1809f2c61: add rax, rdi
    rax = t215;

    // 0x1809f2c64: sub r11, rax
    r11 = t216;

    // 0x1809f2c67: imul r11, rsi
    r11 = v7296;

    // 0x1809f2c6b: mov rsi, r12
    rsi = v7042;

    // 0x1809f2c71: mov r10, r13
    r10 = v7031;

    // 0x1809f2c78: or r10, rsi
    r10 = v7310;

    // 0x1809f2c81: mov rsi, rdi
    rsi = v7333;

    // 0x1809f2c91: mov r8, r10
    r8 = v7326;

    // 0x1809f2c97: add r10, rsi
    r10 = v7360;

    // 0x1809f2c9a: mov r9, r10
    r9 = v7376;

    // 0x1809f2c9d: sub r10, r8
    r10 = v7376;

    // 0x1809f2ca0: mov r8, rsi
    r8 = v7360;

    // 0x1809f2ce3: or rsi, r10
    rsi = v7478;

    // 0x1809f2ce6: add r11, rax
    r11 = t217;

    // 0x1809f2cf3: imul rdi, rsi
    rdi = v7523;

    // 0x1809f2cf7: mov rax, rsi
    rax = v7508;

    // 0x1809f2cfa: sub rax, r11
    rax = t218;

    // 0x1809f2d01: sub rdi, r11
    rdi = t219;

    // 0x1809f2d04: sub rdi, rax
    rdi = v7543;

    // 0x1809f2d07: add rax, r11
    rax = v7515;

    // 0x1809f2d0a: mov r13, qword ptr [rbp - 0x90]
    r13 = v5099;

    // 0x1809f2d15: add rax, rdi
    rax = v7559;

    // 0x1809f2d22: mov rdi, qword ptr [rbp - 0x140]
    rdi = v2865;

    // 0x1809f2d29: or rdi, rsi
    rdi = v7587;

    // 0x1809f2d2c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6159;

    // 0x1809f2d30: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2831;

    // 0x1809f2d37: sub rsi, rdx
    rsi = t220;

    // 0x1809f2d3a: mov r14, qword ptr [rbp - 0x58]
    r14 = v5563;

    // 0x1809f2d3e: or rdi, r14
    rdi = v7615;

    // 0x1809f2d41: or rdi, r13
    rdi = v7617;

    // 0x1809f2d44: mov r10, qword ptr [rbp - 0x18]
    r10 = v4492;

    // 0x1809f2d48: or rdi, r10
    rdi = v7624;

    // 0x1809f2d4b: imul rdi, rsi
    rdi = v7607;

    // 0x1809f2d4f: add rdi, rdx
    rdi = t221;

    // 0x1809f2d52: mov r8, rdi
    r8 = v7644;

    // 0x1809f2d55: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3834;

    // 0x1809f2d5c: or rsi, qword ptr [rbp - 0x118]
    rsi = t222;

    // 0x1809f2d63: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3983;

    // 0x1809f2d67: mov rdi, rdx
    rdi = v7663;

    // 0x1809f2d6a: mov r11, qword ptr [rbp - 0x108]
    r11 = v4009;

    // 0x1809f2d76: or rsi, qword ptr [rbp - 0x120]
    rsi = t223;

    // 0x1809f2d7d: setne bl
    rbx = t224;

    // 0x1809f2d82: mov r9, qword ptr [rbp - 0x130]
    r9 = v3453;

    // 0x1809f2d90: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1809f2d97: mov r9, qword ptr [rbp - 0x10]
    r9 = v5331;

    // 0x1809f2d9f: mov r9, qword ptr [rbp - 0x50]
    r9 = v5690;

    // 0x1809f2dc1: and esi, ebx
    rsi = t225;

    // 0x1809f2dc3: or esi, dword ptr [rbp - 0x28]
    rsi = t226;

    // 0x1809f2dc6: imul rsi, rdi
    rsi = t227;

    // 0x1809f2dd8: add rsi, r11
    rsi = t228;

    // 0x1809f2ddb: sub rax, rsi
    rax = t229;

    // 0x1809f2dec: imul rcx, r15
    rcx = v7818;

    // 0x1809f2df0: sub r15, rsi
    r15 = t230;

    // 0x1809f2df3: sub r15, rax
    r15 = v7824;

    // 0x1809f2df6: imul r15, r14
    r15 = v7832;

    // 0x1809f2dfa: sub rcx, rsi
    rcx = t231;

    // 0x1809f2dfd: sub rcx, rax
    rcx = v7844;

    // 0x1809f2e00: add rax, rsi
    rax = v7798;

    // 0x1809f2e03: sub rcx, r15
    rcx = t232;

    // 0x1809f2e06: add rax, r15
    rax = t233;

    // 0x1809f2e0d: add rax, rcx
    rax = v7876;

    // 0x1809f2e26: add rax, qword ptr [rbp - 0xa0]
    rax = t234;

    // 0x1809f2e2d: mov r11, qword ptr [rbp - 0x128]
    r11 = v3944;

    // 0x1809f2e34: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3918;

    // 0x1809f2e3f: sub r9, rax
    r9 = t235;

    // 0x1809f2e4c: add rcx, r9
    rcx = t236;

    // 0x1809f2e4f: add rcx, qword ptr [rbp - 0x100]
    rcx = t237;

    // 0x1809f2e5a: mov rbx, r10
    rbx = v7631;

    // 0x1809f2e6a: sub rdx, rax
    rdx = t238;

    // 0x1809f2e6d: sub rdx, rcx
    rdx = v7972;

    // 0x1809f2e7a: add rdi, rdx
    rdi = t239;

    // 0x1809f2e7d: add r9, qword ptr [rbp - 0xe8]
    r9 = t240;

    // 0x1809f2e84: mov rdx, rdi
    rdx = v7990;

    // 0x1809f2e87: mov r14, qword ptr [rbp - 0x78]
    r14 = v4618;

    // 0x1809f2e8b: imul rdx, r14
    rdx = v8006;

    // 0x1809f2e8f: sub rdi, rdx
    rdi = t241;

    // 0x1809f2e92: add rdi, 0x6cc08
    rdi = t242;

    // 0x1809f2e99: mov r10, qword ptr [rbp - 0x70]
    r10 = v4965;

    // 0x1809f2ea1: sub r9, rcx
    r9 = v7998;

    // 0x1809f2ea4: sub r9, rdx
    r9 = t243;

    // 0x1809f2ea7: sub r9, rdi
    r9 = v8044;

    // 0x1809f2eb4: add r8, r9
    r8 = t244;

    // 0x1809f2eb7: add rcx, rax
    rcx = v7916;

    // 0x1809f2eba: add rcx, rdx
    rcx = t245;

    // 0x1809f2ebd: add rcx, rdi
    rcx = v8078;

    // 0x1809f2eca: add rax, rcx
    rax = t246;

    // 0x1809f2ed1: add rax, r8
    rax = v8096;

    // 0x1809f2eee: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3520;

    // 0x1809f2f11: add rcx, rdx
    rcx = v8152;

    // 0x1809f2f14: imul rcx, qword ptr [rbp - 0xb8]
    rcx = t247;

    // 0x1809f2f1c: sub rdx, rcx
    rdx = t248;

    // 0x1809f2f29: add rsi, rdx
    rsi = t249;

    // 0x1809f2f2c: imul rsi, qword ptr [rbp - 0x28]
    rsi = v8176;

    // 0x1809f2f31: sub rdx, rsi
    rdx = t250;

    // 0x1809f2f3e: add rdi, rdx
    rdi = t251;

    // 0x1809f2f41: imul rdi, rbx
    rdi = 0x0;

    // 0x1809f2f45: sub rdx, rdi
    rdx = v8188;

    // 0x1809f2f52: add r8, rdx
    r8 = t252;

    // 0x1809f2f55: imul r8, r14
    r8 = v8220;

    // 0x1809f2f59: sub rdx, r8
    rdx = t253;

    // 0x1809f2f66: add r9, rdx
    r9 = t254;

    // 0x1809f2f69: imul r9, r10
    r9 = 0x0;

    // 0x1809f2f6d: sub rdx, r9
    rdx = v8232;

    // 0x1809f2f7a: add r10, rdx
    r10 = t255;

    // 0x1809f2f7d: imul r10, r13
    r10 = 0x0;

    // 0x1809f2f81: add rax, r11
    rax = v7924;

    // 0x1809f2f84: add rax, rcx
    rax = t256;

    // 0x1809f2f87: add rax, rsi
    rax = t257;

    // 0x1809f2f8a: add rax, rdi
    rax = v8292;

    // 0x1809f2f8d: add rax, r8
    rax = t258;

    // 0x1809f2f90: add rax, r9
    rax = v8308;

    // 0x1809f2f93: add rax, r10
    rax = v8316;

    // 0x1809f2fa0: add rcx, rax
    rcx = t259;

    // 0x1809f2fa3: add rcx, qword ptr [rbp - 0x10]
    rcx = t260;

    // 0x1809f2fae: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803f080d: mov rbp, qword ptr [r12 + 0x198]
    rbp = v8108;

    // 0x1803f0815: mov rax, qword ptr [r12 + 0x170]
    rax = v7888;

    // 0x18039a1b6: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xa1;
    *(uint64_t*)0x7fff001fee38 = 0x18039a1bb;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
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
    *(uint8_t*)0x7fff001fee7f = t268;
    *(uint8_t*)0x7fff001fee7e = t269;
    *(uint8_t*)0x7fff001fee7d = t270;
    *(uint8_t*)0x7fff001fee7c = t271;
    *(uint8_t*)0x7fff001fee7b = t272;
    *(uint8_t*)0x7fff001fee7a = t273;
    *(uint8_t*)0x7fff001fee79 = t274;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t275;
    *(uint8_t*)0x7fff001fee26 = t276;
    *(uint8_t*)0x7fff001fee25 = t277;
    *(uint8_t*)0x7fff001fee24 = t278;
    *(uint8_t*)0x7fff001fee23 = t279;
    *(uint8_t*)0x7fff001fee22 = t280;
    *(uint8_t*)0x7fff001fee21 = t281;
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
    *(uint8_t*)0x7fff001feebf = t282;
    *(uint8_t*)0x7fff001feebe = t283;
    *(uint8_t*)0x7fff001feebd = t284;
    *(uint8_t*)0x7fff001feebc = t285;
    *(uint8_t*)0x7fff001feebb = t286;
    *(uint8_t*)0x7fff001feeba = t287;
    *(uint8_t*)0x7fff001feeb9 = t288;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t289;
    *(uint8_t*)0x7fff001feec6 = t290;
    *(uint8_t*)0x7fff001feec5 = t291;
    *(uint8_t*)0x7fff001feec4 = t292;
    *(uint8_t*)0x7fff001feec3 = t293;
    *(uint8_t*)0x7fff001feec2 = t294;
    *(uint8_t*)0x7fff001feec1 = t295;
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
    *(uint8_t*)0x7fff001feee7 = t296;
    *(uint8_t*)0x7fff001feee6 = t297;
    *(uint8_t*)0x7fff001feee5 = t298;
    *(uint8_t*)0x7fff001feee4 = t299;
    *(uint8_t*)0x7fff001feee3 = t300;
    *(uint8_t*)0x7fff001feee2 = t301;
    *(uint8_t*)0x7fff001feee1 = t302;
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
    *(uint8_t*)0x7fff001feeff = t303;
    *(uint8_t*)0x7fff001feefe = t304;
    *(uint8_t*)0x7fff001feefd = t305;
    *(uint8_t*)0x7fff001feefc = t306;
    *(uint8_t*)0x7fff001feefb = t307;
    *(uint8_t*)0x7fff001feefa = t308;
    *(uint8_t*)0x7fff001feef9 = t309;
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
    *(uint8_t*)0x7fff001fef0f = t310;
    *(uint8_t*)0x7fff001fef0e = t311;
    *(uint8_t*)0x7fff001fef0d = t312;
    *(uint8_t*)0x7fff001fef0c = t313;
    *(uint8_t*)0x7fff001fef0b = t314;
    *(uint8_t*)0x7fff001fef0a = t315;
    *(uint8_t*)0x7fff001fef09 = t316;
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
    *(uint8_t*)0x7fff001fef37 = t317;
    *(uint8_t*)0x7fff001fef36 = t318;
    *(uint8_t*)0x7fff001fef35 = t319;
    *(uint8_t*)0x7fff001fef34 = t320;
    *(uint8_t*)0x7fff001fef33 = t321;
    *(uint8_t*)0x7fff001fef32 = t322;
    *(uint8_t*)0x7fff001fef31 = t323;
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
    *(uint8_t*)0x7fff001fef67 = t324;
    *(uint8_t*)0x7fff001fef66 = t325;
    *(uint8_t*)0x7fff001fef65 = t326;
    *(uint8_t*)0x7fff001fef64 = t327;
    *(uint8_t*)0x7fff001fef63 = t328;
    *(uint8_t*)0x7fff001fef62 = t329;
    *(uint8_t*)0x7fff001fef61 = t330;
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
    *(uint8_t*)0x7fff001fef7f = t331;
    *(uint8_t*)0x7fff001fef7e = t332;
    *(uint8_t*)0x7fff001fef7d = t333;
    *(uint8_t*)0x7fff001fef7c = t334;
    *(uint8_t*)0x7fff001fef7b = t335;
    *(uint8_t*)0x7fff001fef7a = t336;
    *(uint8_t*)0x7fff001fef79 = t337;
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
    *(uint8_t*)0x7fff001fefbf = t338;
    *(uint8_t*)0x7fff001fefbe = t339;
    *(uint8_t*)0x7fff001fefbd = t340;
    *(uint8_t*)0x7fff001fefbc = t341;
    *(uint8_t*)0x7fff001fefbb = t342;
    *(uint8_t*)0x7fff001fefba = t343;
    *(uint8_t*)0x7fff001fefb9 = t344;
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

    // 0x18039a1c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181578943: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181578951: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181578963: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x181578975: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xaa;
    *(uint8_t*)0x7fff001fefee = 0x33;
    *(uint8_t*)0x7fff001fefed = 0x51;
    *(uint8_t*)0x7fff001fefec = 0xce;
    *(uint8_t*)0x7fff001fefeb = 0xe8;
    *(uint8_t*)0x7fff001fefea = 0xad;
    *(uint8_t*)0x7fff001fefe9 = 0xad;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18157898a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xf8;
    *(uint8_t*)0x7fff001feff6 = 0xe7;
    *(uint8_t*)0x7fff001feff5 = 0xf4;
    *(uint8_t*)0x7fff001feff4 = 0x94;
    *(uint8_t*)0x7fff001feff3 = 0x24;
    *(uint8_t*)0x7fff001feff2 = 0x6;
    *(uint8_t*)0x7fff001feff1 = 0xbe;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1809f1ed4: push rbp
    *(uint8_t*)0x7fff001fee37 = t338;
    *(uint8_t*)0x7fff001fee36 = t339;
    *(uint8_t*)0x7fff001fee35 = t340;
    *(uint8_t*)0x7fff001fee34 = t341;
    *(uint8_t*)0x7fff001fee33 = t342;
    *(uint8_t*)0x7fff001fee32 = t343;
    *(uint8_t*)0x7fff001fee31 = t344;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809f1eef: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t345;
    *(uint8_t*)0x7fff001fed96 = t346;
    *(uint8_t*)0x7fff001fed95 = t347;
    *(uint8_t*)0x7fff001fed94 = t348;
    *(uint8_t*)0x7fff001fed93 = t349;
    *(uint8_t*)0x7fff001fed92 = t350;
    *(uint8_t*)0x7fff001fed91 = t351;
    *(uint64_t*)0x7fff001fed90 = v2833;

    // 0x1809f1f0a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8e8a77fc65f2f2a1;

    // 0x1809f1f10: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2865;

    // 0x1809f1f23: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x8e8a77fc65f2f2a2;

    // 0x1809f1f2c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2895;

    // 0x1809f1f6d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x1033cd803676ce02;

    // 0x1809f1f74: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2972;

    // 0x1809f1f8d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xf8;
    *(uint8_t*)0x7fff001fee16 = 0xe7;
    *(uint8_t*)0x7fff001fee15 = 0xf4;
    *(uint8_t*)0x7fff001fee14 = 0x94;
    *(uint8_t*)0x7fff001fee13 = 0x24;
    *(uint8_t*)0x7fff001fee12 = 0x6;
    *(uint8_t*)0x7fff001fee11 = 0xbe;
    *(uint64_t*)0x7fff001fee10 = v2919;

    // 0x1809f206c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3117;

    // 0x1809f207e: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1809f20b3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xfa;
    *(uint8_t*)0x7fff001fecfe = 0x6a;
    *(uint8_t*)0x7fff001fecfd = 0xb9;
    *(uint8_t*)0x7fff001fecfc = 0x7f;
    *(uint8_t*)0x7fff001fecfb = 0xf6;
    *(uint8_t*)0x7fff001fecfa = 0xe9;
    *(uint8_t*)0x7fff001fecf9 = 0x7d;
    *(uint64_t*)0x7fff001fecf8 = v3362;

    // 0x1809f20ff: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x44;
    *(uint8_t*)0x7fff001fed06 = 0x6b;
    *(uint8_t*)0x7fff001fed05 = 0xb7;
    *(uint8_t*)0x7fff001fed04 = 0x35;
    *(uint8_t*)0x7fff001fed03 = 0x5d;
    *(uint8_t*)0x7fff001fed02 = 0x1b;
    *(uint8_t*)0x7fff001fed01 = 0x2c;
    *(uint64_t*)0x7fff001fed00 = v3453;

    // 0x1809f212f: mov ecx, eax
    *(bytes<0>*)<sym> = t352;

    // 0x1809f2137: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3520;

    // 0x1809f2168: mov ecx, eax
    *(bytes<0>*)<sym> = t353;

    // 0x1809f2184: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t354;
    *(uint8_t*)0x7fff001fed1e = t355;
    *(uint8_t*)0x7fff001fed1d = t356;
    *(uint8_t*)0x7fff001fed1c = t357;
    *(uint8_t*)0x7fff001fed1b = t358;
    *(uint8_t*)0x7fff001fed1a = t359;
    *(uint8_t*)0x7fff001fed19 = t360;
    *(uint64_t*)0x7fff001fed18 = v3614;

    // 0x1809f21ae: mov ecx, eax
    *(bytes<0>*)<sym> = t361;

    // 0x1809f21ca: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t362;
    *(uint8_t*)0x7fff001fed16 = t363;
    *(uint8_t*)0x7fff001fed15 = t364;
    *(uint8_t*)0x7fff001fed14 = t365;
    *(uint8_t*)0x7fff001fed13 = t366;
    *(uint8_t*)0x7fff001fed12 = t367;
    *(uint8_t*)0x7fff001fed11 = t368;
    *(uint64_t*)0x7fff001fed10 = v3697;

    // 0x1809f21ec: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t369;
    *(uint8_t*)0x7fff001fed9e = t370;
    *(uint8_t*)0x7fff001fed9d = t371;
    *(uint8_t*)0x7fff001fed9c = t372;
    *(uint8_t*)0x7fff001fed9b = t373;
    *(uint8_t*)0x7fff001fed9a = t374;
    *(uint8_t*)0x7fff001fed99 = t375;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x1809f220f: mov ecx, eax
    *(bytes<0>*)<sym> = t376;

    // 0x1809f2237: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t377;
    *(uint8_t*)0x7fff001fed26 = t378;
    *(uint8_t*)0x7fff001fed25 = t379;
    *(uint8_t*)0x7fff001fed24 = t380;
    *(uint8_t*)0x7fff001fed23 = t381;
    *(uint8_t*)0x7fff001fed22 = t382;
    *(uint8_t*)0x7fff001fed21 = t383;
    *(uint64_t*)0x7fff001fed20 = v3834;

    // 0x1809f2267: mov ecx, eax
    *(bytes<0>*)<sym> = t384;

    // 0x1809f2273: movzx eax, word ptr [rcx + 8]
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x1809f2277: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t387;
    *(uint8_t*)0x7fff001fedf6 = t388;
    *(uint8_t*)0x7fff001fedf5 = t389;
    *(uint8_t*)0x7fff001fedf4 = t390;
    *(uint8_t*)0x7fff001fedf3 = t391;
    *(uint8_t*)0x7fff001fedf2 = t392;
    *(uint8_t*)0x7fff001fedf1 = t267;
    *(uint64_t*)0x7fff001fedf0 = v3905;

    // 0x1809f227e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x39;
    *(uint8_t*)0x7fff001fed8e = 0x27;
    *(uint8_t*)0x7fff001fed8d = 0xfb;
    *(uint8_t*)0x7fff001fed8c = 0xd6;
    *(uint8_t*)0x7fff001fed8b = 0x7;
    *(uint8_t*)0x7fff001fed8a = 0x33;
    *(uint8_t*)0x7fff001fed89 = 0x2c;
    *(uint64_t*)0x7fff001fed88 = v3918;

    // 0x1809f2289: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t393;
    *(uint8_t*)0x7fff001fede6 = t394;
    *(uint8_t*)0x7fff001fede5 = t395;
    *(uint8_t*)0x7fff001fede4 = t396;
    *(uint8_t*)0x7fff001fede3 = t397;
    *(uint8_t*)0x7fff001fede2 = t398;
    *(uint8_t*)0x7fff001fede1 = t399;
    *(uint64_t*)0x7fff001fede0 = v3931;

    // 0x1809f2291: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v3944;

    // 0x1809f229c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t400;
    *(uint8_t*)0x7fff001fedd6 = t401;
    *(uint8_t*)0x7fff001fedd5 = t402;
    *(uint8_t*)0x7fff001fedd4 = t403;
    *(uint8_t*)0x7fff001fedd3 = t404;
    *(uint8_t*)0x7fff001fedd2 = t405;
    *(uint8_t*)0x7fff001fedd1 = t406;
    *(uint64_t*)0x7fff001fedd0 = v3957;

    // 0x1809f22a7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t407;
    *(uint8_t*)0x7fff001fed3e = t408;
    *(uint8_t*)0x7fff001fed3d = t409;
    *(uint8_t*)0x7fff001fed3c = t410;
    *(uint8_t*)0x7fff001fed3b = t411;
    *(uint8_t*)0x7fff001fed3a = t412;
    *(uint8_t*)0x7fff001fed39 = t413;
    *(uint64_t*)0x7fff001fed38 = v3970;

    // 0x1809f22b5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3983;

    // 0x1809f22c0: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xe0;
    *(uint8_t*)0x7fff001fed46 = 0x6e;
    *(uint8_t*)0x7fff001fed45 = 0xa;
    *(uint8_t*)0x7fff001fed44 = 0xb5;
    *(uint8_t*)0x7fff001fed43 = 0x8e;
    *(uint8_t*)0x7fff001fed42 = 0x9b;
    *(uint8_t*)0x7fff001fed41 = 0x89;
    *(uint64_t*)0x7fff001fed40 = v3996;

    // 0x1809f22ce: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0xce;
    *(uint8_t*)0x7fff001fed2d = 0xe0;
    *(uint8_t*)0x7fff001fed2c = 0xc;
    *(uint8_t*)0x7fff001fed2b = 0x52;
    *(uint8_t*)0x7fff001fed2a = 0xbf;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v4009;

    // 0x1809f22da: and r11d, r14d
    *(bytes<0>*)<sym> = t414;

    // 0x1809f22dd: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t415;
    *(uint8_t*)0x7fff001fed7e = t416;
    *(uint8_t*)0x7fff001fed7d = t417;
    *(uint8_t*)0x7fff001fed7c = t418;
    *(uint8_t*)0x7fff001fed7b = t419;
    *(uint8_t*)0x7fff001fed7a = t420;
    *(uint8_t*)0x7fff001fed79 = t421;
    *(uint64_t*)0x7fff001fed78 = v4025;

    // 0x1809f23ce: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4311;

    // 0x1809f240b: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0xd0;

    // 0x1809f2433: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb76690ec6e116898;

    // 0x1809f2468: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4492;

    // 0x1809f2476: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x90;
    *(uint8_t*)0x7fff001fed36 = 0x25;
    *(uint8_t*)0x7fff001fed35 = 0xf9;
    *(uint8_t*)0x7fff001fed34 = 0xe2;
    *(uint8_t*)0x7fff001fed33 = 0xbb;
    *(uint8_t*)0x7fff001fed32 = 0x52;
    *(uint8_t*)0x7fff001fed31 = 0x2a;
    *(uint64_t*)0x7fff001fed30 = v4521;

    // 0x1809f2483: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t422;
    *(uint8_t*)0x7fff001fee06 = t423;
    *(uint8_t*)0x7fff001fee05 = t424;
    *(uint8_t*)0x7fff001fee04 = t425;
    *(uint8_t*)0x7fff001fee03 = t426;
    *(uint8_t*)0x7fff001fee02 = t427;
    *(uint8_t*)0x7fff001fee01 = t428;
    *(uint64_t*)0x7fff001fee00 = v4339;

    // 0x1809f24a8: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t429;
    *(uint8_t*)0x7fff001fedfe = t430;
    *(uint8_t*)0x7fff001fedfd = t431;
    *(uint8_t*)0x7fff001fedfc = t432;
    *(uint8_t*)0x7fff001fedfb = t433;
    *(uint8_t*)0x7fff001fedfa = t434;
    *(uint8_t*)0x7fff001fedf9 = t435;
    *(uint64_t*)0x7fff001fedf8 = v4593;

    // 0x1809f24c0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4618;

    // 0x1809f24d6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4646;

    // 0x1809f24ea: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4661;

    // 0x1809f24f1: cmp rdx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f25c0: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4687;

    // 0x1809f25d0: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1809f25e2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4965;

    // 0x1809f25fd: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4635;

    // 0x1809f2636: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa3fbfed870a8784c;

    // 0x1809f2679: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0xb2;
    *(uint8_t*)0x7fff001fed4e = 0xc;
    *(uint8_t*)0x7fff001fed4d = 0xd3;
    *(uint8_t*)0x7fff001fed4c = 0x72;
    *(uint8_t*)0x7fff001fed4b = 0x20;
    *(uint8_t*)0x7fff001fed4a = 0x49;
    *(uint8_t*)0x7fff001fed49 = 0x57;
    *(uint64_t*)0x7fff001fed48 = v5154;

    // 0x1809f26f4: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5099;

    // 0x1809f26fe: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t436;
    *(uint8_t*)0x7fff001fee26 = t437;
    *(uint8_t*)0x7fff001fee25 = t438;
    *(uint8_t*)0x7fff001fee24 = t439;
    *(uint8_t*)0x7fff001fee23 = t440;
    *(uint8_t*)0x7fff001fee22 = t441;
    *(uint8_t*)0x7fff001fee21 = t442;
    *(uint64_t*)0x7fff001fee20 = v5331;

    // 0x1809f275c: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xc;
    *(uint8_t*)0x7fff001fedee = 0xab;
    *(uint8_t*)0x7fff001feded = 0xad;
    *(uint8_t*)0x7fff001fedec = 0x7f;
    *(uint8_t*)0x7fff001fedeb = 0x87;
    *(uint8_t*)0x7fff001fedea = 0x2e;
    *(uint8_t*)0x7fff001fede9 = 0x33;
    *(uint64_t*)0x7fff001fede8 = v5418;

    // 0x1809f2780: shr esi, cl
    *(bytes<0>*)<sym> = t443;

    // 0x1809f2797: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t444;
    *(uint8_t*)0x7fff001fedfe = t445;
    *(uint8_t*)0x7fff001fedfd = t446;
    *(uint8_t*)0x7fff001fedfc = t447;
    *(uint8_t*)0x7fff001fedfb = t419;
    *(uint8_t*)0x7fff001fedfa = t420;
    *(uint8_t*)0x7fff001fedf9 = t421;
    *(uint64_t*)0x7fff001fedf8 = v5505;

    // 0x1809f27be: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5563;

    // 0x1809f2812: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t448;
    *(uint8_t*)0x7fff001fede6 = t449;
    *(uint8_t*)0x7fff001fede5 = t450;
    *(uint8_t*)0x7fff001fede4 = t451;
    *(uint8_t*)0x7fff001fede3 = t452;
    *(uint8_t*)0x7fff001fede2 = t453;
    *(uint8_t*)0x7fff001fede1 = t454;
    *(uint64_t*)0x7fff001fede0 = v5690;

    // 0x1809f283c: mov r8d, r13d
    *(bytes<0>*)<sym> = t455;

    // 0x1809f283f: and r8d, edx
    *(bytes<0>*)<sym> = t456;

    // 0x1809f2842: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t457;

    // 0x1809f2846: and ecx, edx
    *(bytes<0>*)<sym> = t458;

    // 0x1809f284f: mov ebx, r9d
    *(bytes<0>*)<sym> = t459;

    // 0x1809f2852: and ebx, edx
    *(bytes<0>*)<sym> = t460;

    // 0x1809f285d: cmp r8d, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x1809f2864: add edi, esi
    *(bytes<0>*)<sym> = t462;

    // 0x1809f2866: add r9d, edi
    *(bytes<0>*)<sym> = t463;

    // 0x1809f2869: and edx, r9d
    *(bytes<0>*)<sym> = t464;

    // 0x1809f287e: add eax, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x1809f2884: cmp ebx, edx
    *(bytes<0>*)<sym> = t466;

    // 0x1809f288c: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t467;

    // 0x1809f2895: and edx, esi
    *(bytes<0>*)<sym> = t468;

    // 0x1809f2897: or edx, r8d
    *(bytes<0>*)<sym> = t469;

    // 0x1809f289a: add edx, eax
    *(bytes<0>*)<sym> = t470;

    // 0x1809f28be: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t471;
    *(uint8_t*)0x7fff001fedd6 = t472;
    *(uint8_t*)0x7fff001fedd5 = t473;
    *(uint8_t*)0x7fff001fedd4 = t474;
    *(uint8_t*)0x7fff001fedd3 = t475;
    *(uint8_t*)0x7fff001fedd2 = t476;
    *(uint8_t*)0x7fff001fedd1 = t477;
    *(uint64_t*)0x7fff001fedd0 = v5961;

    // 0x1809f28f3: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1809f290a: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1809f2910: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2916: mov dword ptr [rbp - 0x7c], r15d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1809f292d: sub eax, edx
    *(bytes<0>*)<sym> = t478;

    // 0x1809f292f: shr eax, 0x1f
    *(bytes<0>*)<sym> = t479;

    // 0x1809f293b: add ecx, edx
    *(bytes<0>*)<sym> = t480;

    // 0x1809f293d: add ecx, 0xccc08e39
    *(bytes<0>*)<sym> = t481;

    // 0x1809f2943: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t482;
    *(uint8_t*)0x7fff001fedf6 = t483;
    *(uint8_t*)0x7fff001fedf5 = t484;
    *(uint8_t*)0x7fff001fedf4 = t485;
    *(uint8_t*)0x7fff001fedf3 = t486;
    *(uint8_t*)0x7fff001fedf2 = t487;
    *(uint8_t*)0x7fff001fedf1 = t488;
    *(uint64_t*)0x7fff001fedf0 = v6159;

    // 0x1809f294a: shr r12d, 0x1f
    *(bytes<0>*)<sym> = t489;

    // 0x1809f294e: mov edi, edx
    *(bytes<0>*)<sym> = t490;

    // 0x1809f2972: mov ecx, r13d
    *(bytes<0>*)<sym> = t491;

    // 0x1809f2978: mov ecx, ebx
    *(bytes<0>*)<sym> = t492;

    // 0x1809f29a9: mov ecx, r13d
    *(bytes<0>*)<sym> = t491;

    // 0x1809f29af: mov ecx, r9d
    *(bytes<0>*)<sym> = t493;

    // 0x1809f29ea: mov ecx, r13d
    *(bytes<0>*)<sym> = t491;

    // 0x1809f29f0: mov ecx, esi
    *(bytes<0>*)<sym> = t494;

    // 0x1809f2a2a: mov ecx, r13d
    *(bytes<0>*)<sym> = t491;

    // 0x1809f2a30: mov ecx, edx
    *(bytes<0>*)<sym> = t495;

    // 0x1809f2a84: movzx edx, r12b
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x1809f2a8f: add edx, 0x7ffed0
    *(bytes<0>*)<sym> = t498;

    // 0x1809f2a95: and r12d, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x1809f2a98: and edx, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x1809f2aa7: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2adf: cmp dword ptr [rbp - 0x30], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2ae7: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2b09: cmp r12d, eax
    *(bytes<0>*)<sym> = v6584;

    // 0x1809f2b0c: adc r14d, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x1809f2b12: and r9d, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x1809f2b17: cmp r12d, edx
    *(bytes<0>*)<sym> = t503;

    // 0x1809f2b1d: add r14d, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x1809f2b20: add r14d, eax
    *(bytes<0>*)<sym> = t505;

    // 0x1809f2b23: and ecx, r14d
    *(bytes<0>*)<sym> = t506;

    // 0x1809f2b37: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2b46: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2b4f: cmp r9d, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x1809f2b5a: cmp r9d, edi
    *(bytes<0>*)<sym> = v6795;

    // 0x1809f2b5d: adc esi, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x1809f2b5f: movzx eax, al
    *(bytes<0>*)<sym> = t509;
    *(bytes<0>*)<sym> = t510;

    // 0x1809f2b62: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t511;

    // 0x1809f2b65: dec ecx
    *(bytes<0>*)<sym> = t512;

    // 0x1809f2cc6: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x1;

    // 0x1809f2cd1: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2cda: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809f2d9b: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t513;
    *(uint8_t*)0x7fff001fee46 = t514;
    *(uint8_t*)0x7fff001fee45 = t515;
    *(uint8_t*)0x7fff001fee44 = t516;
    *(uint8_t*)0x7fff001fee43 = t517;
    *(uint8_t*)0x7fff001fee42 = t518;
    *(uint8_t*)0x7fff001fee41 = t519;
    *(uint64_t*)0x7fff001fee40 = v7711;

    // 0x1809f2da3: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t520;
    *(uint8_t*)0x7fff001fee7e = t521;
    *(uint8_t*)0x7fff001fee7d = t522;
    *(uint8_t*)0x7fff001fee7c = t523;
    *(uint8_t*)0x7fff001fee7b = t524;
    *(uint8_t*)0x7fff001fee7a = t525;
    *(uint8_t*)0x7fff001fee79 = t526;
    *(uint64_t*)0x7fff001fee78 = v7724;

    // 0x1809f2da8: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t527;
    *(uint8_t*)0x7fff001feebe = t528;
    *(uint8_t*)0x7fff001feebd = t529;
    *(uint8_t*)0x7fff001feebc = t530;
    *(uint8_t*)0x7fff001feebb = t531;
    *(uint8_t*)0x7fff001feeba = t532;
    *(uint8_t*)0x7fff001feeb9 = t533;
    *(uint64_t*)0x7fff001feeb8 = v7187;

    // 0x1809f2dad: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t534;
    *(uint8_t*)0x7fff001feec6 = t535;
    *(uint8_t*)0x7fff001feec5 = t536;
    *(uint8_t*)0x7fff001feec4 = t537;
    *(uint8_t*)0x7fff001feec3 = t538;
    *(uint8_t*)0x7fff001feec2 = t539;
    *(uint8_t*)0x7fff001feec1 = t540;
    *(uint64_t*)0x7fff001feec0 = v7573;

    // 0x1809f2db5: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t541;
    *(uint8_t*)0x7fff001fef36 = t542;
    *(uint8_t*)0x7fff001fef35 = t543;
    *(uint8_t*)0x7fff001fef34 = t544;
    *(uint8_t*)0x7fff001fef33 = t545;
    *(uint8_t*)0x7fff001fef32 = t546;
    *(uint8_t*)0x7fff001fef31 = t547;
    *(uint64_t*)0x7fff001fef30 = v7652;

    // 0x1809f2dc1: and esi, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x1809f2dc3: or esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t549;

    // 0x1809f2e10: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t550;
    *(uint8_t*)0x7fff001fefb6 = t551;
    *(uint8_t*)0x7fff001fefb5 = t552;
    *(uint8_t*)0x7fff001fefb4 = t553;
    *(uint8_t*)0x7fff001fefb3 = t554;
    *(uint8_t*)0x7fff001fefb2 = t555;
    *(uint8_t*)0x7fff001fefb1 = t556;
    *(uint64_t*)0x7fff001fefb0 = v7888;

    // 0x1809f2ed4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t557;
    *(uint8_t*)0x7fff001fefde = t558;
    *(uint8_t*)0x7fff001fefdd = t559;
    *(uint8_t*)0x7fff001fefdc = t560;
    *(uint8_t*)0x7fff001fefdb = t561;
    *(uint8_t*)0x7fff001fefda = t562;
    *(uint8_t*)0x7fff001fefd9 = t563;
    *(uint64_t*)0x7fff001fefd8 = v8108;

    // 0x1809f2edc: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x39;
    *(uint8_t*)0x7fff001fefe1 = 0x59;
    *(uint64_t*)0x7fff001fefe0 = v7964;
```

# Devirtualized pseudocode — chain driver_1403a8e79

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a8e79` |
| seed | `0x33e63d0cbc09b0e5` |
| insns_emulated | `10000` |
| expected_insns | `1227` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24664010fc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1144 |
| raw mem_writes | 18705 |
| stmts after lifting | 19849 |
| constant-only writes before fold | 18828 |
| constant-only writes after fold  | 18828 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 18181 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.97 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24664010fe
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2870)
    t2 = (v2880 - v2844)
    t3 = (v2892 + v2882)
    t4 = (v2900 * v2878)
    t5 = (v3011 - v2844)
    t6 = (v2892 + v3013)
    t7 = (v3021 - v2915)
    t8 = (v2863 + v2844)
    t9 = (v3050 + v2915)
   t10 = (v3058 + v3073)
   t11 = (v3096 ^ v2403)
   t12 = (v3290 + v2844)
   t13 = (v3292 + v3273)
   t14 = (v3282 + v2902)
   t15 = (v3319 * v2919)
   t16 = (v3282 + v3029)
   t17 = (v3327 - v3323)
   t18 = (v3323 + v3300)
   t19 = (v3470 * v3321)
   t20 = (v3486 - v3478)
   t21 = (v3461 + v3478)
   t22 = (v3648 * v3482)
   t23 = (v3637 + v3658)
   t24 = (v3666 - v3658)
   t25 = (v3774 * v3656)
   t26 = (v3763 + v3782)
   t27 = (v3788 - v3782)
   t28 = (v3829 + v3837)
   t29 = (v3839 * v3656)
   t30 = (v3829 + v3845)
   t31 = (v3847 - v3841)
   t32 = (v3820 + v2844)
   t33 = (v3863 + v3841)
   t34 = (v3871 + v3879)
   t35 = (v3911 + v3837)
   t36 = (v3919 * v3656)
   t37 = (v3911 + v3845)
   t38 = (v3925 - v3921)
   t39 = (v3902 + v2844)
   t40 = (v3941 + v3921)
   t41 = (v3951 + v3959)
   t42 = (v3986 + v3837)
   t43 = (v3994 * v3656)
   t44 = (v3986 + v3845)
   t45 = (v4000 - v3996)
   t46 = (v3977 + v2844)
   t47 = (v4016 + v3996)
   t48 = (v4024 + v4032)
   t49 = (v4055 * v3656)
   t50 = (v4069 - v4063)
   t51 = (v4110 + v3837)
   t52 = (v4118 * v3656)
   t53 = (v4110 + v3845)
   t54 = (v4126 - v4122)
   t55 = (v4101 + v2844)
   t56 = (v4142 + v4122)
   t57 = (v4150 + v4158)
   t58 = (v4370 * v3656)
   t59 = (v4361 + v4380)
   t60 = (v4390 - v4380)
   t61 = (v4444 + v4120)
   t62 = (v4452 * v4378)
   t63 = (v4444 + v3013)
   t64 = (v4460 - v4454)
   t65 = (v4435 + v3949)
   t66 = (v4476 + v4454)
   t67 = (v4484 + v4492)
   t68 = zext<?>(v4569)
   t69 = zext<?>(v4572)
   t70 = zext<?>(v4580)
   t71 = zext<?>(v4583)
   t72 = (v4591 >> 0x17)
   t73 = zext<?>(v4602)
   t74 = zext<?>(v4605)
   t75 = zext<?>(v4621)
   t76 = (v4622 << 0x17)
   t77 = (v4584 | v4632)
   t78 = zext<?>(v4646)
   t79 = (v4654 >> 0x2e)
   t80 = zext<?>(v4671)
   t81 = (v4672 << 0x2e)
   t82 = (v4639 & v4687)
   t83 = (v4689 - v4388)
   t84 = (v4696 + v4680)
   t85 = (v4763 - v4756)
   t86 = (v4765 * v4458)
   t87 = (v4785 + v4773)
   t88 = (v4850 + v4858)
   t89 = (v4860 * v4458)
   t90 = (v4850 + v4866)
   t91 = (v4868 - v4862)
   t92 = (v4841 + v3949)
   t93 = (v4895 + v4862)
   t94 = (v4903 + v4913)
   t95 = (v4858 * v4458)
   t96 = (v5025 - v5010)
   t97 = (v5010 + v3949)
   t98 = (v5124 - v3949)
   t99 = (v5147 - v5113)
  t100 = (v5163 + v5155)
  t101 = (v5165 + v5173)
  t102 = (v3949 - v5188)
  t103 = (v5190 + v5113)
  t104 = (v5214 + v5206)
  t105 = (v5180 * v4458)
  t106 = (v5216 + v5224)
  t107 = (v6088 * v6096)
  t108 = (v6113 + v6098)
  t109 = (v6163 ^ v6159)
  t110 = (v6165 * v6159)
  t111 = (v6176 >> 0x3c)
  t112 = (v6185 >> 0x20)
  t113 = (v6187 >> (zext<64>(extract<7:0>(v6178)) & 0x3f))
  t114 = (v6194 ^ v6172)
  t115 = (v6210 ^ v6208)
  t116 = (v6212 * v6208)
  t117 = (v6223 >> 0x3c)
  t118 = (v6232 >> 0x20)
  t119 = (v6234 >> (zext<64>(extract<7:0>(v6225)) & 0x3f))
  t120 = (v6201 * v6159)
  t121 = (v6241 ^ v6219)
  t122 = (v6252 * v6208)
  t123 = (v6248 ^ v6259)
  t124 = (v6272 ^ v6270)
  t125 = (v6276 * v6270)
  t126 = (v6287 >> 0x3c)
  t127 = (v6296 >> 0x20)
  t128 = (v6298 >> (zext<64>(extract<7:0>(v6289)) & 0x3f))
  t129 = (v6312 + v6263)
  t130 = (v6305 ^ v6283)
  t131 = (v6322 * v6270)
  t132 = (v6329 ^ v6259)
  t133 = (v6340 ^ v6333)
  t134 = (v6351 ^ v6349)
  t135 = (v6353 * v6349)
  t136 = (v6364 >> 0x3c)
  t137 = (v6373 >> 0x20)
  t138 = (v6375 >> (zext<64>(extract<7:0>(v6366)) & 0x3f))
  t139 = (v6382 ^ v6360)
  t140 = (v6389 * v6349)
  t141 = (v6396 ^ v6259)
  t142 = (v6407 ^ v6400)
  t143 = (v6409 | v6342)
  t144 = concat(0x0, ((v6428 == 1) ? 0x1 : 0x0))
  t145 = (v6434 ^ v6432)
  t146 = (v6436 * v6432)
  t147 = (v6447 >> 0x3c)
  t148 = (v6456 >> 0x20)
  t149 = (v6458 >> (zext<64>(extract<7:0>(v6449)) & 0x3f))
  t150 = (v6465 ^ v6443)
  t151 = (v6472 * v6432)
  t152 = (v6479 ^ v6259)
  t153 = concat(0x0, ((v6498 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v6504)
  t155 = (v6529 ^ v6525)
  t156 = (v6531 * v6525)
  t157 = (v6542 >> 0x3c)
  t158 = (v6551 >> 0x20)
  t159 = (v6553 >> (zext<64>(extract<7:0>(v6544)) & 0x3f))
  t160 = (v6560 ^ v6538)
  t161 = (v6576 ^ v6574)
  t162 = (v6578 * v6574)
  t163 = (v6589 >> 0x3c)
  t164 = (v6598 >> 0x20)
  t165 = (v6600 >> (zext<64>(extract<7:0>(v6591)) & 0x3f))
  t166 = (v6567 * v6525)
  t167 = (v6607 ^ v6585)
  t168 = (v6618 * v6574)
  t169 = (v6614 ^ v6625)
  t170 = (v6638 ^ v6636)
  t171 = (v6640 * v6636)
  t172 = (v6651 >> 0x3c)
  t173 = (v6660 >> 0x20)
  t174 = (v6662 >> (zext<64>(extract<7:0>(v6653)) & 0x3f))
  t175 = (v6676 ^ v6629)
  t176 = (v6669 ^ v6647)
  t177 = (v6685 * v6636)
  t178 = (v6692 ^ v6625)
  t179 = (v6703 ^ v6696)
  t180 = (v6705 | v6678)
  t181 = (v6721 ^ v6719)
  t182 = (v6723 * v6719)
  t183 = (v6734 >> 0x3c)
  t184 = (v6743 >> 0x20)
  t185 = (v6745 >> (zext<64>(extract<7:0>(v6736)) & 0x3f))
  t186 = (v6752 ^ v6730)
  t187 = (v6759 * v6719)
  t188 = (v6766 ^ v6625)
  t189 = (v6777 ^ v6770)
  t190 = (v6314 * v6512)
  t191 = (v6812 - v6786)
  t192 = (v6779 | v6712)
  t193 = concat(0x0, ((v6831 == 1) ? 0x1 : 0x0))
  t194 = (v6863 ^ v6861)
  t195 = (v6865 * v6861)
  t196 = (v6876 >> 0x3c)
  t197 = (v6885 >> 0x20)
  t198 = (v6887 >> (zext<64>(extract<7:0>(v6878)) & 0x3f))
  t199 = (v6894 ^ v6872)
  t200 = (v6901 * v6861)
  t201 = (v6908 ^ v6625)
  t202 = (v6912 - v6919)
  t203 = (v6935 + v6927)
  t204 = (v7244 - v6949)
  t205 = (v7309 - v7307)
  t206 = (v7373 - v7323)
  t207 = (v7731 - v6949)
  t208 = (v7765 + v7757)
  t209 = (v6949 + v3122)
  t210 = (v7807 + v7799)
  t211 = (v7840 - v7842)
  t212 = (v7867 - v7842)
  t213 = (v7993 - v7995)
  t214 = (v7997 + v7986)
  t215 = (v8013 + v8005)
  t216 = (v8042 - v8050)
  t217 = zext<?>(v8280)
  t218 = zext<?>(v8285)
  t219 = zext<?>(v8293)
  t220 = zext<?>(v8296)
  t221 = (v8304 >> 0x17)
  t222 = zext<?>(v8313)
  t223 = zext<?>(v8316)
  t224 = concat(0x0, (((~(v8342) & ~(v8346)) == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v8350)
  t226 = zext<?>(v8359)
  t227 = zext<?>(v8370)
  t228 = (v8360 << 0x17)
  t229 = (v8378 | v8297)
  t230 = (v8399 >> 0x2e)
  t231 = zext<?>(v8408)
  t232 = concat(0x0, (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, ((v8498 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v8502)
  t235 = zext<?>(v8510)
  t236 = zext<?>(v8518)
  t237 = (v8385 & v8527)
  t238 = (v8519 << 0x2e)
  t239 = (v8529 | v8536)
  t240 = concat(0x0, ((v6831 == 0) ? 0x1 : 0x0))
  t241 = concat(0x0, (((v6831 == 0) ? 0x1 : 0x0) | 0x1))
  t242 = concat(0x0, ((((v6831 == 0) ? 0x1 : 0x0) | 0x1) & 0x3d))
  t243 = zext<?>(v8580)
  t244 = (v8278 - v8543)
  t245 = (v8583 * v8590)
  t246 = (v8598 + v8543)
  t247 = (v8621 * v8623)
  t248 = (v8629 * v8623)
  t249 = (v8635 + v2846)
  t250 = (v8637 + v8631)
  t251 = (v8687 + v8625)
  t252 = (v8689 + v8683)
  t253 = (v8543 - v8716)
  t254 = (v8730 - v8716)
  t255 = (v8947 * v8949)
  t256 = (v8955 * v8949)
  t257 = (v8961 + v8957)
  t258 = (v8983 + v8975)
  t259 = (v9005 + v8997)
  t260 = (v9027 + v9019)
  t261 = (v9049 + v9041)
  t262 = (v9071 + v9063)
  t263 = (v8951 + v8809)
  t264 = (v9133 + v7821)
  t265 = (v9149 + v9141)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2050)
  t274 = extract<55:48>(v2050)
  t275 = extract<47:40>(v2050)
  t276 = extract<39:32>(v2050)
  t277 = extract<31:24>(v2050)
  t278 = extract<23:16>(v2050)
  t279 = extract<15:8>(v2050)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2056)
  t295 = extract<55:48>(v2056)
  t296 = extract<47:40>(v2056)
  t297 = extract<39:32>(v2056)
  t298 = extract<31:24>(v2056)
  t299 = extract<23:16>(v2056)
  t300 = extract<15:8>(v2056)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2055)
  t316 = extract<55:48>(v2055)
  t317 = extract<47:40>(v2055)
  t318 = extract<39:32>(v2055)
  t319 = extract<31:24>(v2055)
  t320 = extract<23:16>(v2055)
  t321 = extract<15:8>(v2055)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2403)
  t330 = extract<55:48>(v2403)
  t331 = extract<47:40>(v2403)
  t332 = extract<39:32>(v2403)
  t333 = extract<31:24>(v2403)
  t334 = extract<23:16>(v2403)
  t335 = extract<15:8>(v2403)
  t336 = extract<63:56>(v2059)
  t337 = extract<55:48>(v2059)
  t338 = extract<47:40>(v2059)
  t339 = extract<39:32>(v2059)
  t340 = extract<31:24>(v2059)
  t341 = extract<23:16>(v2059)
  t342 = extract<15:8>(v2059)
  t343 = extract<63:56>(v2049)
  t344 = extract<55:48>(v2049)
  t345 = extract<47:40>(v2049)
  t346 = extract<39:32>(v2049)
  t347 = extract<31:24>(v2049)
  t348 = extract<23:16>(v2049)
  t349 = extract<15:8>(v2049)
  t350 = extract<63:56>(v2846)
  t351 = extract<55:48>(v2846)
  t352 = extract<47:40>(v2846)
  t353 = extract<39:32>(v2846)
  t354 = extract<31:24>(v2846)
  t355 = extract<23:16>(v2846)
  t356 = extract<15:8>(v2846)
  t357 = (extract<31:0>(v2846) >> 0x1f)
  t358 = extract<63:56>(v2882)
  t359 = extract<55:48>(v2882)
  t360 = extract<47:40>(v2882)
  t361 = extract<39:32>(v2882)
  t362 = extract<31:24>(v2882)
  t363 = extract<23:16>(v2882)
  t364 = extract<15:8>(v2882)
  t365 = extract<63:56>(v3013)
  t366 = extract<55:48>(v3013)
  t367 = extract<47:40>(v3013)
  t368 = extract<39:32>(v3013)
  t369 = extract<31:24>(v3013)
  t370 = extract<23:16>(v3013)
  t371 = extract<15:8>(v3013)
  t372 = extract<63:56>(v3104)
  t373 = extract<55:48>(v3104)
  t374 = extract<47:40>(v3104)
  t375 = extract<39:32>(v3104)
  t376 = extract<31:24>(v3104)
  t377 = extract<23:16>(v3104)
  t378 = extract<15:8>(v3104)
  t379 = extract<63:56>(v3135)
  t380 = extract<55:48>(v3135)
  t381 = extract<47:40>(v3135)
  t382 = extract<39:32>(v3135)
  t383 = extract<31:24>(v3135)
  t384 = extract<23:16>(v3135)
  t385 = extract<15:8>(v3135)
  t386 = extract<63:56>(v3148)
  t387 = extract<55:48>(v3148)
  t388 = extract<47:40>(v3148)
  t389 = extract<39:32>(v3148)
  t390 = extract<31:24>(v3148)
  t391 = extract<23:16>(v3148)
  t392 = extract<15:8>(v3148)
  t393 = extract<63:56>(v3161)
  t394 = extract<55:48>(v3161)
  t395 = extract<47:40>(v3161)
  t396 = extract<39:32>(v3161)
  t397 = extract<31:24>(v3161)
  t398 = extract<23:16>(v3161)
  t399 = extract<15:8>(v3161)
  t400 = extract<63:56>(v3174)
  t401 = extract<55:48>(v3174)
  t402 = extract<47:40>(v3174)
  t403 = extract<39:32>(v3174)
  t404 = extract<31:24>(v3174)
  t405 = extract<23:16>(v3174)
  t406 = extract<15:8>(v3174)
  t407 = extract<63:56>(v3213)
  t408 = extract<55:48>(v3213)
  t409 = extract<47:40>(v3213)
  t410 = extract<39:32>(v3213)
  t411 = extract<31:24>(v3213)
  t412 = extract<23:16>(v3213)
  t413 = extract<15:8>(v3213)
  t414 = extract<63:56>(v3226)
  t415 = extract<55:48>(v3226)
  t416 = extract<47:40>(v3226)
  t417 = extract<39:32>(v3226)
  t418 = extract<31:24>(v3226)
  t419 = extract<23:16>(v3226)
  t420 = extract<15:8>(v3226)
  t421 = extract<63:56>(v3300)
  t422 = extract<55:48>(v3300)
  t423 = extract<47:40>(v3300)
  t424 = extract<39:32>(v3300)
  t425 = extract<31:24>(v3300)
  t426 = extract<23:16>(v3300)
  t427 = extract<15:8>(v3300)
  t428 = extract<31:0>(v4567)
  t429 = (v4569 & 0x7fffff)
  t430 = extract<31:0>((0x30 + v4567))
  t431 = (v4580 & 0x7fffff)
  t432 = extract<31:0>(v4595)
  t433 = (v4602 & 0x7fffff)
  t434 = (v4583 - v4572)
  t435 = (extract<31:0>(v4595) + zext<?>(v4615))
  t436 = (v4621 & 0x7fffff)
  t437 = (v4646 - v4605)
  t438 = (extract<31:0>(v4656) + zext<?>(v4665))
  t439 = extract<63:56>(v3949)
  t440 = extract<55:48>(v3949)
  t441 = extract<47:40>(v3949)
  t442 = extract<39:32>(v3949)
  t443 = extract<31:24>(v3949)
  t444 = extract<23:16>(v3949)
  t445 = extract<15:8>(v3949)
  t446 = extract<63:56>(v4917)
  t447 = extract<55:48>(v4917)
  t448 = extract<47:40>(v4917)
  t449 = extract<39:32>(v4917)
  t450 = extract<31:24>(v4917)
  t451 = extract<23:16>(v4917)
  t452 = extract<15:8>(v4917)
  t453 = extract<63:56>(v4458)
  t454 = extract<55:48>(v4458)
  t455 = extract<47:40>(v4458)
  t456 = extract<39:32>(v4458)
  t457 = extract<31:24>(v2870)
  t458 = extract<23:16>(v2870)
  t459 = extract<15:8>(v2870)
  t460 = extract<63:56>(v5035)
  t461 = extract<55:48>(v5035)
  t462 = extract<47:40>(v5035)
  t463 = extract<39:32>(v5035)
  t464 = extract<31:24>(v5035)
  t465 = extract<23:16>(v5035)
  t466 = extract<15:8>(v5035)
  t467 = extract<63:56>(v5088)
  t468 = extract<55:48>(v5088)
  t469 = extract<47:40>(v5088)
  t470 = extract<39:32>(v5088)
  t471 = extract<31:24>(v5088)
  t472 = extract<23:16>(v5088)
  t473 = extract<15:8>(v5088)
  t474 = (v6483 - v6490)
  t475 = (extract<31:0>(v6502) & extract<31:0>(v6430))
  t476 = extract<63:56>(v6505)
  t477 = extract<55:48>(v6505)
  t478 = extract<47:40>(v6505)
  t479 = extract<39:32>(v6505)
  t480 = extract<31:24>(v6504)
  t481 = extract<23:16>(v6504)
  t482 = extract<15:8>(v6504)
  t483 = extract<63:56>(v7821)
  t484 = extract<55:48>(v7821)
  t485 = extract<47:40>(v7821)
  t486 = extract<39:32>(v7821)
  t487 = extract<31:24>(v7821)
  t488 = extract<23:16>(v7821)
  t489 = extract<15:8>(v7821)
  t490 = extract<63:56>(v7965)
  t491 = extract<55:48>(v7965)
  t492 = extract<47:40>(v7965)
  t493 = extract<39:32>(v7965)
  t494 = extract<31:24>(v7965)
  t495 = extract<23:16>(v7965)
  t496 = extract<15:8>(v7965)
  t497 = extract<31:0>(v8278)
  t498 = (v8280 & 0x7fffff)
  t499 = extract<31:0>((v8150 + v8278))
  t500 = (v8293 & 0x7fffff)
  t501 = extract<31:0>(v8306)
  t502 = (v8313 & 0x7fffff)
  t503 = (v8285 - v8296)
  t504 = (0xe79733f0 + extract<31:0>(v8348))
  t505 = (extract<31:0>(v8306) + v8350)
  t506 = (v8359 & 0x7fffff)
  t507 = (extract<31:0>(v8401) + 0x79cf)
  t508 = (v8316 - v8370)
  t509 = extract<63:56>(v8434)
  t510 = extract<55:48>(v8434)
  t511 = extract<47:40>(v8434)
  t512 = extract<39:32>(v8434)
  t513 = extract<31:24>(v8434)
  t514 = extract<23:16>(v8434)
  t515 = extract<15:8>(v8434)
  t516 = extract<63:56>(v8447)
  t517 = extract<55:48>(v8447)
  t518 = extract<47:40>(v8447)
  t519 = extract<39:32>(v8447)
  t520 = extract<31:24>(v8447)
  t521 = extract<23:16>(v8447)
  t522 = extract<15:8>(v8447)
  t523 = extract<63:56>(v8098)
  t524 = extract<55:48>(v8098)
  t525 = extract<47:40>(v8098)
  t526 = extract<39:32>(v8098)
  t527 = extract<31:24>(v8098)
  t528 = extract<23:16>(v8098)
  t529 = extract<15:8>(v8098)
  t530 = (v8350 & 0x7fffff)
  t531 = (extract<31:0>(v8500) & extract<31:0>(v8348))
  t532 = (v8502 | extract<31:0>(v8484))
  t533 = (v8510 + v8408)
  t534 = ((((v6831 == 0) ? 0x1 : 0x0) | 0x1) & 0x3d)
  t535 = zext<?>(v8579)
  t536 = extract<63:56>(v8602)
  t537 = extract<55:48>(v8602)
  t538 = extract<47:40>(v8602)
  t539 = extract<39:32>(v8602)
  t540 = extract<31:24>(v8602)
  t541 = extract<23:16>(v8602)
  t542 = extract<15:8>(v8602)
  t543 = extract<63:56>(v8697)
  t544 = extract<55:48>(v8697)
  t545 = extract<47:40>(v8697)
  t546 = extract<39:32>(v8697)
  t547 = extract<31:24>(v8697)
  t548 = extract<23:16>(v8697)
  t549 = extract<15:8>(v8697)
  t550 = extract<63:56>(v8782)
  t551 = extract<55:48>(v8782)
  t552 = extract<47:40>(v8782)
  t553 = extract<39:32>(v8782)
  t554 = extract<31:24>(v8782)
  t555 = extract<23:16>(v8782)
  t556 = extract<15:8>(v8782)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410e3c8f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bd429a: mov rbp, rsp
    rbp = v2809;

    // 0x140bd42a4: mov r11, r12
    r11 = v2673;

    // 0x140bd42ae: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x140bd42b6: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140bd42c5: mov r10, qword ptr [r12 + 0x1b0]
    r10 = v2770;

    // 0x140bd42da: shr ecx, 0x1f
    rcx = t1;

    // 0x140bd42dd: mov rsi, rcx
    rsi = v2871;

    // 0x140bd42e7: sub rdi, r13
    rdi = t2;

    // 0x140bd42f7: lea rdx, [rcx + rdi]
    rdx = t3;

    // 0x140bd42fb: mov r14, rdi
    r14 = v2882;

    // 0x140bd4302: imul rdx, rsi
    rdx = t4;

    // 0x140bd4306: mov r12, rsi
    r12 = v2878;

    // 0x140bd4356: sub rdi, r13
    rdi = t5;

    // 0x140bd4359: add rcx, rdi
    rcx = t6;

    // 0x140bd435c: mov rbx, rdi
    rbx = v3013;

    // 0x140bd4363: sub rcx, rdx
    rcx = t7;

    // 0x140bd4366: add rax, r13
    rax = t8;

    // 0x140bd4369: add rax, rdx
    rax = t9;

    // 0x140bd436c: or rsi, r8
    rsi = v2998;

    // 0x140bd436f: imul rcx, rsi
    rcx = v3042;

    // 0x140bd4373: add rax, rcx
    rax = t10;

    // 0x140bd4390: xor rdi, qword ptr [r11 + 0x150]
    rdi = t11;

    // 0x140bd439e: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x140bd43a8: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x140bd43b3: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x140bd43be: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x140bd43c9: mov rcx, qword ptr [r11 + 0x88]
    rcx = v2058;

    // 0x140bd43d4: mov rcx, qword ptr [r11 + 0xc0]
    rcx = v2390;

    // 0x140bd43e2: mov rcx, qword ptr [r11 + 0xf0]
    rcx = v2406;

    // 0x140bd43f0: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x140bd43fe: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x140bd440c: mov rcx, qword ptr [r11 + 0x198]
    rcx = v2729;

    // 0x140bd441a: mov rcx, qword ptr [r11 + 0x1a8]
    rcx = v2755;

    // 0x140bd4425: mov rdx, qword ptr [r11 + 0xa8]
    rdx = v2315;

    // 0x140bd445e: add rdi, r13
    rdi = t12;

    // 0x140bd4461: add rdi, rax
    rdi = t13;

    // 0x140bd4468: lea rax, [rcx + r14]
    rax = t14;

    // 0x140bd446c: mov r11, r12
    r11 = v2919;

    // 0x140bd446f: imul rax, r12
    rax = t15;

    // 0x140bd4473: add rcx, rbx
    rcx = t16;

    // 0x140bd4476: sub rcx, rax
    rcx = t17;

    // 0x140bd4479: imul rcx, rsi
    rcx = v3335;

    // 0x140bd447d: add rax, rdi
    rax = t18;

    // 0x140bd44a6: mov rax, r12
    rax = v3355;

    // 0x140bd44b0: mov rdx, r12
    rdx = v3355;

    // 0x140bd44ce: or r8, r9
    r8 = v3429;

    // 0x140bd44db: imul r9, r11
    r9 = t19;

    // 0x140bd44df: mov rdi, r11
    rdi = v3321;

    // 0x140bd44e9: sub r11, r9
    r11 = t20;

    // 0x140bd44ec: imul r11, rsi
    r11 = v3494;

    // 0x140bd44fa: mov r14, r15
    r14 = v3269;

    // 0x140bd4501: add rbx, r15
    rbx = v3506;

    // 0x140bd450b: mov r15, rbx
    r15 = v3536;

    // 0x140bd4520: add r8, r9
    r8 = t21;

    // 0x140bd4533: mov r14, rcx
    r14 = v3396;

    // 0x140bd4547: or r9, r8
    r9 = v3605;

    // 0x140bd4551: mov r8, rbx
    r8 = v3644;

    // 0x140bd4557: mov rcx, rdi
    rcx = v3482;

    // 0x140bd455a: imul r8, rdi
    r8 = t22;

    // 0x140bd4562: mov r11, rax
    r11 = v3662;

    // 0x140bd4568: add r9, r8
    r9 = t23;

    // 0x140bd456b: sub r11, r8
    r11 = t24;

    // 0x140bd456e: imul r11, rsi
    r11 = v3682;

    // 0x140bd4572: mov r11, qword ptr [r11 + r9]
    r11 = v3583;

    // 0x140bd457a: mov r8, r11
    r8 = v3694;

    // 0x140bd45a5: mov r8, rbx
    r8 = v3644;

    // 0x140bd45a8: mov rdi, rbx
    rdi = v3644;

    // 0x140bd45ae: imul r8, rcx
    r8 = t25;

    // 0x140bd45b2: mov r9, rax
    r9 = v3662;

    // 0x140bd45b8: add r11, r8
    r11 = t26;

    // 0x140bd45bb: sub r9, r8
    r9 = t27;

    // 0x140bd45be: imul r9, rsi
    r9 = v3804;

    // 0x140bd45e1: mov rax, qword ptr [rbp - 0x18]
    rax = v2882;

    // 0x140bd45e5: lea r11, [r9 + rax]
    r11 = t28;

    // 0x140bd45e9: imul r11, rcx
    r11 = t29;

    // 0x140bd45ed: mov r15, qword ptr [rbp - 0x10]
    r15 = v3013;

    // 0x140bd45f1: add r9, r15
    r9 = t30;

    // 0x140bd45f4: sub r9, r11
    r9 = t31;

    // 0x140bd45f7: add r8, r13
    r8 = t32;

    // 0x140bd45fa: add r8, r11
    r8 = t33;

    // 0x140bd45fd: imul r9, rsi
    r9 = v3855;

    // 0x140bd4601: add r8, r9
    r8 = t34;

    // 0x140bd462c: lea r11, [r9 + rax]
    r11 = t35;

    // 0x140bd4630: imul r11, rcx
    r11 = t36;

    // 0x140bd4634: add r9, r15
    r9 = t37;

    // 0x140bd4637: sub r9, r11
    r9 = t38;

    // 0x140bd463a: add r8, r13
    r8 = t39;

    // 0x140bd463d: mov r14, r13
    r14 = v2844;

    // 0x140bd4640: add r8, r11
    r8 = t40;

    // 0x140bd4643: imul r9, rsi
    r9 = v3933;

    // 0x140bd4647: add r8, r9
    r8 = t41;

    // 0x140bd4672: lea r11, [r9 + rax]
    r11 = t42;

    // 0x140bd4676: imul r11, rcx
    r11 = t43;

    // 0x140bd467a: add r9, r15
    r9 = t44;

    // 0x140bd467d: sub r9, r11
    r9 = t45;

    // 0x140bd4680: add r8, r13
    r8 = t46;

    // 0x140bd4683: add r8, r11
    r8 = t47;

    // 0x140bd4686: imul r9, rsi
    r9 = v4008;

    // 0x140bd468a: add r8, r9
    r8 = t48;

    // 0x140bd469b: mov r8, rdi
    r8 = v3772;

    // 0x140bd469e: sub r8, r12
    r8 = v4053;

    // 0x140bd46a1: imul r8, rcx
    r8 = t49;

    // 0x140bd46a9: sub r9, r12
    r9 = v4067;

    // 0x140bd46ac: sub r9, r8
    r9 = t50;

    // 0x140bd46af: add r8, r12
    r8 = v4063;

    // 0x140bd46b2: imul r9, rsi
    r9 = v4077;

    // 0x140bd46d4: lea r11, [r9 + rax]
    r11 = t51;

    // 0x140bd46d8: mov rdi, rax
    rdi = v3837;

    // 0x140bd46db: imul r11, rcx
    r11 = t52;

    // 0x140bd46df: add r9, r15
    r9 = t53;

    // 0x140bd46e2: sub r9, r11
    r9 = t54;

    // 0x140bd46e5: add r8, r13
    r8 = t55;

    // 0x140bd46e8: add r8, r11
    r8 = t56;

    // 0x140bd46eb: imul r9, rsi
    r9 = v4134;

    // 0x140bd46ef: add r8, r9
    r8 = t57;

    // 0x140bd46f2: mov r9, rbx
    r9 = v4097;

    // 0x140bd4702: mov rax, rbx
    rax = v4097;

    // 0x140bd47a4: mov rbx, rcx
    rbx = v3656;

    // 0x140bd47a7: imul rax, rcx
    rax = t58;

    // 0x140bd47af: mov r9, r11
    r9 = v4384;

    // 0x140bd47b2: mov rcx, r11
    rcx = v4384;

    // 0x140bd47b8: add r8, rax
    r8 = t59;

    // 0x140bd47bb: sub r9, rax
    r9 = t60;

    // 0x140bd47be: mov rax, rsi
    rax = v3066;

    // 0x140bd47c5: imul r9, rsi
    r9 = v4406;

    // 0x140bd47c9: mov rsi, qword ptr [r9 + r8]
    rsi = v4305;

    // 0x140bd47e7: lea r11, [r9 + rdi]
    r11 = t61;

    // 0x140bd47eb: imul r11, rbx
    r11 = t62;

    // 0x140bd47ef: mov r15, rbx
    r15 = v4378;

    // 0x140bd47f2: add r9, qword ptr [rbp - 0x10]
    r9 = t63;

    // 0x140bd47f6: sub r9, r11
    r9 = t64;

    // 0x140bd47f9: add r8, r14
    r8 = t65;

    // 0x140bd47fc: add r8, r11
    r8 = t66;

    // 0x140bd47ff: imul r9, rax
    r9 = v4468;

    // 0x140bd4803: add r8, r9
    r8 = t67;

    // 0x140bd4835: mov r11, r10
    r11 = v2859;

    // 0x140bd483c: mov rax, r8
    rax = v4550;

    // 0x140bd4849: mov r9, qword ptr [rbp - 0x40]
    r9 = v3174;

    // 0x140bd484d: mov ebx, r9d
    rbx = t68;

    // 0x140bd4850: and ebx, r10d
    rbx = t69;

    // 0x140bd4853: lea esi, [r9 + 0x30]
    rsi = t70;

    // 0x140bd4857: and esi, r10d
    rsi = t71;

    // 0x140bd485a: mov r8, r9
    r8 = v4567;

    // 0x140bd485d: mov r13, r9
    r13 = v4567;

    // 0x140bd4860: shr r8, 0x17
    r8 = t72;

    // 0x140bd4864: mov r9d, r8d
    r9 = t73;

    // 0x140bd4867: and r9d, r10d
    r9 = t74;

    // 0x140bd486c: adc r8d, 0
    r8 = t75;

    // 0x140bd4870: mov ebx, r8d
    rbx = t75;

    // 0x140bd4873: shl r8, 0x17
    r8 = t76;

    // 0x140bd4877: or rsi, r8
    rsi = t77;

    // 0x140bd487a: and ebx, r10d
    rbx = t78;

    // 0x140bd487d: mov r8, r13
    r8 = v4593;

    // 0x140bd4880: shr r8, 0x2e
    r8 = t79;

    // 0x140bd4887: adc r8d, 0
    r8 = t80;

    // 0x140bd488b: shl r8, 0x2e
    r8 = t81;

    // 0x140bd4899: and rsi, r9
    rsi = t82;

    // 0x140bd489c: sub rsi, rcx
    rsi = t83;

    // 0x140bd489f: add rsi, r8
    rsi = t84;

    // 0x140bd48c2: or rdx, r12
    rdx = v4726;

    // 0x140bd48c5: mov rax, qword ptr [rbp - 0x20]
    rax = v3300;

    // 0x140bd48c9: sub rax, rdx
    rax = t85;

    // 0x140bd48cc: imul rax, r15
    rax = t86;

    // 0x140bd48d0: add rcx, rsi
    rcx = v4388;

    // 0x140bd48d6: add rdx, rax
    rdx = t87;

    // 0x140bd48d9: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2968;

    // 0x140bd48e1: add rcx, rdx
    rcx = v4777;

    // 0x140bd48e4: add rdx, rsi
    rdx = v4712;

    // 0x140bd48ea: mov r12, qword ptr [rbp - 0x48]
    r12 = v2938;

    // 0x140bd48f2: mov r9, qword ptr [rdx + rcx]
    r9 = v4431;

    // 0x140bd4910: mov r8, qword ptr [rbp - 0x18]
    r8 = v2882;

    // 0x140bd4914: lea rcx, [rax + r8]
    rcx = t88;

    // 0x140bd4918: imul rcx, r15
    rcx = t89;

    // 0x140bd491c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3013;

    // 0x140bd4920: add rax, rdx
    rax = t90;

    // 0x140bd4923: sub rax, rcx
    rax = t91;

    // 0x140bd492d: add rsi, r14
    rsi = t92;

    // 0x140bd4930: add rsi, rcx
    rsi = t93;

    // 0x140bd4933: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3066;

    // 0x140bd4937: imul rax, rdi
    rax = v4876;

    // 0x140bd493b: add rsi, rax
    rsi = t94;

    // 0x140bd4945: mov rax, r9
    rax = v4837;

    // 0x140bd4977: imul r8, r15
    r8 = t95;

    // 0x140bd4982: mov rsi, rdx
    rsi = v4866;

    // 0x140bd4985: sub rsi, r8
    rsi = t96;

    // 0x140bd4988: imul rsi, rdi
    rsi = v5027;

    // 0x140bd49b5: add r8, r14
    r8 = t97;

    // 0x140bd49e6: sub rdx, r14
    rdx = t98;

    // 0x140bd49e9: sub rdx, rcx
    rdx = t99;

    // 0x140bd49f6: add rsi, rdx
    rsi = t100;

    // 0x140bd49fd: add rsi, rax
    rsi = t101;

    // 0x140bd4a00: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3377;

    // 0x140bd4a04: sub r14, rdx
    r14 = t102;

    // 0x140bd4a07: add r14, rcx
    r14 = t103;

    // 0x140bd4a0a: sub r14, r10
    r14 = v5198;

    // 0x140bd4a17: add rcx, r14
    rcx = t104;

    // 0x140bd4a1a: imul rsi, r15
    rsi = t105;

    // 0x140bd4a1e: add rcx, rsi
    rcx = t106;

    // 0x140bd4a2c: mov rsi, rdx
    rsi = v5188;

    // 0x140bd4a2f: sub rax, r10
    rax = v5242;

    // 0x140bd4a32: sub rax, rcx
    rax = v5252;

    // 0x140bd4a35: mov rdx, rax
    rdx = v5260;

    // 0x140bd4a45: add r10, rsi
    r10 = v5250;

    // 0x140bd4a48: add r10, rcx
    r10 = v5280;

    // 0x140bd4a4f: add r10, rax
    r10 = v5288;

    // 0x140bd4a5b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3200;

    // 0x140bd4a62: mov rcx, rsi
    rcx = v5321;

    // 0x140bd4a68: mov rdx, rsi
    rdx = v5321;

    // 0x140bd4a79: mov r15, r12
    r15 = v5348;

    // 0x140bd4a8b: add r15, rax
    r15 = v5361;

    // 0x140bd4a95: mov rdi, r8
    rdi = v5384;

    // 0x140bd4a9c: add rdi, r15
    rdi = v5376;

    // 0x140bd4aac: mov r13, r15
    r13 = v5407;

    // 0x140bd4ad7: mov r9, rdi
    r9 = v5397;

    // 0x140bd4b24: mov rdx, rsi
    rdx = v5321;

    // 0x140bd4b44: mov rdx, r11
    rdx = v5416;

    // 0x140bd4b4e: mov rsi, r13
    rsi = v5414;

    // 0x140bd4b63: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4992;

    // 0x140bd4b67: mov r13, qword ptr [rbp - 0xe8]
    r13 = v4917;

    // 0x140bd4bcd: mov r8, qword ptr [rbp - 0x60]
    r8 = v3269;

    // 0x140bd4bd1: mov r9, qword ptr [rbp - 0x10]
    r9 = v5035;

    // 0x140bd4bd5: mov r10, qword ptr [rbp - 0x18]
    r10 = v5088;

    // 0x140bd4c0d: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4548;

    // 0x140bd4c21: mov rdi, rax
    rdi = v5953;

    // 0x140bd4c3b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4097;

    // 0x140bd4c52: mov r13, qword ptr [rbp - 0x30]
    r13 = v4550;

    // 0x140bd4c5d: mov r8, qword ptr [rbp - 0x98]
    r8 = v4183;

    // 0x140bd4c96: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4458;

    // 0x140bd4c9d: imul rdx, r15
    rdx = t107;

    // 0x140bd4ca8: add r8, rdx
    r8 = t108;

    // 0x140bd4cab: sub r8, rax
    r8 = v6121;

    // 0x140bd4cae: add rax, rdi
    rax = v5987;

    // 0x140bd4cb1: mov r12, qword ptr [rbp - 0x38]
    r12 = v2968;

    // 0x140bd4cb9: add r8, rax
    r8 = v6137;

    // 0x140bd4cc6: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2846;

    // 0x140bd4ccd: mov rax, r11
    rax = v6161;

    // 0x140bd4cd0: xor rax, rsi
    rax = t109;

    // 0x140bd4cd3: imul rax, rsi
    rax = t110;

    // 0x140bd4cd7: mov rcx, rax
    rcx = v6172;

    // 0x140bd4cda: shr rcx, 0x3c
    rcx = t111;

    // 0x140bd4cde: mov rdx, rax
    rdx = v6172;

    // 0x140bd4ce1: shr rdx, 0x20
    rdx = t112;

    // 0x140bd4ce5: shr rdx, cl
    rdx = t113;

    // 0x140bd4ce8: xor rdx, rax
    rdx = t114;

    // 0x140bd4cf5: mov r10, r11
    r10 = v6161;

    // 0x140bd4cf8: xor r10, r9
    r10 = t115;

    // 0x140bd4cfb: imul r10, r9
    r10 = t116;

    // 0x140bd4cff: mov rcx, r10
    rcx = v6219;

    // 0x140bd4d02: shr rcx, 0x3c
    rcx = t117;

    // 0x140bd4d06: mov rax, r10
    rax = v6219;

    // 0x140bd4d09: shr rax, 0x20
    rax = t118;

    // 0x140bd4d0d: shr rax, cl
    rax = t119;

    // 0x140bd4d10: imul rdx, rsi
    rdx = t120;

    // 0x140bd4d14: xor rax, r10
    rax = t121;

    // 0x140bd4d17: imul rax, r9
    rax = t122;

    // 0x140bd4d1b: xor rdx, rax
    rdx = t123;

    // 0x140bd4d28: mov r10, r11
    r10 = v6161;

    // 0x140bd4d2b: mov rdi, r11
    rdi = v6161;

    // 0x140bd4d2e: xor r10, r9
    r10 = t124;

    // 0x140bd4d31: imul r10, r9
    r10 = t125;

    // 0x140bd4d35: mov rcx, r10
    rcx = v6283;

    // 0x140bd4d38: shr rcx, 0x3c
    rcx = t126;

    // 0x140bd4d3c: mov r11, r10
    r11 = v6283;

    // 0x140bd4d3f: shr r11, 0x20
    r11 = t127;

    // 0x140bd4d43: shr r11, cl
    r11 = t128;

    // 0x140bd4d50: add rsi, rdx
    rsi = t129;

    // 0x140bd4d53: xor r11, r10
    r11 = t130;

    // 0x140bd4d56: imul r11, r9
    r11 = t131;

    // 0x140bd4d5a: xor r11, rax
    r11 = t132;

    // 0x140bd4d67: xor r9, r11
    r9 = t133;

    // 0x140bd4d74: mov r10, rdi
    r10 = v6274;

    // 0x140bd4d77: xor r10, rdx
    r10 = t134;

    // 0x140bd4d7a: imul r10, rdx
    r10 = t135;

    // 0x140bd4d7e: mov rcx, r10
    rcx = v6360;

    // 0x140bd4d81: shr rcx, 0x3c
    rcx = t136;

    // 0x140bd4d85: mov r11, r10
    r11 = v6360;

    // 0x140bd4d88: shr r11, 0x20
    r11 = t137;

    // 0x140bd4d8c: shr r11, cl
    r11 = t138;

    // 0x140bd4d8f: xor r11, r10
    r11 = t139;

    // 0x140bd4d92: imul r11, rdx
    r11 = t140;

    // 0x140bd4d96: xor r11, rax
    r11 = t141;

    // 0x140bd4da3: xor rcx, r11
    rcx = t142;

    // 0x140bd4da8: or rcx, r9
    rcx = t143;

    // 0x140bd4dab: sete dl
    rdx = t144;

    // 0x140bd4db8: mov r10, rdi
    r10 = v6274;

    // 0x140bd4dbb: xor r10, r9
    r10 = t145;

    // 0x140bd4dbe: imul r10, r9
    r10 = t146;

    // 0x140bd4dc2: mov rcx, r10
    rcx = v6443;

    // 0x140bd4dc5: shr rcx, 0x3c
    rcx = t147;

    // 0x140bd4dc9: mov r11, r10
    r11 = v6443;

    // 0x140bd4dcc: shr r11, 0x20
    r11 = t148;

    // 0x140bd4dd0: shr r11, cl
    r11 = t149;

    // 0x140bd4dd3: xor r11, r10
    r11 = t150;

    // 0x140bd4dd6: imul r11, r9
    r11 = t151;

    // 0x140bd4dda: xor r11, rax
    r11 = t152;

    // 0x140bd4def: sete al
    rax = t153;

    // 0x140bd4df2: and eax, edx
    rax = t154;

    // 0x140bd4df4: mov rdi, rax
    rdi = v6505;

    // 0x140bd4e05: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3174;

    // 0x140bd4e09: mov rax, rbx
    rax = v6527;

    // 0x140bd4e0c: xor rax, r9
    rax = t155;

    // 0x140bd4e0f: imul rax, r9
    rax = t156;

    // 0x140bd4e13: mov rcx, rax
    rcx = v6538;

    // 0x140bd4e16: shr rcx, 0x3c
    rcx = t157;

    // 0x140bd4e1a: mov rdx, rax
    rdx = v6538;

    // 0x140bd4e1d: shr rdx, 0x20
    rdx = t158;

    // 0x140bd4e21: shr rdx, cl
    rdx = t159;

    // 0x140bd4e24: xor rdx, rax
    rdx = t160;

    // 0x140bd4e31: mov r11, rbx
    r11 = v6527;

    // 0x140bd4e34: xor r11, r10
    r11 = t161;

    // 0x140bd4e37: imul r11, r10
    r11 = t162;

    // 0x140bd4e3b: mov rcx, r11
    rcx = v6585;

    // 0x140bd4e3e: shr rcx, 0x3c
    rcx = t163;

    // 0x140bd4e42: mov rax, r11
    rax = v6585;

    // 0x140bd4e45: shr rax, 0x20
    rax = t164;

    // 0x140bd4e49: shr rax, cl
    rax = t165;

    // 0x140bd4e4c: imul rdx, r9
    rdx = t166;

    // 0x140bd4e50: xor rax, r11
    rax = t167;

    // 0x140bd4e53: imul rax, r10
    rax = t168;

    // 0x140bd4e57: xor rdx, rax
    rdx = t169;

    // 0x140bd4e64: mov r10, rbx
    r10 = v6527;

    // 0x140bd4e67: xor r10, r9
    r10 = t170;

    // 0x140bd4e6a: imul r10, r9
    r10 = t171;

    // 0x140bd4e6e: mov rcx, r10
    rcx = v6647;

    // 0x140bd4e71: shr rcx, 0x3c
    rcx = t172;

    // 0x140bd4e75: mov r11, r10
    r11 = v6647;

    // 0x140bd4e78: shr r11, 0x20
    r11 = t173;

    // 0x140bd4e7c: shr r11, cl
    r11 = t174;

    // 0x140bd4e89: xor rcx, rdx
    rcx = t175;

    // 0x140bd4e8c: xor r11, r10
    r11 = t176;

    // 0x140bd4e8f: imul r11, r9
    r11 = t177;

    // 0x140bd4e93: xor r11, rax
    r11 = t178;

    // 0x140bd4ea0: xor r9, r11
    r9 = t179;

    // 0x140bd4ea3: or r9, rcx
    r9 = t180;

    // 0x140bd4eb0: mov r10, rbx
    r10 = v6527;

    // 0x140bd4eb3: xor r10, rdx
    r10 = t181;

    // 0x140bd4eb6: imul r10, rdx
    r10 = t182;

    // 0x140bd4eba: mov rcx, r10
    rcx = v6730;

    // 0x140bd4ebd: shr rcx, 0x3c
    rcx = t183;

    // 0x140bd4ec1: mov r11, r10
    r11 = v6730;

    // 0x140bd4ec4: shr r11, 0x20
    r11 = t184;

    // 0x140bd4ec8: shr r11, cl
    r11 = t185;

    // 0x140bd4ecb: xor r11, r10
    r11 = t186;

    // 0x140bd4ece: imul r11, rdx
    r11 = t187;

    // 0x140bd4ed2: xor r11, rax
    r11 = t188;

    // 0x140bd4edf: xor rcx, r11
    rcx = t189;

    // 0x140bd4ee2: imul rsi, rdi
    rsi = t190;

    // 0x140bd4ee9: mov rdi, r13
    rdi = v6020;

    // 0x140bd4efd: sub rdx, rsi
    rdx = t191;

    // 0x140bd4f04: or rcx, r9
    rcx = t192;

    // 0x140bd4f0c: sete cl
    rcx = t193;

    // 0x140bd4f15: mov r11, rcx
    r11 = v6841;

    // 0x140bd4f26: mov rdi, rbx
    rdi = v6527;

    // 0x140bd4f29: xor rdi, r9
    rdi = t194;

    // 0x140bd4f2c: imul rdi, r9
    rdi = t195;

    // 0x140bd4f30: mov rcx, rdi
    rcx = v6872;

    // 0x140bd4f33: shr rcx, 0x3c
    rcx = t196;

    // 0x140bd4f37: mov r10, rdi
    r10 = v6872;

    // 0x140bd4f3a: shr r10, 0x20
    r10 = t197;

    // 0x140bd4f3e: shr r10, cl
    r10 = t198;

    // 0x140bd4f41: xor r10, rdi
    r10 = t199;

    // 0x140bd4f44: imul r10, r9
    r10 = t200;

    // 0x140bd4f48: xor r10, rax
    r10 = t201;

    // 0x140bd4f4b: add rdx, rsi
    rdx = v6786;

    // 0x140bd4f4e: sub r10, rdx
    r10 = t202;

    // 0x140bd4f5b: add rbx, r10
    rbx = t203;

    // 0x140bd4f62: add rbx, rdx
    rbx = v6919;

    // 0x140bd4f6f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3694;

    // 0x140bd4f73: mov rsi, rdi
    rsi = v6959;

    // 0x140bd4f7d: mov rcx, rsi
    rcx = v6970;

    // 0x140bd4f84: mov rax, rsi
    rax = v6970;

    // 0x140bd4f98: mov r10, rdi
    r10 = v6959;

    // 0x140bd4fa2: mov rcx, r10
    rcx = v7010;

    // 0x140bd4fa9: mov r11, r10
    r11 = v7010;

    // 0x140bd4fb0: shr r11, cl
    r11 = v7025;

    // 0x140bd4fdb: mov r9, rdi
    r9 = v6959;

    // 0x140bd4fe5: mov rcx, r9
    rcx = v7088;

    // 0x140bd4fec: mov r10, r9
    r10 = v7088;

    // 0x140bd5021: mov rcx, rdi
    rcx = v7160;

    // 0x140bd5028: mov r9, rdi
    r9 = v7160;

    // 0x140bd5049: mov rax, r14
    rax = v5962;

    // 0x140bd5056: mov rdi, r12
    rdi = v6145;

    // 0x140bd505e: mov r13, r14
    r13 = v5962;

    // 0x140bd506b: sub rax, rbx
    rax = t204;

    // 0x140bd5085: or ecx, r15d
    rcx = t1;

    // 0x140bd508e: lea r9, [rbx + rax]
    r9 = v6949;

    // 0x140bd509c: sub r11, r9
    r11 = t205;

    // 0x140bd50a3: add r9, r11
    r9 = v7307;

    // 0x140bd50b0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3252;

    // 0x140bd50b4: mov r15, rdi
    r15 = v7333;

    // 0x140bd50be: mov rcx, r15
    rcx = v7344;

    // 0x140bd50c5: mov rdx, r15
    rdx = v7344;

    // 0x140bd50d9: sub r14, r9
    r14 = t206;

    // 0x140bd50ed: mov r10, rdi
    r10 = v7333;

    // 0x140bd50f7: mov rcx, r10
    rcx = v7405;

    // 0x140bd50fe: mov r15, r10
    r15 = v7405;

    // 0x140bd5129: mov r15, rdi
    r15 = v7333;

    // 0x140bd5133: mov rcx, r15
    rcx = v7472;

    // 0x140bd513a: mov r12, r15
    r12 = v7472;

    // 0x140bd515e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2938;

    // 0x140bd5182: mov r12, rdi
    r12 = v7333;

    // 0x140bd518c: mov rcx, r12
    rcx = v7576;

    // 0x140bd5193: mov r13, r12
    r13 = v7576;

    // 0x140bd51a7: mov r10, qword ptr [rbp - 0x68]
    r10 = v5300;

    // 0x140bd51cf: mov r8, rsi
    r8 = v7662;

    // 0x140bd51e3: mov rcx, rdi
    rcx = v7675;

    // 0x140bd51ea: mov r10, rdi
    r10 = v7675;

    // 0x140bd5205: mov rcx, r10
    rcx = v7724;

    // 0x140bd5208: sub rcx, rbx
    rcx = t207;

    // 0x140bd520b: sub rcx, rax
    rcx = v7733;

    // 0x140bd520e: sub rcx, r11
    rcx = v7741;

    // 0x140bd5211: sub rcx, r14
    rcx = v7749;

    // 0x140bd521e: add rdx, rcx
    rdx = t208;

    // 0x140bd5221: add rbx, qword ptr [rbp - 0xe0]
    rbx = t209;

    // 0x140bd5228: add rbx, rax
    rbx = v7775;

    // 0x140bd522b: add rbx, r11
    rbx = v7783;

    // 0x140bd522e: add rbx, r14
    rbx = v7791;

    // 0x140bd523b: add rax, rbx
    rax = t210;

    // 0x140bd5242: add rax, rdx
    rax = v7809;

    // 0x140bd5249: mov rax, qword ptr [rbp - 0x90]
    rax = v3104;

    // 0x140bd5250: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3161;

    // 0x140bd5257: sub rax, rsi
    rax = t211;

    // 0x140bd525a: mov r14, qword ptr [rbp - 0x18]
    r14 = v6841;

    // 0x140bd525e: or r14, qword ptr [rbp - 0x10]
    r14 = v6794;

    // 0x140bd5266: mov rdx, rax
    rdx = v7861;

    // 0x140bd5269: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3135;

    // 0x140bd5270: sub rcx, rsi
    rcx = t212;

    // 0x140bd5273: add rax, rsi
    rax = v7842;

    // 0x140bd5276: sub rcx, rdx
    rcx = v7869;

    // 0x140bd5279: mov rdx, r8
    rdx = v7706;

    // 0x140bd527c: mov rbx, r8
    rbx = v7706;

    // 0x140bd5283: mov r11, qword ptr [rbp - 0x30]
    r11 = v7539;

    // 0x140bd5287: or rdx, r11
    rdx = v7908;

    // 0x140bd5291: mov r8, qword ptr [rbp - 0x38]
    r8 = v7289;

    // 0x140bd5295: or rdx, r8
    rdx = v7928;

    // 0x140bd5298: mov r12, rdx
    r12 = v7930;

    // 0x140bd529b: mov rdi, rdx
    rdi = v7930;

    // 0x140bd52a5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7254;

    // 0x140bd52a9: or r12, rsi
    r12 = v7952;

    // 0x140bd52b0: add rcx, rax
    rcx = v7877;

    // 0x140bd52cb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3949;

    // 0x140bd52d2: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3148;

    // 0x140bd52d9: sub rdx, rcx
    rdx = t213;

    // 0x140bd52dc: add rdx, rax
    rdx = t214;

    // 0x140bd52e9: add rax, rdx
    rax = t215;

    // 0x140bd52ec: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4228;

    // 0x140bd5310: add rcx, rax
    rcx = v7995;

    // 0x140bd5313: sub r15, rcx
    r15 = t216;

    // 0x140bd531a: add rcx, r15
    rcx = v8050;

    // 0x140bd531d: add r15, rax
    r15 = v8046;

    // 0x140bd5327: add r15, rcx
    r15 = v8070;

    // 0x140bd533c: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3200;

    // 0x140bd5343: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5987;

    // 0x140bd534a: mov rax, r9
    rax = v8116;

    // 0x140bd5351: add rcx, rax
    rcx = v8114;

    // 0x140bd535b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4837;

    // 0x140bd535f: mov r13, rsi
    r13 = v8150;

    // 0x140bd5365: mov rdi, rcx
    rdi = v8130;

    // 0x140bd5368: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3239;

    // 0x140bd5372: add rdi, rdx
    rdi = v8162;

    // 0x140bd5375: sub r13, rdx
    r13 = v8154;

    // 0x140bd5378: sub rcx, rdx
    rcx = v8166;

    // 0x140bd537b: add rdx, rax
    rdx = v8126;

    // 0x140bd537e: sub r9, rdx
    r9 = v8116;

    // 0x140bd5385: add rdi, r13
    rdi = v8174;

    // 0x140bd5388: mov rax, rcx
    rax = v8190;

    // 0x140bd538b: sub rax, r13
    rax = v8226;

    // 0x140bd538e: sub r9, r13
    r9 = v8206;

    // 0x140bd5395: add rdi, rax
    rdi = v8218;

    // 0x140bd5398: sub r9, rax
    r9 = v8236;

    // 0x140bd539f: add r9, rdi
    r9 = v8248;

    // 0x140bd53a2: mov r11, r9
    r11 = v8268;

    // 0x140bd53a5: mov r9, qword ptr [rbp - 0x120]
    r9 = v3213;

    // 0x140bd53ac: mov eax, r9d
    rax = t217;

    // 0x140bd53b4: and eax, edx
    rax = t218;

    // 0x140bd53b6: lea ecx, [rsi + r9]
    rcx = t219;

    // 0x140bd53ba: and ecx, edx
    rcx = t220;

    // 0x140bd53bc: mov rdi, r9
    rdi = v8278;

    // 0x140bd53bf: shr rdi, 0x17
    rdi = t221;

    // 0x140bd53c3: mov r8d, edi
    r8 = t222;

    // 0x140bd53c6: and r8d, edx
    r8 = t223;

    // 0x140bd53c9: mov r13, rsi
    r13 = v8150;

    // 0x140bd53d4: seta bl
    rbx = t224;

    // 0x140bd53d7: add r13d, ebx
    r13 = t225;

    // 0x140bd53da: add edi, r13d
    rdi = t226;

    // 0x140bd53dd: mov eax, edi
    rax = t226;

    // 0x140bd53df: and eax, edx
    rax = t227;

    // 0x140bd53e1: shl rdi, 0x17
    rdi = t228;

    // 0x140bd53e5: or rdi, rcx
    rdi = t229;

    // 0x140bd53ec: mov rcx, r9
    rcx = v8278;

    // 0x140bd53ef: shr rcx, 0x2e
    rcx = t230;

    // 0x140bd53f3: add ecx, esi
    rcx = t231;

    // 0x140bd53fa: mov rax, qword ptr [rbp - 0xf8]
    rax = v2673;

    // 0x140bd5401: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7821;

    // 0x140bd5408: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7965;

    // 0x140bd541e: mov r15, rax
    r15 = v8432;

    // 0x140bd5421: seta dl
    rdx = t232;

    // 0x140bd542d: sete al
    rax = t233;

    // 0x140bd5430: and eax, ebx
    rax = t234;

    // 0x140bd5432: or eax, edx
    rax = t235;

    // 0x140bd5434: add eax, ecx
    rax = t236;

    // 0x140bd5440: and rdi, rcx
    rdi = t237;

    // 0x140bd5443: shl rax, 0x2e
    rax = t238;

    // 0x140bd5447: or rdi, rax
    rdi = t239;

    // 0x140bd5455: mov bl, byte ptr [rbp - 0x20]
    rbx = t240;

    // 0x140bd5458: or bl, cl
    rbx = t241;

    // 0x140bd545a: and bl, al
    rbx = t242;

    // 0x140bd545c: movzx eax, bl
    rax = t243;

    // 0x140bd545f: or rax, r12
    rax = v8581;

    // 0x140bd5462: sub r9, rdi
    r9 = t244;

    // 0x140bd5465: imul rax, r9
    rax = t245;

    // 0x140bd5469: add rax, rdi
    rax = t246;

    // 0x140bd547d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3949;

    // 0x140bd5484: imul rax, rsi
    rax = t247;

    // 0x140bd5492: imul rcx, rsi
    rcx = t248;

    // 0x140bd54a0: add rsi, qword ptr [rbp - 0xc0]
    rsi = t249;

    // 0x140bd54a7: add rsi, rcx
    rsi = t250;

    // 0x140bd54ad: or rdx, qword ptr [rbp - 0x130]
    rdx = v2998;

    // 0x140bd54b4: or rdx, qword ptr [rbp - 0x90]
    rdx = v8660;

    // 0x140bd54bb: mov r9, qword ptr [rbp - 0x38]
    r9 = v7289;

    // 0x140bd54bf: or rdx, r9
    rdx = v8667;

    // 0x140bd54c2: imul rdx, rsi
    rdx = v8645;

    // 0x140bd54d0: add rcx, rax
    rcx = t251;

    // 0x140bd54d3: add rcx, rdx
    rcx = t252;

    // 0x140bd54dd: mov rax, qword ptr [rbp - 0x128]
    rax = v3226;

    // 0x140bd54e4: sub rdi, rax
    rdi = t253;

    // 0x140bd54eb: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4097;

    // 0x140bd54f2: sub rcx, rax
    rcx = t254;

    // 0x140bd54f5: sub rcx, rdi
    rcx = v8732;

    // 0x140bd54f8: mov r13, qword ptr [rbp - 0x40]
    r13 = v7254;

    // 0x140bd5500: add rcx, rdi
    rcx = v8726;

    // 0x140bd5503: add rax, rcx
    rax = v8716;

    // 0x140bd5511: add rcx, rax
    rcx = v8762;

    // 0x140bd5533: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3187;

    // 0x140bd553d: add rcx, rax
    rcx = v8811;

    // 0x140bd5540: mov r14, qword ptr [rbp - 0x30]
    r14 = v7539;

    // 0x140bd5548: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3122;

    // 0x140bd554f: sub rax, rcx
    rax = v8803;

    // 0x140bd5570: add rax, rsi
    rax = v8833;

    // 0x140bd5573: add rax, rcx
    rax = v8867;

    // 0x140bd5583: mov r12, qword ptr [rbp - 0x80]
    r12 = v7706;

    // 0x140bd558b: add rcx, rdx
    rcx = v8885;

    // 0x140bd55b6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6505;

    // 0x140bd55ba: imul rax, rcx
    rax = t255;

    // 0x140bd55c8: imul rdi, rcx
    rdi = t256;

    // 0x140bd55d6: add rdx, rdi
    rdx = t257;

    // 0x140bd55de: sub rdi, rdx
    rdi = v8957;

    // 0x140bd55eb: add r8, rdi
    r8 = t258;

    // 0x140bd55f3: sub rdi, r8
    rdi = v8975;

    // 0x140bd5600: add r11, rdi
    r11 = t259;

    // 0x140bd5607: sub rdi, r11
    rdi = v8997;

    // 0x140bd5614: add rcx, rdi
    rcx = t260;

    // 0x140bd561b: sub rdi, rcx
    rdi = v9019;

    // 0x140bd5628: add rsi, rdi
    rsi = t261;

    // 0x140bd562f: sub rdi, rsi
    rdi = v9041;

    // 0x140bd563c: add r9, rdi
    r9 = t262;

    // 0x140bd5643: add rax, rbx
    rax = t263;

    // 0x140bd5646: add rax, rdx
    rax = v9085;

    // 0x140bd5649: add rax, r8
    rax = v9093;

    // 0x140bd564c: add rax, r11
    rax = v9101;

    // 0x140bd564f: add rax, rcx
    rax = v9109;

    // 0x140bd5652: add rax, rsi
    rax = v9117;

    // 0x140bd5655: add rax, r9
    rax = v9125;

    // 0x140bd5658: add rax, qword ptr [rbp - 0x48]
    rax = t264;

    // 0x140bd5666: add rcx, rax
    rcx = t265;

    // 0x140bd5669: mov r12, r15
    r12 = v8482;

    // 0x140bd5673: pop rbp
    rbp = v2057;

    // 0x14041a3b0: mov rsp, r12
    rsp = v9159;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8447;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8098;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8276;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8602;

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
    rdi = v8697;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8782;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041a3c0: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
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
    *(uint8_t*)0x7fff001fee77 = t273;
    *(uint8_t*)0x7fff001fee76 = t274;
    *(uint8_t*)0x7fff001fee75 = t275;
    *(uint8_t*)0x7fff001fee74 = t276;
    *(uint8_t*)0x7fff001fee73 = t277;
    *(uint8_t*)0x7fff001fee72 = t278;
    *(uint8_t*)0x7fff001fee71 = t279;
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
    *(uint8_t*)0x7fff001fee97 = t280;
    *(uint8_t*)0x7fff001fee96 = t281;
    *(uint8_t*)0x7fff001fee95 = t282;
    *(uint8_t*)0x7fff001fee94 = t283;
    *(uint8_t*)0x7fff001fee93 = t284;
    *(uint8_t*)0x7fff001fee92 = t285;
    *(uint8_t*)0x7fff001fee91 = t286;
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
    *(uint8_t*)0x7fff001feecf = t287;
    *(uint8_t*)0x7fff001feece = t288;
    *(uint8_t*)0x7fff001feecd = t289;
    *(uint8_t*)0x7fff001feecc = t290;
    *(uint8_t*)0x7fff001feecb = t291;
    *(uint8_t*)0x7fff001feeca = t292;
    *(uint8_t*)0x7fff001feec9 = t293;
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
    *(uint8_t*)0x7fff001fee27 = t294;
    *(uint8_t*)0x7fff001fee26 = t295;
    *(uint8_t*)0x7fff001fee25 = t296;
    *(uint8_t*)0x7fff001fee24 = t297;
    *(uint8_t*)0x7fff001fee23 = t298;
    *(uint8_t*)0x7fff001fee22 = t299;
    *(uint8_t*)0x7fff001fee21 = t300;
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
    *(uint8_t*)0x7fff001fef2f = t301;
    *(uint8_t*)0x7fff001fef2e = t302;
    *(uint8_t*)0x7fff001fef2d = t303;
    *(uint8_t*)0x7fff001fef2c = t304;
    *(uint8_t*)0x7fff001fef2b = t305;
    *(uint8_t*)0x7fff001fef2a = t306;
    *(uint8_t*)0x7fff001fef29 = t307;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t308;
    *(uint8_t*)0x7fff001fef3e = t309;
    *(uint8_t*)0x7fff001fef3d = t310;
    *(uint8_t*)0x7fff001fef3c = t311;
    *(uint8_t*)0x7fff001fef3b = t312;
    *(uint8_t*)0x7fff001fef3a = t313;
    *(uint8_t*)0x7fff001fef39 = t314;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t315;
    *(uint8_t*)0x7fff001fef46 = t316;
    *(uint8_t*)0x7fff001fef45 = t317;
    *(uint8_t*)0x7fff001fef44 = t318;
    *(uint8_t*)0x7fff001fef43 = t319;
    *(uint8_t*)0x7fff001fef42 = t320;
    *(uint8_t*)0x7fff001fef41 = t321;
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
    *(uint8_t*)0x7fff001fef67 = t322;
    *(uint8_t*)0x7fff001fef66 = t323;
    *(uint8_t*)0x7fff001fef65 = t324;
    *(uint8_t*)0x7fff001fef64 = t325;
    *(uint8_t*)0x7fff001fef63 = t326;
    *(uint8_t*)0x7fff001fef62 = t327;
    *(uint8_t*)0x7fff001fef61 = t328;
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
    *(uint8_t*)0x7fff001fef97 = t329;
    *(uint8_t*)0x7fff001fef96 = t330;
    *(uint8_t*)0x7fff001fef95 = t331;
    *(uint8_t*)0x7fff001fef94 = t332;
    *(uint8_t*)0x7fff001fef93 = t333;
    *(uint8_t*)0x7fff001fef92 = t334;
    *(uint8_t*)0x7fff001fef91 = t335;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t336;
    *(uint8_t*)0x7fff001fef9e = t337;
    *(uint8_t*)0x7fff001fef9d = t338;
    *(uint8_t*)0x7fff001fef9c = t339;
    *(uint8_t*)0x7fff001fef9b = t340;
    *(uint8_t*)0x7fff001fef9a = t341;
    *(uint8_t*)0x7fff001fef99 = t342;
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
    *(uint8_t*)0x7fff001fefb7 = t343;
    *(uint8_t*)0x7fff001fefb6 = t344;
    *(uint8_t*)0x7fff001fefb5 = t345;
    *(uint8_t*)0x7fff001fefb4 = t346;
    *(uint8_t*)0x7fff001fefb3 = t347;
    *(uint8_t*)0x7fff001fefb2 = t348;
    *(uint8_t*)0x7fff001fefb1 = t349;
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

    // 0x1403a8e90: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410e3ca0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410e3cae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1410e3cc0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1410e3cd2: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x96;
    *(uint8_t*)0x7fff001fefee = 0x7b;
    *(uint8_t*)0x7fff001fefed = 0x59;
    *(uint8_t*)0x7fff001fefec = 0x81;
    *(uint8_t*)0x7fff001fefeb = 0x1;
    *(uint8_t*)0x7fff001fefea = 0x32;
    *(uint8_t*)0x7fff001fefe9 = 0xbe;
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1410e3ce7: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0x23;
    *(uint8_t*)0x7fff001feff6 = 0xf8;
    *(uint8_t*)0x7fff001feff5 = 0xe2;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0xae;
    *(uint8_t*)0x7fff001feff2 = 0x21;
    *(uint8_t*)0x7fff001feff1 = 0xc9;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140bd4299: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bd42a7: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x140bd42be: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t350;
    *(uint8_t*)0x7fff001fed76 = t351;
    *(uint8_t*)0x7fff001fed75 = t352;
    *(uint8_t*)0x7fff001fed74 = t353;
    *(uint8_t*)0x7fff001fed73 = t354;
    *(uint8_t*)0x7fff001fed72 = t355;
    *(uint8_t*)0x7fff001fed71 = t356;
    *(uint64_t*)0x7fff001fed70 = v2846;

    // 0x140bd42da: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t357;

    // 0x140bd42fe: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t358;
    *(uint8_t*)0x7fff001fee1e = t359;
    *(uint8_t*)0x7fff001fee1d = t360;
    *(uint8_t*)0x7fff001fee1c = t361;
    *(uint8_t*)0x7fff001fee1b = t362;
    *(uint8_t*)0x7fff001fee1a = t363;
    *(uint8_t*)0x7fff001fee19 = t364;
    *(uint64_t*)0x7fff001fee18 = v2882;

    // 0x140bd4316: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x4f2ae80d71d63fc8;

    // 0x140bd431d: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2938;

    // 0x140bd432d: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xbb901b16ea51bf30;

    // 0x140bd4334: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2968;

    // 0x140bd4344: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xbb901b16ea51bf2f;

    // 0x140bd434b: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2998;

    // 0x140bd435f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
    *(uint64_t*)0x7fff001fee20 = v3013;

    // 0x140bd4397: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t372;
    *(uint8_t*)0x7fff001feda6 = t373;
    *(uint8_t*)0x7fff001feda5 = t374;
    *(uint8_t*)0x7fff001feda4 = t375;
    *(uint8_t*)0x7fff001feda3 = t376;
    *(uint8_t*)0x7fff001feda2 = t377;
    *(uint8_t*)0x7fff001feda1 = t378;
    *(uint64_t*)0x7fff001feda0 = v3104;

    // 0x140bd43a1: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xaa;
    *(uint8_t*)0x7fff001fed56 = 0x1c;
    *(uint8_t*)0x7fff001fed55 = 0x31;
    *(uint8_t*)0x7fff001fed54 = 0xaf;
    *(uint8_t*)0x7fff001fed53 = 0x3d;
    *(uint8_t*)0x7fff001fed52 = 0x4f;
    *(uint8_t*)0x7fff001fed51 = 0x65;
    *(uint64_t*)0x7fff001fed50 = v3122;

    // 0x140bd43ac: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t379;
    *(uint8_t*)0x7fff001fed96 = t380;
    *(uint8_t*)0x7fff001fed95 = t381;
    *(uint8_t*)0x7fff001fed94 = t382;
    *(uint8_t*)0x7fff001fed93 = t383;
    *(uint8_t*)0x7fff001fed92 = t384;
    *(uint8_t*)0x7fff001fed91 = t385;
    *(uint64_t*)0x7fff001fed90 = v3135;

    // 0x140bd43b7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t386;
    *(uint8_t*)0x7fff001fed26 = t387;
    *(uint8_t*)0x7fff001fed25 = t388;
    *(uint8_t*)0x7fff001fed24 = t389;
    *(uint8_t*)0x7fff001fed23 = t390;
    *(uint8_t*)0x7fff001fed22 = t391;
    *(uint8_t*)0x7fff001fed21 = t392;
    *(uint64_t*)0x7fff001fed20 = v3148;

    // 0x140bd43c2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t393;
    *(uint8_t*)0x7fff001fedae = t394;
    *(uint8_t*)0x7fff001fedad = t395;
    *(uint8_t*)0x7fff001fedac = t396;
    *(uint8_t*)0x7fff001fedab = t397;
    *(uint8_t*)0x7fff001fedaa = t398;
    *(uint8_t*)0x7fff001feda9 = t399;
    *(uint64_t*)0x7fff001feda8 = v3161;

    // 0x140bd43d0: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t400;
    *(uint8_t*)0x7fff001fedf6 = t401;
    *(uint8_t*)0x7fff001fedf5 = t402;
    *(uint8_t*)0x7fff001fedf4 = t403;
    *(uint8_t*)0x7fff001fedf3 = t404;
    *(uint8_t*)0x7fff001fedf2 = t405;
    *(uint8_t*)0x7fff001fedf1 = t406;
    *(uint64_t*)0x7fff001fedf0 = v3174;

    // 0x140bd43db: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3187;

    // 0x140bd43e9: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3200;

    // 0x140bd43f7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t407;
    *(uint8_t*)0x7fff001fed16 = t408;
    *(uint8_t*)0x7fff001fed15 = t409;
    *(uint8_t*)0x7fff001fed14 = t410;
    *(uint8_t*)0x7fff001fed13 = t411;
    *(uint8_t*)0x7fff001fed12 = t412;
    *(uint8_t*)0x7fff001fed11 = t413;
    *(uint64_t*)0x7fff001fed10 = v3213;

    // 0x140bd4405: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t414;
    *(uint8_t*)0x7fff001fed0e = t415;
    *(uint8_t*)0x7fff001fed0d = t416;
    *(uint8_t*)0x7fff001fed0c = t417;
    *(uint8_t*)0x7fff001fed0b = t418;
    *(uint8_t*)0x7fff001fed0a = t419;
    *(uint8_t*)0x7fff001fed09 = t420;
    *(uint64_t*)0x7fff001fed08 = v3226;

    // 0x140bd4413: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xcb;
    *(uint8_t*)0x7fff001fed1e = 0x7b;
    *(uint8_t*)0x7fff001fed1d = 0x18;
    *(uint8_t*)0x7fff001fed1c = 0x10;
    *(uint8_t*)0x7fff001fed1b = 0x60;
    *(uint8_t*)0x7fff001fed1a = 0xaa;
    *(uint8_t*)0x7fff001fed19 = 0x2b;
    *(uint64_t*)0x7fff001fed18 = v3239;

    // 0x140bd4421: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3252;

    // 0x140bd4464: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t421;
    *(uint8_t*)0x7fff001fee16 = t422;
    *(uint8_t*)0x7fff001fee15 = t423;
    *(uint8_t*)0x7fff001fee14 = t424;
    *(uint8_t*)0x7fff001fee13 = t425;
    *(uint8_t*)0x7fff001fee12 = t426;
    *(uint8_t*)0x7fff001fee11 = t427;
    *(uint64_t*)0x7fff001fee10 = v3300;

    // 0x140bd4491: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3359;

    // 0x140bd4498: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3377;

    // 0x140bd44ac: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3400;

    // 0x140bd44bf: cmp r9, 0x68
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd44fd: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3269;

    // 0x140bd4512: cmp r15d, 0x268aa387
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd452a: mov qword ptr [r11 + r8], r14
    *(uint64_t*)0x7fff001fede0 = v3583;

    // 0x140bd4539: cmp r8, rax
    *(bytes<0>*)<sym> = v3605;

    // 0x140bd4576: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x8;
    *(uint8_t*)0x7fff001fedbe = 0x7c;
    *(uint8_t*)0x7fff001fedbd = 0xd;
    *(uint8_t*)0x7fff001fedbc = 0xca;
    *(uint8_t*)0x7fff001fedbb = 0x68;
    *(uint8_t*)0x7fff001fedba = 0xaa;
    *(uint8_t*)0x7fff001fedb9 = 0x38;
    *(uint64_t*)0x7fff001fedb8 = v3694;

    // 0x140bd4594: cmp r9, r8
    *(bytes<0>*)<sym> = 0x1a2679479;

    // 0x140bd4697: mov dword ptr [r9 + r8], ebx
    *(uint32_t*)0x7fff001fede0 = 0x3870;

    // 0x140bd4719: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0xf8;
    *(uint8_t*)0x7fff001fed2a = 0x21;
    *(uint8_t*)0x7fff001fed29 = 0xe5;
    *(uint64_t*)0x7fff001fed28 = v4200;

    // 0x140bd4720: cmp r15, r9
    *(bytes<0>*)<sym> = 0xfffffffff821ad83;

    // 0x140bd472d: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x3;
    *(uint8_t*)0x7fff001fed32 = 0xce;
    *(uint8_t*)0x7fff001fed31 = 0x79;
    *(uint64_t*)0x7fff001fed30 = v4228;

    // 0x140bd4742: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x8;
    *(uint8_t*)0x7fff001fed66 = 0x7c;
    *(uint8_t*)0x7fff001fed65 = 0xd;
    *(uint8_t*)0x7fff001fed64 = 0xca;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x38;
    *(uint64_t*)0x7fff001fed60 = v4097;

    // 0x140bd474c: cmp r11, r9
    *(bytes<0>*)<sym> = 0xfffffffa00003870;

    // 0x140bd4752: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4183;

    // 0x140bd4771: mov qword ptr [r11 + r8], r9
    *(uint64_t*)0x7fff001fede0 = v4305;

    // 0x140bd4786: cmp r9, r8
    *(bytes<0>*)<sym> = 0xfffffffa00003870;

    // 0x140bd47c1: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3066;

    // 0x140bd4810: mov qword ptr [r9 + r8], rsi
    *(uint64_t*)0x7fff001fede0 = v4431;

    // 0x140bd481e: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xf4de5c0f96eec675;

    // 0x140bd4821: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140bd4832: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xf4de5c0f96eec676;

    // 0x140bd483f: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4550;

    // 0x140bd484d: mov ebx, r9d
    *(bytes<0>*)<sym> = t428;

    // 0x140bd4850: and ebx, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x140bd4853: lea esi, [r9 + 0x30]
    *(bytes<0>*)<sym> = t430;

    // 0x140bd4857: and esi, r10d
    *(bytes<0>*)<sym> = t431;

    // 0x140bd4864: mov r9d, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x140bd4867: and r9d, r10d
    *(bytes<0>*)<sym> = t433;

    // 0x140bd486a: cmp esi, ebx
    *(bytes<0>*)<sym> = t434;

    // 0x140bd486c: adc r8d, 0
    *(bytes<0>*)<sym> = t435;

    // 0x140bd487a: and ebx, r10d
    *(bytes<0>*)<sym> = t436;

    // 0x140bd4884: cmp ebx, r9d
    *(bytes<0>*)<sym> = t437;

    // 0x140bd4887: adc r8d, 0
    *(bytes<0>*)<sym> = t438;

    // 0x140bd48b7: cmp r12, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = v4726;

    // 0x140bd4926: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t439;
    *(uint8_t*)0x7fff001fed6e = t440;
    *(uint8_t*)0x7fff001fed6d = t441;
    *(uint8_t*)0x7fff001fed6c = t442;
    *(uint8_t*)0x7fff001fed6b = t443;
    *(uint8_t*)0x7fff001fed6a = t444;
    *(uint8_t*)0x7fff001fed69 = t445;
    *(uint64_t*)0x7fff001fed68 = v3949;

    // 0x140bd493e: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t446;
    *(uint8_t*)0x7fff001fed4e = t447;
    *(uint8_t*)0x7fff001fed4d = t448;
    *(uint8_t*)0x7fff001fed4c = t449;
    *(uint8_t*)0x7fff001fed4b = t450;
    *(uint8_t*)0x7fff001fed4a = t451;
    *(uint8_t*)0x7fff001fed49 = t452;
    *(uint64_t*)0x7fff001fed48 = v4917;

    // 0x140bd495a: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x1e;
    *(uint8_t*)0x7fff001fedc6 = 0x73;
    *(uint8_t*)0x7fff001fedc5 = 0xcb;
    *(uint8_t*)0x7fff001fedc4 = 0x99;
    *(uint8_t*)0x7fff001fedc3 = 0xf8;
    *(uint8_t*)0x7fff001fedc2 = 0x21;
    *(uint8_t*)0x7fff001fedc1 = 0xe6;
    *(uint64_t*)0x7fff001fedc0 = v4837;

    // 0x140bd4961: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1f821e623;

    // 0x140bd4973: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x6c;
    *(uint8_t*)0x7fff001fee16 = 0xa7;
    *(uint8_t*)0x7fff001fee15 = 0x8f;
    *(uint8_t*)0x7fff001fee14 = 0xcd;
    *(uint8_t*)0x7fff001fee13 = 0x9f;
    *(uint8_t*)0x7fff001fee12 = 0x5d;
    *(uint8_t*)0x7fff001fee11 = 0xd4;
    *(uint64_t*)0x7fff001fee10 = v4992;

    // 0x140bd497b: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t453;
    *(uint8_t*)0x7fff001fed46 = t454;
    *(uint8_t*)0x7fff001fed45 = t455;
    *(uint8_t*)0x7fff001fed44 = t456;
    *(uint8_t*)0x7fff001fed43 = t457;
    *(uint8_t*)0x7fff001fed42 = t458;
    *(uint8_t*)0x7fff001fed41 = t459;
    *(uint64_t*)0x7fff001fed40 = v4458;

    // 0x140bd498c: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t460;
    *(uint8_t*)0x7fff001fee26 = t461;
    *(uint8_t*)0x7fff001fee25 = t462;
    *(uint8_t*)0x7fff001fee24 = t463;
    *(uint8_t*)0x7fff001fee23 = t464;
    *(uint8_t*)0x7fff001fee22 = t465;
    *(uint8_t*)0x7fff001fee21 = t466;
    *(uint64_t*)0x7fff001fee20 = v5035;

    // 0x140bd499a: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x23;
    *(uint8_t*)0x7fff001fed86 = 0xf8;
    *(uint8_t*)0x7fff001fed85 = 0xe2;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0xae;
    *(uint8_t*)0x7fff001fed82 = 0x21;
    *(uint8_t*)0x7fff001fed81 = 0xc9;
    *(uint64_t*)0x7fff001fed80 = v4548;

    // 0x140bd49b8: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t467;
    *(uint8_t*)0x7fff001fee1e = t468;
    *(uint8_t*)0x7fff001fee1d = t469;
    *(uint8_t*)0x7fff001fee1c = t470;
    *(uint8_t*)0x7fff001fee1b = t471;
    *(uint8_t*)0x7fff001fee1a = t472;
    *(uint8_t*)0x7fff001fee19 = t473;
    *(uint64_t*)0x7fff001fee18 = v5088;

    // 0x140bd49df: cmp rdx, 0x68
    *(bytes<0>*)<sym> = 0x1f821e623;

    // 0x140bd4a52: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x84;
    *(uint8_t*)0x7fff001fedce = 0x85;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x73;
    *(uint8_t*)0x7fff001fedcb = 0xed;
    *(uint8_t*)0x7fff001fedca = 0xcc;
    *(uint8_t*)0x7fff001fedc9 = 0xd3;
    *(uint64_t*)0x7fff001fedc8 = v5300;

    // 0x140bd4a87: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5361;

    // 0x140bd4aea: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd4af3: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd4b1a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x1;
    *(uint8_t*)0x7fff001feddd = 0x4d;
    *(uint8_t*)0x7fff001feddc = 0x24;
    *(uint8_t*)0x7fff001feddb = 0x66;
    *(uint8_t*)0x7fff001fedda = 0x3f;
    *(uint8_t*)0x7fff001fedd9 = 0xcc;
    *(uint64_t*)0x7fff001fedd8 = v5598;

    // 0x140bd4b51: cmp qword ptr [rbp - 0x28], r13
    *(bytes<0>*)<sym> = v5361;

    // 0x140bd4b6e: mov qword ptr [rax + r13], rcx
    *(uint64_t*)0x7fff001fede0 = v5703;

    // 0x140bd4b72: cmp r11, rsi
    *(bytes<0>*)<sym> = v5416;

    // 0x140bd4b81: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd4b96: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd4bb8: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd4bc6: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd4bd9: mov qword ptr [r9 + r10], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5875;

    // 0x140bd4c5a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfffffffa00003870;

    // 0x140bd4c72: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x1e;
    *(uint8_t*)0x7fff001fed9e = 0x73;
    *(uint8_t*)0x7fff001fed9d = 0xcb;
    *(uint8_t*)0x7fff001fed9c = 0x99;
    *(uint8_t*)0x7fff001fed9b = 0xf8;
    *(uint8_t*)0x7fff001fed9a = 0x21;
    *(uint8_t*)0x7fff001fed99 = 0xe6;
    *(uint64_t*)0x7fff001fed98 = v6051;

    // 0x140bd4ca1: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xe1;
    *(uint8_t*)0x7fff001fee0e = 0x9d;
    *(uint8_t*)0x7fff001fee0d = 0x4d;
    *(uint8_t*)0x7fff001fee0c = 0x24;
    *(uint8_t*)0x7fff001fee0b = 0x66;
    *(uint8_t*)0x7fff001fee0a = 0x3f;
    *(uint8_t*)0x7fff001fee09 = 0xcc;
    *(uint64_t*)0x7fff001fee08 = v5987;

    // 0x140bd4de7: cmp r11, rax
    *(bytes<0>*)<sym> = t474;

    // 0x140bd4df2: and eax, edx
    *(bytes<0>*)<sym> = t475;

    // 0x140bd4df7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t476;
    *(uint8_t*)0x7fff001fedd6 = t477;
    *(uint8_t*)0x7fff001fedd5 = t478;
    *(uint8_t*)0x7fff001fedd4 = t479;
    *(uint8_t*)0x7fff001fedd3 = t480;
    *(uint8_t*)0x7fff001fedd2 = t481;
    *(uint8_t*)0x7fff001fedd1 = t482;
    *(uint64_t*)0x7fff001fedd0 = v6505;

    // 0x140bd4eef: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6794;

    // 0x140bd4f18: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6841;

    // 0x140bd5072: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7254;

    // 0x140bd508a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7289;

    // 0x140bd5169: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7539;

    // 0x140bd51ab: mov qword ptr [rcx + r10], r8
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v6151;

    // 0x140bd51c8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x49041ee9485f6fb;

    // 0x140bd5245: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t483;
    *(uint8_t*)0x7fff001fedee = t484;
    *(uint8_t*)0x7fff001feded = t485;
    *(uint8_t*)0x7fff001fedec = t486;
    *(uint8_t*)0x7fff001fedeb = t487;
    *(uint8_t*)0x7fff001fedea = t488;
    *(uint8_t*)0x7fff001fede9 = t489;
    *(uint64_t*)0x7fff001fede8 = v7821;

    // 0x140bd527f: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7706;

    // 0x140bd528a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7910;

    // 0x140bd529e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7930;

    // 0x140bd52b3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t490;
    *(uint8_t*)0x7fff001fed96 = t491;
    *(uint8_t*)0x7fff001fed95 = t492;
    *(uint8_t*)0x7fff001fed94 = t493;
    *(uint8_t*)0x7fff001fed93 = t494;
    *(uint8_t*)0x7fff001fed92 = t495;
    *(uint8_t*)0x7fff001fed91 = t496;
    *(uint64_t*)0x7fff001fed90 = v7965;

    // 0x140bd53ac: mov eax, r9d
    *(bytes<0>*)<sym> = t497;

    // 0x140bd53b4: and eax, edx
    *(bytes<0>*)<sym> = t498;

    // 0x140bd53b6: lea ecx, [rsi + r9]
    *(bytes<0>*)<sym> = t499;

    // 0x140bd53ba: and ecx, edx
    *(bytes<0>*)<sym> = t500;

    // 0x140bd53c3: mov r8d, edi
    *(bytes<0>*)<sym> = t501;

    // 0x140bd53c6: and r8d, edx
    *(bytes<0>*)<sym> = t502;

    // 0x140bd53d2: cmp eax, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x140bd53d7: add r13d, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x140bd53da: add edi, r13d
    *(bytes<0>*)<sym> = t505;

    // 0x140bd53df: and eax, edx
    *(bytes<0>*)<sym> = t506;

    // 0x140bd53f3: add ecx, esi
    *(bytes<0>*)<sym> = t507;

    // 0x140bd53f7: cmp r8d, eax
    *(bytes<0>*)<sym> = t508;

    // 0x140bd5405: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t509;
    *(uint8_t*)0x7fff001fee46 = t510;
    *(uint8_t*)0x7fff001fee45 = t511;
    *(uint8_t*)0x7fff001fee44 = t512;
    *(uint8_t*)0x7fff001fee43 = t513;
    *(uint8_t*)0x7fff001fee42 = t514;
    *(uint8_t*)0x7fff001fee41 = t515;
    *(uint64_t*)0x7fff001fee40 = v8434;

    // 0x140bd540f: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t516;
    *(uint8_t*)0x7fff001fee4e = t517;
    *(uint8_t*)0x7fff001fee4d = t518;
    *(uint8_t*)0x7fff001fee4c = t519;
    *(uint8_t*)0x7fff001fee4b = t520;
    *(uint8_t*)0x7fff001fee4a = t521;
    *(uint8_t*)0x7fff001fee49 = t522;
    *(uint64_t*)0x7fff001fee48 = v8447;

    // 0x140bd5413: mov qword ptr [rax + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t523;
    *(uint8_t*)0x7fff001fee76 = t524;
    *(uint8_t*)0x7fff001fee75 = t525;
    *(uint8_t*)0x7fff001fee74 = t526;
    *(uint8_t*)0x7fff001fee73 = t527;
    *(uint8_t*)0x7fff001fee72 = t528;
    *(uint8_t*)0x7fff001fee71 = t529;
    *(uint64_t*)0x7fff001fee70 = v8098;

    // 0x140bd5417: mov qword ptr [rax + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = 0xe1;
    *(uint8_t*)0x7fff001fef36 = 0x9d;
    *(uint8_t*)0x7fff001fef35 = 0x4d;
    *(uint8_t*)0x7fff001fef34 = 0x24;
    *(uint8_t*)0x7fff001fef33 = 0x66;
    *(uint8_t*)0x7fff001fef32 = 0x3f;
    *(uint8_t*)0x7fff001fef31 = 0xcc;
    *(uint64_t*)0x7fff001fef30 = v8276;

    // 0x140bd5426: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = t530;

    // 0x140bd5430: and eax, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x140bd5432: or eax, edx
    *(bytes<0>*)<sym> = t532;

    // 0x140bd5434: add eax, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x140bd545c: movzx eax, bl
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x140bd546c: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t536;
    *(uint8_t*)0x7fff001fef3e = t537;
    *(uint8_t*)0x7fff001fef3d = t538;
    *(uint8_t*)0x7fff001fef3c = t539;
    *(uint8_t*)0x7fff001fef3b = t540;
    *(uint8_t*)0x7fff001fef3a = t541;
    *(uint8_t*)0x7fff001fef39 = t542;
    *(uint64_t*)0x7fff001fef38 = v8602;

    // 0x140bd54d6: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t543;
    *(uint8_t*)0x7fff001fef9e = t544;
    *(uint8_t*)0x7fff001fef9d = t545;
    *(uint8_t*)0x7fff001fef9c = t546;
    *(uint8_t*)0x7fff001fef9b = t547;
    *(uint8_t*)0x7fff001fef9a = t548;
    *(uint8_t*)0x7fff001fef99 = t549;
    *(uint64_t*)0x7fff001fef98 = v8697;

    // 0x140bd5514: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t550;
    *(uint8_t*)0x7fff001fefb6 = t551;
    *(uint8_t*)0x7fff001fefb5 = t552;
    *(uint8_t*)0x7fff001fefb4 = t553;
    *(uint8_t*)0x7fff001fefb3 = t554;
    *(uint8_t*)0x7fff001fefb2 = t555;
    *(uint8_t*)0x7fff001fefb1 = t556;
    *(uint64_t*)0x7fff001fefb0 = v8782;

    // 0x140bd558e: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x10;
    *(uint8_t*)0x7fff001fefde = 0x6b;
    *(uint8_t*)0x7fff001fefdd = 0xb5;
    *(uint8_t*)0x7fff001fefdc = 0x56;
    *(uint8_t*)0x7fff001fefdb = 0x2e;
    *(uint8_t*)0x7fff001fefda = 0x2a;
    *(uint8_t*)0x7fff001fefd9 = 0x25;
    *(uint64_t*)0x7fff001fefd8 = v8899;

    // 0x140bd55a5: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x29;
    *(uint8_t*)0x7fff001fefe6 = 0xcc;
    *(uint8_t*)0x7fff001fefe5 = 0xcb;
    *(uint8_t*)0x7fff001fefe4 = 0xe8;
    *(uint8_t*)0x7fff001fefe3 = 0xdf;
    *(uint8_t*)0x7fff001fefe2 = 0x50;
    *(uint8_t*)0x7fff001fefe1 = 0x77;
    *(uint64_t*)0x7fff001fefe0 = v8928;

    // 0x14041a3b3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xa3;
    *(uint64_t*)0x7fff001fee38 = 0x14041a3b8;

    // 0x14041a3c0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xa3;
    *(uint64_t*)0x7fff001feff8 = 0x14041a3c4;

    // 0xe19d4d24664010fc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = 0x70;
```

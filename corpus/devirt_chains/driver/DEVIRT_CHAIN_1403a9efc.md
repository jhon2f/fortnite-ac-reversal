# Devirtualized pseudocode — chain driver_1403a9efc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a9efc` |
| seed | `0x16efbf2439c3e37b` |
| insns_emulated | `4000` |
| expected_insns | `2343` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x86d48fb2092b4578` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2162 |
| raw mem_writes | 5514 |
| stmts after lifting | 4640 |
| constant-only writes before fold | 2809 |
| constant-only writes after fold  | 2809 |
| byte-stores coalesced | 250 |
| stmts killed by DCE | 1990 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.36 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9faa9fbfd3dd8983
   rdx = 0x0
   r12 = 0x938ff51f43aeebca
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x86d48fb2092b457a
```

## CSE common sub-expressions

```
    t1 = (v2843 - v2805)
    t2 = zext<?>(v2909)
    t3 = zext<?>(v2912)
    t4 = (v2920 >> 0x18)
    t5 = concat(0x0, ((v2949 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v2957)
    t7 = (v2966 << 0x18)
    t8 = (v2913 | v2968)
    t9 = (v2982 >> 0x30)
   t10 = concat(0x0, ((v3003 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v3020)
   t12 = zext<?>(v3028)
   t13 = (v3029 << 0x30)
   t14 = (v3044 & v2975)
   t15 = (v3046 | v3037)
   t16 = (v3231 - v3053)
   t17 = (v3629 - v4183)
   t18 = (v4198 + v4190)
   t19 = (v5951 ^ v5947)
   t20 = (v5953 * v5947)
   t21 = (v5964 >> 0x3c)
   t22 = (v5973 >> 0x20)
   t23 = (v5975 >> (zext<64>(extract<7:0>(v5966)) & 0x3f))
   t24 = (v5982 ^ v5960)
   t25 = (v6026 * v5947)
   t26 = (v6039 ^ v6037)
   t27 = (v6041 * v6037)
   t28 = (v6052 >> 0x3c)
   t29 = (v6061 >> 0x20)
   t30 = (v6063 >> (zext<64>(extract<7:0>(v6054)) & 0x3f))
   t31 = (v6070 ^ v6048)
   t32 = (v6077 * v6037)
   t33 = (v6084 ^ v6033)
   t34 = (v6097 ^ v6095)
   t35 = (v6099 * v6095)
   t36 = (v6110 >> 0x3c)
   t37 = (v6119 >> 0x20)
   t38 = (v6121 >> (zext<64>(extract<7:0>(v6112)) & 0x3f))
   t39 = (v6135 ^ v6088)
   t40 = (v6128 ^ v6106)
   t41 = (v6144 * v6095)
   t42 = (v6151 ^ v6033)
   t43 = (v6162 ^ v6155)
   t44 = (v6164 | v6137)
   t45 = (v6180 ^ v6178)
   t46 = (v6182 * v6178)
   t47 = (v6193 >> 0x3c)
   t48 = (v6202 >> 0x20)
   t49 = (v6204 >> (zext<64>(extract<7:0>(v6195)) & 0x3f))
   t50 = (v6211 ^ v6189)
   t51 = (v6218 * v6178)
   t52 = (v6225 ^ v6033)
   t53 = (v6236 ^ v6229)
   t54 = (v6238 | v6171)
   t55 = concat(0x0, ((v6299 == 1) ? 0x1 : 0x0))
   t56 = (v6307 ^ v6305)
   t57 = (v6309 * v6305)
   t58 = (v6320 >> 0x3c)
   t59 = (v6329 >> 0x20)
   t60 = (v6331 >> (zext<64>(extract<7:0>(v6322)) & 0x3f))
   t61 = (v6338 ^ v6316)
   t62 = (v6380 * v6305)
   t63 = (v6387 ^ v6033)
   t64 = (v6427 + v6419)
   t65 = (v6451 ^ v6449)
   t66 = (v6453 * v6449)
   t67 = (v6464 >> 0x3c)
   t68 = (v6473 >> 0x20)
   t69 = (v6475 >> (zext<64>(extract<7:0>(v6466)) & 0x3f))
   t70 = (v6491 ^ v6489)
   t71 = (v6493 * v6489)
   t72 = (v6504 >> 0x3c)
   t73 = (v6513 >> 0x20)
   t74 = (v6515 >> (zext<64>(extract<7:0>(v6506)) & 0x3f))
   t75 = (v6482 ^ v6460)
   t76 = (v6529 * v6449)
   t77 = (v6522 ^ v6500)
   t78 = (v6540 * v6489)
   t79 = (v6547 ^ v6536)
   t80 = (v6558 ^ v6551)
   t81 = (v6580 ^ v6567)
   t82 = (v6582 * v6567)
   t83 = (v6593 >> 0x3c)
   t84 = (v6602 >> 0x20)
   t85 = (v6604 >> (zext<64>(extract<7:0>(v6595)) & 0x3f))
   t86 = (v6611 ^ v6589)
   t87 = (v6618 * v6567)
   t88 = (v6625 ^ v6536)
   t89 = (v6636 ^ v6629)
   t90 = (v6647 ^ v6645)
   t91 = (v6649 * v6645)
   t92 = (v6660 >> 0x3c)
   t93 = (v6669 >> 0x20)
   t94 = (v6671 >> (zext<64>(extract<7:0>(v6662)) & 0x3f))
   t95 = (v6638 | v6560)
   t96 = (v6678 ^ v6656)
   t97 = (v6705 * v6645)
   t98 = (v6712 ^ v6536)
   t99 = (v6763 ^ v6716)
  t100 = concat(0x0, ((v6777 == 1) ? 0x1 : 0x0))
  t101 = (v6772 | v6692)
  t102 = concat(0x0, ((v6797 == 0) ? 0x1 : 0x0))
  t103 = (v7481 - v7488)
  t104 = (v7504 - v7488)
  t105 = (v7557 & v7553)
  t106 = (v7559 + v7559)
  t107 = (v7555 + v7553)
  t108 = (v7574 - v7566)
  t109 = (v7576 & v7586)
  t110 = (v7555 >> 0x24)
  t111 = zext<?>(v7604)
  t112 = zext<?>(v7614)
  t113 = (v7578 & v7586)
  t114 = concat(0x0, (((~(v7638) & ~(v7642)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v7663)
  t116 = zext<?>(v7672)
  t117 = zext<?>(v7683)
  t118 = zext<?>(v7725)
  t119 = zext<?>(v7730)
  t120 = zext<?>(v7739)
  t121 = zext<?>(v7748)
  t122 = (v7749 << 0x24)
  t123 = (v7757 | v7622)
  t124 = (v7771 - v7773)
  t125 = (v7791 - v7773)
  t126 = concat(0x0, ((v7882 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v7888)
  t128 = (v7919 | v7889)
  t129 = (v7861 * v7926)
  t130 = (v7935 + v7943)
  t131 = (v7975 - v7968)
  t132 = (v7985 + v7977)
  t133 = (v7987 * v7926)
  t134 = (v7997 + v8005)
  t135 = (v8075 - v8082)
  t136 = (v8084 + v8066)
  t137 = (v8135 & 0xffffffffffffff00)
  t138 = (v8137 - v8082)
  t139 = (v8144 + v8152)
  t140 = (v8310 & v8312)
  t141 = (v7673 << 0x24)
  t142 = (v8314 | v8321)
  t143 = (v8335 - v8328)
  t144 = (v8337 * v7926)
  t145 = (v8345 + v8328)
  t146 = (v8368 - v8102)
  t147 = (v8378 + v8370)
  t148 = (v8380 * v7926)
  t149 = (v8390 + v8398)
  t150 = (v8421 * v7926)
  t151 = (v8423 + v4310)
  t152 = (v8446 - v7764)
  t153 = (v8448 * v7926)
  t154 = (v8456 + v7764)
  t155 = (v8481 - v8479)
  t156 = (v8111 - v8479)
  t157 = (v8519 + v8511)
  t158 = (v8574 + v6391)
  t159 = (v8576 + v8616)
  t160 = (v9067 - v9029)
  t161 = zext<?>(v9133)
  t162 = zext<?>(v9136)
  t163 = (v9144 >> 0x18)
  t164 = concat(0x0, ((v9173 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v9181)
  t166 = (v9190 << 0x18)
  t167 = (v9137 | v9192)
  t168 = (v9206 >> 0x30)
  t169 = concat(0x0, ((v9227 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v9244)
  t171 = zext<?>(v9252)
  t172 = (v9253 << 0x30)
  t173 = (v9268 & v9199)
  t174 = (v9270 | v9261)
  t175 = (v9455 - v9277)
  t176 = (v9853 - v10407)
  t177 = (v10422 + v10414)
  t178 = (v12175 ^ v12171)
  t179 = (v12177 * v12171)
  t180 = (v12188 >> 0x3c)
  t181 = (v12197 >> 0x20)
  t182 = (v12199 >> (zext<64>(extract<7:0>(v12190)) & 0x3f))
  t183 = (v12206 ^ v12184)
  t184 = (v12250 * v12171)
  t185 = (v12263 ^ v12261)
  t186 = (v12265 * v12261)
  t187 = (v12276 >> 0x3c)
  t188 = (v12285 >> 0x20)
  t189 = (v12287 >> (zext<64>(extract<7:0>(v12278)) & 0x3f))
  t190 = (v12294 ^ v12272)
  t191 = (v12301 * v12261)
  t192 = (v12308 ^ v12257)
  t193 = (v12321 ^ v12319)
  t194 = (v12323 * v12319)
  t195 = (v12334 >> 0x3c)
  t196 = (v12343 >> 0x20)
  t197 = (v12345 >> (zext<64>(extract<7:0>(v12336)) & 0x3f))
  t198 = (v12359 ^ v12312)
  t199 = (v12352 ^ v12330)
  t200 = (v12368 * v12319)
  t201 = (v12375 ^ v12257)
  t202 = (v12386 ^ v12379)
  t203 = (v12388 | v12361)
  t204 = (v12404 ^ v12402)
  t205 = (v12406 * v12402)
  t206 = (v12417 >> 0x3c)
  t207 = (v12426 >> 0x20)
  t208 = (v12428 >> (zext<64>(extract<7:0>(v12419)) & 0x3f))
  t209 = (v12435 ^ v12413)
  t210 = (v12442 * v12402)
  t211 = (v12449 ^ v12257)
  t212 = (v12460 ^ v12453)
  t213 = (v12462 | v12395)
  t214 = concat(0x0, ((v12523 == 1) ? 0x1 : 0x0))
  t215 = (v12531 ^ v12529)
  t216 = (v12533 * v12529)
  t217 = (v12544 >> 0x3c)
  t218 = (v12553 >> 0x20)
  t219 = (v12555 >> (zext<64>(extract<7:0>(v12546)) & 0x3f))
  t220 = zext<?>(v12586)
  t221 = (v12562 ^ v12540)
  t222 = (v12605 * v12529)
  t223 = (v12612 ^ v12257)
  t224 = (v12642 - v12634)
  t225 = (v12652 + v12644)
  t226 = (v12654 * v12587)
  t227 = (v12662 + v12634)
  t228 = (v12961 - v12666)
  t229 = (v13113 - v12666)
  t230 = (v13120 - v12984)
  t231 = (v13136 + v13128)
  t232 = (v12984 + v13146)
  t233 = (v13150 + v12666)
  t234 = (v13160 - v13152)
  t235 = (v13562 - v12666)
  t236 = (v13569 - v12984)
  t237 = (v13585 - v13146)
  t238 = (v13601 + v13593)
  t239 = (v12666 + v9710)
  t240 = (v13611 + v12984)
  t241 = (v13619 + v13146)
  t242 = (v13643 + v13635)
  t243 = -(v13713)
  t244 = (v13729 - v13713)
  t245 = (v13713 + v13725)
  t246 = (v13731 - v13725)
  t247 = (v13987 - v13989)
  t248 = (v14007 - v13989)
  t249 = (v13989 + v13999)
  t250 = (v14009 - v13999)
  t251 = (v14005 - v14060)
  t252 = (v14075 + v14067)
  t253 = (v14190 - v14183)
  t254 = (v14200 + v14192)
  t255 = -(v14297)
  t256 = (v14350 & 0xffffffffffffff00)
  t257 = (v14352 - v14297)
  t258 = (v14359 + v14367)
  t259 = (v14369 - v14377)
  t260 = (v14393 + v14297)
  t261 = (v14583 - v14317)
  t262 = (v14593 + v14585)
  t263 = (v14661 - v13980)
  t264 = -(v14694)
  t265 = (v14326 - v14694)
  t266 = (v14694 + v14706)
  t267 = (v14710 - v14706)
  t268 = (v14734 + v14726)
  t269 = (v14789 + v12616)
  t270 = (v14791 + v14831)
  t271 = (v14839 * v14847)
  t272 = (v14831 - v14849)
  t273 = (v14863 + v14861)
  t274 = (v14891 + v14849)
  t275 = (v14907 + v14899)
  t276 = (v14909 + v14917)
  t277 = (v14966 | v14442)
  t278 = (v14985 * v14968)
  t279 = (v14975 - v14993)
  t280 = (v15005 + v14997)
  t281 = (v14997 - v15015)
  t282 = (v15027 + v15019)
  t283 = (v15049 + v15041)
  t284 = (v15071 + v14993)
  t285 = (v15079 + v15015)
  t286 = (v15111 + v15103)
  t287 = (v15113 + v13668)
  t288 = (v15295 * v15293)
  t289 = (v15301 >> 0x20)
  t290 = (v15310 >> 0x3c)
  t291 = (v15303 >> (zext<64>(extract<7:0>(v15312)) & 0x3f))
  t292 = (v15319 ^ v15297)
  t293 = (v15328 * v15293)
  t294 = (v15335 ^ v15289)
  t295 = (v15291 << 0x30)
  t296 = (v15346 | v15185)
  t297 = (v15360 * v15339)
  t298 = -(v15362)
  t299 = (v15378 * v15339)
  t300 = (v15384 ^ v15289)
  t301 = (v15386 ^ v15380)
  t302 = (v15400 * v15339)
  t303 = (v15406 - v15402)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<31:0>((0x8 + v2805))
  t389 = (v2909 & 0xffffff)
  t390 = extract<63:56>(v2805)
  t391 = extract<55:48>(v2805)
  t392 = extract<47:40>(v2805)
  t393 = extract<39:32>(v2805)
  t394 = extract<31:24>(v2805)
  t395 = extract<23:16>(v2805)
  t396 = extract<15:8>(v2805)
  t397 = (v2912 - 0x8)
  t398 = (extract<31:0>(v2933) + extract<31:0>(v2955))
  t399 = (v2957 & 0xffffff)
  t400 = (extract<31:0>(v3018) & extract<31:0>(v2955))
  t401 = (v3020 + extract<31:0>(v2984))
  t402 = extract<63:56>(v3499)
  t403 = extract<55:48>(v3499)
  t404 = extract<47:40>(v3499)
  t405 = extract<39:32>(v3499)
  t406 = extract<31:24>(v3499)
  t407 = extract<23:16>(v3499)
  t408 = extract<15:8>(v3499)
  t409 = extract<63:56>(v3512)
  t410 = extract<55:48>(v3512)
  t411 = extract<47:40>(v3512)
  t412 = extract<39:32>(v3512)
  t413 = extract<31:24>(v3512)
  t414 = extract<23:16>(v3512)
  t415 = extract<15:8>(v3512)
  t416 = extract<63:56>(v3538)
  t417 = extract<55:48>(v3538)
  t418 = extract<47:40>(v3538)
  t419 = extract<39:32>(v3538)
  t420 = extract<31:24>(v3538)
  t421 = extract<23:16>(v3538)
  t422 = extract<15:8>(v3538)
  t423 = extract<63:56>(v3564)
  t424 = extract<55:48>(v3564)
  t425 = extract<47:40>(v3564)
  t426 = extract<39:32>(v3564)
  t427 = extract<31:24>(v3564)
  t428 = extract<23:16>(v3564)
  t429 = extract<15:8>(v3564)
  t430 = extract<63:56>(v3590)
  t431 = extract<55:48>(v3590)
  t432 = extract<47:40>(v3590)
  t433 = extract<39:32>(v3590)
  t434 = extract<31:24>(v3590)
  t435 = extract<23:16>(v3590)
  t436 = extract<15:8>(v3590)
  t437 = extract<63:56>(v3603)
  t438 = extract<55:48>(v3603)
  t439 = extract<47:40>(v3603)
  t440 = extract<39:32>(v3603)
  t441 = extract<31:24>(v3603)
  t442 = extract<23:16>(v3603)
  t443 = extract<15:8>(v3603)
  t444 = extract<63:56>(v3616)
  t445 = extract<55:48>(v3616)
  t446 = extract<47:40>(v3616)
  t447 = extract<39:32>(v3616)
  t448 = extract<31:24>(v3616)
  t449 = extract<23:16>(v3616)
  t450 = extract<15:8>(v3616)
  t451 = extract<63:56>(v3631)
  t452 = extract<55:48>(v3631)
  t453 = extract<47:40>(v3631)
  t454 = extract<39:32>(v3631)
  t455 = extract<31:24>(v3631)
  t456 = extract<23:16>(v3631)
  t457 = extract<15:8>(v3631)
  t458 = extract<63:56>(v3644)
  t459 = extract<55:48>(v3644)
  t460 = extract<47:40>(v3644)
  t461 = extract<39:32>(v3644)
  t462 = extract<31:24>(v3644)
  t463 = extract<23:16>(v3644)
  t464 = extract<15:8>(v3644)
  t465 = extract<63:56>(v3946)
  t466 = extract<55:48>(v3946)
  t467 = extract<47:40>(v3946)
  t468 = extract<39:32>(v3946)
  t469 = extract<31:24>(v3946)
  t470 = extract<23:16>(v3946)
  t471 = extract<15:8>(v3946)
  t472 = extract<63:56>(v4200)
  t473 = extract<55:48>(v4200)
  t474 = extract<47:40>(v4200)
  t475 = extract<39:32>(v4200)
  t476 = extract<31:24>(v4200)
  t477 = extract<23:16>(v4200)
  t478 = extract<15:8>(v4200)
  t479 = extract<63:56>(v5924)
  t480 = extract<55:48>(v5924)
  t481 = extract<47:40>(v5924)
  t482 = extract<39:32>(v5924)
  t483 = extract<31:24>(v5924)
  t484 = extract<23:16>(v5924)
  t485 = extract<15:8>(v5924)
  t486 = extract<63:56>(v6391)
  t487 = extract<55:48>(v6391)
  t488 = extract<47:40>(v6391)
  t489 = extract<39:32>(v6391)
  t490 = extract<31:24>(v6391)
  t491 = extract<23:16>(v6391)
  t492 = extract<15:8>(v6391)
  t493 = extract<63:56>(v5941)
  t494 = extract<55:48>(v5941)
  t495 = extract<47:40>(v5941)
  t496 = extract<39:32>(v5941)
  t497 = extract<31:24>(v5941)
  t498 = extract<23:16>(v5941)
  t499 = extract<15:8>(v5941)
  t500 = extract<63:56>(v6685)
  t501 = extract<55:48>(v6685)
  t502 = extract<47:40>(v6685)
  t503 = extract<39:32>(v6685)
  t504 = extract<31:24>(v6685)
  t505 = extract<23:16>(v6685)
  t506 = extract<15:8>(v6685)
  t507 = (extract<31:0>(v7602) << 0xb)
  t508 = (v7604 & extract<31:0>(v7595))
  t509 = (v7622 - v7588)
  t510 = (v7604 + extract<31:0>(v7595))
  t511 = (v7663 - v7614)
  t512 = (v7672 & 0x4c40804)
  t513 = (v7588 - v7553)
  t514 = extract<63:56>(v7551)
  t515 = extract<55:48>(v7551)
  t516 = extract<47:40>(v7551)
  t517 = extract<39:32>(v7551)
  t518 = extract<31:24>(v7551)
  t519 = extract<23:16>(v7551)
  t520 = extract<15:8>(v7551)
  t521 = extract<31:0>((v7644 + (v7684 * 0x2)))
  t522 = (v7672 + zext<?>(v7693))
  t523 = (v7730 - v7725)
  t524 = (v7739 + 0x4c40804)
  t525 = extract<63:56>(v7821)
  t526 = extract<55:48>(v7821)
  t527 = extract<47:40>(v7821)
  t528 = extract<39:32>(v7821)
  t529 = extract<31:24>(v7821)
  t530 = extract<23:16>(v7821)
  t531 = extract<15:8>(v7821)
  t532 = (extract<31:0>(v7886) & extract<31:0>(v7884))
  t533 = extract<63:56>(v7947)
  t534 = extract<55:48>(v7947)
  t535 = extract<47:40>(v7947)
  t536 = extract<39:32>(v7947)
  t537 = extract<31:24>(v7947)
  t538 = extract<23:16>(v7947)
  t539 = extract<15:8>(v7947)
  t540 = extract<63:56>(v8009)
  t541 = extract<55:48>(v8009)
  t542 = extract<47:40>(v8009)
  t543 = extract<39:32>(v8009)
  t544 = extract<31:24>(v8009)
  t545 = extract<23:16>(v8009)
  t546 = extract<15:8>(v8009)
  t547 = extract<63:56>(v8186)
  t548 = extract<55:48>(v8186)
  t549 = extract<47:40>(v8186)
  t550 = extract<39:32>(v8186)
  t551 = extract<31:24>(v8186)
  t552 = extract<23:16>(v8186)
  t553 = extract<15:8>(v8186)
  t554 = extract<63:56>(v8349)
  t555 = extract<55:48>(v8349)
  t556 = extract<47:40>(v8349)
  t557 = extract<39:32>(v8349)
  t558 = extract<31:24>(v8349)
  t559 = extract<23:16>(v8349)
  t560 = extract<15:8>(v8349)
  t561 = extract<63:56>(v8402)
  t562 = extract<55:48>(v8402)
  t563 = extract<47:40>(v8402)
  t564 = extract<39:32>(v8402)
  t565 = extract<31:24>(v8402)
  t566 = extract<23:16>(v8402)
  t567 = extract<15:8>(v8402)
  t568 = extract<63:56>(v8427)
  t569 = extract<55:48>(v8427)
  t570 = extract<47:40>(v8427)
  t571 = extract<39:32>(v8427)
  t572 = extract<31:24>(v8427)
  t573 = extract<23:16>(v8427)
  t574 = extract<15:8>(v8427)
  t575 = extract<63:56>(v8460)
  t576 = extract<55:48>(v8460)
  t577 = extract<47:40>(v8460)
  t578 = extract<39:32>(v8460)
  t579 = extract<31:24>(v8460)
  t580 = extract<23:16>(v8460)
  t581 = extract<15:8>(v8460)
  t582 = extract<63:56>(v8533)
  t583 = extract<55:48>(v8533)
  t584 = extract<47:40>(v8533)
  t585 = extract<39:32>(v8533)
  t586 = extract<31:24>(v8533)
  t587 = extract<23:16>(v8533)
  t588 = extract<15:8>(v8533)
  t589 = extract<63:56>(v9079)
  t590 = extract<55:48>(v9079)
  t591 = extract<47:40>(v9079)
  t592 = extract<39:32>(v9079)
  t593 = extract<31:24>(v9079)
  t594 = extract<23:16>(v9079)
  t595 = extract<15:8>(v9079)
  t596 = extract<31:0>((0x8 + v9029))
  t597 = (v9133 & 0xffffff)
  t598 = extract<63:56>(v9029)
  t599 = extract<55:48>(v9029)
  t600 = extract<47:40>(v9029)
  t601 = extract<39:32>(v9029)
  t602 = extract<31:24>(v9029)
  t603 = extract<23:16>(v9029)
  t604 = extract<15:8>(v9029)
  t605 = (v9136 - 0x8)
  t606 = (extract<31:0>(v9157) + extract<31:0>(v9179))
  t607 = (v9181 & 0xffffff)
  t608 = (extract<31:0>(v9242) & extract<31:0>(v9179))
  t609 = (v9244 + extract<31:0>(v9208))
  t610 = extract<63:56>(v9723)
  t611 = extract<55:48>(v9723)
  t612 = extract<47:40>(v9723)
  t613 = extract<39:32>(v9723)
  t614 = extract<31:24>(v9723)
  t615 = extract<23:16>(v9723)
  t616 = extract<15:8>(v9723)
  t617 = extract<63:56>(v9736)
  t618 = extract<55:48>(v9736)
  t619 = extract<47:40>(v9736)
  t620 = extract<39:32>(v9736)
  t621 = extract<31:24>(v9736)
  t622 = extract<23:16>(v9736)
  t623 = extract<15:8>(v9736)
  t624 = extract<63:56>(v9749)
  t625 = extract<55:48>(v9749)
  t626 = extract<47:40>(v9749)
  t627 = extract<39:32>(v9749)
  t628 = extract<31:24>(v9749)
  t629 = extract<23:16>(v9749)
  t630 = extract<15:8>(v9749)
  t631 = extract<63:56>(v9762)
  t632 = extract<55:48>(v9762)
  t633 = extract<47:40>(v9762)
  t634 = extract<39:32>(v9762)
  t635 = extract<31:24>(v9762)
  t636 = extract<23:16>(v9762)
  t637 = extract<15:8>(v9762)
  t638 = extract<63:56>(v9788)
  t639 = extract<55:48>(v9788)
  t640 = extract<47:40>(v9788)
  t641 = extract<39:32>(v9788)
  t642 = extract<31:24>(v9788)
  t643 = extract<23:16>(v9788)
  t644 = extract<15:8>(v9788)
  t645 = extract<63:56>(v9814)
  t646 = extract<55:48>(v9814)
  t647 = extract<47:40>(v9814)
  t648 = extract<39:32>(v9814)
  t649 = extract<31:24>(v9814)
  t650 = extract<23:16>(v9814)
  t651 = extract<15:8>(v9814)
  t652 = extract<63:56>(v9827)
  t653 = extract<55:48>(v9827)
  t654 = extract<47:40>(v9827)
  t655 = extract<39:32>(v9827)
  t656 = extract<31:24>(v9827)
  t657 = extract<23:16>(v9827)
  t658 = extract<15:8>(v9827)
  t659 = extract<63:56>(v9840)
  t660 = extract<55:48>(v9840)
  t661 = extract<47:40>(v9840)
  t662 = extract<39:32>(v9840)
  t663 = extract<31:24>(v9840)
  t664 = extract<23:16>(v9840)
  t665 = extract<15:8>(v9840)
  t666 = extract<63:56>(v9855)
  t667 = extract<55:48>(v9855)
  t668 = extract<47:40>(v9855)
  t669 = extract<39:32>(v9855)
  t670 = extract<31:24>(v9855)
  t671 = extract<23:16>(v9855)
  t672 = extract<15:8>(v9855)
  t673 = extract<63:56>(v9868)
  t674 = extract<55:48>(v9868)
  t675 = extract<47:40>(v9868)
  t676 = extract<39:32>(v9868)
  t677 = extract<31:24>(v9868)
  t678 = extract<23:16>(v9868)
  t679 = extract<15:8>(v9868)
  t680 = extract<7:0>(v9853)
  t681 = extract<63:56>(v10170)
  t682 = extract<55:48>(v10170)
  t683 = extract<47:40>(v10170)
  t684 = extract<39:32>(v10170)
  t685 = extract<31:24>(v10170)
  t686 = extract<23:16>(v10170)
  t687 = extract<15:8>(v10170)
  t688 = extract<63:56>(v10424)
  t689 = extract<55:48>(v10424)
  t690 = extract<47:40>(v10424)
  t691 = extract<39:32>(v10424)
  t692 = extract<31:24>(v10424)
  t693 = extract<23:16>(v10424)
  t694 = extract<15:8>(v10424)
  t695 = (extract<31:0>(v12527) & 0x1)
  t696 = extract<63:56>(v12587)
  t697 = extract<55:48>(v12587)
  t698 = extract<47:40>(v12587)
  t699 = extract<39:32>(v12587)
  t700 = extract<31:24>(v12586)
  t701 = extract<23:16>(v12586)
  t702 = extract<15:8>(v12586)
  t703 = extract<63:56>(v12616)
  t704 = extract<55:48>(v12616)
  t705 = extract<47:40>(v12616)
  t706 = extract<39:32>(v12616)
  t707 = extract<31:24>(v12616)
  t708 = extract<23:16>(v12616)
  t709 = extract<15:8>(v12616)
  t710 = extract<63:56>(v13668)
  t711 = extract<55:48>(v13668)
  t712 = extract<47:40>(v13668)
  t713 = extract<39:32>(v13668)
  t714 = extract<31:24>(v13668)
  t715 = extract<23:16>(v13668)
  t716 = extract<15:8>(v13668)
  t717 = extract<63:56>(v13921)
  t718 = extract<55:48>(v13921)
  t719 = extract<47:40>(v13921)
  t720 = extract<39:32>(v13921)
  t721 = extract<31:24>(v13921)
  t722 = extract<23:16>(v13921)
  t723 = extract<15:8>(v13921)
  t724 = extract<63:56>(v13776)
  t725 = extract<55:48>(v13776)
  t726 = extract<47:40>(v13776)
  t727 = extract<39:32>(v13776)
  t728 = extract<31:24>(v13776)
  t729 = extract<23:16>(v13776)
  t730 = extract<15:8>(v13776)
  t731 = extract<63:56>(v14037)
  t732 = extract<55:48>(v14037)
  t733 = extract<47:40>(v14037)
  t734 = extract<39:32>(v14037)
  t735 = extract<31:24>(v14037)
  t736 = extract<23:16>(v14037)
  t737 = extract<15:8>(v14037)
  t738 = extract<63:56>(v14401)
  t739 = extract<55:48>(v14401)
  t740 = extract<47:40>(v14401)
  t741 = extract<39:32>(v14401)
  t742 = extract<31:24>(v14401)
  t743 = extract<23:16>(v14401)
  t744 = extract<15:8>(v14401)
  t745 = extract<63:56>(v14748)
  t746 = extract<55:48>(v14748)
  t747 = extract<47:40>(v14748)
  t748 = extract<39:32>(v14748)
  t749 = extract<31:24>(v14748)
  t750 = extract<23:16>(v14748)
  t751 = extract<15:8>(v14748)
  t752 = extract<63:56>(v14921)
  t753 = extract<55:48>(v14921)
  t754 = extract<47:40>(v14921)
  t755 = extract<39:32>(v14921)
  t756 = extract<31:24>(v14921)
  t757 = extract<23:16>(v14921)
  t758 = extract<15:8>(v14921)
  t759 = extract<63:56>(v15167)
  t760 = extract<55:48>(v15167)
  t761 = extract<47:40>(v15167)
  t762 = extract<39:32>(v15167)
  t763 = extract<31:24>(v15167)
  t764 = extract<23:16>(v15167)
  t765 = extract<15:8>(v15167)
  t766 = (v3667 + extract<7:0>(v15353))
  t767 = ((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t768 = (((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t769 = ((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t770 = (((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t771 = ((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t772 = (((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t773 = ((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t774 = (((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t775 = ((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t776 = (((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t777 = ((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t778 = (((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t779 = ((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t780 = (((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t781 = ((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t782 = (((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t783 = ((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t784 = (((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t785 = ((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t786 = (((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t787 = ((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t788 = (((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t789 = ((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t790 = (((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t791 = ((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t792 = (((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t793 = ((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t794 = (((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t795 = ((((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t796 = (((((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t797 = ((((((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t798 = (((((((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t799 = ((((((((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t800 = (((((((((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t801 = ((((((((((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t802 = (((((((((((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t803 = ((((((((((((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t804 = (((((((((((((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t805 = ((((((((((((((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
  t806 = (((((((((((((((((((((((((((((((((((((((((v3667 + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353)) + extract<7:0>(v15353))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142271697: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14153b5f2: mov rbp, rsp
    rbp = v2783;

    // 0x14153b5fc: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14153b601: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14153b610: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x14153b631: mov rdi, rax
    rdi = v2841;

    // 0x14153b634: mov r13, rax
    r13 = v2841;

    // 0x14153b637: sub rdi, rdx
    rdi = t1;

    // 0x14153b642: mov rax, rcx
    rax = v2839;

    // 0x14153b64b: mov rbx, rsi
    rbx = v2820;

    // 0x14153b65d: lea ecx, [rdx + 8]
    rcx = t2;

    // 0x14153b660: and ecx, 0xffffff
    rcx = t3;

    // 0x14153b666: mov rsi, rdx
    rsi = v2805;

    // 0x14153b66d: shr rsi, 0x18
    rsi = t4;

    // 0x14153b676: setb dil
    rdi = t5;

    // 0x14153b67a: add esi, edi
    rsi = t6;

    // 0x14153b67c: mov r8, rsi
    r8 = v2958;

    // 0x14153b67f: shl r8, 0x18
    r8 = t7;

    // 0x14153b683: or rcx, r8
    rcx = t8;

    // 0x14153b686: mov r8, rdx
    r8 = v2805;

    // 0x14153b689: shr r8, 0x30
    r8 = t9;

    // 0x14153b696: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x14153b6a5: sete r9b
    r9 = t10;

    // 0x14153b6a9: and r9d, edi
    r9 = t11;

    // 0x14153b6ac: add r9d, r8d
    r9 = t12;

    // 0x14153b6af: shl r9, 0x30
    r9 = t13;

    // 0x14153b6bd: and r8, rcx
    r8 = t14;

    // 0x14153b6c0: or r8, r9
    r8 = t15;

    // 0x14153b6ca: mov rcx, r10
    rcx = v2807;

    // 0x14153b6de: mov rdx, rbx
    rdx = v2885;

    // 0x14153b6fc: mov r11, rcx
    r11 = v3113;

    // 0x14153b6ff: mov r14, rcx
    r14 = v3113;

    // 0x14153b709: mov rcx, r11
    rcx = v3128;

    // 0x14153b710: mov rbx, r11
    rbx = v3128;

    // 0x14153b738: mov r9, r14
    r9 = v3119;

    // 0x14153b73b: mov r15, r14
    r15 = v3119;

    // 0x14153b745: mov rcx, r9
    rcx = v3191;

    // 0x14153b74c: mov r11, r9
    r11 = v3191;

    // 0x14153b75d: mov rsi, r13
    rsi = v2845;

    // 0x14153b760: sub rsi, r8
    rsi = t16;

    // 0x14153b77b: mov rdx, r11
    rdx = v3227;

    // 0x14153b7aa: mov r14, r15
    r14 = v3182;

    // 0x14153b7ad: mov rax, r15
    rax = v3182;

    // 0x14153b7be: mov rcx, r14
    rcx = v3334;

    // 0x14153b7c5: mov r15, r14
    r15 = v3334;

    // 0x14153b80a: mov rbx, r12
    rbx = v2673;

    // 0x14153b80d: mov r12, rax
    r12 = v3314;

    // 0x14153b817: mov rcx, r12
    rcx = v3444;

    // 0x14153b81e: mov r15, r12
    r15 = v3444;

    // 0x14153b828: mov rcx, rbx
    rcx = v3433;

    // 0x14153b832: mov rbx, qword ptr [rbx]
    rbx = v2710;

    // 0x14153b83c: mov rbx, qword ptr [rcx + 8]
    rbx = v2048;

    // 0x14153b847: mov rbx, qword ptr [rcx + 0x30]
    rbx = v2050;

    // 0x14153b85d: mov rbx, qword ptr [rcx + 0x88]
    rbx = v2058;

    // 0x14153b86b: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x14153b876: mov rbx, qword ptr [rcx + 0xe8]
    rbx = v2051;

    // 0x14153b884: mov rax, qword ptr [rcx + 0xf0]
    rax = v2406;

    // 0x14153b892: mov rbx, qword ptr [rcx + 0xf8]
    rbx = v2053;

    // 0x14153b8a0: mov rbx, qword ptr [rcx + 0x100]
    rbx = v2055;

    // 0x14153b8ae: mov rbx, qword ptr [rcx + 0x120]
    rbx = v2057;

    // 0x14153b8bc: mov rbx, qword ptr [rcx + 0x150]
    rbx = v2403;

    // 0x14153b8c3: mov r13, qword ptr [rcx + 0x158]
    r13 = v2059;

    // 0x14153b8d1: mov r13, qword ptr [rcx + 0x170]
    r13 = v2049;

    // 0x14153b8df: mov rax, qword ptr [rbp - 0x48]
    rax = v2805;

    // 0x14153b8e3: mov rcx, qword ptr [rbp - 8]
    rcx = v2855;

    // 0x14153b93d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2885;

    // 0x14153b960: mov r12, rdx
    r12 = v3805;

    // 0x14153b979: mov r11, rdx
    r11 = v3833;

    // 0x14153b98a: mov r9, r8
    r9 = v3848;

    // 0x14153b997: mov rax, r9
    rax = v3854;

    // 0x14153b99a: sub rax, rdi
    rax = v3862;

    // 0x14153b99d: lea rdx, [rdi + rsi]
    rdx = v3852;

    // 0x14153b9a1: or r11, rcx
    r11 = v3835;

    // 0x14153b9a4: imul rax, r11
    rax = v3864;

    // 0x14153b9b8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3064;

    // 0x14153b9d0: mov rax, r9
    rax = v3854;

    // 0x14153b9d3: sub rax, rdx
    rax = v3922;

    // 0x14153b9d6: add rdx, rsi
    rdx = v3852;

    // 0x14153b9d9: mov rdi, rsi
    rdi = v3852;

    // 0x14153b9dc: imul rax, r11
    rax = v3924;

    // 0x14153b9e0: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3538;

    // 0x14153ba4a: mov rsi, rdi
    rsi = v3940;

    // 0x14153ba4d: mov rdi, r8
    rdi = v3848;

    // 0x14153ba57: mov r8, rcx
    r8 = v3898;

    // 0x14153ba5e: add rax, rsi
    rax = v4058;

    // 0x14153ba61: mov rcx, rsi
    rcx = v4058;

    // 0x14153ba70: mov rdx, rax
    rdx = v4106;

    // 0x14153ba84: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2807;

    // 0x14153ba8b: mov r13, rsi
    r13 = v4132;

    // 0x14153ba94: sub rax, rdx
    rax = v4144;

    // 0x14153bab5: sub rbx, rax
    rbx = t17;

    // 0x14153bac2: add rdx, rbx
    rdx = t18;

    // 0x14153baed: add r8, rcx
    r8 = v4082;

    // 0x14153bb04: sub rdx, r8
    rdx = v4271;

    // 0x14153bb4c: mov rax, qword ptr [rbp - 0x50]
    rax = v3551;

    // 0x14153bb94: mov r12, qword ptr [rbp - 0x18]
    r12 = v3978;

    // 0x14153bb9c: mov rsi, r9
    rsi = v3854;

    // 0x14153bb9f: sub rsi, r12
    rsi = v4436;

    // 0x14153bba2: mov rdx, rcx
    rdx = v4366;

    // 0x14153bba5: add r12, rcx
    r12 = v4366;

    // 0x14153bbb0: mov rcx, r9
    rcx = v3854;

    // 0x14153bbb3: sub rcx, r15
    rcx = v4471;

    // 0x14153bbb6: add r15, rdx
    r15 = v4446;

    // 0x14153bbc4: mov r12, r9
    r12 = v3854;

    // 0x14153bbc7: sub r12, rbx
    r12 = v4504;

    // 0x14153bbca: add rbx, rdx
    rbx = v4446;

    // 0x14153bbd8: add rdx, rax
    rdx = v4446;

    // 0x14153bbe2: sub r9, rax
    r9 = v3854;

    // 0x14153bbe5: imul rsi, r11
    rsi = v4438;

    // 0x14153bbed: imul rcx, r11
    rcx = v4473;

    // 0x14153bbf8: imul r12, r11
    r12 = v4506;

    // 0x14153bc03: imul r9, r11
    r9 = v4556;

    // 0x14153bc30: add rdx, qword ptr [rbp - 0x20]
    rdx = v4058;

    // 0x14153bc41: mov r9, r10
    r9 = v3765;

    // 0x14153bc52: add r8, rcx
    r8 = v4682;

    // 0x14153bc5e: add rcx, rdx
    rcx = v4682;

    // 0x14153bc68: sub rax, rdx
    rax = v4674;

    // 0x14153bc78: mov rdx, rcx
    rdx = v4753;

    // 0x14153bc80: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3577;

    // 0x14153bc87: mov r13, r10
    r13 = v4765;

    // 0x14153bc94: mov r15, qword ptr [rbp - 8]
    r15 = v3775;

    // 0x14153bc98: mov rax, qword ptr [rbp - 0x30]
    rax = v4162;

    // 0x14153bca4: mov rax, qword ptr [rbp - 0xb8]
    rax = v4200;

    // 0x14153bcaf: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4310;

    // 0x14153bcb6: add rax, r8
    rax = v4815;

    // 0x14153bcc0: mov rax, qword ptr [rbp - 0x10]
    rax = v4289;

    // 0x14153bcd0: add rdi, r8
    rdi = v4815;

    // 0x14153bcf3: mov rax, qword ptr [rbp - 0x50]
    rax = v3551;

    // 0x14153bd05: mov r12, r14
    r12 = v4932;

    // 0x14153bd17: add r12, rax
    r12 = v4945;

    // 0x14153bd21: mov r11, rsi
    r11 = v4968;

    // 0x14153bd28: add r11, r12
    r11 = v4960;

    // 0x14153bd67: mov rcx, rdi
    rcx = v4998;

    // 0x14153bdca: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3577;

    // 0x14153bdd1: mov rdx, r13
    rdx = v5234;

    // 0x14153bdf6: mov rax, rdi
    rax = v4998;

    // 0x14153be5b: mov rdx, rcx
    rdx = v5470;

    // 0x14153be62: mov rax, qword ptr [rbp - 0x28]
    rax = v4913;

    // 0x14153be66: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4893;

    // 0x14153be93: add rax, rcx
    rax = v5522;

    // 0x14153bea7: mov rsi, r13
    rsi = v5234;

    // 0x14153beaa: xor rsi, rdx
    rsi = v5561;

    // 0x14153beb1: mov rcx, rsi
    rcx = v5572;

    // 0x14153beb8: mov rax, rsi
    rax = v5572;

    // 0x14153becf: mov rdi, r13
    rdi = v5234;

    // 0x14153bed2: mov r15, r13
    r15 = v5234;

    // 0x14153bed5: xor rdi, rsi
    rdi = v5608;

    // 0x14153bedc: mov rcx, rdi
    rcx = v5621;

    // 0x14153bee3: mov r8, rdi
    r8 = v5621;

    // 0x14153beea: shr r8, cl
    r8 = v5636;

    // 0x14153bef8: mov r9, r8
    r9 = v5661;

    // 0x14153bf05: mov rsi, r13
    rsi = v5234;

    // 0x14153bf08: xor rsi, rdx
    rsi = v5667;

    // 0x14153bf0f: mov rcx, rsi
    rcx = v5678;

    // 0x14153bf16: mov rdi, rsi
    rdi = v5678;

    // 0x14153bf1d: shr rdi, cl
    rdi = v5693;

    // 0x14153bf41: mov rdi, r13
    rdi = v5234;

    // 0x14153bf44: xor rdi, rdx
    rdi = v5734;

    // 0x14153bf4b: mov rcx, rdi
    rcx = v5745;

    // 0x14153bf52: mov r8, rdi
    r8 = v5745;

    // 0x14153bf99: mov rdi, r13
    rdi = v5234;

    // 0x14153bf9c: xor rdi, rsi
    rdi = v5845;

    // 0x14153bfa3: mov rcx, rdi
    rcx = v5856;

    // 0x14153bfaa: mov r8, rdi
    r8 = v5856;

    // 0x14153bfcd: mov rax, qword ptr [rbp - 0x18]
    rax = v4448;

    // 0x14153bfd1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4564;

    // 0x14153bfd5: mov rax, qword ptr [rsi + rax]
    rax = v3946;

    // 0x14153bfdd: mov rax, qword ptr [rbp - 0xf8]
    rax = v4481;

    // 0x14153bfe4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4579;

    // 0x14153bfeb: mov r14, qword ptr [rsi + rax]
    r14 = v3946;

    // 0x14153bff2: mov r8, rcx
    r8 = v5943;

    // 0x14153bfff: mov r9, qword ptr [rbp - 0x48]
    r9 = v2805;

    // 0x14153c003: mov rdi, r9
    rdi = v5949;

    // 0x14153c006: xor rdi, rsi
    rdi = t19;

    // 0x14153c009: imul rdi, rsi
    rdi = t20;

    // 0x14153c00d: mov rcx, rdi
    rcx = v5960;

    // 0x14153c010: shr rcx, 0x3c
    rcx = t21;

    // 0x14153c014: mov rax, rdi
    rax = v5960;

    // 0x14153c017: shr rax, 0x20
    rax = t22;

    // 0x14153c01b: shr rax, cl
    rax = t23;

    // 0x14153c01e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4682;

    // 0x14153c022: mov r11, qword ptr [rbp - 0x30]
    r11 = v4794;

    // 0x14153c026: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v4817;

    // 0x14153c034: mov r11, r8
    r11 = v6006;

    // 0x14153c03b: xor rax, rdi
    rax = t24;

    // 0x14153c03e: imul rax, rsi
    rax = t25;

    // 0x14153c04c: mov rdi, r9
    rdi = v5949;

    // 0x14153c04f: xor rdi, rsi
    rdi = t26;

    // 0x14153c052: imul rdi, rsi
    rdi = t27;

    // 0x14153c056: mov rcx, rdi
    rcx = v6048;

    // 0x14153c059: shr rcx, 0x3c
    rcx = t28;

    // 0x14153c05d: mov rdx, rdi
    rdx = v6048;

    // 0x14153c060: shr rdx, 0x20
    rdx = t29;

    // 0x14153c064: shr rdx, cl
    rdx = t30;

    // 0x14153c067: xor rdx, rdi
    rdx = t31;

    // 0x14153c06a: imul rdx, rsi
    rdx = t32;

    // 0x14153c06e: xor rdx, rax
    rdx = t33;

    // 0x14153c07b: mov rdi, r9
    rdi = v5949;

    // 0x14153c07e: xor rdi, rsi
    rdi = t34;

    // 0x14153c081: imul rdi, rsi
    rdi = t35;

    // 0x14153c085: mov rcx, rdi
    rcx = v6106;

    // 0x14153c088: shr rcx, 0x3c
    rcx = t36;

    // 0x14153c08c: mov r8, rdi
    r8 = v6106;

    // 0x14153c08f: shr r8, 0x20
    r8 = t37;

    // 0x14153c093: shr r8, cl
    r8 = t38;

    // 0x14153c0a0: xor rcx, rdx
    rcx = t39;

    // 0x14153c0a3: xor r8, rdi
    r8 = t40;

    // 0x14153c0a6: imul r8, rsi
    r8 = t41;

    // 0x14153c0aa: xor r8, rax
    r8 = t42;

    // 0x14153c0b7: xor rsi, r8
    rsi = t43;

    // 0x14153c0ba: or rsi, rcx
    rsi = t44;

    // 0x14153c0c7: mov rdi, r9
    rdi = v5949;

    // 0x14153c0ca: xor rdi, rdx
    rdi = t45;

    // 0x14153c0cd: imul rdi, rdx
    rdi = t46;

    // 0x14153c0d1: mov rcx, rdi
    rcx = v6189;

    // 0x14153c0d4: shr rcx, 0x3c
    rcx = t47;

    // 0x14153c0d8: mov r8, rdi
    r8 = v6189;

    // 0x14153c0db: shr r8, 0x20
    r8 = t48;

    // 0x14153c0df: shr r8, cl
    r8 = t49;

    // 0x14153c0e2: xor r8, rdi
    r8 = t50;

    // 0x14153c0e5: imul r8, rdx
    r8 = t51;

    // 0x14153c0e9: xor r8, rax
    r8 = t52;

    // 0x14153c0f6: xor rcx, r8
    rcx = t53;

    // 0x14153c0fd: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2885;

    // 0x14153c107: mov r8, qword ptr [rbp - 0x70]
    r8 = v2839;

    // 0x14153c11c: sub rdx, r10
    rdx = v6273;

    // 0x14153c125: or rcx, rsi
    rcx = t54;

    // 0x14153c128: sete dil
    rdi = t55;

    // 0x14153c12c: mov rbx, rdi
    rbx = v6301;

    // 0x14153c139: mov rdi, r9
    rdi = v5949;

    // 0x14153c13c: xor rdi, rsi
    rdi = t56;

    // 0x14153c13f: imul rdi, rsi
    rdi = t57;

    // 0x14153c143: mov rcx, rdi
    rcx = v6316;

    // 0x14153c146: shr rcx, 0x3c
    rcx = t58;

    // 0x14153c14a: mov r9, rdi
    r9 = v6316;

    // 0x14153c14d: shr r9, 0x20
    r9 = t59;

    // 0x14153c151: shr r9, cl
    r9 = t60;

    // 0x14153c154: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4838;

    // 0x14153c158: mov r11, qword ptr [rbp - 0x60]
    r11 = v4701;

    // 0x14153c15c: mov r13, qword ptr [rbp - 0x58]
    r13 = v4857;

    // 0x14153c16b: xor r9, rdi
    r9 = t61;

    // 0x14153c16e: imul r9, rsi
    r9 = t62;

    // 0x14153c172: xor r9, rax
    r9 = t63;

    // 0x14153c179: add rdx, r10
    rdx = v6245;

    // 0x14153c17c: mov rcx, r9
    rcx = v6391;

    // 0x14153c17f: sub rcx, rdx
    rcx = v6417;

    // 0x14153c18c: add r11, rcx
    r11 = t64;

    // 0x14153c193: add r11, rdx
    r11 = v6409;

    // 0x14153c1a0: mov rdi, r14
    rdi = v5941;

    // 0x14153c1a3: xor rdi, rsi
    rdi = t65;

    // 0x14153c1a6: imul rdi, rsi
    rdi = t66;

    // 0x14153c1aa: mov rcx, rdi
    rcx = v6460;

    // 0x14153c1ad: shr rcx, 0x3c
    rcx = t67;

    // 0x14153c1b1: mov rdx, rdi
    rdx = v6460;

    // 0x14153c1b4: shr rdx, 0x20
    rdx = t68;

    // 0x14153c1b8: shr rdx, cl
    rdx = t69;

    // 0x14153c1c5: mov r9, r14
    r9 = v5941;

    // 0x14153c1c8: xor r9, r8
    r9 = t70;

    // 0x14153c1cb: imul r9, r8
    r9 = t71;

    // 0x14153c1cf: mov rcx, r9
    rcx = v6500;

    // 0x14153c1d2: shr rcx, 0x3c
    rcx = t72;

    // 0x14153c1d6: mov r10, r9
    r10 = v6500;

    // 0x14153c1d9: shr r10, 0x20
    r10 = t73;

    // 0x14153c1dd: shr r10, cl
    r10 = t74;

    // 0x14153c1e0: xor rdx, rdi
    rdx = t75;

    // 0x14153c1e3: imul rdx, rsi
    rdx = t76;

    // 0x14153c1e7: xor r10, r9
    r10 = t77;

    // 0x14153c1ea: imul r10, r8
    r10 = t78;

    // 0x14153c1ee: xor r10, rdx
    r10 = t79;

    // 0x14153c1fb: xor rsi, r10
    rsi = t80;

    // 0x14153c20c: mov r8, r14
    r8 = v5941;

    // 0x14153c20f: xor r8, rdi
    r8 = t81;

    // 0x14153c212: imul r8, rdi
    r8 = t82;

    // 0x14153c216: mov rcx, r8
    rcx = v6589;

    // 0x14153c219: shr rcx, 0x3c
    rcx = t83;

    // 0x14153c21d: mov r10, r8
    r10 = v6589;

    // 0x14153c220: shr r10, 0x20
    r10 = t84;

    // 0x14153c224: shr r10, cl
    r10 = t85;

    // 0x14153c227: xor r10, r8
    r10 = t86;

    // 0x14153c22a: imul r10, rdi
    r10 = t87;

    // 0x14153c22e: xor r10, rdx
    r10 = t88;

    // 0x14153c23b: xor rax, r10
    rax = t89;

    // 0x14153c248: mov r8, r14
    r8 = v5941;

    // 0x14153c24b: xor r8, rdi
    r8 = t90;

    // 0x14153c24e: imul r8, rdi
    r8 = t91;

    // 0x14153c252: mov rcx, r8
    rcx = v6656;

    // 0x14153c255: shr rcx, 0x3c
    rcx = t92;

    // 0x14153c259: mov rbx, r8
    rbx = v6656;

    // 0x14153c25c: shr rbx, 0x20
    rbx = t93;

    // 0x14153c260: shr rbx, cl
    rbx = t94;

    // 0x14153c263: or rax, rsi
    rax = t95;

    // 0x14153c266: mov rsi, rax
    rsi = v6685;

    // 0x14153c26d: xor rbx, r8
    rbx = t96;

    // 0x14153c270: imul rbx, rdi
    rbx = t97;

    // 0x14153c274: xor rbx, rdx
    rbx = t98;

    // 0x14153c277: mov rax, qword ptr [rbp - 0x40]
    rax = v3807;

    // 0x14153c280: mov r8, r12
    r8 = v6249;

    // 0x14153c28d: sub r10, r11
    r10 = v6736;

    // 0x14153c2a7: xor rcx, rbx
    rcx = t99;

    // 0x14153c2aa: sete dl
    rdx = t100;

    // 0x14153c2b1: or rcx, rsi
    rcx = t101;

    // 0x14153c2b9: setne cl
    rcx = t102;

    // 0x14153c2c7: mov rdi, rcx
    rdi = v6817;

    // 0x14153c2db: mov rax, qword ptr [rbp - 0x98]
    rax = v3182;

    // 0x14153c2e9: mov rcx, rax
    rcx = v6848;

    // 0x14153c2f0: mov rsi, rax
    rsi = v6848;

    // 0x14153c308: sub rsi, r11
    rsi = v6888;

    // 0x14153c30b: sub rsi, r10
    rsi = v6895;

    // 0x14153c323: add rcx, r11
    rcx = v6441;

    // 0x14153c330: sub rsi, rcx
    rsi = v6935;

    // 0x14153c33d: mov r9, r15
    r9 = v5612;

    // 0x14153c340: mov rbx, r15
    rbx = v5612;

    // 0x14153c343: xor rbx, rdi
    rbx = v6945;

    // 0x14153c34a: mov rcx, rbx
    rcx = v6958;

    // 0x14153c351: mov r12, rbx
    r12 = v6958;

    // 0x14153c368: mov r13, r9
    r13 = v6947;

    // 0x14153c36b: xor r13, r15
    r13 = v6994;

    // 0x14153c372: mov rcx, r13
    rcx = v7005;

    // 0x14153c379: mov rbx, r13
    rbx = v7005;

    // 0x14153c39b: mov r15, r9
    r15 = v6947;

    // 0x14153c39e: xor r15, rdi
    r15 = v7056;

    // 0x14153c3a5: mov rcx, r15
    rcx = v7067;

    // 0x14153c3ac: mov r13, r15
    r13 = v7067;

    // 0x14153c3e7: mov r15, r9
    r15 = v6947;

    // 0x14153c3ea: xor r15, rbx
    r15 = v7139;

    // 0x14153c3f1: mov rcx, r15
    rcx = v7150;

    // 0x14153c3f8: mov r13, r15
    r13 = v7150;

    // 0x14153c419: mov r15, qword ptr [rbp - 8]
    r15 = v3775;

    // 0x14153c42a: mov r13, rax
    r13 = v7217;

    // 0x14153c437: mov rax, qword ptr [rbp - 0x120]
    rax = v4514;

    // 0x14153c43e: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4594;

    // 0x14153c445: mov rdi, qword ptr [rcx + rax]
    rdi = v6349;

    // 0x14153c44d: mov rax, qword ptr [rbp - 0x118]
    rax = v4537;

    // 0x14153c454: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4609;

    // 0x14153c45b: mov rax, qword ptr [rcx + rax]
    rax = v6349;

    // 0x14153c47d: xor r9, rbx
    r9 = v7288;

    // 0x14153c484: mov rcx, r9
    rcx = v7297;

    // 0x14153c48b: mov r15, r9
    r15 = v7297;

    // 0x14153c49f: sub r15, r11
    r15 = v7337;

    // 0x14153c4a2: sub r15, r10
    r15 = v7344;

    // 0x14153c4a5: sub r15, rsi
    r15 = v7352;

    // 0x14153c4a8: sub r15, rdx
    r15 = v7360;

    // 0x14153c4b8: add r11, qword ptr [rbp - 0xd0]
    r11 = v3486;

    // 0x14153c4bf: add r11, r10
    r11 = v7386;

    // 0x14153c4c2: add r11, rdx
    r11 = v7394;

    // 0x14153c4c5: add r11, rsi
    r11 = v7402;

    // 0x14153c4dd: add rcx, rax
    rcx = v7420;

    // 0x14153c4ed: mov rax, rdi
    rax = v7247;

    // 0x14153c4f3: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3499;

    // 0x14153c4fa: sub rax, rcx
    rax = t103;

    // 0x14153c4fd: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6817;

    // 0x14153c508: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3603;

    // 0x14153c50f: sub rdx, rcx
    rdx = t104;

    // 0x14153c512: add rcx, rax
    rcx = v7488;

    // 0x14153c515: sub rdx, rax
    rdx = v7506;

    // 0x14153c518: mov r8, r14
    r8 = v7281;

    // 0x14153c51b: or r8, r13
    r8 = v7223;

    // 0x14153c522: add rdx, rcx
    rdx = v7514;

    // 0x14153c525: mov rax, rdx
    rax = v7543;

    // 0x14153c532: mov r11, qword ptr [rbp - 0x18]
    r11 = v5941;

    // 0x14153c536: mov rcx, r11
    rcx = v7555;

    // 0x14153c539: and rcx, rsi
    rcx = t105;

    // 0x14153c53c: add rcx, rcx
    rcx = t106;

    // 0x14153c53f: lea rdx, [r11 + rsi]
    rdx = t107;

    // 0x14153c543: mov r10, rdx
    r10 = v7574;

    // 0x14153c546: sub rdx, rcx
    rdx = t108;

    // 0x14153c553: and r10, rcx
    r10 = t109;

    // 0x14153c556: shr r11, 0x24
    r11 = t110;

    // 0x14153c55a: mov r13, qword ptr [rbp - 0x68]
    r13 = v5924;

    // 0x14153c55e: shl r13d, 0xb
    r13 = t111;

    // 0x14153c562: mov ebx, r13d
    rbx = t111;

    // 0x14153c565: and ebx, r11d
    rbx = t112;

    // 0x14153c568: and rdx, rcx
    rdx = t113;

    // 0x14153c571: seta r15b
    r15 = t114;

    // 0x14153c575: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4724;

    // 0x14153c57c: mov r12, qword ptr [rbp - 0x128]
    r12 = v4876;

    // 0x14153c583: mov r14, qword ptr [rbp - 0x100]
    r14 = v5542;

    // 0x14153c58e: add r13d, r11d
    r13 = t115;

    // 0x14153c591: sub r13d, ebx
    r13 = t116;

    // 0x14153c594: mov r11d, r13d
    r11 = t116;

    // 0x14153c597: and r11d, 0x4c40804
    r11 = t117;

    // 0x14153c5a1: mov r12, qword ptr [rbp - 0x148]
    r12 = v3433;

    // 0x14153c5a8: mov rcx, qword ptr [rbp - 8]
    rcx = v7443;

    // 0x14153c5b5: lea esi, [r15 + r11*2]
    rsi = t118;

    // 0x14153c5b9: mov r10d, r13d
    r10 = t116;

    // 0x14153c5bc: adc r10d, 0
    r10 = t119;

    // 0x14153c5c0: sub r10d, esi
    r10 = t120;

    // 0x14153c5c3: add r10d, 0x4c40804
    r10 = t121;

    // 0x14153c5ca: shl r10, 0x24
    r10 = t122;

    // 0x14153c5ce: or r10, rdx
    r10 = t123;

    // 0x14153c5d1: mov rdx, r10
    rdx = v7764;

    // 0x14153c5d4: mov r11, qword ptr [rbp - 0x158]
    r11 = v3512;

    // 0x14153c5db: sub rdx, r11
    rdx = t124;

    // 0x14153c5e2: mov r14, rdi
    r14 = v7498;

    // 0x14153c5e5: mov rax, qword ptr [rbp - 0x160]
    rax = v3525;

    // 0x14153c5ec: mov rsi, rax
    rsi = v7789;

    // 0x14153c5ef: sub rsi, r11
    rsi = t125;

    // 0x14153c5f2: add r11, rdx
    r11 = v7773;

    // 0x14153c5f5: sub rsi, rdx
    rsi = v7793;

    // 0x14153c5fc: add rsi, r11
    rsi = v7801;

    // 0x14153c60e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2885;

    // 0x14153c62f: sete bl
    rbx = t126;

    // 0x14153c632: mov rax, qword ptr [rbp - 0x60]
    rax = v6779;

    // 0x14153c636: and eax, ebx
    rax = t127;

    // 0x14153c638: mov r15, qword ptr [rbp - 0x168]
    r15 = v3719;

    // 0x14153c646: or r15, qword ptr [rbp - 0x170]
    r15 = v7898;

    // 0x14153c654: or r15, r8
    r15 = v7912;

    // 0x14153c657: or r15, rax
    r15 = t128;

    // 0x14153c667: imul rsi, r15
    rsi = t129;

    // 0x14153c66b: add r9, rsi
    r9 = t130;

    // 0x14153c680: mov rax, qword ptr [rbp - 0xc8]
    rax = v3538;

    // 0x14153c687: sub rax, rdx
    rax = t131;

    // 0x14153c694: add rsi, rax
    rsi = t132;

    // 0x14153c6a4: imul rsi, r15
    rsi = t133;

    // 0x14153c6a8: add r9, rsi
    r9 = t134;

    // 0x14153c6b3: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7247;

    // 0x14153c6b7: mov rdx, rdi
    rdx = v8028;

    // 0x14153c6dc: mov rax, qword ptr [rbp - 0x180]
    rax = v3564;

    // 0x14153c6e3: sub rdi, rax
    rdi = t135;

    // 0x14153c6e6: add rdi, rdx
    rdi = t136;

    // 0x14153c70b: mov r9, rax
    r9 = v8082;

    // 0x14153c70e: and r9, 0xffffffffffffff00
    r9 = t137;

    // 0x14153c715: sub r9, rax
    r9 = t138;

    // 0x14153c71c: add r9, r11
    r9 = t139;

    // 0x14153c723: sub r9, rdi
    r9 = v8154;

    // 0x14153c72a: add r9, rdi
    r9 = v8162;

    // 0x14153c72d: add r9, rax
    r9 = v8082;

    // 0x14153c738: mov rax, qword ptr [rbp - 0x178]
    rax = v4035;

    // 0x14153c746: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3005;

    // 0x14153c74d: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3577;

    // 0x14153c754: sub r9, rdi
    r9 = v8215;

    // 0x14153c757: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6746;

    // 0x14153c75f: sub rax, rdi
    rax = v8207;

    // 0x14153c762: add rdi, r9
    rdi = v8229;

    // 0x14153c765: sub rax, r9
    rax = v8233;

    // 0x14153c76c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5470;

    // 0x14153c770: sub rcx, rdi
    rcx = v8261;

    // 0x14153c773: add rdi, rax
    rdi = v8257;

    // 0x14153c776: sub rcx, rax
    rcx = v8263;

    // 0x14153c77d: add rcx, rdi
    rcx = v8271;

    // 0x14153c788: mov rax, qword ptr [rbp - 0x18]
    rax = v5941;

    // 0x14153c796: and rax, rcx
    rax = t140;

    // 0x14153c799: shl r13, 0x24
    r13 = t141;

    // 0x14153c79d: or rax, r13
    rax = t142;

    // 0x14153c7a0: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3590;

    // 0x14153c7a7: sub rcx, rax
    rcx = t143;

    // 0x14153c7aa: imul rcx, r15
    rcx = t144;

    // 0x14153c7ae: add rcx, rax
    rcx = t145;

    // 0x14153c7b9: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3616;

    // 0x14153c7c0: sub rdi, rdx
    rdi = t146;

    // 0x14153c7cd: add rcx, rdi
    rcx = t147;

    // 0x14153c7dd: imul rcx, r15
    rcx = t148;

    // 0x14153c7e1: add rdi, rcx
    rdi = t149;

    // 0x14153c7ec: mov rax, qword ptr [rbp - 0xb8]
    rax = v4200;

    // 0x14153c7f3: imul rax, r15
    rax = t150;

    // 0x14153c7f7: add rax, qword ptr [rbp - 0xb0]
    rax = t151;

    // 0x14153c806: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3631;

    // 0x14153c80d: sub rcx, r10
    rcx = t152;

    // 0x14153c810: imul rcx, r15
    rcx = t153;

    // 0x14153c814: add rcx, r10
    rcx = t154;

    // 0x14153c81f: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3644;

    // 0x14153c826: mov rax, qword ptr [rbp - 0x90]
    rax = v7264;

    // 0x14153c82d: sub rax, rcx
    rax = t155;

    // 0x14153c834: sub rsi, rcx
    rsi = t156;

    // 0x14153c837: add rcx, rax
    rcx = v8479;

    // 0x14153c83a: sub rsi, rax
    rsi = v8495;

    // 0x14153c847: add rdx, rsi
    rdx = t157;

    // 0x14153c84e: add rdx, rcx
    rdx = v8503;

    // 0x14153c859: mov r10, qword ptr [rbp - 0x50]
    r10 = v3551;

    // 0x14153c85d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5801;

    // 0x14153c87b: add rcx, qword ptr [rbp - 0x48]
    rcx = t158;

    // 0x14153c87f: mov r8, qword ptr [rbp - 0x30]
    r8 = v6006;

    // 0x14153c887: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4913;

    // 0x14153c88b: sub rsi, rax
    rsi = v8590;

    // 0x14153c89b: mov r9, qword ptr [rbp - 0x38]
    r9 = v6255;

    // 0x14153c8a3: sub rsi, rdx
    rsi = v8592;

    // 0x14153c8a6: add rcx, rsi
    rcx = t159;

    // 0x14153c8a9: mov r11, qword ptr [rbp - 0x10]
    r11 = v6362;

    // 0x14153c8b1: sub rsi, rcx
    rsi = v8616;

    // 0x14153c8b4: mov rdi, rsi
    rdi = v8638;

    // 0x14153c8c4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3486;

    // 0x14153c8ce: add rdi, rax
    rdi = v8660;

    // 0x14153c8d1: add rdi, rdx
    rdi = v8668;

    // 0x14153c8d4: add rdi, rcx
    rdi = v8676;

    // 0x14153c8e8: add rax, rsi
    rax = v8694;

    // 0x14153c919: add rcx, rdx
    rcx = v8737;

    // 0x14153c920: mov rdi, r11
    rdi = v8632;

    // 0x14153c923: or rdi, rbx
    rdi = v8227;

    // 0x14153c926: sub rdx, rcx
    rdx = v8733;

    // 0x14153c933: add rsi, rdx
    rsi = v8768;

    // 0x14153c93a: sub rdx, rsi
    rdx = v8760;

    // 0x14153c947: add rdi, rdx
    rdi = v8790;

    // 0x14153c94e: sub rdx, rdi
    rdx = v8782;

    // 0x14153c95b: add r8, rdx
    r8 = v8812;

    // 0x14153c966: sub rdx, r8
    rdx = v8804;

    // 0x14153c973: add r9, rdx
    r9 = v8834;

    // 0x14153c97b: add rax, r10
    rax = v8552;

    // 0x14153c97e: add rax, rcx
    rax = v8848;

    // 0x14153c981: add rax, rsi
    rax = v8856;

    // 0x14153c984: add rax, rdi
    rax = v8864;

    // 0x14153c987: add rax, r8
    rax = v8872;

    // 0x14153c98a: add rax, r9
    rax = v8880;

    // 0x14153c9a5: pop rbp
    rbp = v2057;

    // 0x140409469: mov rbp, qword ptr [r12 + 0x198]
    rbp = v8706;

    // 0x141bc7431: mov rax, qword ptr [r12]
    rax = v7701;

    // 0x14153b5f2: mov rbp, rsp
    rbp = v9007;

    // 0x14153b5fc: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14153b601: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14153b610: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v8968;

    // 0x14153b631: mov rdi, rax
    rdi = v9065;

    // 0x14153b634: mov r13, rax
    r13 = v9065;

    // 0x14153b637: sub rdi, rdx
    rdi = t160;

    // 0x14153b63a: imul rdi, rcx
    rdi = v9071;

    // 0x14153b642: mov rax, rcx
    rax = v9063;

    // 0x14153b64b: mov rbx, rsi
    rbx = v9044;

    // 0x14153b65d: lea ecx, [rdx + 8]
    rcx = t161;

    // 0x14153b660: and ecx, 0xffffff
    rcx = t162;

    // 0x14153b666: mov rsi, rdx
    rsi = v9029;

    // 0x14153b66d: shr rsi, 0x18
    rsi = t163;

    // 0x14153b676: setb dil
    rdi = t164;

    // 0x14153b67a: add esi, edi
    rsi = t165;

    // 0x14153b67c: mov r8, rsi
    r8 = v9182;

    // 0x14153b67f: shl r8, 0x18
    r8 = t166;

    // 0x14153b683: or rcx, r8
    rcx = t167;

    // 0x14153b686: mov r8, rdx
    r8 = v9029;

    // 0x14153b689: shr r8, 0x30
    r8 = t168;

    // 0x14153b696: mov r11, qword ptr [r12 + 0x198]
    r11 = v8928;

    // 0x14153b6a5: sete r9b
    r9 = t169;

    // 0x14153b6a9: and r9d, edi
    r9 = t170;

    // 0x14153b6ac: add r9d, r8d
    r9 = t171;

    // 0x14153b6af: shl r9, 0x30
    r9 = t172;

    // 0x14153b6bd: and r8, rcx
    r8 = t173;

    // 0x14153b6c0: or r8, r9
    r8 = t174;

    // 0x14153b6ca: mov rcx, r10
    rcx = v9031;

    // 0x14153b6de: mov rdx, rbx
    rdx = v9109;

    // 0x14153b6fc: mov r11, rcx
    r11 = v9337;

    // 0x14153b6ff: mov r14, rcx
    r14 = v9337;

    // 0x14153b702: xor r11, r9
    r11 = v9339;

    // 0x14153b709: mov rcx, r11
    rcx = v9352;

    // 0x14153b710: mov rbx, r11
    rbx = v9352;

    // 0x14153b738: mov r9, r14
    r9 = v9343;

    // 0x14153b73b: mov r15, r14
    r15 = v9343;

    // 0x14153b73e: xor r9, rsi
    r9 = v9402;

    // 0x14153b745: mov rcx, r9
    rcx = v9415;

    // 0x14153b74c: mov r11, r9
    r11 = v9415;

    // 0x14153b75d: mov rsi, r13
    rsi = v9069;

    // 0x14153b760: sub rsi, r8
    rsi = t175;

    // 0x14153b763: imul rsi, rax
    rsi = v9457;

    // 0x14153b77b: mov rdx, r11
    rdx = v9451;

    // 0x14153b7aa: mov r14, r15
    r14 = v9406;

    // 0x14153b7ad: mov rax, r15
    rax = v9406;

    // 0x14153b7b7: xor r14, rbx
    r14 = v9534;

    // 0x14153b7be: mov rcx, r14
    rcx = v9558;

    // 0x14153b7c5: mov r15, r14
    r15 = v9558;

    // 0x14153b80a: mov rbx, r12
    rbx = v7699;

    // 0x14153b80d: mov r12, rax
    r12 = v9538;

    // 0x14153b810: xor r12, r14
    r12 = v9655;

    // 0x14153b817: mov rcx, r12
    rcx = v9668;

    // 0x14153b81e: mov r15, r12
    r15 = v9668;

    // 0x14153b828: mov rcx, rbx
    rcx = v9657;

    // 0x14153b832: mov rbx, qword ptr [rbx]
    rbx = v8947;

    // 0x14153b83c: mov rbx, qword ptr [rcx + 8]
    rbx = v7551;

    // 0x14153b847: mov rbx, qword ptr [rcx + 0x30]
    rbx = v7821;

    // 0x14153b852: mov rbx, qword ptr [rcx + 0x48]
    rbx = v7947;

    // 0x14153b85d: mov rbx, qword ptr [rcx + 0x88]
    rbx = v8009;

    // 0x14153b86b: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x14153b876: mov rbx, qword ptr [rcx + 0xe8]
    rbx = v8186;

    // 0x14153b884: mov rax, qword ptr [rcx + 0xf0]
    rax = v8291;

    // 0x14153b892: mov rbx, qword ptr [rcx + 0xf8]
    rbx = v8349;

    // 0x14153b8a0: mov rbx, qword ptr [rcx + 0x100]
    rbx = v2055;

    // 0x14153b8ae: mov rbx, qword ptr [rcx + 0x120]
    rbx = v8402;

    // 0x14153b8bc: mov rbx, qword ptr [rcx + 0x150]
    rbx = v8427;

    // 0x14153b8c3: mov r13, qword ptr [rcx + 0x158]
    r13 = v8460;

    // 0x14153b8d1: mov r13, qword ptr [rcx + 0x170]
    r13 = v8533;

    // 0x14153b8df: mov rax, qword ptr [rbp - 0x48]
    rax = v9029;

    // 0x14153b8e3: mov rcx, qword ptr [rbp - 8]
    rcx = v9079;

    // 0x14153b92d: imul rdi, r14
    rdi = v9383;

    // 0x14153b93d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v9109;

    // 0x14153b960: mov r12, rdx
    r12 = v10029;

    // 0x14153b979: mov r11, rdx
    r11 = v10057;

    // 0x14153b98a: mov r9, r8
    r9 = v10072;

    // 0x14153b997: mov rax, r9
    rax = v10078;

    // 0x14153b9a1: or r11, rcx
    r11 = v9999;

    // 0x14153b9b8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9288;

    // 0x14153b9cc: imul rdx, r14
    rdx = v10134;

    // 0x14153b9d0: mov rax, r9
    rax = v10078;

    // 0x14153b9d9: mov rdi, rsi
    rdi = v10076;

    // 0x14153b9e0: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9762;

    // 0x14153ba4a: mov rsi, rdi
    rsi = v10164;

    // 0x14153ba4d: mov rdi, r8
    rdi = v10072;

    // 0x14153ba57: mov r8, rcx
    r8 = v10122;

    // 0x14153ba5a: imul rax, r14
    rax = v10290;

    // 0x14153ba61: mov rcx, rsi
    rcx = v10282;

    // 0x14153ba6c: imul rax, r12
    rax = v10298;

    // 0x14153ba70: mov rdx, rax
    rdx = v10330;

    // 0x14153ba84: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9031;

    // 0x14153ba8b: mov r13, rsi
    r13 = v10356;

    // 0x14153bab5: sub rbx, rax
    rbx = t176;

    // 0x14153bac2: add rdx, rbx
    rdx = t177;

    // 0x14153bae9: imul r8, r14
    r8 = v10462;

    // 0x14153baf0: imul r8, r12
    r8 = v10474;

    // 0x14153bb4c: mov rax, qword ptr [rbp - 0x50]
    rax = v9775;

    // 0x14153bb94: mov r12, qword ptr [rbp - 0x18]
    r12 = v10202;

    // 0x14153bb98: imul r12, r14
    r12 = v10654;

    // 0x14153bb9c: mov rsi, r9
    rsi = v10078;

    // 0x14153bba2: mov rdx, rcx
    rdx = v10590;

    // 0x14153bbac: imul r15, r14
    r15 = v10240;

    // 0x14153bbb0: mov rcx, r9
    rcx = v10078;

    // 0x14153bbc0: imul rbx, r14
    rbx = v10619;

    // 0x14153bbc4: mov r12, r9
    r12 = v10078;

    // 0x14153bbd4: imul rax, r14
    rax = v10646;

    // 0x14153bc2c: imul rdx, r14
    rdx = v10867;

    // 0x14153bc41: mov r9, r10
    r9 = v9989;

    // 0x14153bc59: imul rdx, qword ptr [rbp - 0x40]
    rdx = v10879;

    // 0x14153bc78: mov rdx, rcx
    rdx = v10977;

    // 0x14153bc80: mov r10, qword ptr [rbp - 0xa0]
    r10 = v9801;

    // 0x14153bc87: mov r13, r10
    r13 = v10989;

    // 0x14153bc94: mov r15, qword ptr [rbp - 8]
    r15 = v9999;

    // 0x14153bc98: mov rax, qword ptr [rbp - 0x30]
    rax = v10386;

    // 0x14153bca4: mov rax, qword ptr [rbp - 0xb8]
    rax = v10424;

    // 0x14153bcaf: mov r8, qword ptr [rbp - 0xb0]
    r8 = v10534;

    // 0x14153bcb6: add rax, r8
    rax = v11039;

    // 0x14153bcc0: mov rax, qword ptr [rbp - 0x10]
    rax = v10513;

    // 0x14153bcd0: add rdi, r8
    rdi = v11039;

    // 0x14153bcf3: mov rax, qword ptr [rbp - 0x50]
    rax = v9775;

    // 0x14153bd05: mov r12, r14
    r12 = v11156;

    // 0x14153bd17: add r12, rax
    r12 = v11169;

    // 0x14153bd21: mov r11, rsi
    r11 = v11192;

    // 0x14153bd28: add r11, r12
    r11 = v11184;

    // 0x14153bd67: mov rcx, rdi
    rcx = v11222;

    // 0x14153bdca: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9801;

    // 0x14153bdd1: mov rdx, r13
    rdx = v11458;

    // 0x14153bdf6: mov rax, rdi
    rax = v11222;

    // 0x14153be5b: mov rdx, rcx
    rdx = v11694;

    // 0x14153be62: mov rax, qword ptr [rbp - 0x28]
    rax = v11137;

    // 0x14153be66: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11117;

    // 0x14153be93: add rax, rcx
    rax = v11746;

    // 0x14153bea7: mov rsi, r13
    rsi = v11458;

    // 0x14153beaa: xor rsi, rdx
    rsi = v11785;

    // 0x14153beb1: mov rcx, rsi
    rcx = v11796;

    // 0x14153beb8: mov rax, rsi
    rax = v11796;

    // 0x14153becf: mov rdi, r13
    rdi = v11458;

    // 0x14153bed2: mov r15, r13
    r15 = v11458;

    // 0x14153bed5: xor rdi, rsi
    rdi = v11832;

    // 0x14153bedc: mov rcx, rdi
    rcx = v11845;

    // 0x14153bee3: mov r8, rdi
    r8 = v11845;

    // 0x14153beea: shr r8, cl
    r8 = v11860;

    // 0x14153bef8: mov r9, r8
    r9 = v11885;

    // 0x14153bf05: mov rsi, r13
    rsi = v11458;

    // 0x14153bf08: xor rsi, rdx
    rsi = v11891;

    // 0x14153bf0f: mov rcx, rsi
    rcx = v11902;

    // 0x14153bf16: mov rdi, rsi
    rdi = v11902;

    // 0x14153bf1d: shr rdi, cl
    rdi = v11917;

    // 0x14153bf41: mov rdi, r13
    rdi = v11458;

    // 0x14153bf44: xor rdi, rdx
    rdi = v11958;

    // 0x14153bf4b: mov rcx, rdi
    rcx = v11969;

    // 0x14153bf52: mov r8, rdi
    r8 = v11969;

    // 0x14153bf99: mov rdi, r13
    rdi = v11458;

    // 0x14153bf9c: xor rdi, rsi
    rdi = v12069;

    // 0x14153bfa3: mov rcx, rdi
    rcx = v12080;

    // 0x14153bfaa: mov r8, rdi
    r8 = v12080;

    // 0x14153bfcd: mov rax, qword ptr [rbp - 0x18]
    rax = v10672;

    // 0x14153bfd1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10788;

    // 0x14153bfdd: mov rax, qword ptr [rbp - 0xf8]
    rax = v10705;

    // 0x14153bfe4: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v10803;

    // 0x14153bff2: mov r8, rcx
    r8 = v12167;

    // 0x14153bfff: mov r9, qword ptr [rbp - 0x48]
    r9 = v9029;

    // 0x14153c003: mov rdi, r9
    rdi = v12173;

    // 0x14153c006: xor rdi, rsi
    rdi = t178;

    // 0x14153c009: imul rdi, rsi
    rdi = t179;

    // 0x14153c00d: mov rcx, rdi
    rcx = v12184;

    // 0x14153c010: shr rcx, 0x3c
    rcx = t180;

    // 0x14153c014: mov rax, rdi
    rax = v12184;

    // 0x14153c017: shr rax, 0x20
    rax = t181;

    // 0x14153c01b: shr rax, cl
    rax = t182;

    // 0x14153c022: mov r11, qword ptr [rbp - 0x30]
    r11 = v11018;

    // 0x14153c026: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v11041;

    // 0x14153c034: mov r11, r8
    r11 = v12230;

    // 0x14153c03b: xor rax, rdi
    rax = t183;

    // 0x14153c03e: imul rax, rsi
    rax = t184;

    // 0x14153c04c: mov rdi, r9
    rdi = v12173;

    // 0x14153c04f: xor rdi, rsi
    rdi = t185;

    // 0x14153c052: imul rdi, rsi
    rdi = t186;

    // 0x14153c056: mov rcx, rdi
    rcx = v12272;

    // 0x14153c059: shr rcx, 0x3c
    rcx = t187;

    // 0x14153c05d: mov rdx, rdi
    rdx = v12272;

    // 0x14153c060: shr rdx, 0x20
    rdx = t188;

    // 0x14153c064: shr rdx, cl
    rdx = t189;

    // 0x14153c067: xor rdx, rdi
    rdx = t190;

    // 0x14153c06a: imul rdx, rsi
    rdx = t191;

    // 0x14153c06e: xor rdx, rax
    rdx = t192;

    // 0x14153c07b: mov rdi, r9
    rdi = v12173;

    // 0x14153c07e: xor rdi, rsi
    rdi = t193;

    // 0x14153c081: imul rdi, rsi
    rdi = t194;

    // 0x14153c085: mov rcx, rdi
    rcx = v12330;

    // 0x14153c088: shr rcx, 0x3c
    rcx = t195;

    // 0x14153c08c: mov r8, rdi
    r8 = v12330;

    // 0x14153c08f: shr r8, 0x20
    r8 = t196;

    // 0x14153c093: shr r8, cl
    r8 = t197;

    // 0x14153c0a0: xor rcx, rdx
    rcx = t198;

    // 0x14153c0a3: xor r8, rdi
    r8 = t199;

    // 0x14153c0a6: imul r8, rsi
    r8 = t200;

    // 0x14153c0aa: xor r8, rax
    r8 = t201;

    // 0x14153c0b7: xor rsi, r8
    rsi = t202;

    // 0x14153c0ba: or rsi, rcx
    rsi = t203;

    // 0x14153c0c7: mov rdi, r9
    rdi = v12173;

    // 0x14153c0ca: xor rdi, rdx
    rdi = t204;

    // 0x14153c0cd: imul rdi, rdx
    rdi = t205;

    // 0x14153c0d1: mov rcx, rdi
    rcx = v12413;

    // 0x14153c0d4: shr rcx, 0x3c
    rcx = t206;

    // 0x14153c0d8: mov r8, rdi
    r8 = v12413;

    // 0x14153c0db: shr r8, 0x20
    r8 = t207;

    // 0x14153c0df: shr r8, cl
    r8 = t208;

    // 0x14153c0e2: xor r8, rdi
    r8 = t209;

    // 0x14153c0e5: imul r8, rdx
    r8 = t210;

    // 0x14153c0e9: xor r8, rax
    r8 = t211;

    // 0x14153c0f6: xor rcx, r8
    rcx = t212;

    // 0x14153c0fd: mov r12, qword ptr [rbp - 0xa8]
    r12 = v9109;

    // 0x14153c107: mov r8, qword ptr [rbp - 0x70]
    r8 = v9063;

    // 0x14153c11c: sub rdx, r10
    rdx = v12497;

    // 0x14153c11f: imul rdx, rdi
    rdx = v12499;

    // 0x14153c125: or rcx, rsi
    rcx = t213;

    // 0x14153c128: sete dil
    rdi = t214;

    // 0x14153c12c: mov rbx, rdi
    rbx = v12525;

    // 0x14153c139: mov rdi, r9
    rdi = v12173;

    // 0x14153c13c: xor rdi, rsi
    rdi = t215;

    // 0x14153c13f: imul rdi, rsi
    rdi = t216;

    // 0x14153c143: mov rcx, rdi
    rcx = v12540;

    // 0x14153c146: shr rcx, 0x3c
    rcx = t217;

    // 0x14153c14a: mov r9, rdi
    r9 = v12540;

    // 0x14153c14d: shr r9, 0x20
    r9 = t218;

    // 0x14153c151: shr r9, cl
    r9 = t219;

    // 0x14153c154: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11062;

    // 0x14153c158: mov r11, qword ptr [rbp - 0x60]
    r11 = v10925;

    // 0x14153c15c: mov r13, qword ptr [rbp - 0x58]
    r13 = v11081;

    // 0x14153c164: and ebx, r8d
    rbx = t220;

    // 0x14153c16b: xor r9, rdi
    r9 = t221;

    // 0x14153c16e: imul r9, rsi
    r9 = t222;

    // 0x14153c172: xor r9, rax
    r9 = t223;

    // 0x14153c179: add rdx, r10
    rdx = v12507;

    // 0x14153c17c: mov rcx, r9
    rcx = v12616;

    // 0x14153c17f: sub rcx, rdx
    rcx = t224;

    // 0x14153c18c: add r11, rcx
    r11 = t225;

    // 0x14153c18f: imul r11, rbx
    r11 = t226;

    // 0x14153c193: add r11, rdx
    r11 = t227;

    // 0x14153c1a0: mov rdi, r14
    rdi = v12165;

    // 0x14153c1a3: xor rdi, rsi
    rdi = v12674;

    // 0x14153c1aa: mov rcx, rdi
    rcx = v12685;

    // 0x14153c1b1: mov rdx, rdi
    rdx = v12685;

    // 0x14153c1c5: mov r9, r14
    r9 = v12165;

    // 0x14153c1c8: xor r9, r8
    r9 = v12714;

    // 0x14153c1cf: mov rcx, r9
    rcx = v12725;

    // 0x14153c1d6: mov r10, r9
    r10 = v12725;

    // 0x14153c20c: mov r8, r14
    r8 = v12165;

    // 0x14153c20f: xor r8, rdi
    r8 = v12792;

    // 0x14153c216: mov rcx, r8
    rcx = v12814;

    // 0x14153c21d: mov r10, r8
    r10 = v12814;

    // 0x14153c248: mov r8, r14
    r8 = v12165;

    // 0x14153c24b: xor r8, rdi
    r8 = v12870;

    // 0x14153c252: mov rcx, r8
    rcx = v12881;

    // 0x14153c259: mov rbx, r8
    rbx = v12881;

    // 0x14153c266: mov rsi, rax
    rsi = v12910;

    // 0x14153c277: mov rax, qword ptr [rbp - 0x40]
    rax = v10031;

    // 0x14153c280: mov r8, r12
    r8 = v12473;

    // 0x14153c28d: sub r10, r11
    r10 = t228;

    // 0x14153c297: imul r10, rcx
    r10 = v12963;

    // 0x14153c2c7: mov rdi, rcx
    rdi = v13042;

    // 0x14153c2db: mov rax, qword ptr [rbp - 0x98]
    rax = v9406;

    // 0x14153c2e2: xor rax, rdx
    rax = v13062;

    // 0x14153c2e9: mov rcx, rax
    rcx = v13073;

    // 0x14153c2f0: mov rsi, rax
    rsi = v13073;

    // 0x14153c308: sub rsi, r11
    rsi = t229;

    // 0x14153c30b: sub rsi, r10
    rsi = t230;

    // 0x14153c318: add rdx, rsi
    rdx = t231;

    // 0x14153c31b: imul rdx, rdi
    rdx = v13138;

    // 0x14153c31f: lea rcx, [r10 + rdx]
    rcx = t232;

    // 0x14153c323: add rcx, r11
    rcx = t233;

    // 0x14153c330: sub rsi, rcx
    rsi = t234;

    // 0x14153c33d: mov r9, r15
    r9 = v11836;

    // 0x14153c340: mov rbx, r15
    rbx = v11836;

    // 0x14153c343: xor rbx, rdi
    rbx = v13170;

    // 0x14153c34a: mov rcx, rbx
    rcx = v13183;

    // 0x14153c351: mov r12, rbx
    r12 = v13183;

    // 0x14153c368: mov r13, r9
    r13 = v13172;

    // 0x14153c36b: xor r13, r15
    r13 = v13219;

    // 0x14153c372: mov rcx, r13
    rcx = v13230;

    // 0x14153c379: mov rbx, r13
    rbx = v13230;

    // 0x14153c39b: mov r15, r9
    r15 = v13172;

    // 0x14153c39e: xor r15, rdi
    r15 = v13281;

    // 0x14153c3a5: mov rcx, r15
    rcx = v13292;

    // 0x14153c3ac: mov r13, r15
    r13 = v13292;

    // 0x14153c3e7: mov r15, r9
    r15 = v13172;

    // 0x14153c3ea: xor r15, rbx
    r15 = v13364;

    // 0x14153c3f1: mov rcx, r15
    rcx = v13375;

    // 0x14153c3f8: mov r13, r15
    r13 = v13375;

    // 0x14153c419: mov r15, qword ptr [rbp - 8]
    r15 = v9999;

    // 0x14153c42a: mov r13, rax
    r13 = v13442;

    // 0x14153c437: mov rax, qword ptr [rbp - 0x120]
    rax = v10738;

    // 0x14153c43e: mov rcx, qword ptr [rbp - 0x110]
    rcx = v10818;

    // 0x14153c44d: mov rax, qword ptr [rbp - 0x118]
    rax = v10761;

    // 0x14153c454: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10833;

    // 0x14153c47d: xor r9, rbx
    r9 = v13513;

    // 0x14153c484: mov rcx, r9
    rcx = v13522;

    // 0x14153c48b: mov r15, r9
    r15 = v13522;

    // 0x14153c49f: sub r15, r11
    r15 = t235;

    // 0x14153c4a2: sub r15, r10
    r15 = t236;

    // 0x14153c4a5: sub r15, rsi
    r15 = v13577;

    // 0x14153c4a8: sub r15, rdx
    r15 = t237;

    // 0x14153c4b5: add rax, r15
    rax = t238;

    // 0x14153c4b8: add r11, qword ptr [rbp - 0xd0]
    r11 = t239;

    // 0x14153c4bf: add r11, r10
    r11 = t240;

    // 0x14153c4c2: add r11, rdx
    r11 = t241;

    // 0x14153c4c5: add r11, rsi
    r11 = v13627;

    // 0x14153c4d2: add rcx, r11
    rcx = t242;

    // 0x14153c4dd: add rcx, rax
    rcx = v13645;

    // 0x14153c4ed: mov rax, rdi
    rax = v13472;

    // 0x14153c4f3: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9723;

    // 0x14153c4fa: sub rax, rcx
    rax = t243;

    // 0x14153c4fd: mov rdi, qword ptr [rbp - 0x88]
    rdi = v13042;

    // 0x14153c504: imul rax, rdi
    rax = v13715;

    // 0x14153c508: mov rdx, qword ptr [rbp - 0x138]
    rdx = v9827;

    // 0x14153c50f: sub rdx, rcx
    rdx = t244;

    // 0x14153c512: add rcx, rax
    rcx = t245;

    // 0x14153c515: sub rdx, rax
    rdx = t246;

    // 0x14153c518: mov r8, r14
    r8 = v13506;

    // 0x14153c51b: or r8, r13
    r8 = v13448;

    // 0x14153c522: add rdx, rcx
    rdx = v13739;

    // 0x14153c525: mov rax, rdx
    rax = v13768;

    // 0x14153c532: mov r11, qword ptr [rbp - 0x18]
    r11 = v12165;

    // 0x14153c536: mov rcx, r11
    rcx = v13780;

    // 0x14153c53c: add rcx, rcx
    rcx = v13784;

    // 0x14153c53f: lea rdx, [r11 + rsi]
    rdx = v13778;

    // 0x14153c543: mov r10, rdx
    r10 = v13799;

    // 0x14153c546: sub rdx, rcx
    rdx = v13799;

    // 0x14153c55a: mov r13, qword ptr [rbp - 0x68]
    r13 = v12148;

    // 0x14153c575: mov rcx, qword ptr [rbp - 0x130]
    rcx = v10948;

    // 0x14153c57c: mov r12, qword ptr [rbp - 0x128]
    r12 = v11100;

    // 0x14153c583: mov r14, qword ptr [rbp - 0x100]
    r14 = v11766;

    // 0x14153c5a1: mov r12, qword ptr [rbp - 0x148]
    r12 = v9657;

    // 0x14153c5a8: mov rcx, qword ptr [rbp - 8]
    rcx = v13668;

    // 0x14153c5d1: mov rdx, r10
    rdx = v13980;

    // 0x14153c5d4: mov r11, qword ptr [rbp - 0x158]
    r11 = v9736;

    // 0x14153c5db: sub rdx, r11
    rdx = t247;

    // 0x14153c5de: imul rdx, rdi
    rdx = v13991;

    // 0x14153c5e2: mov r14, rdi
    r14 = v13723;

    // 0x14153c5e5: mov rax, qword ptr [rbp - 0x160]
    rax = v9749;

    // 0x14153c5ec: mov rsi, rax
    rsi = v14005;

    // 0x14153c5ef: sub rsi, r11
    rsi = t248;

    // 0x14153c5f2: add r11, rdx
    r11 = t249;

    // 0x14153c5f5: sub rsi, rdx
    rsi = t250;

    // 0x14153c5fc: add rsi, r11
    rsi = v14017;

    // 0x14153c60e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9109;

    // 0x14153c618: sub rax, rdx
    rax = t251;

    // 0x14153c625: add rsi, rax
    rsi = t252;

    // 0x14153c632: mov rax, qword ptr [rbp - 0x60]
    rax = v13004;

    // 0x14153c638: mov r15, qword ptr [rbp - 0x168]
    r15 = v9943;

    // 0x14153c63f: or r15, qword ptr [rbp - 0x150]
    r15 = v10057;

    // 0x14153c646: or r15, qword ptr [rbp - 0x170]
    r15 = v9640;

    // 0x14153c64d: or r15, qword ptr [rbp - 0x188]
    r15 = v9519;

    // 0x14153c654: or r15, r8
    r15 = v13757;

    // 0x14153c657: or r15, rax
    r15 = v14104;

    // 0x14153c66b: add r9, rsi
    r9 = v14150;

    // 0x14153c680: mov rax, qword ptr [rbp - 0xc8]
    rax = v9762;

    // 0x14153c687: sub rax, rdx
    rax = t253;

    // 0x14153c694: add rsi, rax
    rsi = t254;

    // 0x14153c6a8: add r9, rsi
    r9 = v14212;

    // 0x14153c6b3: mov rdi, qword ptr [rbp - 0x80]
    rdi = v13472;

    // 0x14153c6b7: mov rdx, rdi
    rdx = v14243;

    // 0x14153c6dc: mov rax, qword ptr [rbp - 0x180]
    rax = v9788;

    // 0x14153c6e3: sub rdi, rax
    rdi = t255;

    // 0x14153c6e6: add rdi, rdx
    rdi = v14299;

    // 0x14153c70b: mov r9, rax
    r9 = v14297;

    // 0x14153c70e: and r9, 0xffffffffffffff00
    r9 = t256;

    // 0x14153c715: sub r9, rax
    r9 = t257;

    // 0x14153c71c: add r9, r11
    r9 = t258;

    // 0x14153c71f: imul rdi, r14
    rdi = v14307;

    // 0x14153c723: sub r9, rdi
    r9 = t259;

    // 0x14153c72a: add r9, rdi
    r9 = v14377;

    // 0x14153c72d: add r9, rax
    r9 = t260;

    // 0x14153c738: mov rax, qword ptr [rbp - 0x178]
    rax = v10259;

    // 0x14153c746: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v9229;

    // 0x14153c74d: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v9801;

    // 0x14153c754: sub r9, rdi
    r9 = v14430;

    // 0x14153c757: mov rbx, qword ptr [rbp - 0x70]
    rbx = v12971;

    // 0x14153c75f: sub rax, rdi
    rax = v14422;

    // 0x14153c762: add rdi, r9
    rdi = v14444;

    // 0x14153c765: sub rax, r9
    rax = v14448;

    // 0x14153c768: imul rax, r14
    rax = v14464;

    // 0x14153c76c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11694;

    // 0x14153c770: sub rcx, rdi
    rcx = v14476;

    // 0x14153c773: add rdi, rax
    rdi = v14472;

    // 0x14153c77d: add rcx, rdi
    rcx = v14486;

    // 0x14153c788: mov rax, qword ptr [rbp - 0x18]
    rax = v12165;

    // 0x14153c79d: or rax, r13
    rax = v14536;

    // 0x14153c7a0: mov rcx, qword ptr [rbp - 0x190]
    rcx = v9814;

    // 0x14153c7a7: sub rcx, rax
    rcx = v14550;

    // 0x14153c7ae: add rcx, rax
    rcx = v14543;

    // 0x14153c7b9: mov rdi, qword ptr [rbp - 0x198]
    rdi = v9840;

    // 0x14153c7c0: sub rdi, rdx
    rdi = t261;

    // 0x14153c7cd: add rcx, rdi
    rcx = t262;

    // 0x14153c7e1: add rdi, rcx
    rdi = v14605;

    // 0x14153c7ec: mov rax, qword ptr [rbp - 0xb8]
    rax = v10424;

    // 0x14153c7f7: add rax, qword ptr [rbp - 0xb0]
    rax = v10534;

    // 0x14153c806: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v9855;

    // 0x14153c80d: sub rcx, r10
    rcx = t263;

    // 0x14153c814: add rcx, r10
    rcx = v13980;

    // 0x14153c81f: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v9868;

    // 0x14153c826: mov rax, qword ptr [rbp - 0x90]
    rax = v13489;

    // 0x14153c82d: sub rax, rcx
    rax = t264;

    // 0x14153c830: imul rax, r14
    rax = v14698;

    // 0x14153c834: sub rsi, rcx
    rsi = t265;

    // 0x14153c837: add rcx, rax
    rcx = t266;

    // 0x14153c83a: sub rsi, rax
    rsi = t267;

    // 0x14153c847: add rdx, rsi
    rdx = t268;

    // 0x14153c84e: add rdx, rcx
    rdx = v14718;

    // 0x14153c859: mov r10, qword ptr [rbp - 0x50]
    r10 = v9775;

    // 0x14153c85d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v12025;

    // 0x14153c87b: add rcx, qword ptr [rbp - 0x48]
    rcx = t269;

    // 0x14153c87f: mov r8, qword ptr [rbp - 0x30]
    r8 = v12230;

    // 0x14153c887: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11137;

    // 0x14153c88b: sub rsi, rax
    rsi = v14805;

    // 0x14153c89b: mov r9, qword ptr [rbp - 0x38]
    r9 = v12479;

    // 0x14153c89f: imul rdx, r9
    rdx = v14817;

    // 0x14153c8a6: add rcx, rsi
    rcx = t270;

    // 0x14153c8a9: mov r11, qword ptr [rbp - 0x10]
    r11 = v12587;

    // 0x14153c8ad: imul rcx, r11
    rcx = t271;

    // 0x14153c8b1: sub rsi, rcx
    rsi = t272;

    // 0x14153c8b4: mov rdi, rsi
    rdi = v14853;

    // 0x14153c8c1: add rsi, rdi
    rsi = t273;

    // 0x14153c8c4: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v9710;

    // 0x14153c8ce: add rdi, rax
    rdi = v14875;

    // 0x14153c8d4: add rdi, rcx
    rdi = t274;

    // 0x14153c8e1: add rax, rdi
    rax = t275;

    // 0x14153c8e4: imul rsi, rbx
    rsi = v14865;

    // 0x14153c8e8: add rax, rsi
    rax = t276;

    // 0x14153c919: add rcx, rdx
    rcx = v14952;

    // 0x14153c91c: imul rcx, r9
    rcx = v14954;

    // 0x14153c920: mov rdi, r11
    rdi = v14847;

    // 0x14153c923: or rdi, rbx
    rdi = t277;

    // 0x14153c936: imul rsi, rdi
    rsi = t278;

    // 0x14153c93a: sub rdx, rsi
    rdx = t279;

    // 0x14153c947: add rdi, rdx
    rdi = t280;

    // 0x14153c94a: imul rdi, r14
    rdi = v15007;

    // 0x14153c94e: sub rdx, rdi
    rdx = t281;

    // 0x14153c95b: add r8, rdx
    r8 = t282;

    // 0x14153c966: sub rdx, r8
    rdx = v15019;

    // 0x14153c973: add r9, rdx
    r9 = t283;

    // 0x14153c97b: add rax, r10
    rax = v14767;

    // 0x14153c981: add rax, rsi
    rax = t284;

    // 0x14153c984: add rax, rdi
    rax = t285;

    // 0x14153c987: add rax, r8
    rax = v15087;

    // 0x14153c98a: add rax, r9
    rax = v15095;

    // 0x14153c997: add rcx, rax
    rcx = t286;

    // 0x14153c99a: add rcx, qword ptr [rbp - 8]
    rcx = t287;

    // 0x14153c9a5: pop rbp
    rbp = v8926;

    // 0x1403e6a9a: mov rsp, r12
    rsp = v13919;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13776;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14037;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14162;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14224;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14401;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14506;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14564;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14617;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14642;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14675;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14748;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v15161;

    // 0x14014ff7b: mov rax, rcx
    rax = v15155;

    // 0x14014ff88: mov r10, rsi
    r10 = v15289;

    // 0x14014ff8b: imul r10, r8
    r10 = t288;

    // 0x14014ff8f: mov rbx, r10
    rbx = v15297;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t289;

    // 0x14014ff96: mov rcx, r10
    rcx = v15297;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t290;

    // 0x14014ff9d: shr rbx, cl
    rbx = t291;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v15211;

    // 0x14014ffa3: xor rbx, r10
    rbx = t292;

    // 0x14014ffa6: imul rbx, r8
    rbx = t293;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t294;

    // 0x14014ffad: shl rax, 0x30
    rax = t295;

    // 0x14014ffb1: or rax, r9
    rax = t296;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t297;

    // 0x14014ffc9: neg rcx
    rcx = t298;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t299;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t300;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t301;

    // 0x14014fff8: imul rdx, rbx
    rdx = t302;

    // 0x140150003: sub r9, rdx
    r9 = t303;

    // 0x140150006: mov rdx, rax
    rdx = v15353;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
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

    // 0x1403a9f13: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1422716a8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1422716b6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1422716cb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14153b5f1: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14153b609: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x14153b624: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd092f57f4eadb8a6;

    // 0x14153b63e: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2855;

    // 0x14153b645: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2839;

    // 0x14153b65d: lea ecx, [rdx + 8]
    *(bytes<0>*)<sym> = t388;

    // 0x14153b660: and ecx, 0xffffff
    *(bytes<0>*)<sym> = t389;

    // 0x14153b669: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t390;
    *(uint8_t*)0x7fff001fedee = t391;
    *(uint8_t*)0x7fff001feded = t392;
    *(uint8_t*)0x7fff001fedec = t393;
    *(uint8_t*)0x7fff001fedeb = t394;
    *(uint8_t*)0x7fff001fedea = t395;
    *(uint8_t*)0x7fff001fede9 = t396;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x14153b673: cmp ecx, 8
    *(bytes<0>*)<sym> = t397;

    // 0x14153b67a: add esi, edi
    *(bytes<0>*)<sym> = t398;

    // 0x14153b690: test esi, 0xffffff
    *(bytes<0>*)<sym> = t399;

    // 0x14153b69e: mov qword ptr [rbp - 0x1b0], r11
    *(uint64_t*)0x7fff001fec80 = v3005;

    // 0x14153b6a9: and r9d, edi
    *(bytes<0>*)<sym> = t400;

    // 0x14153b6ac: add r9d, r8d
    *(bytes<0>*)<sym> = t401;

    // 0x14153b6d0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3064;

    // 0x14153b6e1: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v2885;

    // 0x14153b78e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf75e6b3e2fbac4b1;

    // 0x14153b795: mov qword ptr [rbp - 0x188], r14
    *(uint64_t*)0x7fff001feca8 = v3295;

    // 0x14153b7b0: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3182;

    // 0x14153b7d9: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3269;

    // 0x14153b7ef: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x28bee82d6162aac1;

    // 0x14153b7f5: mov qword ptr [rbp - 0x170], rbx
    *(uint64_t*)0x7fff001fecc0 = v3416;

    // 0x14153b82b: mov qword ptr [rbp - 0x148], rbx
    *(uint64_t*)0x7fff001fece8 = v3433;

    // 0x14153b835: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v3486;

    // 0x14153b840: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t402;
    *(uint8_t*)0x7fff001fecf6 = t403;
    *(uint8_t*)0x7fff001fecf5 = t404;
    *(uint8_t*)0x7fff001fecf4 = t405;
    *(uint8_t*)0x7fff001fecf3 = t406;
    *(uint8_t*)0x7fff001fecf2 = t407;
    *(uint8_t*)0x7fff001fecf1 = t408;
    *(uint64_t*)0x7fff001fecf0 = v3499;

    // 0x14153b84b: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t409;
    *(uint8_t*)0x7fff001fecde = t410;
    *(uint8_t*)0x7fff001fecdd = t411;
    *(uint8_t*)0x7fff001fecdc = t412;
    *(uint8_t*)0x7fff001fecdb = t413;
    *(uint8_t*)0x7fff001fecda = t414;
    *(uint8_t*)0x7fff001fecd9 = t415;
    *(uint64_t*)0x7fff001fecd8 = v3512;

    // 0x14153b856: mov qword ptr [rbp - 0x160], rbx
    *(uint64_t*)0x7fff001fecd0 = v3525;

    // 0x14153b864: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t416;
    *(uint8_t*)0x7fff001fed6e = t417;
    *(uint8_t*)0x7fff001fed6d = t418;
    *(uint8_t*)0x7fff001fed6c = t419;
    *(uint8_t*)0x7fff001fed6b = t420;
    *(uint8_t*)0x7fff001fed6a = t421;
    *(uint8_t*)0x7fff001fed69 = t422;
    *(uint64_t*)0x7fff001fed68 = v3538;

    // 0x14153b872: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3551;

    // 0x14153b87d: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = t423;
    *(uint8_t*)0x7fff001fecb6 = t424;
    *(uint8_t*)0x7fff001fecb5 = t425;
    *(uint8_t*)0x7fff001fecb4 = t426;
    *(uint8_t*)0x7fff001fecb3 = t427;
    *(uint8_t*)0x7fff001fecb2 = t428;
    *(uint8_t*)0x7fff001fecb1 = t429;
    *(uint64_t*)0x7fff001fecb0 = v3564;

    // 0x14153b88b: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3577;

    // 0x14153b899: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = t430;
    *(uint8_t*)0x7fff001feca6 = t431;
    *(uint8_t*)0x7fff001feca5 = t432;
    *(uint8_t*)0x7fff001feca4 = t433;
    *(uint8_t*)0x7fff001feca3 = t434;
    *(uint8_t*)0x7fff001feca2 = t435;
    *(uint8_t*)0x7fff001feca1 = t436;
    *(uint64_t*)0x7fff001feca0 = v3590;

    // 0x14153b8a7: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t437;
    *(uint8_t*)0x7fff001fecfe = t438;
    *(uint8_t*)0x7fff001fecfd = t439;
    *(uint8_t*)0x7fff001fecfc = t440;
    *(uint8_t*)0x7fff001fecfb = t441;
    *(uint8_t*)0x7fff001fecfa = t442;
    *(uint8_t*)0x7fff001fecf9 = t443;
    *(uint64_t*)0x7fff001fecf8 = v3603;

    // 0x14153b8b5: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = t444;
    *(uint8_t*)0x7fff001fec9e = t445;
    *(uint8_t*)0x7fff001fec9d = t446;
    *(uint8_t*)0x7fff001fec9c = t447;
    *(uint8_t*)0x7fff001fec9b = t448;
    *(uint8_t*)0x7fff001fec9a = t449;
    *(uint8_t*)0x7fff001fec99 = t450;
    *(uint64_t*)0x7fff001fec98 = v3616;

    // 0x14153b8ca: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = t451;
    *(uint8_t*)0x7fff001fec96 = t452;
    *(uint8_t*)0x7fff001fec95 = t453;
    *(uint8_t*)0x7fff001fec94 = t454;
    *(uint8_t*)0x7fff001fec93 = t455;
    *(uint8_t*)0x7fff001fec92 = t456;
    *(uint8_t*)0x7fff001fec91 = t457;
    *(uint64_t*)0x7fff001fec90 = v3631;

    // 0x14153b8d8: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = t458;
    *(uint8_t*)0x7fff001fec8e = t459;
    *(uint8_t*)0x7fff001fec8d = t460;
    *(uint8_t*)0x7fff001fec8c = t461;
    *(uint8_t*)0x7fff001fec8b = t462;
    *(uint8_t*)0x7fff001fec8a = t463;
    *(uint8_t*)0x7fff001fec89 = t464;
    *(uint64_t*)0x7fff001fec88 = v3644;

    // 0x14153b8eb: mov dword ptr [rcx + rax], r13d
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x0 = 0x1;

    // 0x14153b90f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa213b3efe22648ec;

    // 0x14153b915: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3719;

    // 0x14153b944: cmp r10, rax
    *(bytes<0>*)<sym> = 0x98b9168938cb4b08;

    // 0x14153b94a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3775;

    // 0x14153b95a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa0c1e529f0276ff0;

    // 0x14153b963: mov dword ptr [rsi + r8], r9d
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x6;
    *(uint32_t*)0x8 = 0x6;

    // 0x14153b973: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa0c1e529f0276fef;

    // 0x14153b97c: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v3833;

    // 0x14153b9e7: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001fed57 = t465;
    *(uint8_t*)0x7fff001fed56 = t466;
    *(uint8_t*)0x7fff001fed55 = t467;
    *(uint8_t*)0x7fff001fed54 = t468;
    *(uint8_t*)0x7fff001fed53 = t469;
    *(uint8_t*)0x7fff001fed52 = t470;
    *(uint8_t*)0x7fff001fed51 = t471;
    *(uint64_t*)0x7fff001fed50 = v3946;

    // 0x14153ba08: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3978;

    // 0x14153ba43: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v4035;

    // 0x14153ba64: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4058;

    // 0x14153ba68: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3807;

    // 0x14153ba73: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4106;

    // 0x14153baa4: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4162;

    // 0x14153bac5: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t472;
    *(uint8_t*)0x7fff001fed7e = t473;
    *(uint8_t*)0x7fff001fed7d = t474;
    *(uint8_t*)0x7fff001fed7c = t475;
    *(uint8_t*)0x7fff001fed7b = t476;
    *(uint8_t*)0x7fff001fed7a = t477;
    *(uint8_t*)0x7fff001fed79 = t478;
    *(uint64_t*)0x7fff001fed78 = v4200;

    // 0x14153bb14: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4289;

    // 0x14153bb25: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4310;

    // 0x14153bba8: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v4448;

    // 0x14153bbb9: mov qword ptr [rbp - 0xf8], r15
    *(uint64_t*)0x7fff001fed38 = v4481;

    // 0x14153bbcd: mov qword ptr [rbp - 0x120], rbx
    *(uint64_t*)0x7fff001fed10 = v4514;

    // 0x14153bbdb: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v4537;

    // 0x14153bbe9: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4564;

    // 0x14153bbf1: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4579;

    // 0x14153bbfc: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v4594;

    // 0x14153bc07: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v4609;

    // 0x14153bc4e: add qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4682;

    // 0x14153bc55: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4701;

    // 0x14153bc61: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4724;

    // 0x14153bca0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4794;

    // 0x14153bcb9: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4817;

    // 0x14153bcc8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4838;

    // 0x14153bcd3: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4857;

    // 0x14153bcdb: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v4876;

    // 0x14153bcef: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4893;

    // 0x14153bcfa: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4913;

    // 0x14153bd13: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4945;

    // 0x14153bd7b: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153bd83: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153bda9: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153bdbb: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153bdff: cmp qword ptr [rbp - 0x20], r12
    *(bytes<0>*)<sym> = v4945;

    // 0x14153be07: cmp rdi, r12
    *(bytes<0>*)<sym> = v4998;

    // 0x14153be22: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153be31: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153be5e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5470;

    // 0x14153be96: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5542;

    // 0x14153bf76: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v5801;

    // 0x14153bfca: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1aa741c5cab05cd4;

    // 0x14153bfd9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t479;
    *(uint8_t*)0x7fff001fedce = t480;
    *(uint8_t*)0x7fff001fedcd = t481;
    *(uint8_t*)0x7fff001fedcc = t482;
    *(uint8_t*)0x7fff001fedcb = t483;
    *(uint8_t*)0x7fff001fedca = t484;
    *(uint8_t*)0x7fff001fedc9 = t485;
    *(uint64_t*)0x7fff001fedc8 = v5924;

    // 0x14153c02d: mov qword ptr [r11 + rcx], rbx
    *(uint64_t*)0x7fff001fed50 = v5993;

    // 0x14153c037: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6006;

    // 0x14153c10e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6255;

    // 0x14153c160: mov qword ptr [rcx + r11], r13
    *(uint64_t*)0x7fff001fed50 = v6349;

    // 0x14153c167: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v6362;

    // 0x14153c175: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t486;
    *(uint8_t*)0x7fff001fedee = t487;
    *(uint8_t*)0x7fff001feded = t488;
    *(uint8_t*)0x7fff001fedec = t489;
    *(uint8_t*)0x7fff001fedeb = t490;
    *(uint8_t*)0x7fff001fedea = t491;
    *(uint8_t*)0x7fff001fede9 = t492;
    *(uint64_t*)0x7fff001fede8 = v6391;

    // 0x14153c208: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t493;
    *(uint8_t*)0x7fff001fee1e = t494;
    *(uint8_t*)0x7fff001fee1d = t495;
    *(uint8_t*)0x7fff001fee1c = t496;
    *(uint8_t*)0x7fff001fee1b = t497;
    *(uint8_t*)0x7fff001fee1a = t498;
    *(uint8_t*)0x7fff001fee19 = t499;
    *(uint64_t*)0x7fff001fee18 = v5941;

    // 0x14153c269: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t500;
    *(uint8_t*)0x7fff001fedde = t501;
    *(uint8_t*)0x7fff001feddd = t502;
    *(uint8_t*)0x7fff001feddc = t503;
    *(uint8_t*)0x7fff001feddb = t504;
    *(uint8_t*)0x7fff001fedda = t505;
    *(uint8_t*)0x7fff001fedd9 = t506;
    *(uint64_t*)0x7fff001fedd8 = v6685;

    // 0x14153c293: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6746;

    // 0x14153c2ad: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6779;

    // 0x14153c2ca: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6817;

    // 0x14153c42d: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v7217;

    // 0x14153c449: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v7247;

    // 0x14153c45f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7264;

    // 0x14153c4d5: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v7281;

    // 0x14153c4e0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7443;

    // 0x14153c55e: shl r13d, 0xb
    *(bytes<0>*)<sym> = t507;

    // 0x14153c565: and ebx, r11d
    *(bytes<0>*)<sym> = t508;

    // 0x14153c56e: cmp rdx, r10
    *(bytes<0>*)<sym> = t509;

    // 0x14153c58a: mov qword ptr [r12 + rcx], r14
    *(uint8_t*)0x7fff001fed57 = 0x8b;
    *(uint8_t*)0x7fff001fed56 = 0x2c;
    *(uint8_t*)0x7fff001fed55 = 0xec;
    *(uint8_t*)0x7fff001fed54 = 0xc0;
    *(uint64_t*)0x7fff001fed50 = v7650;

    // 0x14153c58e: add r13d, r11d
    *(bytes<0>*)<sym> = t510;

    // 0x14153c591: sub r13d, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x14153c597: and r11d, 0x4c40804
    *(bytes<0>*)<sym> = t512;

    // 0x14153c59e: cmp r10, rsi
    *(bytes<0>*)<sym> = t513;

    // 0x14153c5ac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7701;

    // 0x14153c5b0: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t514;
    *(uint8_t*)0x7fff001fee4e = t515;
    *(uint8_t*)0x7fff001fee4d = t516;
    *(uint8_t*)0x7fff001fee4c = t517;
    *(uint8_t*)0x7fff001fee4b = t518;
    *(uint8_t*)0x7fff001fee4a = t519;
    *(uint8_t*)0x7fff001fee49 = t520;
    *(uint64_t*)0x7fff001fee48 = v7551;

    // 0x14153c5b5: lea esi, [r15 + r11*2]
    *(bytes<0>*)<sym> = t521;

    // 0x14153c5bc: adc r10d, 0
    *(bytes<0>*)<sym> = t522;

    // 0x14153c5c0: sub r10d, esi
    *(bytes<0>*)<sym> = t523;

    // 0x14153c5c3: add r10d, 0x4c40804
    *(bytes<0>*)<sym> = t524;

    // 0x14153c5ff: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t525;
    *(uint8_t*)0x7fff001fee76 = t526;
    *(uint8_t*)0x7fff001fee75 = t527;
    *(uint8_t*)0x7fff001fee74 = t528;
    *(uint8_t*)0x7fff001fee73 = t529;
    *(uint8_t*)0x7fff001fee72 = t530;
    *(uint8_t*)0x7fff001fee71 = t531;
    *(uint64_t*)0x7fff001fee70 = v7821;

    // 0x14153c62a: cmp qword ptr [rbp - 0x58], 0
    *(bytes<0>*)<sym> = v6685;

    // 0x14153c636: and eax, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x14153c66e: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t533;
    *(uint8_t*)0x7fff001fee8e = t534;
    *(uint8_t*)0x7fff001fee8d = t535;
    *(uint8_t*)0x7fff001fee8c = t536;
    *(uint8_t*)0x7fff001fee8b = t537;
    *(uint8_t*)0x7fff001fee8a = t538;
    *(uint8_t*)0x7fff001fee89 = t539;
    *(uint64_t*)0x7fff001fee88 = v7947;

    // 0x14153c6ab: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t540;
    *(uint8_t*)0x7fff001feece = t541;
    *(uint8_t*)0x7fff001feecd = t542;
    *(uint8_t*)0x7fff001feecc = t543;
    *(uint8_t*)0x7fff001feecb = t544;
    *(uint8_t*)0x7fff001feeca = t545;
    *(uint8_t*)0x7fff001feec9 = t546;
    *(uint64_t*)0x7fff001feec8 = v8009;

    // 0x14153c730: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t547;
    *(uint8_t*)0x7fff001fef2e = t548;
    *(uint8_t*)0x7fff001fef2d = t549;
    *(uint8_t*)0x7fff001fef2c = t550;
    *(uint8_t*)0x7fff001fef2b = t551;
    *(uint8_t*)0x7fff001fef2a = t552;
    *(uint8_t*)0x7fff001fef29 = t553;
    *(uint64_t*)0x7fff001fef28 = v8186;

    // 0x14153c780: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v8291;

    // 0x14153c7b1: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t554;
    *(uint8_t*)0x7fff001fef3e = t555;
    *(uint8_t*)0x7fff001fef3d = t556;
    *(uint8_t*)0x7fff001fef3c = t557;
    *(uint8_t*)0x7fff001fef3b = t558;
    *(uint8_t*)0x7fff001fef3a = t559;
    *(uint8_t*)0x7fff001fef39 = t560;
    *(uint64_t*)0x7fff001fef38 = v8349;

    // 0x14153c7e4: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t561;
    *(uint8_t*)0x7fff001fef66 = t562;
    *(uint8_t*)0x7fff001fef65 = t563;
    *(uint8_t*)0x7fff001fef64 = t564;
    *(uint8_t*)0x7fff001fef63 = t565;
    *(uint8_t*)0x7fff001fef62 = t566;
    *(uint8_t*)0x7fff001fef61 = t567;
    *(uint64_t*)0x7fff001fef60 = v8402;

    // 0x14153c7fe: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t568;
    *(uint8_t*)0x7fff001fef96 = t569;
    *(uint8_t*)0x7fff001fef95 = t570;
    *(uint8_t*)0x7fff001fef94 = t571;
    *(uint8_t*)0x7fff001fef93 = t572;
    *(uint8_t*)0x7fff001fef92 = t573;
    *(uint8_t*)0x7fff001fef91 = t574;
    *(uint64_t*)0x7fff001fef90 = v8427;

    // 0x14153c817: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t575;
    *(uint8_t*)0x7fff001fef9e = t576;
    *(uint8_t*)0x7fff001fef9d = t577;
    *(uint8_t*)0x7fff001fef9c = t578;
    *(uint8_t*)0x7fff001fef9b = t579;
    *(uint8_t*)0x7fff001fef9a = t580;
    *(uint8_t*)0x7fff001fef99 = t581;
    *(uint64_t*)0x7fff001fef98 = v8460;

    // 0x14153c851: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t582;
    *(uint8_t*)0x7fff001fefb6 = t583;
    *(uint8_t*)0x7fff001fefb5 = t584;
    *(uint8_t*)0x7fff001fefb4 = t585;
    *(uint8_t*)0x7fff001fefb3 = t586;
    *(uint8_t*)0x7fff001fefb2 = t587;
    *(uint8_t*)0x7fff001fefb1 = t588;
    *(uint64_t*)0x7fff001fefb0 = v8533;

    // 0x14153c8eb: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8706;

    // 0x140409475: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8928;

    // 0x141bc7442: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8947;

    // 0x141bc7453: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8968;

    // 0x14153b5f1: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x43;
    *(uint8_t*)0x7fff001fee31 = 0x50;
    *(uint64_t*)0x7fff001fee30 = v8926;

    // 0x14153b609: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v9031;

    // 0x14153b624: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x33c0083c6875c03a;

    // 0x14153b63e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t589;
    *(uint8_t*)0x7fff001fee2e = t590;
    *(uint8_t*)0x7fff001fee2d = t591;
    *(uint8_t*)0x7fff001fee2c = t592;
    *(uint8_t*)0x7fff001fee2b = t593;
    *(uint8_t*)0x7fff001fee2a = t594;
    *(uint8_t*)0x7fff001fee29 = t595;
    *(uint64_t*)0x7fff001fee28 = v9079;

    // 0x14153b645: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v9063;

    // 0x14153b65a: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x447f795;

    // 0x14153b65d: lea ecx, [rdx + 8]
    *(bytes<0>*)<sym> = t596;

    // 0x14153b660: and ecx, 0xffffff
    *(bytes<0>*)<sym> = t597;

    // 0x14153b669: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t598;
    *(uint8_t*)0x7fff001fedee = t599;
    *(uint8_t*)0x7fff001feded = t600;
    *(uint8_t*)0x7fff001fedec = t601;
    *(uint8_t*)0x7fff001fedeb = t602;
    *(uint8_t*)0x7fff001fedea = t603;
    *(uint8_t*)0x7fff001fede9 = t604;
    *(uint64_t*)0x7fff001fede8 = v9029;

    // 0x14153b673: cmp ecx, 8
    *(bytes<0>*)<sym> = t605;

    // 0x14153b67a: add esi, edi
    *(bytes<0>*)<sym> = t606;

    // 0x14153b690: test esi, 0xffffff
    *(bytes<0>*)<sym> = t607;

    // 0x14153b69e: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9229;

    // 0x14153b6a9: and r9d, edi
    *(bytes<0>*)<sym> = t608;

    // 0x14153b6ac: add r9d, r8d
    *(bytes<0>*)<sym> = t609;

    // 0x14153b6d0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9288;

    // 0x14153b6e1: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x82;
    *(uint8_t*)0x7fff001fed8e = 0xc;
    *(uint8_t*)0x7fff001fed8d = 0x57;
    *(uint8_t*)0x7fff001fed8c = 0x60;
    *(uint8_t*)0x7fff001fed8b = 0x3c;
    *(uint8_t*)0x7fff001fed8a = 0xe8;
    *(uint8_t*)0x7fff001fed89 = 0xa;
    *(uint64_t*)0x7fff001fed88 = v9109;

    // 0x14153b78e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153b795: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v9519;

    // 0x14153b7b0: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v9406;

    // 0x14153b7d9: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v9493;

    // 0x14153b7ef: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153b7f5: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9640;

    // 0x14153b82b: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v9657;

    // 0x14153b835: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x27;
    *(uint8_t*)0x7fff001fed66 = 0x66;
    *(uint8_t*)0x7fff001fed65 = 0x24;
    *(uint8_t*)0x7fff001fed64 = 0x3c;
    *(uint8_t*)0x7fff001fed63 = 0x45;
    *(uint8_t*)0x7fff001fed62 = 0xad;
    *(uint8_t*)0x7fff001fed61 = 0x3f;
    *(uint64_t*)0x7fff001fed60 = v9710;

    // 0x14153b840: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t610;
    *(uint8_t*)0x7fff001fecf6 = t611;
    *(uint8_t*)0x7fff001fecf5 = t612;
    *(uint8_t*)0x7fff001fecf4 = t613;
    *(uint8_t*)0x7fff001fecf3 = t614;
    *(uint8_t*)0x7fff001fecf2 = t615;
    *(uint8_t*)0x7fff001fecf1 = t616;
    *(uint64_t*)0x7fff001fecf0 = v9723;

    // 0x14153b84b: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t617;
    *(uint8_t*)0x7fff001fecde = t618;
    *(uint8_t*)0x7fff001fecdd = t619;
    *(uint8_t*)0x7fff001fecdc = t620;
    *(uint8_t*)0x7fff001fecdb = t621;
    *(uint8_t*)0x7fff001fecda = t622;
    *(uint8_t*)0x7fff001fecd9 = t623;
    *(uint64_t*)0x7fff001fecd8 = v9736;

    // 0x14153b856: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = t624;
    *(uint8_t*)0x7fff001fecd6 = t625;
    *(uint8_t*)0x7fff001fecd5 = t626;
    *(uint8_t*)0x7fff001fecd4 = t627;
    *(uint8_t*)0x7fff001fecd3 = t628;
    *(uint8_t*)0x7fff001fecd2 = t629;
    *(uint8_t*)0x7fff001fecd1 = t630;
    *(uint64_t*)0x7fff001fecd0 = v9749;

    // 0x14153b864: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t631;
    *(uint8_t*)0x7fff001fed6e = t632;
    *(uint8_t*)0x7fff001fed6d = t633;
    *(uint8_t*)0x7fff001fed6c = t634;
    *(uint8_t*)0x7fff001fed6b = t635;
    *(uint8_t*)0x7fff001fed6a = t636;
    *(uint8_t*)0x7fff001fed69 = t637;
    *(uint64_t*)0x7fff001fed68 = v9762;

    // 0x14153b872: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v9775;

    // 0x14153b87d: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = t638;
    *(uint8_t*)0x7fff001fecb6 = t639;
    *(uint8_t*)0x7fff001fecb5 = t640;
    *(uint8_t*)0x7fff001fecb4 = t641;
    *(uint8_t*)0x7fff001fecb3 = t642;
    *(uint8_t*)0x7fff001fecb2 = t643;
    *(uint8_t*)0x7fff001fecb1 = t644;
    *(uint64_t*)0x7fff001fecb0 = v9788;

    // 0x14153b88b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9801;

    // 0x14153b899: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = t645;
    *(uint8_t*)0x7fff001feca6 = t646;
    *(uint8_t*)0x7fff001feca5 = t647;
    *(uint8_t*)0x7fff001feca4 = t648;
    *(uint8_t*)0x7fff001feca3 = t649;
    *(uint8_t*)0x7fff001feca2 = t650;
    *(uint8_t*)0x7fff001feca1 = t651;
    *(uint64_t*)0x7fff001feca0 = v9814;

    // 0x14153b8a7: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = t652;
    *(uint8_t*)0x7fff001fecfe = t653;
    *(uint8_t*)0x7fff001fecfd = t654;
    *(uint8_t*)0x7fff001fecfc = t655;
    *(uint8_t*)0x7fff001fecfb = t656;
    *(uint8_t*)0x7fff001fecfa = t657;
    *(uint8_t*)0x7fff001fecf9 = t658;
    *(uint64_t*)0x7fff001fecf8 = v9827;

    // 0x14153b8b5: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = t659;
    *(uint8_t*)0x7fff001fec9e = t660;
    *(uint8_t*)0x7fff001fec9d = t661;
    *(uint8_t*)0x7fff001fec9c = t662;
    *(uint8_t*)0x7fff001fec9b = t663;
    *(uint8_t*)0x7fff001fec9a = t664;
    *(uint8_t*)0x7fff001fec99 = t665;
    *(uint64_t*)0x7fff001fec98 = v9840;

    // 0x14153b8ca: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = t666;
    *(uint8_t*)0x7fff001fec96 = t667;
    *(uint8_t*)0x7fff001fec95 = t668;
    *(uint8_t*)0x7fff001fec94 = t669;
    *(uint8_t*)0x7fff001fec93 = t670;
    *(uint8_t*)0x7fff001fec92 = t671;
    *(uint8_t*)0x7fff001fec91 = t672;
    *(uint64_t*)0x7fff001fec90 = v9855;

    // 0x14153b8d8: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = t673;
    *(uint8_t*)0x7fff001fec8e = t674;
    *(uint8_t*)0x7fff001fec8d = t675;
    *(uint8_t*)0x7fff001fec8c = t676;
    *(uint8_t*)0x7fff001fec8b = t677;
    *(uint8_t*)0x7fff001fec8a = t678;
    *(uint8_t*)0x7fff001fec89 = t679;
    *(uint64_t*)0x7fff001fec88 = v9868;

    // 0x14153b8f2: mov dword ptr [rbp - 0x88], r10d
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x14153b90f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153b915: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9943;

    // 0x14153b924: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x14153b944: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfbe629465293529c;

    // 0x14153b94a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v9999;

    // 0x14153b95a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3eef7e709ef7784;

    // 0x14153b963: mov dword ptr [rsi + r8], r9d
    *(uint8_t*)0x7fff001fed53 = 0x13;
    *(uint8_t*)0x7fff001fed52 = 0xc7;
    *(uint8_t*)0x7fff001fed51 = 0xf6;
    *(uint32_t*)0x7fff001fed50 = 0x13c7f67a;

    // 0x14153b973: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3eef7e709ef7783;

    // 0x14153b97c: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10057;

    // 0x14153b9a8: mov byte ptr [rax + rdx], bl
    *(uint8_t*)0x7fff001ff03f = t680;
    *(uint8_t*)0x7fff001ff03f = t680;

    // 0x14153b9e7: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff06f = t681;
    *(uint8_t*)0x7fff001ff06e = t682;
    *(uint8_t*)0x7fff001ff06d = t683;
    *(uint8_t*)0x7fff001ff06c = t684;
    *(uint8_t*)0x7fff001ff06b = t685;
    *(uint8_t*)0x7fff001ff06a = t686;
    *(uint8_t*)0x7fff001ff069 = t687;
    *(uint64_t*)0x7fff001ff068 = v10170;

    // 0x14153ba08: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v10202;

    // 0x14153ba43: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10259;

    // 0x14153ba64: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v10282;

    // 0x14153ba68: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v10031;

    // 0x14153ba73: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10330;

    // 0x14153baa4: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10386;

    // 0x14153bac5: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t688;
    *(uint8_t*)0x7fff001fed7e = t689;
    *(uint8_t*)0x7fff001fed7d = t690;
    *(uint8_t*)0x7fff001fed7c = t691;
    *(uint8_t*)0x7fff001fed7b = t692;
    *(uint8_t*)0x7fff001fed7a = t693;
    *(uint8_t*)0x7fff001fed79 = t694;
    *(uint64_t*)0x7fff001fed78 = v10424;

    // 0x14153bb14: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v10513;

    // 0x14153bb25: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10534;

    // 0x14153bba8: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v10672;

    // 0x14153bbb9: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf1;
    *(uint64_t*)0x7fff001fed38 = v10705;

    // 0x14153bbcd: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x33;
    *(uint8_t*)0x7fff001fed11 = 0x73;
    *(uint64_t*)0x7fff001fed10 = v10738;

    // 0x14153bbdb: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x33;
    *(uint8_t*)0x7fff001fed19 = 0x73;
    *(uint64_t*)0x7fff001fed18 = v10761;

    // 0x14153bbe9: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v10788;

    // 0x14153bbf1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10803;

    // 0x14153bbfc: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10818;

    // 0x14153bc07: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10833;

    // 0x14153bc55: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v10925;

    // 0x14153bc61: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v10948;

    // 0x14153bca0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11018;

    // 0x14153bcb9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11041;

    // 0x14153bcc8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11062;

    // 0x14153bcd3: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v11081;

    // 0x14153bcdb: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11100;

    // 0x14153bcef: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v11117;

    // 0x14153bcfa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xff;
    *(uint8_t*)0x7fff001fee0c = 0xfe;
    *(uint8_t*)0x7fff001fee0b = 0xbf;
    *(uint8_t*)0x7fff001fee0a = 0xff;
    *(uint8_t*)0x7fff001fee09 = 0xc2;
    *(uint64_t*)0x7fff001fee08 = v11137;

    // 0x14153bd13: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11169;

    // 0x14153bd7b: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153bd83: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153bda9: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153bdbb: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153bdff: cmp qword ptr [rbp - 0x20], r12
    *(bytes<0>*)<sym> = v11169;

    // 0x14153be07: cmp rdi, r12
    *(bytes<0>*)<sym> = v11222;

    // 0x14153be22: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153be31: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153be5e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x92;
    *(uint8_t*)0x7fff001fee16 = 0x3a;
    *(uint8_t*)0x7fff001fee15 = 0xce;
    *(uint8_t*)0x7fff001fee14 = 0x79;
    *(uint8_t*)0x7fff001fee13 = 0x2e;
    *(uint8_t*)0x7fff001fee12 = 0xcd;
    *(uint8_t*)0x7fff001fee11 = 0xb7;
    *(uint64_t*)0x7fff001fee10 = v11694;

    // 0x14153be96: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x14;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v11766;

    // 0x14153bf76: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xd1;
    *(uint8_t*)0x7fff001fedbe = 0x32;
    *(uint8_t*)0x7fff001fedbd = 0x6d;
    *(uint8_t*)0x7fff001fedbc = 0xab;
    *(uint8_t*)0x7fff001fedbb = 0x6e;
    *(uint8_t*)0x7fff001fedba = 0x52;
    *(uint8_t*)0x7fff001fedb9 = 0xde;
    *(uint64_t*)0x7fff001fedb8 = v12025;

    // 0x14153bfca: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1aa741c5cab05cd4;

    // 0x14153bfd9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12148;

    // 0x14153c02d: mov qword ptr [r11 + rcx], rbx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v12217;

    // 0x14153c037: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12230;

    // 0x14153c10e: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12479;

    // 0x14153c160: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v12573;

    // 0x14153c164: and ebx, r8d
    *(bytes<0>*)<sym> = t695;

    // 0x14153c167: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t696;
    *(uint8_t*)0x7fff001fee26 = t697;
    *(uint8_t*)0x7fff001fee25 = t698;
    *(uint8_t*)0x7fff001fee24 = t699;
    *(uint8_t*)0x7fff001fee23 = t700;
    *(uint8_t*)0x7fff001fee22 = t701;
    *(uint8_t*)0x7fff001fee21 = t702;
    *(uint64_t*)0x7fff001fee20 = v12587;

    // 0x14153c175: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t703;
    *(uint8_t*)0x7fff001fedee = t704;
    *(uint8_t*)0x7fff001feded = t705;
    *(uint8_t*)0x7fff001fedec = t706;
    *(uint8_t*)0x7fff001fedeb = t707;
    *(uint8_t*)0x7fff001fedea = t708;
    *(uint8_t*)0x7fff001fede9 = t709;
    *(uint64_t*)0x7fff001fede8 = v12616;

    // 0x14153c208: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12165;

    // 0x14153c269: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x37;
    *(uint8_t*)0x7fff001fedde = 0x87;
    *(uint8_t*)0x7fff001feddd = 0x75;
    *(uint8_t*)0x7fff001feddc = 0x6b;
    *(uint8_t*)0x7fff001feddb = 0xef;
    *(uint8_t*)0x7fff001fedda = 0x3f;
    *(uint8_t*)0x7fff001fedd9 = 0xf4;
    *(uint64_t*)0x7fff001fedd8 = v12910;

    // 0x14153c293: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v12971;

    // 0x14153c2ad: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13004;

    // 0x14153c2ca: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13042;

    // 0x14153c42d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13442;

    // 0x14153c449: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13472;

    // 0x14153c45f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13489;

    // 0x14153c4d5: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13506;

    // 0x14153c4e0: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t710;
    *(uint8_t*)0x7fff001fee2e = t711;
    *(uint8_t*)0x7fff001fee2d = t712;
    *(uint8_t*)0x7fff001fee2c = t713;
    *(uint8_t*)0x7fff001fee2b = t714;
    *(uint8_t*)0x7fff001fee2a = t715;
    *(uint8_t*)0x7fff001fee29 = t716;
    *(uint64_t*)0x7fff001fee28 = v13668;

    // 0x14153c56e: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153c58a: mov qword ptr [r12 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13873;

    // 0x14153c59e: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14153c5ac: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t717;
    *(uint8_t*)0x7fff001fee46 = t718;
    *(uint8_t*)0x7fff001fee45 = t719;
    *(uint8_t*)0x7fff001fee44 = t720;
    *(uint8_t*)0x7fff001fee43 = t721;
    *(uint8_t*)0x7fff001fee42 = t722;
    *(uint8_t*)0x7fff001fee41 = t723;
    *(uint64_t*)0x7fff001fee40 = v13921;

    // 0x14153c5b0: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t724;
    *(uint8_t*)0x7fff001fee4e = t725;
    *(uint8_t*)0x7fff001fee4d = t726;
    *(uint8_t*)0x7fff001fee4c = t727;
    *(uint8_t*)0x7fff001fee4b = t728;
    *(uint8_t*)0x7fff001fee4a = t729;
    *(uint8_t*)0x7fff001fee49 = t730;
    *(uint64_t*)0x7fff001fee48 = v13776;

    // 0x14153c5ff: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t731;
    *(uint8_t*)0x7fff001fee76 = t732;
    *(uint8_t*)0x7fff001fee75 = t733;
    *(uint8_t*)0x7fff001fee74 = t734;
    *(uint8_t*)0x7fff001fee73 = t735;
    *(uint8_t*)0x7fff001fee72 = t736;
    *(uint8_t*)0x7fff001fee71 = t737;
    *(uint64_t*)0x7fff001fee70 = v14037;

    // 0x14153c62a: cmp qword ptr [rbp - 0x58], 0
    *(bytes<0>*)<sym> = v12910;

    // 0x14153c66e: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x93;
    *(uint8_t*)0x7fff001fee8e = 0x8f;
    *(uint8_t*)0x7fff001fee8d = 0xf5;
    *(uint8_t*)0x7fff001fee8c = 0x1f;
    *(uint8_t*)0x7fff001fee8b = 0x43;
    *(uint8_t*)0x7fff001fee8a = 0xae;
    *(uint8_t*)0x7fff001fee89 = 0xeb;
    *(uint64_t*)0x7fff001fee88 = v14162;

    // 0x14153c6ab: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0xff;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0xff;
    *(uint8_t*)0x7fff001feeca = 0xff;
    *(uint8_t*)0x7fff001feec9 = 0xff;
    *(uint64_t*)0x7fff001feec8 = v14224;

    // 0x14153c730: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t738;
    *(uint8_t*)0x7fff001fef2e = t739;
    *(uint8_t*)0x7fff001fef2d = t740;
    *(uint8_t*)0x7fff001fef2c = t741;
    *(uint8_t*)0x7fff001fef2b = t742;
    *(uint8_t*)0x7fff001fef2a = t743;
    *(uint8_t*)0x7fff001fef29 = t744;
    *(uint64_t*)0x7fff001fef28 = v14401;

    // 0x14153c780: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf0;
    *(uint64_t*)0x7fff001fef30 = v14506;

    // 0x14153c7b1: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v14564;

    // 0x14153c7e4: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = 0x94;
    *(uint8_t*)0x7fff001fef66 = 0x4e;
    *(uint8_t*)0x7fff001fef65 = 0x5b;
    *(uint8_t*)0x7fff001fef64 = 0xa4;
    *(uint8_t*)0x7fff001fef63 = 0x7c;
    *(uint8_t*)0x7fff001fef62 = 0xee;
    *(uint8_t*)0x7fff001fef61 = 0x46;
    *(uint64_t*)0x7fff001fef60 = v14617;

    // 0x14153c7fe: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v14642;

    // 0x14153c817: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x4c;
    *(uint8_t*)0x7fff001fef9e = 0x40;
    *(uint8_t*)0x7fff001fef9d = 0x80;
    *(uint8_t*)0x7fff001fef9c = 0x44;
    *(uint8_t*)0x7fff001fef9b = 0xe1;
    *(uint8_t*)0x7fff001fef9a = 0x44;
    *(uint8_t*)0x7fff001fef99 = 0x1d;
    *(uint64_t*)0x7fff001fef98 = v14675;

    // 0x14153c851: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t745;
    *(uint8_t*)0x7fff001fefb6 = t746;
    *(uint8_t*)0x7fff001fefb5 = t747;
    *(uint8_t*)0x7fff001fefb4 = t748;
    *(uint8_t*)0x7fff001fefb3 = t749;
    *(uint8_t*)0x7fff001fefb2 = t750;
    *(uint8_t*)0x7fff001fefb1 = t751;
    *(uint64_t*)0x7fff001fefb0 = v14748;

    // 0x14153c8eb: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v14921;

    // 0x1403e6a9d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x6a;
    *(uint64_t*)0x7fff001fee38 = 0x1403e6aa2;

    // 0x1403e6aaa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x6a;
    *(uint64_t*)0x7fff001feff8 = 0x1403e6aae;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t759;
    *(uint8_t*)0x7fff001feff6 = t760;
    *(uint8_t*)0x7fff001feff5 = t761;
    *(uint8_t*)0x7fff001feff4 = t762;
    *(uint8_t*)0x7fff001feff3 = t763;
    *(uint8_t*)0x7fff001feff2 = t764;
    *(uint8_t*)0x7fff001feff1 = t765;
    *(uint64_t*)0x7fff001feff0 = v15167;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0xff;
    *(uint8_t*)0x7fff001fefec = 0xff;
    *(uint8_t*)0x7fff001fefeb = 0xff;
    *(uint8_t*)0x7fff001fefea = 0xff;
    *(uint8_t*)0x7fff001fefe9 = 0xff;
    *(uint64_t*)0x7fff001fefe8 = v15175;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x4c;
    *(uint8_t*)0x7fff001fefe6 = 0x40;
    *(uint8_t*)0x7fff001fefe5 = 0x80;
    *(uint8_t*)0x7fff001fefe4 = 0x44;
    *(uint8_t*)0x7fff001fefe3 = 0xe1;
    *(uint8_t*)0x7fff001fefe2 = 0x44;
    *(uint8_t*)0x7fff001fefe1 = 0x1d;
    *(uint64_t*)0x7fff001fefe0 = v15207;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v15205;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x86d48fb2092b394c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x86d48fb2092b394e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x86d48fb2092b3950: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x86d48fb2092b3952: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x86d48fb2092b3954: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x86d48fb2092b3956: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x86d48fb2092b3958: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x86d48fb2092b395a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x86d48fb2092b395c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x86d48fb2092b395e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x86d48fb2092b3960: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x86d48fb2092b3962: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x86d48fb2092b3964: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x86d48fb2092b3966: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x86d48fb2092b3968: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x86d48fb2092b396a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x86d48fb2092b396c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x86d48fb2092b396e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x86d48fb2092b3970: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x86d48fb2092b3972: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x86d48fb2092b3974: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x86d48fb2092b3976: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x86d48fb2092b3978: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x86d48fb2092b397a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x86d48fb2092b397c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x86d48fb2092b397e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x86d48fb2092b3980: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x86d48fb2092b3982: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x86d48fb2092b3984: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x86d48fb2092b3986: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x86d48fb2092b3988: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x86d48fb2092b398a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x86d48fb2092b398c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x86d48fb2092b398e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x86d48fb2092b3990: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x86d48fb2092b3992: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x86d48fb2092b3994: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x86d48fb2092b3996: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x86d48fb2092b3998: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x86d48fb2092b399a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x86d48fb2092b399c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;
```

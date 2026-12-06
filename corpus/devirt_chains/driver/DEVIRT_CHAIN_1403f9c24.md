# Devirtualized pseudocode — chain driver_1403f9c24

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f9c24` |
| seed | `0xef34ca9a0c9ce01a` |
| insns_emulated | `4000` |
| expected_insns | `1453` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x136a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1350 |
| raw mem_writes | 6485 |
| stmts after lifting | 7835 |
| constant-only writes before fold | 6621 |
| constant-only writes after fold  | 6621 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 5924 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x136c
```

## CSE common sub-expressions

```
    t1 = (v3492 - v3483)
    t2 = (v3513 + v3483)
    t3 = (v3695 + v3676)
    t4 = (v5287 + v4014)
    t5 = (v5295 - v5283)
    t6 = (v5319 + v5327)
    t7 = (v5710 ^ v5706)
    t8 = (v5712 * v5706)
    t9 = (v5723 >> 0x3c)
   t10 = (v5732 >> 0x20)
   t11 = (v5734 >> (zext<64>(extract<7:0>(v5725)) & 0x3f))
   t12 = (v5741 ^ v5719)
   t13 = (v5768 * v5706)
   t14 = (v5781 ^ v5779)
   t15 = (v5783 * v5779)
   t16 = (v5794 >> 0x3c)
   t17 = (v5803 >> 0x20)
   t18 = (v5805 >> (zext<64>(extract<7:0>(v5796)) & 0x3f))
   t19 = (v5812 ^ v5790)
   t20 = (v5819 * v5779)
   t21 = (v5775 ^ v5826)
   t22 = (v5847 ^ v5840)
   t23 = concat(0x0, ((v5861 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v5876)
   t25 = (v5888 ^ v5886)
   t26 = (v5890 * v5886)
   t27 = (v5901 >> 0x3c)
   t28 = (v5910 >> 0x20)
   t29 = (v5912 >> (zext<64>(extract<7:0>(v5903)) & 0x3f))
   t30 = (v5919 ^ v5897)
   t31 = (v5926 * v5886)
   t32 = (v5933 ^ v5826)
   t33 = (v5944 ^ v5937)
   t34 = concat(0x0, ((v5951 == 1) ? 0x1 : 0x0))
   t35 = (v5972 ^ v5970)
   t36 = (v5974 * v5970)
   t37 = (v5985 >> 0x3c)
   t38 = (v5994 >> 0x20)
   t39 = (v5996 >> (zext<64>(extract<7:0>(v5987)) & 0x3f))
   t40 = (v6003 ^ v5981)
   t41 = (v6010 * v5970)
   t42 = (v6017 ^ v5826)
   t43 = zext<?>(v6028)
   t44 = concat(extract<63:8>(v6029), (((v5951 == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0)))
   t45 = (v6038 ^ v6021)
   t46 = concat(0x0, ((v6045 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v6070)
   t48 = zext<?>(v6073)
   t49 = zext<?>(v6125)
   t50 = (v5832 * v6133)
   t51 = (v6221 - v6208)
   t52 = concat(extract<63:8>(v6133), 0x0)
   t53 = (v6244 + v6208)
   t54 = (v6524 - v6516)
   t55 = (v6534 + v6526)
   t56 = zext<?>(v6544)
   t57 = concat(extract<63:8>(v6545), 0x0)
   t58 = (v6587 ^ v6583)
   t59 = (v6589 * v6583)
   t60 = (v6600 >> 0x3c)
   t61 = (v6609 >> 0x20)
   t62 = (v6611 >> (zext<64>(extract<7:0>(v6602)) & 0x3f))
   t63 = (v6618 ^ v6596)
   t64 = (v6637 * v6583)
   t65 = (v6650 ^ v6648)
   t66 = (v6654 * v6648)
   t67 = (v6665 >> 0x3c)
   t68 = (v6674 >> 0x20)
   t69 = (v6676 >> (zext<64>(extract<7:0>(v6667)) & 0x3f))
   t70 = (v6683 ^ v6661)
   t71 = (v6690 * v6648)
   t72 = (v6712 - v6629)
   t73 = (v6697 ^ v6644)
   t74 = (v6762 ^ v6760)
   t75 = (v6764 * v6760)
   t76 = (v6775 >> 0x3c)
   t77 = (v6784 >> 0x20)
   t78 = (v6786 >> (zext<64>(extract<7:0>(v6777)) & 0x3f))
   t79 = (v6793 ^ v6771)
   t80 = (v6800 * v6760)
   t81 = (v6807 ^ v6644)
   t82 = concat(0x140003d, ((v6826 == 1) ? 0x1 : 0x0))
   t83 = (v6836 ^ v6834)
   t84 = (v6838 * v6834)
   t85 = (v6849 >> 0x3c)
   t86 = (v6858 >> 0x20)
   t87 = (v6860 >> (zext<64>(extract<7:0>(v6851)) & 0x3f))
   t88 = (v6867 ^ v6845)
   t89 = (v6874 * v6834)
   t90 = (v6881 ^ v6644)
   t91 = concat(0x0, ((v6900 == 1) ? 0x1 : 0x0))
   t92 = (v6910 ^ v6908)
   t93 = (v6912 * v6908)
   t94 = (v6923 >> 0x3c)
   t95 = (v6932 >> 0x20)
   t96 = (v6934 >> (zext<64>(extract<7:0>(v6925)) & 0x3f))
   t97 = (v6941 ^ v6919)
   t98 = (v6948 * v6908)
   t99 = (v6955 ^ v6644)
  t100 = (v6977 - v6629)
  t101 = (v6979 - v6735)
  t102 = (v7037 + v6987)
  t103 = concat(0x140003d, (((v6826 == 1) ? 0x1 : 0x0) & ((v6754 == 1) ? 0x1 : 0x0)))
  t104 = concat(0x140003d, ((((v6826 == 1) ? 0x1 : 0x0) & ((v6754 == 1) ? 0x1 : 0x0)) & ((v6900 == 1) ? 0x1 : 0x0)))
  t105 = zext<?>(v7124)
  t106 = zext<?>(v7127)
  t107 = (v7039 * v7128)
  t108 = (v6735 + v7146)
  t109 = (v7161 + v6629)
  t110 = (v7171 - v7163)
  t111 = (v7460 - v6629)
  t112 = (v7467 - v6735)
  t113 = (v7475 - v7146)
  t114 = (v7483 - v7194)
  t115 = (v7499 + v7491)
  t116 = (v7163 + v3949)
  t117 = (v7509 + v7194)
  t118 = (v7525 + v7517)
  t119 = (v8029 + v7998)
  t120 = (v8000 * v8044)
  t121 = (v8036 - v8046)
  t122 = (v8071 - v8046)
  t123 = (v8073 - v8067)
  t124 = (v8081 + v7996)
  t125 = (v8114 | v7128)
  t126 = (v8123 * v8116)
  t127 = (v8106 - v8046)
  t128 = (v8131 - v8067)
  t129 = (v8139 - v8125)
  t130 = (v8155 + v8147)
  t131 = (v8046 + v4997)
  t132 = (v8165 + v8067)
  t133 = (v8089 - v8125)
  t134 = (v8173 + v8125)
  t135 = (v8181 - v8199)
  t136 = (v8189 + v8199)
  t137 = (v8241 + v8243)
  t138 = (v8257 + v4027)
  t139 = (v8245 + v8233)
  t140 = (v8300 * v8273)
  t141 = (v8265 - v8302)
  t142 = (v8292 - v8302)
  t143 = (v8302 + v8314)
  t144 = (v8318 - v8314)
  t145 = (v8273 - v8326)
  t146 = (v8350 * v8129)
  t147 = (v8334 - v8365)
  t148 = (v8377 + v8369)
  t149 = (v8387 + v8326)
  t150 = (v8352 - v8365)
  t151 = (v8389 + v8365)
  t152 = (v8417 - v8413)
  t153 = (v8405 + v8413)
  t154 = (v8480 - v8484)
  t155 = (v8494 + v8486)
  t156 = (v8496 * v8044)
  t157 = (v8508 * v8484)
  t158 = (v8510 - v8504)
  t159 = (v8533 + v8504)
  t160 = (v8545 | v8129)
  t161 = (v8537 + v8484)
  t162 = -(v8537)
  t163 = (v8561 * v8552)
  t164 = (v8569 + v8559)
  t165 = (v8617 | v5856)
  t166 = (v8619 | v5946)
  t167 = concat(0x0, ((v8638 == 0) ? 0x1 : 0x0))
  t168 = (v8649 | v8552)
  t169 = (v8663 * v8656)
  t170 = (v8669 + v8665)
  t171 = (v8671 * v8255)
  t172 = zext<?>(v8696)
  t173 = zext<?>(v8701)
  t174 = zext<?>(v8709)
  t175 = zext<?>(v8714)
  t176 = zext<?>(v8725)
  t177 = zext<?>(v8728)
  t178 = zext<?>(v8736)
  t179 = zext<?>(v8744)
  t180 = (v8752 >> 0x16)
  t181 = (v8761 >> 0x16)
  t182 = zext<?>(v8770)
  t183 = zext<?>(v8773)
  t184 = zext<?>(v8781)
  t185 = zext<?>(v8784)
  t186 = concat(0x0, (((~(v8801) & ~(v8805)) == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((~(v8818) & ~(v8822)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v8826)
  t189 = zext<?>(v8837)
  t190 = zext<?>(v8845)
  t191 = zext<?>(v8854)
  t192 = zext<?>(v8863)
  t193 = (v8855 << 0x16)
  t194 = (v8745 | v8871)
  t195 = (v8694 >> 0x2c)
  t196 = (v8892 >> 0x2c)
  t197 = zext<?>(v8901)
  t198 = zext<?>(v8904)
  t199 = concat(0x0, (((~(v8921) & ~(v8925)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v8929)
  t201 = concat(0x0, ((v8950 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v8954)
  t203 = zext<?>(v8962)
  t204 = concat(0x0, (((~(v8979) & ~(v8983)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v8987)
  t206 = zext<?>(v8996)
  t207 = concat(0x0, ((v9017 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v9021)
  t209 = zext<?>(v9029)
  t210 = zext<?>(v9037)
  t211 = zext<?>(v9046)
  t212 = zext<?>(v9055)
  t213 = zext<?>(v9064)
  t214 = (v9073 & v8878)
  t215 = (v9065 << 0x2c)
  t216 = (v9075 | v9082)
  t217 = concat(extract<63:8>(v9038), 0x0)
  t218 = concat(extract<63:8>(v9177), 0x1)
  t219 = concat(extract<63:8>(v9177), 0x0)
  t220 = (v9224 - v9089)
  t221 = (v9217 * v9226)
  t222 = (v9240 - v9089)
  t223 = (v9242 - v9234)
  t224 = (v9226 - v9234)
  t225 = (v9234 + v9089)
  t226 = (v9266 + v9274)
  t227 = (v9258 - v9274)
  t228 = (v9317 * v9210)
  t229 = (v9323 + v9319)
  t230 = (v9325 * v3492)
  t231 = (v9348 * v9210)
  t232 = (v9354 + v9350)
  t233 = (v9356 * v4014)
  t234 = (v9381 - v9089)
  t235 = (v9383 * v9210)
  t236 = (v9391 + v9089)
  t237 = zext<?>(v9440)
  t238 = concat(extract<63:8>(v9441), (((v6045 == 1) ? 0x1 : 0x0) & ((v5951 == 1) ? 0x1 : 0x0)))
  t239 = zext<?>(v9451)
  t240 = zext<?>(v9454)
  t241 = zext<?>(v9457)
  t242 = concat(0x0, (((v6900 == 1) ? 0x1 : 0x0) & ((v6754 == 1) ? 0x1 : 0x0)))
  t243 = concat(0x0, ((((v6900 == 1) ? 0x1 : 0x0) & ((v6754 == 1) ? 0x1 : 0x0)) & ((v6826 == 1) ? 0x1 : 0x0)))
  t244 = zext<?>(v9597)
  t245 = zext<?>(v9600)
  t246 = zext<?>(v9615)
  t247 = zext<?>(v9623)
  t248 = (v9885 - v9379)
  t249 = (v9889 * v9897)
  t250 = (v9899 + v9379)
  t251 = -(v9903)
  t252 = (v9925 - v9903)
  t253 = (v9927 - v9921)
  t254 = (v9238 - v9903)
  t255 = (v9943 - v9921)
  t256 = (v9921 + v9903)
  t257 = (v9967 * v9969)
  t258 = (v9951 - v9971)
  t259 = (v9935 - v9971)
  t260 = (v9959 + v9971)
  t261 = (v9983 - v10001)
  t262 = (v9991 + v10001)
  t263 = (v10111 * v9969)
  t264 = (v10139 + v10147)
  t265 = (v10170 + v6959)
  t266 = (v10172 * v7128)
  t267 = (v10196 + v10180)
  t268 = (v10223 * v9897)
  t269 = (v10229 * v9897)
  t270 = (v10235 + v10231)
  t271 = (v10231 - v10245)
  t272 = (v10257 + v10249)
  t273 = (v10279 + v10271)
  t274 = (v10281 * v9969)
  t275 = (v10271 - v10289)
  t276 = (v10301 + v10293)
  t277 = (v10293 - v10311)
  t278 = (v10323 + v10315)
  t279 = (v10225 + v10184)
  t280 = (v10337 + v10245)
  t281 = (v10353 + v10289)
  t282 = (v10361 + v10311)
  t283 = (v10385 + v10377)
  t284 = (v10387 + v7592)
  t285 = extract<63:56>(v2048)
  t286 = extract<55:48>(v2048)
  t287 = extract<47:40>(v2048)
  t288 = extract<39:32>(v2048)
  t289 = extract<31:24>(v2048)
  t290 = extract<23:16>(v2048)
  t291 = extract<15:8>(v2048)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2054)
  t300 = extract<55:48>(v2054)
  t301 = extract<47:40>(v2054)
  t302 = extract<39:32>(v2054)
  t303 = extract<31:24>(v2054)
  t304 = extract<23:16>(v2054)
  t305 = extract<15:8>(v2054)
  t306 = extract<63:56>(v2058)
  t307 = extract<55:48>(v2058)
  t308 = extract<47:40>(v2058)
  t309 = extract<39:32>(v2058)
  t310 = extract<31:24>(v2058)
  t311 = extract<23:16>(v2058)
  t312 = extract<15:8>(v2058)
  t313 = extract<63:56>(v2056)
  t314 = extract<55:48>(v2056)
  t315 = extract<47:40>(v2056)
  t316 = extract<39:32>(v2056)
  t317 = extract<31:24>(v2056)
  t318 = extract<23:16>(v2056)
  t319 = extract<15:8>(v2056)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2053)
  t328 = extract<55:48>(v2053)
  t329 = extract<47:40>(v2053)
  t330 = extract<39:32>(v2053)
  t331 = extract<31:24>(v2053)
  t332 = extract<23:16>(v2053)
  t333 = extract<15:8>(v2053)
  t334 = extract<63:56>(v2055)
  t335 = extract<55:48>(v2055)
  t336 = extract<47:40>(v2055)
  t337 = extract<39:32>(v2055)
  t338 = extract<31:24>(v2055)
  t339 = extract<23:16>(v2055)
  t340 = extract<15:8>(v2055)
  t341 = extract<63:56>(v2057)
  t342 = extract<55:48>(v2057)
  t343 = extract<47:40>(v2057)
  t344 = extract<39:32>(v2057)
  t345 = extract<31:24>(v2057)
  t346 = extract<23:16>(v2057)
  t347 = extract<15:8>(v2057)
  t348 = extract<63:56>(v2403)
  t349 = extract<55:48>(v2403)
  t350 = extract<47:40>(v2403)
  t351 = extract<39:32>(v2403)
  t352 = extract<31:24>(v2403)
  t353 = extract<23:16>(v2403)
  t354 = extract<15:8>(v2403)
  t355 = extract<63:56>(v2059)
  t356 = extract<55:48>(v2059)
  t357 = extract<47:40>(v2059)
  t358 = extract<39:32>(v2059)
  t359 = extract<31:24>(v2059)
  t360 = extract<23:16>(v2059)
  t361 = extract<15:8>(v2059)
  t362 = extract<63:56>(v2049)
  t363 = extract<55:48>(v2049)
  t364 = extract<47:40>(v2049)
  t365 = extract<39:32>(v2049)
  t366 = extract<31:24>(v2049)
  t367 = extract<23:16>(v2049)
  t368 = extract<15:8>(v2049)
  t369 = extract<63:56>(v3492)
  t370 = extract<55:48>(v3492)
  t371 = extract<47:40>(v3492)
  t372 = extract<39:32>(v3492)
  t373 = extract<31:24>(v3492)
  t374 = extract<23:16>(v3492)
  t375 = extract<15:8>(v3492)
  t376 = extract<63:56>(v3697)
  t377 = extract<55:48>(v3697)
  t378 = extract<47:40>(v3697)
  t379 = extract<39:32>(v3697)
  t380 = extract<31:24>(v3697)
  t381 = extract<23:16>(v3697)
  t382 = extract<15:8>(v3697)
  t383 = extract<63:56>(v3962)
  t384 = extract<55:48>(v3962)
  t385 = extract<47:40>(v3962)
  t386 = extract<39:32>(v3962)
  t387 = extract<31:24>(v3962)
  t388 = extract<23:16>(v3962)
  t389 = extract<15:8>(v3962)
  t390 = extract<63:56>(v3988)
  t391 = extract<55:48>(v3988)
  t392 = extract<47:40>(v3988)
  t393 = extract<39:32>(v3988)
  t394 = extract<31:24>(v3988)
  t395 = extract<23:16>(v3988)
  t396 = extract<15:8>(v3988)
  t397 = extract<63:56>(v4001)
  t398 = extract<55:48>(v4001)
  t399 = extract<47:40>(v4001)
  t400 = extract<39:32>(v4001)
  t401 = extract<31:24>(v4001)
  t402 = extract<23:16>(v4001)
  t403 = extract<15:8>(v4001)
  t404 = extract<63:56>(v4014)
  t405 = extract<55:48>(v4014)
  t406 = extract<47:40>(v4014)
  t407 = extract<39:32>(v4014)
  t408 = extract<31:24>(v4014)
  t409 = extract<23:16>(v4014)
  t410 = extract<15:8>(v4014)
  t411 = extract<63:56>(v4027)
  t412 = extract<55:48>(v4027)
  t413 = extract<47:40>(v4027)
  t414 = extract<39:32>(v4027)
  t415 = extract<31:24>(v4027)
  t416 = extract<23:16>(v4027)
  t417 = extract<15:8>(v4027)
  t418 = extract<63:56>(v4040)
  t419 = extract<55:48>(v4040)
  t420 = extract<47:40>(v4040)
  t421 = extract<39:32>(v4040)
  t422 = extract<31:24>(v4040)
  t423 = extract<23:16>(v4040)
  t424 = extract<15:8>(v4040)
  t425 = extract<63:56>(v4079)
  t426 = extract<55:48>(v4079)
  t427 = extract<47:40>(v4079)
  t428 = extract<39:32>(v4079)
  t429 = extract<31:24>(v4079)
  t430 = extract<23:16>(v4079)
  t431 = extract<15:8>(v4079)
  t432 = extract<63:56>(v3517)
  t433 = extract<55:48>(v3517)
  t434 = extract<47:40>(v3517)
  t435 = extract<39:32>(v3517)
  t436 = extract<31:24>(v3517)
  t437 = extract<23:16>(v3517)
  t438 = extract<15:8>(v3517)
  t439 = extract<63:56>(v5050)
  t440 = extract<55:48>(v5050)
  t441 = extract<47:40>(v5050)
  t442 = extract<39:32>(v5050)
  t443 = extract<31:24>(v5050)
  t444 = extract<23:16>(v5050)
  t445 = extract<15:8>(v5050)
  t446 = extract<63:56>(v5134)
  t447 = extract<55:48>(v5134)
  t448 = extract<47:40>(v5134)
  t449 = extract<39:32>(v5134)
  t450 = extract<31:24>(v5134)
  t451 = extract<23:16>(v5134)
  t452 = extract<15:8>(v5134)
  t453 = extract<63:56>(v5243)
  t454 = extract<55:48>(v5243)
  t455 = extract<47:40>(v5243)
  t456 = extract<39:32>(v5243)
  t457 = extract<31:24>(v5243)
  t458 = extract<23:16>(v5243)
  t459 = extract<15:8>(v5243)
  t460 = extract<63:56>(v5856)
  t461 = extract<55:48>(v5856)
  t462 = extract<47:40>(v5856)
  t463 = extract<39:32>(v5856)
  t464 = extract<31:24>(v5856)
  t465 = extract<23:16>(v5856)
  t466 = extract<15:8>(v5856)
  t467 = extract<31:0>(v5874)
  t468 = ((v5861 == 1) ? 0x1 : 0x0)
  t469 = extract<63:56>(v5946)
  t470 = extract<55:48>(v5946)
  t471 = extract<47:40>(v5946)
  t472 = extract<39:32>(v5946)
  t473 = extract<31:24>(v5946)
  t474 = extract<23:16>(v5946)
  t475 = extract<15:8>(v5946)
  t476 = ((v5951 == 1) ? 0x1 : 0x0)
  t477 = extract<31:0>(v5964)
  t478 = extract<63:56>(v6040)
  t479 = extract<55:48>(v6040)
  t480 = extract<47:40>(v6040)
  t481 = extract<39:32>(v6040)
  t482 = extract<31:24>(v6040)
  t483 = extract<23:16>(v6040)
  t484 = extract<15:8>(v6040)
  t485 = ((v6045 == 1) ? 0x1 : 0x0)
  t486 = extract<31:0>(v6060)
  t487 = (((v5951 == 1) ? 0x1 : 0x0) & ((v5861 == 1) ? 0x1 : 0x0))
  t488 = zext<?>(v6069)
  t489 = (v6070 & extract<31:0>(v6060))
  t490 = (v6073 | 0x1)
  t491 = extract<63:56>(v6126)
  t492 = extract<55:48>(v6126)
  t493 = extract<47:40>(v6126)
  t494 = extract<39:32>(v6126)
  t495 = extract<31:24>(v6125)
  t496 = extract<23:16>(v6125)
  t497 = extract<15:8>(v6125)
  t498 = extract<31:0>(v6359)
  t499 = (v6739 - v6746)
  t500 = ((v6754 == 1) ? 0x1 : 0x0)
  t501 = (v6811 - v6818)
  t502 = ((v6826 == 1) ? 0x1 : 0x0)
  t503 = (v6885 - v6892)
  t504 = ((v6900 == 1) ? 0x1 : 0x0)
  t505 = extract<63:56>(v6959)
  t506 = extract<55:48>(v6959)
  t507 = extract<47:40>(v6959)
  t508 = extract<39:32>(v6959)
  t509 = extract<31:24>(v6959)
  t510 = extract<23:16>(v6959)
  t511 = extract<15:8>(v6959)
  t512 = ((((v6826 == 1) ? 0x1 : 0x0) & ((v6754 == 1) ? 0x1 : 0x0)) & ((v6900 == 1) ? 0x1 : 0x0))
  t513 = zext<?>(v7123)
  t514 = (v7124 & 0x1)
  t515 = extract<63:56>(v7128)
  t516 = extract<55:48>(v7128)
  t517 = extract<47:40>(v7128)
  t518 = extract<39:32>(v7128)
  t519 = extract<31:24>(v7127)
  t520 = extract<23:16>(v7127)
  t521 = extract<15:8>(v7127)
  t522 = extract<63:56>(v7592)
  t523 = extract<55:48>(v7592)
  t524 = extract<47:40>(v7592)
  t525 = extract<39:32>(v7592)
  t526 = extract<31:24>(v7592)
  t527 = extract<23:16>(v7592)
  t528 = extract<15:8>(v7592)
  t529 = extract<63:56>(v8129)
  t530 = extract<55:48>(v8129)
  t531 = extract<47:40>(v8129)
  t532 = extract<39:32>(v8129)
  t533 = extract<31:24>(v8129)
  t534 = extract<23:16>(v8129)
  t535 = extract<15:8>(v8129)
  t536 = extract<63:56>(v8450)
  t537 = extract<55:48>(v8450)
  t538 = extract<47:40>(v8450)
  t539 = extract<39:32>(v8450)
  t540 = extract<31:24>(v8450)
  t541 = extract<23:16>(v8450)
  t542 = extract<15:8>(v8450)
  t543 = extract<63:56>(v8552)
  t544 = extract<55:48>(v8552)
  t545 = extract<47:40>(v8552)
  t546 = extract<39:32>(v8552)
  t547 = extract<31:24>(v8552)
  t548 = extract<23:16>(v8552)
  t549 = extract<15:8>(v8552)
  t550 = extract<63:56>(v8679)
  t551 = extract<55:48>(v8679)
  t552 = extract<47:40>(v8679)
  t553 = extract<39:32>(v8679)
  t554 = extract<31:24>(v8679)
  t555 = extract<23:16>(v8679)
  t556 = extract<15:8>(v8679)
  t557 = extract<31:0>(v8694)
  t558 = (v8696 | extract<31:0>(v8699))
  t559 = extract<31:0>((v8699 + v8694))
  t560 = (v8709 - v8701)
  t561 = extract<31:0>(v8699)
  t562 = (v8725 & 0x3fffff)
  t563 = (v8709 & 0x3fffff)
  t564 = (v8714 & 0x3fffff)
  t565 = extract<31:0>(v8763)
  t566 = (v8770 & 0x3fffff)
  t567 = extract<31:0>((v8754 + v8763))
  t568 = (extract<31:0>(v8763) | extract<31:0>(v8754))
  t569 = (v8728 - v8736)
  t570 = (v8744 - v8736)
  t571 = (v8781 + extract<31:0>(v8807))
  t572 = (v8826 & 0x3fffff)
  t573 = (v8826 - v8784)
  t574 = (v8845 - extract<31:0>(v8824))
  t575 = (0x3fffff & v8854)
  t576 = extract<31:0>(v8885)
  t577 = (v8901 | extract<31:0>(v8894))
  t578 = (v8773 - v8837)
  t579 = (extract<31:0>(v8754) + extract<31:0>(v8807))
  t580 = (v8929 & 0x3fffff)
  t581 = (extract<31:0>(v8952) & extract<31:0>(v8807))
  t582 = (v8954 | extract<31:0>(v8927))
  t583 = (v8863 - v8837)
  t584 = (v8784 + extract<31:0>(v8824))
  t585 = -(v8987)
  t586 = (v8996 & 0x3fffff)
  t587 = (extract<31:0>(v9019) & extract<31:0>(v8824))
  t588 = (v9021 | extract<31:0>(v8985))
  t589 = (v9029 + v8904)
  t590 = (extract<31:0>(v8885) + extract<31:0>(v8894))
  t591 = (v9046 + v8962)
  t592 = (v9055 - v9037)
  t593 = extract<63:56>(v9129)
  t594 = extract<55:48>(v9129)
  t595 = extract<47:40>(v9129)
  t596 = extract<39:32>(v9129)
  t597 = extract<31:24>(v9129)
  t598 = extract<23:16>(v9129)
  t599 = extract<15:8>(v9129)
  t600 = extract<63:56>(v8223)
  t601 = extract<55:48>(v8223)
  t602 = extract<47:40>(v8223)
  t603 = extract<39:32>(v8223)
  t604 = extract<31:24>(v8223)
  t605 = extract<23:16>(v8223)
  t606 = extract<15:8>(v8223)
  t607 = extract<63:56>(v9153)
  t608 = extract<55:48>(v9153)
  t609 = extract<47:40>(v9153)
  t610 = extract<39:32>(v9153)
  t611 = extract<31:24>(v9153)
  t612 = extract<23:16>(v9153)
  t613 = extract<15:8>(v9153)
  t614 = extract<63:56>(v8584)
  t615 = extract<55:48>(v8584)
  t616 = extract<47:40>(v8584)
  t617 = extract<39:32>(v8584)
  t618 = extract<31:24>(v8584)
  t619 = extract<23:16>(v8584)
  t620 = extract<15:8>(v8584)
  t621 = extract<63:56>(v9177)
  t622 = extract<55:48>(v9177)
  t623 = extract<47:40>(v9177)
  t624 = extract<39:32>(v9177)
  t625 = extract<31:24>(v9177)
  t626 = extract<23:16>(v9177)
  t627 = extract<15:8>(v9177)
  t628 = extract<63:56>(v9298)
  t629 = extract<55:48>(v9298)
  t630 = extract<47:40>(v9298)
  t631 = extract<39:32>(v9298)
  t632 = extract<31:24>(v9298)
  t633 = extract<23:16>(v9298)
  t634 = extract<15:8>(v9298)
  t635 = extract<63:56>(v9333)
  t636 = extract<55:48>(v9333)
  t637 = extract<47:40>(v9333)
  t638 = extract<39:32>(v9333)
  t639 = extract<31:24>(v9333)
  t640 = extract<23:16>(v9333)
  t641 = extract<15:8>(v9333)
  t642 = extract<63:56>(v9364)
  t643 = extract<55:48>(v9364)
  t644 = extract<47:40>(v9364)
  t645 = extract<39:32>(v9364)
  t646 = extract<31:24>(v9364)
  t647 = extract<23:16>(v9364)
  t648 = extract<15:8>(v9364)
  t649 = extract<63:56>(v9395)
  t650 = extract<55:48>(v9395)
  t651 = extract<47:40>(v9395)
  t652 = extract<39:32>(v9395)
  t653 = extract<31:24>(v9395)
  t654 = extract<23:16>(v9395)
  t655 = extract<15:8>(v9395)
  t656 = (((v6045 == 1) ? 0x1 : 0x0) & ((v5951 == 1) ? 0x1 : 0x0))
  t657 = zext<?>(v9450)
  t658 = (v9454 & v9451)
  t659 = ((((v6900 == 1) ? 0x1 : 0x0) & ((v6754 == 1) ? 0x1 : 0x0)) & ((v6826 == 1) ? 0x1 : 0x0))
  t660 = zext<?>(v9596)
  t661 = (v9597 & 0x1)
  t662 = (v9600 | 0x1)
  t663 = (v9615 | v9457)
  t664 = extract<63:56>(v10027)
  t665 = extract<55:48>(v10027)
  t666 = extract<47:40>(v10027)
  t667 = extract<39:32>(v10027)
  t668 = extract<31:24>(v10027)
  t669 = extract<23:16>(v10027)
  t670 = extract<15:8>(v10027)
  t671 = extract<63:56>(v10151)
  t672 = extract<55:48>(v10151)
  t673 = extract<47:40>(v10151)
  t674 = extract<39:32>(v10151)
  t675 = extract<31:24>(v10151)
  t676 = extract<23:16>(v10151)
  t677 = extract<15:8>(v10151)
  t678 = extract<63:56>(v10204)
  t679 = extract<55:48>(v10204)
  t680 = extract<47:40>(v10204)
  t681 = extract<39:32>(v10204)
  t682 = extract<31:24>(v10204)
  t683 = extract<23:16>(v10204)
  t684 = extract<15:8>(v10204)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14195216d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142948204: mov rbp, rsp
    rbp = v2770;

    // 0x14294820e: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14294821a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142948229: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14294828a: imul rax, rdx
    rax = v2915;

    // 0x1429482a0: mov r9, rdx
    r9 = v2944;

    // 0x1429482b0: mov rdx, r8
    rdx = v2792;

    // 0x1429482cc: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1429482d4: imul rcx, r9
    rcx = v2993;

    // 0x1429482d8: mov r8, r9
    r8 = v2946;

    // 0x1429482f1: mov rcx, rbx
    rcx = v3001;

    // 0x1429482f7: mov rax, rbx
    rax = v3001;

    // 0x14294830f: mov r9, rax
    r9 = v3075;

    // 0x142948316: mov r15, r12
    r15 = v3093;

    // 0x142948324: add r15, rdi
    r15 = v3119;

    // 0x14294832e: mov r11, rcx
    r11 = v3059;

    // 0x142948335: mov rax, r10
    rax = v3131;

    // 0x14294833c: add rax, r15
    rax = v3123;

    // 0x142948349: mov r14, rax
    r14 = v3157;

    // 0x14294834f: mov rcx, rax
    rcx = v3157;

    // 0x142948352: mov rdx, rax
    rdx = v3157;

    // 0x142948355: add rax, rsi
    rax = v3165;

    // 0x142948358: add r14, r14
    r14 = v3169;

    // 0x14294835b: mov rsi, rax
    rsi = v3180;

    // 0x14294835e: sub rax, r14
    rax = v3180;

    // 0x142948380: mov r9, rbx
    r9 = v3001;

    // 0x14294839c: mov r14, r15
    r14 = v3123;

    // 0x1429483bf: mov r15, rcx
    r15 = v3311;

    // 0x142948414: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2673;

    // 0x14294841b: mov r13, qword ptr [r9 + 0x100]
    r13 = v2055;

    // 0x142948429: sub r13, r15
    r13 = t1;

    // 0x14294842c: imul r13, r8
    r13 = v3505;

    // 0x142948430: add r13, r15
    r13 = t2;

    // 0x14294843d: mov rsi, rbx
    rsi = v3001;

    // 0x142948440: xor rsi, rax
    rsi = v3525;

    // 0x142948447: mov rcx, rsi
    rcx = v3536;

    // 0x14294844e: mov rdx, rsi
    rdx = v3536;

    // 0x142948465: mov r10, rbx
    r10 = v3001;

    // 0x142948468: mov r11, rbx
    r11 = v3001;

    // 0x14294846b: xor r10, rdi
    r10 = v3572;

    // 0x142948472: mov rcx, r10
    rcx = v3585;

    // 0x142948479: mov rsi, r10
    rsi = v3585;

    // 0x14294848e: mov rdi, rsi
    rdi = v3625;

    // 0x142948491: mov r8, qword ptr [rbp - 0x40]
    r8 = v2792;

    // 0x142948495: mov rax, r8
    rax = v3631;

    // 0x1429484ac: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2818;

    // 0x1429484c1: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x1429484c5: add rcx, rax
    rcx = t3;

    // 0x1429484ea: mov r10, r15
    r10 = v3736;

    // 0x142948500: mov rsi, rdi
    rsi = v3629;

    // 0x14294852c: mov rdi, r11
    rdi = v3576;

    // 0x142948533: xor rdi, rdx
    rdi = v3803;

    // 0x14294853a: mov rcx, rdi
    rcx = v3825;

    // 0x142948541: mov r14, rdi
    r14 = v3825;

    // 0x142948585: xor r11, r14
    r11 = v3911;

    // 0x14294858c: mov rcx, r11
    rcx = v3920;

    // 0x142948593: mov rdx, r11
    rdx = v3920;

    // 0x14294859d: mov rdi, qword ptr [r9]
    rdi = v2710;

    // 0x1429485a7: mov rdi, qword ptr [r9 + 0x30]
    rdi = v2050;

    // 0x1429485ba: mov r12, qword ptr [r9 + 0x50]
    r12 = v2054;

    // 0x1429485c2: mov r12, qword ptr [r9 + 0xe8]
    r12 = v2051;

    // 0x1429485d0: mov r12, qword ptr [r9 + 0x120]
    r12 = v2057;

    // 0x1429485de: mov rdi, qword ptr [r9 + 0x150]
    rdi = v2403;

    // 0x1429485e9: mov r12, qword ptr [r9 + 0x158]
    r12 = v2059;

    // 0x142948613: mov r12, qword ptr [r9 + 0x170]
    r12 = v2049;

    // 0x14294862b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3036;

    // 0x142948673: imul rcx, rbx
    rcx = v4185;

    // 0x142948677: mov rax, qword ptr [rbp - 0x40]
    rax = v2792;

    // 0x14294868c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2871;

    // 0x142948693: imul rdx, r8
    rdx = v4205;

    // 0x1429486c0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2818;

    // 0x1429486d8: imul rcx, rbx
    rcx = v4296;

    // 0x1429486e5: imul rdx, r8
    rdx = v4310;

    // 0x14294870f: mov r13, qword ptr [rbp - 0x78]
    r13 = v2946;

    // 0x142948713: imul r14, r13
    r14 = v4357;

    // 0x14294871a: mov r14, rsi
    r14 = v4277;

    // 0x142948729: mov r12, rsi
    r12 = v4277;

    // 0x142948741: mov rsi, r13
    rsi = v4381;

    // 0x142948768: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2805;

    // 0x142948783: imul r11, rbx
    r11 = v4493;

    // 0x142948787: mov r9, qword ptr [rbp - 0x58]
    r9 = v2886;

    // 0x142948797: mov r14, r8
    r14 = v4213;

    // 0x14294879a: imul rdx, r8
    rdx = v4509;

    // 0x1429487cd: imul r11, rbx
    r11 = v4570;

    // 0x1429487dd: imul rdx, r8
    rdx = v4584;

    // 0x142948810: imul r11, rbx
    r11 = v4660;

    // 0x142948820: imul rdx, r8
    rdx = v4674;

    // 0x142948853: imul r11, rbx
    r11 = v4733;

    // 0x142948863: imul rdx, r8
    rdx = v4747;

    // 0x142948895: imul r15, rbx
    r15 = v4823;

    // 0x1429488a5: imul rdx, r8
    rdx = v4843;

    // 0x1429488d9: imul r11, rbx
    r11 = v4902;

    // 0x1429488e9: imul rdx, r8
    rdx = v4916;

    // 0x142948909: mov r8, qword ptr [rbp - 0x50]
    r8 = v3658;

    // 0x14294891a: mov r15, rax
    r15 = v4191;

    // 0x14294892e: imul rax, rbx
    rax = v5016;

    // 0x142948938: imul rcx, r14
    rcx = v5030;

    // 0x14294893f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4027;

    // 0x142948965: imul rdx, rbx
    rdx = v5082;

    // 0x142948975: imul rcx, r14
    rcx = v5096;

    // 0x142948986: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3988;

    // 0x1429489ad: mov r11, rdx
    r11 = v5173;

    // 0x1429489b0: mov rcx, r9
    rcx = v4499;

    // 0x1429489c9: mov r8, r11
    r8 = v5175;

    // 0x1429489d6: imul rdx, rcx
    rdx = v5189;

    // 0x1429489ea: mov rax, qword ptr [rdx + rax]
    rax = v5134;

    // 0x142948a12: imul r9, rcx
    r9 = v5275;

    // 0x142948a19: add rdx, qword ptr [rbp - 0x100]
    rdx = t4;

    // 0x142948a20: sub rdx, r9
    rdx = t5;

    // 0x142948a29: imul rdx, rsi
    rdx = v5303;

    // 0x142948a2d: add rax, rdx
    rax = t6;

    // 0x142948a62: imul r10, rbx
    r10 = v5373;

    // 0x142948a86: imul rax, r14
    rax = v5412;

    // 0x142948a93: imul rdi, r8
    rdi = v5440;

    // 0x142948ac3: imul rdx, rsi
    rdx = v5487;

    // 0x142948ac7: mov r9, rsi
    r9 = v4437;

    // 0x142948afe: imul rdx, r14
    rdx = v5572;

    // 0x142948b08: mov rcx, r11
    rcx = v5341;

    // 0x142948b28: mov rdi, rcx
    rdi = v5622;

    // 0x142948b35: mov r8, qword ptr [rbp - 0x28]
    r8 = v3576;

    // 0x142948b39: xor r8, rax
    r8 = v5632;

    // 0x142948b40: mov rcx, r8
    rcx = v5643;

    // 0x142948b47: mov rsi, r8
    rsi = v5643;

    // 0x142948b51: imul rdx, r9
    rdx = v5612;

    // 0x142948b70: mov r15, qword ptr [rbp - 0x38]
    r15 = v4027;

    // 0x142948b74: mov r8, r15
    r8 = v5708;

    // 0x142948b77: xor r8, rax
    r8 = t7;

    // 0x142948b7a: imul r8, rax
    r8 = t8;

    // 0x142948b7e: mov rcx, r8
    rcx = v5719;

    // 0x142948b81: shr rcx, 0x3c
    rcx = t9;

    // 0x142948b85: mov rdx, r8
    rdx = v5719;

    // 0x142948b88: shr rdx, 0x20
    rdx = t10;

    // 0x142948b8c: shr rdx, cl
    rdx = t11;

    // 0x142948b93: mov r9, rsi
    r9 = v5748;

    // 0x142948b9d: xor rdx, r8
    rdx = t12;

    // 0x142948ba0: imul rdx, rax
    rdx = t13;

    // 0x142948bae: mov r8, r15
    r8 = v5708;

    // 0x142948bb1: xor r8, rsi
    r8 = t14;

    // 0x142948bb4: imul r8, rsi
    r8 = t15;

    // 0x142948bb8: mov rcx, r8
    rcx = v5790;

    // 0x142948bbb: shr rcx, 0x3c
    rcx = t16;

    // 0x142948bbf: mov rax, r8
    rax = v5790;

    // 0x142948bc2: shr rax, 0x20
    rax = t17;

    // 0x142948bc6: shr rax, cl
    rax = t18;

    // 0x142948bc9: xor rax, r8
    rax = t19;

    // 0x142948bcc: imul rax, rsi
    rax = t20;

    // 0x142948bdd: xor rdx, rax
    rdx = t21;

    // 0x142948bec: xor r8, rdx
    r8 = t22;

    // 0x142948bf6: sete cl
    rcx = t23;

    // 0x142948bf9: mov r10d, ecx
    r10 = t24;

    // 0x142948c0c: mov r8, r15
    r8 = v5708;

    // 0x142948c0f: xor r8, rdx
    r8 = t25;

    // 0x142948c12: imul r8, rdx
    r8 = t26;

    // 0x142948c16: mov rcx, r8
    rcx = v5897;

    // 0x142948c19: shr rcx, 0x3c
    rcx = t27;

    // 0x142948c1d: mov r9, r8
    r9 = v5897;

    // 0x142948c20: shr r9, 0x20
    r9 = t28;

    // 0x142948c24: shr r9, cl
    r9 = t29;

    // 0x142948c27: xor r9, r8
    r9 = t30;

    // 0x142948c2a: imul r9, rdx
    r9 = t31;

    // 0x142948c2e: xor r9, rax
    r9 = t32;

    // 0x142948c3b: xor rcx, r9
    rcx = t33;

    // 0x142948c45: sete r11b
    r11 = t34;

    // 0x142948c57: mov r8, r15
    r8 = v5708;

    // 0x142948c5a: xor r8, rdx
    r8 = t35;

    // 0x142948c5d: imul r8, rdx
    r8 = t36;

    // 0x142948c61: mov rcx, r8
    rcx = v5981;

    // 0x142948c64: shr rcx, 0x3c
    rcx = t37;

    // 0x142948c68: mov r9, r8
    r9 = v5981;

    // 0x142948c6b: shr r9, 0x20
    r9 = t38;

    // 0x142948c6f: shr r9, cl
    r9 = t39;

    // 0x142948c72: xor r9, r8
    r9 = t40;

    // 0x142948c75: imul r9, rdx
    r9 = t41;

    // 0x142948c79: xor r9, rax
    r9 = t42;

    // 0x142948c7c: mov eax, r11d
    rax = t43;

    // 0x142948c7f: and al, r10b
    rax = t44;

    // 0x142948c8c: xor rcx, r9
    rcx = t45;

    // 0x142948c9b: sete cl
    rcx = t46;

    // 0x142948ca4: movzx eax, al
    rax = t47;

    // 0x142948ca7: and eax, ecx
    rax = t48;

    // 0x142948ca9: mov r9, rax
    r9 = v6074;

    // 0x142948cb6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3975;

    // 0x142948cba: mov r8, rdi
    r8 = v6085;

    // 0x142948cc4: mov rcx, r8
    rcx = v6096;

    // 0x142948ccb: mov rdx, r8
    rdx = v6096;

    // 0x142948cd2: shr rdx, cl
    rdx = v6111;

    // 0x142948cd5: or r9d, ebx
    r9 = t49;

    // 0x142948cd8: mov r10, r9
    r10 = v6126;

    // 0x142948cf3: mov r9, rdi
    r9 = v6085;

    // 0x142948cfd: mov rcx, r9
    rcx = v6168;

    // 0x142948d04: mov rax, r9
    rax = v6168;

    // 0x142948d15: imul rsi, r10
    rsi = t50;

    // 0x142948d29: sub r9, rsi
    r9 = t51;

    // 0x142948d33: imul r9, rcx
    r9 = v6223;

    // 0x142948d5e: mov r8, rdi
    r8 = v6085;

    // 0x142948d68: mov rcx, r8
    rcx = v6292;

    // 0x142948d6f: mov r11, r8
    r11 = v6292;

    // 0x142948d97: sete r10b
    r10 = t52;

    // 0x142948da9: mov r8, rdi
    r8 = v6085;

    // 0x142948db3: mov rcx, r8
    rcx = v6376;

    // 0x142948dba: mov r11, r8
    r11 = v6376;

    // 0x142948dfb: mov rcx, rdi
    rcx = v6458;

    // 0x142948e02: mov r8, rdi
    r8 = v6458;

    // 0x142948e1d: add r9, rsi
    r9 = t53;

    // 0x142948e20: mov rax, r8
    rax = v6498;

    // 0x142948e23: sub rax, r9
    rax = t54;

    // 0x142948e30: add rdi, rax
    rdi = t55;

    // 0x142948e33: mov eax, r10d
    rax = t56;

    // 0x142948e36: and al, bl
    rax = t57;

    // 0x142948e38: and al, r11b
    rax = t57;

    // 0x142948e41: mov rsi, rax
    rsi = v6563;

    // 0x142948e52: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3962;

    // 0x142948e59: mov rdx, r15
    rdx = v6585;

    // 0x142948e5c: xor rdx, rax
    rdx = t58;

    // 0x142948e5f: imul rdx, rax
    rdx = t59;

    // 0x142948e63: mov rcx, rdx
    rcx = v6596;

    // 0x142948e66: shr rcx, 0x3c
    rcx = t60;

    // 0x142948e6a: mov rbx, rdx
    rbx = v6596;

    // 0x142948e6d: shr rbx, 0x20
    rbx = t61;

    // 0x142948e71: shr rbx, cl
    rbx = t62;

    // 0x142948e78: add rdi, r9
    rdi = v6516;

    // 0x142948e7b: xor rbx, rdx
    rbx = t63;

    // 0x142948e7e: imul rbx, rax
    rbx = t64;

    // 0x142948e8c: mov rdx, r15
    rdx = v6585;

    // 0x142948e8f: mov rsi, r15
    rsi = v6585;

    // 0x142948e92: xor rdx, rax
    rdx = t65;

    // 0x142948e95: imul rdx, rax
    rdx = t66;

    // 0x142948e99: mov rcx, rdx
    rcx = v6661;

    // 0x142948e9c: shr rcx, 0x3c
    rcx = t67;

    // 0x142948ea0: mov r8, rdx
    r8 = v6661;

    // 0x142948ea3: shr r8, 0x20
    r8 = t68;

    // 0x142948ea7: shr r8, cl
    r8 = t69;

    // 0x142948eaa: xor r8, rdx
    r8 = t70;

    // 0x142948ead: imul r8, rax
    r8 = t71;

    // 0x142948eb4: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5175;

    // 0x142948ec8: sub r15, rdi
    r15 = t72;

    // 0x142948ed2: imul r15, rax
    r15 = v6714;

    // 0x142948ed6: xor r8, rbx
    r8 = t73;

    // 0x142948ef4: mov rdx, rsi
    rdx = v6652;

    // 0x142948ef7: xor rdx, rax
    rdx = t74;

    // 0x142948efa: imul rdx, rax
    rdx = t75;

    // 0x142948efe: mov rcx, rdx
    rcx = v6771;

    // 0x142948f01: shr rcx, 0x3c
    rcx = t76;

    // 0x142948f05: mov r8, rdx
    r8 = v6771;

    // 0x142948f08: shr r8, 0x20
    r8 = t77;

    // 0x142948f0c: shr r8, cl
    r8 = t78;

    // 0x142948f0f: xor r8, rdx
    r8 = t79;

    // 0x142948f12: imul r8, rax
    r8 = t80;

    // 0x142948f16: xor r8, rbx
    r8 = t81;

    // 0x142948f26: sete r13b
    r13 = t82;

    // 0x142948f38: mov rdx, rsi
    rdx = v6652;

    // 0x142948f3b: xor rdx, rax
    rdx = t83;

    // 0x142948f3e: imul rdx, rax
    rdx = t84;

    // 0x142948f42: mov rcx, rdx
    rcx = v6845;

    // 0x142948f45: shr rcx, 0x3c
    rcx = t85;

    // 0x142948f49: mov r8, rdx
    r8 = v6845;

    // 0x142948f4c: shr r8, 0x20
    r8 = t86;

    // 0x142948f50: shr r8, cl
    r8 = t87;

    // 0x142948f53: xor r8, rdx
    r8 = t88;

    // 0x142948f56: imul r8, rax
    r8 = t89;

    // 0x142948f5a: xor r8, rbx
    r8 = t90;

    // 0x142948f6a: sete r14b
    r14 = t91;

    // 0x142948f7c: mov rdx, rsi
    rdx = v6652;

    // 0x142948f7f: xor rdx, rax
    rdx = t92;

    // 0x142948f82: imul rdx, rax
    rdx = t93;

    // 0x142948f86: mov rcx, rdx
    rcx = v6919;

    // 0x142948f89: shr rcx, 0x3c
    rcx = t94;

    // 0x142948f8d: mov rsi, rdx
    rsi = v6919;

    // 0x142948f90: shr rsi, 0x20
    rsi = t95;

    // 0x142948f94: shr rsi, cl
    rsi = t96;

    // 0x142948f97: xor rsi, rdx
    rsi = t97;

    // 0x142948f9a: imul rsi, rax
    rsi = t98;

    // 0x142948f9e: xor rsi, rbx
    rsi = t99;

    // 0x142948fa8: mov rax, rsi
    rax = v6959;

    // 0x142948fab: sub rax, rdi
    rax = t100;

    // 0x142948fae: sub rax, r15
    rax = t101;

    // 0x142948fbb: mov r10, qword ptr [rbp - 0x28]
    r10 = v3576;

    // 0x142948fbf: mov r11, r10
    r11 = v6997;

    // 0x142948fc2: xor r11, rdx
    r11 = v6995;

    // 0x142948fc9: mov rcx, r11
    rcx = v7008;

    // 0x142948fd0: mov r8, r11
    r8 = v7008;

    // 0x142948fe4: add r9, rax
    r9 = t102;

    // 0x142948ff8: mov r11, r10
    r11 = v6997;

    // 0x142948ffb: xor r11, rdx
    r11 = v7058;

    // 0x142949002: mov rcx, r11
    rcx = v7069;

    // 0x142949009: mov rax, r11
    rax = v7069;

    // 0x14294901a: and r13b, byte ptr [rbp - 1]
    r13 = t103;

    // 0x14294901e: and r13b, r14b
    r13 = t104;

    // 0x142949021: movzx ecx, r13b
    rcx = t105;

    // 0x142949025: and ecx, r12d
    rcx = t106;

    // 0x14294902f: imul r9, rcx
    r9 = t107;

    // 0x142949033: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2818;

    // 0x142949037: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2946;

    // 0x14294903e: lea r13, [r15 + r9]
    r13 = t108;

    // 0x142949042: add r13, rdi
    r13 = t109;

    // 0x14294904f: sub rdx, r13
    rdx = t110;

    // 0x142949059: imul rdx, rcx
    rdx = v7173;

    // 0x142949085: mov r11, r10
    r11 = v6997;

    // 0x142949088: xor r11, r8
    r11 = v7233;

    // 0x14294908f: mov rcx, r11
    rcx = v7244;

    // 0x142949096: mov rbx, r11
    rbx = v7244;

    // 0x1429490c9: mov r11, r10
    r11 = v6997;

    // 0x1429490cc: xor r11, rbx
    r11 = v7307;

    // 0x1429490d3: mov rcx, r11
    rcx = v7318;

    // 0x1429490da: mov r14, r11
    r14 = v7318;

    // 0x14294911d: mov r11, r10
    r11 = v6997;

    // 0x142949120: xor r11, r8
    r11 = v7409;

    // 0x142949127: mov rcx, r11
    rcx = v7420;

    // 0x14294912e: mov r14, r11
    r14 = v7420;

    // 0x142949142: sub r14, rdi
    r14 = t111;

    // 0x142949145: sub r14, r15
    r14 = t112;

    // 0x142949148: sub r14, r9
    r14 = t113;

    // 0x14294914b: sub r14, rdx
    r14 = t114;

    // 0x142949158: add rsi, r14
    rsi = t115;

    // 0x14294915b: add r13, qword ptr [rbp - 0x108]
    r13 = t116;

    // 0x142949162: add r13, rdx
    r13 = t117;

    // 0x14294916f: add rax, r13
    rax = t118;

    // 0x142949172: mov r8, rax
    r8 = v7527;

    // 0x14294917f: mov r15, rax
    r15 = v7539;

    // 0x14294918c: mov rdi, r10
    rdi = v6997;

    // 0x14294918f: xor rdi, rax
    rdi = v7552;

    // 0x142949196: mov rcx, rdi
    rcx = v7563;

    // 0x14294919d: mov rdx, rdi
    rdx = v7563;

    // 0x1429491a7: add r8, rsi
    r8 = v7535;

    // 0x1429491bb: xor r10, rsi
    r10 = v7611;

    // 0x1429491c2: mov rcx, r10
    rcx = v7620;

    // 0x1429491c9: mov r9, r10
    r9 = v7620;

    // 0x14294920d: mov r9, rcx
    r9 = v7707;

    // 0x14294921f: mov rsi, r9
    rsi = v7734;

    // 0x142949222: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3059;

    // 0x14294922a: mov r8, rcx
    r8 = v7748;

    // 0x142949231: mov r11, r8
    r11 = v7765;

    // 0x142949238: mov rdx, r9
    rdx = v7734;

    // 0x14294923b: mov r14, qword ptr [rbp - 0x70]
    r14 = v3075;

    // 0x142949243: mov r10, rdx
    r10 = v7782;

    // 0x14294924a: add r10, rsi
    r10 = v7759;

    // 0x14294924d: mov rdi, r10
    rdi = v7795;

    // 0x142949250: add r10, r11
    r10 = v7771;

    // 0x142949267: add rcx, r9
    rcx = v7824;

    // 0x14294926e: add r8, rcx
    r8 = v7836;

    // 0x142949271: add r8, rax
    r8 = v7828;

    // 0x142949278: add rdx, r8
    rdx = v7859;

    // 0x14294928b: mov r9, rax
    r9 = v7891;

    // 0x1429492a2: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5525;

    // 0x1429492a9: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5676;

    // 0x1429492bb: mov rax, r8
    rax = v7915;

    // 0x1429492c9: or rax, r9
    rax = v7898;

    // 0x1429492da: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3676;

    // 0x1429492ef: add r14, rdx
    r14 = v7998;

    // 0x1429492f2: mov r12, qword ptr [rbp - 0x20]
    r12 = v2818;

    // 0x1429492ff: mov rax, qword ptr [rbp - 0xc8]
    rax = v5243;

    // 0x142949306: shr rax, cl
    rax = v8027;

    // 0x142949309: add rax, rdx
    rax = t119;

    // 0x14294930c: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6126;

    // 0x142949313: imul r14, r11
    r14 = t120;

    // 0x142949317: mov r13, qword ptr [rbp - 0x50]
    r13 = v6563;

    // 0x14294931b: or r13, qword ptr [rbp - 0x58]
    r13 = v6231;

    // 0x14294931f: sub rax, r14
    rax = t121;

    // 0x142949322: imul rax, r13
    rax = v8059;

    // 0x142949326: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3697;

    // 0x14294932d: sub rdi, r14
    rdi = t122;

    // 0x142949330: sub rdi, rax
    rdi = t123;

    // 0x142949333: add rdi, r8
    rdi = t124;

    // 0x142949346: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6722;

    // 0x14294934a: or rsi, qword ptr [rbp - 0xd8]
    rsi = t125;

    // 0x142949351: mov rdx, rdi
    rdx = v8089;

    // 0x142949354: imul rdx, rsi
    rdx = t126;

    // 0x142949358: mov rbx, rsi
    rbx = v8116;

    // 0x14294935b: sub rcx, r14
    rcx = t127;

    // 0x14294935e: sub rcx, rax
    rcx = t128;

    // 0x142949361: sub rcx, rdx
    rcx = t129;

    // 0x14294936e: add rsi, rcx
    rsi = t130;

    // 0x142949371: add r14, qword ptr [rbp - 0x158]
    r14 = t131;

    // 0x142949378: add r14, rax
    r14 = t132;

    // 0x14294937b: sub rdi, rdx
    rdi = t133;

    // 0x14294937e: add r14, rdx
    r14 = t134;

    // 0x142949381: mov r10, qword ptr [rbp - 0x30]
    r10 = v7181;

    // 0x142949385: imul rsi, r10
    rsi = v8157;

    // 0x142949389: sub rdi, rsi
    rdi = t135;

    // 0x14294938c: add r14, rsi
    r14 = t136;

    // 0x142949393: add r14, rdi
    r14 = v8211;

    // 0x142949396: mov rax, qword ptr [rbp - 0x190]
    rax = v3635;

    // 0x1429493a4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3962;

    // 0x1429493b5: add rsi, rcx
    rsi = t137;

    // 0x1429493b8: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3750;

    // 0x1429493bf: mov r9, qword ptr [rbp - 0x40]
    r9 = v2792;

    // 0x1429493c6: add rdx, qword ptr [rbp - 0x38]
    rdx = t138;

    // 0x1429493ca: add rsi, rax
    rsi = t139;

    // 0x1429493cd: mov rcx, rax
    rcx = v8233;

    // 0x1429493e0: mov rcx, r11
    rcx = v8044;

    // 0x1429493e3: imul rcx, rsi
    rcx = t140;

    // 0x1429493e7: sub rdx, rcx
    rdx = t141;

    // 0x1429493ea: imul rdx, r13
    rdx = v8306;

    // 0x1429493ee: sub rax, rcx
    rax = t142;

    // 0x1429493f1: add rcx, rdx
    rcx = t143;

    // 0x1429493f4: sub rax, rdx
    rax = t144;

    // 0x1429493f7: sub rsi, rcx
    rsi = t145;

    // 0x1429493fa: mov rdx, rsi
    rdx = v8342;

    // 0x1429493fd: mov rdi, rsi
    rdi = v8342;

    // 0x142949404: imul rdx, rbx
    rdx = t146;

    // 0x142949408: sub rax, rdx
    rax = t147;

    // 0x142949415: add rsi, rax
    rsi = t148;

    // 0x142949418: mov rax, qword ptr [rbp - 0x48]
    rax = v4229;

    // 0x14294941c: add rax, rcx
    rax = t149;

    // 0x14294941f: sub rdi, rdx
    rdi = t150;

    // 0x142949422: add rax, rdx
    rax = t151;

    // 0x142949425: imul rsi, r10
    rsi = v8379;

    // 0x142949429: mov rcx, rdi
    rcx = v8397;

    // 0x14294942c: sub rcx, rsi
    rcx = t152;

    // 0x14294942f: add rax, rsi
    rax = t153;

    // 0x14294943d: add rax, rcx
    rax = v8427;

    // 0x142949460: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3988;

    // 0x142949464: sub rcx, rdx
    rcx = t154;

    // 0x142949471: add rax, rcx
    rax = t155;

    // 0x142949474: imul rax, r11
    rax = t156;

    // 0x142949482: imul r11, rdx
    r11 = t157;

    // 0x142949486: sub r11, rax
    r11 = t158;

    // 0x14294948d: imul r11, r13
    r11 = v8514;

    // 0x142949491: add r11, rax
    r11 = t159;

    // 0x142949494: or r10, r15
    r10 = v8197;

    // 0x142949497: or r10, rbx
    r10 = t160;

    // 0x14294949a: lea rax, [r11 + rdx]
    rax = t161;

    // 0x14294949e: neg r11
    r11 = t162;

    // 0x1429494a1: imul r11, r10
    r11 = t163;

    // 0x1429494a9: add r11, rax
    r11 = t164;

    // 0x1429494ac: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4136;

    // 0x1429494b3: or rcx, qword ptr [rbp - 0x1a8]
    rcx = v3885;

    // 0x1429494bc: or rcx, qword ptr [rbp - 0x1b0]
    rcx = v3776;

    // 0x1429494c6: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6040;

    // 0x1429494cd: or rdx, qword ptr [rbp - 0x140]
    rdx = t165;

    // 0x1429494d6: or rdx, qword ptr [rbp - 0x130]
    rdx = t166;

    // 0x1429494dd: setne cl
    rcx = t167;

    // 0x1429494e2: or rcx, r13
    rcx = v8052;

    // 0x1429494e5: or rcx, r10
    rcx = t168;

    // 0x1429494f2: imul rax, rcx
    rax = t169;

    // 0x142949500: add rcx, rax
    rcx = t170;

    // 0x142949503: imul rcx, r9
    rcx = t171;

    // 0x14294950b: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5243;

    // 0x142949512: mov eax, r13d
    rax = t172;

    // 0x142949515: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4040;

    // 0x14294951c: or eax, ecx
    rax = t173;

    // 0x14294951e: lea r12d, [rcx + r13]
    r12 = t174;

    // 0x142949522: mov esi, r12d
    rsi = t174;

    // 0x142949525: sub r12d, eax
    r12 = t175;

    // 0x14294952e: mov edi, ecx
    rdi = t176;

    // 0x142949530: and edi, r10d
    rdi = t177;

    // 0x142949533: and esi, r10d
    rsi = t178;

    // 0x142949536: and r12d, r10d
    r12 = t179;

    // 0x142949539: mov r15, r13
    r15 = v8694;

    // 0x14294953c: shr r15, 0x16
    r15 = t180;

    // 0x142949540: mov rax, rcx
    rax = v8699;

    // 0x142949543: shr rax, 0x16
    rax = t181;

    // 0x142949547: mov r9d, eax
    r9 = t182;

    // 0x14294954a: and r9d, r10d
    r9 = t183;

    // 0x14294954d: lea r8d, [r15 + rax]
    r8 = t184;

    // 0x142949551: or eax, r15d
    rax = t185;

    // 0x142949558: seta dl
    rdx = t186;

    // 0x142949560: seta bl
    rbx = t187;

    // 0x142949563: add r8d, edx
    r8 = t188;

    // 0x142949566: mov esi, r8d
    rsi = t188;

    // 0x142949569: and esi, r10d
    rsi = t189;

    // 0x14294956c: sub r8d, eax
    r8 = t190;

    // 0x14294956f: sub r8d, ebx
    r8 = t191;

    // 0x142949572: and r10d, r8d
    r10 = t192;

    // 0x142949575: shl r8, 0x16
    r8 = t193;

    // 0x142949579: or r12, r8
    r12 = t194;

    // 0x14294957c: shr r13, 0x2c
    r13 = t195;

    // 0x142949580: mov rdi, rcx
    rdi = v8699;

    // 0x142949583: shr rdi, 0x2c
    rdi = t196;

    // 0x142949587: mov r8d, r13d
    r8 = t197;

    // 0x14294958a: or r8d, edi
    r8 = t198;

    // 0x142949592: seta cl
    rcx = t199;

    // 0x142949595: add r15d, edx
    r15 = t200;

    // 0x1429495a2: sete r9b
    r9 = t201;

    // 0x1429495a6: and r9d, edx
    r9 = t202;

    // 0x1429495a9: or r9d, ecx
    r9 = t203;

    // 0x1429495b1: seta cl
    rcx = t204;

    // 0x1429495b4: add eax, ebx
    rax = t205;

    // 0x1429495b6: neg eax
    rax = t206;

    // 0x1429495bf: sete dl
    rdx = t207;

    // 0x1429495c2: and edx, ebx
    rdx = t208;

    // 0x1429495c4: or edx, ecx
    rdx = t209;

    // 0x1429495c6: add edx, r8d
    rdx = t210;

    // 0x1429495c9: add r13d, edi
    r13 = t211;

    // 0x1429495cc: add r13d, r9d
    r13 = t212;

    // 0x1429495cf: sub r13d, edx
    r13 = t213;

    // 0x1429495dc: and r10, r12
    r10 = t214;

    // 0x1429495df: shl r13, 0x2c
    r13 = t215;

    // 0x1429495e3: or r10, r13
    r10 = t216;

    // 0x1429495e6: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6341;

    // 0x1429495f4: mov r13, qword ptr [rbp - 0x20]
    r13 = v2818;

    // 0x1429495fd: mov dl, byte ptr [rbp - 2]
    rdx = t217;

    // 0x142949609: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x142949610: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7592;

    // 0x142949620: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8450;

    // 0x14294962e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8679;

    // 0x14294963a: setne cl
    rcx = t218;

    // 0x14294963d: or cl, dl
    rcx = t218;

    // 0x14294963f: and cl, al
    rcx = t219;

    // 0x142949644: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8552;

    // 0x142949648: or rsi, rax
    rsi = v9208;

    // 0x14294964b: or rax, qword ptr [rbp - 0x18]
    rax = v8129;

    // 0x14294964f: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v4001;

    // 0x142949656: sub rdx, r10
    rdx = t220;

    // 0x142949659: imul rax, rdx
    rax = t221;

    // 0x14294965d: mov r15, qword ptr [rbp - 0x80]
    r15 = v3988;

    // 0x142949661: mov rcx, r15
    rcx = v9238;

    // 0x142949664: sub rcx, r10
    rcx = t222;

    // 0x142949667: sub rcx, rax
    rcx = t223;

    // 0x14294966a: sub rdx, rax
    rdx = t224;

    // 0x14294966d: add rax, r10
    rax = t225;

    // 0x142949670: imul rcx, qword ptr [rbp - 0x30]
    rcx = v9250;

    // 0x142949675: add rax, rcx
    rax = t226;

    // 0x142949678: sub rdx, rcx
    rdx = t227;

    // 0x142949683: add rdx, rax
    rdx = v9278;

    // 0x142949698: imul rax, rsi
    rax = t228;

    // 0x1429496a6: add rcx, rax
    rcx = t229;

    // 0x1429496a9: imul rcx, qword ptr [rbp - 0x1d0]
    rcx = t230;

    // 0x1429496c3: imul rax, rsi
    rax = t231;

    // 0x1429496d1: add rcx, rax
    rcx = t232;

    // 0x1429496d4: imul rcx, qword ptr [rbp - 0x100]
    rcx = t233;

    // 0x1429496e4: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4040;

    // 0x1429496eb: mov rax, r14
    rax = v9379;

    // 0x1429496ee: sub rax, r10
    rax = t234;

    // 0x1429496f1: imul rax, rsi
    rax = t235;

    // 0x1429496f5: add rax, r10
    rax = t236;

    // 0x14294970a: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4066;

    // 0x142949711: sub rdx, r10
    rdx = v9418;

    // 0x142949719: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v4053;

    // 0x142949720: sbb rsi, r11
    rsi = v9430;

    // 0x142949723: mov eax, dword ptr [rbp - 0x8c]
    rax = t237;

    // 0x142949729: and al, byte ptr [rbp - 9]
    rax = t238;

    // 0x14294972c: movzx eax, al
    rax = t239;

    // 0x14294972f: mov ebx, dword ptr [rbp - 0x90]
    rbx = t240;

    // 0x142949735: and ebx, eax
    rbx = t241;

    // 0x142949755: mov rax, qword ptr [rbp - 0x78]
    rax = v2946;

    // 0x14294975f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2871;

    // 0x142949768: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5175;

    // 0x142949796: mov cl, byte ptr [rbp - 4]
    rcx = t91;

    // 0x142949799: and cl, byte ptr [rbp - 1]
    rcx = t242;

    // 0x14294979c: and cl, byte ptr [rbp - 5]
    rcx = t243;

    // 0x14294979f: movzx ecx, cl
    rcx = t244;

    // 0x1429497a2: and ecx, r8d
    rcx = t245;

    // 0x1429497a5: or ecx, eax
    rcx = t245;

    // 0x1429497a7: or ecx, r9d
    rcx = t246;

    // 0x1429497aa: or ecx, ebx
    rcx = t247;

    // 0x1429497ac: mov rax, rcx
    rax = v9624;

    // 0x1429497b6: mov rcx, rsi
    rcx = v9638;

    // 0x1429497b9: add rcx, rdx
    rcx = v9634;

    // 0x1429497bc: add rax, r10
    rax = v9416;

    // 0x1429497ed: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7805;

    // 0x1429497f4: mov rdx, rcx
    rdx = v9709;

    // 0x1429497f7: lea rax, [rcx + rdi]
    rax = v9701;

    // 0x1429497fe: add rcx, rcx
    rcx = v9715;

    // 0x142949801: mov rsi, rax
    rsi = v9713;

    // 0x142949804: sub rax, rcx
    rax = v9713;

    // 0x142949807: mov r9, qword ptr [rbp - 0x68]
    r9 = v7898;

    // 0x14294980b: mov rcx, r9
    rcx = v9740;

    // 0x142949812: mov r8, qword ptr [rbp - 0x70]
    r8 = v7955;

    // 0x142949820: mov r8, rdi
    r8 = v9701;

    // 0x14294986b: sub rax, r14
    rax = t248;

    // 0x14294986e: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6126;

    // 0x142949875: imul rax, r13
    rax = t249;

    // 0x142949879: add rax, r14
    rax = t250;

    // 0x14294987c: mov rsi, qword ptr [rbp - 0x198]
    rsi = v5341;

    // 0x142949883: sub rsi, rax
    rsi = t251;

    // 0x142949886: imul rsi, qword ptr [rbp - 0x60]
    rsi = v9913;

    // 0x14294988b: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v4079;

    // 0x142949892: sub rdx, rax
    rdx = t252;

    // 0x142949895: sub rdx, rsi
    rdx = t253;

    // 0x142949898: sub r15, rax
    r15 = t254;

    // 0x14294989b: sub r15, rsi
    r15 = t255;

    // 0x14294989e: add rsi, rax
    rsi = t256;

    // 0x1429498a1: mov rax, rdx
    rax = v9935;

    // 0x1429498a4: mov r9, qword ptr [rbp - 0x18]
    r9 = v8129;

    // 0x1429498a8: imul rax, r9
    rax = t257;

    // 0x1429498ac: sub r15, rax
    r15 = t258;

    // 0x1429498af: sub rdx, rax
    rdx = t259;

    // 0x1429498b2: add rsi, rax
    rsi = t260;

    // 0x1429498b5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7181;

    // 0x1429498b9: imul r15, rbx
    r15 = v9975;

    // 0x1429498bd: sub rdx, r15
    rdx = t261;

    // 0x1429498c0: add rsi, r15
    rsi = t262;

    // 0x1429498c3: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7550;

    // 0x1429498ce: add rsi, rdx
    rsi = v10013;

    // 0x1429498d9: mov rdi, qword ptr [rbp - 0x188]
    rdi = v5748;

    // 0x1429498e0: mov rcx, qword ptr [rbp - 0x168]
    rcx = v6498;

    // 0x142949905: mov r8, qword ptr [rbp - 0x50]
    r8 = v6563;

    // 0x142949910: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3949;

    // 0x142949917: sub rcx, rax
    rcx = v10083;

    // 0x14294992a: mov rcx, rdi
    rcx = v10046;

    // 0x142949930: add rcx, rax
    rcx = v10121;

    // 0x142949940: imul rdx, r9
    rdx = t263;

    // 0x142949944: add rax, rdx
    rax = t264;

    // 0x142949959: add rax, qword ptr [rbp - 0x160]
    rax = t265;

    // 0x142949960: imul rax, qword ptr [rbp - 0xd8]
    rax = t266;

    // 0x142949968: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2805;

    // 0x14294997f: add rcx, rax
    rcx = t267;

    // 0x142949994: imul rax, r13
    rax = t268;

    // 0x1429499a2: imul rdx, r13
    rdx = t269;

    // 0x1429499b0: add rcx, rdx
    rcx = t270;

    // 0x1429499b3: imul rcx, qword ptr [rbp - 0x58]
    rcx = v10237;

    // 0x1429499b8: sub rdx, rcx
    rdx = t271;

    // 0x1429499c5: add rsi, rdx
    rsi = t272;

    // 0x1429499cc: sub rdx, rsi
    rdx = v10249;

    // 0x1429499d9: add rdi, rdx
    rdi = t273;

    // 0x1429499dc: imul rdi, r9
    rdi = t274;

    // 0x1429499e0: sub rdx, rdi
    rdx = t275;

    // 0x1429499ed: add r8, rdx
    r8 = t276;

    // 0x1429499f0: imul r8, rbx
    r8 = v10303;

    // 0x1429499f4: sub rdx, r8
    rdx = t277;

    // 0x142949a01: add r9, rdx
    r9 = t278;

    // 0x142949a08: add rax, r10
    rax = t279;

    // 0x142949a0b: add rax, rcx
    rax = t280;

    // 0x142949a0e: add rax, rsi
    rax = v10345;

    // 0x142949a11: add rax, rdi
    rax = t281;

    // 0x142949a14: add rax, r8
    rax = t282;

    // 0x142949a17: add rax, r9
    rax = v10369;

    // 0x142949a24: add rcx, rax
    rcx = t283;

    // 0x142949a27: add rcx, qword ptr [rbp - 0xa8]
    rcx = t284;

    // 0x142949a35: pop rbp
    rbp = v2057;

    // 0x1403f9f58: mov rsp, r12
    rsp = v9127;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8223;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9153;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8584;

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
    r9 = v9298;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9333;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9364;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9395;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10027;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f9f68: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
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
    *(uint8_t*)0x7fff001fee77 = t292;
    *(uint8_t*)0x7fff001fee76 = t293;
    *(uint8_t*)0x7fff001fee75 = t294;
    *(uint8_t*)0x7fff001fee74 = t295;
    *(uint8_t*)0x7fff001fee73 = t296;
    *(uint8_t*)0x7fff001fee72 = t297;
    *(uint8_t*)0x7fff001fee71 = t298;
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
    *(uint8_t*)0x7fff001fee97 = t299;
    *(uint8_t*)0x7fff001fee96 = t300;
    *(uint8_t*)0x7fff001fee95 = t301;
    *(uint8_t*)0x7fff001fee94 = t302;
    *(uint8_t*)0x7fff001fee93 = t303;
    *(uint8_t*)0x7fff001fee92 = t304;
    *(uint8_t*)0x7fff001fee91 = t305;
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
    *(uint8_t*)0x7fff001feecf = t306;
    *(uint8_t*)0x7fff001feece = t307;
    *(uint8_t*)0x7fff001feecd = t308;
    *(uint8_t*)0x7fff001feecc = t309;
    *(uint8_t*)0x7fff001feecb = t310;
    *(uint8_t*)0x7fff001feeca = t311;
    *(uint8_t*)0x7fff001feec9 = t312;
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
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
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
    *(uint8_t*)0x7fff001fef2f = t320;
    *(uint8_t*)0x7fff001fef2e = t321;
    *(uint8_t*)0x7fff001fef2d = t322;
    *(uint8_t*)0x7fff001fef2c = t323;
    *(uint8_t*)0x7fff001fef2b = t324;
    *(uint8_t*)0x7fff001fef2a = t325;
    *(uint8_t*)0x7fff001fef29 = t326;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t327;
    *(uint8_t*)0x7fff001fef3e = t328;
    *(uint8_t*)0x7fff001fef3d = t329;
    *(uint8_t*)0x7fff001fef3c = t330;
    *(uint8_t*)0x7fff001fef3b = t331;
    *(uint8_t*)0x7fff001fef3a = t332;
    *(uint8_t*)0x7fff001fef39 = t333;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t334;
    *(uint8_t*)0x7fff001fef46 = t335;
    *(uint8_t*)0x7fff001fef45 = t336;
    *(uint8_t*)0x7fff001fef44 = t337;
    *(uint8_t*)0x7fff001fef43 = t338;
    *(uint8_t*)0x7fff001fef42 = t339;
    *(uint8_t*)0x7fff001fef41 = t340;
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
    *(uint8_t*)0x7fff001fef67 = t341;
    *(uint8_t*)0x7fff001fef66 = t342;
    *(uint8_t*)0x7fff001fef65 = t343;
    *(uint8_t*)0x7fff001fef64 = t344;
    *(uint8_t*)0x7fff001fef63 = t345;
    *(uint8_t*)0x7fff001fef62 = t346;
    *(uint8_t*)0x7fff001fef61 = t347;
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
    *(uint8_t*)0x7fff001fef97 = t348;
    *(uint8_t*)0x7fff001fef96 = t349;
    *(uint8_t*)0x7fff001fef95 = t350;
    *(uint8_t*)0x7fff001fef94 = t351;
    *(uint8_t*)0x7fff001fef93 = t352;
    *(uint8_t*)0x7fff001fef92 = t353;
    *(uint8_t*)0x7fff001fef91 = t354;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t355;
    *(uint8_t*)0x7fff001fef9e = t356;
    *(uint8_t*)0x7fff001fef9d = t357;
    *(uint8_t*)0x7fff001fef9c = t358;
    *(uint8_t*)0x7fff001fef9b = t359;
    *(uint8_t*)0x7fff001fef9a = t360;
    *(uint8_t*)0x7fff001fef99 = t361;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t362;
    *(uint8_t*)0x7fff001fefb6 = t363;
    *(uint8_t*)0x7fff001fefb5 = t364;
    *(uint8_t*)0x7fff001fefb4 = t365;
    *(uint8_t*)0x7fff001fefb3 = t366;
    *(uint8_t*)0x7fff001fefb2 = t367;
    *(uint8_t*)0x7fff001fefb1 = t368;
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

    // 0x1403f9c3b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14195217e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14195218f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142948203: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142948216: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x142948222: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x142948248: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x87a1460a196ef971;

    // 0x14294824b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14294825b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x87a1460a196ef972;

    // 0x14294825e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xb5;
    *(uint8_t*)0x7fff001fee16 = 0x90;
    *(uint8_t*)0x7fff001fee15 = 0x54;
    *(uint8_t*)0x7fff001fee14 = 0xcc;
    *(uint8_t*)0x7fff001fee13 = 0x3c;
    *(uint8_t*)0x7fff001fee12 = 0xf3;
    *(uint8_t*)0x7fff001fee11 = 0x2;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x142948265: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2871;

    // 0x142948276: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2886;

    // 0x14294829a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x26f04c77ff07cd2;

    // 0x1429482db: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2946;

    // 0x1429482e8: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3036;

    // 0x142948301: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x142948312: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3075;

    // 0x142948331: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3059;

    // 0x142948387: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3255;

    // 0x1429483c9: cmp rdi, r14
    *(bytes<0>*)<sym> = v3119;

    // 0x1429483d0: cmp rcx, r14
    *(bytes<0>*)<sym> = v3311;

    // 0x1429483e2: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429483fd: cmp rsi, rdx
    *(bytes<0>*)<sym> = v3327;

    // 0x142948422: mov qword ptr [rbp - 0x1d0], r13
    *(uint8_t*)0x7fff001fec67 = t369;
    *(uint8_t*)0x7fff001fec66 = t370;
    *(uint8_t*)0x7fff001fec65 = t371;
    *(uint8_t*)0x7fff001fec64 = t372;
    *(uint8_t*)0x7fff001fec63 = t373;
    *(uint8_t*)0x7fff001fec62 = t374;
    *(uint8_t*)0x7fff001fec61 = t375;
    *(uint64_t*)0x7fff001fec60 = v3492;

    // 0x14294849b: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0xff;
    *(uint8_t*)0x7fff001feca6 = 0xff;
    *(uint8_t*)0x7fff001feca5 = 0x80;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0xff;
    *(uint8_t*)0x7fff001feca2 = 0xe0;
    *(uint8_t*)0x7fff001feca1 = 0x10;
    *(uint64_t*)0x7fff001feca0 = v3635;

    // 0x1429484b3: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3658;

    // 0x1429484ba: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x13;
    *(uint8_t*)0x7fff001fecbe = 0xf;
    *(uint8_t*)0x7fff001fecbd = 0x23;
    *(uint8_t*)0x7fff001fecbc = 0x6d;
    *(uint8_t*)0x7fff001fecbb = 0x8d;
    *(uint8_t*)0x7fff001fecba = 0xc8;
    *(uint8_t*)0x7fff001fecb9 = 0x5;
    *(uint64_t*)0x7fff001fecb8 = v3676;

    // 0x1429484c8: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t376;
    *(uint8_t*)0x7fff001fecb6 = t377;
    *(uint8_t*)0x7fff001fecb5 = t378;
    *(uint8_t*)0x7fff001fecb4 = t379;
    *(uint8_t*)0x7fff001fecb3 = t380;
    *(uint8_t*)0x7fff001fecb2 = t381;
    *(uint8_t*)0x7fff001fecb1 = t382;
    *(uint64_t*)0x7fff001fecb0 = v3697;

    // 0x1429484dc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xdb;
    *(uint8_t*)0x7fff001fed56 = 0x15;
    *(uint8_t*)0x7fff001fed55 = 0x95;
    *(uint8_t*)0x7fff001fed54 = 0x15;
    *(uint8_t*)0x7fff001fed53 = 0xfa;
    *(uint8_t*)0x7fff001fed52 = 0xf;
    *(uint8_t*)0x7fff001fed51 = 0xa1;
    *(uint64_t*)0x7fff001fed50 = v3718;

    // 0x142948512: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3776;

    // 0x14294851c: mov dword ptr [rbp - 0x98], ebx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x14294852f: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3576;

    // 0x142948555: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3765;

    // 0x142948566: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3885;

    // 0x142948578: mov byte ptr [rbp - 0xa], al
    *(uint8_t*)0x7fff001fee26 = 0x1;

    // 0x1429485a0: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xbb;
    *(uint8_t*)0x7fff001fed2e = 0x37;
    *(uint8_t*)0x7fff001fed2d = 0xcd;
    *(uint8_t*)0x7fff001fed2c = 0x8f;
    *(uint8_t*)0x7fff001fed2b = 0x37;
    *(uint8_t*)0x7fff001fed2a = 0x1;
    *(uint8_t*)0x7fff001fed29 = 0x1c;
    *(uint64_t*)0x7fff001fed28 = v3949;

    // 0x1429485ab: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t383;
    *(uint8_t*)0x7fff001fed76 = t384;
    *(uint8_t*)0x7fff001fed75 = t385;
    *(uint8_t*)0x7fff001fed74 = t386;
    *(uint8_t*)0x7fff001fed73 = t387;
    *(uint8_t*)0x7fff001fed72 = t388;
    *(uint8_t*)0x7fff001fed71 = t389;
    *(uint64_t*)0x7fff001fed70 = v3962;

    // 0x1429485b6: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3975;

    // 0x1429485be: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t390;
    *(uint8_t*)0x7fff001fedb6 = t391;
    *(uint8_t*)0x7fff001fedb5 = t392;
    *(uint8_t*)0x7fff001fedb4 = t393;
    *(uint8_t*)0x7fff001fedb3 = t394;
    *(uint8_t*)0x7fff001fedb2 = t395;
    *(uint8_t*)0x7fff001fedb1 = t396;
    *(uint64_t*)0x7fff001fedb0 = v3988;

    // 0x1429485c9: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = t397;
    *(uint8_t*)0x7fff001fec7e = t398;
    *(uint8_t*)0x7fff001fec7d = t399;
    *(uint8_t*)0x7fff001fec7c = t400;
    *(uint8_t*)0x7fff001fec7b = t401;
    *(uint8_t*)0x7fff001fec7a = t402;
    *(uint8_t*)0x7fff001fec79 = t403;
    *(uint64_t*)0x7fff001fec78 = v4001;

    // 0x1429485d7: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = t404;
    *(uint8_t*)0x7fff001fed36 = t405;
    *(uint8_t*)0x7fff001fed35 = t406;
    *(uint8_t*)0x7fff001fed34 = t407;
    *(uint8_t*)0x7fff001fed33 = t408;
    *(uint8_t*)0x7fff001fed32 = t409;
    *(uint8_t*)0x7fff001fed31 = t410;
    *(uint64_t*)0x7fff001fed30 = v4014;

    // 0x1429485e5: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t411;
    *(uint8_t*)0x7fff001fedfe = t412;
    *(uint8_t*)0x7fff001fedfd = t413;
    *(uint8_t*)0x7fff001fedfc = t414;
    *(uint8_t*)0x7fff001fedfb = t415;
    *(uint8_t*)0x7fff001fedfa = t416;
    *(uint8_t*)0x7fff001fedf9 = t417;
    *(uint64_t*)0x7fff001fedf8 = v4027;

    // 0x1429485f0: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t418;
    *(uint8_t*)0x7fff001fed4e = t419;
    *(uint8_t*)0x7fff001fed4d = t420;
    *(uint8_t*)0x7fff001fed4c = t421;
    *(uint8_t*)0x7fff001fed4b = t422;
    *(uint8_t*)0x7fff001fed4a = t423;
    *(uint8_t*)0x7fff001fed49 = t424;
    *(uint64_t*)0x7fff001fed48 = v4040;

    // 0x1429485fe: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4053;

    // 0x14294860c: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4066;

    // 0x14294861a: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = t425;
    *(uint8_t*)0x7fff001fec5e = t426;
    *(uint8_t*)0x7fff001fec5d = t427;
    *(uint8_t*)0x7fff001fec5c = t428;
    *(uint8_t*)0x7fff001fec5b = t429;
    *(uint8_t*)0x7fff001fec5a = t430;
    *(uint8_t*)0x7fff001fec59 = t431;
    *(uint64_t*)0x7fff001fec58 = v4079;

    // 0x14294862f: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001ff02f = t432;
    *(uint8_t*)0x7fff001ff02e = t433;
    *(uint8_t*)0x7fff001ff02d = t434;
    *(uint8_t*)0x7fff001ff02c = t435;
    *(uint8_t*)0x7fff001ff02b = t436;
    *(uint8_t*)0x7fff001ff02a = t437;
    *(uint8_t*)0x7fff001ff029 = t438;
    *(uint64_t*)0x7fff001ff028 = v3517;

    // 0x14294864e: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4136;

    // 0x14294865d: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x142948668: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0xa3;
    *(uint8_t*)0x7fff001fecc6 = 0x2f;
    *(uint8_t*)0x7fff001fecc5 = 0x13;
    *(uint8_t*)0x7fff001fecc4 = 0xc1;
    *(uint8_t*)0x7fff001fecc3 = 0x98;
    *(uint8_t*)0x7fff001fecc2 = 0x26;
    *(uint8_t*)0x7fff001fecc1 = 0x7d;
    *(uint64_t*)0x7fff001fecc0 = v3750;

    // 0x1429486ab: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4229;

    // 0x142948757: mov dword ptr [r11 + rcx], edx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x10;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x1000;

    // 0x1429488fa: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x142948923: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xa3;
    *(uint8_t*)0x7fff001fecde = 0x4f;
    *(uint8_t*)0x7fff001fecdd = 0x7b;
    *(uint8_t*)0x7fff001fecdc = 0x41;
    *(uint8_t*)0x7fff001fecdb = 0x58;
    *(uint8_t*)0x7fff001fecda = 0x16;
    *(uint8_t*)0x7fff001fecd9 = 0x46;
    *(uint64_t*)0x7fff001fecd8 = v4997;

    // 0x142948943: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec47 = t439;
    *(uint8_t*)0x7fff001fec46 = t440;
    *(uint8_t*)0x7fff001fec45 = t441;
    *(uint8_t*)0x7fff001fec44 = t442;
    *(uint8_t*)0x7fff001fec43 = t443;
    *(uint8_t*)0x7fff001fec42 = t444;
    *(uint8_t*)0x7fff001fec41 = t445;
    *(uint64_t*)0x7fff001fec40 = v5050;

    // 0x14294898a: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec47 = t446;
    *(uint8_t*)0x7fff001fec46 = t447;
    *(uint8_t*)0x7fff001fec45 = t448;
    *(uint8_t*)0x7fff001fec44 = t449;
    *(uint8_t*)0x7fff001fec43 = t450;
    *(uint8_t*)0x7fff001fec42 = t451;
    *(uint8_t*)0x7fff001fec41 = t452;
    *(uint64_t*)0x7fff001fec40 = v5134;

    // 0x1429489a7: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1830bea92f29a354;

    // 0x1429489cc: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5175;

    // 0x1429489ee: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t453;
    *(uint8_t*)0x7fff001fed6e = t454;
    *(uint8_t*)0x7fff001fed6d = t455;
    *(uint8_t*)0x7fff001fed6c = t456;
    *(uint8_t*)0x7fff001fed6b = t457;
    *(uint8_t*)0x7fff001fed6a = t458;
    *(uint8_t*)0x7fff001fed69 = t459;
    *(uint64_t*)0x7fff001fed68 = v5243;

    // 0x142948a3e: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5341;

    // 0x142948acd: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xea;
    *(uint8_t*)0x7fff001fed16 = 0x74;
    *(uint8_t*)0x7fff001fed15 = 0x85;
    *(uint8_t*)0x7fff001fed14 = 0xb4;
    *(uint8_t*)0x7fff001fed13 = 0xaa;
    *(uint8_t*)0x7fff001fed12 = 0x65;
    *(uint8_t*)0x7fff001fed11 = 0x3a;
    *(uint64_t*)0x7fff001fed10 = v5525;

    // 0x142948b58: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5676;

    // 0x142948b96: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0xe9;
    *(uint8_t*)0x7fff001fecae = 0x79;
    *(uint8_t*)0x7fff001fecad = 0x5b;
    *(uint8_t*)0x7fff001fecac = 0x4c;
    *(uint8_t*)0x7fff001fecab = 0x6b;
    *(uint8_t*)0x7fff001fecaa = 0xcf;
    *(uint8_t*)0x7fff001feca9 = 0xfc;
    *(uint64_t*)0x7fff001feca8 = v5748;

    // 0x142948bef: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t460;
    *(uint8_t*)0x7fff001fecf6 = t461;
    *(uint8_t*)0x7fff001fecf5 = t462;
    *(uint8_t*)0x7fff001fecf4 = t463;
    *(uint8_t*)0x7fff001fecf3 = t464;
    *(uint8_t*)0x7fff001fecf2 = t465;
    *(uint8_t*)0x7fff001fecf1 = t466;
    *(uint64_t*)0x7fff001fecf0 = v5856;

    // 0x142948bf9: mov r10d, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x142948bfc: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t468;
    *(uint32_t*)0x7fff001feda0 = t467;

    // 0x142948c3e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t469;
    *(uint8_t*)0x7fff001fed06 = t470;
    *(uint8_t*)0x7fff001fed05 = t471;
    *(uint8_t*)0x7fff001fed04 = t472;
    *(uint8_t*)0x7fff001fed03 = t473;
    *(uint8_t*)0x7fff001fed02 = t474;
    *(uint8_t*)0x7fff001fed01 = t475;
    *(uint64_t*)0x7fff001fed00 = v5946;

    // 0x142948c49: mov byte ptr [rbp - 9], r11b
    *(uint8_t*)0x7fff001fee27 = t476;
    *(uint8_t*)0x7fff001fee27 = t476;

    // 0x142948c7c: mov eax, r11d
    *(bytes<0>*)<sym> = t477;

    // 0x142948c8f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t478;
    *(uint8_t*)0x7fff001fed0e = t479;
    *(uint8_t*)0x7fff001fed0d = t480;
    *(uint8_t*)0x7fff001fed0c = t481;
    *(uint8_t*)0x7fff001fed0b = t482;
    *(uint8_t*)0x7fff001fed0a = t483;
    *(uint8_t*)0x7fff001fed09 = t484;
    *(uint64_t*)0x7fff001fed08 = v6040;

    // 0x142948c9e: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t485;
    *(uint32_t*)0x7fff001feda4 = t486;

    // 0x142948ca4: movzx eax, al
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x142948ca7: and eax, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x142948cd5: or r9d, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x142948cdb: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t491;
    *(uint8_t*)0x7fff001fed86 = t492;
    *(uint8_t*)0x7fff001fed85 = t493;
    *(uint8_t*)0x7fff001fed84 = t494;
    *(uint8_t*)0x7fff001fed83 = t495;
    *(uint8_t*)0x7fff001fed82 = t496;
    *(uint8_t*)0x7fff001fed81 = t497;
    *(uint64_t*)0x7fff001fed80 = v6126;

    // 0x142948d2f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6231;

    // 0x142948d47: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x8e;
    *(uint8_t*)0x7fff001fece6 = 0x6b;
    *(uint8_t*)0x7fff001fece5 = 0xd7;
    *(uint8_t*)0x7fff001fece4 = 0xb0;
    *(uint8_t*)0x7fff001fece3 = 0xa8;
    *(uint8_t*)0x7fff001fece2 = 0xd2;
    *(uint8_t*)0x7fff001fece1 = 0xf7;
    *(uint64_t*)0x7fff001fece0 = v6257;

    // 0x142948d90: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x94;
    *(uint8_t*)0x7fff001fecee = 0x21;
    *(uint8_t*)0x7fff001feced = 0x48;
    *(uint8_t*)0x7fff001fecec = 0xc0;
    *(uint8_t*)0x7fff001feceb = 0x8a;
    *(uint8_t*)0x7fff001fecea = 0xf9;
    *(uint8_t*)0x7fff001fece9 = 0xfb;
    *(uint64_t*)0x7fff001fece8 = v6341;

    // 0x142948d9b: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x142948ddb: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xfe;
    *(uint8_t*)0x7fff001fecfe = 0x56;
    *(uint8_t*)0x7fff001fecfd = 0x9c;
    *(uint8_t*)0x7fff001fecfc = 0xe7;
    *(uint8_t*)0x7fff001fecfb = 0x1c;
    *(uint8_t*)0x7fff001fecfa = 0x10;
    *(uint8_t*)0x7fff001fecf9 = 0xc2;
    *(uint64_t*)0x7fff001fecf8 = v6425;

    // 0x142948de6: mov byte ptr [rbp - 6], r11b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x142948e16: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0xcb;
    *(uint8_t*)0x7fff001fecce = 0x46;
    *(uint8_t*)0x7fff001feccd = 0x87;
    *(uint8_t*)0x7fff001feccc = 0xbd;
    *(uint8_t*)0x7fff001feccb = 0x57;
    *(uint8_t*)0x7fff001fecca = 0xd1;
    *(uint8_t*)0x7fff001fecc9 = 0x8a;
    *(uint64_t*)0x7fff001fecc8 = v6498;

    // 0x142948e33: mov eax, r10d
    *(bytes<0>*)<sym> = t498;

    // 0x142948e44: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6563;

    // 0x142948ece: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6722;

    // 0x142948ee3: cmp r8, rax
    *(bytes<0>*)<sym> = t499;

    // 0x142948ee6: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t500;
    *(uint8_t*)0x7fff001fee2f = t500;

    // 0x142948f23: cmp r8, rax
    *(bytes<0>*)<sym> = t501;

    // 0x142948f2a: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = t502;
    *(uint8_t*)0x7fff001fee2b = t502;

    // 0x142948f67: cmp r8, rax
    *(bytes<0>*)<sym> = t503;

    // 0x142948f6e: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t504;
    *(uint8_t*)0x7fff001fee2c = t504;

    // 0x142948fa1: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t505;
    *(uint8_t*)0x7fff001fecd6 = t506;
    *(uint8_t*)0x7fff001fecd5 = t507;
    *(uint8_t*)0x7fff001fecd4 = t508;
    *(uint8_t*)0x7fff001fecd3 = t509;
    *(uint8_t*)0x7fff001fecd2 = t510;
    *(uint8_t*)0x7fff001fecd1 = t511;
    *(uint64_t*)0x7fff001fecd0 = v6959;

    // 0x142949021: movzx ecx, r13b
    *(bytes<0>*)<sym> = t512;
    *(bytes<0>*)<sym> = t513;

    // 0x142949025: and ecx, r12d
    *(bytes<0>*)<sym> = t514;

    // 0x142949028: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t515;
    *(uint8_t*)0x7fff001fed5e = t516;
    *(uint8_t*)0x7fff001fed5d = t517;
    *(uint8_t*)0x7fff001fed5c = t518;
    *(uint8_t*)0x7fff001fed5b = t519;
    *(uint8_t*)0x7fff001fed5a = t520;
    *(uint8_t*)0x7fff001fed59 = t521;
    *(uint64_t*)0x7fff001fed58 = v7128;

    // 0x142949055: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7181;

    // 0x14294906c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdc9c65fee7f2975;

    // 0x142949075: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1429490b4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1d4ada97e785289e;

    // 0x1429490bb: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142949103: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4ea909e81ae176e2;

    // 0x14294910d: mov dword ptr [rbp - 0x84], esi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1429491aa: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t522;
    *(uint8_t*)0x7fff001fed8e = t523;
    *(uint8_t*)0x7fff001fed8d = t524;
    *(uint8_t*)0x7fff001fed8c = t525;
    *(uint8_t*)0x7fff001fed8b = t526;
    *(uint8_t*)0x7fff001fed8a = t527;
    *(uint8_t*)0x7fff001fed89 = t528;
    *(uint64_t*)0x7fff001fed88 = v7592;

    // 0x1429491e4: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0xba;
    *(uint8_t*)0x7fff001fee0e = 0x15;
    *(uint8_t*)0x7fff001fee0d = 0x3;
    *(uint8_t*)0x7fff001fee0c = 0xac;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0xad;
    *(uint8_t*)0x7fff001fee09 = 0x77;
    *(uint64_t*)0x7fff001fee08 = v7671;

    // 0x142949253: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7805;

    // 0x142949291: cmp rsi, rdi
    *(bytes<0>*)<sym> = v7759;

    // 0x1429492b0: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7921;

    // 0x1429492b4: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7898;

    // 0x1429492b8: cmp r9, rdi
    *(bytes<0>*)<sym> = v7898;

    // 0x1429492c1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7955;

    // 0x142949400: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t529;
    *(uint8_t*)0x7fff001fee1e = t530;
    *(uint8_t*)0x7fff001fee1d = t531;
    *(uint8_t*)0x7fff001fee1c = t532;
    *(uint8_t*)0x7fff001fee1b = t533;
    *(uint8_t*)0x7fff001fee1a = t534;
    *(uint8_t*)0x7fff001fee19 = t535;
    *(uint64_t*)0x7fff001fee18 = v8129;

    // 0x142949432: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7550;

    // 0x142949440: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t536;
    *(uint8_t*)0x7fff001fedee = t537;
    *(uint8_t*)0x7fff001feded = t538;
    *(uint8_t*)0x7fff001fedec = t539;
    *(uint8_t*)0x7fff001fedeb = t540;
    *(uint8_t*)0x7fff001fedea = t541;
    *(uint8_t*)0x7fff001fede9 = t542;
    *(uint64_t*)0x7fff001fede8 = v8450;

    // 0x142949489: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8052;

    // 0x1429494a5: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t543;
    *(uint8_t*)0x7fff001fedfe = t544;
    *(uint8_t*)0x7fff001fedfd = t545;
    *(uint8_t*)0x7fff001fedfc = t546;
    *(uint8_t*)0x7fff001fedfb = t547;
    *(uint8_t*)0x7fff001fedfa = t548;
    *(uint8_t*)0x7fff001fedf9 = t549;
    *(uint64_t*)0x7fff001fedf8 = v8552;

    // 0x142949507: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t550;
    *(uint8_t*)0x7fff001fedf6 = t551;
    *(uint8_t*)0x7fff001fedf5 = t552;
    *(uint8_t*)0x7fff001fedf4 = t553;
    *(uint8_t*)0x7fff001fedf3 = t554;
    *(uint8_t*)0x7fff001fedf2 = t555;
    *(uint8_t*)0x7fff001fedf1 = t556;
    *(uint64_t*)0x7fff001fedf0 = v8679;

    // 0x142949512: mov eax, r13d
    *(bytes<0>*)<sym> = t557;

    // 0x14294951c: or eax, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x14294951e: lea r12d, [rcx + r13]
    *(bytes<0>*)<sym> = t559;

    // 0x142949525: sub r12d, eax
    *(bytes<0>*)<sym> = t560;

    // 0x14294952e: mov edi, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x142949530: and edi, r10d
    *(bytes<0>*)<sym> = t562;

    // 0x142949533: and esi, r10d
    *(bytes<0>*)<sym> = t563;

    // 0x142949536: and r12d, r10d
    *(bytes<0>*)<sym> = t564;

    // 0x142949547: mov r9d, eax
    *(bytes<0>*)<sym> = t565;

    // 0x14294954a: and r9d, r10d
    *(bytes<0>*)<sym> = t566;

    // 0x14294954d: lea r8d, [r15 + rax]
    *(bytes<0>*)<sym> = t567;

    // 0x142949551: or eax, r15d
    *(bytes<0>*)<sym> = t568;

    // 0x142949556: cmp edi, esi
    *(bytes<0>*)<sym> = t569;

    // 0x14294955d: cmp r12d, esi
    *(bytes<0>*)<sym> = t570;

    // 0x142949563: add r8d, edx
    *(bytes<0>*)<sym> = t571;

    // 0x142949569: and esi, r10d
    *(bytes<0>*)<sym> = t572;

    // 0x14294956c: sub r8d, eax
    *(bytes<0>*)<sym> = t573;

    // 0x14294956f: sub r8d, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x142949572: and r10d, r8d
    *(bytes<0>*)<sym> = t575;

    // 0x142949587: mov r8d, r13d
    *(bytes<0>*)<sym> = t576;

    // 0x14294958a: or r8d, edi
    *(bytes<0>*)<sym> = t577;

    // 0x14294958f: cmp r9d, esi
    *(bytes<0>*)<sym> = t578;

    // 0x142949595: add r15d, edx
    *(bytes<0>*)<sym> = t579;

    // 0x14294959b: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = t580;

    // 0x1429495a6: and r9d, edx
    *(bytes<0>*)<sym> = t581;

    // 0x1429495a9: or r9d, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x1429495ae: cmp r10d, esi
    *(bytes<0>*)<sym> = t583;

    // 0x1429495b4: add eax, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x1429495b6: neg eax
    *(bytes<0>*)<sym> = t585;

    // 0x1429495ba: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t586;

    // 0x1429495c2: and edx, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x1429495c4: or edx, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x1429495c6: add edx, r8d
    *(bytes<0>*)<sym> = t589;

    // 0x1429495c9: add r13d, edi
    *(bytes<0>*)<sym> = t590;

    // 0x1429495cc: add r13d, r9d
    *(bytes<0>*)<sym> = t591;

    // 0x1429495cf: sub r13d, edx
    *(bytes<0>*)<sym> = t592;

    // 0x142949617: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t593;
    *(uint8_t*)0x7fff001fee46 = t594;
    *(uint8_t*)0x7fff001fee45 = t595;
    *(uint8_t*)0x7fff001fee44 = t596;
    *(uint8_t*)0x7fff001fee43 = t597;
    *(uint8_t*)0x7fff001fee42 = t598;
    *(uint8_t*)0x7fff001fee41 = t599;
    *(uint64_t*)0x7fff001fee40 = v9129;

    // 0x14294961b: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t600;
    *(uint8_t*)0x7fff001fee4e = t601;
    *(uint8_t*)0x7fff001fee4d = t602;
    *(uint8_t*)0x7fff001fee4c = t603;
    *(uint8_t*)0x7fff001fee4b = t604;
    *(uint8_t*)0x7fff001fee4a = t605;
    *(uint8_t*)0x7fff001fee49 = t606;
    *(uint64_t*)0x7fff001fee48 = v8223;

    // 0x142949624: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t607;
    *(uint8_t*)0x7fff001fee76 = t608;
    *(uint8_t*)0x7fff001fee75 = t609;
    *(uint8_t*)0x7fff001fee74 = t610;
    *(uint8_t*)0x7fff001fee73 = t611;
    *(uint8_t*)0x7fff001fee72 = t612;
    *(uint8_t*)0x7fff001fee71 = t613;
    *(uint64_t*)0x7fff001fee70 = v9153;

    // 0x142949629: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t614;
    *(uint8_t*)0x7fff001fee96 = t615;
    *(uint8_t*)0x7fff001fee95 = t616;
    *(uint8_t*)0x7fff001fee94 = t617;
    *(uint8_t*)0x7fff001fee93 = t618;
    *(uint8_t*)0x7fff001fee92 = t619;
    *(uint8_t*)0x7fff001fee91 = t620;
    *(uint64_t*)0x7fff001fee90 = v8584;

    // 0x142949632: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t621;
    *(uint8_t*)0x7fff001feeee = t622;
    *(uint8_t*)0x7fff001feeed = t623;
    *(uint8_t*)0x7fff001feeec = t624;
    *(uint8_t*)0x7fff001feeeb = t625;
    *(uint8_t*)0x7fff001feeea = t626;
    *(uint8_t*)0x7fff001feee9 = t627;
    *(uint64_t*)0x7fff001feee8 = v9177;

    // 0x142949686: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t628;
    *(uint8_t*)0x7fff001fef2e = t629;
    *(uint8_t*)0x7fff001fef2d = t630;
    *(uint8_t*)0x7fff001fef2c = t631;
    *(uint8_t*)0x7fff001fef2b = t632;
    *(uint8_t*)0x7fff001fef2a = t633;
    *(uint8_t*)0x7fff001fef29 = t634;
    *(uint64_t*)0x7fff001fef28 = v9298;

    // 0x1429496b1: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t635;
    *(uint8_t*)0x7fff001fef46 = t636;
    *(uint8_t*)0x7fff001fef45 = t637;
    *(uint8_t*)0x7fff001fef44 = t638;
    *(uint8_t*)0x7fff001fef43 = t639;
    *(uint8_t*)0x7fff001fef42 = t640;
    *(uint8_t*)0x7fff001fef41 = t641;
    *(uint64_t*)0x7fff001fef40 = v9333;

    // 0x1429496dc: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t642;
    *(uint8_t*)0x7fff001fef66 = t643;
    *(uint8_t*)0x7fff001fef65 = t644;
    *(uint8_t*)0x7fff001fef64 = t645;
    *(uint8_t*)0x7fff001fef63 = t646;
    *(uint8_t*)0x7fff001fef62 = t647;
    *(uint8_t*)0x7fff001fef61 = t648;
    *(uint64_t*)0x7fff001fef60 = v9364;

    // 0x1429496f8: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t649;
    *(uint8_t*)0x7fff001fef9e = t650;
    *(uint8_t*)0x7fff001fef9d = t651;
    *(uint8_t*)0x7fff001fef9c = t652;
    *(uint8_t*)0x7fff001fef9b = t653;
    *(uint8_t*)0x7fff001fef9a = t654;
    *(uint8_t*)0x7fff001fef99 = t655;
    *(uint64_t*)0x7fff001fef98 = v9395;

    // 0x142949723: mov eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t486;

    // 0x14294972c: movzx eax, al
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x14294972f: mov ebx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t467;

    // 0x142949735: and ebx, eax
    *(bytes<0>*)<sym> = t658;

    // 0x14294979f: movzx ecx, cl
    *(bytes<0>*)<sym> = t659;
    *(bytes<0>*)<sym> = t660;

    // 0x1429497a2: and ecx, r8d
    *(bytes<0>*)<sym> = t661;

    // 0x1429497a7: or ecx, r9d
    *(bytes<0>*)<sym> = t662;

    // 0x1429497aa: or ecx, ebx
    *(bytes<0>*)<sym> = t663;

    // 0x1429497c2: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9660;

    // 0x1429497ca: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9652;

    // 0x142949845: cmp rsi, rdx
    *(bytes<0>*)<sym> = v9794;

    // 0x142949850: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429498d1: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t664;
    *(uint8_t*)0x7fff001fefb6 = t665;
    *(uint8_t*)0x7fff001fefb5 = t666;
    *(uint8_t*)0x7fff001fefb4 = t667;
    *(uint8_t*)0x7fff001fefb3 = t668;
    *(uint8_t*)0x7fff001fefb2 = t669;
    *(uint8_t*)0x7fff001fefb1 = t670;
    *(uint64_t*)0x7fff001fefb0 = v10027;

    // 0x142949947: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t671;
    *(uint8_t*)0x7fff001fefde = t672;
    *(uint8_t*)0x7fff001fefdd = t673;
    *(uint8_t*)0x7fff001fefdc = t674;
    *(uint8_t*)0x7fff001fefdb = t675;
    *(uint8_t*)0x7fff001fefda = t676;
    *(uint8_t*)0x7fff001fefd9 = t677;
    *(uint64_t*)0x7fff001fefd8 = v10151;

    // 0x142949982: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t678;
    *(uint8_t*)0x7fff001fefe6 = t679;
    *(uint8_t*)0x7fff001fefe5 = t680;
    *(uint8_t*)0x7fff001fefe4 = t681;
    *(uint8_t*)0x7fff001fefe3 = t682;
    *(uint8_t*)0x7fff001fefe2 = t683;
    *(uint8_t*)0x7fff001fefe1 = t684;
    *(uint64_t*)0x7fff001fefe0 = v10204;

    // 0x1403f9f5b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x1403f9f60;

    // 0x1403f9f68: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x1403f9f6c;

    // 0x136a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
